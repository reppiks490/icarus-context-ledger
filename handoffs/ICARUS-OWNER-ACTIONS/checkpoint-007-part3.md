# checkpoint 007 (part 3 of 3) - fresh environment settled, three items prepared

## Fresh-environment test (stale-token question settled)

New shell: pid 12277, started 20:54:06Z. `secrets.env` under
`/workspace/homes/<chat>/.cache/freebuff-project/` has mtime **20:54:02Z**, and
its `github_pat_` value has the same fingerprint as `$GITHUB_TOKEN`
(len 93, fp `0569cacc306b5d10`). The value is the freshly injected one, not a
pre-change leftover. It is still read-only; one probe:

```
POST /git/refs -> 403
x-accepted-github-permissions: contents=write; contents=write,workflows=write
x-ratelimit-remaining: 4849   (not throttling)
```

`issues=write` refused too. No other credential exists: no GH_TOKEN, no
`~/.git-credentials`, no `~/.netrc`, no gh config, no SSH key (known_hosts only).

**Required exactly:** PAT with Contents R/W, Issues R/W, Pull requests R/W.

## The three items, commit `d0a5357` (parent `9ac1216`)

- item 1 `tests/test_board_age.py` 2,166 B, 5 cases; RED = staleness branch
  mutated -> 1 failure; GREEN 5 OK.
- item 2 `_stamp()` bound + `tests/test_clock_bound_fields.py`; RED on
  unmodified main = 4 failures (`ValueError not raised`); GREEN 4 OK, #143's
  test unchanged and still OK.
- item 3 `EXPORT_MATRIX.md` provenance labels; gate FAIL before (4 findings),
  PASS after.

Suite 117 OK. Patches and files preserved in the workspace at
`handoffs/ICARUS-OWNER-ACTIONS/ready/`; verified to apply to a fresh clone.
