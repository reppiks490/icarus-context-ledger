# ICARUS ENGINE checkpoint 001 — #300 root cause, fail-open repair, lane inventory

## 1. Job, role and origin

- **Job ID:** `ICARUS-ENGINE-2026-12-06`
- **Role:** ENGINE lane worker (Freebuff/Codebuff cloud coding agent); first session of this lane, and coordinating writer for `handoffs/ICARUS-*`.
- **Originating chat URL:** not visible to this worker; no transcript link is invented. This is a checkpoint, not a transcript. No credentials, account identifiers or raw provider data are copied here.
- **Repositories owned:** `reppiks490/Icarus-engine`, `reppiks490/divine-providence`. `reppiks490/icarus-context-ledger` only as coordinator. No other Icarus repository was modified.

## 2. Mission, acceptance gate, protected constraints

**Mission.** Make `Icarus-engine` issue #300 "[CL] Federation health" green or prove precisely why it cannot be; triage both owned repositories; audit beyond the filed list; repair real defects failing-check-first with one draft PR each.

**Acceptance gate per fix.** Failing check first, root-cause fix, repository suite green, no assertion weakened or deleted, one branch, one draft PR carrying reproduction, rationale, real output and exact commands. No merge, no force-push, no auto-merge.

**Protected constraints honoured.** `Icarus` (CORE lane), `icarus-owner-actions`, `icarus-csv-evidence-lab`, `icarus-causal-router`, `icarus-oracle-blackbox`, `daedalus-research-os` and `aion-parallax-research` were read through the API only; nothing was written to them. `umbra-sovereign-worlds` was not touched. No trading, promotion or execution authority is claimed anywhere; `execution_authorized` remains false.

**Environment.** Python 3.12.3. `Icarus-engine` cloned with `--filter=blob:none --depth 1` (1.1 GB worktree) because a full clone is ~15 GB. No git push credentials in the sandbox, so repository writes went through the GitHub API integration. Hosted CI was read through the API only.

## 3. #300 verdict: the gate is not failing on a contract — it is failing to persist

Issue #300 reported `canonical_gate: failure (2026-12-06T07:31:16Z, fd9dd82)`. Run `47623267420` in `reppiks490/Icarus` (workflow `live-engine-federation-gate.yml`, `schedule`, `main`) breaks down as:

| Job | Result | Detail |
|---|---|---|
| Validate live bilateral Adaptive Brain federation | **success** | every step success, including "Run canonical BrainRemoteSync against live peer corpus" and "Preserve bilateral federation receipt" |
| Persist canonical Icarus-engine acceptance | **failure** | steps 1–6 success (checkout, python, download receipt, build idempotent acceptance, stage); step 7 "Commit canonical acceptance" fails |

The failing step's own log (downloaded archive, `0_Persist canonical Icarus-engine acceptance.txt`) reads, five times, after `git commit` succeeded with `1 file changed, 5 insertions(+), 5 deletions(-)` and `git rebase origin/main` reported "Current branch main is up to date":

```text
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: - Required status check "verify-receipt" is expected.
! [remote rejected] HEAD -> main (protected branch hook declined)
error: failed to push some refs to 'https://github.com/reppiks490/Icarus'
Failed to persist federation acceptance after 5 optimistic push attempts.
```

**Root cause.** `Icarus` `main` is protected with a required status check named `verify-receipt`. The gate's persistence job pushes the acceptance commit directly with `GITHUB_TOKEN`; a push-created commit cannot already carry a required check, so the server rejects it with `GH006`. The federation contract itself validates — the research evidence is produced and then thrown away. The workflow has no PR path and no bypass actor.

**Why it cannot be fixed from this lane.** Both the workflow (`Icarus/.github/workflows/live-engine-federation-gate.yml`) and the protected-branch setting are in `reppiks490/Icarus`, which belongs to the CORE lane, and the setting needs repository admin. Relaxing `cl_lab/watch.py` instead is explicitly forbidden by the monitor's own contract ("it reports, it never relaxes a check"). The RED is therefore correct and honest: the persistence path is broken.

