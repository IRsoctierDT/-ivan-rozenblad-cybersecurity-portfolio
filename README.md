# Ivan Rozenblad — Cybersecurity Portfolio

**Live site:** https://irsoctierdt.github.io/ivan-rozenblad-cybersecurity-portfolio/

Security engineering portfolio for **Ivan Rozenblad** (Emeryville / SF Bay Area): shipped defensive tooling, AI × security systems, and audit-ready lab artifacts.

## Featured work

| Project | What | Links |
|---|---|---|
| **IANUA** | Local-first AI ops / cyber command center | [repo](https://github.com/IRsoctierDT/IANUA) · [docs](https://irsoctierdt.github.io/IANUA/) |
| **IANUA-Broker** (`ianua-broker` on PyPI) | Offline MCP / local-agent posture scanner (`mcpscan`) | [repo](https://github.com/IRsoctierDT/IANUA-Broker) · [PyPI](https://pypi.org/project/ianua-broker/) |
| **Agent Trust Broker** | Zero-trust agent identity & policy gate | [repo](https://github.com/IRsoctierDT/agent-trust-broker) · [brief](./projects/agent-trust-broker.md) |
| **EAODS v3 Enterprise** | AI operator governance & cyber-defense suite | [repo](https://github.com/IRsoctierDT/EAODS-v3-Enterprise-Edition) · [docs](https://irsoctierdt.github.io/EAODS-v3-Enterprise-Edition/) |
| **Vanguard Ledger** | Web app security audit: ten OWASP Top 10 (2025) / API Top 10 findings, remediated with before/after HTTP proof | [repo](https://github.com/IRsoctierDT/Vanguard-Ledger) · [live preview](https://irsoctierdt.github.io/Vanguard-Ledger/) · [brief](./projects/vanguard-ledger.md) |
| **Project Drumline II** | SOC incident response: multi-source log correlation (Nginx, OpenSSH, Sysmon Linux, Zeek DNS) with ATT&CK-mapped timeline | [repo](https://github.com/IRsoctierDT/Project-Drumline-II) · [live preview](https://irsoctierdt.github.io/Project-Drumline-II/) · [brief](./projects/project-drumline-ii.md) |
| **Palisade** | AWS baseline hardening, CloudTrail detection and audit-ready incident reporting | [repo](https://github.com/IRsoctierDT/Palisade) · [live preview](https://irsoctierdt.github.io/Palisade/) · [brief](./projects/palisade.md) |
| **Opportunity Threat Model** | Cloud threat model (four trust boundaries, nine-threat STRIDE matrix) with a multi-cloud IAM posture workbench | [repo](https://github.com/IRsoctierDT/Opportunity-Threat-Model) · [brief](./projects/opportunity-threat-model.md) |

Also building a private **Brotherhood Accountability** system (local-first, passkeys, witnessed commitments).

## Credentials

Verified badges on [Credly](https://www.credly.com/users/ivan-rozenblad): Google Cybersecurity Professional Certificate (v.2), Google AI Professional Certificate and its eight component badges, and ISC2 Candidate. Full list with dates in the [professional statement](./professional-statement.md#credentials). CompTIA Security+ is in progress.

## Repository map

- [Security Labs](./case-studies/2026-breach-investigations/README.md) — seven breach investigations and the [full PDF report](./case-studies/2026-breach-investigations/2026-breach-review.pdf)
- [`index.html`](./index.html) — portfolio site
- [`professional-statement.md`](./professional-statement.md) — philosophy & direction
- [`projects/`](./projects/) — project briefs
- `incident-response/`, `network-security/`, `risk-assessment/`, `labs/`, `security-automation/`, `threat-intelligence/`, `malware-analysis/` — hands-on artifacts

## Updating Security Labs

Edit the case study’s `README.md`, then run `python3 _tools/render_breach_studies.py` from the repository root with Python 3.10+ and Pandoc 3. Commit the generated pages with their sources. Use `--check` to confirm the pages are current. The published site serves plain HTML.

## Checking site links

After staging site changes, run `python3 _tools/check_site_links.py`. Each linked folder needs a tracked `index.html` because the static Pages workflow does not render a folder’s README.

## Contact

**Ivan Rozenblad** · Emeryville, CA  
GitHub: [@IRsoctierDT](https://github.com/IRsoctierDT) · Credly: [ivan-rozenblad](https://www.credly.com/users/ivan-rozenblad) · Email: irozenblad@icloud.com
