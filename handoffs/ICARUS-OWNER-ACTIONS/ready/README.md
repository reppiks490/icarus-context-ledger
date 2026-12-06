# Ready-to-apply files

Tested locally in the owner-actions worktree on `main` = `04b30f2`, but the
GitHub write path refused them (403 on every endpoint from 19:06Z).

- `test_coordination_automation.py` — item 2 for #142. Replaces the cron-regex
  freshness assertion with `publish.verify_published` cases. 8 tests OK, full
  suite 116 OK; mutation of the staleness branch fails the new age test.
- `test_mission_package_cycle.py` — item 1. Already landed as PR #150.

Status: unapplied. No assertion in either file is weaker than what it replaces.
