# 2026 breach investigations — Seven security labs based on public evidence

Ivan Rozenblad · Incident response and security operations · Reviewed January 1, 2027

[Read the full investigation report (PDF, 20 pages)](2026-breach-review.pdf)

## Executive summary

Abbott, Deloitte and Kirkland & Ellis appear in the December 11 California filings. Their incidents began in June, September and October. I compared each filing with the company’s account to distinguish intrusion, discovery and notification dates. ([F9], [A6], [T3], [K4])

## Case studies

| Lab | Scope of exposure | Response timeline |
| --- | --- | --- |
| [1Password](../1password-2026/README.md) | US account records and private code copied. Vault contents and keys excluded by the vendor. ([P7], [P9]) | November 19 investigation and rollback. The reported 24 minutes start at deployment. ([P7], [P9]) |
| [DoorDash](doordash/README.md) | 273.9 million unique email addresses in a third-party collection. The company did not validate that count. ([D7], [D8]) | November discovery. DoorDash reported stopping access and patching systems by its December 3 disclosure. ([D5], [R1]) |
| [Vagaro](vagaro/README.md) | 16,880,667 people in two state records. The notice describes both encrypted passwords and the key file. ([V3], [F7]) | October 23 detection. December 7 finding on the key. Mandatory two-factor authentication reported for new logins. ([V3], [V5]) |
| [Abbott Cancer Diagnostics](abbott/README.md) | Filing indexes report 14,458,982 people. Abbott identified voice phishing and exposure of personal and health data. ([A5], [A8], [A9]) | July 8 discovery, July 16 public statement and December 11 individual notification. ([A5], [A6]) |
| [Deloitte](deloitte/README.md) | Three filings each list 389,450 people in the US payroll case. Deloitte excluded client systems. ([T3], [F5], [F7], [T1]) | September 21 intrusion identified, November 12 file impact determined, December 11 notice. ([T3], [F5]) |
| [Kirkland & Ellis](kirkland-ellis/README.md) | Impersonation led to file access. Massachusetts reported six residents. The overall population is unknown. ([K4], [K5]) | October 5 incident and December 11 filing. Detection date unknown. ([K3], [F9]) |
| [Cegedim Outsourcing](cegedim/README.md) | SYNLAB confirmed an old support portal download. Some tickets held health information. ([C5], [C6]) | December 10 response. SYNLAB describes isolation, credential resets and restoration. ([C5], [C9]) |

### How to read the counts

Delaware and Oregon each report 16,880,667 people for Vagaro and 389,450 for Deloitte. Abbott’s 14,458,982 is a reported overall figure from filing indexes. DoorDash’s 273.9 million counts unique email addresses. Adding these figures would mix units and could count a person more than once. ([F5], [F7], [A8], [D7])

### What recovery means here

1Password restored a clean service. SYNLAB describes Cegedim restoring the ticketing platform to an earlier state. Abbott reports continuous operations. These are different recovery outcomes. The public records do not establish a date of independently verified technical closure in any of the seven cases. ([P7], [P9], [C5], [A5])

## Evidence and limitations

**Evidence cutoff.** January 1, 2027. I reviewed the supplied 1Password update, Strobes roundup and Hacked.com register directly. I used the roundups to identify claims and checked them against company notices, state records and an affected client’s disclosure. The French accounts are summarized in English. ([P7], [R1], [R2], [C5], [C6])

**Timing.** All incident dates are in 2026. I kept month-only dates when a day was unavailable. Elapsed days exclude the start date. A backup timestamp identifies the state restored. It tells us nothing about how long restoration took. ([C5])

**State records.** The extract preserves 13 rows from the January 1 BreachLedger snapshot. I also inspected the public records of California, Delaware, Oregon, Washington and Massachusetts. Oregon retains initial reports and may omit later corrections. Texas figures in the extract come from indexed filings. A blank field means unknown. ([F1], [F2], [F5], [F7], [F8], [F9], [K5])

**Source quality.** Several documents repeat one underlying account. I used IsItAHack’s AI-assisted research as secondary evidence. The separate 1Password technical appendix was inaccessible. I attribute its more precise timing and technical details to the secondary sources that report them. ([M1], [P2], [P6], [P9])

**Scope.** This review uses public documents. I had no internal alerts or private logs and obtained no stolen data. The independent checks compare published sources and calculations. Proposed validation describes what I would request from an authorized incident response team.

## Reproduce the lab

Run the review from this directory with Python 3.10 or later. It uses the standard library and works offline.

```sh
python3 review.py
```

The script checks that every case covers five response phases and links to identified evidence. It computes elapsed days for dated milestones and groups state filings by reported population and discovery date. It leaves missing values visible. 1Password provides the rollback interval directly. The precise UTC time is from the secondary chronology. ([P9], [P6])

