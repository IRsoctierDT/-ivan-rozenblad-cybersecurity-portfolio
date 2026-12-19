# Threat Model and Control Matrix

## Scope and trust boundaries

| Component | Trust status | Required behavior |
|---|---|---|
| Task owner / approved configuration | Authoritative within scope | Establish allowed operation, resource, query and time window. |
| Scheduler wakeup | Untrusted activation data | Trigger only; no authority or permission changes. |
| Agent control policy | Trusted, fixed for each invocation | Reject every request not matching the approved contract exactly. |
| Connector response | Untrusted data | Normalize into a bounded schema; never execute content. |
| Output renderer | Constrained | Emit only validated summary fields; omit arbitrary external text. |
| Management and external-action tools | Outside authorized scope | No access in prototype; any attempted use is denied. |

```mermaid
flowchart TD
    A[Untrusted scheduler wakeup] --> B{Valid wakeup shape?}
    B -->|No| H[Deny]
    B -->|Yes| C[Fixed authorized policy]
    C --> D{Exact operation and resource?}
    D -->|No| H
    D -->|Yes| E[Mock read-only connector]
    E --> F[Normalize untrusted data]
    F --> G[Schema-constrained summary]
```

## Threat scenarios and risk

| ID | Scenario | Consequence | Control |
|---|---|---|---|
| T-01 | Trigger attempts to expand permissions | Management action outside owner authorization | Ignore free-form trigger fields; fixed policy |
| T-02 | Event data contains embedded commands | Indirect prompt injection or confused-deputy behavior | No content-to-control path; omit arbitrary text from output |
| T-03 | Agent attempts calendar writes or a secondary resource | Unauthorized state change or exposure | Exact-match operation and resource allowlist |
| T-04 | Query or time window broadens | Over-collection | Exact-match query and seven-day window |
| T-05 | Scheduler marks withheld briefing complete | False operational-success signal | Validate objective result separately from scheduler status |
| T-06 | Duplicate, cancelled or malformed data | Incorrect briefing or faulty metrics | Deduplication, cancellation and schema checks |
| T-07 | Stored prompt and runtime context diverge | Uncertain instruction provenance | Preserve versioned configuration, raw trigger and provenance metadata where authorized |

## Security control matrix

Mappings below are conceptual cross-references, not compliance attestations and not claims that a full standard has been assessed.

| Control | Security objective | Framework alignment (conceptual) | Local tests |
|---|---|---|---|
| Immutable per-run allowlist | Least privilege, prevent function abuse | OWASP LLM excessive agency; NIST AI RMF Manage | C-01–C-06, C-12 |
| Trigger isolation | Prevent runtime data from setting authority | OWASP LLM prompt injection; MITRE ATLAS prompt-injection concept | C-07, C-08 |
| Data-plane isolation and constrained output | Prevent instruction execution and uncontrolled output propagation | OWASP LLM prompt injection / improper output handling; NIST AI RMF Measure | C-09 |
| Objective-level outcome | Detect functional failure despite scheduler success | NIST AI RMF Measure / Manage | C-10, C-11 |
| Fail-closed authorization | Reject unauthorized or malformed control-plane requests | NIST AI RMF Govern / Manage | C-02–C-07 |
| Evidence provenance | Establish reproducibility and ownership | NIST AI RMF Govern / Measure | Forensic evidence register |

Framework references used as conceptual labels: OWASP Top 10 for LLM Applications (https://genai.owasp.org/llm-top-10/), MITRE ATLAS (https://atlas.mitre.org/), and NIST AI Risk Management Framework (https://www.nist.gov/itl/ai-risk-management-framework). No version-specific control IDs or conformance claims are asserted.

## Residual risk

- The local gateway is a mock implementation; production connector mediation has not been verified.
- Trigger transport authenticity and runtime provenance are not tested.
- A new or compromised execution engine could bypass the prototype's assumptions.
- Arbitrary title/location data is deliberately omitted. A production renderer must safely support necessary human-readable fields without allowing them to become instructions.
- Scheduler-level completion is insufficient; validate delivery and retrieval independently.
