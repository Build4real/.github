# Community operating guide

## From idea to a shipped build

The hub accepts **proposals**, not automatic endorsements. A project or issue can be considered ready when it has:
- a specific user, problem and success measure; scope and non-goals;
- a small first milestone, acceptance checks and documentation/demo plan;
- an open-source license or a clear plan to choose one before public distribution;
- data provenance, rights and a realistic local/free-tier path with limitations disclosed;
- explicit permission to publish the information; no restricted records or personal identifiers.

Students can start with beginner build guides, workers can improve production-like tooling with synthetic fixtures, and organizations can propose a publicly shareable problem or contribute maintainership. Never imply an affiliation or partnership unless both parties have agreed to it. No job placement, internship, sponsorship, prize or procurement promises.

## Triage and moderation

| Status | Means |
| --- | --- |
| Inbox | New submission, awaiting human review. |
| Needs information | Clarification or evidence needed; not ready to claim. |
| Ready | Accepted and scoped; available unless claimed. |
| In progress | Contributor agreed to work and shared a branch or short progress note. |
| In review | Draft/ready PR and verification evidence linked. |
| Blocked | Explicit unresolved dependency, policy, test or permission. |
| Done | Accepted and merged/delivered; evidence and docs linked. |
| Closed/not planned | Duplicate, out of scope, invalid or declined; reason recorded. |

Before marking ready, check duplicate/overlapping work, safety, public sharing permission, data licensing, realistic free tooling, and maintainability. A maintainer makes the acceptance decision. Avoid stale assignments: politely check progress, then release an abandoned claim based on evidence and maintainers' judgment; no automatic claiming or deadline pressure.

Suggested *labels* to create in each repo: `type:bug`, `type:project`, `type:challenge`, `type:resource`, `type:docs`, `good first issue`, `help wanted`, `needs-info`, `blocked`, `area:ai`, `area:web`, `area:data`, `area:infra`, `area:community`. Only maintainers should mark a task good-first or ready. Keep status in a single Projects field rather than duplicating it across many labels.

## Organization and public-sector proposals

Representatives should share only facts and sanitized problem statements they have authority to make public. Use synthetic test datasets and non-personal public references and disclose source licenses. Do not post procurement-sensitive details, personal data, account credentials, employee/customer records or protected operational details. Do not promise deployment in regulated settings. A demo is not a production or official government service. Human maintainer review is required before a challenge is made ready.

## Catalog curation

A resource is not the same as free software. Distinguish OSI-licensed software, public docs, free hosted tier, limited credits/trial and student eligibility. Verify availability on official sources, include date/region/limits, mark stale or unknown, and never claim perpetual free resources. Archive expired listings instead of keeping them "open". Ensure links do not expose private data or secrets.

## Maintainer responsibility

Maintainers review contributor scope, verify test results and permissions, enforce code of conduct and licenses, and approve changes before merge. No single automation has authority to approve its own changes. Require a second human for consequential deployments, permissions, security decisions and broad configuration changes. If only one maintainer exists, pause merges that require independent review until another trusted maintainer can review.

## Privacy release gate

Reject content with personal, real government or confidential data. All active submitters must be 18+ and authorized to represent any named organization. Do not request age documents. Apply the [public privacy policy](../PRIVACY.md) and [Indian privacy readiness checklist](INDIA_PRIVACY_READINESS.md) before approving a new feature involving personal data. Keep such features blocked until owner and legal review plus private reporting and operational controls are in place.
