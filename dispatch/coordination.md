# ICARUS coordination board

Updated 2026-12-07. Start here before changing project files or requesting another worker. This is the shared handoff for the coordinator, ChatGPT work lanes, and Freebuff. It complements the dated dispatch records; it does not change schedules, dispatch agents, or authorize edits.

## How to use the board

1. **Pick the next item with usable inputs.** Release blockers and defective behavior come first, then independent checks. Do not rerun completed work just to report another test count.
2. **One writer per file scope, a different reviewer.** Before writing, check the item's owner and current repo head; check open PRs for overlapping paths. Use a separate branch/worktree for approved code edits. Freebuff may implement an assigned item or review it, not both. If another lane is already editing the scope, leave its files alone. Ask the coordinator to reassign instead of treating silence as permission.
3. **State dependencies explicitly.** If a prerequisite is missing, mark the item blocked, name the missing artifact and who can supply it, and switch to another authorized independent item. Checkpoints are saves, not stopping points.
4. **Return one evidence handoff.** ChatGPT lanes return it in their own chat. Freebuff returns it in its existing PR or work log when that channel is authorized; otherwise provide a draft. The coordinator reconciles the queues and routes the next assignment when requested. A task is not sent merely because it appears here.
5. **Review before promoting.** Use `READY`, `ACTIVE`, `REVIEW`, `BLOCKED`, `DONE` for actual state and keep evidence grade separate: `fixture`, `actual-isolated`, `native`, or `deployed`. A native check and a deployment result are not interchangeable. A passing isolated check does not certify a release, live execution, or the original Oracle method.

### Handoff format

```text
Work ID | state | writer | independent reviewer
Base commit / immutable input hash:
Files or component owned:
Acceptance command and observed result:
Artifact, PR or authorized evidence reference:
Limitations / blockers:
Next concrete step, recipient and prerequisite:
```

Use public-safe evidence here: source commits, reviewed patches, sanitized outcomes, and existing chat links only where approved. No credentials, raw account records, private download links, machine details, or new public chat shares. Do not paste evidence from closed locations merely to work around access controls.

## Starting queue

These are ownership and routing assignments, not claims that a worker is currently running. Current statuses reflect the latest reviewed outputs; independently qualify each artifact before using it as a release input.

| ID | State | Writer / reviewer | Next acceptance gate |
|---|---|---|---|
| MFFU-COMP | REVIEW | P50-06 / MFFU-06 | Internal 6,290-file composition independently reproduced. Keep that digest tied to its exact inputs; any integration changes require a new candidate and fresh manifest. |
| MFFU-OWNER | REVIEW | MFFU-05 / MFFU-06 | Isolated server-owned rule-state candidate returned. Verify the operational configuration boundary without altering live settings. |
| MFFU-FRESH | REVIEW | MFFU-02 / MFFU-06 | Isolated source-freshness v2 reference returned. Evaluate producer-side observation authority and legacy readback-only compatibility; don't join into MFFU-OWNER files without an agreed integration owner. |
| MFFU-NATIVE | BLOCKED | MFFU-04 / MFFU-06 | Obtain independently authorized Editor F5 and genuine Simulation receipts as separate gates. Packaging, SDK-only and fixture receipts cannot substitute. |
| DATA-VIS | REVIEW | P50-14 / QA-01 | Committed-generation publication candidate passed reported importer/HistoryHub checks; independently replay the crash and rollback controls before integration. |
| DATA-TIME | REVIEW | DATA-02 / DATA QA | Historical authority fixture returned; authenticate actual calendars and as-of provenance before admission. Keep dated-contract imports separate from display prices and DATA-VIS. |
| ASC-TRACE | REVIEW | LOOP / QA-01 | Forward-only provenance producer returned. Future runtime evidence is separate from the still-missing original A30 launch evidence; never backfill it. |
| STAR-NATIVE | BLOCKED | P50-12 / AETHER | Verify byte identity of the genuine Workroom route and view, then run native reconnect/accessibility acceptance. Isolated controls do not close the gate. |
| RELEASE-ART | REVIEW | RELEASE-02 / Release QA | Sdist promotion gate now distinguishes current main and historical PR merge artifacts. Independently confirm exact archive/source binding before use. |
| ORACLE-MATH | REVIEW | CHRONOS / ATHENA | Review conditional assumptions and counterexamples independently. Do not score synthetic paths as market outcomes. |
| ORACLE-SOURCE | BLOCKED | MAIN + HERMES (distinct timing and attribution scopes) / ATHENA | Needs authenticated original source with sufficient clock/calibration evidence. Original-method validation remains at 2/10, with no real windows scored. |
| CROSS-QA | READY | QA-01 / Release QA | Audit handoff grades across lanes; reject stale pins, copied test rows and unsupported native grades. No authority to promote builds. |
| ENGINE-T1 | REVIEW | ENGINE / unassigned reviewer | PR #309 is open, ready and unmerged, stacked on #308 at `c4eb2c9d`: five Tier-1 fail-closed follow-ups, 10 files, hosted CI 15 checks (14 success, 1 skipped). Evidence: `handoffs/ICARUS-ENGINE/checkpoint-002.md`. Next: independent review of the PR; the live gate stays RED on the Icarus `GH006`/`verify-receipt` block, which is CORE/owner work. |

The active reminder, hourly read-only reviewer, and separately requested manual chat batches keep their existing roles. This board does not turn on a separate repository sweep or give Freebuff automatic write access.
