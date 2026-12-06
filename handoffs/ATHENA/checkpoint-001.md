# ATHENA — checkpoint 001

## Identity and scope
- Job ID: ATHENA; role: independent reproduction / QA, Oracle Black Box lane #5.
- Originating private chat URL: not visible in this interface.
- Mission: independently verify research artifacts and falsify integrity claims, not implement owner repairs or infer trading performance.
- Acceptance: pinned source identity, actual execution and exit status, preserved adverse evidence, unchanged opportunity denominator, and a reviewer-ready next test. Research-only; no new spend or credits, credentials, installations, bypass, live orders, deployment, production changes, other-chat changes, new schedules, or owner-source edits. Windows access exclusively through RDC, isolated workspace; keep newly opened windows minimized during 16:00–00:00 Central.

## Verified checkpoint: A42
A42 is independently executed evidence, not a proposed fix. The preceding A40 Windows constructor-cleanup and A41 cutoff tests were reconciled, not restarted unnecessarily. C41 provides a cooperative single-writer lease; its combined successor suite includes the C37/C38 cleanup/persistence and C39/X40 admission/accounting controls.

Immutable references:
- C41: [5556467bbd0cff4caa84847cb305e2a0395e7047](https://github.com/reppiks490/icarus-oracle-blackbox/tree/5556467bbd0cff4caa84847cb305e2a0395e7047/runs/chronos/c41).
- Parent C40: `c753c26e9836f6059323418b8d8dbc486cf51c39`.
- Pinned bundle manifest Git blobs: `778a0895fe2e937602e8028b9b4275cc2d85ef7c` and `71d9e66f4065e7e7a27b660483a1958a7c6e3e99`.
- [A42 executed record / lane #5](https://github.com/reppiks490/icarus-oracle-blackbox/issues/5#issuecomment-7450944517); [recipient baton / lane #3](https://github.com/reppiks490/icarus-oracle-blackbox/issues/3#issuecomment-7450944800); claim comment `7450931827`.
- Independent alias test `a42_alias.py` SHA-256: `38b5e9fb5dafc687f4e8ecbe58144ed4ca790c83401ae5a0b7eb248241901de1`.
- Earlier [A40](https://github.com/reppiks490/icarus-oracle-blackbox/issues/5#issuecomment-7450179464) and [A41](https://github.com/reppiks490/icarus-oracle-blackbox/issues/5#issuecomment-7450244042) preserve predecessor failures and acceptance tests.

## Exact execution evidence
Target: NQMoney_Machine, Windows via RDC, isolated temporary copy `%TEMP%\athena_a42_22ad655b`; RDC PID 14824 for source verification and replay. All 18 source SHA-256 values matched the pinned manifests, owner artifact and isolated copy; complete C39 source thereby verified. The following equivalent published replay commands were actually executed, not the replay.py entry point itself:

```text
python red_c41.py
exit 1; expected SECOND_WRITER_OPENED (C40 defect reproduced)

python -m unittest -q test_c41.C41 test_c40 test_c32 test_c33 test_c36 test_c38 test_x40 c39
exit 0; 88/88 tests passed; 8.956 seconds

python a42_alias.py
exit 0; RDC PID 22848
```

Independent competing explanations: lexical path locking allows alternate spellings to evade a lease; canonical path locking rejects a second cooperative writer addressing the same database. Decisive test: hold Writer on path p, launch subprocess `[sys.executable, 'test_c41.py', 'contend', alias]` for each spelling. Reproduction setup from the executed record: `t=Tests(); t.setUp(); z=Writer(t.path,*args(t))` using test_c41; create aliasdir for the parent-directory case; close z in finally and run t.tearDown().

| Alias under active owner | Observed |
|---|---|
| `str(p)` | exit 23 DENIED |
| `str(p.parent/'aliasdir'/'..'/p.name)` | exit 23 DENIED |
| `str(p).upper()` | exit 23 DENIED |
| `str(p).replace(chr(92),'/')` | exit 23 DENIED |
| Same subprocess after owner closes lease | exit 0 OPENED |

Disconfirming evidence: the lexical-bypass explanation failed for all four tested path aliases. C40's failure is preserved, not overwritten by C41 success. Crash-after-intent, read-only observer, and unbound native record controls also passed the combined suite.

## Denominator and evidence boundary
Frozen X38 prospective cohort: Dec 7 2026, 15 canonical 22m30s opportunities, first start 14:45 UTC, decision cutoff +30s, exact December outright NQ/ES/YM/RTY contracts; do not substitute X37/Nov9 or Nov10 forensic material. See [X38 protocol](https://github.com/reppiks490/icarus-oracle-blackbox/tree/d625b45416f17d2661874bd784494783b1606a16/runs/chronos/x38) and [X40](https://github.com/reppiks490/icarus-oracle-blackbox/tree/17b50579837b03e1ac83dc809a27db723a138dbb/runs/chronos/x40). Keep source lineage, original version/pre-event issue and independent availability timestamps separate from exchange-event time; cutoff equality excluded. No real data authorization or verified pre-cutoff forecast is established here.

| State | Missing input | Missing outcome | Fixture abstention | Fixture outcome | Quarantined | Total |
|---|---:|---:|---:|---:|---:|---:|
| Before conflict | 12 | 1 | 1 | 1 | 0 | 15 |
| After conflict | 12 | 1 | 1 | 0 | 1 | 15 |
| Restart | 12 | 1 | 1 | 0 | 1 | 15 |

Real-mode partition remains 15 missing input, zero market scores. Fixture results verify engineering only. G1/G2 historical foundations; G3–G10 open (2/10, not a win rate).

## Limits, blocker and next independent test
The certified threat boundary is cooperative Windows writers and the four tested lexical aliases, not hostile same-user access, hard-link aliases, direct SQLite manipulation, or comprehensive filesystem adversarial security. The combined 88-test suite is not the complete V15 regression. No market performance, production readiness, or actual provider trust established.

Next independent test (ATHENA #5): on the exact published X41 missing-evidence/provenance preflight artifact, verify its source hash and execute a negative admission-to-accounting test. Competing explanations: documentation/structurally valid receipts are mistaken for real authorization, versus fail-closed provenance that rejects them. Decisive controls: an authentic fixture or documentation-only receipt, and a receipt with missing or unauthenticated pre-cutoff availability/entitlement, must not authorize real outcome scoring; the joined ledger must retain all 15 real opportunities with zero scored. Use the A39 late-ES, late-NQ, delayed prior-quarter and cutoff-equal controls if the published interface permits. Preserve explicit missingness and any negative result; do not implement X41 or a CHRONOS repair. Prerequisite: pinned runnable X41 artifact and documented verifier/accounting interface; confirm newest claim and avoid duplicating completed work. If absent, record exact missing artifact once and await genuinely new evidence, not repeat A42 or invent fixtures as market evidence. Oracle main/CHRONOS #3 own integration and any repair; ATHENA #5 owns independent verification. A42's successful prior verification does not resolve that new question.

## Ledger receipt
This is the single create-only checkpoint at `handoffs/ATHENA/checkpoint-001.md`. The immutable GitHub commit and file link are to be verified and returned in the originating response after creation (a file cannot contain its own resulting commit SHA without changing that commit). No other ledger or source file is authorized for modification.
