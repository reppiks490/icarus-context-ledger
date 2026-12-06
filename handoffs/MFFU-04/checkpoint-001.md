# MFFU-04 | checkpoint-001

- Role: NinjaScript compatibility / readback-only qualification reviewer.
- Origin: [private assigned chat, per ROSTER.md](https://chatgpt.com/c/6b14cff5-7930-83ea-9c70-0484922002dd).
- Ledger instructions: START.md Git blob e2305ef8b4a3402298517762f3b181513db11bf7.
- Disposition: STATIC_REVIEW_COMPLETE_WITH_OPEN_FINDINGS; NATIVE_COMPILE_NOT_RUN; BUILT_IN_SIMULATION_NOT_RUN; MFFU_PROVIDER_ACCEPTANCE_UNVERIFIED; EXECUTION_BLOCKED.

## Mission and boundaries

Review the staged readback-only NinjaTrader 8 AddOn at the exact requested revision, not current HEAD. Separate documented API compatibility, actual native compilation in an isolated Simulation environment, built-in Simulation runtime readback, genuine MFFU-provided account readback/acceptance and execution authority. Ordinary Chat High only. No application launch, credentials, pairing, restart, installation, order calls, deployment, spending, protected machine changes or shared implementation edits. This checkpoint is documentation only; no runtime qualification or worker dispatch.

## Immutable source identity and observed results

Repository: reppiks490/Icarus. Requested d9ee61e resolved by authorized GitHub commit read to [d9ee61e08cb11da463654e509b654d72cc95c7ea](https://github.com/reppiks490/Icarus/commit/d9ee61e08cb11da463654e509b654d72cc95c7ea). Commit changes README documentation, not a native build receipt.

Pinned directory: [integration/mffu-ninjatrader](https://github.com/reppiks490/Icarus/tree/d9ee61e08cb11da463654e509b654d72cc95c7ea/integration/mffu-ninjatrader).

| File | Git blob SHA-1 returned by connector |
|---|---|
| IcarusMffuBridge.cs | 99f353fed6a4bcddd790009c180c72b7aab5ef4c |
| Test-IcarusMffuPrerequisites.ps1 | abd7dfb6e5db0e1fd4055a1d9cac37adf8f59c7c |
| README.md | cc298f8e6cea3a5e09bd2f2e4924bd05b45d9a3d |

Full source, preflight and README retrieved via authorized GitHub file reads with explicit full commit ref; successful responses, not shell/compiler exit codes. Source reviewed in chat. Git blob SHA-1 is not raw-file SHA-256; installed source identity and release archive hash remain unverified. No code changes.

Observed source implements Account.All filtering on exact configured name, Simulation mode and My NinjaTrader profile, Account.OrderUpdate and ExecutionUpdate callbacks, loopback HTTP with proxy and redirects disabled, 512-event in-memory queue, retry of same queued JSON, and snapshot/readback endpoints. No order submit/change/cancel/flatten invocation found. The commands GET response is discarded; its server-side emptiness is not proven by source inspection. README describes bounded durable server receipts; the server implementation was not independently audited here. Observation timestamps are not broker timestamps; no complete reconciliation or execution authority.

Static API posture: AddOnBase, lifecycle and account/event usage look consistent with documented NinjaScript patterns; exact target SDK member/signature availability remains open, especially Connection.Options.Mode, Mode.Simulation, Options.Name, callback sender type, event fields and reflected ExecutionEventArgs.Operation (Add/Update/Remove). Official compile reference in pinned README: https://static.ninjatrader.com/support/helpGuides/nt8/compiling.htm. Documentation and source review are not compiler results.

## Findings (static, not reproduced runtime failures)

| ID | Finding and required acceptance |
|---|---|
| F01 | Worker Join(1500) vs 4000 ms network timeouts: prove deterministic shutdown and no overlapping workers. |
| F02 | HTTP 401 stops worker without immediate callback unsubscription: prove detach on all terminal paths. |
| F03 | USD hardcoded and Currency.UsDollar argument does not establish actual currency: independently verify currency; unsupported/unknown data must not become zero or falsely labeled. |
| F04 | Zero or ambiguous account candidates result in no snapshot: prove server freshness invalidation and no retained healthy status. |
| F05 | Callback payload combines mutable order object and event fields; some invalid callbacks silently return: prove consistent attribution or explicit gap invalidation. |
| F06 | Regex ack recognition is not strict JSON validation: reject malformed, nested or contradictory fields. |
| F07 | Account name/profile label/Simulation mode are local configuration filters, not provider proof: independently verify genuine provider attribution. |

## Reproduction and receipt

Authorized source retrieval was successful with repository reppiks490/Icarus and ref d9ee61e08cb11da463654e509b654d72cc95c7ea for each file above. Equivalent commands for a future already-authorized local checkout (not executed here):

```bash
git rev-parse --verify 'd9ee61e^{commit}'
git rev-parse 'd9ee61e08cb11da463654e509b654d72cc95c7ea:integration/mffu-ninjatrader/IcarusMffuBridge.cs'
git show 'd9ee61e08cb11da463654e509b654d72cc95c7ea:integration/mffu-ninjatrader/IcarusMffuBridge.cs'
```

Expected first two identities are the full commit and source blob above. The isolated acceptance template MFFU-04-acceptance-receipt-v1.json (original chat attachment) has schema icarus.mffu-ninjascript-acceptance/1 and receipt_kind template_not_runtime_evidence. Revalidated in this checkpoint's Linux chat sandbox:

```bash
python -m json.tool /mnt/data/MFFU-04-acceptance-receipt-v1.json >/dev/null
sha256sum /mnt/data/MFFU-04-acceptance-receipt-v1.json
```

Observed JSON parser exit 0; SHA-256 93363b07cdbae87ead56789cfc4640205ef5211f666ad28b54c039c289aa2bae (matches original receipt). Syntax only, not schema enforcement or native testing. The template has null raw source/SDK hashes and native diagnostics, not_run preflight/compile/owner Simulation, and BLOCKED release; actual_sdk_compile_verified, account_owner_simulation_verified, mffu_provider_readback_verified, execution_authorized and broker_arming_allowed are false. No mock runtime evidence was promoted. Receipt is referenced, not copied into the ledger.

Future owner-only read-only preflight, from independently pinned source checkout on supported 64-bit Windows with genuine NinjaTrader Desktop 8, .NET Framework 4.8, existing staged AddOn, and no usable pairing configuration/live connection:

```powershell
Set-Location .\integration\mffu-ninjatrader
$hash = (Get-FileHash -LiteralPath '.\IcarusMffuBridge.cs' -Algorithm SHA256).Hash
.\Test-IcarusMffuPrerequisites.ps1 -ExpectedSourceSha256 $hash
```

Not executed here; no observed exit or SDK version. Script schema icarus.mffu-prerequisite-observation/2 checks candidate NinjaTrader.Core.dll and NinjaTrader.Gui.dll in InstallRoot/bin and installed AddOns/IcarusMffuBridge.cs under Documents/NinjaTrader 8/bin/Custom. Exit 2 denotes missing/invalid candidates or expected-source mismatch per script. Presence and assembly metadata are not provider provenance or native compile evidence; use exact platform version, hashes, provenance and redacted preflight JSON digest.

## Independent gates and minimum next experiment

| Gate | Current evidence | Required next evidence |
|---|---|---|
| Static | Complete with F01–F07 open | Reconcile findings and exact source identity; confirm native symbols later. |
| Native compile (isolated Simulation-capable installation) | NOT_RUN, no exit code/diagnostics | On separately authorized owner device, native NinjaScript Editor Compile (F5); whole-library errors/warnings, exact version/SDK/source hashes and compiled artifact hash. Zero errors and reviewed warnings; no usable pairing configuration or live connection because State.Active starts a worker. |
| Built-in Simulation runtime | NOT_RUN | Separate authorized runtime acceptance; fresh account/position/order observations and negative tests. Built-in Sim101 must not be labeled genuine MFFU; source filters My NinjaTrader profile, so record rejection/unsupported test target rather than weakening filter. |
| Genuine MFFU provider account acceptance | UNVERIFIED | Independently owner-verified MFFU-provided Simulation connection evidence tied to same build; no account identifiers in ledger. Check missing/duplicate candidate, currency, stale clearing, Add/Update/Remove, queue overflow, callback cleanup, retry/duplicate and receipt boundaries; verify commands empty and execution false. No live account needed or authorized here. |
| Execution/arming | BLOCKED | Separate order route, applicable firm agreement, owner authorization, account rules, margin and asset eligibility, news controls and release qualification; outside this task. |

A native compile is not an account test. A built-in Simulation result is not genuine MFFU provider acceptance. A provider readback result is not order authority. The candidate does not restore queue/freshness after restart; no historical completeness claim.

## Blocker, owner and routing

Exact blocker: no authorized native SDK/runtime/owner account evidence in this chat; no attempts to access credentials or launch, pair, restart, install or place orders. Authorized GitHub source retrieval and isolated JSON validation were the only technical evidence routes used. Minimum next experiment is the read-only owner SDK/source hash preflight, then separately approved isolated native compile; reconcile F01–F07 before runtime promotion. Keep redacted receipts private; no raw provider data or personal identifiers in ledger. Receiving owner/lane: MFFU Release Owner (Pepe routing). Do not repeat source retrieval as a substitute for native evidence.

## Ledger receipt

Checkpoint path handoffs/MFFU-04/checkpoint-001.md. Private ledger main, create-only; no existing checkpoint overwrite. The exact resulting commit and immutable file link are returned externally after commit/readback verification (a file cannot contain its own resulting commit hash). No other file or repository mutation is authorized.
