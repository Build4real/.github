# Indian privacy readiness and release checklist

Review date: 31 December 2026. This is an engineering and operational readiness plan, not legal advice or a representation of compliance. The responsible owner must confirm Build4Real's legal entity/status and obligations with qualified Indian counsel before any additional personal-data collection, processing, hosting or production collaborations.

## Applicable law and timing

Primary sources:
- [Digital Personal Data Protection (DPDP) Act, 2023 (Act 22 of 2023)](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf).
- [Commencement notification G.S.R. 843(E), 13 November 2025](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf).
- [Final DPDP Rules, 2025, G.S.R. 846(E), 13 November 2025](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf).
- [MeitY official notifications index, including 16 December 2025 corrigendum](https://www.meity.gov.in/documents/act-and-policies/enforcement-timeline-for-the-dpdp-act-2025-gDOxUjMtQWa). Read the Rules together with the corrigendum and recheck later amendments before launch.
- [CERT-In directions under IT Act section 70B, 28 April 2022](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf).

The rollout is phased. The first DPDP Act tranche and Rules 1, 2 and 17–21 commenced on Gazette publication; consent-manager provisions in Act section 6(9), section 27(1)(d) and Rule 4 are on the one-year track. Most day-to-day obligations (including Act sections 3–5, much of section 6, sections 7–17, and Rules 3, 5–16, 22–23) follow the 18-month track, i.e. May 2027 on the notified schedule. Do not treat that schedule as an exemption from already applicable IT Act duties, cybersecurity directions, other sectoral laws or contractual obligations. Check later changes, exemptions and specific applicability before deployment. Public availability is not a blanket exemption for copying, combining or profiling personal data.

## Baseline inventory and purpose

These are target operating limits, not verified provider retention guarantees.

| Flow | Purpose and minimum data | Handling and retention |
| --- | --- | --- |
| Public site | Static educational material; no hub-managed user profiles or trackers | No hub-managed visitor database; provider/network logs subject to provider rules; review actual provider and processing. |
| Public GitHub collaboration | Public GitHub handles/attribution and contributions necessary to review and maintain work | Keep public project history for its stated purpose; no extra exports, lead databases or enrichment. Redact accidental leaks; coordinate with GitHub where history alteration is needed. Copies may persist. |
| Resource/hackathon catalog | Official event names, public organization URLs, eligibility and public dates | Check source provenance; archive expired listings; no scraped personal contact lists or private applicant information. |
| Community challenge/development data | Abstract problem, public authority reference, synthetic fixtures, licensed non-personal references | Review each issue and PR; no real government, employer, client, student or citizen records. Never send them to model APIs or CI. |
| Moderation/security | Minimum sanitized information needed to respond to a report | Restrict access, avoid unnecessary copies, document disposition; establish a separate private channel and reviewed retention period before operating private intake. |
| New account, contact, or analytics systems | Not authorized | Block until data flow, retention/deletion procedure, role and lawful basis are approved. |

If a new flow is approved, its register must identify data categories and sources, purpose, lawful basis (specific consent or applicable legitimate use), data principals, provider/recipient, location and transfer restrictions, access, retention/deletion trigger, risks and accountable owner. Make retention no longer than needed for the approved purpose except where law or a documented legal hold requires otherwise. Where applicable once in force, DPDP Rules 6 and 8 require one-year retention of specified data/logs for security or Seventh Schedule purposes; assess applicability, scope and other lawful retention duties. Separate required security logs from analytics. Do not invent arbitrary retention guarantees that GitHub or hosting providers cannot meet.

## Before personal-data processing launches

- [ ] Confirm legal operator, Data Fiduciary/processor roles and any sectoral or Significant Data Fiduciary obligations. Review IT Act, applicable intermediary rules, SPDI framework where still in force, procurement, child safety and public-sector restrictions.
- [ ] Establish and publish an owner-approved private privacy/grievance contact and responsible person, access-controlled request queue and backup responder. Do not collect identifying grievance evidence through public GitHub. No personal-data feature launch beforehand.
- [ ] Make a stand-alone plain-language itemized privacy notice describing data, purpose, rights, withdrawal and complaint routes; give the statutory language options where required. Document purpose-specific lawful basis, consent where applicable, and equally easy withdrawal (not a blanket public issue checkbox).
- [ ] Implement authentication proportionate to rights requests without collecting identity documents by default. Support access to processing information, correction/completion/updating, erasure with lawful retention exception, consent withdrawal, grievance redressal and nomination. Set a grievance response target compatible with applicable law (Rule 14 provides a published response period not exceeding 90 days once applicable); document escalation and Board complaint route once applicable. Test each workflow, including provider-backed deletion, retention holds and exceptions.
- [ ] Retain only the minimum, review deletion and backups, and verify actual processor commitments. Check releases and providers for data flows into or outside India, recipients, subprocessors, contractual security, permissions, deletion/export and any notified transfer restriction or stricter sectoral/localization duty. No unsupported claim of India-only hosting.
- [ ] Active participation stays 18+; public materials remain browsable by minors subject to provider terms. No age-document collection or child tracking. A checkbox alone is not verified age assurance; public GitHub forms are policy gates, not technical age enforcement, and maintainers must reject non-compliant submissions. If admission of children or processing their data is later proposed, block until counsel and safeguards address verifiable parental consent, applicable exceptions and the DPDP child-protection requirements.
- [ ] Enforce least privilege, MFA, protected branches, secret hygiene, dependency review, secure configuration, encryption where relevant and restricted audit access; confirm incident response and maintenance ownership.
- [ ] Human approval required: record the named accountable owner, external providers/legal terms, operational checks, launch date and review cadence. Until all relevant gates are met, use a static, no-new-personal-data design only.

## Incident response

If unsafe material is posted or a breach is suspected: stop exposure, do not quote/forward it into public issues, minimize and protect evidence, revoke leaked keys, request provider takedown/history remediation, record detection time and assess impact. Escalate privately to the designated owner and qualified counsel. Do not conceal a breach or delay required reporting.
Review whether the CERT-In directions apply to the operator (service provider, intermediary, data centre, body corporate or government organization). If covered, they require reporting specified incidents within six hours of notice, designated point of contact, clock synchronization, and secure rolling ICT logs for 180 days within Indian jurisdiction. Verify actual provider ability, secure log handling and any further obligations before hosting a covered service; no provider compliance is assumed.
When applicable, DPDP Act section 8(6) and Rule 7 require breach notifications to affected Data Principals and the Board; the Rule provides prompt initial Board information and fuller information within 72 hours unless the Board extends it. Verify current rules and exact applicability, and notify via authorized official channels.
