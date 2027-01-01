# Abbott Cancer Diagnostics — From a voice phishing incident to patient notification

**Security lab 04** · Health information and social engineering<br>
Ivan Rozenblad · Public evidence review · January 1, 2027

## Executive summary

Abbott dates unauthorized access in Cancer Diagnostics, formerly Exact Sciences, to about June 19. It discovered access on July 8 and later identified voice phishing. Filing indexes report **14,458,982** people overall, including **1,315,174** Texans. The overall figure remains unconfirmed by Abbott in the disclosures reviewed. ([A5], [A6], [A8], [A9])

## Objective and method

Which dates establish discovery, public disclosure and individual notice, and what can be concluded about containment?

I compared Abbott’s three updates and the California notice with Texas filing indexes. Oregon’s initial entry displays 1 and warns that later corrections may be missing. Washington identifies 197,346 residents. I kept these early records separate from the later overall estimate. ([A5], [A6], [F5], [F8], [A9])

## Impact and scope

**Personal and medical information.** The sample letter identifies names and Social Security numbers. Additional fields varied by person and could include contact details, birth dates, financial or tax information, insurance and claims records, diagnoses and treatment details. ([A6])

**Business scope.** Abbott described legacy Exact Sciences systems as separate from its other businesses. It reported no impact on other Abbott systems, manufacturing, lab operations, product availability or patient service. That operational statement leaves the confidentiality loss in scope. ([A5])

## Incident timeline · 2026

| Date | Milestone | Public evidence |
| --- | --- | --- |
| Jun 19 | Approximate start | The sample letter dates unauthorized access to around June 19. California and Texas list this date. ([A6], [A7], [A9]) |
| Jul 8 | Detection | Abbott Cancer Diagnostics discovered the access. The Texas, Oregon and Washington entries share this discovery date. ([A6], [F5], [F8], [F1]) |
| Jul 16 | Disclosure | Abbott issued its initial public statement on the incident. ([A5]) |
| Jul 17 | Filing field | Texas lists July 17 as the breach end. The field gives no details of a successful containment action. ([F1], [A9]) |
| Aug 5 | Scope update | Abbott identified voice phishing and personal or health data. Washington recorded the incident August 5 and Oregon August 6. ([A5], [F5], [F8]) |
| Nov 23 | Data review | Abbott completed manual and automated reviews of the information and people affected. ([A6]) |
| Dec 11 | Notification | Abbott announced individual notifications. California lists the filing that day. ([A5], [F9]) |
| Dec 15 | Texas posting | The Texas posting lists 1,315,174 Texans. The 14,458,982 overall figure comes from filing indexes. ([A8], [A9], [F1]) |
| Dec 17 | Count review | SecurityWeek reported the same overall figure from three filing trackers and said it could not independently verify it. ([A8], [A0]) |

## Incident response

| Phase | Reported action or finding | Evidence limit |
| --- | --- | --- |
| Detection | Abbott identified unauthorized access July 8. Its August update identified voice phishing and distinguished the incident from an encryption malware event. ([A5], [A6]) | The initiating alert and the steps from a phone call to system access remain unknown. |
| Containment | The individual letter says containment began immediately on July 8. Abbott engaged external specialists and notified law enforcement. ([A5], [A6], [A9]) | Abbott gives no isolation method or verified cutoff. The July 17 end date in the Texas index does not establish when containment succeeded. |
| Eradication | Abbott described continuing system monitoring after containment and further investigation. ([A6]) | The available record supplies no removal log, revoked-session inventory or independent check for continued access. |
| Remediation | Abbott said it implemented additional security measures and offered 24 months of Kroll identity monitoring and restoration support. ([A5], [A6]) | The company did not specify the new safeguards or how staff verify requests made by telephone. |
| Recovery | Abbott reported continuity of operations and began notifying individuals after the data review. ([A5], [A6]) | No downtime-based recovery interval can be derived. No final validation of technical recovery was available. |

## Lab result

Approximate start to discovery was **19 days**. Public disclosure followed **8 days** after discovery. Individual notices began **156 days** after discovery, including **18 days** after the review ended. These intervals measure different parts of the response. ([A5], [A6], [F9])

### State filing comparison from BreachLedger

| State | Start | Discovery | Reported | Overall | In state |
| --- | --- | --- | --- | --- | --- |
| WA | — | Jul 8 | Aug 5 | — | 197,346 |
| OR | Jul 8 | Jul 8 | Aug 6 | — | — |
| CA | Jun 19 | — | Dec 11 | — | — |
| TX | Jun 19 | Jul 8 | Dec 15 | 14,458,982 | 1,315,174 |

A dash indicates a blank field. The [selected filing rows](../evidence/filings.csv) retain the original identifiers and end dates. Repeated overall counts describe the same reported population. Texas dates reflect public posting. ([F1], [F2])

### Proposed validation

I would reconcile telephone support records with identity changes and sensitive file access. To validate remediation, I would check for independently verified callbacks on high-risk changes and documented exceptions, then compare the final affected-person list with notice delivery records.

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
| [F8 · Washington · Data breach notifications][F8] | Records 26988 and 26844 in reporting year 2027, both submitted in 2026 |
| [F9 · California DOJ · Submitted breach notifications][F9] | December 11 and 21 rows for Abbott Cancer Diagnostics, Kirkland & Ellis, Deloitte and Vagaro |
| [A5 · Abbott · Cancer Diagnostics incident statement][A5] | July 16 statement and August 5 and December 11 updates |
| [A6 · Abbott · Individual notice filed in California][A6] | Page 1, What Happened, What Information Was Involved and What We Are Doing |
| [A7 · California DOJ · Abbott breach record][A7] | Report sb24-634188, breach date and linked template letter |
| [A8 · SecurityWeek · Abbott’s reported overall count][A8] | Paragraphs on Texas and three regulatory data trackers |
| [A9 · BreachTally · Texas entry BR-0005616][A9] | Texas record, resident count, reported total and breach window |
| [A0 · BreachTally · Texas reporting methodology][A0] | Where the total comes from |

[F1]: https://raw.githubusercontent.com/harbour-tools/breach-ledger/9e63c8249a76d6cd4bffa3cf0f5792d4defa2291/api/v1/filings.csv
[F2]: https://github.com/harbour-tools/breach-ledger/blob/e60d57677b0bd971b0af7d2fcef14e8b990b1f3f/README.md
[F5]: https://justice.oregon.gov/consumer/databreach/
[F8]: https://data.wa.gov/resource/sb4j-ca4h.json?year=2027
[F9]: https://oag.ca.gov/privacy/databreach/list
[A5]: https://www.abbott.com/en-us/corpnewsroom/cancer/abbott-statement-on-cyber-incident-in-cancer-diagnostics-business
[A6]: https://oag.ca.gov/system/files/Exact%20Sciences%20-%20Template%20Notification%20Letter.pdf
[A7]: https://oag.ca.gov/ecrime/databreach/reports/sb24-634188
[A8]: https://www.securityweek.com/abbott-data-breach-reportedly-impacts-14-5-million-people/
[A9]: https://breachtally.com/notice/tx-ag/BR-0005616
[A0]: https://breachtally.com/totals
