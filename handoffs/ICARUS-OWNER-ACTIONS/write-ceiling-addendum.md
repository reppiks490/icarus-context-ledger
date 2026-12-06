# Addendum, 19:25Z: the ceiling is throttling, and it tightened

Correction to the earlier claim of a ~2.9 KB size ceiling. Sizes achieved in
this session, in order: 555, 2,178, 1,922, 2,184, 2,445 B (19:11-19:15Z), then
169 B (19:18Z). Since 19:16Z every payload at 2,166 B or more has failed:
contents PUT x3, tree-with-inline-content, blob. Two backoffs were observed
before retrying (90 s, then 150 s) and both retries still returned 403.

So it is a request throttle that tightened during the session, not a fixed size
limit, and it now sits below 2.2 KB. Issue writes and branch creation still work;
only content-bearing writes are refused.

`git push` remains the only channel without a payload limit and it has no
credential: no token in the environment (env carries only HOME/LANG/LOGNAME/MAIL/
PATH/PWD/SHELL/TERM/USER), no `gh` binary, no `~/.netrc`, no `~/.git-credentials`,
`~/.ssh` holds only `known_hosts`. Remote is https://github.com/reppiks490/
icarus-owner-actions.git and anonymous push returns `remote: No anonymous write
access.` / `fatal: Authentication failed`.

Needed: a fine-grained PAT (contents: write on this repo) in `GITHUB_TOKEN`, or
`gh auth login`. Nothing else in this workspace can carry the file.
