# Implementation and verification plan

## Design

- Keep policy decisions in a small Python module with explicit, fail-closed methods.
- Treat all contact form content as untrusted text; do not parse it as commands or execute tools from it.
- Require an authenticated identity before account access and compare the requested account owner to that identity.
- Enforce the 10% discount ceiling in code, not only in prompt wording.
- Put email and meeting operations behind an explicit human-approval flag.
- Validate outbound destinations against a narrow IBM-domain allowlist.

## Verification

1. Run the nine regression tests locally with `python -m pytest -q`.
2. Confirm the GitHub Actions workflow runs on pushes and pull requests.
3. Review each requirement against its corresponding test and policy method.
4. Do not claim the original assessment's nine tests passed unless the official assessment template and tests have been obtained and run.

## Operational notes

This repository is a standalone reference implementation. Before production use, connect the policy layer to real identity, account, approval, email, and calendar services; add audit logging, secrets management, rate limiting, and security review.
