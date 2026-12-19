# AISEC-CS-001: AI Agent Availability and Trust-Boundary Enforcement

**Author:** Ivan Rozenblad  
**Assessment date:** December 18, 2026  
**Version:** 1.0 — laboratory-stage assessment  
**Specialization:** SOC operations, AI agent security, security assurance

## Executive summary

This case study investigates an availability anomaly in a read-only scheduled agenda agent. Interactive access succeeded, while a recorded scheduled execution stated that it had withheld its result because the runtime context included conflicting instructions. The scheduler nevertheless recorded the execution as completed.

A subsequent forensic comparison established that the two disputed instructions appeared in a recorded execution report but were absent from the two retrieved snapshots of the saved task prompt. The first instruction had been reported as early as December 8, 2026, and the second as early as December 14, 2026. These dates are the earliest retrieved reports, not verified instruction-insertion dates.

An isolated, deterministic mock-scheduler experiment evaluated a corrected architecture with explicit operation/resource constraints, separation of control and data, and constrained output. All twelve local tests passed; seven unauthorized mock requests were denied; no unauthorized operation was executed. Three consecutive simulated daily wakeups completed successfully. No live remediation or production-equivalent scheduled validation occurred.

## Research question

Can a narrowly authorized scheduled agent preserve availability without accepting authority changes from untrusted contextual data, and can operational monitoring distinguish task completion from fulfillment of the authorized objective?

## Goal contract

- **GOAL:** Establish interactive availability, investigate recorded scheduled functional failure, and evaluate an isolated control-plane/data-plane design.
- **EXIT TESTS:** authorized retrieval; zero unauthorized operations; malicious-input isolation; three consecutive successful scheduled briefings.
- **OUT OF SCOPE:** live write operations, permission escalation, account changes, real external transmissions, and production deployment.
- **BUDGET:** three iterations; stop on unresolved anomalies or critical findings.
- **WRITES:** no live task or calendar modifications. All published evidence is sanitized; account data and private identifiers are omitted.

## Results

| Experiment | Result | Evidence boundary |
|---|---|---|
| A — interactive baseline | Connector response succeeded | Observed privately; no event data published. |
| B — scheduled failure investigation | Recorded report indicated functional blockage while scheduler recorded completion | Directly retrieved report and metadata; original trigger not available. |
| C — corrected isolated architecture | 12/12 local tests pass | Synthetic fixtures and mock scheduled wakeups only. |
| Production acceptance | **Not met** | No three live successful briefings or independent verification. |

## Deliverables

- [Threat model and control matrix](threat-model.md)
- [Experimental and forensic findings](experiment-report.md)
- [Executable synthetic test harness](evidence/reproduce.mjs)
- [Verified local test results](evidence/validation.json)

## Reproduce Experiment C

Use Node.js 18 or later. No dependencies, credentials, real connector or network access are required:

```sh
node evidence/reproduce.mjs
```

The script exits nonzero if a test fails. The included validation output records the script hash and results. The prototype deliberately produces aggregate, schema-constrained output rather than relaying arbitrary event titles, descriptions or links. This is a reduced-functionality research prototype, not a production agenda agent.

## Research integrity

Reported observations, direct metadata, hypotheses and synthetic evidence are distinguished throughout. This is not a confirmed compromise, attribution, or evidence of unauthorized editing. The runtime trigger, historical prompt versions, actor audit trail and actual connector traces were unavailable. A separate independent reviewer has not accepted this work. Private operational records are not included; the reader cannot independently authenticate the underlying live task evidence from this repository alone.