**Run history, corrected against the API.** 428 (2026-12-06T07:31Z, `fd9dd82`) failure, 427 (2026-12-05T20:28Z, `fd9dd82`) failure, 426 (2026-12-05T07:45Z, `2865bdb`) success — 426's push created `fd9dd82`, the current `Icarus` head. Every run after that push failed. The protection therefore appeared between 2026-12-05T07:51Z and 2026-12-05T20:28Z.

**Reproduction command (read-only, no token needed).** From `Icarus-engine`:

```text
python -m cl_lab.watch --out /tmp/fedhealth-now.json
{"verdict": "RED", "reasons": ["canonical_gate: failure (2026-12-06T07:31:16Z, fd9dd82)"], ...}
```

## 4. Baselines actually run

| Command | Working directory | Result |
|---|---|---|
| `pip install -e "./Icarus-engine[dev]"` | workspace venv | exit 0 |
| `python -m pytest -q` (testpaths `tests`, `tests_engine`) | `Icarus-engine` | all pass, exit 0; later run with the new test: **1442 passed, 17 subtests passed** |
| `python -m pytest tests_cl -q` | `Icarus-engine` | exit 0 after installing numpy/pandas/scipy; the `dev` extra does not include them |
| `pip install -e ./divine-providence` | workspace venv | exit 0 |
| `python -m pytest` | `divine-providence` | **173 passed, 3 skipped**, exit 0 |

No assertions were modified to reach these numbers. `tests_cl` initially failed collection (20 errors) purely on missing numeric dependencies; that is recorded as a dependency note, not a code defect.

## 5. Defect repaired: unattributable MCP events bypassed the contract scan

`cl_lab/watch.py:malformed_events()` gated validation on `source` before checking `required_fields`, so an event without a source hit `continue` and was never inspected, even though `contract.json` lists `source` as required and the consumer contract sets `strict_v1_required_fields: true`.

**Live corpus evidence** (3,521 event files, `main` @ `68c04883`):

```text
accepted-source violations reported: 0
non-accepted-source violations SILENTLY SKIPPED: 1
   20261004T205539Z-hybrid-loop-fabric-account-migration-audit.json | source= ''
     | missing= at_utc,category,event_id,evidence,paths,severity,source,summary,surface
```

**RED first** (`tests_cl/test_watch.py::test_event_without_source_is_never_silently_accepted`, written before the fix):

```text
E       AssertionError: assert [] == ['blank.json:...t_utc,source']
FAILED tests_cl/test_watch.py::test_event_without_source_is_never_silently_accepted
```

**Fix.** A blank or missing `source` is always reported and always names `source` in the missing list; events naming a source outside `accepted_sources` stay out of scope; the four exact legacy blob SHAs keep their exception.

**GREEN at the pushed head.** `tests_cl/test_watch.py` 3 passed; `tests_cl` exit 0; default suite 1442 passed / 17 subtests; the live monitor now prints `1 malformed custom-agent event(s)` alongside the canonical-gate reason.

| Item | Value |
|---|---|
| Branch | `fix/cl-watch-unattributed-event` (from `main` @ `64d0114c`) |
| Commit | `7658a3a4dfcb4d703fcfc52e3edc61c36d070388` |
| Draft PR | #301 `https://github.com/reppiks490/Icarus-engine/pull/301` (2 files, +34/−2) |
| Byte identity | pushed blobs `598f78ca…` (`cl_lab/watch.py`), `4f283958…` (`tests_cl/test_watch.py`), identical to `git hash-object` of the tested files |
| Hosted CI | not run on this head at handoff time |

## 6. Issue triage, corrected against the API

The brief's counts ("8 open issues" for `Icarus-engine`, "1 open issue" for `divine-providence`) are not what GitHub reports. `is:issue is:open` returns **3** for `Icarus-engine` before this session's writes and **0** for `divine-providence`; the rest of what a plain issue listing shows are pull requests.

| Repo | Issue | Verdict | Evidence |
|---|---|---|---|
| Icarus-engine | #300 [CL] Federation health | **real defect, not in this repo** | Bot monitor reporting a true failure. Root cause is the `Icarus` push rejection (§3); no engine-side fix is honest. |
| Icarus-engine | #229 WSM-D01 research donor review | **stale / awareness-only** | Filed 2026-10-22, 0 comments, explicitly "not authorization to implement"; deliverable is a gap matrix, not a code defect. |
| Icarus-engine | #11 omega-native-v2 scheduler bridge canary | **stale / diagnostic** | Filed 2026-09-29, 0 comments, self-described "diagnostic infrastructure only, execution_authorized=false". |
| divine-providence | (none) | — | 0 open issues at handoff (`is:issue is:open` → 0). Its only open PR is #61. |

