# ICARUS lane index

Coordinating index for the four parallel Icarus lanes. Written by the ENGINE lane as coordinating writer, **corrected against the GitHub API on 2026-12-07T03:57Z**, not taken from a lane's own prose. Where a lane's checkpoint and the API disagree, the API number is what appears here. Only the counts were refreshed on 2026-12-07T03:57Z; other lanes' checkpoint references and summaries were not re-derived and should be re-read from `handoffs/`. ENGINE checkpoint 002 records PR #309 and the canonical-gate cadence audit.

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

Open counts are `is:issue is:open` / `is:pr is:open` from the GitHub search API at the time above.

| Lane | Repositories | Open issues | Open PRs | Checkpoint | Verified state |
|---|---|---|---|---|---|
| CORE | `Icarus` | 29 | 21 | none yet | No CORE checkpoint exists. `Icarus` `main` is `fd9dd82` (2026-12-05T07:51Z) and is **protected with a required status check `verify-receipt`**, which is why the federation gate's own acceptance commit is rejected (`GH006`). That is the root cause of ENGINE's #300 and it is a CORE/owner item. |
| ENGINE | `Icarus-engine`, `divine-providence` | 7 | 10 | `ICARUS-ENGINE/checkpoint-001.md`, `ICARUS-ENGINE/checkpoint-002.md` | `Icarus-engine` default suite 1452 passed / 17 subtests; `tests_cl` 190 passed / 1 skipped; `divine-providence` 173 passed / 3 skipped. PR #301 open as draft (fail-open event scan); issue #302 filed (delivery counts never assessed). PR #309 open, ready, unmerged: five Tier-1 fail-closed follow-ups, 10 files, hosted CI 15 checks (14 success, 1 skipped). Canonical-gate audit (4/day configured vs ~2/day observed; GH006 `verify-receipt` deadlock) is in checkpoint-002. #300 root-caused, not closed. |
| OWNER-ACTIONS | `icarus-owner-actions` | 26 | 30 | `ICARUS-OWNER-ACTIONS/checkpoint-001.md` | Lane reports commit `01cb9e1`, draft PR #131, issues #132 and #133. The checkpoint states 8 pre-existing issues and 29 pre-existing PRs; the API now returns 10 and 30, i.e. that lane's own two issues and one PR have since landed. Its claim of three successful hosted `offline-record-gates` runs at `01cb9e1` is not independently re-verified here. |
| RESEARCH | `icarus-csv-evidence-lab`, `icarus-causal-router`, `icarus-oracle-blackbox`, `daedalus-research-os`, `aion-parallax-research` | 2 / 1 / 5 / 5 / 1 | 1 / 1 / 0 / 0 / 0 | none yet | Live activity: `icarus-csv-evidence-lab` PR #7 (point-in-time frame, draft), `icarus-causal-router` PR #13 (split isolation, draft). No RESEARCH checkpoint exists yet, so no lane-level claim is made. |

## 3. Cross-lane facts that matter to more than one lane

1. **#300 is a persistence failure, not a contract failure.** The gate's validation job passes; the persistence job cannot push because of `verify-receipt`. ENGINE cannot fix it (wrong repository) and must not hide it (the monitor never relaxes a check). The decision is CORE's workflow shape or the owner's ruleset bypass.
2. **Monitor honesty was repaired, not relaxed.** `Icarus-engine` PR #301 makes the federation monitor report events it previously skipped. Expect one extra RED reason (`1 malformed custom-agent event(s)`) once merged; that is the monitor becoming truthful about an event dated 2026-10-04.
3. **`icarus-owner-actions` visibility.** Its own issue #132 records the repository as `public` against a description and O18 that say it must stay private. Owner decision; recorded here because it is a security posture question, not a code defect.
4. **Brief numbers drift.** The ENGINE brief said 8 + 1 open issues; the API said 3 + 0 before this session's writes. Lane briefs should be treated as intent, not inventory.

## 4. Owner-only queue (all lanes)

- `Icarus` branch protection / `verify-receipt` decision (unblocks #300 and the gate).
- Delivery-threshold policy for `cl_lab.watch` (#302).
- Second review of `divine-providence` PR #61.
- Disposition of the 24 stale and 4 needs-work `icarus-owner-actions` PRs (from that lane's checkpoint).
- `icarus-owner-actions` public/private decision (#132).

## 5. Maintenance

Any lane may read this file. Only the coordinating writer updates it, and only from API-verified counts. A lane that believes a row is wrong should say so in its own checkpoint, not edit this index.
