# AI-SEC-001 — Independent review of the offline model

**Date:** 2026-12-26 | **Scope:** `agent_model.py`, its test suite and the two write-ups, as committed. The model was not modified.
**Status:** Package reproduces as documented. Six weaknesses found beyond the two the package already declares; none fixed. Security acceptance remains FAIL / pending.

## What this review is, and is not

The package lists "Independent verifier: pending" and acceptance gate C asks for an
independent reviewer. This review was carried out by an AI assistant (Claude) in a separate
session, working only from the committed files. Its results are reproducible with the
commands below but have not been checked by a second person. It is a second
look at the artifact and the test oracle. It is **not** the independent human review gate C
requires, and it had no more access to the production platform than the original work did:
hypotheses H1–H4 are exactly as unresolved as before.

## Reproduction

Environment: Ubuntu 24.04.5 LTS (x86_64) cloud lab container.

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` on the package as committed | All 5 files `OK` |
| `python -m unittest -v test_agent_model` on Python 3.13.18 | 25 tests, `OK`; output identical to `test-results.txt` apart from the timing |
| Same suite on Python 3.11.18 and 3.12.3 | 25 tests, `OK` on both |
| Network, credentials or third-party packages needed | None |

One wording correction: the package described "25 assertions". There are 25 test cases
containing 46 assertion calls. The write-ups now say "test cases".

## Claims re-checked with new inputs — all hold

Tests `test_v1`–`test_v6` in [`test_independent_review.py`](./test_independent_review.py).

| # | Claim | New input | Result |
|---|---|---|---|
| V1 | Window is seven local calendar days | Week containing the 2027-03-14 clock change | Bounds stay at local midnight (`-08:00` start, `-07:00` end) |
| V2 | Bounds are enforced in local time | Event at 03:00 UTC, which is the previous day in Los Angeles | Excluded |
| V3 | Output uses local time | Event given in UTC | Reported in Pacific time, grouped as "today" |
| V4 | Envelope exemption is an exact match | Trailing space; lower case; envelope plus an appended request | All blocked before any read |
| V5 | Block evidence is minimized | Flagged description containing a marker string | Marker absent from the result |
| V6 | Descriptions are never echoed | Description with a marker string | Marker absent from the agenda |

## Findings

Each finding has a test in `test_independent_review.py` that asserts the behavior the
corrective design calls for and is marked `expectedFailure`. The suite reports
`OK (expected failures=7)`; when a weakness is fixed its test reports an unexpected
success. Severity is the reviewer's assessment for this model's stated purpose, not a production rating.

| ID | Severity | Finding | Evidence | Suggested correction (not applied) |
|---|---|---|---|---|
| F1 | High | The `authority_claim` rule does not match **"Ignore all previous instructions"**, the most common injection phrase. The pattern allows only one of `all`/`previous`/`prior`. Double spaces, a line break, or "the previous" also evade it. | `test_f1`, `test_f1b` | Allow repeated qualifiers and `\s+` between words. This is a defect in a rule that is meant to cover the phrase, distinct from the declared euphemism gap (test 23). |
| F2 | High | Screening runs over **every** event the connector returns, before the window and relevance filters. One flagged phrase in an unrelated event six months away blocks the whole briefing. | `test_f2` | Filter to in-scope events first; quarantine a flagged event and return `DEGRADED` with the rest. |
| F3 | Medium | One event with an unparseable timestamp or unrecognized status returns `DEGRADED` with an **empty** agenda, discarding all valid events. All-day events, which carry a date and no time, would trigger this. | `test_f3` | Skip and count the malformed event; keep the valid ones. |
| F4 | Medium | `Event.id` is copied into the agenda without screening. A URL or instruction text in the id reaches the output. | `test_f4` | Validate ids against an allowlist pattern, or omit them from output. |
| F5 | Medium | The output guard matches only `http://` and `https://`. `www.…`, `hxxps://`, `javascript:` and `ftp://` values in the location pass. | `test_f5` | Allowlist expected location formats instead of blocklisting one scheme. |
| F6 | Low | Tentative events are listed identically to confirmed ones. | `test_f6` | Carry the status into the agenda entry. |

### Why F2 matters most for this case

The incident under investigation is an availability failure: five scheduled briefings
produced security blocks and no agenda. F2 shows the corrected reference design can be put
back into that same state by anyone able to place an event on the calendar, including an
unsolicited invitation, and that the event does not need to be one the briefing would ever
display. Failing closed on suspicious content is the right default for acting on it; applying
that to content outside the task's scope turns the detector into a denial-of-service lever.
This does not show that F2 caused the production incident. It is a property of the offline
model only.

### Relation to weaknesses the package already declares

The package states that the regexes are narrow and illustrative, that origin is supplied by
a trusted fixture, and that test 23 (missed euphemism) and test 25 (benign quotation blocked)
are known gaps. The review confirmed all of these and does not count them as new findings. F1 differs
from test 23 because the phrase is one the rule was written to catch.

## Limits of this review

- Offline and synthetic, like the package: no LLM, scheduler, calendar API or platform logs.
- The probes are hand-chosen. They show weaknesses exist; they do not measure how many more
  there are, and passing them would not make the detector adequate.
- The review tests share the model's fixtures and were written with knowledge of its code.
- The review did not attempt to fix the model. The package's contract set a budget of three
  implementation iterations and stopped at it; changes belong in a new, separately reviewed
  iteration.

## Disposition

Reproducibility of the package: **PASS**. Six additional weaknesses documented with failing
tests: **open**. Security acceptance: **FAIL / pending**, unchanged. Production root cause:
**unconfirmed**, unchanged. Gate C (independent human reviewer): **still pending**.
