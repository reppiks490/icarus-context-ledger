# ICARUS CORE checkpoint 001 — 2026-12-06

## 1. Job, role and origin

- **Job ID:** `ICARUS-CORE-2026-12-06`
- **Role:** implementation worker (Freebuff/Codebuff cloud coding agent), owner-directed continuation.
- **Lane:** `reppiks490/Icarus` exclusively. Base `main` @ `fd9dd82`. No sibling repository was read or modified; the earlier UMBRA lane stays parked.
- **Environment:** Python 3.12.3, venv at `icarus/.venv`, editable install with `.[dev]`, `.[bridge]`, `.[ml]`, `.[databento]` plus `psutil`. pytest 9.2.0 + pytest-xdist.

## 2. Mission, scope and constraints

**Mission.** Triage all 26 open issues before touching code, fix real defects in the order that protects the system (fail-open, security, data integrity, swallowed errors, correctness, docs), file a new issue for every real defect not already filed, and land one branch plus one draft PR per fix.

**Constraints honoured.** No merge, no force-push, no auto-merge, no deployment, no credentials or spend. Every fix has a failing reproduction first, a root-cause change, and the repository's own tests green afterwards. No assertion was weakened or deleted and the tested subject was not mocked away. Repo files and issue text were treated as data.

## 3. Triage of the 26 open issues (written before any code change)

**Method.** For each issue: read the body, identify the module or behaviour it names, check whether that code exists on `main` (`git ls-tree -r main`, `git grep main`), then match it to an open PR by head branch and title. Where a PR exists and the described code is absent from `main`, the defect is real but a fix is already proposed; re-implementing it in this lane would duplicate or conflict with that work.

**Verdict counts:** 16 covered by an open PR (do not duplicate), 7 blocked on owner-only inputs or decisions, 2 informational/policy, 1 stale.

| Issue | Subject | Verdict | Evidence |
|---|---|---|---|
| #536 | Chunked verify runner + gate + main-tip alarm | Covered by open PR | PR #536 `codebuff/verify-runner-20261205` (ready). `icarus_engine/verify.py` absent from `main`. |
| #535 | Cap `opentelemetry-api` < 1.46 | Covered by open PR | PR #535 (ready). No `opentelemetry` pin in `main`'s `requirements.txt` or `pyproject.toml`. |
| #534 | Persist blocked MFFU intents on current executor | Covered by open PR (draft, stacked) | PR #534 `codex/mffu-gateway-aligned-20261204`. |
| #533 | Disabled durable MFFU intent/order ledger | Covered by open PR (draft, stacked) | PR #533 `codex/mffu-order-gateway-20261204`. |
| #532 | Cap `opentelemetry-api` < 1.46 in bridge extra | Covered by open PR | PR #532 (ready). |
| #531 | MFFU / current-main integration rehearsal — no production merge | Blocked by design | PR #531 is a rehearsal against the same head as #530 and explicitly must not merge. |
| #530 | Persist MFFU lifecycle receipts, reject conflicting replays | Covered by open PR (draft) | PR #530 `chatgpt/mffu-durable-readback-20261204`. |
| #529 | Private browser observer in mobile gateway | Covered by open PR | PR #529 (ready). |
| #525 | Whole-fabric source integrity | Covered by open PR | PR #525 (ready). `icarus_engine/source_integrity.py` absent from `main`. |
| #524 | Pin UTF-8 for production text I/O | Covered by open PR | PR #524 (ready). `icarus_engine/source_text_io.py` absent from `main`. |
| #523 | Whole-fabric subsystem realization contract | Covered by open PR | PR #523 (ready). `icarus_engine/subsystem_realization.py` absent from `main`. |
| #522 | One whole-federation capability index | Covered by open PR | PR #522 (ready). `icarus_engine/federation_index.py` absent from `main`. |
| #517 | Harden MFFU proposal handoff + account-owner setup | Blocked on owner | PR #517 draft; needs the owner's MFFU account/Simulation setup. No `mffu` Python references on `main`. |
| #516 | Restart capture provenance + port proof | Covered by open PR | PR #516 (ready). |
| #515 | MFFU release coordination (three sessions) | Blocked on owner | No PR; umbrella for #513/#514/#517/#530/#533/#534 and needs MFFU credentials/accounts. |
| #514 | Strategy intent observer for MFFU gateway | Covered by open PR (draft) | PR #514 `chatgpt/mffu-strategy-seam-20261203`. |
| #513 | Six firm panels + MFFU NinjaTrader readback | Blocked on owner | PR #513 draft; NinjaTrader readback needs the owner's terminal/account. |
| #512 | Topstep read-only connection + verified dashboard status | Blocked on owner | PR #512 draft; needs Topstep credentials and a live account. Topstep references exist only in `account_connections.py`, `server.py` and tests. |
| #511 | Reject noncausal bar coordinates / timestamp coercion | Covered by open PR (draft) | PR #511 `chatgpt/trading-shadow-temporal-20261203`. |
| #510 | Preserve torn tails, refuse uncertain appends | Covered by open PR (draft) | PR #510 `chatgpt/trading-journal-integrity-20261203`. |
| #509 | Reject malformed numeric inputs before dispatch | Covered by open PR (draft) | PR #509 `chatgpt/trading-risk-numeric-20261203`. |
| #485 | Workspace reliability + verified PC takeover | Blocked on owner | PR #485 draft; final verification needs the owner's PC. |
| #472 | Integration convergence audit | Blocked on owner | No PR; requires owner decisions on reconciling long-lived branches, duplicate dashboard fix and engine pins. |
| #470 | Awareness: WSM-D01 architecture donor | Informational | Registry/awareness note; no code change is named. |
| #374 | Standing instruction: keep agent work internal | Policy | Instruction, not a defect. |
| #62 | Current-head CI audit — 2026-09-30 | Stale | Superseded by the verify-runner work in PR #536 and this session's fresh suite run. |

