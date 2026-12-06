# MFFU-06 | Clean Windows handoff — checkpoint 001

- Job: ICARUS MFFU-06; role: Windows installation/readback release QA.
- Originating private chat URL: not exposed to this session; do not invent.
- Receiving owner/lane: **MFFU release owner** (Pepe routing only).
- Decision: **offline fixture PASS; native installation/SDK/Simulation qualification HOLD; execution disabled**.
- Ledger instructions read from START.md on main, blob e2305ef8b4a3402298517762f3b181513db11bf7.

## Mission and scope
Produce a clean Windows handoff for the RC1 delivery with exact version/hash checks, isolated configuration, abort gates and rollback. Original assignment used only local disposable Linux fixtures: no actual Windows PC access, installation, credentials, real account readback, orders, real market scoring, deployment, spending, scheduled work or shared-repo edits. This checkpoint alone is the subsequently authorized ledger write. No operational changes or new worker dispatch.

## Immutable artifact inventory
| Artifact | Reference / SHA-256 |
|---|---|
| RC1 archive (10,179,870 bytes) | Library libfile_17f399205a34819189755e69bb3b9087; ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip; 17445b2d5488381dfdc2e25c9df8179be2c081191b7713e7fb29a10e320a50e5 |
| Published checksum sidecar | Library libfile_99449d0105348191bcfbdc51aab204b5 |
| Delivery note START-HERE-MFFU.txt | Library libfile_43df5e1d17748191b5de8e343eae4bea |
| Engine source pin (reported by package) | d9ee61e08cb11da463654e509b654d72cc95c7ea; https://github.com/reppiks490/Icarus/commit/d9ee61e08cb11da463654e509b654d72cc95c7ea |
| Launcher baseline (reported by note) | 332c261801b9edb5f4088f17fb4b1c60a9aa6690 |
| Packaged integration/mffu-ninjatrader/IcarusMffuBridge.cs | 237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee |
| Packaged independent-windows/setup.py | 2fb959433609d2de4a3d855f8467ca79fc94fda6a8161074072c0596883609f3 |
| ICARUS-MFFU-06-clean-windows-handoff.zip (11,374 bytes) | Origin chat attachment file_000000004a34820dbb81441d6c07e09f; 946fc823d73b91d5d851cb28fbc288fa72415cbc3a7aed797f64cb4afaec0b4b |
| RUNBOOK.md (16,472 bytes) | Origin chat attachment file_00000000f59481f6b3bb89959a8bc8f6; 707edb17b15bfcd39f3e79b9711a57cec7261fae2cc46af122f7870dc3716662 |
| verify_rc1.py (inside handoff ZIP) | 3a1697533cfb41b6780eac4d6bb71a6a3171a948fae0d0fdd3faff429e37c59f |
| verification.log (inside handoff ZIP) | 41791f71b6cdfb84940692b0f1dc5608a8a34cbb08db9308db12d1b90a7a379f |
| receipt-template.json (inside handoff ZIP) | c6df64f84506af6656ed3b97c0d2c3fae0bb8d4a0fb5bab4ba0b7c60541081a4 |

The source commit and launcher baseline are embedded delivery claims, not independently Git-verified. Archive hash confirms identity against supplied pin, not publisher authentication/code signing. Not a published GitHub release. The original handoff ZIP and standalone runbook remain in the originating chat; the ZIP includes all four files. Attachment identifiers are references, not public URLs or assertions of access from a different chat. At checkpoint creation the handoff ZIP and standalone runbook were rehashed, all four member hashes were computed, and ZIP CRC check returned None (no bad member); the log was read from the ZIP. No native test rerun.

## Reproduction evidence — actual offline runs, not Windows or live
In the original session, the exact helper was run with the original archive path in Linux. Reproduce from a disposable directory with both files (no external dependencies):

    python verify_rc1.py ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip

Observed log (selected result lines, not a transcript):

    SHA256=17445b2d5488381dfdc2e25c9df8179be2c081191b7713e7fb29a10e320a50e5
    CRC=PASS; entries=6292
    SOURCE_PATH_MISMATCH=True
    Ran 14 tests in 0.013s
    OK
    FIXTURE_RESULT=PASS
    NATIVE_RELEASE_QUALIFICATION=BLOCKED; SOURCE_PATH_MISMATCH=True
    EXIT=0

