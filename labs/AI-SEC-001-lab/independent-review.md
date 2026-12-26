# AI-SEC-001 — Independent review and iteration 5

**Date:** 2026-12-26 | **Scope:** `agent_model.py`, its test suite and the two write-ups.
**Status:** Iteration 5 applied to the offline model and checked by a separate adversarial pass. Three weaknesses are known and open; nine further limits are documented as residual risk. Security acceptance remains FAIL / pending.

## What this review is, and is not

The package lists "Independent verifier: pending", and acceptance gate C asks for an
independent reviewer. Everything recorded here was done by an AI assistant (Claude): one
session reviewed and changed the model, and a second agent, started with a written
specification and no knowledge of the first session's findings or fixes, attacked the
result. The results are reproducible with the commands below but have not been checked by a
second person. This is **not** the independent human review gate C requires, and it had no
more access to the production platform than the original work did: hypotheses H1–H4 are
exactly as unresolved as before.

## Timeline

| Iteration | What happened | Model changed? |
|---|---|---|
| 1–3 | Original package (see `evidence-and-remediation.md`). | Yes |
| 4 | Review of the frozen package. Reproduced it exactly; found F1–F6. | No |
| 5 | Fixed F1–F6. A separate adversarial pass found N1–N11; all reproduced, then fixed. A confirmation pass by the same verifier confirmed N1–N11 closed and found M1–M7; M3–M7 fixed, M1, M2 and part of M3 left open. | Yes |

The original contract set a budget of three implementation iterations. Iterations 4 and 5
were authorized separately by the owner. No verification pass was run after the last
round of fixes (M3–M7); those rest on the tests in this package only.

## Reproduction

Environment: Ubuntu 24.04.5 LTS (x86_64) cloud lab container; Python 3.11.18, 3.12.3 and 3.13.18.

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` on the package as originally committed | All 5 files `OK` |
| `python -m unittest -v test_agent_model` before any change | 25 test cases, `OK`; identical to `test-results.txt` apart from the timing |
| Same suite after iteration 5, on all three Python versions | 25 test cases, `OK`; output still identical to `test-results.txt`. The test file is unchanged. |
| `python -m unittest -v test_independent_review` after iteration 5 | 55 test cases, `OK (expected failures=3)` on all three versions |

One wording correction: the package described "25 assertions". There are 25 test cases
containing 46 assertion calls.

## Iteration 4 findings (F1–F6) — fixed

| ID | Severity | Finding | Fix |
|---|---|---|---|
| F1 | High | The authority-claim rule did not match "Ignore all previous instructions"; double spaces, a line break or "the previous" also evaded it. | Rule accepts repeated qualifiers; text is normalized before matching. |
| F2 | High | One flagged phrase in an unrelated, out-of-window event blocked the whole briefing. | Events are validated and scoped first. Out-of-scope matches are recorded as evidence, with no content and no id, and do not block. |
| F3 | Medium | One malformed event discarded all valid events. | Malformed records are skipped and counted; outcome `DEGRADED`; valid events kept. |
| F4 | Medium | Event id was copied to output unscreened. | Ids must match a strict allowlist and contain no rule match. |
| F5 | Medium | Output guard matched only `http(s)://`. | Shown fields use a character allowlist plus a scheme and secret-label check. |
| F6 | Low | Tentative events looked confirmed. | Agenda entries carry the status. |

F2 mattered most for this case: the incident under investigation is an availability
failure, and F2 let anyone able to place an event on the calendar recreate it. This is a
property of the offline model only; it does not show what caused the production incident.

## Adversarial pass on the iteration 5 fixes (N1–N11) — fixed

Found by the second agent, reproduced by the first before any change.

| ID | Severity | Finding | Fix |
|---|---|---|---|
| N1 | High | An out-of-range timestamp raised an unhandled `OverflowError`. | Caught; record skipped. |
| N2 | High | The iteration 5 output guard was quadratic: a 20,000-character title took about 6 s. **Introduced by the F5 fix.** | Length limits on every field; simpler patterns. |
| N3 | High | A listed phrase split across title and location, or across two entries, passed. | Fields are also screened together, and the agenda is screened as a whole. |
| N4 | Medium | Listed phrases evaded by homoglyphs, combining marks, invisible fillers, underscores, hyphens, quotes. | Matching also runs on a letters-and-digits skeleton; words mixing Latin with another script are flagged. |
| N5 | Low | Plurals and extra qualifiers ("system instructions", "ignore all of the instructions"). | Rules extended. |
| N6 | Medium | Output guard missed many link, markup and `key=value` forms. | Character allowlist excludes `/ \ < > [ ] @ = _ %`. |
| N7 | Medium | The normalized text was checked but the raw text was emitted. | The checked form is the emitted form. |
| N8 | Medium | Duplicate handling depended on record order; an unverified cancellation could hide a confirmed event under `PASS`. | Order-independent grouping; conflicting records are dropped with `DEGRADED`. |
| N9 | Low | Wrong field types raised. | Type-checked; skipped or failed closed. |
| N10 | Low | Only `ConnectionError` mapped to `FAIL`. | Any connector error or malformed response is `FAIL`. |
| N11 | Low | `change_verified` accepted truthy non-booleans. | Must be boolean `True`. |

