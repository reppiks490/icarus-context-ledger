# MFFU-05 | Checkpoint 001 — paper risk acceptance
Date: 2026-12-05 (user-local)
Role: isolated simulation risk QA. Receiving owner: MFFU QA (Pepe routing).
Origin: MFFU-05 private ChatGPT session; private URL not visible to this worker.
Ledger protocol: START.md blob e2305ef8b4a3402298517762f3b181513db11bf7.

## Mission and acceptance gate
Preserve deterministic fake-profile acceptance fixtures for allowed instruments, stale rules, unknown margin, version/effective-time boundaries and rejected manual actions. Paper eligibility is never execution authorization. No actual account access, live orders, market scoring, configuration or limit changes, repository code edits, deployment, installs, spending, jobs or permission escalation. This checkpoint is the only authorized repository write.

## Actual work and immutable evidence
Created an isolated, standard-library-only Python reference and fixture archive in the originating chat. No ICARUS implementation or broker was tested. Archive: ICARUS_MFFU05_paper_risk_v1.zip (originating chat attachment; not uploaded to this ledger). SHA-256:
- Archive: 0d353726a2e0d29956623e236ba01a9bfa02d95583aa06d3460725ff3027bbf8
- fixtures.json: 8c63c4b4ddec953c3203bc3bad5221ad5e5f2bf907696e3ff01e3a8ec1e579cb
- paper_gate.py: 823926f5f6b11c0ccc25e70120e00f627b81a328a81e36a2a1ca34359afad45b
- test_acceptance.py: a288cc106bd61812b531f1068b566a291e1fe741cd9b7d232ce9561ced345732
- verify.py: 9b8a4458b4a03a4be26f602e9321748a6d81e8cb897576eda3336229b2ca0ca0
- verification.json: 0102913648f320cacce9938d1611999ecfc05842845a83f4e384fc837906b2c4
- red.log: a66f1bee328c43efa549825fbfa9ff92483fe26d00ee847023730af402b7a867
- green.log: f8729b92be0f176d8e38db096b8b82e1714737047d0aa73ed5f312e0162f6cc7

## Reproduction
This checkpoint freshly reproduced the previous result from the actual archive in a disposable extracted directory using Python 3.13.5 in the isolated chat runtime, no network or external services. Commands (from extracted directory):
```sh
sha256sum -c SHA256SUMS.txt
python -B -m unittest -v test_acceptance
python -B verify.py > /tmp/mffu05_checkpoint_verify.json
sha256sum /tmp/mffu05_checkpoint_verify.json
```
Observed: all nine manifest entries OK; unittest exit 0, five methods passed in 0.006s; verifier exit 0. 65/65 scenarios passed (57 standalone, eight transitions); eight PAPER_ELIGIBLE, 57 denied, zero failed, zero execution_authorized, zero reported_order_calls. Fresh verifier output SHA-256 exactly matches archived verification.json above. Original RED log: 65 failing subtests against intentionally unimplemented stub, not against ICARUS. Same-author tests/reference agreement and fresh reproducibility are not independent candidate validation.

Coverage: positive eligibility 3; instruments/quantity 7; stale/invalid rules 12; margin 14; rule changes 6; manual/bypass 7; mode/profile/input 8; receipt transitions 8. Input immutability, determinism, unique IDs and malformed top-level inputs tested.

## Fail-closed contract (new exposure eligibility only)
Halt/deny the requested paper eligibility check, never authorize an order, for:
- MODE_DENIED, PROFILE_DENIED, INVALID_REQUEST, ORIGIN_DENIED, ACTION_DENIED, MANUAL_DENIED: wrong mode/profile, invalid request, non-strategy source, unsupported action or manual attempt (including override/arming/limit edits).
- RULES_INVALID, RULES_STALE: absent, malformed, wrong-profile, future-dated, expired, ambiguous or not-yet-effective rule data; no permissive fallback.
- RULE_VERSION_MISMATCH, INSTRUMENT_DENIED, QTY_LIMIT: request not bound to currently effective version, instrument not on active allowlist, quantity exceeds active cap.
- MARGIN_UNKNOWN, MARGIN_STALE, MARGIN_INSUFFICIENT: missing/invalid/wrong-profile or wrong-instrument margin, expired evidence or insufficient synthetic units. Unknown is not zero and cannot imply permission.
- NO_VALID_PRIOR_RECEIPT, RECEIPT_CLOCK_REWIND, RECEIPT_MISMATCH: invalidate prior eligibility and require a fresh evaluation; never carry stale permission across changes. Current evaluation failures also deny recheck.

Synthetic specifics only: FAKE-R1 effective at 900; SIM-A/SIM-B, max qty 2; FAKE-R2 effective inclusively at 1010, SIM-B only, max qty 1. Boundary times 1009/1010/1011. Rule age >=60 seconds and margin age >=30 seconds are stale in fixtures. Synthetic available 200 and requirement 100 per unit; equality allowed. These are not provider rules or recommended production values. Even PAPER_ELIGIBLE always reports execution_authorized=false and order_calls=0. This is NOT a protective exit, cancel or flatten policy; do not block those via this gate.

## Unverified account-specific policy and candidate gaps
Actual MFFU program/account type, phase/status and account-size-specific eligibility; authorized instrument and contract mapping; max contracts/position/exposure and scaling restrictions; actual margin availability, calculation/units, requirements and freshness; rule provenance, version/effective time and timezone; daily loss, drawdown/trailing thresholds, profit/consistency or payout-related restrictions if applicable; session/news/overnight/holding restrictions if applicable; manual versus automated permissions and protective exit/cancel/flatten semantics are all NOT_VERIFIED. This list is a verification inventory, not an assertion that any particular rule applies. No provider rule source or candidate commit was supplied or accessed. Real policy must be mapped and approved separately; do not adopt synthetic TTLs, limits or mode names as configuration. No actual adapter counters, concurrent refresh, atomic snapshots, durable/signed receipt, replay store or configuration persistence tested. Prior receipt assumed trusted in-memory; reference counters are constants, not measured broker calls.

## Next minimum experiment — MFFU QA
Exact blocker: pinned candidate commit, risk entrypoint and authorized rule/schema mapping absent. No live access needed. Obtain these from authorized project artifacts; run the existing immutable fixture matrix against the pinned candidate in an isolated fake-profile harness, with all execution/arming adapters replaced by fail-on-call spies. Inject deterministic clock at rule boundaries; add concurrency/atomic-snapshot and receipt invalidation tests; record candidate-specific reason mapping, actual adapter invocation count (must be zero), and before/after configuration digests (must match). Document any approved policy difference separately rather than modifying baseline expected decisions. Return candidate commit, entrypoint, exact command, expected/actual results, configuration hashes, adapter counters and remaining unknowns. No arming or production readiness claim.
Candidate status: NOT_RUN; live execution authorized: false. Reference status: REPRODUCED_PASS.
 
## Ledger receipt
Target: handoffs/MFFU-05/checkpoint-001.md on main. START.md read and repository metadata reported push permission; checkpoint path read returned 404 before creation. The resulting commit and immutable file link are to be verified and returned in the chat after the create-only operation (cannot self-embed a commit hash).
