# ICARUS CORE checkpoint 003 — composed bridge security stack (#538/#540/#542)

**Date:** 2026-12-06 · **Base:** `main` @ `25f15443` · **Lane:** `reppiks490/Icarus` only

## 1. Composition outcome

One branch, `compose/security-bridge-fixes`, carries all three fixes and is published as **draft PR #545** (issue #544):

- #538 spoofable allowlist — TCP-peer source resolution, forwarding headers only from `TRUSTED_PROXY_IPS`;
- #540 journal secret redaction + constant-time compares — `_redact_secrets()` on the parse-error excerpt, `hmac.compare_digest` for webhook secret and admin token, strict `Bearer` parsing;
- #542 public egress scrub — public log rows drop the `| body=...` excerpt and the payload is recursively scrubbed.

Cherry-picking onto the then-current `fd9dd82` produced **one conflict**, in the shared helper block of `webhook.py` where both #540 and #542 add secret regexes/functions. Resolution kept one `_SECRET_JSON` / `_SECRET_ASSIGNED` pair, #540's journal-side call and #542's egress-side call. No call site was collapsed, so each fix stays independently load-bearing.

**Gap closed during composition:** #540 redacted parse-error bodies, but a *valid* alert could still persist the secret through `meta` (`meta="sys=RATE;secret=…"`) and its copy in `raw`. `models.parse_alert` now scrubs a `secret` key and `secret=...` / `"secret": "..."` text in both before journaling.

**Base advance handled:** `main` moved from `fd9dd82` to `25f15443` (#516) while the stack was being published. The first API commit uploaded `webhook.py` derived from the old tip and therefore dropped #516's `unreal = None` sampler handling. Diffing the branch against the new base caught it; commit `0af74a5` restores it. Final tree = current `main` + the three fixes + four tests, with no main change reverted.

## 2. Artifact identity

- PR: https://github.com/reppiks490/Icarus/pull/545
- Head: `0af74a59579756e7b97adf1dc31e477f0c91f8ff` (parent composition commit `fcb1365a5ede50eae412b5f6ac889f7150b9959b`)
- Local worktree `/tmp/icarus-pr-head` matched the fetched remote head exactly (`git diff --quiet`), and every pushed blob SHA equals local `git hash-object`:

| Path | Blob |
|---|---|
| `icarus_bridge/config.py` | `ed55db3f96b0db0e9286fe51a95e03181b66fb7a` |
| `icarus_bridge/models.py` | `9aad5c44df5f9fa0ca584bd4e2d4abd43baea363` |
| `icarus_bridge/webhook.py` | `d8c9c37408fe912cc89c868242c5d5c188a56764` |
| `tests_engine/test_bridge_webhook_allowlist.py` | `6efd37a7a2a2760807e71e527272fcca5be3d359` |
| `tests_engine/test_bridge_webhook_secret.py` | `8f7465910499244427d619feb912085b61375470` |
| `tests_engine/test_bridge_public_read_surface.py` | `2470600a221d6b63dcc90e00ea33b154bdd383ee` |
| `tests_engine/test_bridge_composed_read_path.py` | `0e5fee4ea34a92853c2d9cdba487bc3b9481c81f` |

## 3. Evidence on the actual PR head (`25f15443` + 7 files)

- RED on the old base `fd9dd82` with the four repro files: **11 failed, 7 passed** (spoofed allowlist, journal secret, public secret/body, composition checks).
- GREEN on the composed branch, including the pre-existing bridge files and #516's new `test_bridge_journal.py`:
  `pytest -o addopts="" tests_engine/test_bridge_composed_read_path.py test_bridge_webhook_allowlist.py test_bridge_webhook_secret.py test_bridge_public_read_surface.py test_bridge_journal.py test_bridge.py test_bridge_background.py test_alert_template.py` → **31 passed, 1 skipped, 4 subtests passed**.
- No existing bridge test or assertion was modified; the branch changes only three source files and adds four test files.
- Revert isolation on the PR head (each fix reversed in place, then restored):
  - #538 reverted → **3 failed, 5 passed** (both spoof tests plus the composition spoof test);
  - #540 reverted → **3 failed, 5 passed** (both journal-secret tests plus the composition malformed-body test);
  - #542 fully reverted (log-row rewrite *and* final scrub) → **2 failed, 8 passed** (public body-excerpt test plus the composition public check);
  - restored tree → **18 passed**.
- Real requests: a malformed body and a meta-smuggled secret are absent from `journal.recent_log()`/`recent_alerts()` **and** unauthenticated `/status/public`; `orders`, `alerts`, `account` and `log` keep the dashboard shape and row keys.
- Full suite: **12 failures, identical to the 12 on clean `main` @ `25f15443`**:
  - 6 known `umbra_*` cgroup `PermissionError` tests;
  - 6 pre-existing on the new base — 3 `test_federation_index.py`, 1 `test_source_text_encoding.py`, 2 `test_source_integrity.py` (the drift PR #543 is about).
  The composition adds **zero** failures. On the previous base the only failures were the six umbra ones.

## 4. Merge state

#538, #540 and #542 remain open, draft, unmerged and unchanged. **#545 is draft and unmerged**, not marked ready. Nothing was pushed to `main`; no sibling repository was touched.

## 5. Residual scope

The tokenless `/status/public` feed still serves the intended trading view (paper orders, positions, equity, alert rows); that is its documented purpose. Credentials and raw request bodies no longer cross it. Restricting the view itself (bind to localhost / authenticated proxy) remains an owner decision, unchanged from checkpoint 002.

The six non-umbra failures exist on `main` before this stack and belong to the source-integrity/federation reconciliation (#543), not to these security fixes.

## 6. Next actions

1. Review draft PR #545; merge it as the composed stack, or close it and take #538/#540/#542 individually — do not merge both paths.
2. Resolve the pre-existing integrity/federation drift on `main` through #543.
3. All owner-only blockers from `checkpoint-001.md` remain unchanged.
