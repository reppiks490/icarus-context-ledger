# ICARUS checkpoint — UMBRA defects #20 / #23

## 1. Job, role and origin

- **Job ID:** `UMBRA-DEFECTS-2026-12-06`
- **Role:** implementation worker (Freebuff/Codebuff cloud coding agent), owner-directed continuation of the prior chat's goal.
- **Originating private chat URL:** not visible to this worker; this session exposes no shareable transcript link. This checkpoint is not a transcript and contains no project content beyond what continuation needs.

## 2. Mission, scope, acceptance gate, protected constraints

**Mission.** Fix two source-verified defects in `reppiks490/umbra-sovereign-worlds`: issue #20 (Reality Court G01/G02 accept sparse settlement arrays) and issue #23 (advanced-lab placebo falsification does not execute independent simulations). Each fix required a reproduction that fails before the change, a fail-closed fix, the repository's own suite green, one new branch and one draft PR with the evidence in the body.

**Scope (files touched).**
`court.mjs`, `tests/court.test.mjs`, `docs/VERIFICATION.md`, `docs/HANDOFF.md` for #20.
`scripts/umbra_advanced_lab.mjs`, `tests/advanced_lab.test.mjs`, `docs/ADVANCED_WORKFLOWS_HANDOFF.md` for #23.

**Protected constraints honoured.** No merge, no deployment, no force-push, no branch protection change. Engine, civic, renderer, worker, workflow and registry files untouched. No other lane's files touched. No credentials, external services, live data, finance or personal data. No invented receipts: every number below comes from a command run in this session.

## 3. What actually changed — candidate vs verified artifact

Base commit for both branches: `main` @ `b18d8a1a68a46f634b7daf035ed07ff579b275e1`.

### Issue #20 — `fix/issue-20-sparse-settlements`

- Commit: `3aaf5a8a81e8244770eac90c81b52217e88d93b7`
- Draft PR: #54 `https://github.com/reppiks490/umbra-sovereign-worlds/pull/54`
- Change: one `settlementDefect(towns)` review gates G01, G02 and G03 — real array, exactly `SITE_COUNT` records, own index at every position (`hasOwnProperty`), plain object per record, finite nonnegative `p, food, water, energy, wealth, knowledge, infected, trait`. G07 reports `fail` (not `blocked`) when the settlement set is malformed. `runCourt` keeps returning structured rows; it throws only for a missing world or unsupported `ENGINE_VERSION`, now documented.
- Verified artifact identity (API blob SHA equals local `git hash-object` of the tested file):
  - `court.mjs` `d0c0cece15bd8ec00a50977f919ea479bd6bd979`
  - `tests/court.test.mjs` `29007e0008ea2aa99142b7954917173926585d4a`
  - `docs/VERIFICATION.md` `b16efcc852e681bcd26537cc50b0d4a3ba299fe1`
  - `docs/HANDOFF.md` `f6dcd82988bfe3a1580eb5eb93d50da738c50987`

### Issue #23 — `fix/issue-23-placebo-independent`

- Commits: `dc2aa4fed3528e6eb6831c0d63a9c40d14bb74bf` (tests + doc), `1c5295cb1a8527f84313e489a2f48546f39d06b6` (lab file). The first API commit omitted `scripts/umbra_advanced_lab.mjs`; the omission was detected from the API `changed_paths` list and corrected in the second commit on the same branch.
- Draft PR: #53 `https://github.com/reppiks490/umbra-sovereign-worlds/pull/53`
- Change: placebo case runs one memoised read plus one cache-bypassing execution, applies the same civic/finite-metric/tick/dense-settlement checks to both, and throws `PLACEBO_FALSIFICATION_DIVERGENCE` on a digest mismatch. `run()` reports `uniqueWorldStates` and `simulateCalls` separately and accepts a `simulateFn` injection point; `exact-replay` uses the same counted runner; `main()` runs only on direct invocation.
- Verified artifact identity (API blob SHA equals local `git hash-object`):
  - `scripts/umbra_advanced_lab.mjs` `13d2cf86c0387a5886e35a73c8578a49b605d204`
  - `tests/advanced_lab.test.mjs` `501472f73d0d9e6d4db7f5b700ee062d24ba0192`
  - `docs/ADVANCED_WORKFLOWS_HANDOFF.md` `f10efeb6bef292344ab0831e9942f31375f2c733`

## 4. Reproduction evidence

Runtime: Node v24.22.1, Linux container, repository cloned at base commit. Commands run from the repository root.

**#20 RED (tests added, fix not yet applied):** `node --test tests/court.test.mjs` → 13 tests, 9 pass, 4 fail, exit 1. Failures: sparse-array hole left G01 at `pass`; explicit `undefined` and `null` records threw `TypeError: Cannot read properties of undefined/null (reading 'p')` at `court.mjs:16`; sparse array with `tick > replayLimit` left G01/G02 at `pass`. Missing-field and non-finite-field cases already failed G02 and are kept as regression guards.

**#20 GREEN (after fix):** `node --test tests/court.test.mjs` → 13/13 pass, exit 0. `npm test` → 37/37 pass, exit 0 (baseline was 31/31 before the six new tests).

**#23 RED:** `node --test tests/advanced_lab.test.mjs` → 0 pass, 2 fail, exit 1. Instrumented case reported `simulateCalls = 1` against the required 2 (`1 !== 2`), and an injected divergent simulation produced no exception.

**#23 GREEN:** `node --test tests/advanced_lab.test.mjs` → 2/2 pass, exit 0. `npm test` → 33/33 pass, exit 0. `node --check scripts/umbra_advanced_lab.mjs` → ok. `node scripts/umbra_advanced_lab.mjs --validate` → catalog-valid, 5000 cases, digest `4c11246fabc16b9d53e3ce762c3f1c2050b254cde93b722d7ae0c4e6431b93a5`. `--id U1106` → status passed, `uniqueWorldStates: 1`, `simulateCalls: 2`, equal outcome digests.

**Independence disclosure.** All results above are this worker's local runs; no second party has reproduced them. The only fixture is the injected `simulateFn` used to force divergence in the #23 regression — a test double, not engine evidence.

**Coverage gaps.** No GitHub Actions run on either branch head; exact-head CI is unverified. Playwright is not installed here, so `python tests/smoke.py` was not executed. No Windows target. The advanced 5,000-case shards were not run; only `--validate` plus five sampled cases (`U0301`, `U1122`, `U4392`, `U4659`, `U5108`).

## 5. Blockers, next minimum experiment, receiving owner

- **Blocking claims, not the fixes:** exact-head hosted CI and browser/mobile qualification cannot be asserted from this environment.
- **Next minimum experiment:** run `.github/workflows/unit.yml` on PR #54 and `.github/workflows/umbra-advanced-5000-ci.yml` on PR #53 at their exact heads; aggregate the ten shards and the Node suite, then record the run IDs here. Browser smoke needs a disposable host with Playwright and Chromium.
- **Receiving owner:** `reppiks490` — review and merge decision for #54 and #53. No merge or deployment is authorised by this checkpoint.

## 6. GitHub receipt

- Branch `fix/issue-20-sparse-settlements` @ `3aaf5a8a81e8244770eac90c81b52217e88d93b7`; draft PR #54.
- Branch `fix/issue-23-placebo-independent` @ `1c5295cb1a8527f84313e489a2f48546f39d06b6`; draft PR #53.
- Both branches created from `main` @ `b18d8a1a68a46f634b7daf035ed07ff579b275e1`; no force-push, no merge.

## 7. Fade / Black Box

Not applicable to this job. No forecast, cohort, market evidence or scoring work was performed.
