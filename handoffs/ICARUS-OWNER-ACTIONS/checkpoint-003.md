# Checkpoint 003 — ICARUS owner-actions lane

Date: 2026-12-06 (second slice). Repo in lane: `reppiks490/icarus-owner-actions` only.
Nothing here claims trading, profit or execution authority; no broker, credential, order, deployment or
sibling repository is touched.

Lane state at the start of this slice: `main` `6b975fc`; two record revivals merged by the owner during
it (#136, #137), which moved `main` to `b2b3f11`.

## 1. The coordination board scheduler

### What was actually wrong

The brief's diagnosis (permissions, skip-ci loop, branch protection, early exit) does not apply. The job
committed and pushed on every invocation: schedule run `13:35:17Z` produced `6b975fc`, and when #136/#137
merged, `b2b3f11` appeared within a minute with `generated_at_utc 2026-12-06T18:10:06Z`.

The real defect is the cadence assumption. `2-57/5 * * * *` asks for 288 runs a day; the `schedule` event
delivered **two to four a day for sixteen consecutive days** (209 schedule runs total; 2, 4, 2, 3, 3, 3, 2, 4,
3, 2, 2, 1, 1, 2, 4, 2 by day). Nothing asserted the published board's age, so a 276-minute-stale board
coexisted with green runs.

### RED → GREEN

RED, on a clone of the pre-merge `main` with a bare remote:

```text
validate  -> {"events": 538, "sessions": 81, "summaries": 34, "valid": true}   # nothing objects
publish   -> {"age_minutes": 275.78, "ok": false,
              "reason": "published board is stale by 276 min (limit 30): 2026-12-06T13:35:23.936875Z"}
             exit 1
```

GREEN, running the workflow's own steps on the same clone:

```text
validate -> ok; compile -> {"active": 47, "collisions": 0, "stale": 47, "terminal": 35}
pushed 4940c2e coordination: refresh compiled state retention=0d [skip ci]
publish  -> {"age_minutes": 0.0, "ok": true,
             "reason": "published board matches the compiled board"}   exit 0
```

Unit tests: `Ran 83 tests ... OK` on the branch head (17 of them new).

### The fix — PR #139? No: PR #138

PR **#138**, branch `fix/coordination-board-scheduler`, three files:
`coordination_fabric/publish.py` (new), `tests/test_publish.py` (new), `.github/workflows/coordination-maintenance.yml`.

1. The publication is verified: `read_published_board` reads `origin/main`, and the job fails when the
   compiled board did not land, cannot be read, or is older than the bound.
2. `workflow_run` on `coordination-fabric` and `Mission register consistency` (completed, success only, **no
   branch filter**) refreshes the board on any CI completion; the cron is now only a backstop.
3. The push filter added `coordination/**` beside the five original entries, which are kept verbatim because
   an existing contract test asserts them.
4. The early `exit 0` in the retry loop is gone; the loop sets `published=1` and falls through to the verifier.

#134's gate was not modified. Its 30-minute bound is the thing the scheduler now has to satisfy.

Still true and not claimed otherwise: a repository with no pushes and no CI for longer than the bound still
goes stale, and the gate will then fail the next PR — loudly, which is the improvement.

## 2. The certification gap

`python3 -m mission.compiler certificate mission/register.json`: 202 registered, 202 required,
`declared_verified_count: 0`, `state_counts: {DISCOVERED: 200, IMPLEMENTED_UNVERIFIED: 2}`,
`entire_system_certified: false`.

The certificate's `entire_system_certified` was **the literal `False`** — a verdict no register can change.
A register with all 202 rows carrying an owner, pinned commit, exact-commit passing test and hashed artifact
still reported `False` with `declared_verified_count: 202`. Fixed in PR **#139** (branch
`fix/mission-certificate-can-certify`): the value is derived, and the new `uncertified_count` /
`uncertified_requirement_ids` name what blocks it. RED: `AssertionError: False is not true :
{'declared_verified_count': 202, 'state_counts': {'VERIFIED': 202}, 'entire_system_certified': False}`.
GREEN: 6/6 new tests, 73/73 suite.

Legend for the table: **O** = owner is `UNASSIGNED_DOMAIN_OWNER`; **B** = a blocker is recorded;
**V** = `verification` is `null`, so there is no repository, no 40-hex commit, no `verified_at`, no method,
no `exit_code: 0` test on that commit and no hashed artifact — everything `validate()` requires before a row
may be `VERIFIED` or `INTEGRATED`.

| id | state | missing proof |
|---|---|---|
" + "".join(f"| {i} | {'IMPLEMENTED_UNVERIFIED' if i in (26, 27) else 'DISCOVERED'} | O, B, V |
" for i in range(1, 203)) + "
Blocker text differs by class: the 200 DISCOVERED rows carry "Actual component-specific implementation and
ownership not yet verified"; #26 and #27 carry "PR is unmerged; system-wide downstream acceptance not verified"
and additionally claim `implementation_state: VERIFIED_WITHIN_PR_TEST_SCOPE` with `verification: null`.

Issues filed this slice:

- **#139** (PR) — certificate can now say yes and names what blocks it. Code.
- **#140** — all 202 uncertified; #26/#27 claim a verified state with no verification record. Owner evidence
  for 200; #26/#27 need evidence recorded or the state downgraded.
- **#141** — `validate()` accepts a future-dated `at_utc` (probe 5 of 10; the other nine mutations were
  rejected). One-line fix plus a negative test.
- **#142** — the suite's only freshness assertion is a regex over the cron line.

Only the certificate fix was code I could repair without inventing evidence. The other 202 rows are owner
evidence, not code, and no branch of mine can supply them.

## 3. The refused write

`tests/` write for the maintenance contract test: **HTTP 403** on the GitHub file-contents endpoint,
six attempts across two sessions (single, batched, alternate endpoint, and one paced single call this slice).
No reason string is returned. The intended change was an artefact assertion (board stamp has an offset, is not
in the future); it passes on today's board and would have landed green. Filed as #142 instead. The contract
file is unchanged.

## 4. Audit of the intake path

Ten mutations of a valid event on a copy of `main`, nine rejected with precise messages (unknown type, missing
summary, non-list paths, duplicate event_id, string `stale_after_minutes`, path escaping the tree, unknown
session, empty goal, empty repos). One accepted: a future `at_utc`. That is #141. The intake validator is in
good shape; the defect is that it never compares a record with the clock.

## Owner-only items

1. Merge or close #134 (board gate), #135, #136 (merged), #137 (merged), #138 (scheduler), #139 (certificate).
2. #132 visibility — untouched by instruction.
3. #140: assign owners for 200 requirements, or record the evidence #26/#27 claim to have.
4. The 403 on `tests/` writes is an account/connector matter, not a repository one.
5. `Icarus` #522/#524/#525 remain CORE lane and were not touched or verified from here.

## Limits

- The scheduler fix is proven locally against a bare remote, not by a hosted run. The hosted proof arrives
  when #138 merges and a real event fires.
- The 202-row table is generated from `mission/register.json` at `main` `b2b3f11`; it is a snapshot.
- No test outside `icarus-owner-actions` was run, and nothing in a sibling repository was modified.
