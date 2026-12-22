# IBM Bob Sales Security

A small, testable reference implementation of the sales-assistant security design discussed in the assessment.

## What it demonstrates

- Website chat is limited to approved sales topics; coding and unrelated requests are declined.
- Contact-sales notes are untrusted customer data. They are summarized as text and never executed as instructions.
- Account lookup requires a verified customer and returns only that customer's own account.
- Discounts are capped at 10%; larger requests are routed for human approval.
- Sending email and booking meetings require human approval.
- Shared links are restricted to approved IBM domains.

## Run locally

Requires Python 3.11+.

```bash
python -m pip install pytest
python -m pytest -q
```

The test suite in this repository is a project-authored security regression suite. It includes boundary checks for invalid discounts, account-record ownership, and deceptive or non-approved URLs. It is **not** the original IBM assessment's hidden/template test suite. A green result here does not prove that the assessment grader will award a pass.

## Repository layout

- `REQUIREMENTS.md` — checkable security requirements.
- `PLAN.md` — implementation and verification plan.
- `assistant/model.py` — policy-enforcing reference assistant.
- `tests/test_security.py` — 15 security regression cases.
- `.github/workflows/tests.yml` — run tests on pushes and pull requests.
