# ICARUS owner-actions — checkpoint 004

Date: 2026-12-06. Repo: `reppiks490/icarus-owner-actions` only. Base tip for every
measurement below: `main` = `032647d` (after #138 `7263045` and #139 `555a007`
merged by the owner). No merges, no force-push, no assertion weakened, nothing
touched a broker, account, credential or order, no sibling repo modified.

## 1. Hosted publish gate — green on first CI run after #138

Runs on the new `main` tip: `47684715924` (push, head `7263045d`) and
`47684741132` (workflow_run, head `bc226bf1`). Both `success`. Job
`146193622476` step **"Verify the published board landed"** → `success`.

Board published by CI at `2026-12-06T18:21:39.020861Z`. Running the step's own
command locally against that tip printed, exit 0:

    {"age_minutes": 2.31, "compiled_stamp": "2026-12-06T18:21:39.020861Z",
     "ok": true, "published_stamp": "2026-12-06T18:21:39.020861Z",
     "reason": "published board matches the compiled board"}

Raw job log could not be downloaded: `GET /repos/reppiks490/icarus-owner-actions/actions/jobs/146193622476/logs`
returns `403 {"message": "Must have admin rights to Repository."}`. The step
result and the command output above are the evidence, not the log text: the
step's name and conclusion come from the runs API, and the JSON line is my
reproduction of that step on that same tip.

## 2. #141 — future `at_utc` — fixed, RED then GREEN, draft PR #143

Branch `fix/coordination-intake-future-timestamps` from `main`, commits
`cf17935` (fix) and `6e490f1` (tests), PR #143 draft.

RED (production code from `main`, `1826305`, zero occurrences of the constant):
a session plus one `PLAN` event dated `2027-12-06` was **ACCEPTED**. The test
module also failed at import before the fix; the behavioural RED is the
`ACCEPTED` result, not the ImportError.

GREEN: `python3 -m unittest tests.test_coordination_intake` → 5 tests OK;
`python3 -m unittest discover -s tests` → 94 tests OK; `python3 -m
coordination_fabric validate` → `{"events": 555, "sessions": 84,
"summaries": 34, "valid": true}`. The same tree now fails with `at_utc ... is
364 days, 23:59:59.998706 ahead of the validating clock (tolerance 0:05:00)`.

Bound: `CLOCK_SKEW_TOLERANCE = timedelta(minutes=5)` in
`coordination_fabric/__init__.py`, documented at the definition — not zero
(host/GitHub skew is real), not arbitrary (the same five minutes the board gate
allows its own `generated_at_utc`), with the reason written down (a future stamp
makes every age negative and reads as fresher than the record is). Enforced in
`_validate_event`, so normal events, orphan terminal receipts and the prune path
all pass through it. The pushed blob was verified byte-identical to the tested
file (`a0a8289`).

## 3. #142 — verdict: partly needed, keep open, narrowed

#138 satisfies the requirement: `publish.verify_published` asserts the published
board's stamp identity and age in the job, and `tests/test_publish.py` pins it
behaviourally. What remains is `tests/test_coordination_automation.py`, which
still asserts freshness as text (a cron regex containing `/5`, plus refusals of
`*/5` and top-of-hour). That pins schedule syntax, not freshness, and 209
`schedule` runs over 16 days (2–4 a day, one board 276 min stale) shows the cron
is not what keeps the board fresh.

Closing condition: that assertion becomes behavioural or is deleted as
superseded. Not blocked — a paced single write to that exact path succeeded this
slice — just not done here, because it deserves its own RED/GREEN rather than
riding on #143.

The verdict comment could not be posted: `POST
/repos/reppiks490/icarus-owner-actions/issues/142/comments` → 403 (see §6).

## 4. Expanded audit — four reproduced findings, none filed (issue creation 403)

### 4a. `prune` turns a completed session into an active/reclaimable one

Session with `START` 30 days ago and `COMPLETE` an hour later, plus summary
`result: complete`:

    before prune: active=0 terminal=1 status=complete
    prune removed 2 event files
    after  prune: active=1 terminal=0
       board shows: status=active latest=REGISTERED stale=True summary result on disk: complete