For a separate check, download the [pinned BreachLedger CSV][F1] and pass its local path to the script. The script verifies the file digest, extracts all matching 2026 entries and compares every selected field with the bundled rows. It makes no network requests.

```sh
python3 review.py --snapshot /path/to/filings.csv
```

The full source file contains 4,846 entries. The extract retains the 2026 reports for Vagaro, Deloitte, Kirkland & Ellis and the two index names for Abbott Cancer Diagnostics. The F1 SHA-256 digest is `a27d4fc3c41227e55bd0ba082a3073ac680694c4c8902c4c73b1762384b429b4`.

## Evidence files

| File | Contents |
| --- | --- |
| [Source ledger](evidence/sources.csv) | 42 public records and analyses with links, locators and limitations. A source ID identifies a document, and multiple documents may share one underlying disclosure. |
| [Timeline](evidence/timeline.csv) | 43 dated entries. A slash separates range endpoints. The milestone column distinguishes an event from a publication or a plan. |
| [Response findings](evidence/claims.csv) | 35 findings covering detection, containment, eradication, remediation and recovery. Each includes the evidence limit. |
| [State filing extract](evidence/filings.csv) | 13 aggregate entries. Source record identifiers are retained. No personal records are included. |
| [Intake links](evidence/leads.csv) | All three supplied pages, their review status and the supporting records used for comparison. |
| [Review script](review.py) · [Recorded output](evidence/results.txt) | Offline consistency checks and interval calculations. They cannot independently authenticate an organization’s response. |

[A5]: https://www.abbott.com/en-us/corpnewsroom/cancer/abbott-statement-on-cyber-incident-in-cancer-diagnostics-business
[A6]: https://oag.ca.gov/system/files/Exact%20Sciences%20-%20Template%20Notification%20Letter.pdf
[A8]: https://www.securityweek.com/abbott-data-breach-reportedly-impacts-14-5-million-people/
[A9]: https://breachtally.com/notice/tx-ag/BR-0005616
[C5]: https://www.synlab.fr/alertergpddec2026/
[C6]: https://fr.linkedin.com/posts/cegedim_information-cybers%C3%A9curit%C3%A9-une-vague-mondiale-activity-7537569733718573056-JDj_
[C9]: https://hacked.com/news/cegedim-ivanti-help-desk-data-theft/
[D5]: https://help.doordash.com/en-us/consumers/article/november-2026-security-incident
[D7]: https://haveibeenpwned.com/Breach/DoorDash2026
[D8]: https://www.businessinsider.com/doordash-data-breach-ai-hackers-how-to-check-email-2026-12
[F1]: https://raw.githubusercontent.com/harbour-tools/breach-ledger/9e63c8249a76d6cd4bffa3cf0f5792d4defa2291/api/v1/filings.csv
[F2]: https://github.com/harbour-tools/breach-ledger/blob/e60d57677b0bd971b0af7d2fcef14e8b990b1f3f/README.md
[F5]: https://justice.oregon.gov/consumer/databreach/
[F7]: https://data.delaware.gov/resource/dir6-wx8v.json
[F8]: https://data.wa.gov/resource/sb4j-ca4h.json?year=2027
[F9]: https://oag.ca.gov/privacy/databreach/list
[K3]: https://oag.ca.gov/ecrime/databreach/reports/sb24-634222
[K4]: https://oag.ca.gov/system/files/Sample%20Individual%20Notice%20%2812%2011%2026%29.pdf
[K5]: https://www.mass.gov/doc/data-breach-report-2026/download
[M1]: https://github.com/primeobsession/isitahack-dot-com/blob/5bd24944449c52b14bbe6895ab91d567114a3929/README.md
[P2]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-11-1password-backend-breach/claims.csv
[P6]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-11-1password-backend-breach/timeline.csv
[P7]: https://1password.com/blog/update-on-nov-2026-security-incident
[P9]: https://1password.com/blog/security-incident-root-cause-remediation-nov-2026
[R1]: https://strobes.co/blog/top-data-breaches-of-december-2026/
[R2]: https://hacked.com/breaches/statistics/2026-12/
[T1]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-12-deloitte-us-payroll-data-breach/claims.csv
[T3]: https://attorneygeneral.delaware.gov/wp-content/uploads/sites/50/2026/12/Deloitte-LLP.pdf
[V3]: https://agportal-s3bucket.s3.amazonaws.com/databreach/BreachA44621.pdf
[V5]: https://support.vagaro.com/hc/en-us/articles/60114863147419-Security-Notice-What-to-Know-About-a-Recent-Vagaro-Data-Breach
