# Target 2013 — Phase 2 reference deployment
Author: Ivan Rozenblad | CS-TGT-2013-001 | proposed branch: case-study/target-2013

## Contract
GOAL: demonstrate isolated network and application access policy, baseline, remediation and regression. EXIT: isolation inventory, six connectivity tests, detection events, repeatable evidence. OUT OF SCOPE: production, external networks, real payment data, remote writes. BUDGET: iteration 2 of 3. WRITES: local artifacts only.

## Reproduce
Use a disposable Ubuntu VM in VMware Fusion. Disable its external network adapter after provisioning Python 3, iproute2 and util-linux; take a snapshot. Use the VM console. No host network configuration is modified. Run from this directory:

```bash
set -o pipefail
TARGET_LAB_ISOLATED=yes unshare -Urn python3 lab/run.py | tee evidence/replay.jsonl
```

The program checks for an empty network namespace, creates three endpoint namespaces and veth pairs, starts two local mock HTTP services and a policy gateway, checks routes and runs six assertions. Processes terminate at the end. If unprivileged user namespaces are disabled, stop; do not weaken host security controls. No external connection is needed. The lab uses only Python standard library and Linux tools. Actual run was x86-64; ARM64 replay is pending.

## Evidence and limitations
`evidence/network-run.jsonl` is the original execution output from 2026-12-12 UTC. The data is simulated, the network activity is real. Six expected connectivity outcomes observed; four namespaces had no default IPv4 route. Gateway events matched DET-02 and DET-03; this is application decision telemetry, not IDS or firewall packet telemetry. Direct access was unreachable in both phases because no endpoint default route was configured. This does not demonstrate a changed routed firewall policy. The gateway assigns vendor role by topology, not authenticated identity. No MFA, account revocation, vulnerability scan, Suricata or real PCI assessment executed. No local Mac or VMware changes made. No independent verifier. Formal acceptance FAIL.

## Next deployment gate
In a dedicated disposable ARM64 Ubuntu router VM with three host-only isolated segments, use a supported Linux firewall (nftables) rather than assuming pfSense x86 images run on Apple Silicon. Verify no external uplink, then configure IPv4 forwarding and default-deny interzone rules with explicit business allow, logging, and return traffic. Test direct routed business and mock CDE access before/after, including IPv6 policy. Integrate Suricata and a local identity provider with unique accounts, MFA and time-limited vendor access. Record actual configs, logs, scan scope and repeat results. Do not claim requirements met before testing.
