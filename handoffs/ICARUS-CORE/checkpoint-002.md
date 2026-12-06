# ICARUS CORE checkpoint 002 — tokenless status feed read-path disclosure

**Date:** 2026-12-06 · **Base:** `main` @ `fd9dd82` · **Lane:** `reppiks490/Icarus` only

## 1. What was proven (real requests, not code reading)

Built the bridge in shadow mode with `webhook_secret=REAL-WEBHOOK-SECRET-9` and `admin_token=REAL-ADMIN-TOKEN-7`, then used `TestClient`:

1. `POST /webhook` with a malformed TradingView body containing the real secret → `200 {"ok":false,...}` (parse error is journaled with `body[:300]`).
2. `GET /status/public` with **no Authorization header** → `200`, and the response text contained `REAL-WEBHOOK-SECRET-9` inside `log[0].msg` (`... | body=b'{"secret":"REAL-WEBHOOK-SECRET-9",...'`). It also returned paper orders (`broker_order_id`, qty, stop), account equity/cash/buying power, and internal log lines.
3. A valid order-fill with `meta="sys=RATE;secret=REAL-WEBHOOK-SECRET-9;ref=20000"` leaked the same value through the `alerts` array.
4. `GET /admin/log` without a token → `401`; with the token → `200` and full detail. The admin route was already correctly gated.
5. `REAL-ADMIN-TOKEN-7` did not appear in the public feed.

## 2. Fix — issue #541 / draft PR #542

Branch `fix/public-status-read-redaction`, API commit `a2e9f6461f7c9f716217f403ca83dbc1ebf952bc`.

- Public log rows drop the `| body=...` request excerpt; only the parse-error reason remains.
- The whole public payload is recursively scrubbed: configured webhook/admin/Alpaca values plus `secret=...` and `"secret": "..."` patterns become `[REDACTED]`.
- Dashboard shape unchanged (`orders`, `alerts`, `account`, `log` with ts/level/msg), so the UI keeps rendering.
- `/admin/log` remains token-gated and keeps full detail for the operator.

## 3. Evidence

- RED on `main`: `pytest -o addopts="" tests_engine/test_bridge_public_read_surface.py` → **3 failed, 3 passed** (secret from parse error, raw body excerpt, meta-smuggled secret).
- GREEN on branch: same file **6 passed**; with existing bridge files `test_bridge.py`, `test_bridge_background.py`, `test_alert_template.py` → **17 passed, 1 skipped**.
- No existing bridge test or assertion was changed.
- Full suite on the branch: **only the six known `umbra_*` cgroup-PermissionError failures**; nothing new.
- Pushed blob SHAs equal local `git hash-object` of the tested files: `icarus_bridge/webhook.py` `7f9941e290f7ba49b69ec3c4dc932062495eecd9`, `tests_engine/test_bridge_public_read_surface.py` `2470600a221d6b63dcc90e00ea33b154bdd383ee`.

## 4. Residual scope (documented, deliberately not changed)

The public feed still serves the intended trading view — paper orders, positions, equity, alert rows — without a token; that is its documented purpose and what the dashboard polls. Credentials and raw request bodies no longer cross the boundary. An operator who does not want positions readable on the network must bind to localhost or place an authenticated proxy in front. Changing that is an owner product decision, not silently taken here.

## 5. Open

- Draft PRs #538 (spoofable allowlist), #540 (secret in journal + constant-time compare), #542 (public read-path scrub) — none merged, none marked ready.
- All prior triage and owner blockers remain as recorded in `checkpoint-001.md`.
