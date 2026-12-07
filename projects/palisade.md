# Palisade

**Status:** Complete — baseline, dataset and tooling documented  
**Repos:** https://github.com/IRsoctierDT/Palisade  
**Live preview:** https://irsoctierdt.github.io/Palisade/

AWS cloud hardening baseline and Python log-analysis toolkit: establish verifiable account controls, then generate structured, audit-ready incident reports from CloudTrail telemetry.

## Hardening baseline

Seven controls mapped to the CIS AWS Foundations Benchmark v3.0:

1. Account provisioning with segregated billing, operations and security contacts
2. Root account MFA and removal of root access keys
3. IAM least privilege with MFA condition enforcement
4. Multi-region CloudTrail with log file validation and KMS encryption
5. CloudWatch and AWS Budgets billing alerts
6. Account-level S3 Block Public Access plus explicit IAM deny guardrails
7. Evidence and decision documentation for audit readiness

## Detection and reporting

- `scripts/analyze_logs.py` — deterministic CloudTrail detection and triage
- `scripts/generate_report.py` — Jinja2 rendering of incident and hardening-audit reports
- `data/sample_cloudtrail_logs.json` — 20-event multi-stage CloudTrail dataset
- `policies/` — public-S3 deny policy and MFA-enforced least-privilege auditor policy
- `docs/` — hardening guide with decision log, and a completed sample incident report (INC-2026-0412)

## Professional relevance

Cloud security fundamentals executed end to end: preventive guardrails, detective logging, and incident documentation in the format an auditor expects.
