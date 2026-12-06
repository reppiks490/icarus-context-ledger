# checkpoint 006 (part 2 of 3) — deferred items

## 3. Clock-bound class — not done, patch shape fixed

All four remaining fields already route through `_stamp()`
(`_validate_session.started_at_utc`, `_validate_summary.completed_at_utc`,
`owner_status.updated_at_utc`, evidence `observed_at`), so the bound belongs
there once. Insert after the timezone check, reusing #143's tolerance constant:

```python
ahead = dt.astimezone(timezone.utc) - datetime.now(timezone.utc)
if ahead > CLOCK_SKEW_TOLERANCE:
    raise ValueError(
        f"timestamp {value} is {ahead} ahead of the validating clock "
        f"(tolerance {CLOCK_SKEW_TOLERANCE})"
    )
```

`_validate_event` keeps its explicit check with the same constant, so #143's
message and its test are untouched.

Four tests, one per field — deliberately not one parameterised test, so a future
refactor cannot drop a field without a named failure:

- `test_a_session_started_in_the_future_is_rejected`
- `test_a_summary_completed_in_the_future_is_rejected`
- `test_owner_status_updated_in_the_future_is_rejected`
- `test_evidence_observed_in_the_future_is_rejected`

Each asserts both halves in one test: far-future rejected, at-now accepted.

Not started. The change is one block inside `coordination_fabric/__init__.py`
(687 lines, 25 KB); this session can only write payloads under ~2 KB, and no
fragment of that file may be written piecemeal without corrupting it. I did not
fake this with a wrapper module or a schema-only change.

## 4. #145 EXPORT_MATRIX wording — not done

No numbers change. The `177 / 89 / 15` figures at `EXPORT_MATRIX.md:128-129` have
no provenance anywhere in the repo (single occurrence, no evidence artifact), and
the PARALLAX/DAEDALUS counts at `:173-175` are classed as unrevalidated historical
claims by `mission/continuations/2026-10-09-hybrid-reconciliation.json:8015`.
The correction says so in the matrix: historical figures, unrevalidated, not
current facts.

Not applied: the file is 208 lines / 8 KB, above the write ceiling, and I did not
read its current text this session, so I will not invent replacement wording for
lines I have not seen. #145 stays open with its evidence.
