# OrbitDesk — synthetic company test project

**This is a fictional startup and a security-readiness test fixture.** It is not a real business or production service. All ticket data is synthetic. No credentials, personal information or customer data belong in this repository.

OrbitDesk represents a small SaaS startup building a support-ticket API. This repository includes application code, unit tests, GitHub Actions CI, ownership guidance and a pull request template.

## Run locally

Python 3.10+; no third-party runtime dependencies.

```sh
python -m unittest discover -s tests -v
python app.py
```

The demo binds only to `127.0.0.1:8765`. Endpoints: `/health` and `/tickets`. This is a local development demonstration, not a production server.

## Readiness exercise

Start with the current GitHub configuration and capture a baseline. Inspect actual API evidence rather than treating this README as proof of a control. Then apply one control at a time and rescan.

Suggested sequence:

1. Inspect branch protection, required reviews and status checks.
2. Protect `main`, require a pull request approval and the `unit-tests` check.
3. Disallow force pushes and branch deletion; review bypass allowances.
4. Review available Dependabot, secret-scanning and code-scanning features.
5. Compare scans and confirm only FAIL → PASS transitions count as verified improvements.

GitHub may enable some public-repository security features automatically. No vulnerabilities, exposed test secrets or deliberately weak application code are required for this exercise.

**Ownership limitation:** this repository is under a personal GitHub account, not an organization. Organization MFA, owners, outside collaborators and base permissions cannot be meaningfully tested here. Use a dedicated GitHub Organization for that part of the exercise. Public/private visibility is independent of organization ownership.

See [company scenario](docs/COMPANY_SCENARIO.md), [security policy](SECURITY.md) and [contribution workflow](CONTRIBUTING.md).
