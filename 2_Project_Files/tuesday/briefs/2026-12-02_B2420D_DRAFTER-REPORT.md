STARTABLE: YES

# B2420D drafter report: lane D, seat R377 (NexusAI records, ONE new RD ticket for the flaky Build cells)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2420D_SEAT-R377_nexusai-flaky-build-cells-ticket.md` (+ `.measured`, `stamp_check.py` rc 0, 50 claims, 50 measured). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2420D/`. Clocks from `date`: first 06:43:37, last before writing this report 06:53:55 AEDT.

## BLUF
- **The board search found no ticket for these cells: the kit CREATES one** (Bug, labels `operations` + `records-pass-1202`, marker `DSFIRSTRED-285-02DEC`, priority by slot, default Low). Exactly one Jira write; no comment, move, link, records file, history or git write.
- The commission's facts hold at the current main (`768b7c1c`, unchanged; open PR 286 only, records): attempt 1 (job 142822712602) `3 failed, 6873 passed, 6876 total`, cells rd798 LIVE (line 393) and S-163 (703), rd523 E2 (633); attempt 2 (job 142860699666) `VERDICT: PASS — 6876/6876 tests passed across 442 suites`.
- **New evidence the ticket carries (drafter's, MEASURED):** (a) both rd798 cells failed on the same window: q163's output held 6 auto-created feedback item lines where 2 are wanted, five of them the queries `biggest print jobs`, `executive summary`, `carbon footprint`, `how do i export`, `what can this tool do`, which are exactly five of the eight `BOOT_WARMUP_QUERIES` (`backend/server.js` 22800 to 22804), and the first test message's line was absent; the rd798 file waits for no warm-up marker (0 `warm`), while rd523 does (line 427). Reading (not measured): the warm-up's items fill the `minCount` wait (line 112) early. (b) rd523 E2 read `error false`, `storedReached false`; in the same suite the harness printed one RD-591 refusal of a connection to port 28365 attributed to pid 1913, the runner's own `Runner.Listener` (a1 line 3323); attempt 2 holds 0. Which stand-in owned the port: UNMEASURED.
- Every ticket sentence about code or a run has its proof line in THE EVIDENCE table (file:line at `768b7c1c` or a stripped-log line number), each printed by `awk NR==n` in `evidence.out`.

## ALREADY FIXED
None (no code item in this lane).

## Facts re-measured (instruments)
- `gh api -X GET` under the NexusAI `GH_CONFIG_DIR` (`gh auth status`: logged in): run 46697835748 completed/success/attempt 2; `attempts/1/jobs`, `attempts/2/jobs`; both job logs (`--allow-escape-sequences`; the first try without it rc 1), attempt-1 log `cmp`-equal to R374's saved copy. Raw files at `768b7c1c` (blobs rd798 `e2cae505`, rd523 `27419fef`, server `54a6f7d0`, helper `27c88c3b`). `pulls/285/files` 8 paths, 0 rd798/rd523 (control `dataErasure` 1).
- Census frame: `build.yml` runs `created=2026-11-18..2026-12-01`, 141 (two pages): 138 success, 2 failure (rd1037 and rd711 FAIL lines in their logs), 1 in progress (46720572403, B2411's records branch); `run_attempt > 1`: 1 (this run).
- Board: 20 JQL rows by `search.py` (the sweep's `jq.py`, `.env` in-process), all `project = RD AND ( ... )`; controls 1, 1, 0 fired; RD-99999999 GET 404, RD-1071 200. Candidates read whole: RD-1042, 595, 598, 654, 655, 731, 426, 366, 285, 154, 1001, 738, 980, 976, 591, 1033, 510 (none holds the shape; RD-595 is the nearest: same E2 stand-ins, but "NO PRESENT BREAK EXPECTED" on CI).
- Scanner: the project's `.tools/b2131/scan1947.py` (prefix `3707dc37c4795fbf`), copied: 6 texts 0 hits; 6 controls each 1. Bracket hashes re-computed from the kit text: 6 of 6 equal.
- Panes (06:47:31): N209, N210 (NexusAI build, not R), X177 (OXPd); no R pane. Seat id R377: 0 files before the kit.

## Chain inputs (each produced earlier or at BASE)
| step | inputs | from |
|---|---|---|
| 0 | kit, scanner file | BASE |
| 1 | run, jobs, logs, raw files, census | GitHub at BASE |
| 2 | JQL rows | kit BLUF (3) |
| 3 | texts, scanner copy | Step 0 |
| 4 | payload | Step 3 |
| 5 | created key | Step 4 |

## D-decisions (drafter's)
- D1 Create, not comment: no hit holds the shape. D2 Labels `operations` (as RD-1033/426/366/285/154, the board's flaky-test tickets) + `records-pass-<MMDD>`; no `qa-gate-finding` (not a review finding). D3 No link (the commission allows exactly one create); related keys are named in the text. D4 The cause is stated as a proposal and "Not measured", never as a finding. D5 The first rd798 cell is named by its line and title words, never by its first word (scanner substring `live`).

## Q-questions for Tuesday (each with a default)
- Q-1 Model: Sonnet (row C7, line 97). Default: Sonnet.
- Q-2 Priority: Low or Medium? Default Low (main went green on a re-run; no product line).
- Q-3 Link to RD-591/RD-595 later? Default: no link in this pass (commission: one create only).
- Q-4 Run 46720572403 was in progress: if it fails on another file, N-P4's counts change and the seat stops. Default: launch after it concludes, or accept the stop.

## UNMEASURED
The cause of any failure; a reproduction; which stand-in owned port 28365; whether warm-up queries reach `autoCreateAIFeedback` on that runner (the server child's own log is not in the job log); the runner's load.

## Outside-the-fences disclosure
None crossed. GET only; no Jira or GitHub write; no `cd`; no delete; no recursive search under a project folder; `4_Credentials/.env` read only in-process by `jq.py` (no value printed), `.gh-config` as `GH_CONFIG_DIR`; read R374's saved files under `NexusAI/.tools/b2411/raw/` (`buildlog_285_merge.attempt1.txt` for `cmp`, `payload_create_F1.json` fields) and its STATUS (read-only). Wrote only the kit, its sidecar, this report and scratch files.
