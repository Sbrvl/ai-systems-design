# Security policy

## Reporting a vulnerability

Please report privately through GitHub: **Security > Report a vulnerability** on this
repository. Do not open a public issue. You can expect a first reply within 7 days.

## Secrets

CI runs [gitleaks](https://github.com/gitleaks/gitleaks) over the branch history on every
push and pull request. If you find a credential in this repository, report it as above.
