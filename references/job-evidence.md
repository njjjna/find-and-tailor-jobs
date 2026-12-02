# Vacancy evidence and decisions

| Source type | Evidence | Treatment |
| --- | --- | --- |
| `official_jd` | Employer-hosted named role with duties | Consider after eligibility and open-status checks |
| `verified_partner_jd` | Employer-designated partner hosts named role | Consider with attribution |
| `index_only` | Search snippet or listing without full JD | Lead |
| `campaign_only` | Group recruiting plan without named role | Lead |
| `aggregator` | Third-party repost | Lead until official confirmation |

Record `publication_date`, `deadline`, `salary`, `open_status`, `graduation_year`, `location`, `source_url`, `checked_at`, `eligibility` and `duties` separately. Use `null` for unknown pay or dates. An inaccessible page means unverified. For campus roles, check actual graduation date, overseas degree and major where material. For international roles distinguish citizenship from authorization and sponsorship.

Flag hard failures first: license, graduation window, authorization, onsite start, nonnegotiable location or degree. Put unclear cases in `needs_check` and specify the verification needed. Score only full current JDs without a known hard failure. A score prioritizes work; it is not an acceptance probability.

| Component | Maximum |
| --- | ---: |
| Responsibilities backed by evidence | 25 |
| Required/preferred skills with evidence | 20 |
| Degree, graduation and eligibility | 15 |
| Location and work arrangement | 10 |
| Salary fit (unknown receives 0 and remains unknown) | 10 |
| Start date and availability | 10 |
| Stated employer/industry preferences | 10 |

Give evidence for each component. `high` ≥ 80, `consider` 60–79, `low` < 60. Recommend only `high` or `consider` with confirmed eligibility; an unknown hard criterion cannot be overridden by a score.

Report scan timestamp, query groups, employer sites visited, full JDs, leads, inaccessible pages and unchecked targets. When the user gives a coverage target, report completed count and shortfall. Say “no new verified vacancies” only within sources checked.
