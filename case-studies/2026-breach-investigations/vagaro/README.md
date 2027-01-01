# Vagaro — Why the key file changed the response

**Security lab 03** · Credential exposure and identity recovery<br>
Ivan Rozenblad · Public evidence review · January 1, 2027

## Executive summary

Vagaro’s notice says the intruder acquired encrypted login passwords and a file containing the key that could decrypt them. Vagaro treated the passwords as readable. As of its December 21 letter, monitoring had found no evidence of decryption, use or other misuse. Delaware and Oregon records each list **16,880,667** affected people. ([V3], [F7], [F5])

## Objective and method

When did Vagaro establish that the key was exposed, and which records support the reported population?

I compared the Washington regulator letter, the individual notice filed in Delaware, Vagaro’s public FAQ and the state records. The individual notice describes a file containing login credentials. The Washington letter explicitly identifies a file containing the decryption key. ([V3], [V4], [V5], [F7], [F8])

## Impact and scope

**Scope.** Potentially acquired information included names, dates of birth, usernames, email addresses and Vagaro login credentials. The notice excluded payment card numbers, bank account numbers, Social Security numbers and driver’s license numbers. ([V3], [V4])

**Count.** A December 25 analysis could not confirm the overall figure. The Delaware and Oregon registers now directly support it. Washington’s 71,910 and Delaware’s 100,788 residents are state counts within the reported population. ([V2], [F5], [F7], [F8])

## Incident timeline · 2026

| Date | Milestone | Public evidence |
| --- | --- | --- |
| Oct 23 | Detection | Vagaro identified suspicious network activity. Its investigation placed the unauthorized access on the same day. ([V3], [F8]) |
| Dec 7 | Scope finding | At the conclusion of its investigation, Vagaro determined the key file had also been obtained. It identified the Washington population. ([V3]) |
| Dec 18 | Public notice | Vagaro’s support notice carries a December 18 timestamp. It describes repairs and mandatory two-factor authentication for new logins. ([V5], [R2]) |
| Dec 21 | Reporting | The Washington letter is dated December 21. California, Oregon and Washington index entries carry that date. ([V3], [F5], [F8], [F9]) |
| Dec 21–30 | Planned notification | Vagaro scheduled email and text notices in stages because of call center constraints, with substitute notice for people without contact details. ([V3]) |
| Dec 22 | Reporting | Delaware’s record repeats Oregon’s total of 16,880,667 people. ([F7], [F5]) |

## Incident response

| Phase | Reported action or finding | Evidence limit |
| --- | --- | --- |
| Detection | Vagaro saw suspicious network activity on October 23. Its letter says the intruder used AI tools. ([V3], [V5]) | The letter supplies no precise signal, detection time, tool identity or entry mechanism. |
| Containment | Vagaro said it stopped the access and notified law enforcement. Washington records zero days to identify and contain the event. ([V3], [V5], [F8]) | Zero days means the same calendar day. The register supplies no elapsed minutes or blocking method. |
| Eradication | Vagaro described continued monitoring for misuse. ([V3], [V4]) | Published records reviewed here do not establish session invalidation, rotation of the exposed key or forced reset coverage. |
| Remediation | Vagaro reported system repairs and mandatory two-factor authentication for new logins. It urged users to change their Vagaro password and any reused copies. ([V3], [V4], [V5]) | That requirement addresses future logins. It leaves the status of existing sessions, exposed passwords and storage changes unresolved. |
| Recovery | Vagaro reported ongoing monitoring, phased outreach and no evidence of misuse as of its Washington letter. ([V3], [V5]) | A later all-clear, notification delivery counts and independent verification of account recovery were unavailable. |

## Lab result

**45 days** elapsed from detection to the key-file finding and **59 days** to the Washington letter. The December 7 finding does not date the theft of the key. The state records support a single reported total of **16,880,667**. ([V3], [F5], [F7], [F8])

### State filing comparison from BreachLedger

| State | Start | Discovery | Reported | Overall | In state |
| --- | --- | --- | --- | --- | --- |
| CA | Oct 23 | — | Dec 21 | — | — |
| OR | Oct 23 | Oct 23 | Dec 21 | 16,880,667 | — |
| WA | Oct 23 | Oct 23 | Dec 21 | — | 71,910 |
| DE | Oct 23 | Oct 23 | Dec 22 | 16,880,667 | 100,788 |

A dash indicates a blank field. See the [selected filing rows](../evidence/filings.csv) for the identifiers and end dates. ([F1], [F2])

### Proposed validation

I would request records showing the old key’s retirement, a count of affected accounts with new passwords, invalidation of prior sessions, and the share of new logins actually covered by two-factor authentication. Key rotation alone cannot recall copies already taken.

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
| [F8 · Washington · Data breach notifications][F8] | Records 26988 and 26844 in reporting year 2027, both submitted in 2026 |
| [F9 · California DOJ · Submitted breach notifications][F9] | December 11 and 21 rows for Abbott Cancer Diagnostics, Kirkland & Ellis, Deloitte and Vagaro |
| [M1 · IsItAHack · Editorial method][M1] | Introduction and How it works |
| [R2 · Hacked.com · December 2026 data breach report][R2] | Disclosures by date, December 11, 12 and 18 |
| [V3 · Vagaro · Washington attorney general letter][V3] | Pages 1–2, discovery, key file, monitoring, two-factor authentication and staged notice |
| [V4 · Vagaro · Individual notice filed in Delaware][V4] | Page 1, What Happened, What We Are Doing and What You Can Do |
| [V5 · Vagaro · Security notice and customer FAQ][V5] | Opening summary, response steps and password guidance |
| [V2 · IsItAHack · Vagaro claim checks][V2] | c001–c012 |

[F1]: https://raw.githubusercontent.com/harbour-tools/breach-ledger/9e63c8249a76d6cd4bffa3cf0f5792d4defa2291/api/v1/filings.csv
[F2]: https://github.com/harbour-tools/breach-ledger/blob/e60d57677b0bd971b0af7d2fcef14e8b990b1f3f/README.md
[F5]: https://justice.oregon.gov/consumer/databreach/
[F7]: https://data.delaware.gov/resource/dir6-wx8v.json
[F8]: https://data.wa.gov/resource/sb4j-ca4h.json?year=2027
[F9]: https://oag.ca.gov/privacy/databreach/list
[M1]: https://github.com/primeobsession/isitahack-dot-com/blob/5bd24944449c52b14bbe6895ab91d567114a3929/README.md
[R2]: https://hacked.com/breaches/statistics/2026-12/
[V3]: https://agportal-s3bucket.s3.amazonaws.com/databreach/BreachA44621.pdf
[V4]: https://attorneygeneral.delaware.gov/wp-content/uploads/sites/50/2026/12/Vagaro-Individual-Notice-Template.pdf
[V5]: https://support.vagaro.com/hc/en-us/articles/60114863147419-Security-Notice-What-to-Know-About-a-Recent-Vagaro-Data-Breach
[V2]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-12-vagaro-booking-data-breach/claims.csv