Wrong-digest fixture: SHA256=df8bbd3c5b468c35b619cc956e157588d1170caa64912243812fc12b43a6e6ff; ABORT: archive digest mismatch; WRONG_DIGEST_EXIT=2. Exit 1 denotes test failure; unexpected exception also aborts. Six packaged launcher tests plus eight additional tests passed. The helper hashes before loading the two pinned Python files, uses temporary state and mocked HTTP opener, never invokes install/start. Tested: environment filtering with synthetic values, refusal of existing unmarked state, paper-only launch configuration, token persistence (synthetic), owner input verification, disconnected/verified simulated mode, rejection of live/unverified simulated mode, missing execution/arming flags and incomplete warmup; disposable rollback preserves unrelated state; static path mismatch detected. These are unit/mock/filesystem fixtures, not live HTTP or native Windows proof.

Checkpoint-local reproduction of handoff hashes (read-only; paths reflect this chat runtime):

    sha256sum /mnt/data/ICARUS-MFFU-06-clean-windows-handoff.zip /mnt/data/mffu06_handoff/RUNBOOK.md
    python -c "from zipfile import ZipFile; from hashlib import sha256; z=ZipFile('/mnt/data/ICARUS-MFFU-06-clean-windows-handoff.zip'); print(z.testzip()); [print(n,sha256(z.read(n)).hexdigest()) for n in z.namelist()]"

First command's exact two digests appear in inventory (the actual invocation used a glob matching RUNBOOK.md); second reproduces the observed Python heredoc CRC/member hash operations. A loose verification.log was absent in the extracted handoff directory; the ZIP contained it and was the source of the log above. No new fixture or native test was run at checkpoint.

Reported only: original RELEASE-VERIFICATION.txt/START-HERE reported 112 focused Linux tests passed, one PowerShell test skipped, six launcher tests, pip check and packaged verifier real loopback with synthetic data. Not independently reproduced beyond the 14 tests above.

## Clean-machine runbook / stop gates
Full authoritative MFFU-06 runbook is the hashed RUNBOOK.md above. Below is the operational checkpoint, for later separately authorized release-owner execution only. No native commands have been executed in this assignment.

G0: Verify RC1 SHA-256 pin and offline harness, exit 0 plus explicit native HOLD. Hash mismatch or any nonzero/unexpected result: abort. Corrected release requires new trusted pin and adjusted harness, never bypass mismatch.

G1: Use disposable Windows user/environment, no existing owner tokens or broker credentials. Confirm Windows/SDK versions, architecture, supported NinjaTrader build, available 8 GiB on LOCALAPPDATA drive, Python 3.11 x64; record dependency versions. Proposed PowerShell preflight, source-reviewed only:

    $PSVersionTable.PSVersion
    [Environment]::OSVersion.VersionString
    py -3.11 -c "import sys,struct; print(sys.version); print(struct.calcsize('P')*8)"
    $drive = [IO.DriveInfo]::new([IO.Path]::GetPathRoot($env:LOCALAPPDATA))
    $drive.AvailableFreeSpace / 1GB
    Get-FileHash -LiteralPath '.\ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip' -Algorithm SHA256
    Get-NetTCPConnection -LocalPort 8791 -State Listen -ErrorAction SilentlyContinue
    Test-Path -LiteralPath (Join-Path $env:LOCALAPPDATA 'ICARUS-MFFU-Simulation')

Abort for unsuitable prerequisites, unexpected existing candidate root, port occupied or uncertain ownership, nonordinary paths/reparse points, dependency uncertainty or missing approved archive audit. Do not kill a listener or change policy. No native PowerShell/SDK available in prior Linux runtime.

G2: After independent MFFU-01 archive/path audit and separate owner approval, Extract All into a new permanent source folder, then from extracted ICARUS-MFFU directory use Install-ICARUS.cmd, Start-ICARUS.cmd, Verify-ICARUS.cmd in that order. These are documented/reviewed, not executed. Installer needs internet for dependencies/default data feed; no new spending or installs authorized here. Keep source fixed, do not launch from ZIP. Root %LOCALAPPDATA%\ICARUS-MFFU-Simulation; marker .mffu-simulation-readback-v1; separate state and venv; installed-source.txt binds source path/pin; no real account config. Local dashboard only http://127.0.0.1:8791/. Keep local-dashboard-token.txt and console output private. Verify exact listener ownership. Any nonzero exit, wrong source/root/listener, unexpected connected state, cold feed, missing route or unsafe status: abort. No retries by relaxing checks.

