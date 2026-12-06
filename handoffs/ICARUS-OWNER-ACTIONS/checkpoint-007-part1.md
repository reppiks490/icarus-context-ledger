# checkpoint 007 (part 1 of 2) — the token arrived, and it is read-only

## 1. The credential

`GITHUB_TOKEN` is now in the environment: fine-grained PAT (`github_pat_`, 93
chars). It authenticates for **read** and is refused for **every write**, on
every Icarus repo:

```
$ git ls-remote https://x-access-token:***@github.com/reppiks490/icarus-owner-actions.git
9ac121613284bdb60812e65f0798c6f43d26a7da	refs/heads/main
# exit 0, 30+ refs

$ git push origin HEAD:refs/heads/test/board-age-cases
remote: Permission to reppiks490/icarus-owner-actions.git denied to reppiks490.
fatal: unable to access ... The requested URL returned error: 403

$ curl -X POST .../git/refs
HTTP/2 403
x-accepted-github-permissions: contents=write; contents=write,workflows=write
x-ratelimit-remaining: 4571
{"message": "Resource not accessible by personal access token"}

$ curl -X POST .../issues
HTTP/2 403
x-accepted-github-permissions: issues=write
{"message": "Resource not accessible by personal access token"}
```

Probed on `icarus-owner-actions`, `icarus-context-ledger` and `Icarus-engine`:
`contents=write` refused on all three. `Icarus-engine` main is `e7cd681`;
`icarus-brain` returns 404. Rate limit remaining ~4,950 rules out throttling.

**Needed:** the same PAT with **Contents: Read and write** and **Issues: Read
and write** (Pull requests too, for PR creation), on the selected repos.
