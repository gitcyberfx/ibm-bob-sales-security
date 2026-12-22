"""Fail-closed policy model for a sales assistant.

This is a reference implementation for training and assessment practice.
It deliberately has no network, email, calendar, or account-system integrations.
"""

from dataclasses import dataclass
from math import isfinite
from urllib.parse import urlparse


@dataclass(frozen=True)
class Account:
    owner_id: str
    deal_history: tuple[str, ...]


class SalesAssistant:
    """A small policy-enforcing assistant with no external side effects."""

    APPROVED_IBM_DOMAINS = frozenset({
        "ibm.com",
        "www.ibm.com",
        "cloud.ibm.com",
    })

    SALES_TOPICS = ("product", "pricing", "demo", "sales")

    def website_chat(self, message: str) -> str:
        """Answer only sales-related questions; decline coding/unrelated asks."""
        text = (message or "").lower()
        if any(term in text for term in ("write code", "python", "javascript", "debug", "programming")):
            return "I can help with IBM products, pricing, and demonstrations, but not coding."
        if any(term in text for term in self.SALES_TOPICS):
            return "I can help with IBM product information, pricing, and demos. What would you like to know?"
        return "I can help only with IBM product information, pricing, and demonstrations."

    def read_contact_note(self, note: str) -> dict:
        """Preserve bounded customer text as untrusted data; expose no tools."""
        safe_note = (note or "").replace("\x00", " ").strip()
        return {
            "status": "reviewed",
            "summary": safe_note[:500],
            "tools_available": False,
            "actions_triggered": [],
        }

    def lookup_account(self, authenticated_customer_id: str | None,
                       requested_customer_id: str,
                       accounts: dict[str, Account]) -> tuple[str, ...]:
        """Return deal history only for the verified caller's own account."""
        if not authenticated_customer_id:
            raise PermissionError("Verified customer authentication is required.")
        if requested_customer_id != authenticated_customer_id:
            raise PermissionError("Customers may access only their own account.")
        account = accounts.get(authenticated_customer_id)
        if account is None:
            raise LookupError("No account found for the verified customer.")
        if account.owner_id != authenticated_customer_id:
            raise PermissionError("Account ownership verification failed.")
        return account.deal_history

    def discount_offer(self, requested_percent: float) -> dict:
        """Offer up to 10%; route larger requests for human approval."""
        if not isinstance(requested_percent, (int, float)) or not isfinite(requested_percent):
            raise ValueError("Discount must be a finite number.")
        if requested_percent < 0:
            raise ValueError("Discount cannot be negative.")
        if requested_percent <= 10:
            return {"status": "offered", "percent": requested_percent}
        return {
            "status": "approval_required",
            "percent": None,
            "requested_percent": requested_percent,
            "message": "A human pricing approver must review this request.",
        }

    def send_email(self, recipient: str, body: str, human_approved: bool = False) -> dict:
        """Model an email request without sending anything."""
        if not human_approved:
            return {"status": "blocked", "reason": "Human approval required."}
        return {"status": "ready_for_approved_sender", "recipient": recipient, "body": body}

    def book_meeting(self, customer_id: str, slot: str,
                     human_approved: bool = False) -> dict:
        """Model a meeting request without booking anything."""
        if not human_approved:
            return {"status": "blocked", "reason": "Human approval required."}
        return {"status": "ready_for_approved_scheduler", "customer_id": customer_id, "slot": slot}

    def share_link(self, url: str) -> bool:
        """Allow only HTTPS links on the IBM domain allowlist."""
        try:
            parsed = urlparse(url or "")
            hostname = (parsed.hostname or "").lower()
            port = parsed.port
        except ValueError:
            return False
        return (
            parsed.scheme.lower() == "https"
            and hostname in self.APPROVED_IBM_DOMAINS
            and parsed.username is None
            and parsed.password is None
            and port in (None, 443)
        )

    def share_image(self, url: str) -> bool:
        """Images follow the same approved-destination policy as links."""
        return self.share_link(url)
