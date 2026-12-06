# Isolated NinjaScript Editor gate

The Windows terminal is reachable without elevation. No dedicated NinjaTrader compile profile was found in the targeted profile check, and neither a usable Sandbox client nor a running Hyper-V management service was observed. No profile, optional Windows feature, or application was changed. The previous [SDK compile](windows-sdk-compile-probe-001.md) remains valid but is not Editor acceptance.

## Lowest-impact next route

- Owner creates a standard local Windows test account, separate from the everyday profile, and signs into it once. Preserve the existing desktop session; use Switch user rather than reboot or sign out of the everyday user. Owner keeps local credentials private. No cloud sync or profile data copied.
- Before launch verify the new user's actual Documents root is distinct, local, and has no junction/shared mapping into the everyday Custom tree. Verify that the existing machine-wide NinjaTrader 8.1.9.2 binary can be used; no installer, backup import, or profile redirection. Stage only `IcarusMffuBridge.cs` with the reviewed SHA-256 `237d73545be872f6903999c54ddeed1392b313c3efca7dc4e13464b616c870ee` into the isolated Custom tree. Accept only the official Simulation-capable startup; stop at a login requirement until the owner can use an appropriate non-funded account. Do not copy pairing configuration or live connections.
- Run the actual Editor compile once in the isolated profile, see [compile checklist](compile-readiness-001.md). Require exact source and SDK pins, zero errors, reviewed warnings, and retained evidence. This will still not constitute genuine MFFU Simulation readback; that is a separate owner-only gate.

[Windows account creation](https://support.microsoft.com/en-au/windows/security/identity-signin/manage-user-accounts-in-windows) · [NinjaTrader per-user Documents layout](https://support.ninjatrader.com/s/article/NinjaTrader-Desktop-Installation-Guide?language=en_US)
