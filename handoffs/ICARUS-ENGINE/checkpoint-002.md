# ICARUS ENGINE checkpoint 002 — Tier-1 fail-closed follow-ups and canonical-gate cadence audit

## 1. Scope

Continuation of `ICARUS-ENGINE/checkpoint-001.md` (same session, same lane, coordinating writer). This phase landed five Tier-1 follow-ups on a stacked PR, then audited the live canonical gate read-only. Nothing was merged, force-pushed, or changed in `Icarus`, `icarus-owner-actions`, `divine-providence`, or the sibling research repositories. Issues #6/#7 remain unfiled by instruction.

## 2. Delivered: stacked PR #309

| Item | Value |
|---|---|
| PR | #309 — https://github.com/reppiks490/Icarus-engine/pull/309 |
| Base | `fix/cl-fail-closed-verdicts` @ `c4eb2c9d` (PR #308 head, untouched) |
| Head | `f7cc2464` — commits `31d6b03`, `94033b8`, `f7cc2464` |
| Diff | 10 files, +630/−125; tree `46c727ebf807f507f0136c41a528a4ce89363607` |
| State | open, ready for review, **not merged** |

The five changes:

1. **Peer bound is a policy row.** `peer_packet` (`max_age_s = 1800`, override `CL_WATCH_PEER_PACKET_MAX_AGE_S`) replaces `FRESH_S` in `cl_lab/watch.py`; a policy without the row yields UNKNOWN instead of a guessed bound.
2. **Canonical cadence derived remotely.** `collect()` reads `reppiks490/Icarus@main:.github/workflows/live-engine-federation-gate.yml` through the monitor's existing authenticated client; `load_policy(remote_texts=...)` parses `schedule:`; a failed read keeps the documented 1/day default and records `schedule_derivation` plus `schedule_fallback_reason` in the health record.
3. **Floors count success only.** `scheduled_runs_24h()` returns `{"attempted", "succeeded"}` from two queries; `assess()` floors on `succeeded` and reports `attempted` as diagnostic context.
4. **Non-derivable cron is UNKNOWN.** A schedule restricted by day-of-month/month/day-of-week sets `cadence_unknown` and clears the floor, producing UNKNOWN rather than a silent ungated pass.
5. **One parser, no 9999.** `icarus_engine/timeutil.py:parse_aware_utc()` is shared by watch and sentinel; the sentinel's `9999`-hour bound became an explicit `max_age_h: None` event-driven row.

Verification (actual output):

```text
failing-first on c4eb2c9d: 10 failed, 1 passed — PRE_EXIT:1
root suite: 1452 passed, 17 subtests passed — exit 0
tests_cl: 190 passed, 1 skipped — exit 0
MCP gate: OK: 5 critical path(s), 2 event(s) — exit 0
hosted CI on f7cc2464: 15 checks, 14 success, 1 skipped (collect), 0 failures; CLEAN / MERGEABLE
```

The published tree equals the verified local tree `46c727eb…`; all ten blob SHAs match (for example `cl_lab/watch.py` `519b5f81`, `icarus_engine/federation_watch_policy.py` `072d536e`, `icarus_engine/timeutil.py` `d83e08f9`, the live fixture `1a8a0ff2`, `tests_cl/test_watch_policy.py` `37db0d57`).

## 3. Live read of the sibling workflow

`watch.collect(".", token=…)` with no stubs on 2026-12-06 read 22,861 bytes from `reppiks490/Icarus@main`. The entire schedule block:

```yaml
  schedule:
    - cron: "17 */6 * * *"
```

Derived: 4 expected runs/day, floor 2, `schedule_derivation: remote`, `schedule_fallback_reason: None`. The block is pinned verbatim at `tests_cl/fixtures/live_engine_federation_gate_schedule.txt` and asserted by `test_live_icarus_schedule_block_derives_four_runs_and_floor_two`.

## 4. Audit: the configured 4/day schedule does not fire 4/day

Read-only, from the Actions API:

- 171 `schedule` runs since 2026-10-03. Average per day: Oct 3.38, Nov 2.13, Dec 1.50.
- Daily-run distribution: 13 days at 4, 19 at 3, 29 at 2, 4 at 1.
- Recent attempts/successes: Dec 1 1/0, Dec 2 1/0, Dec 3 1/1, Dec 4 2/2, Dec 5 2/1, Dec 6 2/0.
- Gaps between runs are 10.5–13.2 h; runs cluster near 07:30 and 20:30 UTC rather than the 00:17/06:17/12:17/18:17 cron slots. At 00:54 UTC on Dec 7 the 00:17 slot had not fired.

So the monitor's live `{"attempted": 2, "succeeded": 0}` is accurate, not a counting bug: the lane is configured for 4/day but is delivering about 2/day, trending down. GitHub documents that scheduled workflows can be delayed and queued jobs dropped, and dropped runs leave no trace (https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows).

## 5. Why the latest canonical run is RED

Run `47698056936` (2026-12-06T20:28Z): the validation job succeeds 20:30:35–20:35:24; the `Persist canonical Icarus-engine acceptance` job fails at step 7 `Commit canonical acceptance` after five retries:

```text
remote: error: GH006: Protected branch update failed for refs/heads/main.
remote: - Required status check "verify-receipt" is expected.
! [remote rejected] HEAD -> main (protected branch hook declined)
```

Timeline: the `verify` workflow that creates `verify-receipt` was created `2026-12-05T08:08:55Z`; the last successful acceptance push was `fd9dd829` at `2026-12-05T07:51:39Z`; the first failing scheduled run was `20:28:58Z` the same day. The acceptance commit carries `[skip ci]`, so the push can never produce the required check — a structural deadlock in `reppiks490/Icarus`, not a federation-contract failure and not fixable from the engine lane.

Other live RED reasons at audit time: peer packet age 18,968.8 s against 1800 s; engine event contract last success 4,227,375 s (~48.9 days) against 45 days; watchdog 8 successes against a floor of 144.

## 6. Ranked follow-ups (none started)

1. Break the acceptance-push deadlock: acceptance PR + `verify-receipt`, or a narrowly scoped ruleset bypass for the persistence actor.
2. Recalibrate canonical floors from observed delivery (4/day configured, ~2/day observed) so the gate reports under-fire honestly.
3. Stage-attributed failure reporting so branch-protection persistence failures are distinguishable from federation failures.
4. #6 whole-push diffing in the provenance gate.
5. Peer-packet producer freshness (why the packet was 18,968.8 s old).
6. Engine event-contract reset/retire decision (last success ~48.9 days).
7. #7 GREEN-unreachable chained delivery (needs a measured heartbeat or an expiring accepted-gap registry).
8. Schedule canary / external trigger to detect under-firing independently of GitHub's scheduler.

## 7. Constraints honoured

No merge; no force-push; no change to #304/#305/#307/#308; no workflow change; issues #6/#7 not filed; `execution_authorized` remains false. #308 remains open at `c4eb2c9d`; #309 remains open, ready and unmerged.

## 8. Ledger receipt

Files added by this delivery: `ICARUS-ENGINE/checkpoint-001.md` (written earlier in the session, previously untracked; published byte-exactly) and this checkpoint. `ICARUS-INDEX.md` was already present on `main` and is unchanged. PR #309's ten file blobs were re-verified against the local tree before this note; no engine repository was written to by this record.
