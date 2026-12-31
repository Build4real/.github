# Security and responsible disclosure

## Report privately

For a suspected security vulnerability, use the repository's **Security → Advisories → Report a vulnerability** option when enabled. See [GitHub's private reporting guide](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately). If it is unavailable, do not submit a report publicly. Private reporting must be enabled and a verified contact established before any new security-sensitive deployment.

Include the affected version or commit, a sanitized description, impact, a minimal reproduction with synthetic data, and suggested mitigation if available. Never include credentials, access tokens, authorization headers, secrets, copies of private logs, personal records, or real customer data. Do not test against production infrastructure, access other users' data, cause disruption, or make destructive changes. Keep investigation scoped to your own authorized test environment.

Maintainers will review and coordinate disclosure through the private route when available. No specific response-time or bounty is promised. We would rather receive a minimal, responsible report than leaked data.

## Supported versions and secure defaults

Check the repository's own release/support policy. Report issues against the latest supported release or current main branch where possible. Do not assume older releases are supported.

- Prefer local, least-privilege tools and no paid keys for CI.
- Never run untrusted contributor code with repository secrets or write tokens.
- Review dependency changes and pin external CI actions to reviewed full commit SHAs.
- Never put secret values in code, tests, workflow logs, issues, PRs, screenshots or artifacts.
- If a secret leaks: revoke/rotate it immediately; removing the commit alone does not revoke access.

## Privacy incidents

Follow the [privacy policy](PRIVACY.md) and the [incident response checklist](governance/INDIA_PRIVACY_READINESS.md#incident-response). Do not put identifying evidence in a public report.
