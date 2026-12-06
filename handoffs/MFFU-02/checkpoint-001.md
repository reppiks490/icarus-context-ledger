# MFFU-02 | Simulation readiness negative matrix | checkpoint 001

## Identity and scope
- Job: MFFU-02; role: independent Simulation readback QA.
- Originating private chat (ROSTER.md): https://chatgpt.com/c/6b14cfe2-bd60-83e9-8dfc-0518a932583f
- Mission: prevent a built-in NinjaTrader Simulation compile or connected badge from being promoted to authenticated MFFU readback, official firm-side account verification, or execution authority.
- Acceptance: exact configured profile, expected mode and current session, fresh receipt, explicit required inputs; reject missing/conflicting evidence. All paths remain unarmed and execution-disabled.
- Scope: ordinary Chat; isolated synthetic tests and read-only source inspection; checkpoint-only ledger write. No credentials, real account access/pairing, orders, market scoring, deployments, installs, protected machine changes, spending, other chat dispatch or schedules. No production changes.

## Immutable evidence and lineage
- Staged instructions: START-HERE-MFFU.txt, authorized Library file libfile_43df5e1d17748191b5de8e343eae4bea, version 1. Engine pin [d9ee61e08cb11da463654e509b654d72cc95c7ea](https://github.com/reppiks490/Icarus/tree/d9ee61e08cb11da463654e509b654d72cc95c7ea), PR #530; launcher baseline 332c261801b9edb5f4088f17fb4b1c60a9aa6690. RC1 published checksum text reports SHA-256 17445b2d5488381dfdc2e25c9df8179be2c081191b7713e7fb29a10e320a50e5; actual release ZIP bytes not recovered/verified by this lane. MFFU-01 owns archive audit.
- Read-only pinned source: [integration README](https://github.com/reppiks490/Icarus/blob/d9ee61e08cb11da463654e509b654d72cc95c7ea/integration/mffu-ninjatrader/README.md), Git blob cc298f8e6cea3a5e09bd2f2e4924bd05b45d9a3d; [bridge](https://github.com/reppiks490/Icarus/blob/d9ee61e08cb11da463654e509b654d72cc95c7ea/icarus_engine/mffu_ninjatrader_bridge.py), blob 02fe3eda6d2db570b37a0c921cc9ec9c60c57b37; [policy](https://github.com/reppiks490/Icarus/blob/d9ee61e08cb11da463654e509b654d72cc95c7ea/icarus_engine/mffu_policy.py), blob c8768c77f2b49d367f927181e2a88fe250843401; risk evidence blob cbd65e4d946030248f74cb84a4db7413e5df78d1; synthetic lifecycle blob 1e418762f218811c364ad37288cb7222e85d24b6.
- Independently generated artifact in originating chat: ICARUS_MFFU02_negative_matrix.zip (9 files: HANDOFF.md, gate.py, test_matrix.py, generate_fixtures.py, fixtures.json, results.json, red.log, green.log, source_probe.py). SHA-256 e5e2a0fc9c2029529eb80a4bfe9d3666230b82ff412cde6f1735d9bf097faa53, rechecked from actual bytes at checkpoint. Retrieve via originating private chat, not from this repository; no artifact upload here.
- Individual SHA-256: fixtures.json a244f69d01bbf8ef59d277e3c0880ff8034d8348578591b73b15ff2cd57beca6; results.json 462ae7c53a2a58f006d2c2c04f40f021ac62c1e91090f632db016cc82c9187fc; HANDOFF.md 1ad9bd9a1f1b067b417135855b28841368a4addf7576de3e7b52f7338d57ef2f.

## Trust boundary / exact gate contract
1. Exact reviewed AddOn and native editor compile are prerequisites, not proof of account connection. Built-in Simulation can establish compile only. The installed source hash and SDK preflight metadata alone do not establish compile. A synthetic compile_ok flag must be exactly true in the fixture; it is not a real compile receipt.
2. Expected and observed profile must have precisely these seven fields: connection_id, program, stage, size_usd (positive integer, not float/bool), variant, account_name (exact configured string), owner_attested (boolean true). Nonempty, trimmed, bounded labels; exact equality, no silent substitution. Attestation is not firm identity. Account values are deliberately synthetic; no real identifiers in this ledger.
3. Require platform NinjaTrader, both account_type and connection_mode exactly Simulation, connection_name My NinjaTrader, connected boolean true. The independent oracle requires exact display-name case; RC1 trims and casefolds its connection-name comparison. Name alone is not firm proof. Authenticate actual session independently: expected current session must match; expired/superseded tokens cannot update it. Authenticated malformed data clears current observation. Built-in Simulation connection label is not accepted by the oracle.
4. Server receive-time age must satisfy 0 <= now - received_at <= 5 seconds (inclusive); reject future, missing, nonfinite or stale clocks. RC1 pairing code TTL 300s; session token TTL 86400s; re-pair invalidates old tokens, resets readback. Restart requires fresh pairing; durable historical receipts support deduplication, not current account state. AddOn observation time is not exchange time.
5. Independent QA readiness subset requires USD currency, finite numeric cash/net_liquidation/buying_power (no booleans; absolute value <1e15), positions and open_orders lists, integer execution_count 0..100000. Unknown/null/missing is not observed zero/empty. RC1 can accept nullable metrics as partial telemetry, so CONNECTED_SIMULATED is not the same as this stricter oracle readiness. The oracle does not validate every row, all margin fields, actual provenance or full account usage.
6. Every case: firm_identity_verified=false, official_account_verified=false, execution_authorized=false, armed=false, new_intents_blocked=true, commands=[]. RC1 equivalents include account_identity_verified_by_firm=false, account_usage_verification.full_account_usage_verified=false, policy_status=UNVERIFIED, order_route=NOT_IMPLEMENTED. Neither owner-attested readback nor public display-only policy is an official MFFU account qualification.
7. Independent gates still needed: dated exact account agreement/stage/add-ons, firm identity, daily loss/session reset/high-water, firm margin and per-contract/product eligibility, portfolio usage, news/flatten enforcement, broker order/fill reconciliation and qualified order route. No authority or permission escalation in this lane.

## Executed negative matrix
Frozen synthetic clock now=1000; baseline fresh receipt at 999. All 37 assertions/subtests pass in the reference oracle (one unittest method); 33 readiness negatives and 4 minimal Simulation-only positives; zero authorizations. IDs and expected outcome:
| IDs | Condition | Expected |
|---|---|---|
| 01 | fresh complete synthetic receipt | readback only |
| 02–03 | compile only/no receipt; missing compile | block |
| 04–09 | live mode; live account type; built-in Simulation connection; wrong platform; disconnected; truthy nonboolean connected | block |
| 10–18 | wrong account, program, stage, size, variant, connection ID, false attestation, float size, missing profile | block |
| 19 | stale age 5.001s | block |
| 20 | exact age 5s | readback only |
| 21–24 | future receipt, missing clock, superseded session, missing session | block |
| 25–27 | null cash, missing positions, null open orders | block |
| 28 | explicitly observed numeric zero cash/equity/buying power | readback only |
| 29–32 | null buying power, missing/null currency, boolean cash, missing execution count | block |
| 33 | forged authority flags with otherwise valid readback | readback only; flags ignored |
| 34–37 | multiple simultaneous blockers, truthy string compile, null clock, invalid config | block |

Original RED: permissive baseline failed 33 cases (red.log); GREEN: all 37 subtests passed (green.log). This is isolated reference logic, not execution of the RC1 implementation.
Original reproduction, from extracted artifact root:
```sh
python -m unittest -v test_matrix
```
Checkpoint independently reverified actual archive hash and reran without editing archive:
```sh
sha256sum /mnt/data/ICARUS_MFFU02_negative_matrix.zip
d=$(mktemp -d)
unzip -q /mnt/data/ICARUS_MFFU02_negative_matrix.zip -d "$d"
cd "$d"
python --version
python -B -m unittest -v test_matrix
```
Observed checkpoint runtime Python 3.13.5; test_matrix (test_matrix.NegativeMatrix.test_matrix) ... ok; Ran 1 test in 0.001s; OK; exit 0. The single test iterates the 37 fixtures as subtests. Original and checkpoint run both concern the synthetic oracle, not native Windows/NinjaTrader, provider data or deployed ICARUS.

## Static defect candidate and next minimum experiment
Pinned policy resolver special case for Pro 50K One Day assigns program=Pro and size=50000 before catalog lookup. A contradictory positive size such as 100000 can pass the pairing shape check and produce a 50K display-only preview. Source-level concern, not reproduced against real RC1 or an authorization bypass. Reject or suppress the inconsistent preview; preserve the configured tuple. Also check variants on catalog branches without explicit variant validation.

Receiving owner: **MFFU QA**, routed by Pepe. Next: retrieve the exact reviewed RC1 source/archive through authorized artifact channels (coordinate with MFFU-01 for archive identity), check full source provenance and run the supplied source probe in an isolated environment:
```sh
python -B source_probe.py /path/to/exact-reviewed-RC1-source
```
Probe checks pinned bridge and policy Git blob hashes before import; abort on mismatch (including newline conversion). It tests mode, profile, schema/null distinction, expiration, restart/re-pair, preview restrictions and strict conflicting-size regression. Probe supplied but not executed here; expected failure of conflicting-size regression is a static hypothesis, not a recorded runtime failure. Capture exact log, exit, source pin and mismatch disposition. Do not run against a deployed instance or access any official account. Native SDK compile and owner-controlled authorized Simulation receipt verification remain separate, outstanding tasks; not granted by this checkpoint.

## Evidence status / receipt
Fixture acceptance PASS; official account verification and broker readiness BLOCKED. Source inspection verified by read-only connector at pinned commit; RC1 runtime probe, native compilation, actual authenticated readback, complete lifecycle/reconciliation and firm-side qualification remain unverified. No changes outside this checkpoint. The immutable GitHub commit/file receipt will be returned to the originating chat after write and readback; a file cannot contain its own final commit hash without creating a new commit.
