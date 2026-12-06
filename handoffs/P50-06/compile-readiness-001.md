# MFFU native compile readiness 001

Read-only remote preflight. NinjaTrader was closed; no install, launch, profile change, credential read, or account action took place.

- The installed canonical `IcarusMffuBridge.cs` at the expected Custom root matches the reviewed candidate exactly: SHA-256 `237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee`. The old alternate path under AddOns had no same-named copy. This was a targeted two-path comparison, not a scan for renamed class duplicates.
- The two expected bridge configuration paths did not contain that named file. No configuration content was read; this is not proof of account or platform connection status.
- NinjaTrader Core and Gui version `8.1.9.2`; source inputs pin before any compile. Core SHA-256 `70c0438854a3a92b532a95b02651c4971561447f6b45cf2178d6973d99ff9540`; Gui SHA-256 `221f5b01bd0b4b1e6ee64ef23f64ffb7e245198595ec0780992aae2098e3a6b1`.
- Prior evidence: [12 Windows fixtures and six preflight cases](windows-native-acceptance-001.md). Actual NinjaScript compilation and genuine MFFU Simulation readback remain unverified.

## Compile checklist, pending separate authorization

1. Identify a disposable Windows/NinjaTrader profile or environment and verify it does not share the everyday Custom directory, active account connections, or bridge configuration. If isolation cannot be verified, stop. Do not reinstall over the existing working setup. Recheck the candidate source and actual SDK version/hashes against the pins.
2. Open only the isolated NinjaTrader instance. No usable bridge pairing configuration or live account connection. In Control Center choose New → NinjaScript Editor, press F5 once. Save the list of errors/warnings, version and source hashes and any compiled artifact hash. Stop on errors; no changes to the main library. Zero errors and reviewed warnings are required.
3. Separately, let the account owner sign in directly to the genuine MFFU Simulation account for read-only verification. No credentials in the ledger, no live/funded mode, no orders or arming. If verification fails, hold release and record exact failed gate.

The matching installed bytes do not require a reinstall simply to make the source version match. They do not authorize compiling within the existing everyday profile.
