# MFFU RC1 path repair: native Windows acceptance 001

Ran the pinned P50-06 candidate remotely on the owner’s Windows machine, using only a disposable staging folder and synthetic Documents root. Bundle SHA-256 `cc6cc87363374f0228256e2c41a0c76f9eb890307baa74066f8a98f2bed3da03`. Copied only the Core/Gui assemblies into a temporary reference directory and verified the copy hashes against the installed originals; inspected metadata without loading the DLLs. Staging removed after completion.

- Windows build 26300; Windows PowerShell 5.1.26100.9818; NinjaTrader Core and Gui 8.1.9.2.
- `powershell.exe -NoProfile -NonInteractive -File tests\\Test-SourceLayoutFixtures.ps1`: exit 0, `PASS 12 isolated native helper fixture checks`.
- Native prerequisites script ran on six disposable input cases. Canonical expected digest passed; all five negative cases rejected with exit 2, including the duplicate with a matching canonical hash.

- canonical: exit 0; layout=true; expectedHashMatch=true.
- wrong_hash: exit 2; layout=true; expectedHashMatch=false.
- duplicate: exit 2; layout=false; expectedHashMatch=true.
- alternate_only: exit 2; layout=false; expectedHashMatch=false.
- missing_expected_hash: exit 2; layout=false; expectedHashMatch=false.
- missing_no_hash: exit 2; layout=false; expectedHashMatch=null.

Input file hashes:
- tests/Test-SourceLayoutFixtures.ps1: `a82eaa2573915af6cafdcc73811ace73a7f147a585f900a22e8c1e51e9868693`
- candidate/Get-IcarusMffuSourceLayout.ps1: `7088890f87b9abcdb12a2aac14664e6b1b26f03e38fe7f171754d6e4ab5627c8`
- candidate/Test-IcarusMffuPrerequisites.ps1: `6795d60f3bd30d2d5be1a9d555dc1d0a8ffe3e7c9cee0eef61aedb17dd0c1f54`
- candidate/IcarusMffuBridge.cs: `237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee`

No actual installer, launch, native NinjaScript compile, MFFU account session, broker arming, or orders. `actual_sdk_compile_verified`, `account_owner_simulation_verified`, and `execution_authorized` all remained false. Next: separately authorize and stage an isolated NinjaTrader compile; release stays on hold. This supersedes the native-fixture NOT_RUN in P50-06 checkpoint 001, not its remaining release gates.