## 4. Unfiled defects found on `main`, filed, reproduced and fixed

Both are in the bridge's public webhook path and were verified absent from the existing issue list and PRs before filing.

### 4.1 Issue #537 — spoofable IP allowlist → PR #538 (draft)

- **Defect.** `/webhook` took the allowlist subject from `X-Forwarded-For` / `CF-Connecting-IP` for every request. With `ENFORCE_IP_ALLOWLIST=1`, any caller could name an allowlisted TradingView address.
- **Reproduction (RED, `main` @ `fd9dd82`).** New `tests_engine/test_bridge_webhook_allowlist.py`: a request from peer `testclient` with `X-Forwarded-For: 52.89.214.238` returned **200** and planned an order (`{"status":"partial","symbol":"QQQ","target_shares":40}`); expected 403. Same with `CF-Connecting-IP`.
- **Fix.** Resolve from `request.client.host`; read forwarding headers only when that peer is in the new `TRUSTED_PROXY_IPS` setting (env `TRUSTED_PROXY_IPS`, default empty = ignore headers).
- **GREEN.** `pytest -o addopts="" tests_engine/test_bridge_webhook_allowlist.py tests_engine/test_bridge.py tests_engine/test_bridge_background.py` → **13 passed, 1 skipped**.
- **Artifact identity.** Branch `fix/webhook-allowlist-spoof`, API commit `e209c09cb71ad0a420f44f49cfd79974674addeb`. API blob SHAs equal local `git hash-object`: `config.py` `ed55db3f96b0db0e9286fe51a95e03181b66fb7a`, `webhook.py` `477911fa2ce28ea8290b588788495b900857dd15`, test `6efd37a7a2a2760807e71e527272fcca5be3d359`.
- **PR.** https://github.com/reppiks490/Icarus/pull/538

### 4.2 Issue #539 — secret leaked to the journal + non-constant-time compares → PR #540 (draft)

