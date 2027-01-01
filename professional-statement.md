# Professional Statement — Ivan Rozenblad

**Emeryville, CA** · [GitHub @IRsoctierDT](https://github.com/IRsoctierDT) · irozenblad@icloud.com  
**Targets:** SOC / Detection Engineer · Security Engineer · AI Security Engineer · selective consulting  
**Last updated:** January 2027

## Who I am

I am a cybersecurity practitioner and technology consultant in the San Francisco Bay Area. I came to security through operating real networks and systems and through running my own business — not through a purely academic path — and that still shapes how I build: controls have to be practical, auditable, and maintainable, or they do not survive production.

I work on both sides of the AI/security boundary: using agents to scale defensive operations, and securing the agent and MCP ecosystems that organizations are adopting.

## Philosophy

1. **Defense in depth, least privilege by default.** Design as if a layer will fail. Segment, allow-list, default-deny.
2. **If it is not documented and testable, it is not a control.** Threat models, decision records, CI security gates, reproducible evidence.
3. **Humans approve; machines assist.** Automation may recommend, draft, classify, and prioritize. People authorize irreversible or high-impact actions.
4. **Evidence over assertion.** A claim in this portfolio should point at an artifact a reviewer can check: a test result, a log, a before/after proof, a hash.

## What I can do today

Each line below points at work in this portfolio or a linked repository.

| Domain | Current working knowledge | Evidence |
|---|---|---|
| **Detection & incident response** | Multi-source log correlation (Nginx, OpenSSH, Sysmon for Linux, Zeek DNS), ATT&CK-mapped timelines, pcap analysis, incident reporting | [Project Drumline II](./projects/project-drumline-ii.md) · [`incident-response/`](./incident-response/) · [`network-security/`](./network-security/) |
| **Application security** | OWASP Top 10 (2025) and OWASP API Security Top 10 assessment, remediation, and before/after HTTP verification | [Vanguard Ledger](./projects/vanguard-ledger.md) |
| **Cloud security** | AWS baseline hardening, CloudTrail forensics and detection, STRIDE threat modeling across trust boundaries, IAM posture review | [Palisade](./projects/palisade.md) · [Opportunity Threat Model](./projects/opportunity-threat-model.md) |
| **AI & agent security** | MCP and local-agent posture scanning, agent trust boundaries, scoped agent authority, policy-gated tool use, tamper-evident audit | [IANUA-Broker](./projects/ianua-broker-mcpscan.md) · [Agent Trust Broker](./projects/agent-trust-broker.md) · [`case-studies/ai-agent-trust-boundary/`](./case-studies/ai-agent-trust-boundary/) · [`labs/AI-SEC-001-lab/`](./labs/AI-SEC-001-lab/) |
| **Network security** | Segmented home lab: pfSense, VLANs, Suricata IDS/IPS, DNS filtering, UniFi; Wireshark analysis | [`network-security/`](./network-security/) |
| **Malware analysis (safe-handling fundamentals)** | Isolated detonation workflow, snapshot discipline, static and behavioral triage on benign test samples | [`malware-analysis/`](./malware-analysis/) |
| **Risk & governance** | NIST-aligned risk assessments, audit scoping, control mapping, standard → control → implementation → test traceability | [`risk-assessment/`](./risk-assessment/) · [`labs/target-2013-reference-lab/`](./labs/target-2013-reference-lab/) · [EAODS](./projects/eaods.md) |
| **Secure engineering** | Python tooling shipped with CI quality gates, static analysis, secrets detection, and release automation | [IANUA-Broker](https://github.com/IRsoctierDT/IANUA-Broker) on [PyPI](https://pypi.org/project/ianua-broker/) |

I am still early in my security career. The list above is what I have built and can demonstrate, not a claim of years in a SOC seat.

## What I am building now (Jan 2027)

Flagship work ships under the **IANUA** ecosystem:

- **[IANUA](https://github.com/IRsoctierDT/IANUA)** — local-first AI operations / cyber command center: agentic triage, MITRE ATT&CK mapping, RAG, policy-gated tools, tamper-evident audit, reproducible case studies. Docs: [irsoctierdt.github.io/IANUA](https://irsoctierdt.github.io/IANUA/).
- **[IANUA-Broker](https://github.com/IRsoctierDT/IANUA-Broker)** — offline-by-default MCP / local-agent posture scanner (`mcpscan`), published on PyPI as [`ianua-broker`](https://pypi.org/project/ianua-broker/). Now on the v1.14 line, which adds a per-framework-item compliance scorecard. Docs: [irsoctierdt.github.io/IANUA-Broker](https://irsoctierdt.github.io/IANUA-Broker/).
- **[Agent Trust Broker](https://github.com/IRsoctierDT/agent-trust-broker)** — zero-trust agent identity, scoped short-lived credentials, allow/deny/escalate policy, hash-chained audit; fail-closed reference implementation for privileged tool dispatch.
- **[EAODS v3 Enterprise](https://github.com/IRsoctierDT/EAODS-v3-Enterprise-Edition)** — enterprise AI operator documentation / governance / cyber-defense suite with schema validation and CI gates; its patterns are implemented in Agent Trust Broker and IANUA. Docs: [irsoctierdt.github.io/EAODS-v3-Enterprise-Edition](https://irsoctierdt.github.io/EAODS-v3-Enterprise-Edition/).
- **AppSec supply-chain lab** — dependency and SBOM-oriented detection / remediation practice environment (in progress).

Completed since the last update (Sep 2026):

- **[Project Drumline II](https://github.com/IRsoctierDT/Project-Drumline-II)** — SOC investigation confirming a 96-minute web-to-database intrusion with staged exfiltration, from four correlated log sources.
- **[Vanguard Ledger](https://github.com/IRsoctierDT/Vanguard-Ledger)** — security assessment of a B2B invoicing platform: ten vulnerability classes found and remediated with verifiable proof.
- **[Palisade](https://github.com/IRsoctierDT/Palisade)** — AWS baseline hardening, a CloudTrail forensic dataset, Python log analysis, and a formal incident assessment.
- **[Opportunity Threat Model](https://github.com/IRsoctierDT/Opportunity-Threat-Model)** — cloud threat model with four trust boundaries, a nine-threat STRIDE matrix, and a multi-cloud IAM posture workbench.

## Credentials

**Earned** — each links to its Credly verification page; full wallet on my [Credly profile](https://www.credly.com/users/ivan-rozenblad):

| Credential | Issuer | Issued |
|---|---|---|
| [Google Cybersecurity Professional Certificate (v.2)](https://www.credly.com/badges/d741871d-bd19-4cba-bceb-1caf8fb5a96c/public_url) | Coursera | Nov 15, 2026 |
| [Google AI Professional Certificate](https://www.credly.com/badges/c60b5d1a-da3c-4a5f-a0d4-b7b399feda9f/public_url) | Coursera | Nov 25, 2026 |
| [Google AI for App Deployment](https://www.credly.com/badges/0da63706-bb72-4dcd-9814-1c28341e7311/public_url) | Coursera | Nov 25, 2026 |
| [Google AI for App Building](https://www.credly.com/badges/70439634-f3e2-43b1-9eea-e0ae869a79a3/public_url) | Coursera | Nov 23, 2026 |
| [Google AI for Data Analysis](https://www.credly.com/badges/370b58ae-d564-4c2d-bc5b-893844baaa9e/public_url) | Coursera | Nov 22, 2026 |
| [Google AI for Content Creation](https://www.credly.com/badges/be0efb48-5542-4b7c-a934-5f1653d21fef/public_url) | Coursera | Nov 21, 2026 |
| [Google AI for Research and Insights](https://www.credly.com/badges/a568b11e-6972-4a03-ad16-447e23570e76/public_url) | Coursera | Nov 21, 2026 |
| [Google AI for Writing and Communicating](https://www.credly.com/badges/d09ddb5b-b3a2-4c0e-b50e-526ba5f4c819/public_url) | Coursera | Nov 21, 2026 |
| [Google AI Fundamentals](https://www.credly.com/badges/5a198acb-25ee-4786-a6b0-397a805062cc/public_url) | Coursera | Nov 20, 2026 |
| [Google AI for Brainstorming and Planning](https://www.credly.com/badges/6bec3a0e-704a-4ecc-a8e3-f38e634ce91c/public_url) | Coursera | Nov 19, 2026 |

**Membership:** [ISC2 Candidate](https://www.credly.com/badges/f8151cee-a381-4807-884a-28a45b87c70e/public_url) (issued Apr 28, 2026; current through Apr 30, 2027).

**In progress and planned:**

- **CompTIA Security+** — in progress
- **PCI Professional (PCIP)** — next, with a focus on PCI DSS v4.0.1 scope reduction and Requirement 11 security testing
- **CISSP** — longer-term goal

Alongside certification study I am working through network security, applied cryptography, Python for security, Linux systems, and security for AI/ML systems.

## Where I am headed

**Near term.** A SOC analyst, detection engineering, or security engineering seat where I own defensive tooling and automation, or consulting engagements held to the same bar. To get there:

- Pass Security+, then PCIP
- Turn real breach cases into detection labs with measured results: time to alert, time to scope, false positives on a clean baseline
- Grow real-world adoption of `ianua-broker` / mcpscan as MCP ecosystems change
- Mature Agent Trust Broker toward a default pattern for scoped agent authority
- Finish the supply-chain lab as a portfolio-grade artifact set

**Medium term.** AI security engineering: building and reviewing the controls that let organizations deploy agents without handing them standing, unaudited authority.

**Long term.** Security architecture and leadership — designing programs, not only tools, and being accountable for the risk decisions behind them.

## Contact

**Ivan Rozenblad** · Emeryville, CA  
GitHub: [@IRsoctierDT](https://github.com/IRsoctierDT) · Email: irozenblad@icloud.com  
Credly: [ivan-rozenblad](https://www.credly.com/users/ivan-rozenblad)  
Portfolio: https://irsoctierdt.github.io/-ivan-rozenblad-cybersecurity-portfolio/
