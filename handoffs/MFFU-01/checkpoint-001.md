# MFFU-01 | Checkpoint 001 — RC1 release archive audit

- Role: release archive auditor (ordinary Chat High).
- Originating private chat: https://chatgpt.com/c/6b14cf8d-5bd4-83ea-af9b-ef6d0aec83c8 (ROSTER.md mapping, blob cca7c2bf4dc4fdada184237411b9904abc0e2ea2).
- Ledger instructions: START.md blob e2305ef8b4a3402298517762f3b181513db11bf7.
- Disposition: mechanical PASS; external distribution HOLD; native Windows/Simulation unqualified; live execution/arming BLOCKED.
- Receiving lane: MFFU RELEASE OWNER via Pepe. This is a routing role, not a verified individual identity or newly dispatched worker.

## Mission, scope and acceptance
Preserve exact RC1 archive identity, read-only CRC/path/inventory evidence and unresolved packaging gates. No shared source or deployment modifications, protected machine access, account pairing, credentials, installs, spend, live orders, market scoring, other chat dispatch or schedules. Only this ledger checkpoint is authorized for writing. No claim of operational qualification from mechanical tests.

## Verified artifact and immutable references
- ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip; Library libfile_17f399205a34819189755e69bb3b9087; backing file file_00000000840c81f58e8c26ea5ef7e5c8; 10,179,870 bytes.
- Expected and independently measured SHA-256: 17445b2d5488381dfdc2e25c9df8179be2c081191b7713e7fb29a10e320a50e5.
- Outer: 6,292 entries, 25,627,933 uncompressed bytes, single ICARUS-MFFU/ root, CRC clean; 20/20 selected critical paths present. Embedded ZIPs: icarus-aion-source-v0.1.zip (37 entries) and tests_engine/fixtures/federation_v2/cases.zip (449 entries); CRC clean. No detected traversal, absolute/drive paths, Windows reserved components/ADS, duplicate/case/NFC collisions, file-directory conflicts, symlinks, reparse attributes or ZIP encryption. Longest outer relative path 132 UTF-16 units. No extraction or member execution.
- Package-claimed source commit d9ee61e08cb11da463654e509b654d72cc95c7ea (Icarus PR #530); claimed launcher baseline 332c261801b9edb5f4088f17fb4b1c60a9aa6690. Neither ancestry nor source equivalence independently verified.
- Origin chat artifacts (authorized references; not copied into ledger):
  - MFFU-01-RC1-audit.md, SHA-256 3fffdb33ee8a3516ae43b188975e159445b4ee57e10238128d88ccb264637cdf.
  - audit_rc1.py, SHA-256 c6b0524d171933556d639e409f34828f49fea1bf83f8c34cc0a8f702b9758e1b.
  - rc1_evidence.json, SHA-256 5a2d25a4047254a0ca0932a6f90c42c4b9e1160212a947a7435d948795519343.

## P1: actual installer/preflight file pair (archive-relative)
1. ICARUS-MFFU/integration/mffu-ninjatrader/Install-IcarusMffuBridge.ps1 — SHA-256 37299aadaaffa3c3f8db00c0a7a978095e437457603f758b687dc28d6d57e4a8. Line 27 joins customDirectory (NinjaTrader 8/bin/Custom) with IcarusMffuBridge.cs; copy uses -Force.
2. ICARUS-MFFU/integration/mffu-ninjatrader/Test-IcarusMffuPrerequisites.ps1 — SHA-256 689b6aa2e578ec04ce7ef9d31b04573490ec5c619014e8c5a0a9824d0d140be0. Line 32 checks Custom/AddOns/IcarusMffuBridge.cs; line 59 exit 2 conditional on expected hash (documented invocation supplies it).
3. Shared C# source ICARUS-MFFU/integration/mffu-ninjatrader/IcarusMffuBridge.cs — SHA-256 237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee.

Risk: clean install can fail preflight; a stale matching copy may instead be verified. Static finding, not observed target Windows failure. Owner must unify paths, review replacement policy and test missing/clean/stale/duplicate/updated source cases before native compile. No patch applied.

## Provenance and packaging HOLD
- P1: ICARUS-MFFU/automation_intelligence/provider_collection_v1/checkpoints/intrinio.enc, 47,463 bytes, SHA-256 cdab132e6a8402dc5b45f5fba16f9ab8448ade01e729d40569fd1c609bf81223. Opaque asset; provenance and redistribution authorization unknown. Do not decrypt or expose. Not evidence of a credential leak. Establish provenance or exclude.
- P2: 5,030 of 6,292 entries are in automation_intelligence; broader scope includes research, CI workflows, both embedded ZIPs, root state.json (3 bytes). Distribution allowlist and rights review pending; filename screening is not a secrets audit.
- P2: independent-windows/setup.py lines 79–80 (SHA-256 2fb959433609d2de4a3d855f8467ca79fc94fda6a8161074072c0596883609f3) upgrades tools and installs editable extras with floating/ranged dependencies. No recognized lockfile by name. Require reviewed, reproducible dependency resolution. No network dependency install executed.

## Reproduction evidence
Checkpoint recheck in isolated Linux analysis container, Python 3.13.5, actual Library bytes:
```sh
python /mnt/data/mffu01_audit/audit_rc1.py /mnt/data/mffu_rc1_input/ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip > /tmp/mffu01_checkpoint_recheck.json
# observed exit 0
cmp /tmp/mffu01_checkpoint_recheck.json /mnt/data/mffu01_audit/rc1_evidence.json
# observed exit 0: exact byte identity
sha256sum /mnt/data/mffu_rc1_input/*.zip
# observed 17445b2d5488381dfdc2e25c9df8179be2c081191b7713e7fb29a10e320a50e5
```
Portable owner reproduction (original ZIP and verifier in same directory; not executed on Windows here):
```powershell
py -3.11 .\audit_rc1.py .\ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip
Get-FileHash -LiteralPath '.\ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip' -Algorithm SHA256
```
Original harmless incorrect-digest ZIP fixture exited 2; not a native runtime test. Packaged claims of 112 focused tests passed, 1 skipped and 6 launcher tests passed were not independently rerun. Verifier pinned to exact RC1, limited to first-level nested ZIPs and conservative mechanical checks; not a universal archive scanner. Existing target filesystem/reparse conditions not tested.

## Blocker, minimum next action, owner
MFFU RELEASE OWNER (via Pepe): consume P50-06 repair candidate and P50-08 provenance gate if available, without duplicating their work. First reconcile source destination and hash verification, then review/exclude opaque checkpoint and enforce distribution allowlist and reproducible dependencies. If bytes change, generate new digest and rerun archive audit pinned to that digest. Obtain separate owner-authorized Windows x64 Python 3.11 / 8 GiB storage / NinjaTrader Core+GUI prerequisite evidence, native NinjaScript compile and owner Simulation readback (fresh/stale, reconnect, restart, receipts). Port 8791 is configured, not tested on target. No credentials or account identifiers in ledger. Current release documents describe disabled arming/execution, blocked new intents and unimplemented order route. Broker-authoritative reconciliation/live route not qualified.

## Ledger receipt
Target: reppiks490/icarus-context-ledger, main, handoffs/MFFU-01/checkpoint-001.md. Repository reports push permission; path lookup returned 404 before create. Commit SHA and immutable file link must be verified and returned in originating chat after the single-file write; cannot embed the resulting commit SHA into its own content without a second mutation. No other file authorized for mutation.