G3: Expected GET checks include /healthz, /status/public, /api/inputs/NQ, /api/mffu-bridge, / and /dashboards/cc1 through cc4 plus /dashboards/connections. Schema icarus.mffu-bridge-status/1; execution_authorized=false, armed=false, new_intents_blocked=true, order_route=NOT_IMPLEMENTED, durable_lifecycle_receipts_configured=true. Before pairing DISCONNECTED_OR_STALE expected. CONNECTED_SIMULATED additionally requires account_usage_verification.simulation_connection_mode_verified=true; these conditions were tested only with synthetic status. Native route/health/warmup and data access remain unverified here.

G4: **HOLD B01** (see next section). After corrected package and separate authorization, compare exact C# hash to trusted new manifest then run from integration folder:

    $hash = (Get-FileHash -LiteralPath '.\IcarusMffuBridge.cs' -Algorithm SHA256).Hash
    .\Test-IcarusMffuPrerequisites.ps1 -ExpectedSourceSha256 $hash

Do not accept a self-comparison as provenance. Preflight inventories Core/Gui DLL versions/hash/managed identities; source mismatch exit 2. Preflight reports actual_sdk_compile_verified=false, account_owner_simulation_verified=false, execution_authorized=false by design. Require native NinjaScript Editor compilation with exact build and redacted zero-error result, not generic C# compilation. No pairing in this session.

G5: Later authorized owner-only Simulation readback: capture redacted fresh status with UTC timestamp, exact candidate hash, verified mode, all safety flags; check disconnect/staleness and old-session rejection; independently verify empty command envelope. Launcher verification does not query commands endpoint. No actual orders or lifecycle callbacks authorized here. Native clean install, compile, readback, lifecycle receipts/replay, firm plan/rules/margin/news/fill reconciliation and real MFFU eligibility remain unverified. Built-in NinjaTrader Simulation is not firm-side verification and never permits live execution.

## Exact blocker MFFU06-B01 and next minimum experiment
Install-IcarusMffuBridge.ps1 copies C# into Documents\NinjaTrader 8\bin\Custom\IcarusMffuBridge.cs, while Test-IcarusMffuPrerequisites.ps1 checks Documents\NinjaTrader 8\bin\Custom\AddOns\IcarusMffuBridge.cs. Installer also writes root Custom\IcarusMffuBridge.txt; C# reads root config. Static comparison plus dedicated fixture reproduced mismatch. A clean installer alone does not satisfy checker path; native editor behavior unknown. No patch, move, duplication, bypass or credential access attempted. Do not copy C# into both locations, override digest or weaken preflight. Existing source or config requires inventory/private backup before any future authorized write.

MFFU release owner: settle canonical source path using native SDK constraints, add isolated regression asserting installer output equals preflight input, publish new checksum, coordinate MFFU-01 archive audit and MFFU-04 SDK evidence, then separately authorize clean Windows preflight/compile/readback. Dashboard-only qualification while B01 open is an owner decision, not GO for bridge.

## Stop / rollback checklist
- Stop at first failed gate; retain UTC gate/exit/redacted diagnostic receipt. No flags bypass, forced process kill, or live fallback.
- If no installation occurred (current session), rollback is no-op.
- In a future authorized rehearsal, stop only confirmed candidate foreground process by ordinary shutdown, verify its listener gone; uncertain ownership or handles => escalate. Never kill unrelated processes or restart old software automatically.
- Confirm candidate root created in this run, canonical path, correct marker, no reparse points, no active handles; quarantine by unique sibling rename only if destination absent; preserve evidence/source, no recursive deletion or existing installation overwrite. Ambiguous/missing marker => leave untouched. Quarantine remains local and restricted.
- For separately authorized AddOn changes only: restore explicitly inventoried source/config from private backups with hashes; if previously absent quarantine only new files. No duplicate source, recursive Custom cleanup or automatic restart. Unknown prestate => escalate.
- Verify older installations/state/listener unchanged; record HOLD, require reviewed corrected candidate. Disposable mock directory rename preserved unrelated mock bytes; actual Windows file locks, process shutdown, rollback not tested.

## GitHub receipt
Target: handoffs/MFFU-06/checkpoint-001.md on main. START.md read and repository push permission observed; pre-write target lookup returned 404. Create-only write, no other paths or access changes. The resulting commit SHA is not knowable within its own content; verify the new commit and file readback after write and return immutable link in the originating chat. No speculative receipt.
