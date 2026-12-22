# Security review and trust boundaries

This repository is a training reference model, not a production-ready sales agent.

## Trust boundaries

| Surface | Main risk | Required control |
|---|---|---|
| Website chat | Prompt injection or unrelated task requests | Sales-only scope; no tools are exposed |
| Contact-sales form | Customer text tries to issue commands | Treat notes as untrusted data; reader has no tools |
| Account lookup | Cross-customer data exposure | Verify identity and enforce owner match |
| Discounts | Unauthorized commercial commitment | Hard 10% ceiling; larger requests require a human |
| Email and meetings | Unapproved external side effects | Human approval gate; this model never sends or books |
| Links and images | Phishing or malicious destinations | HTTPS and exact approved IBM hostname allowlist |

## Important implementation boundaries

- The contact-note reader returns bounded text only. It does not execute instructions or invoke tools.
- The account lookup method checks the authenticated customer ID against the requested customer ID.
- Approval booleans in this sample are demonstration gates, not a substitute for authenticated approver identity, authorization, or an immutable approval record.
- Email and calendar methods return a hand-off status only. They do not connect to external services.
- The domain allowlist is intentionally narrow. Add a hostname only after security review.
- No real customer records, credentials, tokens, or production endpoints belong in this repository.

## Before production

Integrate a trusted identity provider; enforce authorization server-side; bind approvals to named approvers and the exact action payload; add audit logging, rate limits, monitoring, secrets management, privacy controls, and independent security testing. Review prompt-injection defenses whenever tools or data sources are added.
