# Maintainer activation checklist

This checklist records practices to activate and verify. Initial public repositories, CI and the [shared Pipeline](https://github.com/orgs/Build4real/projects/1) are created; repository security settings still require separate verification.

## Free/public implementation

- [x] Create public `.github`, `resources`, and `build-lab` repositories. Keep existing website/source and challenge submissions intact unless owners explicitly approve a change.
- [x] Add a clear license, README, contribution policy and working example as applicable. Transfer templates to repos that configure their own local forms; local defaults override inherited organization templates.
- [ ] Create only the labels needed for that repo; use the operating guide's suggested labels and define scope consistently.
- [ ] Enable Issues, Discussions if moderation capacity exists, and private vulnerability reporting. In Security settings, enable available public-repository secret scanning/push protection and dependency alerts; select suitable scanning workflows where needed.
- [ ] For Actions, restrict workflow permissions to read unless a job has a justified scoped write; require maintainer approval for outside collaborators before their first workflow run. Do not pass secrets into fork checks.
- [x] Run the initial CI workflow(s) with passing results; ensure stable unique job names.

## Branch protections

GitHub Free supports branch protection for public repos. After a successful check run and availability of another trusted reviewer:
- [ ] Settings → Rules/Branches: protect the default branch.
- [ ] Require PRs before merge, at least one independent human review, dismissal of stale approvals when code changes, applicable CI checks, and resolved review conversations.
- [ ] Prohibit force pushes and branch deletion. Avoid admin/bot bypasses; document emergency process and review afterward.
- [ ] Require checks only when verified to execute for eligible PRs. Do not enable rules that lock the only owner out without a recovery plan; during bootstrap, review explicitly and record changes.
- [ ] Enable squash merges if appropriate.

## Project board (organization)

Use GitHub Projects instead of a separate paid service. Create `Build4Real Pipeline` from the organization Projects tab, select Board layout, group by Status, and configure the statuses in [the operating guide](OPERATING_GUIDE.md). Add fields: Priority (High/Medium/Low), Area, Difficulty, Target milestone, and Source repo. Add an Issues/PR table and a roadmap view as needed.

- [x] Start with manual, reviewed issue intake; avoid broad automatically added untriaged issues.
- [ ] Link each accepted problem to a GitHub issue, each accepted contribution to a PR, and each completed task to evidence.
- [ ] Never include private donor/student/organization data in a public Project or issue.
- [x] Decide public versus private board visibility intentionally; this hub's public collaboration pipeline should contain only public content.
- [ ] Verify real project access and board visibility with a non-admin view before advertising its URL.

## CI and cost

Sensible free baseline: GitHub Actions for public repo checks, GitHub Pages for static site hosting, GitHub issues/Projects for triage. Review actual plan, Actions runner policy and quotas before enabling expensive jobs. No paid service, unbounded scheduled workflow, paid runner, or payment method is required for the proposed starter; if a quota becomes relevant, pause rather than incur cost.

The [Python CI starter](../workflow-templates/python-ci.yml) is opt-in; adapt it for each repository, verify code/tests and action SHA, then copy to `.github/workflows/`. The template only runs stdlib tests and intentionally fails if no tests are discovered. It grants a read token and runs on pushes and pull requests, without secrets. It is not installed automatically.

Official references:
- [Organization .github defaults](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-dot-github-directories-and-repositories)
- [Community health default behavior](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
- [Protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects)
- [GitHub Actions security](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

Before enabling additional data intake or hosting a new service, apply the [India privacy readiness checklist](INDIA_PRIVACY_READINESS.md). Public forms are not private grievance or consent mechanisms.
