# ICARUS RIOS — Recursive Intelligence Operating System
Owner direction: 2026-12-06 America/Chicago. Architecture charter and claimable design/research backlog; implementation not certified.

> Observe. Understand. Challenge. Evolve.

## Mission
Converge ICARUS into a governed, adaptive, multi-agent scientific intelligence operating system, with quantitative finance as its first domain. RIOS is a federation-level architecture, not a replacement engine or a new competing trading bot. It is not AGI, consciousness, proven profitable trading or unrestricted self-modification.

## Reuse before building
Pin actual code and evidence; identify ownership and usable seams rather than duplicating subsystems.
- Perception: data federation, timestamp-qualified market and macro ingestion.
- Reasoning: APEX Ω, Adaptive Brain, causal router, PANTHEON/AETHER, Chronofold.
- Experiments: Oracle/Fade, DREAMSTATE, PARALLAX, existing replay/backtesting.
- Memory: evidence ancestry, theory/belief ledgers and authoritative SQLite; context ledger for handoffs only.
- Orchestration: existing StarNet and workload/recovery interfaces, without activating paused systems.
- Governance: APEX evidence classes, uncertainty, provenance, independent risk/authority review.
- Decisions: existing paper engine and observation clients, with live execution disabled.

Starting sources: [ICARUS](https://github.com/reppiks490/Icarus/blob/main/README.md), [APEX Ω](https://github.com/reppiks490/Icarus/blob/main/docs/icarus/APEX_OMEGA.md), [agent instructions](https://github.com/reppiks490/Icarus/blob/main/AGENTS.md), [coordination board](coordination.md). Resolve immutable source commits at claim time. Registry entries and documentation are not operational proof.

## Architecture
Sources → evidence admission → world state → hypothesis registry → experiment planner → isolated replay → independent evaluation → durable positive/negative result → model credibility → next research proposal.
Human-controlled promotion is separate; paper execution is a separate authority boundary. Every transition carries source identity, timing, resource budget, authority and outcome. No automatic deployment, production promotion or live orders.

## Minimum contracts
- Capability: ID, owning repo/commit, actual callable seam, version, health, prerequisites, permission and evidence grade.
- Evidence: event/source receipt/local receipt time, validity, source identity/digest, ancestry, contradiction and missingness.
- Hypothesis: version, frozen cutoff, population, null/rival, falsifier, eligibility, metric, abstention and cost model.
- Experiment: immutable input/code/dependency pin, seed, budget, isolation, reviewer, terminal status, results and failing controls.
- Proposal: parent generation, evidence IDs, alternatives, information gain estimate, risks and approval state.
- Authority: deny by default; no self-granted permission or silent elevation.

## Roadmap (cumulative illustrative planning estimates)
Assume sustained authorized work, eligible data, compute and review. Not delivery commitments or measured progress.
| Stage | Time | Exit criterion |
|---|---|---|
| R0 | Days 1–7 | Exact capability/ownership inventory, gaps and reviewed baseline. |
| R1 | Weeks 2–4 | Offline vertical slice from one lawful or labeled synthetic dataset through predeclared hypothesis, isolated experiment, independent verification, durable receipt and next proposal; no lookahead. |
| R2 | Months 1–3 | Existing adapters integrated, durable research registry, retry/recovery and budget controls qualified. |
| R3 | Months 3–6 | Adaptive experiment prioritization, competing models, credibility updates and held-out evaluation. |
| R4 | Months 6–12 | Governed multi-agent research institution with independent reproducibility and approval gates. |
| R5 | Months 12–24+ | Mature ecosystem with sustained reliability, external review, real-data qualification and separate authorized paper acceptance. |

## Claimable initial work
These are proposed assignments, not dispatch receipts. Coordinator checks current scopes/PRs, reserves a narrow target, assigns one writer and independent reviewer; no new schedules, spending, activation, or concurrent writes implied.
| ID | Suggested role | First output |
|---|---|---|
| RIOS-01 | CORE / independent QA | Exact-source capability inventory and dependency map; distinguish implemented, registry-only, and unavailable. |
| RIOS-02 | DATA / QA | Temporal/provenance adapter contract and stale, future, missing, conflicting controls. |
| RIOS-03 | HERMES / ATHENA | Hypothesis and rival registry; frozen populations, falsification, no claims absent eligible evidence. |
| RIOS-04 | Runtime reviewer / QA | Disposable experiment lifecycle contract; bounded admission, restart, deduplication and clean stop. |
| RIOS-05 | Research evaluator / separate reviewer | Reproducible evaluation protocol; independent baselines, costs, leakage and negative results. |
| RIOS-06 | PYTHAGORAS / accessibility reviewer | Read-only observability design bound to real capability states; unavailable is not zero or healthy. |
| RIOS-07 | Release QA / CORE | Cross-system acceptance matrix; fixture, isolated, hosted, native, deployed evidence kept distinct. |

## First acceptance milestone
R1 must reproduce one end-to-end research receipt from pinned inputs, reject future data, missing evidence, duplicated ancestry and unauthorized requests, preserve a failed hypothesis, reproduce the result with an independent reader, and produce a bounded next experiment proposal. Demonstrate restart/idempotency and resource-cap failure. Use existing interfaces where possible. No real market performance claims from synthetic data.

## Execution and coordination
Use the existing [coordination board](coordination.md) and [canonical cooperation bus](https://github.com/reppiks490/icarus-owner-actions/blob/main/coordination/START_HERE.md). Claim before modifying implementation; preserve current release and existing priorities. Begin with read-only inventory and isolated design/acceptance candidates. All shared code changes remain subject to existing owner authorization, separate branch, review, CI and promotion gates. No credentials, live orders, production edits, restart, install, spending, deployment, or schedule changes are authorized here. Avoid excluded owner-created orchestration frameworks; reference existing subsystem boundaries only, do not activate them.
Report work ID, state, writer/reviewer, exact input pins, owned paths, observed commands/results, evidence grade, blockers, next owner. A checkpoint is a save, not a terminal result; do not manufacture tests or repeat completed work.
