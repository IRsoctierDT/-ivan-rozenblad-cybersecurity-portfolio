# Threat Intelligence

**Status:** ✅ Active — first artifacts shipped inside [IANUA](../projects/ianua.md).

This domain holds threat-intelligence work: IOC research and enrichment, threat-actor
and TTP profiling (MITRE ATT&CK mapping), and analysis that informs detection and
defense.

## Current artifacts

- **[Threat Intelligence Agent — case study](https://github.com/IRsoctierDT/IANUA/blob/main/docs/case-studies/threat-intel-agent.md)** —
  indicator triage that deliberately returns `unknown` + "enrich first" instead of
  guessing; IOC enrichment and indicator summarization.
- **[MITRE ATT&CK Mapper Agent — case study](https://github.com/IRsoctierDT/IANUA/blob/main/docs/case-studies/mitre-mapper-agent.md)** —
  deterministic event → tactic/technique mapping with confidence scoring and evidence.
- **Sigma correlation rules** — detection-matcher findings in IANUA now cross-reference
  Sigma correlation rules, closing the loop from intel to detection content.
- **[EICAR Analysis Lab — detection content](../malware-analysis/eicar-analysis-lab/)** —
  three YARA rules and one Sigma rule derived from a full analysis of the harmless EICAR
  test file, with an ATT&CK mapping and a labelled test corpus. Includes a documented
  difference in how ClamAV and YARA evaluate the same rule file.
- **[Dropper Simulation Lab — detection content](../malware-analysis/dropper-simulation-lab/)** —
  four Sigma rules for download-and-execute, base64-decoded commands and staging in
  temporary directories, tested against a harmless sample, benign look-alikes and evasion
  variants. ATT&CK tags verified against MITRE's dataset (version 20.2).

## Next

- Standalone IOC enrichment writeups from home-lab Suricata/pfBlockerNG telemetry
- Threat-actor / campaign profiles
