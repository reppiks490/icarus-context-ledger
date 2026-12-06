# checkpoint 006 (part 3 of 3) — audit, state, owner-only

## 5. Audit — one real defect out of three targets

- **Two-level transitive walk: not a defect.** Rows VERIFIED in `WP-a`, package
deps `WP-a -> WP-b -> WP-c`, `WP-c` DISCOVERED: `certified: False,
  uncertified: 202`. The walk reaches two levels; #146's
  `test_a_two_step_uncertified_dependency_is_found` pins it.
- **Retention vs a `blocked` summary: real, issue #151.** `START` + `COMPLETE`
  + summary `result: blocked`, retention 14 days: before `active=0 terminal=1`,
  after `active=1 terminal=0 stale=1`. Two event files removed. Retention decides
  from events and never asks what the summary says, so it deletes the only
  terminal receipt and the row becomes reclaimable work purely because retention
  ran. #151 proposes two fix shapes and does not choose between them.
- **Two sessions reserving one target: not a defect.** Two CLAIM events on
  `coordination_fabric/__init__.py` give `active: 2, collisions: 1` with the pair
  and path named. Collision detection does what it claims.

## 6. State

- Open from this lane: PR #150 (cycle regression, draft, test-only).
- Branch `fix/board-age-behavioural`: exists, empty; delete or reuse.
- Issues: #149, #151 opened; #144, #145, #148 still open.
- Suite on merged `main`: 99 tests; 116 with the ready #142 file applied.
- Checkpoint-005 remains the last single-file checkpoint; this one is split
  because of the write ceiling recorded in part 1.

## 7. Owner-only, one line each

- Review and merge #150 (test-only, four tests, no compiler change).
- Land the ready #142 file on `fix/board-age-behavioural`, open the PR, close #142.
- #151: choose prune-only-on-terminal-summary, or keep-the-terminal-event.
- Clock bound: apply the `_stamp()` block and the four named tests when the write
  path accepts a 25 KB payload.
- #145: apply the wording once someone who can read the file edits it.
