# DoorDash — What the 273.9 million figure measures

**Security lab 02** · Data exposure and incident notification<br>
Ivan Rozenblad · Public evidence review · January 1, 2027

## Executive summary

DoorDash reported unauthorized access to contact and delivery information in 2026. The 273.9 million figure comes from Have I Been Pwned (HIBP), which counted unique email addresses in a collection attributed to the incident. A spokesperson reportedly declined to validate that count. The number of people affected remains unresolved. ([D5], [D7], [D8])

## Objective and method

Can the reported activity window establish the date of compromise, and can the address count establish the number of victims?

I compared the two DoorDash help pages, HIBP’s entry and Business Insider’s exchange with a spokesperson. I checked the conflicting descriptions of the access period in the press coverage. ([D5], [D6], [D7], [D8], [D1], [D0])

## Impact and scope

**Customers.** Potentially exposed fields included names, phone numbers, email addresses, delivery addresses and drop-off locations. Location details could make a fraudulent delivery message convincing. ([D5])

**Couriers.** DoorDash described a smaller group of Dashers whose delivery counts, first delivery dates or referral bonus amounts may have been accessed. The company excluded passwords, payment card details, full bank account details and government identification numbers. ([D5], [D6])

## Incident timeline · 2026

| Date | Milestone | Public evidence |
| --- | --- | --- |
| Oct 22–Nov 25 | Reported activity | A customer email described this range. Coverage differs on whether it describes probing or access to records throughout the period. ([D1], [D0]) |
| November | Detection | DoorDash said it discovered unauthorized access during November. The help pages give no day. ([D5], [D6]) |
| Dec 3 | Disclosure | Public guidance described the response. DoorDash reported direct notices to affected users and a call center. ([D5], [R1], [D0]) |
| Dec 7 | External estimate | HIBP added a collection described as approximately 273.9 million distinct email addresses. ([D7]) |
| Dec 8 | Scope update | Business Insider reported that DoorDash declined to validate HIBP’s figures. ([D8]) |

## Incident response

| Phase | Reported action or finding | Evidence limit |
| --- | --- | --- |
| Detection | DoorDash attributed the activity to intruders using automated AI tools and reported discovery in November. ([D5], [D6]) | No alert, initial access method, affected component or role for those tools was specified. |
| Containment | DoorDash said it shut down the unauthorized access, began an investigation, engaged outside specialists and contacted police. ([D5], [D6]) | The accounts provide no technical cutoff time. November 25 is the end of the reported activity window. |
| Eradication | The company described closing the access path and patching affected systems. ([D5]) | No public inventory identifies accounts, tokens or persistence mechanisms removed. |
| Remediation | DoorDash says it closed the vulnerability, patched affected systems and continues to monitor them. ([D5]) | No patch identifier, weakness, coverage test or date for the change was supplied. |
| Recovery | DoorDash reported direct notifications, dedicated phone support and continued monitoring. It reported no evidence of harm from misuse at that point. ([D5], [D6]) | No recovery test, end of monitoring or independently verified end to unauthorized access was available. |

## Lab result

**4 days** elapsed between disclosure and the HIBP entry. HIBP labels the collection as allegedly obtained in the incident. One person can use several addresses, and several people can share one. The figure cannot establish how many people were affected or notified. ([D7], [D8], [R1])

### Proposed validation

I would reconcile the provider’s affected account identifiers against notice deliveries, with separate counts for addresses, accounts and people. I would compare data reads before and after the patch to establish when abnormal access stopped. No leaked contact list is needed for this review.

## Reproduce the review

Run the following command from the repository root with Python 3.10 or later. It reads the bundled records offline. It checks dates and references and compares the state fields without collecting personal information.

```sh
python3 case-studies/2026-breach-investigations/review.py
```

[Timeline](../evidence/timeline.csv) · [Response findings](../evidence/claims.csv) · [Source ledger](../evidence/sources.csv) · [All seven labs and method](../README.md)

## Evidence key

| Source | Where to look |
| --- | --- |
| [R1 · Strobes · Top data breaches of December 2026][R1] | At a glance and individual sections 1–3 |
| [D5 · DoorDash · Consumer security notice][D5] | What you need to know, How we’re responding and account safety questions |
| [D6 · DoorDash · Dasher security notice][D6] | What data was accessed and Was my sensitive information accessed |
| [D7 · Have I Been Pwned · DoorDash (2026)][D7] | Breach Overview and What Happened |
| [D8 · Business Insider · DoorDash breach notification][D8] | Spokesperson’s response on HIBP figures and notice criteria |
| [D1 · VERIS Community Database · Issue 24736][D1] | Description quoting CBC and customer email |
| [D0 · BleepingComputer · DoorDash notification coverage][D0] | Opening paragraphs on the October 22 to November 25 window |

[R1]: https://strobes.co/blog/top-data-breaches-of-december-2026/
[D5]: https://help.doordash.com/en-us/consumers/article/november-2026-security-incident
[D6]: https://help.doordash.com/en-us/dashers/article/dx-november-2026-security-incident
[D7]: https://haveibeenpwned.com/Breach/DoorDash2026
[D8]: https://www.businessinsider.com/doordash-data-breach-ai-hackers-how-to-check-email-2026-12
[D1]: https://github.com/vz-risk/VCDB/issues/24736
[D0]: https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/
