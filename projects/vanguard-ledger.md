# Vanguard Ledger

**Status:** Complete — audit and remediation documented  
**Repos:** https://github.com/IRsoctierDT/Vanguard-Ledger  
**Live preview:** https://irsoctierdt.github.io/Vanguard-Ledger/

End-to-end security assessment of a multi-tenant B2B invoicing and finance portal (TypeScript, React, Express, SQLite). Ten vulnerability classes spanning the OWASP Top 10 (2025) and OWASP API Security Top 10 are taken from discovery through remediation and live HTTP verification.

## Scenario

A B2B invoicing platform holding tenant financial data, assessed as an application security engagement: find the root causes, fix them with production-grade patterns, and prove each fix.

## Findings

| ID | Finding | Severity |
|---|---|---|
| VULN-01 | SQL injection in invoice search | Critical |
| VULN-02 | Broken object level authorization (IDOR) | Critical |
| VULN-03 | Mass assignment and privilege escalation | High |
| VULN-04 | Stored XSS in invoice notes, missing CSP | High |
| VULN-05 | Unsigned token forgery, unsalted hashing | High |
| VULN-06 | Path traversal and webhook SSRF | Medium |
| VULN-07 | Permissive CORS reflection, exposed debug config | High |
| VULN-08 | Unverified webhook payloads, unpinned plugin integrity | High |
| VULN-09 | CRLF log injection, token leakage, missing alerting | Low |
| VULN-10 | Fail-open authorization exception, error leakage | Medium |

## Remediation

Parameterized prepared statements, strict Zod request schemas (allowlisted properties), tenant-scoped authorization on every object access, scrypt password hashing with HMAC-SHA256 constant-time token verification, Helmet security headers and CSP, rate limiting, canonical path confinement and SSRF guards, fail-closed error handling.

## Evidence

One audit report per finding under `docs/vulnerabilities/`, plus a live exploit-and-fix lab that replays real requests against an isolated in-memory database so a reviewer can compare the vulnerable baseline with the remediated build.

## Professional relevance

Application security assessment, secure code review, and remediation verification — the working loop of an AppSec or security engineering role.
