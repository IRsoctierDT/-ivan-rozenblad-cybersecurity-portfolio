# Deloitte — Reconciling two discovery dates in a payroll incident

**Security lab 05** · Employee data and incident chronology<br>
Ivan Rozenblad · Public evidence review · January 1, 2027

## Executive summary

An intruder accessed internal US payroll data. Deloitte’s sample notice places detection on September 21 and the determination that personal information may have been affected on November 12. The records for Oregon, Delaware and Texas each give **389,450** people overall. December 11 was a disclosure and filing date. ([T3], [F5], [F7], [F1])

## Objective and method

Why do the filings give two discovery dates, and which date best answers when Deloitte first detected the intrusion?

I compared the Delaware and California copies of Deloitte’s letter with the discovery fields in Oregon and Delaware. The letters describe two distinct findings. State records alone do not explain why the agencies used different milestones. ([T3], [T4], [F5], [F7])

## Impact and scope

**Population.** Deloitte described US payroll data and excluded clients and client systems in press statements. Oregon and Delaware each list 389,450 people. Delaware reports 825 residents and Massachusetts records 12,556. Neither local number increases the overall figure. ([T1], [T3], [F5], [F7], [K5])

**Fields.** Depending on the record, names, Social Security numbers, dates of birth, pay information, bank account and routing numbers, and corporate card numbers could be involved. The sample letter excludes card expiration dates and security codes. ([T3], [T4])

## Incident timeline · 2026

| Date | Milestone | Public evidence |
| --- | --- | --- |
| Sep 21 | Detection | The sample letter puts identification of the incident on September 21. Oregon uses this date for discovery. One account reports same-day blocking. ([T3], [F5], [T2]) |
| Sep 22 | Filing field | Oregon’s access range ends September 22. Texas lists September 22 for both start and end. Neither record supplies an access log. ([F5], [F1]) |
| Nov 12 | Scope finding | Deloitte determined that individuals’ information may have been affected. Delaware and Texas use this date for discovery. ([T3], [F7], [F1]) |
| Dec 10 | Internal communication | Reporting describes a leadership email to US staff. ([T2]) |
| Dec 11 | Disclosure | The sample letter, public acknowledgment and Oregon, California and Delaware entries date to December 11. ([T3], [T4], [F5], [F7], [F9]) |
| Dec 12 | State report | Massachusetts recorded 12,556 residents under 2026-2229. Its report date differs from California’s. ([K5], [F9]) |
| Dec 15 | Texas posting | Texas also lists 389,450 overall, including 37,296 in Texas. ([F1], [T1]) |

## Incident response

| Phase | Reported action or finding | Evidence limit |
| --- | --- | --- |
| Detection | The firm says it identified unauthorized payroll access on September 21. The November 12 finding concerns the contents of the files. ([T3], [F5], [F7]) | The first alert is undisclosed. The two milestones fit the different state fields, although the reasons for each filing choice are unknown. |
| Containment | Deloitte said it immediately moved to block access, contained the incident, brought in outside investigators and contacted law enforcement. ([T3], [T4], [F5]) | September 22 also appears in the index. It does not establish continuing access after the reported block. Precise timing is unresolved. |
| Eradication | Deloitte reported blocking further activity and examining files for personal data. ([T3], [T4]) | The entry route, removal of any persistence and results of checks for repeat access have not been established. |
| Remediation | Deloitte reported improvements to security safeguards and offered 24 months of Experian IdentityWorks with identity restoration assistance. ([T3], [T4]) | No specific change to payroll permissions, identity controls or export restrictions was documented in this material. |
| Recovery | Deloitte reported no evidence of publication or misuse at the time of its letter. It arranged identity protection for affected personnel. ([T3], [T4]) | The evidence does not establish a payroll outage, a restoration time or a completed technical review of residual access. |

## Lab result

**52 days** separate September 21 and November 12. Another **29 days** elapsed before the December 11 notice, for **81 days** from identification to notice. Treating all 81 days as attacker access would misstate the evidence. The three identical overall totals represent one reported population. ([T3], [F5], [F7], [F1])

### State filing comparison from BreachLedger