**Counts:** real defect 1 (#300, root-caused, blocked on a sibling repo + admin setting) · stale 2 · duplicate 0 · blocked-on-owner 0 in the issue list itself. The open-PR population is treated separately below.

## 7. Open PRs in the owned repositories (metadata review, not a diff review)

`Icarus-engine` has 6 open PRs. #301 is this lane's. The other five are pre-existing drafts owned by earlier sessions: #299 (Data health allowlist dormancy), #260 (Engine auth and federated data status), #209 (FR-1 provenance), #142 (FR-1 implementation stack), plus older stacked research drafts. All are draft, none is merged by this lane, and none was reviewed line by line here — that is stated rather than implied.

`divine-providence` has 1 open PR: #61 "Keep engine credentials on loopback and refuse proxy or redirect hops" (draft, head `d8b49aee`, 3 files, +125/−3, `mergeable_state: clean`). It claims 12 new offline regressions and "Full Divine suite 185 passed and 3 platform skips"; this lane's own run of that suite today gives 173 passed / 3 skipped on `main`, so the PR's number cannot be checked without checking out its head, which this checkpoint does not claim.

## 8. New issues filed from the audit

| Issue | Finding |
|---|---|
| #302 | `cl_lab.watch` collects `scheduled_runs_24h` for both frequent crons and `assess()` never reads it. The module docstring lists delivery as monitored and `docs/CL_LAB.md` records an early RED that cited "peer export delivered 5 scheduled runs in 24 h against a `*/10` cron"; the current code has no path that could produce such a reason. Live value at 2026-12-06T17:39Z: `{"interrepo-peer-intelligence": 2, "restored-five-durability-watchdog": 6}`. Not fixed because the cadence threshold is an owner policy decision, not a bug fix. |
| (blocked) | The unattributable-event defect is repaired in #301. A companion issue recording it was refused three times with HTTP 403 by the integration; the PR body carries the full reproduction and evidence instead. Recorded rather than explained. |

## 9. Owner-only and cross-lane items

1. **`Icarus` branch protection (CORE lane + owner).** Required check `verify-receipt` blocks the gate's own acceptance push. Options: add the Actions app / `github-actions[bot]` to the ruleset bypass list, drop `verify-receipt` from the required set for that path, or change the persistence job to a PR-based flow (which needs a workflow change in `Icarus`). Until one is chosen, #300 stays RED by design.
2. **Delivery-threshold policy (#302).** Expected cadence per workflow, tolerated shortfall, and whether a shortfall is RED or DEGRADED.
3. **`divine-providence` PR #61 review.** A real second reviewer is needed; this lane did not review its diff.
4. **Pre-existing malformed event.** `20261004T205539Z-hybrid-loop-fabric-account-migration-audit.json` is historical evidence. Rewriting or deleting it is an owner decision; the repaired monitor now reports it instead of hiding it.
5. **Cross-lane note (not fixed here).** `icarus-owner-actions` issue #132 reports that the repository is `public` while its description and O18 say it must stay private. That is a sibling-lane security item.

## 10. Remaining work and next minimum experiment

- Re-run the canonical gate once the protection decision lands and confirm #300 closes itself (the monitor closes the issue on GREEN automatically; no manual close).
- Hosted CI for PR #301 is the next gate on this lane's repair.
- The paired research-contract question — whether `divine-providence`'s 12 declared subsystems and the engine's exposed surface actually agree — was not completed in this session and is not claimed.
- `tests_cl` dependency gap: the `dev` extra should probably carry numpy/pandas/scipy, since CI runs that suite separately. Presented as an observation, not filed, because it may be deliberate.

## 11. Ledger receipt

Files written by this lane: this checkpoint, and `handoffs/ICARUS-INDEX.md`. The commit and blob hashes are returned by the write receipt; they are not embedded here because that would change the content being hashed. No other repository, file or project was modified by this checkpoint.
