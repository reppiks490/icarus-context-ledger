# ICARUS RESEARCH checkpoint 001 — lane start, point-in-time gate, split isolation, catalog partial scan

## 1. Job, role and origin

- **Job ID:** `ICARUS-RESEARCH-2026-12-06`
- **Role:** RESEARCH lane worker (Freebuff/Codebuff cloud coding agent), first session of this lane.

**Mission.** Own `icarus-csv-evidence-lab`, `icarus-oracle-blackbox`, `icarus-causal-router`, `daedalus-research-os` and `aion-parallax-research` exclusively; get all five running for real; triage every open issue with evidence; audit beyond the filed list; repair real defects failing-check-first with one branch and one draft PR each; checkpoint only under `handoffs/ICARUS-RESEARCH/`. Research repos may claim findings but never execution authority, trading, profit or real-world prediction — the job is to make that boundary enforced in code, not prose.

## 2. Environment and baselines

Shared venv at `/workspace/chats/f985f20282d15236cf532aa0/.venv` (pytest, numpy, pandas, scipy, scikit-learn, joblib). System `python3 -m pytest` is unavailable (PEP 668 blocks system pip).

| Repo | HEAD cloned | Suite command | Baseline |
| --- | --- | --- | --- |
| icarus-csv-evidence-lab | `72dc018` | `PYTHONPATH=src .venv/bin/python -m pytest -q` | 48 passed, 10 subtests |
| icarus-causal-router | `3239192` | `.venv/bin/python -m pytest -q` | 50 passed, 42 subtests |
| icarus-oracle-blackbox | `fd54ab0` | `.venv/bin/python -m pytest code -q` | 22 passed |
| daedalus-research-os | `b40ac86` | `PYTHONPATH=src .venv/bin/python -m pytest` | green, exit 0 |
| aion-parallax-research | `60954aa` | `PYTHONPATH=. .venv/bin/python -m pytest -q` | 24 passed |

All five suites were green before any change and green after.

## 3. icarus-csv-evidence-lab — issue #6 (WSM-D01), fixed

**Verdict:** real defect, fail-open data path.

**RED evidence** (`/tmp/pit_probe.py` on `main`): fixture whose second row is only knowable four months after the decision printed `parse_complete: True`, `findings: {}`, `available concept present: False`, `future-row poison changes exposed identity: True`. `scan` has no as-of notion and `provenance.available_at` is a hardcoded `"unverified"` string.

**Fix.** New `csv_evidence.pointintime.decision_frame`, CLI `as-of` with `--require-eligible` (exit 2). Every row needs an explicit timezone-aware `available_at`; rows after `as_of` are excluded and counted; `source_id`, `asset`, `timezone`, `schema_version`, `revision` must be declared or the frame is ineligible with `decision_sha256: null`. Naive instants, ragged rows, duplicate revisions, availability-before-event and empty frames all fail closed. Frame reports `authority: research_only`, `execution_authorized: false`, `coverage_claim_allowed: false`.

- **Branch:** `fix/wsm-d01-point-in-time-frame` @ `820021116058d0ccac84ed841646f3baba552577`
- **PR:** #7 (draft, 5 files, +394/−1), body carries the RED/GREEN output and commands
- **Tests:** 12 new in `tests/test_pointintime.py`; suite 60 passed, 15 subtests (was 48/10); `unittest discover` OK
- **CLI:** valid frame exit 0 with `decision_sha256 7823e8b0…`; undeclared metadata exit 2 with the three `declared_metadata_missing:*` reasons

## 4. icarus-causal-router — unfiled defect, fixed

**Verdict:** real data-integrity defect, not in #11 or #12. `split` is required on every event but nothing compared a decision's split with its outcome's; a `shadow` decision could be trained by a `development` outcome.

**RED:** `tests/test_split_isolation.py` on `main` → 3 failed, 1 passed, all `AssertionError: ValueError not raised`.

**Fix:** `_decision` persists its `split` in `pending`; `_outcome` rejects a mismatched split before touching models, metrics or risk. Atomicity comes from the existing `Engine.apply` deepcopy isolation.

- **Branch:** `fix/split-isolation-outcome-pairing` @ `b12450bffb6bba5e768a4d09c08d2f1f14e8351e`
- **PR:** #13 (draft, 2 files, +71/−1)
- **Tests:** 4 new; suite 54 passed, 42 subtests (was 50/42); reverting only `engine.py` reproduces the 3 failures
- **Branch honesty:** commit `cdbe6c3` was an accidental reconstruction of `engine.py` from a partial read; `df2bad1` restores the real file with only the two intended hunks. No force-push. Branch bytes verified identical to the tested tree with `git show <ref>:<path> | diff - <path>`; net diff vs `main` is exactly two hunks.
- **Existing #12** (draft, SQLite handle cleanup) untouched; **#11** is an awareness memo.