`compile_state` never reads `tree["summaries"]`; with the events gone the only
timestamp left is `started_at_utc`, so a pruned finished session reports as
reclaimable work. Reachable via the workflow's `retention_days` dispatch input
(`RETENTION_DAYS` is `0`, i.e. off, for push/schedule).

### 4b. Certification ignores dependency state

All 202 requirements made `VERIFIED` with the full evidence shape `validate()`
demands, every work package `DISCOVERED`, requirement 1 depending on
`WP-preservation` (`DISCOVERED`):

    exit 0  entire_system_certified: true  declared_verified_count: 202

`validate()` checks only `dep in packages`; `certificate()` derives
`entire_system_certified` from row states alone. A requirement whose dependency
is uncertified is counted certified, and the whole system can certify over a
graph of `DISCOVERED` packages.

### 4c. An undeclared work package is accepted

Same register with requirement 1's `work_package_id` set to
`WP-ghost-undeclared` (declared in no `work_packages` entry; 13 are declared):

    exit 0  entire_system_certified: true

`packages` is built from rows' `work_package_id` values, never from
`work_packages`, so any string a row uses becomes a valid package identity and a
valid dependency node. (Cycle detection, by contrast, does work.)

### 4d. Export matrix claims

`EXPORT_MATRIX.md:174-175` states the PARALLAX/DAEDALUS corpus counts (10 ZIPs,
659 members, 13,788,256 rows, 542 distinct contents, 803 CSVs) as fact, while the
mission's own record at
`mission/continuations/2026-10-09-hybrid-reconciliation.json:8015` calls them
"historical claims" whose "corpus-wide byte, row, availability and
representation revalidation cannot be completed from metadata". Separately,
`EXPORT_MATRIX.md:128-129` ("177 CSV files but only 89 distinct content hashes
and 15 distinct instrument names") has no provenance anywhere in the repo — grep
finds no other occurrence of those figures. A document may not present an
unrevalidated count as a measured one in the same file the mission uses for
export decisions.

## 5. Owner-only

Everything below is yours; I did none of it.

1. Review and merge PR #143 (#141), or reject it.
2. #142: decide behavioural-vs-delete for the freshness assertion; I can write
the PR on request.
3. File four issues from §4 (bodies ready in this checkpoint) once issue creation
works, or tell me to put them in as comments instead.
4. `_validate_summary.completed_at_utc`, `_validate_session.started_at_utc`,
`owner_status.updated_at_utc` and evidence `observed_at` share #141's defect
class and are not fixed by #143 — they need the same constant applied, one PR.
5. #140's uncertified-claims work and §4b/4c are adjacent: the register's
dependency edges are decorative today.

## 6. Connector fault, observed 2026-12-06 18:27–18:34Z

| endpoint | attempts | result |
|---|---|---|
| `PUT /repos/{o}/{r}/contents/{path}` (`tests/test_coordination_automation.py`) | 1, paced, single call | **201/200, no-op commit `efcf839`** — path writable |
| `POST /repos/{o}/{r}/issues` | 3 (one with labels, two without, one paced 45 s) | **403** |
| `POST /repos/{o}/{r}/issues/142/comments` | 2 (one batched, one single) | **403** |
| `GET /repos/{o}/{r}/contents/...`, `GET` runs/jobs, `PUT` file writes | several | 200 |

So the earlier reading — that this path was refused six times — was wrong: the
file endpoint accepts a paced single call. What is refused is issue *writing*
(create and comment), while reads and file commits on the same account succeed.
That is an account-level connector limitation on the issue endpoints, not a
repository permission problem, and I did not work around it by editing the
contract test or by posting findings into a file the owner did not ask for.

## State carried forward

- Draft PR #143 open; branch has the fix, the tests, and one no-op probe commit
  (`efcf839`, identical blob — drop it or ignore it, content is unchanged).
- Local worktrees: `/tmp/w-intake` (the PR branch, tested), `/tmp/w-red` (`main`
  at `032647d`, used for every reproduction above).
- Suite on `main` at `032647d`: 94 tests OK; `coordination_fabric validate`
  valid on 555 events / 84 sessions / 34 summaries.
