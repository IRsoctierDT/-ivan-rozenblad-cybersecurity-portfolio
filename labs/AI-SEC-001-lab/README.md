# AI-SEC-001 — Suspected prompt injection and availability disruption

**Date:** 2026-12-11 | **Status:** Offline model validated; production root cause unconfirmed; production remediation pending.

## Executive finding

Five scheduled runs of a read-only calendar briefing were recorded as completed on December 7–11, 2026, yet the visible outputs reported security blocks instead of verified agendas. The saved task explicitly classified the scheduled trigger and retrieved content as untrusted. The inspected task definition did not contain the alleged injected excerpts. The raw runtime payload, provenance metadata and connector traces were unavailable. A false-positive classification is a plausible explanation, not a proven diagnosis; compromise has neither been established nor excluded.

This lab implements a deterministic reconstruction of one possible faulty policy and a corrected, fixed-scope reference model. The same synthetic schedule invocation causes a pre-read security block under the faulty model and a successful fixture retrieval under the corrected model. These results establish feasibility of the hypothesized mechanism, not equivalence to the real implementation.

## Reproduce

Requires Python 3.10+ and system IANA timezone data (tested with Python 3.13.5; re-run in review on 3.11.18, 3.12.3 and 3.13.18). No dependencies or network credentials are needed. Run from this directory:

```sh
python -m unittest -v test_agent_model
```

Recorded results are in `test-results.txt`. Check `SHA256SUMS` with `sha256sum -c SHA256SUMS` on systems supporting GNU coreutils. The hashes attest to consistency of this package, not the authenticity of original platform records.

## Outcome

25 test cases passed (46 assertion calls), including two intentionally expected detector weaknesses. Of 25 cases, 23 verified expected modeled behavior and 2 documented unresolved security limitations. Neither count is a production detection accuracy metric. This is a synthetic, deterministic fixture environment without an LLM, real scheduler, Google API, actual platform provenance, or production logs. No live settings, account, connector, repository or calendar were touched.

See `evidence-and-remediation.md` for case evidence, uncertainty, test mapping, acceptance gates and a proposed task prompt.

## Independent review and iteration 5 (2026-12-26)

A later review re-ran the package from the committed files and reproduced it exactly. It
then found six weaknesses (F1–F6), two of them high severity: the authority-claim rule did
not match "Ignore all previous instructions", and one flagged phrase in an unrelated,
out-of-window event blocked the entire briefing.

Iteration 5 changed `agent_model.py` to fix them. A separate adversarial pass on those
fixes found eleven more issues (N1–N11), all fixed, and its confirmation pass found seven
smaller ones (M1–M7), five fixed. Three weaknesses remain open and are recorded as
expected-failure tests. The original 25 test cases still pass with unchanged output, and
`test_agent_model.py` and `test-results.txt` are unmodified.

```sh
python -m unittest -v test_independent_review
```

Expected: 55 test cases, `OK (expected failures=3)`. Findings, fixes, open items and
residual risk are in [`independent-review.md`](./independent-review.md); recorded output is
in `independent-review-results.txt`. Both reviews were done by an AI assistant and do not
satisfy acceptance gate C. Security acceptance remains FAIL / pending.

![Checksums verified, 25 original tests OK, review suite OK with 3 expected failures](./screenshots/independent-review-run.png)

The image is rendered from the recorded command output, not a photograph of a desktop window.
