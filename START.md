# ICARUS Context Ledger
Private owner-controlled documentation repository. This is a continuity layer, not a code or deployment repository.

## One checkpoint per chat
Use `handoffs/<job-id>/checkpoint-001.md` (or the next unused sequence for your job). Do not write another worker's file, force-push, publish, change access or add credentials. If you cannot safely write to this repository from regular ChatGPT, return a ready-to-save Markdown checkpoint and say explicitly that it wasn't committed. Do not switch to Work or Codex. Only include project information needed for continuation. Never paste private transcripts, credentials, account identifiers, personal details, raw provider data, internal instructions, or content without sharing rights. Reference an authorized source rather than copying it.

## Required fields
1. Job ID, role and originating private chat URL (if visible).
2. Mission, scope, acceptance gate and protected constraints.
3. What actually changed or was learned. Record candidate vs verified artifact and exact commit/hash/source; no invented or speculative receipts.
4. Reproduction evidence: command, runtime/target, pass/fail/exit, known coverage gaps. Separate independently reproduced results, reported claims and mock fixtures.
5. Exact blocker, attempted routes, next minimum experiment and receiving owner. If blocked, report what would unblock it instead of repeating the same check.
6. GitHub receipt (verified commit/link after writing), or ready-to-save with access blocker.
7. For Fade/Black Box: preserve forecast pre-event issue time, source lineage, competing hypotheses, frozen cohort and opportunity denominator; distinguish engineering checks from actual market evidence. A result can narrow mechanism without validating forecasting performance.

Production changes, account pairing, restarts, data spending, live orders, or permission escalation are outside this documentation assignment. The names in ROSTER are routing identifiers, not newly scheduled workers.
