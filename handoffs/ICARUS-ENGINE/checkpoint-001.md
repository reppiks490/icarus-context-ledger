# ICARUS ENGINE checkpoint 001

Job `ICARUS-ENGINE-2026-12-06`, ENGINE lane. Owned repos: `Icarus-engine`, `divine-providence`; ledger coordination only. `execution_authorized` false. Python 3.12.3; engine cloned `--filter=blob:none --depth 1` (1.1 GB vs ~15 GB); writes via GitHub API, no git credentials.

## #300: not a contract failure — a persistence failure

Run `47623267420` (`Icarus`, `live-engine-federation-gate.yml`, `fd9dd82`, 07:31:16Z): validation job **success**; persistence job **failed** at step 7 "Commit canonical acceptance". Job log `146000198445` shows commit succeeded, rebase clean, then five rejections:

```text
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: - Required status check "verify-receipt" is expected.
Failed to persist federation acceptance after 5 optimistic push attempts.
```

Root cause: `Icarus` main requires the `verify-receipt` check; the gate pushes with `GITHUB_TOKEN`, and a push-created commit cannot already satisfy a required check, so the server discards it. Not fixable from this lane (workflow and protection live in `Icarus`; setting needs admin). Relaxing `cl_lab.watch` is forbidden, so the RED stands.

History: 428 fail (`fd9dd82`), 427 fail (`fd9dd82`), 426 success (`2865bdb`) whose push created `fd9dd82`; protection appeared between 2026-12-05T07:51Z and 20:28Z.

Repro: `cd Icarus-engine && python -m cl_lab.watch --out /tmp/fedhealth-now.json` → `{"verdict":"RED","reasons":["canonical_gate: failure (2026-12-06T07:31:16Z, fd9dd82)"]}`.

## Suites

- engine default suite: exit 0, **1442 passed / 17 subtests**
- `tests_cl`: exit 0 (needs numpy/pandas/scipy; `dev` extra omits them — dependency gap, not code failure)
- `divine-providence`: **173 passed, 3 skipped**, exit 0

No assertion changed to reach these.

## Repair (draft PR #301)

`malformed_events()` gated on `source` before `required_fields`, so an event with no source was skipped: 1 of 3,521 files (`20261004T205539Z-hybrid-loop-fabric-account-migration-audit.json`, 9 missing fields) was invisible while the monitor printed `malformed_events: []`.

RED first: `assert [] == ['blank.json:...t_utc,source']`. After: blank/missing source always reported and always names `source`; unlisted-but-present sources stay out of scope; four legacy blob SHAs keep their exception.

Branch `fix/cl-watch-unattributed-event` @ `7658a3a4` (from `64d0114c`), 2 files +34/−2. Hosted CI run `47681242158` all success (`core runs with zero dependencies`, `every CLI path`, `MCP interface provenance contract`, `pytest 3.11/3.12/3.13`); annotations not opened. Live monitor now adds `1 malformed custom-agent event(s)`.

## Triage (API-corrected)

Brief said 8+1 issues; actual open issues **3** (`Icarus-engine`) and **0** (`divine-providence`) before these writes.

- #300 real defect, outside this repo
- #229 stale/awareness-only (2026-10-22, 0 comments)
- #11 stale/diagnostic (2026-09-29, `execution_authorized=false`)
- DP: no issues; PR #61 draft, 3 files +125/−3, clean, claimed 185 tests not re-run

Counts: real 1 · stale 2 · duplicate 0 · blocked-on-owner 0.

## Filed

- #302 `scheduled_runs_24h` collected never assessed (live `{interrepo-peer-intelligence: 2, restored-five-durability-watchdog: 6}`; docs call delivery monitored). Threshold is owner policy.
- #303 the repaired fail-open.

## Owner-only

1. `Icarus` protection: bypass Actions, drop `verify-receipt` for that path, or move persistence to a PR flow.
2. Delivery thresholds (#302).
3. DP #61 review.
4. Disposition of the historical malformed event.
5. `icarus-context-ledger` is **public** although described private; not changed.
6. Cross-lane: `icarus-owner-actions` #132 same class of mismatch.

## Next

Re-run the gate after the protection decision; engine↔providence contract-drift comparison not completed and not claimed.
