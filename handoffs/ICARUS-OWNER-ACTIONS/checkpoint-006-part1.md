# checkpoint 006 (part 1 of 3)

Base `main` = `04b30f2` (#146 `c7c07432`, #147 `04b30f26`). Owner-actions only;
no merges, no force-push, no assertion weakened, no broker/account/credential/order
touched, no sibling repo.

## The write path degraded to small payloads only

From 19:06Z every GitHub write over roughly 2 KB returned 403, on both repos and
all endpoints; a 555-byte write to the same ledger repo succeeded at 19:11Z. This
checkpoint is therefore split into three files of under 2 KB each, and the two
large uploads this slice needed (`coordination_fabric/__init__.py` 25 KB,
`EXPORT_MATRIX.md` 8 KB) could not be attempted at all. Nothing was weakened to
work around it: no assertion removed, no check skipped, no shortcut patch routed
through a new file to dodge the size ceiling.

## 1. Declared work-package cycle (issue #149, PR #150)

`a3c5650` accepted `WP-preservation` <-> `WP-inventory` and printed a certificate
with exit 0. Merged `main` returns `BLOCKED_INVALID_RECORD, dependency cycle`:
#146 closes it. It shipped untested, which is why the finding was still open.

PR #150 (`bd1a3a2`, draft, test-only) adds `tests/test_mission_package_cycle.py`:
two-package, self and three-package cycles rejected, acyclic chain valid.
`Ran 4 tests OK` on `04b30f2`; `FAILED (failures=3)` on `a3c5650`. Stated in the PR
as a regression test against merged code, not a fix of mine.

## 2. #142 (branch `fix/board-age-behavioural`, empty on the remote)

The cron-regex assertion is replaced by five cases on `publish.verify_published`:
recent+matching passes; 95 min vs 30 min limit fails naming staleness; a stamp
that did not land fails; unreadable board fails closed; one wiring assertion. No
schedule is asserted anywhere. `Ran 8 tests OK`, full suite `Ran 116 tests OK`.
RED by mutation: staleness branch -> `elif False` gives
`FAIL: test_a_board_older_than_the_limit_is_rejected`, which the cron assertion
could never detect.

Not landed: 5.7 KB write, refused eight times (batch commit, contents PUT, rename
and delete, new path, both repos). Ready file: `handoffs/ICARUS-OWNER-ACTIONS/
ready/test_coordination_automation.py` in the owner-actions workspace.
