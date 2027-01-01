# 1Password — How unreviewed code reached a production service

**Security lab 01** · Software delivery and identity security<br>
Ivan Rozenblad · Public evidence review · January 1, 2027

## Executive summary

In November 2026 an intruder copied private source code and used 1Password’s release process to deploy an unauthorized change to one US backend service. That service could read customer account records. 1Password says the intruder copied some of those records and could not access vault contents or the keys protecting them. ([P7], [P9])

## Objective and method

Where did the normal review process fail, what could the service read, and how much of the response can we time?

I compared 1Password’s November 25 notice with its December 17 root cause report. The company based its vault assessment on a review of access logs, the intruder’s activity and the malicious code. Its published report does not include those underlying logs. ([P7], [P9])

I reviewed [1Password’s November notice][P7] and [December root cause report][P9] directly. The separate technical appendix was unavailable. I used secondary reporting for the precise rollback timestamp, deployment count and table names. ([P2], [P5], [P6])

## How the release reached production

### 1. A personal device connected to a work device

A developer ran a fraudulent recruiter’s coding exercise on a personal computer. An SSH connection led to a corporate Linux device without the full security tooling. 1Password dates the theft of the GitHub command-line OAuth token to November 14–17. I retained that interval because the more specific November 14 date comes from a secondary account. ([P9], [P4], [P5])

### 2. The release had a separate approval path

A workflow on an unreviewed branch could read repository secrets. Secondary reports describe exposed GitHub App keys with write access, five pushes in 21 minutes and three successful deployments. The company confirms that a release tag could select code that had skipped pull-request approval. Release automation then deployed it. ([P9], [P2], [P5])

### 3. The service already had read access

1Password confirmed a partial download from two tables. Technical accounts identify users and file_references and say the service used its existing permissions and download mechanism. A review limited to new database logins could miss reads by an existing service identity. ([P9], [P2], [P5])

## Impact and scope

**Copied account data.** Names, email addresses, user and account identifiers, creation dates, public keys, Secure Remote Password parameters and verifiers, permissions, status, language and some file references were in scope. File references identify associations with vault items. They excluded filenames and file contents. No row count or customer total was disclosed in these sources. ([P7], [P9], [P2])

**Two qualifications.** The first notice included last sign-in times. A secondary account of the technical analysis limits these to records dating to early 2023 or earlier. Some invitation, provisioning or recovery links contained exposed tokens. 1Password says an additional check was required and it saw no evidence of account takeover using provisioning tokens. ([P7], [P9], [P2])

**Vendor’s stated limits.** The affected environment was 1Password.com. The vendor excluded other regions, vault contents, vault keys, client applications and browser extensions. It reported no customer data modification and advised customers to watch for unexpected invitations and recovery messages. ([P7], [P9])

## Incident timeline · 2026

| Date | Milestone | Public evidence |
| --- | --- | --- |
| Nov 14 | Initial access | A developer ran the fraudulent recruitment exercise on a personal device. ([P9]) |
| Nov 14–17 | Credential exposure | The GitHub token was taken during this interval. The exact time remains uncertain. ([P9], [P4]) |
| Nov 17 | Source access | The intruder downloaded private source code using the stolen token. ([P9]) |
| Nov 19 | Detection | 1Password began investigating indications of unauthorized use of a corporate GitHub account. ([P7]) |
| Nov 19 | Data access | An unauthorized version of one production service went live and copied account records. The order relative to the first alert is unresolved. ([P9]) |
| Nov 19 · 14:11 UTC | Containment | 1Password reports a rollback 24 minutes after deployment and a release freeze. The UTC time comes from a secondary chronology. ([P9], [P6]) |
| Nov 25 | Disclosure | 1Password described the intrusion, clean service restoration and work on infrastructure credentials. ([P7]) |
| Nov 26 | Follow-up | Last reported evidence of an unauthorized attempt. A successful return has not been established. ([P9]) |
| Dec 1 | Notification | The vendor reported it had finished notifying affected customers. ([P7]) |
| Dec 17 | Remediation review | 1Password marked its investigation complete and published the root cause report. CrowdStrike’s independent validation was ongoing. ([P7], [P9]) |

## Incident response

