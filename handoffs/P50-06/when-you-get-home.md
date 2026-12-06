# When you get home: owner-only steps

Already complete: 12 native helper checks, six native preflight cases, and a standalone C# compile against NinjaTrader 8.1.9.2. No reinstall needed just to match the bridge source. Evidence: [native checks](windows-native-acceptance-001.md) and [SDK compile](windows-sdk-compile-probe-001.md).

## Do now at the PC

1. Keep Windows awake on AC and Desktop Commander connected. Settings → System → Power & battery → Screen, sleep, & hibernate timeouts. If needed, turn off plugged-in sleep just for the test window; the display can turn off. Restore the previous setting afterward.
2. Settings → Accounts → Other users → Add account → I don’t have this person’s sign-in information → Add a user without a Microsoft account. Create `IcarusCompileLab` as a Standard user. Keep the password private. Do not sync or import the everyday profile.
3. Start → account icon → Switch user. Sign into `IcarusCompileLab` once to initialize its separate Documents folder. Do not sign out of the main session, restart, run RC1, or open NinjaTrader yet. Tell Pepe “Compile lab created.”

## Wait for staging instructions

4. Once Pepe confirms the right isolated profile and pinned source are staged, open only that NinjaTrader instance. If it requires sign-in, stop and report the screen; do not use a live/funded profile. In the isolated Control Center: New → NinjaScript Editor → F5 once. Report zero errors or share a redacted diagnostic; do not edit or delete scripts on your own.
5. Only after the isolated compile passes and the separate readback test is ready: the account owner signs into their own genuine MFFU Simulation connection in NinjaTrader. No credential sharing, live account, orders or broker arming. If only Sim101 is visible, stop.

No manual steps for the 50 chats, scheduling, Oracle research, Starnet, or ASCENSION currently. Freebuff and browser tabs do not need to be left open. ChatCMD is an optional separate investigation, not a prerequisite.

Official guidance: [Windows local user](https://support.microsoft.com/en-au/windows/security/identity-signin/manage-user-accounts-in-windows), [NinjaScript Editor](https://docs.ninjatrader.com/ninjascript/how_do_i_resolve_ninjascript_programming_errors), [MFFU Simulation connection](https://help.myfundedfutures.com/en/articles/10082979-ninjatrader-login-instructions).
