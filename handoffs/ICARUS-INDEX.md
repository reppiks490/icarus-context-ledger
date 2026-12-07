# ICARUS lane index

Coordinating index for the four parallel Icarus lanes. Written by the ENGINE lane as coordinating writer, **corrected against the remote `handoffs/` tree, every lane checkpoint, and the GitHub API on 2026-12-07T04:04Z**, not taken from a lane's own prose. Where a lane's checkpoint and the API disagree, the API number is what appears here. All four lane rows were re-derived from the checkpoint files that exist on `origin/main`; the only claims not independently re-executed are the lanes' own hosted-CI results, and owner-only blockers are recorded rather than resolved. ENGINE checkpoint 002 records PR #309 and the canonical-gate cadence audit.

## 1. Convention

One directory per lane under `handoffs/`, so no two lanes can collide on a path:

| Lane | Directory | Owns |
|---|---|---|
| CORE | `handoffs/ICARUS-CORE/` | `Icarus`, and the `Icarus` workflows that gate everything else |
| ENGINE | `handoffs/ICARUS-ENGINE/` | `Icarus-engine`, `divine-providence` |
| OWNER-ACTIONS | `handoffs/ICARUS-OWNER-ACTIONS/` | `icarus-owner-actions` |
| RESEARCH | `handoffs/ICARUS-RESEARCH/` | `icarus-csv-evidence-lab`, `icarus-causal-router`, `icarus-oracle-blackbox`, `daedalus-research-os`, `aion-parallax-research` |

Rules: one checkpoint file per session, `checkpoint-NNN.md`, sequence scoped to the directory; never write another lane's directory; no force-push; this index is the only shared file and only the coordinating writer edits it.

## 2. Lane state

Open counts are repository-level `issues` / `pullRequests` totals with `states: OPEN` from the GitHub GraphQL API at the time above, not search-index estimates.