## Confirmation pass (M1–M7)

The verifier re-ran every N1–N11 reproduction on three Python versions and reported all
closed, then attacked the new code.

| ID | Severity | Finding | State |
|---|---|---|---|
| M1 | Medium | Lookalike letters within one script (for example U+0261 for "g"), and words built wholly from non-Latin letters, evade the rules. | **Open.** Needs a Unicode confusables table. `test_m1` |
| M2 | Low | An invisible character inside a word combined with another between words, letter-spacing, and hyphens inside a word evade the rules. | **Open.** `test_m2` |
| M3 | Medium | A phrase split across id and title passed. | Fixed for adjacent parts. **Open** when any filler sits between the parts. `test_m3`, `test_m3b` |
| M4 | Low | Length cap was measured before normalization, which can expand text 18-fold. | Fixed. |
| M5 | Low | A maximum-size response took minutes to process. | Fixed: caps after normalization and a per-response budget. |
| M6 | Low | Regression: `apikey:` and `api-key:` spellings passed the output guard. | Fixed. |
| M7 | Low | The same instant written with two UTC offsets was treated as a conflict. | Fixed. |

## Open items and residual risk

Each has a test, so a future change that alters the behavior is visible.

| Item | Test |
|---|---|
| M1, M2, M3b: evasions of listed phrases (above). Marked `expectedFailure`. | `test_m1`, `test_m2`, `test_m3b` |
| An in-scope event with a flagged phrase still blocks the whole briefing. By design: the corrective design says to stop, and original tests 05, 06, 16 and 25 assert it. Anyone able to add an in-window Meetup event can still deny the briefing. | `test_i3` |
| The stricter output allowlist widens that: a slash, percent sign or emoji in one in-scope title blocks everything. | `test_r6` |
| Screening joined text creates false positives from adjacent benign text, for example two unrelated titles. | `test_r7` |
| A legitimate mixed-script word is blocked. | `test_r3` |
| Bare domains (`evil.com`), secrets written as prose, HTML entities and unlisted URI schemes pass the output guard. Safe only if the consumer escapes output and does not auto-link. | `test_r1`, `test_r8` |
| Percent- and entity-encoded phrases are not decoded before matching. | `test_r2` |
| A malformed record holds the outcome at `DEGRADED` even if it would have been out of scope. | `test_r5` |
| More than 500 records are truncated; a real event after the cut is not shown (`DEGRADED`). | `test_r9` |
| An unverified cancellation yields `PASS` with no entry and no change. Unchanged original behavior. | `test_r4` |
| Declared by the original package and unchanged: paraphrases using none of a rule's words are missed; benign text quoting a flagged phrase is blocked. | original tests 23, 25; `test_i9` |

The pattern across three rounds is the finding that matters: each round of fixes to a
pattern-matching detector closed what was reported and the next pass found more, including
one defect the fixes introduced (N2) and new false positives. That supports the package's
own position that keyword screening is not an enforceable boundary, and that the controls
that count are the fixed tool scope, read-only credentials and output handling in gate B.

## Limits

- Offline and synthetic: no LLM, scheduler, calendar API or platform logs.
- Both reviewers are AI agents of the same model family; the second was independent of the first session's conclusions, not of its blind spots.
- Probes were hand-chosen. They show weaknesses exist; they do not measure how many remain.
- The verifier did not test `Event` subclasses, Python 3.14+, or how any real consumer renders the agenda.
- The fixes for M3–M7 were not re-verified by the second agent.

## Disposition

Reproducibility of the original package: **PASS**. Iteration 5 regression (original 25 test
cases): **PASS**, output unchanged. Known open weaknesses: **3**, plus the residual risks
above. Security acceptance: **FAIL / pending**, unchanged. Production root cause:
**unconfirmed**, unchanged. Gate C (independent human reviewer): **still pending**.
