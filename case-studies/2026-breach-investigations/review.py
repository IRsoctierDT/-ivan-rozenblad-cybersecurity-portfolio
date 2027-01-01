"""Reproduce the public-record comparisons in the seven 2026 incident labs."""
import argparse
import csv
import hashlib
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence"
SNAPSHOT = "a27d4fc3c41227e55bd0ba082a3073ac680694c4c8902c4c73b1762384b429b4"
FIELDS = ("filing_id", "source", "source_record_id", "org_name", "entity_key",
          "reported_date", "breach_start_date", "breach_end_date", "discovered_date",
          "affected_total", "affected_jurisdiction")
ENTITIES = {
    "vagaro": "vagaro",
    "abbottcancerdiagnostics": "abbott",
    "abbottcancerdiagnosticsformerlyknownasexactsciences": "abbott",
    "deloitte": "deloitte",
    "kirklandellis": "kirkland-ellis",
}
# Endpoints refer to events in timeline.csv. No dates are inferred from prose.
INTERVALS = {
    "1password": [("detection", "disclosure"), ("disclosure", "notices")],
    "doordash": [("disclosure", "count")],
    "vagaro": [("detection", "review"), ("detection", "public"), ("detection", "filing")],
    "abbott": [("access", "detection"), ("detection", "disclosure"),
               ("detection", "notices"), ("review", "notices")],
    "deloitte": [("detection", "review"), ("review", "notices"), ("detection", "notices")],
    "kirkland-ellis": [("access", "filing")],
    "cegedim": [("access", "disclosure"), ("access", "client"), ("access", "notice")],
}
PHASES = {"Detection", "Containment", "Eradication", "Remediation", "Recovery"}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def extract(path):
    """Project only the selected aggregate fields from the pinned public snapshot."""
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    require(digest == SNAPSHOT, "The file does not match the pinned F1 snapshot.")
    return [
        {"case_id": ENTITIES[row["entity_key"]], **{k: row[k] for k in FIELDS}}
        for row in read_csv(path)
        if row["reported_date"].startswith("2026-") and row["entity_key"] in ENTITIES
    ]


def check_date(value):
    parts = value.split("/")
    require(len(parts) in (1, 2), f"Invalid range {value}")
    if len(parts) == 2:
        require(date.fromisoformat(parts[0]) <= date.fromisoformat(parts[1]), value)
    elif len(value) == 7:
        datetime.strptime(value, "%Y-%m")
    elif value.endswith("Z"):
        datetime.strptime(value, "%Y-%m-%dT%H:%MZ")
    else:
        date.fromisoformat(value)


def check_ledgers(sources, claims, timeline):
    ids = {r["source_id"] for r in sources}
    require(len(ids) == len(sources) and all(ids), "Source IDs must be unique.")
    require(all(r["url"].startswith("https://") and r["locator"] for r in sources),
            "Each cited source needs a locator and link.")
    for row in sources:
        require(set(row["compare_with"].split()) <= ids,
                f"Unknown comparison source for {row['source_id']}")
    for rows in (claims, timeline):
        require({r["case_id"] for r in rows} == set(INTERVALS), "Case list mismatch.")
        for row in rows:
            refs = set(row["source_ids"].split())
            require(refs and refs <= ids, f"Invalid references {refs - ids}")
    for case in INTERVALS:
        phases = [r["phase"] for r in claims if r["case_id"] == case]
        require(set(phases) == PHASES and len(phases) == len(PHASES), case)
    events = {}
    for row in timeline:
        key = (row["case_id"], row["event_id"])
        require(key not in events, f"Repeated event {key}")
        check_date(row["date_or_range"])
        events[key] = row["date_or_range"]
    return events


def report_filings(rows):
    require(len({r["filing_id"] for r in rows}) == len(rows), "Duplicate filing ID.")
    for row in rows:
        require(ENTITIES[row["entity_key"]] == row["case_id"], row["filing_id"])
        for field in ("reported_date", "breach_start_date", "breach_end_date", "discovered_date"):
            if row[field]:
                date.fromisoformat(row[field])
        local, total = row["affected_jurisdiction"], row["affected_total"]
        if total and local:
            require(int(local) <= int(total), row["filing_id"])
    for case in dict.fromkeys(ENTITIES.values()):
        group = [r for r in rows if r["case_id"] == case]
        require(group, f"Missing filings for {case}")
        print(f"\n{case} | {len(group)} state entries")
        # Group identical reports. Overlap between jurisdictions prevents summing.
        for field in ("affected_total", "discovered_date"):
            by_value = {}
            for row in group:
                value = row[field] or "unknown"
                if field == "affected_total" and row[field]:
                    value = f"{int(value):,}"
                by_value.setdefault(value, []).append(row["source"][:2])
            for value, states in sorted(by_value.items()):
                print(f"  {field}  {value}  ({', '.join(sorted(states))})")
        for row in group:
            if row["affected_jurisdiction"]:
                print(f"  {row['source'][:2]} only  {int(row['affected_jurisdiction']):,}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, help="Optional local copy of the full F1 CSV")
    args = parser.parse_args()
    sources, claims, timeline, filings = [
        read_csv(EVIDENCE / f"{name}.csv") for name in ("sources", "claims", "timeline", "filings")
    ]
    events = check_ledgers(sources, claims, timeline)
    if args.snapshot:
        require(extract(args.snapshot) == filings, "Local rows differ from F1.")
        print(f"F1 SHA-256 and {len(filings)} selected records match.")
    print(f"{len(INTERVALS)} cases | {len(sources)} sources | {len(events)} events | "
          f"{len(claims)} response findings | {len(filings)} filings")
    print("\nElapsed calendar days")
    for case, pairs in INTERVALS.items():
        for start, end in pairs:
            # Reject month-only, range or timestamp endpoints instead of guessing a day.
            delta = date.fromisoformat(events[case, end]) - date.fromisoformat(events[case, start])
            require(delta.days >= 0, f"Reversed dates in {case}")
            label = "approximately " if (case, start) == ("abbott", "access") else ""
            print(f"  {case}  {start} to {end}  {label}{delta.days}")
    report_filings(filings)


if __name__ == "__main__":
    main()
