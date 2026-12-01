STARTABLE: YES

# B2402 drafter report (read-only drafter, Opus, for Tuesday s356); drafted 2026-12-02 00:00 to 00:22 AEDT (clocks by `date`)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2402_SEAT-X170_oxpd2-oxpd1-timing-and-session-cells.md` (seat X170), sidecar `....md.measured` (`stamp_check.py` rc 0: 119 claims measured, 0 not). Seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2402/seat-tools/` (Tuesday places `heavy.py` there at S8, as for X169).

## BLUF
- **Cause (DERIVED from the source at e83e3bdd; matches every relayed symptom):** N08, S08, W05 give the client a 1 s WALL time-out, N14 and S11 cancel 1 s after the call starts; the stub records a request only after reading its body (`StubDevice.cs:282`, `:313`). Under load the 1 s passes before the stub reads, so `Assert.Single(stub.Seen)` (or W05's agent list) is empty. V04 passes `--timeout-seconds 1` to all four rows.
- **The client takes no clock, so a product seam is needed (the commission's "smallest seam" branch):** `Oxpd1ClientOptions.Clock` (`internal TimeProvider`, default System) plus ONE changed statement in `Oxpd1Client.SendAsync` (7 added and 2 removed lines across the two files; no public member). The three time-out cells drive a `ManualClock` only after the stub holds the request; the two cancellation cells cancel only after it; the stub's two waits end on `c.RequestAborted`. V04 (one Lab file, added to the owned list by name) uses the file's own 10 s bound: **sized, not deterministic** (its client is built in `src/Datasec.Suite.Lab`, outside the lane).
- **Review of PR 109:** F1 7 ZS05 rows + 7 mutants; F2 ZS06 judges the send before the type, 2 mutant rows; F3 new ZS09 + 2 mutants; F4, F5 left as documented (the review asks for nothing).
- **Proof:** 16 frozen rows (`t204_proof.py`): old timing forms red and new forms green under the SAME planted 3 s stub delay (client tests and Lab), the seam's own mutant, 11 session mutants. Ran on a rig with a stub runner: `PROOF: 16 of 16 MATCH, 16 of 16 undone equal`; controls fired (2 of 16 with an all-pass stub; 0 of 1 with `Total: 0`; a repeated apply refused).

## Facts re-measured (instrument; control)
- main `e83e3bdd4432...` (`gh api -X GET commits/main`, 23:57:45); open PRs 0; `matching-refs/heads/b2402` 0 (control `b2388` 4).
- 8 BASE blob ids: contents API `.sha` equal `git hash-object` arithmetic over the tarball, 8 of 8; `ManualClock.cs` contents API 404 (absent).
- Partition (`d2402/partition.py` over the recursive tree, truncated False, 969 blobs): overlap with X171 0, X172 0 (PR 108's 9 files, `pulls/108/files`), lock/csproj 0; each control planted counts 1.
- BASE hosted (RELAYED, `s355/main_e83e3bdd/hosted3.out`): total 3910 both legs, succeeded 3906/3889, guards 40/41, rules 969, unit/floor 121. Head PREDICTED 3918, 3914/3897, rules 970.
- `Oxpd1Session.cs` sha256 at BASE `e4053a82...` equals the review's pre-mutant sha256 (RELAYED): the file is unchanged since PR 109.
- `t204_lane.py --self` `SELF: 9 of 9 equal`; rig apply/check `CHECK t204: PASS (9 files)`; controls `FAIL 9`, `REFUSED 10`. `words.py` clean over added lines and the message; B/X-number scan 0, control 2. Added lines: `Thread.Sleep` 0, `CancelAfter` 0, `Task.Delay(` 4 (all on abort or the bounded poll).
- dotnet `10.0.404` at `<project>/.tools/dotnet`; load 3.41 at 00:13; heavy-slots `2\n`.

## D-decisions (the kit's D1 to D7; each a Q)
D1 internal `Clock` seam; D2 stub waits end on abort (60 s holds); D3 V04 sized at 10 s; D4 7 F1 rows; D5 S08 in, K11 out; D6 frozen whole files; D7 proof rows never committed.

## Q-questions for Tuesday (default first)
- Q1 seam: internal option (default) / public ctor parameter / no product change.
- Q2 stub waits on abort: yes (default) / keep 3-4 s.
- Q3 V04: sized 10 s plus forced red plus 5 STRESS runs (default) / leave out / a Lab clock lane.
- Q4 F1: 7 rows (default) / the review's 3.
- Q5 S08 in, K11 out (default).
- Q6 gate: ONE G2 per the commission (default) / G1 because two product files change (`model-routing.md:109` says "tests-only").
- Q7 window: READY Step 0 + 270, push by + 240 (about 62 heavy jobs; the proof alone is 32). Tuesday may shorten by dropping STRESS.
- Q8 reds: ANSWER-1's class RECORDED at BASE only; at the head any red of the lane's cells is a STOP.

## Chain inputs (each produced earlier or present at BASE)
Step 0 kit+stamp (Tuesday) | 1 `<src>` tools, files, message (drafter), heavy.py (Tuesday S8), origin (GitHub) | 2 BASE files (Step 1 clone), VERDICT, ANSWER-1, BACKLOG (present) | 3 clone built (1), lane tool (1) | 4 green tree (3), proof tool (1), BASE blobs read from the clone | 4b undone tree (4) | 5 tree (4b) | 6 staged tree (5), words.py, message (1) | 7 commit (6), hosted3.py (1).

## UNMEASURED / NOT RUN
- **No build or test ran** (no lock was mine). That the 9 files compile under `TreatWarningsAsErrors` and xunit's analysers is the drafter's reading only; a compiler line is the seat's STOP.
- Five `-method` options acting as an OR (Step 1 proves `Total: 12`); the exact xunit texts `Assert.Empty() Failure` and the `TaskCanceledException` line for the new ZS06 order (PREDICTED; regexes kept loose).
- That Kestrel fires `RequestAborted` when the client gives up (if not, a clock cell is slower, not wrong; Step 3 records any clock cell above 15 s).
- `new CancellationTokenSource(TimeSpan, TimeProvider)` using the provider's timer: row `mClockIgnored` and the green cells prove it.

## Outside-the-fences disclosure
- Read-only toward the project: `gh api -X GET` (commits, pulls, contents, trees, matching-refs, a tarball of e83e3bdd extracted to my scratch WITHOUT `Source_Documents`, `certificates`, `*.key`, `*.pem`); read `<project>/CLAUDE.md`, `BACKLOG.md`, two landed STATUS files and one lane log under `.tools/b2388-x162`, and `.tools/b2388-x165/gate` and its `logs/mutants.out`. Nothing written in the project.
- In my scratch `fleet/state/s356/d2402/` only: a rig git repository (`git init`/`commit` with `-c user.name=rig -c user.email=rig@rig.invalid`, a scratch repo that is not a project repo and has no remote), keep folders, a fake lane with a STUB `heavy.py`, generator and filler scripts. No dotnet, no heavy job, no Jira, no Azure, no mail, no board.
- Read two sibling commissions (B2403, B2404) to state the partition; the census of X170 matched kit X172's file (a sibling naming this seat), read by an inclusion filter only.