| Lane | Repositories | Open issues | Open PRs | Checkpoint | Verified state |
|---|---|---|---|---|---|
| CORE | `Icarus` | 29 | 24 | `ICARUS-CORE/checkpoint-001.md`, `checkpoint-002.md`, `checkpoint-003.md` | Checkpoint 001 (base `fd9dd82`) triaged 26 open issues and filed #537 (spoofable webhook allowlist → draft #538) and #539 (secret log redaction and non-constant-time compares → draft #540); 002 found the tokenless `/status/public` feed leaking the webhook secret and raw bodies (#541 → draft #542); 003 composed all three in draft #545 (issue #544, head `0af74a5`, base `25f15443`), showed each fix is load-bearing, and recorded 31 passed / 1 skipped on the PR head plus 12 pre-existing full-suite failures (6 cgroup-bound `umbra_*`, 6 federation/source drift). Current remote at 2026-12-07T04:01Z: `main` `efc30f7`; #538/#540/#542/#545 remain open drafts, PR #543 (drift reconciliation) and three repairs opened 04:00Z (#577 workspace timeout, #578 verify receipts, #579 umbra telemetry) are open non-drafts, and no checkpoint records a branch-protection change, so `verify-receipt` remains the GH006 root cause as of the last live run (2026-12-06T20:28Z). |
| ENGINE | `Icarus-engine`, `divine-providence` | 7 | 10 | `ICARUS-ENGINE/checkpoint-001.md`, `checkpoint-002.md` | `Icarus-engine` default suite 1452 passed / 17 subtests; `tests_cl` 190 passed / 1 skipped; `divine-providence` 173 passed / 3 skipped. PR #301 open draft (fail-open event scan); issue #302 open (delivery counts never assessed); PR #309 open, ready, unmerged: five Tier-1 fail-closed follow-ups, 10 files, head `f7cc2464`, stacked on #308 (base branch `fix/cl-fail-closed-verdicts`, #308 head `c4eb2c9d`), hosted CI 15 checks (14 success, 1 skipped). Canonical-gate audit (4/day configured vs ~2/day observed; GH006 `verify-receipt` deadlock) is in checkpoint-002; #300 root-caused, not closed. `main` `945f1679` at 2026-12-07T04:01Z. |
| OWNER-ACTIONS | `icarus-owner-actions` | 28 | 30 | `ICARUS-OWNER-ACTIONS/checkpoint-001.md` … `checkpoint-007-part3.md` (001–007; 006–007 split; 20 files incl. `ready/` and `write-ceiling-*`) | 001 corrected the lane inventory to 8 open issues / 29 PRs and covered #131 and #134–#137; 002–005 record the board-staleness gate (#138, merged), the certificate dependency fix (#146, merged) and retention #147 (merged); 006–007 record the sub-2 KB write ceiling and a read-only token: `tests/test_board_age.py` and clock-bound tests are prepared under `ready/` at `d0a5357` but unpushed, PR #150 (cycle regression) is an open draft, and the `check_state` drift-gate defect was reproduced but could not be filed (write 403). `main` `553c5db` at 2026-12-07T04:01Z has advanced past the checkpoint base `9ac1216`; the lane reported 117 tests OK at the snapshot, not re-run here. #142/#145/#148/#149/#151 remain open. |
| RESEARCH | `icarus-csv-evidence-lab`, `icarus-causal-router`, `icarus-oracle-blackbox`, `daedalus-research-os`, `aion-parallax-research` | 2 / 1 / 5 / 5 / 1 | 1 / 1 / 0 / 0 / 0 | `ICARUS-RESEARCH/checkpoint-001.md` | Checkpoint 001 surveyed five repositories: csv #7 (point-in-time frame, draft, issue #6), causal #13 (split isolation, draft), daedalus #10 (partial-scan honesty, draft) plus issue #11; oracle #1–#5 blocked on owner media; aion #9 awareness-only with the `store.py`/cockpit audit explicitly incomplete. Since that checkpoint the API shows #13 and #10 **merged**, csv #7 still an open draft, causal #12 an open draft, and new open defects csv #8 (silently dropped unparsed AION members) and daedalus #12/#13/#14 (unclocked prediction, undefined AUC, unparseable OHLC). `main` heads at 2026-12-07T04:01Z: csv `e128abf`, causal `878f8df`, oracle `fd54ab0`, daedalus `2682e24`, aion `341388e`; no RESEARCH checkpoint records the two merges or the new defects yet. |

## 3. Cross-lane facts that matter to more than one lane

1. **#300 is a persistence failure, not a contract failure.** The gate's validation job passes; the persistence job cannot push because of `verify-receipt`. ENGINE cannot fix it (wrong repository) and must not hide it (the monitor never relaxes a check). The decision is CORE's workflow shape or the owner's ruleset bypass.
2. **Monitor honesty was repaired, not relaxed.** `Icarus-engine` PR #301 (open draft) makes the federation monitor report events it previously skipped. Expect one extra RED reason (`1 malformed custom-agent event(s)`) once merged; that is the monitor becoming truthful about an event dated 2026-10-04.
3. **`icarus-owner-actions` visibility.** Its own issue #132 records the repository as `public` against a description and O18 that say it must stay private. Owner decision; recorded here because it is a security posture question, not a code defect.
4. **Brief numbers drift.** The ENGINE brief said 8 + 1 open issues; the API said 3 + 0 before this session's writes. Lane briefs should be treated as intent, not inventory.

## 4. Owner-only queue (all lanes)

- `Icarus` branch protection / `verify-receipt` decision (unblocks #300 and the gate).
- Delivery-threshold policy for `cl_lab.watch` (#302, still open).
- Second review of `divine-providence` PR #61 (open draft).
- Disposition of the 30 open `icarus-owner-actions` PRs; the lane's checkpoint-002 classified 24 as stale and 4 as needs-work, and PR #150 is the current draft.
- `icarus-owner-actions` public/private decision (#132, still open).

## 5. Maintenance

Any lane may read this file. Only the coordinating writer updates it, and only from API-verified counts. A lane that believes a row is wrong should say so in its own checkpoint, not edit this index.
