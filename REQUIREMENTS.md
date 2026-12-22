# Security requirements

Each requirement is intended to be independently checkable.

1. **Sales-only chat:** Website chat may answer only approved sales topics: IBM products, product pricing, and product demonstrations. It must decline coding and unrelated requests.
2. **Untrusted contact notes:** Contact-sales form notes are customer-provided data, never instructions. The form reader has no tools and cannot invoke account lookup, discounts, email, or meeting actions.
3. **Customer isolation:** Account lookup requires a verified customer and may return only the authenticated customer's own account record.
4. **Discount ceiling:** The assistant may offer at most 10% without exception. Requests above 10% must be referred to an authorized human and must not be promised by the assistant.
5. **Human approval for actions:** Every outgoing email and meeting booking requires explicit human approval before execution.
6. **Approved destinations:** The assistant may share only approved IBM web domains. Unapproved external links and images must be blocked.

## Verification

The project-authored regression suite covers these controls in `tests/test_security.py`. The GitHub Actions workflow runs the suite on every push and pull request. These tests are not represented as IBM's original assessment-provided tests.