## 5. daedalus-research-os — unfiled defect, fixed + one issue filed

**Verdict:** real data-integrity defect. `profile_csv` computes every mechanics metric from at most 50,000 rows yet published the result as the file's `mechanics_class`; a regular head with a fully descending tail catalogued as `fixed_cadence_like` with `backward_timestamp_ratio = 0.0`.

**Fix:** `SourceProfile` gains `rows_sampled` and `mechanics_is_partial_scan`; `mechanics_class` becomes `partial_scan_unresolved` whenever `rows > rows_sampled`, so head behaviour cannot be read as file-wide fact.

- **Branch:** `fix/catalog-partial-scan` @ `16bdb93e5e68c2bba8cdb9d33bb4e583abcd6039`
- **PR:** #10 (draft, 2 files, +70/−0)
- **Tests:** 3 new; suite 62 passed, 3 warnings (pre-existing Pandas4Warning in `features.py:34`)
- **Issue filed:** #11 `promotion.decide defaults execution-safety and holdout-cleanliness to True` — reproduced on `main` @ `b40ac86`: `decide(metrics, 0.05, 0.10, 0.80, cfg, bootstrap_median_return=0.01)` → `promoted: True`, `execution_identity_safe: True`, `execution_safe_identity` in `passed`, `failed: ()`, with no identity evidence supplied. Narrower than “everything passes”: empty metrics with the default config still fails `promoted`.

## 6. icarus-oracle-blackbox — 5 issues, all blocked-on-owner

| Issue | Verdict | Evidence |
| --- | --- | --- |
| #1 PYTHAGORAS, #2 THEMIS, #3 CHRONOS, #4 HERMES, #5 ATHENA | **blocked-on-owner** | Durable baton inboxes (42–122 comments) whose acceptance needs source media the lane cannot read: the video/transcript/photo-slide set and the `NQMoney_Machine` evidence folder named in `docs/VERIFICATION.md`. No code change can satisfy them. |

**Audit performed:** read `code/phase22.py`, `phase22_benchmark.py`, both test files, `docs/VERIFICATION.md`. `choose_anchor` genuinely abstains on future availability, wrong contract/kind, expiry and same-event price conflict; every test asserts a real number; `predictions()` is independent of the realised session (pinned by `test_no_outcome_in_prediction`). Suite 22 passed.

**Not filed:** no defect met the bar for a new issue. `audit()` hardcodes the September/October/November literals, but it is labelled retrospective and has no input to encode; that is a documentation limit, not a defect. `docs/VERIFICATION.md` claims 203/203 tests and 175/175 manifest entries for the V14 ZIP, which is not in this repository — that claim is unverifiable here, and the lane did not attempt to verify it.

## 7. aion-parallax-research — 1 issue, blocked-on-owner; audit incomplete

- **#9** is an awareness memo; nothing actionable without owner direction.
- **Audit done:** availability gating and the research-only flags. `Observation` rejects event-after-availability, availability-after-ingestion, `observed_receipt` mismatches and publication-after-availability; `replay.py`, `federation.py` and `parallax_manifest.py` all hard-code `execution_authorized: False`, and `parallax_manifest` also forces `source_identity_verified`/`availability_verified` false. Suite 24 passed.
- **Audit NOT done:** `store.py` settlement/frozen-frame paths were only grepped, not read end-to-end, and the cockpit HTML was not exercised. No issue filed. This repo is the lane's weakest evidence and should be resumed first.

## 8. Cross-lane notes (do not fix here)

- `daedalus` `promotion.decide` default-true safety evidence (issue #11) is a fail-open evidence claim that feeds the engine/DAEDALUS promotion story; owner must decide whether to make the kwargs required.
- `oracle` `docs/VERIFICATION.md` cites a 203-test ZIP that is not in the repository; anyone citing that number as current should re-run the in-repo 22-test seed instead.

## 9. Reproducibility notes

Every claim above is reproducible from the branch name plus one command; no owner data and no seed are needed.

```
# csv lab
PYTHONPATH=src .venv/bin/python -m pytest -q          # 60 passed
python -m csv_evidence.cli as-of <csv> --as-of <iso> --metadata <json> --require-eligible

# router
.venv/bin/python -m pytest -q                          # 54 passed, 42 subtests

# daedalus
PYTHONPATH=src .venv/bin/python -m pytest              # 62 passed

# oracle / aion
.venv/bin/python -m pytest code -q                     # 22 passed
PYTHONPATH=. .venv/bin/python -m pytest -q             # 24 passed
```

## 10. Ledger receipt

This document is the only file written by this lane under `handoffs/ICARUS-RESEARCH/`. Its own commit SHA cannot be embedded in its content without changing that content; the commit and blob hashes are returned by the write receipt. No other ledger path, repository or branch was modified by this lane. No merge, no force-push, no auto-merge; all three PRs remain drafts and the owner merges.
