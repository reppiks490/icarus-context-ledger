# checkpoint 007 (part 2 of 2) — audit finding, state, blockers

## 2. Audit: one new defect, filed as far as the channel allowed

`check_state` (the drift gate, `coordination_fabric/check.py`) never compares
`coordination/index.json` with a fresh compile. Step 4 compares `collisions.json`;
step 5 compares only the session-id set and `counts`. Proven on a two-session
collision fixture:

```
baseline                                        ok: true, collisions: 1
edit a row (pr, reserved_targets), counts same   ok: true   <-- undetected
empty index.json collisions, counts same         ok: true   <-- undetected
empty collisions.json (the compared file)        ok: false  "disagrees with a
                                                 fresh compile"
```

Full reproduction and fix shape are in issue text; the issue could not be filed
because the token lacks `issues=write` (403) and the integration's issue endpoint
returned 403 four times. Nothing was weakened to get it through.

## 3. Delivery state

- `test/board-age-cases` = `9ac1216` (branch created earlier, still empty of the
  file). Local commit `0280c8e` (`tests/test_board_age.py`, 2,166 B, sha256
  `679a7cba…d376`) is verified on a clean clone but unpushed.
- `test/package-cycle-regression` = `bd1a3a2`; PR #150 open, draft, 1 file +76,
  mergeable_state clean, file present at 3,029 B.
- `main` = `9ac1216`, unmoved before and after every push attempt.
- `fix/board-age-behavioural` = `9ac1216`, empty.

## 4. Still blocked

| Item | Payload | Status |
|---|---|---|
| `tests/test_board_age.py` | 2,166 B | refused: contents, batch, blob, push |
| clock-bound `_stamp()` + 4 tests | 33 KB + new file | not attemptable |
| #145 `EXPORT_MATRIX.md` | 12,881 B | not attemptable |
| index.json drift issue | issue body | `issues=write` refused on token; integration 403 |

Payloads that did land: 1,276 B (20:24Z) and 1,388 B (20:28Z). Everything above
~1.4 KB was refused in the same minutes, on both endpoints.
