# RIOS R5 — supervised recovery and read-only evidence acquisition

State: REVIEW. Exact isolated Linux fixture successor, not production integration or charter milestone completion. No added spending, provider calls, installation, deployment, orders or native PC changes. Proposed independent reviewer QA-01/ATHENA; no reviewer dispatched.

## Reproduction
Parent: R4 PR #6 at d34c604cd9c3a3c77e82a8fb4c282cbc5d2befdf. R3 and R4 source reconstruction instructions are in the parent handoffs. R4 overlay SHA-256 865a4d6e36d506fd970e723375aa988e8ebfd1241128926f4cfe0724a714428d; original full R4 evidence SHA-256 1283a6bc1358d4364278be55905199a0efae6b39cade830527fb8888d49fdde7; both matched local exact inputs.

The four patch-part-00.b64 through patch-part-03.b64 files reconstruct the exact gzip-compressed unified source patch. All committed chunks were fetched back, compared to local Git identities, and the combined decoded Git blob matched e82a38e258c3cb01ede21dbc0374f23cd89aa7f2. Gzip SHA-256 0e688616cbe8209523fab5059331c15a3d9b2e2c4202cd6df6cb66a0bdf0ef12; decompressed patch SHA-256 e0b8f733d00cff1f7581d73fb84f8cc4a409b18766bb4d054c635a2874484986.

In an empty disposable directory with exact R4 source reconstructed, download these four files and run:

```python
import base64, gzip, hashlib
from pathlib import Path
raw = base64.b64decode(''.join(Path(f'patch-part-{i:02d}.b64').read_text().strip() for i in range(4)), validate=True)
assert hashlib.sha256(raw).hexdigest() == '0e688616cbe8209523fab5059331c15a3d9b2e2c4202cd6df6cb66a0bdf0ef12'
patch = gzip.decompress(raw)
assert hashlib.sha256(patch).hexdigest() == 'e0b8f733d00cff1f7581d73fb84f8cc4a409b18766bb4d054c635a2874484986'
Path('R5.patch').write_bytes(patch)
```

Then apply `patch -p1 --batch --forward < R5.patch` to the reconstructed fixture and run `python verify_r5.py`. Local patch replay against the exact full R4 archive reconstructed all 30 Python files with byte-identical SHA-256 digests. Actual tested environment Linux Python 3.13.5 with pidfd support. Fresh databases only; no live database migration.

## Results
- Baseline R4 rerun: 135/135. Initial R5 full suite 166/166. Final warning-capture suite 167/167, 26.871 seconds, zero failures, errors, skips or warnings. 32 new acceptance tests; 17 inherited Python files unchanged, 3 inherited implementation files intentionally changed, 4 inherited test files changed only for connection cleanup, 6 new Python files including verifier.
- Supervised cooperative recovery: pass inherited locked open file description into actual bounded child. Durable marker binds generation, campaign/job, inputs, clock and lock device/inode. Parent SIGKILL while a real sleeping child was alive: recovery denied while child held lock; after pidfd-targeted child termination explicit recovery succeeded, marked FAILED/INTERRUPTED_QUIESCENT, preserved charge, denied replay. Legacy/unmarked generations remain unresolved. Replacement-lock-inode defect observed RED then GREEN; replacement cannot certify quiescence. Initial test using /proc children failed because path unavailable; preserved and replaced with test-only actual Popen PID observation and pidfd.
- Read-only SQLite evidence acquisition: coherent transaction, query-only mode, exact semantic identity/indexed clocks, bounded selected dependency closure, local receipt check, lineage replay. Committed WAL rows visible, uncommitted deletions invisible. Uses exact inherited APEX contract/ancestry modules from Icarus commit efc30f7ee4972295f4323ad326b0e5d5351167f6 (blobs 5a50d43ed2ec4445776ba66b9498f48feb998b93 and f1e9711199ebb35ad05a022697f4e97a80edecb7). Store schema inspected at blob c6b0d87e0652e19628ab7bfbcb1292b1d9b2f6cf; container raw-source fetch failed DNS, so full store module was not executed; schema-compatible synthetic DB only.
- Strict campaign policy requires replayable captured snapshot and supervised protocol; denies legacy lineage-only/unsupervised execution before charging. Retained snapshot remains replayable after source deletion. Rehashed inconsistent clock denied. Bounded synthetic computation total 2, n=2, mean 1, threshold 1, REJECTED, above rival 0.
- Connection leak gate: seven warnings reproduced from 48 inherited tests; all seven closed; focused 48-test warning-capture rerun zero warnings. Final suite zero warnings.

## Limitations
Cooperative single-host Linux protocol, not distributed locking, native Windows or adversarial filesystem/DB security. Stable lock identity required; inode reuse, malicious whole-DB rewrite, unrelated processes and direct R3 bypass outside guarantee. Parent death removes parent's wall timer; fixed worker OS CPU/address-space limits remain; lock waits for exit; no automatic kill or retry. Test-only synthetic data, not authenticated real evidence or verified provider quotes. Snapshot structural replay is not caller authentication; legacy local-clock fallback may be indistinguishable if timestamps coincide. SQLite read-only logical access can still use/create WAL sidecar files. Reservation bounds not actual metered usage. No production integration or full engine CI, no independent personnel review. Next: qualify actual APEX store checkout; explicit migration; independently authenticated source registry; Windows supervisor and distributed fencing, separately scoped. Full local evidence archive SHA-256 25b96f5042ceea66a1a1512a9279085a7d5300d8fa44e5ace9f3b9f1e1e55b6d, owner delivery only.