| Phase | Reported action or finding | Evidence limit |
| --- | --- | --- |
| Detection | The investigation began November 19 after signs of corporate GitHub account compromise. ([P7], [P9]) | The initial detector, alert text, recipient and alert time are undisclosed. Time to detect cannot be calculated. |
| Containment | 1Password dates rollback, suspension of deployments, disabling the compromised account and revocation of the stolen token to November 19. ([P7], [P9], [P6]) | The 24 minutes measure live deployment to rollback. The interval excludes the earlier source access and gives no end time for all access. |
| Eradication | 1Password reported removing access created by the intruder and rotating or revoking all potentially exposed internal credentials. Its investigation found an attempted return on November 26. ([P7], [P9]) | The public material lacks a credential inventory, per-key completion times and a full check for remaining access. |
| Remediation | 1Password blocked inbound remote access, required full security tooling for sensitive Linux access and reserved release tags for approved automation. It restricted publishing credentials by job and repository to reviewed code and lengthened email codes from six digits to ten alphanumeric characters. ([P7], [P9]) | It also reported removing overly broad roles, protecting long-lived release tokens and adding detections for changes to rules, environments and repository secrets. The dates of individual changes are unavailable. |
| Recovery | The vendor restored a clean build, reported normal operations and finished notices December 1. Its own investigation was complete by December 17. ([P7], [P9]) | No final independent validation report was available in the reviewed material. The last reported attempt gives no date for a subsequent all-clear. |

## Lab result

The investigation began **6 calendar days** before public disclosure. Notifications finished another **6 days** later. The reported **24 minutes** run from deployment to rollback. The sources give no time for the first alert or the end of all unauthorized access. ([P7], [P9])

### Proposed validation

I would match each production build identifier to its approved commit, tag creator and publishing job. Then I would compare service reads and downloads with the pre-release baseline. To close the case I would want the first alert, a clean build record, evidence that every exposed credential was retired, and a documented follow-up period without unexplained deployments or exports.

## Reproduce the review

Run the following command from the repository root with Python 3.10 or later. It reads the bundled records offline. It checks dates and references and compares the state fields without collecting personal information.

```sh
python3 case-studies/2026-breach-investigations/review.py
```

[Timeline](evidence/timeline.csv) · [Response findings](evidence/claims.csv) · [Source ledger](evidence/sources.csv) · [All seven labs and method](../2026-breach-investigations/README.md)

## Evidence key

| Source | Where to look |
| --- | --- |
| [M1 · IsItAHack · Editorial method][M1] | Introduction and How it works |
| [P7 · 1Password · November incident update][P7] | Latest updates through December 17, What happened, What information was affected and What we’ve done |
| [P9 · 1Password · Root cause and remediation][P9] | Summary, What happened, What was taken, What we learned and What we changed |
| [P2 · IsItAHack · 1Password claim checks][P2] | c001–c012, c020–c024, c026–c031 |
| [P6 · IsItAHack · 1Password event chronology][P6] | t001, t002, t004, t007–t012 |
| [P5 · Bharathvaj Ganesan · From a Fake Job to Prod][P5] | The chain and The gaps |
| [P4 · cheverebe · CI/CD and Git repository security lessons][P4] | What happened, Root causes, control notes on lines 67, 92, 154 and 160 |

[M1]: https://github.com/primeobsession/isitahack-dot-com/blob/5bd24944449c52b14bbe6895ab91d567114a3929/README.md
[P7]: https://1password.com/blog/update-on-nov-2026-security-incident
[P9]: https://1password.com/blog/security-incident-root-cause-remediation-nov-2026
[P2]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-11-1password-backend-breach/claims.csv
[P6]: https://raw.githubusercontent.com/primeobsession/isitahack-dot-com/5bd24944449c52b14bbe6895ab91d567114a3929/data/incidents/2026-11-1password-backend-breach/timeline.csv
[P5]: https://github.com/bharathvaj-ganesan/bharathvaj.com/blob/372151eb7c3ee0a7c0e0bc96aa9e899521116f48/src/data/blog/_2026/1password-incident-rca.md
[P4]: https://github.com/cheverebe/cicd-git-security-lessons/blob/67edceb2cfe5902d2efe45ea9a8f864ff6522f7d/README.md
