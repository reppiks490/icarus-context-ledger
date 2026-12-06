# MFFU-03 | Guarded rollback rehearsal | Checkpoint 001

- Job/role: MFFU-03, isolated rollback QA; receiving owner: **MFFU release owner (MFFU lane, Pepe routing)**. No individual release-owner name is established by the source; do not invent one or infer it from repository ownership.
- Origin: [private originating chat, as mapped in ROSTER.md](https://chatgpt.com/c/6b14cfec-e338-83ea-88c0-f1ec2423e829).
- Ledger instructions: START.md blob `e2305ef8b4a3402298517762f3b181513db11bf7`; ROSTER.md blob `cca7c2bf4dc4fdada184237411b9904abc0e2ea2`.
- Disposition: **mock acceptance PASS; production/Windows acceptance NOT TESTED; activation/arming NOT AUTHORIZED.**

## Mission and protected boundary
Rehearse candidate health failure, restoration to the old version, and already-healthy old-version no-op in an isolated disposable mock only. Candidate reference supplied by owner: `ab5eb2cd8cf07d79a6de25d8f80593afd88b63ba`; deployed reference supplied by owner: `a21507b8` (abbreviated, full SHA unresolved). Neither commit, deployment nor binary was independently inspected. No deployment, actual restart, account pairing, broker arming, orders, credentials, installations, spending, protected machine changes, other-chat edits or schedules. This checkpoint is documentation only.

## Immutable artifact and evidence
Archive `ICARUS_MFFU03_guarded_rollback.zip` is attached in the originating chat, not uploaded to the ledger.
SHA-256: `17caa55df0a213802a14e31e76396553977db0a8f15681760561b5bf90be838b`.
Archive members and SHA-256:
- rehearsal.py: `a1fa096f707426dc2e8b9ae070dd294cc97d4a926dbc82961a37801ab60c2367`
- test_rehearsal.py: `bd21f022659597c8505a2fe6b655896b1bfe6ffdd8b811fdf565bdca2c780867`
- README.md: `fd5cd35159ce4fbab98fc8b7f52ec66dce16e6d53b537d02d7db3cf38253b418`
- red.txt: `6c3a00ec53d4ddfb68ec967658a7e28b3b893e0075941bd9d7fee016c12d2839`
- green.txt: `8882c42e704c2cc5b0009e9a7b15789e7995ad5ef8457058d3c5dd413e932e6e`
- SHA256SUMS (manifest, excluding itself).

Original observed result: `python -m unittest -v` ran 21 tests in 0.001s, OK, GREEN_EXIT=0. Archived RED log records 1 loader test failed with ModuleNotFoundError: rehearsal; this is a missing-implementation failure, not a preexisting production defect. Checkpoint re-verification actually executed on disposable Linux container, Python 3.13.5; independently rehashed the original archive, tested ZIP CRCs, verified all five manifest entries and reran the suite on newly extracted bytes. Exact commands, from the mounted archive directory or with its absolute path:

```bash
sha256sum /mnt/data/ICARUS_MFFU03_guarded_rollback.zip
unzip -t /mnt/data/ICARUS_MFFU03_guarded_rollback.zip
set -e
d=$(mktemp -d)
unzip -q /mnt/data/ICARUS_MFFU03_guarded_rollback.zip -d "$d"
cd "$d"
sha256sum -c SHA256SUMS
python --version
python -m unittest -v
printf 'GREEN_EXIT=0\n'
```

Observed at checkpoint: SHA matches above; all six ZIP members OK; all five manifest entries OK; Python 3.13.5; 21/21 tests OK in 0.002s, exit 0. The implementation imports only dataclasses, has no process/network/filesystem/service-control adapter. The Python test runner itself is a local process; simulated restart actions are strings and snapshots, not OS operations. No production evidence is implied.

## Restore evidence and precise abort conditions
Fixture only: health receipt must exist, version equal snapshot version, snapshot generation be nonnegative integer, receipt generation integer and equal snapshot generation, receipt age integer in inclusive [0,30] seconds, armed is explicitly False, and health exactly 'healthy' where required. Age is synthetic, not a measured production clock. Every result has activation_authorized=False, arming_authorized=False, real_side_effects=0. The 30s threshold and generation model are proposed mock policy, not approved production semantics.

| Fixture path | Observed acceptance contract | Mock restarts |
|---|---|---:|
| Healthy old baseline (generation 10), candidate healthy | CANDIDATE_HEALTHY_MOCK, gen 11, verified mock health | 1 |
| Candidate unhealthy, old restore valid | ROLLED_BACK_MOCK, gen 12, old pin, verified mock health | 2 |
| Rollback requested while old already healthy; replay after successful restore | ALREADY_HEALTHY_OLD_NOOP, unchanged generation, no actions | 0 |
| Failed candidate, restoration unhealthy/missing/wrong generation | ROLLBACK_UNVERIFIED_STOP, gen 12, verified_healthy=False; no retry | 2 |
| Old already selected, receipt invalid/stale/unhealthy | ROLLBACK_UNVERIFIED_STOP, unchanged snapshot; no restart | 0 |
| Wrong pins, unsupported mode/operation, unknown version, invalid trial baseline | PRECHECK_BLOCKED; no action | 0 |
| Explicit rollback from candidate with fresh identity-matched disarmed receipt (health may be failed) | One mock old restart; success only with valid old receipt | 1 |

Exact decisions in rehearsal.py:
1. Reject mode other than mock-dry-run, operation other than trial/rollback, candidate != pinned candidate, rollback target != old label, or initial version not in the two supplied pins. Trial also requires old baseline plus valid healthy disarmed receipt. Preflight rejection is PRECHECK_BLOCKED with zero simulated actions.
2. Explicit rollback while old already selected: valid receipt yields ALREADY_HEALTHY_OLD_NOOP; any invalid receipt yields ROLLBACK_UNVERIFIED_STOP, zero actions. Explicit rollback from candidate needs valid identity/generation/age/disarmed receipt, without requiring healthy status; otherwise PRECHECK_BLOCKED.
3. A failed, missing, stale, future, wrong-version, wrong-generation or armed candidate receipt triggers exactly one simulated old restart after the candidate trial. Candidate success has no automatic arming. No live adapter exists.
4. Any invalid old restoration receipt yields ROLLBACK_UNVERIFIED_STOP, verified_healthy=False, no retry. Final mock selection of old label is not proof old service is running; only valid fresh old receipt qualifies as synthetic restore evidence. Escalate manually; never promote missing or ambiguous evidence.
5. For real deployment, absent independently authenticated full pins/artifacts, approved trusted receipt contract, compatible persisted state/schema, concurrency lock/durable journal/crash recovery, disarmed verification or separate operational approval is a release blocker. No actual restart or activation is authorized here.

## Windows / live steps NOT EXERCISED
No Windows execution, PowerShell or service manager invocation, service process stop/start, actual path or binary switch, real endpoint or health check, actual persistent data rollback, interruption/concurrency/crash recovery, broker/account readback, connectivity or production proof. No Windows machine accessed. The ZIP has no production operator commands. The Windows-only minimum future offline test (not executed): in a disposable directory containing the extracted archive, use an existing Python 3.10+ installation, verify the archive hash against the above, run `py -3 -m unittest -v` and capture exit code; do not install Python if absent. This is a proposed test, not an observed result. Production receipt provenance and the full deployed SHA remain missing.

## Next action / blocker
Receiving owner: **MFFU release owner**. First acquire authorized read-only full deployed SHA and immutable known-good/candidate artifact identity, compare actual orchestration and persistence/health contract against this fixture; then reproduce the offline suite on disposable Windows if separately authorized. No additional operational experiment until identity, restore compatibility, trusted health, disarmed status, durable journaling and concurrency are independently verified; never use mock pass as release permission. Exact blocker is lack of authenticated full baseline, real orchestration/receipt evidence and Windows run. No individual owner's identity is confirmed; Pepe should route to the existing named lane, not create another worker.

## Ledger receipt
This checkpoint is restricted to `handoffs/MFFU-03/checkpoint-001.md`. Before write, START.md and ROSTER.md were read from main, repository permissions reported push=true, and the checkpoint path returned 404. The containing commit is the immutable receipt to be returned and read back after creation; do not edit this file merely to embed its own commit SHA. No other ledger path, repo or system is modified by this assignment.
