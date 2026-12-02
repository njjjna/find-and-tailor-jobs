---
name: find-and-tailor-jobs
description: Search and verify current job vacancies against an uploaded profile, location, role, salary, graduation and visa preferences; track new or changed vacancies across scans; and tailor a truthful resume to an uploaded job description. Use for job discovery, recurring job scans, application shortlists, JD matching, and role-specific resume drafting.
---

# Find and tailor jobs

Use the applicant's own evidence and preferences. This skill contains no personal profile. An assistant with access to current web search, uploaded files and document creation carries out research and writing; the bundled script maintains an offline change ledger.

## Collect inputs

Read the latest uploaded CV, project evidence, education and work records, certificates and current instructions. Use [private profile template](references/profile-template.md) when no profile exists. Ask only for indispensable missing preferences. Keep personal details outside this public skill. Prefer newer direct corrections when sources disagree. Record run time and time zone.

Choose scan, compare with prior scan, tailor to JD, or combine. A JD-only request needs no broad search. A scan-only request needs no resume. For recurring work, use an available scheduling tool and report the actual schedule status; installing this skill alone does not run background jobs.

## Find and verify vacancies

Search combinations of locations, employer types and subsidiaries, title synonyms, graduation window and language preferences. Search official career sites first. Follow group announcements to specific subsidiary vacancies. Treat boards as leads with attribution. Vary queries when coverage is thin. Record the actual URL, source type, retrieval time, open status, duties, eligibility, deadline and pay evidence. Apply [job evidence and scoring](references/job-evidence.md).

Keep full JDs, index snippets, campaigns and aggregators separate. A campaign is a lead, not a verified opening. Do not infer eligibility from a campaign year or active status from an old snippet. Mark unknown and conflicting facts. For overseas roles, check work authorization and graduation/start-date compatibility separately. Exclude known hard failures, mark unclear criteria `needs_check`, and recommend only eligible verified roles with a score of at least 60. Report visited, inaccessible and unchecked sources; an incomplete scan cannot establish zero new roles.

## Report and track changes

For each recommendation show employer, role, city, eligibility, duties, publication date, deadline, pay if published, official URL, match evidence, main gaps, recommendation and resume emphasis. Label unknown data. Prefer new roles, requirement changes and moved deadlines over unchanged results. Keep leads and exclusions separate.

For repeat runs use [ledger format](references/ledger-format.md). Save candidate records as a private JSON file and run `python3 scripts/job_ledger.py --ledger PRIVATE_LEDGER.json --input THIS_SCAN.json --changes CHANGES.json`. Review the output and official pages before claiming a vacancy changed. Never publish a private ledger or resume.

## Tailor to an uploaded JD

Extract duties, must-haves, preferred skills and location/language constraints. Map each important JD phrase to evidence in the applicant's records and to proposed wording using [resume rules](references/resume-rules.md). Keep employers, titles, dates, credentials, tools and outcomes accurate. Label coursework, simulations and deployed work correctly. Put unsupported requirements in the gap summary instead of fabricating experience.

Prioritize relevant work and projects, reorder bullets, and follow the applicant's language, layout and photo choices. If unspecified, use a readable single-column ATS layout. Produce the requested editable format plus PDF if supported, check that both render and contain the same facts, and summarize fit and gaps. Draft application answers or a cover letter only when requested.

## Handoff

Give source links, coverage, unresolved eligibility checks and downloadable documents. If application submission is requested, report the real receipt; a prepared CV is not an application.
