# Labs

Hands-on technical labs demonstrating practical security and tooling skills. Each lab is a
self-contained folder with its own `README.md`, and (where relevant) `screenshots/` and
`artifacts/` subfolders.

| Lab | Focus | Status |
|---|---|---|
| [secure-query-lab](./secure-query-lab/) | SQL filtering for log investigation (`AND`/`OR`/`NOT`/`LIKE`) | ✅ Validated on Linux with reproducible data — macOS re-run pending |
| [linux-permissions-lab](./linux-permissions-lab/) | Linux file permissions & least privilege with `chmod` | ✅ Validated — access tested from three accounts |
| [jython-installation-validation](./jython-installation-validation/) | Jython (Python on the JVM) install & environment validation | ✅ Validated on Linux and macOS |
| [AI-SEC-001-lab](./AI-SEC-001-lab/) | Offline policy model for a suspected prompt-injection / availability incident in a scheduled AI agent | ⚠️ Reproducible; reviewed and revised with adversarial verification; 3 weaknesses open; security acceptance pending |
| [eicar-analysis-lab](../malware-analysis/eicar-analysis-lab/) | Malware-analysis pipeline on the harmless EICAR test file: emulation, tested YARA and Sigma rules (lives under `malware-analysis/`) | ✅ Validated on Linux — macOS re-run pending |
| [dropper-simulation-lab](../malware-analysis/dropper-simulation-lab/) | Sigma rules tested against real process, file and network behaviour of a harmless self-written dropper simulation (lives under `malware-analysis/`) | ✅ Validated on Linux — Linux only |
