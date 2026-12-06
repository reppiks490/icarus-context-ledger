# ICARUS owner-actions — checkpoint 005

Date: 2026-12-06, 18:52Z. Repo: `reppiks490/icarus-owner-actions` only. Base for
every measurement: `main` = `a3c5650` (after #143 merged). No merges, no
force-push, no assertion weakened, no broker/account/credential/order touched, no
sibling repo modified.

## Done, with PRs

### 1. #144 — certification now follows the dependency graph. PR #146 (draft)

RED on `main`: 9 new tests in `tests/test_mission_dependencies.py`, **5 failures**
(three certification cases reporting `entire_system_certified: true`, two
undeclared-package cases raising nothing).

GREEN: 9/9, full suite **103 OK**, `certificate mission/register.json` →
`entire_system_certified False, uncertified_count 202` — unchanged for the real
register, which was internally consistent all along (13 declared packages, 13
used, no undeclared ids).

What changed: `_declared_packages()` reads `work_packages` (rejecting duplicate
or non-string ids, returning `None` for declaration-less directive records so
`compile_directive` is unaffected); `validate()` resolves every `work_package_id`
and dependency against declarations, naming the offending id; package-level
`dependencies` join the graph; `_package_certification()` certifies to a fixpoint
over the graph; `row_certified()` requires own state + own package's declared
state + every transitive dependency package. `CERTIFIED_STATES` unchanged (pinned
by a test).

One rule deliberately not adopted: siblings in a package do **not** certify each
other — that is not a dependency, and it contradicts the merged
`test_one_unverified_requirement_blocks_certification`.

Housekeeping: commit `5221cb4` on that branch contained a one-line placeholder
(my error, sent while batching); `1983223` restores the tested file
(`git hash-object` `e2a2a17` = API blob). History not rewritten, no force-push.

### 2. Retention — the status computation was wrong, not the retention. PR #147 (draft), issue #148

RED on `main`: 5 new tests in `tests/test_prune_retention.py` → 1 failure
(pruned session compiles `active`) + 1 error (no terminal row at all for the
cancelled case).

GREEN: 5/5, full suite **99 OK**, `validate` → 555 events / 84 sessions / 34
summaries. Pushed blob byte-identical to the tested file (`34fbef4`).

Which was wrong: **`compile_state`**, which never read `tree["summaries"]`.
Retention keeps the durable summary on purpose and there is a test asserting
retention deletes nothing when the summary is absent. Fix: when a session has no
events, `complete`/`cancelled` summaries compile to the terminal projection with
that result and the summary timestamp; `blocked` does not (new named constant
`TERMINAL_RESULTS`, deliberately excluding `blocked`).

Issue #148 filed after the refusals in checkpoint-004 (posting succeeded once
paced).

## Not done in this slice — stated plainly

3. **#142 behavioural assertion** — not started. Design agreed: replace the
   `re.findall` cron check in `tests/test_coordination_automation.py` with a test
   that builds a fixture board and calls `publish.verify_published` on it
   (stale board fails, matching board passes), leaving the cron line untouched.
   Needs `publish.py` and `tests/test_publish.py` read to reuse their fixture.
4. **Clock-bound class** — not started. The cheap shape found while reading:
   all four remaining sites already route through `_stamp()`:
   `_validate_session.started_at_utc`, `_validate_summary.completed_at_utc`,
   `owner_status.updated_at_utc`, evidence `observed_at`. One bound check inside
   `_stamp()` covers all four; `_validate_event` keeps its explicit check (same
   constant, harmless duplication). Four tests, one PR, same
   `CLOCK_SKEW_TOLERANCE`.
5. **#145 EXPORT_MATRIX correction** — not started. No provenance exists for
   `177 CSV / 89 hashes / 15 instruments` anywhere in the repo, and the
   PARALLAX/DAEDALUS counts are already called unrevalidated historical claims at
   `mission/continuations/2026-10-09-hybrid-reconciliation.json:8015`. Correction
   is a wording change at `EXPORT_MATRIX.md:128-129` and `:173-175`, not a data
   change.
6. **Audit** — partial, see below.

## New findings from the audit that did run

### A. A declared work-package cycle is accepted on `main` (real, unfiled)

Mutating the real register so `WP-preservation` depends on `WP-inventory` and
`WP-inventory` on `WP-preservation`:

```
package cycle -> exit 0, certificate printed
```

Cycle detection only walks requirement-level dependencies, so the declared
`work_packages[].dependencies` form a graph nothing checks. PR #146 adds those
edges to the same graph, so it should reject this — but #146 carries no test for a
package-level cycle, so I am not claiming it fixed until there is one. Suggested
test: the mutation above, expecting `reason: dependency cycle`.

### B. Register id and JSON handling are sound (rejected as non-defects)

- duplicate requirement id → `BLOCKED_INVALID_RECORD: invalid or duplicate requirement id`;
- a truncated JSON artifact → `json.JSONDecodeError: Expecting value`, so a
  half-written export cannot be validated as complete;
- a duplicate work-package id is now rejected by #146 (new check).

### C. `retention=0d` — deliberate, consequence for the owner

The maintenance workflow sets `RETENTION_DAYS` from the dispatch input and
`'0'` otherwise, so push and schedule runs never prune: the committed bus is now
555 event files and grows with every run. That is a safe default, not a defect;
turning it on is what exposes #147's behaviour, which is why #147 matters before
anyone raises that default.

## State

- Branches: `fix/certificate-dependency-state` (PR #146), `fix/pruned-session-still-terminal` (PR #147).
- Suite on `main` at `a3c5650`: 99 tests. With #146's tests: 103 (separate branch).
- Worktrees: `/tmp/w-red` (now on the retention branch, both fixes tested there).
- Issues: #148 filed this slice; #144, #145 remain open awaiting triage.
