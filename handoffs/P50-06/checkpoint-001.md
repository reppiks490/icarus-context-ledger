# P50-06 | RC1 source-path repair — checkpoint 001

## Identity and scope
- Job: ICARUS PILOT P50-06; role: isolated installer/preflight repair and acceptance evidence; receiving lane: MFFU release owner.
- Originating private chat URL: not visible; no fabricated link.
- Ledger policy: [START.md](../../START.md), reviewed blob e2305ef8b4a3402298517762f3b181513db11bf7.
- Mission: preserve Custom-root precedent, reject duplicate AddOn declarations, leave configuration placement unchanged, fail closed on missing expected source. No real installer execution, activation, release, credentials, orders, system changes or other repository changes.
- Disposition: **offline candidate verified at static/model tier; native acceptance and release HOLD**.

## Exact baseline
- Authorized archive: ICARUS-MFFU-Windows-Simulation-Readback-RC1.zip; 10,179,870 bytes; SHA-256 `17445b2d5488381dfdc2e25c9df8179be2c081191b7713e7fb29a10e320a50e5` (independently recomputed during repair and checkpoint).
- Library backing file ID: file_00000000840c81f58e8c26ea5ef7e5c8 (owner-accessible original archive).
- Package-reported source commit `d9ee61e08cb11da463654e509b654d72cc95c7ea` (Icarus PR #530); reported launcher baseline `332c261801b9edb5f4088f17fb4b1c60a9aa6690`. These are package/audit claims, not independently verified repository ancestry or equivalence.
- Source path inspected: ICARUS-MFFU/integration/mffu-ninjatrader/. Original installer line 27 copies to Custom/IcarusMffuBridge.cs; original preflight line 32 looks under Custom/AddOns/. Original config and C# reader use Custom/IcarusMffuBridge.txt.

## Candidate and artifact references
Both scripts dot-source a new read-only Get-IcarusMffuSourceLayout.ps1; canonical source is Custom/IcarusMffuBridge.cs. Missing/invalid packaged source blocks before mutation. Preflight hashes the canonical file only; missing/unreadable source, conflict or supplied expected hash mismatch exits 2 (missing source fails even without expected digest). Alternate named source and ordinary duplicate class declarations block; no automatic deletion/migration. C# and configuration-writing block unchanged byte-for-byte. Existing overwrite semantics deliberately retained, NOT a promise that rerunning installer preserves existing config contents. Additive JSON field addon_source_layout_verified; schema identifier unchanged. No authority change.

SHA-256 values below were checked against the actual local files; all test and receipt members are in the bundle. Links are original private chat sandbox references, not public URLs or durable GitHub assets. They may require reopening the originating chat; the ledger stores no binary copies. Retrieve via the named owner-held artifact, verify digest, and do not infer availability from link alone.

| Artifact/link | SHA-256 |
|---|---|
| [P50-06-RC1-source-path-candidate.zip](sandbox:/mnt/data/P50-06-RC1-source-path-candidate.zip) (36,705 bytes; attachment file_000000006bd481f9b0bb33220d5f27ad) | `cc6cc87363374f0228256e2c41a0c76f9eb890307baa74066f8a98f2bed3da03` |
| [RC1-source-path-candidate.patch](sandbox:/mnt/data/p50-06/RC1-source-path-candidate.patch) (attachment file_00000000f46081f69da71bacd73ba773) | `32d01b31cb1617326273f83ad4f8a9461190e2b08ec5dc96d10e5c9672568728` |
| [HANDOFF.md](sandbox:/mnt/data/p50-06/HANDOFF.md) (attachment file_0000000023c881f6b655eade5c766f89) | `91f31645021049119a12ab54b620a2c52b8684853f4f109791c05482d960d0dc` |
| [SHA256SUMS.txt](sandbox:/mnt/data/p50-06/SHA256SUMS.txt) | `3861a6569777155534772d0f3909cb214f965e6ad56cd6c637d46ba4cc4b6e53` |
| [PATCH-APPLY.txt](sandbox:/mnt/data/p50-06/PATCH-APPLY.txt) | `768fa80688219a974027af4a88b4bbdc5dfb6afeb67abce03ffc94d5af5731b8` |
| [FINAL-tests.txt](sandbox:/mnt/data/p50-06/FINAL-tests.txt) | `31639250a484aafb2dfe44ed03bea69be7504ecb580df2f8c934587d63b94bec` |
| [tests/test_patch.py](sandbox:/mnt/data/p50-06/tests/test_patch.py) | `97fcbb388052f54e9e8c3070fbce940abae08007e7051aba9ebe48aaca29d69b` |
| [tests/test_fixture_policy.py](sandbox:/mnt/data/p50-06/tests/test_fixture_policy.py) | `1775342cfa40d127e42c137f027796401015c0fea64e16db3a5abe36decb6fad` |
| [tests/Test-SourceLayoutFixtures.ps1](sandbox:/mnt/data/p50-06/tests/Test-SourceLayoutFixtures.ps1) | `a82eaa2573915af6cafdcc73811ace73a7f147a585f900a22e8c1e51e9868693` |

Original and candidate C# SHA-256 both `237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee`. New helper SHA-256 `7088890f87b9abcdb12a2aac14664e6b1b26f03e38fe7f171754d6e4ab5627c8`. Remaining per-file hashes in manifest. No production source commit exists for this candidate.

## Observed reproduction evidence
- Linux disposable extracted RC1 baseline: `git apply --check RC1-source-path-candidate.patch` PASS, actual patch application PASS, exact candidate-tree comparison PASS (receipt PATCH-APPLY.txt). This establishes applicability to the extracted baseline only, not repository HEAD.
- RED.txt: original static suite ran 6 checks, 1 failure and 2 errors (expected repair assertions fail on original, including absent helper); GREEN.txt: 6/6 static checks passed after patch. Not a native reproduction.
- From extracted bundle root: `python -m unittest discover -s tests -v` — observed 16/16 OK, 0.007s in FINAL-tests.txt: six static source checks and ten independent Python fixture-model tests. Static checks: original mismatch, shared resolver, guard before mutation, config/C# unchanged, missing/unreadable source failure and no authority promotion. Fixture model: fresh, stale canonical plus config, both paths duplicate, alternate-only matching stale source, renamed duplicate, two canonical declarations, wrong canonical class, invalid package declaration, missing package despite installed root, absent installed source without digest. These are not execution of the PowerShell guard or installer.
- No native tests executed (0/12); Windows PowerShell unavailable in Linux. No NinjaTrader SDK/editor compilation, native install, account-owner Simulation or MFFU readback. No actual installer or shared source modified.
- Coverage gaps: regex is not C# parser (escaped identifiers, comments between tokens, generated/conditional declarations, comments/strings); filesystem aliases/parent reparse and concurrent edits not fully covered; no transaction; strict JSON consumer compatibility and release manifest inclusion unverified. Independent opaque provider checkpoint, distribution and dependency release holds remain.

## Exact next acceptance and owner
Receiving owner: MFFU release owner (coordinate with owner-controlled isolated Windows/NinjaTrader Simulation environment; no production machine or funded account). Do not duplicate offline-only checks as a substitute for native evidence.

1. Verify baseline and artifact SHA-256 against this checkpoint; inspect diff against approved checkout and approve the helper/manifest/JSON compatibility. Use already-available Windows PowerShell in separately authorized disposable environment, no installations or policy changes in this checkpoint.
2. From extracted bundle root run exactly `powershell.exe -NoProfile -File .\tests\Test-SourceLayoutFixtures.ps1`. Expect exit 0 and `PASS 12 isolated native helper fixture checks`. Capture actual stdout, exit, PowerShell and OS version. Harness creates only temporary fixtures; no real installer. Any nonzero exit or missing result retains HOLD.
3. On disposable NinjaTrader Windows environment with genuine SDK, stage approved canonical C# bytes in an isolated DocumentsRoot fixture (not production); verify the expected SHA-256 from approved manifest, not self-comparison. From candidate directory run `powershell.exe -NoProfile -File .\Test-IcarusMffuPrerequisites.ps1 -InstallRoot "<genuine isolated SDK root>" -DocumentsRoot "<disposable documents root>" -ExpectedSourceSha256 237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee`. Replace placeholders only with owner-approved paths. Expect exit 0 for canonical single-source fixture with genuine assemblies; exit 2 for missing source, wrong digest, alternate-only or duplicate layout, including missing source without expected digest. Record redacted JSON, exact SDK versions/hashes and exit codes. Check source/config location and sentinel bytes in guard-only fixtures. Existing installer overwrite behavior needs explicit owner backup/review before any separately approved install.
4. After native guard/preflight acceptance and separate owner authorization, require genuine NinjaScript Editor whole-library compile (zero errors, exact version), clean and existing install acceptance in disposable environment, then separately authorized read-only MFFU Simulation qualification. Preflight itself deliberately reports actual_sdk_compile_verified=false, account_owner_simulation_verified=false, execution_authorized=false. No orders, pairing or release authorized by this document.

## GitHub receipt
This file is the only authorized write: handoffs/P50-06/checkpoint-001.md on main. START.md is unchanged. The exact resulting commit SHA is returned after creation in the calling chat (cannot embed its own commit hash without another edit). Use GitHub file history for immutable receipt. No other paths or permissions changed.
