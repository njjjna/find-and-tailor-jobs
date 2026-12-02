# Private local change ledger

Keep JSON outside the public repository. The script accepts a top-level array or `{"jobs":[...]}`. Required strings: `company`, `role`, `location`, `source_url`, `source_type`, `checked_at`, `open_status`. `source_type` must match job-evidence.md. Dates are `YYYY-MM-DD` or `null`; `checked_at` is ISO-8601 with offset. Optional fields include `duties`, `eligibility`, `match_evidence`, `gaps`, `graduation_year`, `salary`, `notes`, `score`, `recommendation`, `posting_id`. Use actual URL and `null` for undisclosed dates/pay.

```json
[{"company":"Example Co","role":"Business Analyst","location":"Example City","source_url":"https://example.org/careers/role-123","source_type":"official_jd","checked_at":"2026-12-02T10:00:00+08:00","open_status":"open","publication_date":null,"deadline":null,"salary":null,"eligibility":"Graduation window pending confirmation"}]
```

Run `python3 scripts/job_ledger.py --ledger /private/jobs.json --input /private/scan.json --changes /private/changes.json`. Entries absent from the current scan stay in the ledger as `not_seen_this_run`; absence from partial coverage is not closure. The script compares `deadline`, `salary`, `eligibility`, `duties`, `open_status`, `graduation_year`, `location` and source fields; an observed change still requires source confirmation. Do not put applicant details in test data or GitHub.
