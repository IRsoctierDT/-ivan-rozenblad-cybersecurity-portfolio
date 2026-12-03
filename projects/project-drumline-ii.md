# Project Drumline II

**Status:** Complete — incident analysed and reported  
**Repos:** https://github.com/IRsoctierDT/Project-Drumline-II  
**Live preview:** https://irsoctierdt.github.io/Project-Drumline-II/

SOC incident response and automated log analysis built around a multi-stage Linux web-to-database intrusion (`INC-2026-0419`). Multi-source correlation confirms a 96-minute intrusion with 14.8 MB of staged exfiltration.

## Scenario

A DMZ web host is compromised and the attacker moves laterally to an internal database. Evidence is spread across four log sources that tell the story only when read together.

## Tools and sources

Nginx access logs, OpenSSH `auth.log`, Sysmon for Linux JSON telemetry, Zeek DNS logs; Python 3 (standard library only); React + TypeScript dashboard.

## Methodology

- Deterministic MITRE ATT&CK signatures plus Shannon-entropy heuristics for DNS tunnelling (`scripts/log_analyzer.py`)
- Correlation of all sources into a single kill-chain timeline
- SHA-256 chain-of-custody hashing of raw evidence and generated Markdown incident reports (`scripts/report_generator.py`)
- Incident report and chain-of-custody templates aligned with NIST SP 800-61 Rev. 2, ISO/IEC 27035 and SOC 2 CC7.4
- Dashboard with timeline replay, raw-evidence inspection, and executive versus technical report modes

## Design tradeoffs

Explainable, dependency-free detection that runs on a locked-down forensic host, accepted at the cost of sensitivity to novel obfuscated payloads. File-based ingestion keeps reviews portable but is not a substitute for a SIEM at scale.

## Professional relevance

Tier 1–2 SOC triage, cross-source log correlation, evidence handling, and incident reporting for both technical and executive audiences.
