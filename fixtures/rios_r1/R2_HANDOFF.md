# RIOS R2 fixture handoff — 2026-12-06 Chicago
State: REVIEW, writer current RIOS session, proposed independent reviewer QA-01/ATHENA (not dispatched).
Base: R1 60b53ad3050d5fd2eedeb356b04a6321c92a7db6; R2 code/test head 90f7f57a62101b95e2c066c1d265797c24d125e0.
Scope: fixtures only. No paid call, provider request, PC operation, deployment, order, or schedule change.

## Verification
`cd fixtures/rios_r1 && python -m unittest -v`
RED: missing r2 module. GREEN: 26 tests in 0.761 s, all passed (10 R1, 16 R2). Actual child process exits 73 before SQLite commit; read-only verifier finds no committed result; retry succeeds. Corrupted stored receipt rejected by replay and verifier. Changed specification/inputs change identity; input ordering does not. Unknown/nonzero cost and row/serialized byte cap rejected. All evidence grade fixture.
Exact Git blobs: r2.py 1b530db88a84af529132c9dbb798ef744866fca1; test_r2.py c573561adf143272f25403a25daa18a06dd7868e. SHA256 respectively 41af79077d6a1156a0638cb80fa1af37d449b9ed8915526061cf9572f2edfebf and 3dd2c8f83295210685628aeb10b0285fe19a98c88595e2578e0cd846bb7e85ae. Remote blob readback matched tested local files.

## Actual APEX source seam inspection (not runtime acceptance)
Repository reppiks490/Icarus; inspected main file blobs, listed individually, not an assertion of a common frozen commit.
- icarus_engine/apex/contracts.py blob 5a50d43ed2ec4445776ba66b9498f48feb998b93: normalize_evidence, evidence_id, authority_flags. Reuse typed evidence; never relabel synthetic data as observed. Fixture integer clocks and caller root labels are not APEX evidence.
- icarus_engine/apex/store.py blob c6b0d87e0652e19628ab7bfbcb1292b1d9b2f6cf: record_evidence, evidence_as_of, integrity_status; use existing store/receipt authority for actual integration; do not make fixture SQLite authoritative.
- icarus_engine/apex/theory.py blob 7891b52be600f488099613f91168b41e0cd0069b: TheoryLibrary.record/transition/as_of. Require falsifiers and verified evidence IDs before real promotion. The inspected transition validates uniqueness and theory existence; upstream evidence resolution still needs independent qualification.
- icarus_engine/apex/information_gain.py blob 03a909b53b3ad72c8de0ec06a28966f27c62db6c: rank_observations, rank_experiments, rank_compute_jobs. Missing acquisition cost defaults to 0.0 in rank_observations; missing compute cost also defaults to 0.0 in rank_compute_jobs. Ranking is not a zero-spend admission boundary; guard unknown monetary cost outside ranking. Do not interpret score as approval. Proposed integration QA: absent vs confirmed zero cost, unknown availability, stale cost quote, nonzero cost, duplicate job and bounded ranking.
- Source documentation docs/icarus/APEX_OMEGA.md blob 403dcda890cc1ff084948db11463129a531a7502 documents research-only authority and network-owned receipt clock.

## Remaining
Receipt reader shares validation/identity code; not independent personnel nor fully independent implementation. Row/byte caps are not OS-level CPU/RAM/disk enforcement. No source authentication, pre-outcome commitment timestamp, real statistical power, sustained recovery, concurrency stress, hosted/native validation or complete source integration yet. R2 is the second fixture revision, not completion of charter stage R2.
Next: independently reproduce controls and qualify actual APEX pre-ranking cost guard and evidence reader at one frozen commit. Keep code changes in separate authorized claims. No additional cost or live authority.
