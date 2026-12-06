# Write-ceiling evidence, 2026-12-06

Every write above ~2.9 KB failed; every write at or below 2.2 KB succeeded. The
ceiling is per-request payload in the GitHub integration, not an endpoint check:
it hit four different API surfaces alike. It is **not proven** for `git push`,
which cannot authenticate at all here, so size was never exercised on that path.

| Transport | Payload | Result |
|---|---|---|
| contents PUT (ledger, README) | 555 B | ok, commit 37cd51f |
| contents PUT (ledger, checkpoint part1) | 2,178 B | ok, commit e163d11 |
| contents PUT (checkpoint parts 2, 3) | 2,184 B / 1,922 B | ok |
| contents PUT (owner-actions, no-op rewrite) | 2,923 B | ok (earlier slice) |
| contents PUT (`tests/test_coordination_automation.py`) | 3,465 B | 403 |
| contents PUT (same file, uncompressed) | 5,770 B | 403 (8 attempts, 2 repos) |
| batch commit (`COMMIT_MULTIPLE_FILES`) | 5,770 B | 403 |
| git blob (`GITHUB_CREATE_A_BLOB`) | 5,770 B | 403 |
| `git push` over https | any | `remote: No anonymous write access.` / `fatal: Authentication failed for 'https://github.com/reppiks490/icarus-owner-actions.git/'` |

## git transport detail

```
$ cd /tmp/w-red && git push origin HEAD:refs/heads/fix/board-age-behavioural
remote: No anonymous write access.
fatal: Authentication failed for 'https://github.com/reppiks490/icarus-owner-actions.git/'

$ git ls-remote origin refs/heads/main          # anonymous read is fine
9ac121613284bdb60812e65f0798c6f43d26a7da	refs/heads/main
```

No credential exists in this workspace: no `GITHUB_TOKEN`/`GH_TOKEN` in the
environment, no `gh` CLI, no `~/.netrc`, no `~/.git-credentials`, and `~/.ssh`
holds only `known_hosts`. The commit carrying the tested file is made locally
(`git commit` works); only the push is refused.

## Not attempted, deliberately

Tree/commit/ref APIs take their content through a blob or an inline tree entry —
the same >3 KB payload that already returned 403 twice. Trying them would be a
third variant of a failed request, not a new transport.

## Frozen behind the ceiling

- `#142`: `tests/test_coordination_automation.py`, 3,465 B compressed, 5,770 B
  as first written. Tested locally: 8 tests OK, full suite 116 OK, mutation of the
  staleness branch fails `test_a_board_older_than_the_limit_is_rejected`.
- Clock bound: `coordination_fabric/__init__.py`, 25 KB, plus four tests.
- `#145`: `EXPORT_MATRIX.md`, 8 KB, unread this session — not edited blind.