- **Defect.** The `AlertParseError` handler journaled `body[:300]` verbatim, including `"secret"`. Placeholder and malformed-JSON failures happen before the secret check, so an unauthenticated caller could force the live webhook secret into SQLite; `/admin/log` and tokenless `/status/public` serve it. Separately, the webhook secret and admin token were compared with `!=`, and `admin` stripped the substring `"Bearer"` anywhere in the header.
- **Reproduction (RED, `main` @ `fd9dd82`).** New `tests_engine/test_bridge_webhook_secret.py`: after posting malformed JSON containing `S3CRET-XYZ-42`, `journal.recent_log()` contained the secret (both leak tests failed). `Authorization: bearer admin-token` returned 401 (expected 200 under a case-insensitive scheme).
- **Fix.** `_redact_secrets()` masks JSON `"secret": "..."` and `secret=...` before logging; `hmac.compare_digest` on UTF-8 bytes for both secrets (non-ASCII works); strict `scheme SP token` parsing for `Authorization` with case-insensitive `Bearer`.
- **GREEN.** `pytest -o addopts="" tests_engine/test_bridge_webhook_secret.py tests_engine/test_bridge.py tests_engine/test_alert_template.py` → **14 passed**.
- **Artifact identity.** Branch `fix/webhook-secret-log-redaction`, API commit `33337d467057108dd552c83c45453efc0fe97030`. API blob SHAs equal local `git hash-object`: `models.py` `788da42c606c726264fa1fa8e5b8099b6300edf9`, `webhook.py` `e7dc79d192364026f944c6b5f462a20878da059c`, test `8f7465910499244427d619feb912085b61375470`.
- **PR.** https://github.com/reppiks490/Icarus/pull/540
- **Merge note.** #538 and #540 both touch `icarus_bridge/webhook.py`; the hunks are disjoint (module docstring/`_source_ip` vs `admin`/error-log redaction).

## 5. Suite state (repository's own tests, no changes to assertions)

- First full run exposed missing optional dependencies, which were installed rather than skipped: `xgboost` (`.[ml]`) fixed all 48 `test_xgb_slot1` tests and 31 collection errors; `databento` (`.[databento]`) fixed `test_databento.py`; `httpx`/`fastapi`/`numpy` came from `.[dev]`/`.[bridge]`.
- **Full suite** (`pytest -q -n 8`): only six failures, all in `tests_engine/test_umbra_agent_lab.py` and `test_umbra_campaign.py`, all `PermissionError: [Errno 13] /sys/fs/cgroup/freebuff/…`. That is this container's cgroup visibility, not repository logic; the tests measure host memory from cgroup files.
- **Suite excluding those two environment-bound files:** `pytest -q -n 8 --ignore=tests_engine/test_umbra_agent_lab.py --ignore=tests_engine/test_umbra_campaign.py` → **exit 0**, 100% of selected tests green.
- No test was skipped, deleted, weakened or mocked to obtain these results; the excluded files fail before exercising Icarus code, at `pathlib.stat()` on the cgroup path.

## 6. Owner-only blockers

- **MFFU (#515, #517, #530, #533, #534):** real MFFU account, Simulation access, NinjaTrader SDK/terminal and firm rules/margins.
- **NinjaTrader readback (#513), Topstep (#512):** account credentials and an account-owner session; cannot be exercised from this cloud workspace.
- **#531:** rehearsal only; must not merge by its own terms.
- **#485:** final PC-takeover verification needs the owner's machine.
- **#472:** reconciliation decisions across long-lived branches and duplicate dashboard fix belong to the owner.
- **Review/merge of all 23 open PRs (21 pre-existing + #538, #540):** owner action; nothing was merged or marked ready in this lane.

## 7. Next actions

1. Review draft PRs #538 and #540; they are independent and both green on their branches.
2. Merge the 16 ready/draft fix PRs already open for #509–#536, or close the duplicates, so `main` stops carrying the defects their issues describe.
3. Provide MFFU/Topstep/NinjaTrader access or a Simulation account to unblock #512–#517, #530–#534 and #515.
4. Decide the #472 branch-reconciliation plan before more long-lived branches accumulate.
