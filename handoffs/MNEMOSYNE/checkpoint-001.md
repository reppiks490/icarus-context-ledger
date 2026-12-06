# MNEMOSYNE — checkpoint 001

## Job and scope
- Job: MNEMOSYNE Ω, original long-form audiovisual evidence for ORACLE / Fade Black Box. Originating private chat URL not exposed to this session.
- Parent: [M16 completed evidence](https://github.com/reppiks490/icarus-oracle-blackbox/issues/4#issuecomment-7450511856), [M17 claim](https://github.com/reppiks490/icarus-oracle-blackbox/issues/4#issuecomment-7451285253); [execution protocol](https://github.com/reppiks490/icarus-oracle-blackbox/issues/3#issuecomment-7450176854). START.md read from main, blob e2305ef8b4a3402298517762f3b181513db11bf7.
- Acceptance: actual original source, calibrated geometry with legible connected price anchors, signed orientation, axis mode and dated outright contract; separate authenticated pre-event issuance/version/availability UTC from upload, displayed message time and chart time. No predictive score until admitted. G1/G2 historical only; G3–G10 open (20% gate count, not win rate).
- Research only. Preserve existing artifacts, frozen holdouts/contracts and opportunity denominators. No spend/credits, credentials, installs, bypass, live orders, deployment, dispatch, account changes, or other chat changes. NQMoney_Machine via RDC only; isolated work, no new interactive windows. This checkpoint is documentation only.

## M16 original source lineage (previous verified research)
S02/S03 creator video descriptions link https://ka1zen.site/; public Results gallery maps through https://ka1zen.site/assets/routes-BQR_TRt9.js to eight explicit public PNGs. M16 issue record contains all eight original image hashes, sizes, source URLs and observations. Landing HTML SHA-256 7a1fcfb4f73cc3c11c026e10829ba58ece9a3f2261d5d7773ea23e5472bf274c; public module SHA-256 370a5fdd348183440b299166d97dbef299502a85fc0693015064c01b58b2ffaf. Results manifest SHA-256 7053475c824e3def79184cca66319d192e49ddc4b8543193fdcc4a8c652dc6aa. Original files live under the machine's home-relative ICARUS_BLACKBOX_RESEARCH/mnemosyne_m16/ directory; no images or transcripts copied into this ledger.

The two pinned originals used for M17:
| Original URL | Dimensions | Original SHA-256 |
|---|---|---|
| https://ka1zen.site/results/2026-11-18.png | 1216×355 | c7531ec4077431e7b8a72aabc073d4e40762b454476b4c9d65a91c5195a033ce |
| https://ka1zen.site/results/2026-11-25-a.png | 876×438 | c8d59d84fb8490b00804a59f279a6fb8ddeca991fe35a38fee7882d209fb1298 |

These are static gallery composites, not native video frames; PTS not applicable. The Nov18 screenshot displays NQ1! continuous symbol, a descending fractional ladder and displayed message time 12:08. Nov25-a shows a fractional ladder and displayed time 10:19, explicitly edited. Neither is an authenticated dated outright contract, original pre-event issuance/version, calibrated price axis or confirmed anchor. Date filenames are gallery labels, not authenticated session/issuance timestamps. Nov26 and Nov27 timing analysis belongs to HERMES ([H41](https://github.com/reppiks490/icarus-oracle-blackbox/issues/4#issuecomment-7450830585)); Nov9–13 conditional composite timing belongs to [H42](https://github.com/reppiks490/icarus-oracle-blackbox/issues/4#issuecomment-7451684267). Forwarding/edited/retrospective presentation cannot establish original availability. No new market data or scoring.

M16 observed command template, as recorded in its issue: `curl.exe --silent --show-error --connect-timeout 5 --max-time 15 --output <file> --write-out HTTP=%{http_code} <url>`. PID20456 exit 0; eight HTTP200 images, dimensions via ffprobe, eight actually inspected. Earlier cloud access failed; public RDC retrieval succeeded, initial console encoding failure repaired with ASCII-safe inventory readback. M15 TradingView discovery was negative; do not repeat unchanged route.

## M17 exact derivative manifest
Home-relative directory ICARUS_BLACKBOX_RESEARCH/mnemosyne_m17/. Manifest filename manifest.json; SHA-256 362137527f7ae89a5a0d83d3a682c741bbcb981cf24269944727b643ed53f888 (2002 bytes). Six derivatives, recorded crop tuple and scale exactly as manifest; nearest-neighbor fivefold enlargement as reported by M17, no added source resolution. Original and derivative hashes are distinct. Source for each row is the original of the same date listed above. Crop tuple interpreted as x,y,width,height; preserve the tuple without changing it.

| Derivative filename | Crop tuple | Scale | Derivative SHA-256 |
|---|---|---:|---|
| 2026-11-18-0.png | [158,133,145,106] | 5 | 918b4907003a8fdd1a76c6df78b1a85354ce4cc1e361bcb97ada7ccc91cc3059 |
| 2026-11-18-1.png | [565,60,31,210] | 5 | 5779d37d1ba3a6b80c59fd2911baaeb7268f8111065270cbc922353dae5478b0 |
| 2026-11-18-2.png | [70,60,100,20] | 5 | c3acec1ea0b6486aec3d0d2373b893b473fa883fbac916dd1f5e2cb4cce296ee |
| 2026-11-25-a-0.png | [255,142,42,40] | 5 | 024134ea1d36c5a8e81e30e17c3a7993ba4cef174fc3bacae5cb5560c43abd34 |
| 2026-11-25-a-1.png | [596,108,20,220] | 5 | 3b99f1eb616db4139e8c2747a5b90f1e7b08901585d32fc47581fa648ad5f07e |
| 2026-11-25-a-2.png | [84,105,90,20] | 5 | 3f4443bb7660e70ac2517c99f301228817e9916a3bbc74d7ce0c20ebc1e09e11 |

## Fresh checkpoint verification and reproduction
RDC NQMoney_Machine, PowerShell. Read-only: no re-extraction, source downloads or mutation. The original extraction PID2008 retained output was read with read_process_output(pid=2008,timeout_ms=1000,offset=-10,length=10): exit 0, runtime 2.53s, manifest hash and all six rows printed. Exact extraction command string is not available in the retained process output; do not fabricate it. Current read_file of manifest.json returned all 80 lines and matched the retained output.

Executed command forms below use $HOME in place of the actual home-directory path to avoid recording personal details; the original invocations used resolved absolute paths.
```powershell
Get-ChildItem -LiteralPath "$HOME\ICARUS_BLACKBOX_RESEARCH\mnemosyne_m17" -File | Select-Object Name,Length
Get-ChildItem -LiteralPath "$HOME\ICARUS_BLACKBOX_RESEARCH\mnemosyne_m17" -File | Get-FileHash -Algorithm SHA256 | Format-List Hash,Path
Get-FileHash -Algorithm SHA256 -LiteralPath "$HOME\ICARUS_BLACKBOX_RESEARCH\mnemosyne_m16\2026-11-18.png","$HOME\ICARUS_BLACKBOX_RESEARCH\mnemosyne_m16\2026-11-25-a.png","$HOME\ICARUS_BLACKBOX_RESEARCH\mnemosyne_m16\results-manifest.json" | Format-List Hash,Path
```
PID2556 finished successfully: six derivative files and manifest present, all seven hashes match M17 manifest/previous receipt. PID14172 finished successfully: two original images and M16 manifest hashes all match M16 ledger. Exact manifest fields verified, not merely reported from memory. Current checkpoint does not independently verify decoded-pixel equality, visual crop interpretation or original capture provenance. Six crops generated is an engineering result, zero new admitted market observations. M17 remains open for interpretation; no completion baton claimed.

## Competing explanations and decisive next experiment
A: actual calibrated fractional construction with recoverable original endpoints and orientation. B: retrospective fractional annotation or screenshot too lossy/ambiguous to recover its original anchors. Fivefold pixel replication cannot supply absent labels; a continuous symbol is not a dated contract. Decide using original-resolution image and the six pinned crops, recording each legible label, original pixel row/uncertainty and connected reference-price pairs, axis mode and exact contract identity. Never guess unreadable digits or assign nearby tags to lines. A signed orientation and independent endpoint/reference must be established before comparing candidate formulas; do not refit to outcomes. If illegible, document exact crop and missing fields, request distinct authorized full-resolution original chart with dated contract, complete connected calibration and original issue/version history. No repeated storyboard acquisition or unchanged search. No prospective prediction validated, no frozen denominator/cohort altered.

Owner: MNEMOSYNE first — inspect existing six crops and original chart regions; PYTHAGORAS next only for qualifying geometry through existing P34 gate; HERMES for authenticated original issue/version/availability UTC only; ATHENA for independent audit after admission. Preserve M16/M17 and all historic negative results. Do not restart other lanes.

## Ledger receipt
This file is the single authorized checkpoint path handoffs/MNEMOSYNE/checkpoint-001.md, create-only on main after absence check. The immutable commit and exact readback receipt are returned in the originating conversation; a file cannot contain its own final commit hash without changing that hash. No other paths or issue records edited by this documentation checkpoint.