| State | Start | Discovery | Reported | Overall | In state |
| --- | --- | --- | --- | --- | --- |
| CA | Sep 21 | — | Dec 11 | — | — |
| DE | Sep 21 | Nov 12 | Dec 11 | 389,450 | 825 |
| OR | Sep 21 | Sep 21 | Dec 11 | 389,450 | — |
| TX | Sep 22 | Nov 12 | Dec 15 | 389,450 | 37,296 |

A dash indicates a blank field. The [selected filing rows](../evidence/filings.csv) retain the original identifiers and end dates. Repeated overall counts describe the same reported population. Texas dates reflect public posting. ([F1], [F2])

### Proposed validation

I would compare payroll file reads with job responsibilities, examine bulk exports around September 21–22 and verify whether any deposit instructions changed. A closure review should tie the reported access block to session records and subsequent payroll integrity checks.

## Reproduce the review

Run the following command from the repository root with Python 3.10 or later. It reads the bundled records offline. It checks dates and references and compares the state fields without collecting personal information.

```sh
python3 case-studies/2026-breach-investigations/review.py
```

[Timeline](../evidence/timeline.csv) · [Response findings](../evidence/claims.csv) · [Source ledger](../evidence/sources.csv) · [All seven labs and method](../README.md)

## Evidence key

| Source | Where to look |
| --- | --- |
| [F1 · BreachLedger · US statutory filings][F1] | Filing IDs in the 13-row extract, including TX BR-0005615 and BR-0005616 |
| [F2 · BreachLedger · Field definitions][F2] | Data Dictionary & Coverage Notes |
| [F5 · Oregon Department of Justice · Data Security Breaches][F5] | Vagaro, Deloitte LLP and Abbott Cancer Diagnostics rows, including Date Notice Sent |
| [F7 · Delaware Open Data · Data breach notifications][F7] | Vagaro, Inc. and Deloitte LLP, December 2026, total_affected and breach_discovered |
| [F9 · California DOJ · Submitted breach notifications][F9] | December 11 and 21 rows for Abbott Cancer Diagnostics, Kirkland & Ellis, Deloitte and Vagaro |
| [M1 · IsItAHack · Editorial method][M1] | Introduction and How it works |
| [T3 · Deloitte · Individual letter filed in Delaware][T3] | Page 1, What Happened and What We Are Doing |
| [T4 · Deloitte · Redacted California notice][T4] | Pages 1–2, data fields, response, Experian and identity restoration |
| [T1 · IsItAHack · Deloitte claim checks][T1] | c001–c006, c008–c010, c012, c014 |
| [T2 · Keyrook · Deloitte payroll breach][T2] | Opening paragraphs and From intrusion to notification |
| [K5 · Massachusetts OCABR · 2026 breach notification report][K5] | PDF pages 244–245, records 2026-2216 and 2026-2229 |

[F1]: https://raw.githubusercontent.com/harbour-tools/breach-ledger/9e63c8249a76d6cd4bffa3cf0f5792d4defa2291/api/v1/filings.csv
[F2]: https://github.com/harbour-tools/breach-ledger/blob/e60d57677b0bd971b0af7d2fcef14e8b990b1f3f/README.md
[F5]: https://justice.oregon.gov/consumer/databreach/
[F7]: https://data.delaware.gov/resource/dir6-wx8v.json
[F9]: https://oag.ca.gov/privacy/databreach/list
[M1]: https://github.com/primeobsession/isitahack-dot-com/blob/5bd24944449c52b14bbe6895ab91d567114a3929/README.md
[T3]: https://attorneygeneral.delaware.gov/wp-content/uploads/sites/50/2026/12/Deloitte-LLP.pdf
[T4]: https://oag.ca.gov/system/files/Sample%20Consumer%20Notice%201_Redacted.pdf
[T1]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-12-deloitte-us-payroll-data-breach/claims.csv
[T2]: https://github.com/Keyrook-com/keyrook-news-posts/blob/651454b1c9bdd6f2b3b5c79a6c0242cca76f99e9/posts/2026-12-12-deloitte-payroll-breach-social-security-bank-details/index.md
[K5]: https://www.mass.gov/doc/data-breach-report-2026/download
