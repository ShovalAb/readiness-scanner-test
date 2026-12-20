# Fictional company scenario

OrbitDesk represents an eight-person startup preparing for its first security review: two founders, four engineers, a product designer and a customer-success operator. These are fictional roles, not GitHub accounts or actual employees.

The product is a support-ticket service. The repository contains only a local synthetic API. There is no production environment, domain, database, billing account, customer dataset or external integration.

A realistic readiness exercise has several distinct forms of evidence:

- GitHub settings: API-observable branch protections and security capabilities.
- Change process: CI results and reviewed pull requests.
- Human decisions: access justifications, incident ownership and review cadence.
- Organization policy: requires an actual GitHub Organization; cannot be simulated by claiming policy in a README.

The baseline intentionally makes no claim that controls have been enabled. Test configuration changes only after collecting evidence and agreeing which controls to apply. Never disable existing GitHub security defaults to manufacture findings.

Public repositories can have different feature entitlements than private company repositories. This fixture is useful for functional testing, not proof of complete enterprise/private-plan compatibility or SOC 2 compliance.
