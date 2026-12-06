# Correction, 20:26Z: the token exists but cannot write

The addendum's request was met: `GITHUB_TOKEN` now exists in the environment and
it is a fine-grained PAT (`github_pat_`, 93 chars). It authenticates for **read**:
`git ls-remote` returns all refs (exit 0) and the REST API returns 200.

It cannot write. Every content-bearing write is refused at the permission layer,
not by throttling:

```
$ curl -X POST .../git/refs -d '{"ref":"refs/heads/probe/token-write-check",...}'
HTTP/2 403
x-accepted-github-permissions: contents=write; contents=write,workflows=write
x-ratelimit-remaining: 4571
{"message": "Resource not accessible by personal access token"}

$ git push origin HEAD:refs/heads/test/board-age-cases
remote: Permission to reppiks490/icarus-owner-actions.git denied to reppiks490.
fatal: ... The requested URL returned error: 403
```

Rate limit remaining 4571 rules out throttling; the accepted permission line names
the missing grant. The token needs **Contents: Read and write** on
`reppiks490/icarus-owner-actions` (and on this ledger repo for checkpoints).

Confirmed with the same token: `GET /repos/.../icarus-owner-actions` reports
`permissions.push: true` (the account's role), `private: false`, `main` at
`9ac1216`. Read access to both repos works.
