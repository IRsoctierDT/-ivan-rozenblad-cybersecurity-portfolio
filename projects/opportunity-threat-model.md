# Opportunity Threat Model

**Status:** Complete — threat model and workbench documented  
**Repos:** https://github.com/IRsoctierDT/Opportunity-Threat-Model

A cloud security threat modeling specification paired with an interactive multi-cloud IAM posture workbench. It shows how identity over-privilege, public storage misconfiguration, console drift and standing admin credentials chain together across trust boundaries, and how each link is mitigated.

## Threat model

- Four explicit trust boundaries: public internet and external principals (TB-1), identity and control plane (TB-2), workload, compute and CI/CD (TB-3), data storage and security telemetry (TB-4)
- Nine-threat STRIDE enumeration ranked by Likelihood × Impact (1–25)
- Blast-radius attack path visualization and inherent-to-residual risk deltas

## Workbench

- **Least-privilege IAM:** 90-day permission usage auditing, policy diffs, Terraform HCL remediation export, policy simulation with explicit-deny precedence
- **Multi-cloud normalization:** AWS IAM, GCP IAM and Azure RBAC roles mapped into five canonical privilege tiers
- **Break-glass access:** peer-approved, ticket-bound, time-limited elevation with an exportable approval log
- **S3 inspector:** public ACLs, wildcard bucket policies, missing encryption, versioning and access logging
- **CI/CD policy gates:** Checkov and OPA/Rego checks before merge, plus drift detection
- **Detection and compliance:** CloudTrail anomalies mapped to MITRE ATT&CK; CIS AWS v3.0, SOC 2, ISO 27001 and NIST 800-53 evaluation with CSV/JSON evidence export

## Design tradeoff

All policy evaluation, gate checks and compliance calculations run as a deterministic client-side simulation against modeled state. That keeps the project safe and reviewable without live cloud credentials, at the cost of not ingesting a real organization's inventory.

## Professional relevance

Structured adversarial thinking for cloud environments: trust boundary analysis, STRIDE, quantitative risk ranking, and tying each mitigation back to residual risk.
