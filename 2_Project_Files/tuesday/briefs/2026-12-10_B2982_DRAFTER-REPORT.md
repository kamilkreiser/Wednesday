STARTABLE: YES  the clone is as X428's HANDOVER describes (porcelain byte-equal to worktree_at_handover.txt, 41 owned paths, tools = S6, no process, no slot held), the read list is 151178 B under the 153600 B cap, and stamp_check exits 0 (25 of 25 claims measured)

# B2982 DRAFTER REPORT: resume kit B2982A for seat X430 (OXPd1 panel restyle, after X428)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2982A_SEAT-X430_oxpd1-panel-restyle-resume.md`, 14440 B, sha256 `83a01f27723cd6f8f11ce06c0f2095d77e38baf139ee0e72f38c2aaa84ce30b0` (at 16:32:53). Sidecar `.measured` beside it: 25 lines; `stamp_check.py <kit>` rc 0.
- The kit is the twin form (B2786): IN HAND, READ LIST, RULINGS CARRIED, CHANGED SINCE, REFUSE AT ONCE, R0-R2 then `K` Steps 3-9 by substitution, eight Stamp slots (S1-S7, plus S8 for the render port block) left as `____`, last line `READ-WHOLE-BY-TUESDAY: ____`.
- It is 14.4 KB, over the 6-10 KB target. The verbatim quotes the commission asks for (ANSWER-1 rulings 1-4, K S4, Part F, the three design rows, the moved-main rule) take about 3.5 KB. See Q3.
- Which kit B2979A copy I read: the `<tb>` copy, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2979A_SEAT-X428_oxpd1-panel-restyle-playbook.md`. The `<briefs>` copy has the same sha256, `686ffc6890e377040d2f715ed5023878d149dde3bf677eaaf4974bfe5e40b9c7` (shasum of both, 16:25:56).

## FACTS RE-MEASURED (instrument, clock from `date`)
- Lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2979a-x428`: `ls -la` 16:26:08. `keep/` is empty. `render/` holds the 5 tool files only (no BEFORE renders were made). `pdf/png` is empty.
- Clone: `rev-parse HEAD` gives `e0ef74f4561409b0c2bf44f4c43baf40ab57bb83`; the branch is `b2979a/x428-oxpd1-panel-playbook-restyle` (16:26:18).
- Porcelain: `git --no-optional-locks status --porcelain` prints 21 lines (18 ` M`, 3 `??`). `diff` against `scratch/worktree_at_handover.txt` gives rc 0 (16:26:18, again 16:31:13). Both sha256 are `1d11b5f9...7d11`.
- Changed-file digest (the pipeline as written in the kit): `5387618ce2f5f98b988407b9e31034ccfaf76fbf582917eb0a26d82e3187decc`, the same at 16:26:18, 16:28:48 and 16:31:13. The clone's porcelain was the same again at 16:32:46.
- `gate/owned_x428.txt`: 41 lines (`wc -l`, and 41 non-empty), sha256 `99423d1f...8496`. Sorted, it equals HANDOVER lines 17-57 (`diff` rc 0).
  - Porcelain paths not in the owned list: 0. Control: planted `src/Datasec.Suite.Panel/PanelStrings.cs` gives 1 (FIRED).
- ANSWER-1's 8 files are still unedited: `git diff --quiet` on the Common.Tests and UniversalPrint.Tests folders gives rc 0. Control: the same on `tests/Datasec.Suite.Panel.Tests` gives rc 1 (FIRED).
- Last build: `s3b-build.log` (mtime 16:20:39) shows `0 Warning(s)` and `0 Error(s)`. The newest worktree file mtime is 16:19:08 (`stat`), so that build covers the current worktree.
- Last runs:
  - s3b (Total/Failed): Panel.Tests 190/33, Common 77/16, Hub 105/4, Mailflow 51/5, OneDrive 69/3, SharePoint 73/6, Teams 48/7, UniversalPrint 88/9.
  - s3a-Server.Tests: 1262/3.
  - No s3b Server log exists.
- Tool sha256 (8 files): `gate/{clone,heavy,hosted3,words}.py` and `render/{render-Program.cs, render-RenderTool.csproj, render.sh, measure.html}` each equal `K` S6 (line 76), by shasum at 16:27.
- Locks and processes:
  - `heavy-slots` is `2\n` (`od -c`).
  - `wave1-heavy.lock.d` and `.2` are absent (`ls -d`, 16:27:42).
  - `pgrep -fl 'b2979a-x42[8]'` gives rc 1. Control: `tmu[x]` prints lines.
  - X428's 33 released locks are in `_quarantine/locks`.
- HANDOVER sha256 is `84e24dcc...464e`. STATUS sha256 is `7f34dc5f...3863`, and its last line is the HANDOVER line.
- Origin (ls-remote 16:26:31):
  - main is `e0ef74f4` (unmoved).
  - `b2958b/x417-...` is `f0bc8a3d110b4c95013efe9dcbe2fe59f93cf001`.
  - There is no `b2979a*` ref, no `b2982*` ref, and no `x430` ref. Control: `heads/b2960b*` is present (`1ddd66a4`).
- Open PRs: 0 (gh GET 16:26:53, under OXPd's GH_CONFIG_DIR).
- X417 against BASE: `compare e0ef74f4...f0bc8a3d` (GET 16:27:00) shows ahead 1 and 5 files, 0 of them in `owned_x428.txt`. Control: planted `PanelShell.cs` gives 1 (FIRED). X417's STATUS last line is `READY B2958B-X417: f0bc8a3d...`.
- Panes (`tmux list-panes -a`, titles only, 16:26:31): `%0` (Tuesday), `%2146` (X429 sign-in window title), `%2139` (X417 title), and unnamed `%1519 %1520 %2140 %2141 %2147 %2148`. `%2142` is gone.
- X429's kit `B2981A` line 39 says "no commit, push, history.md entry". It names no heavy slot: `grep -c -i 'heavy|owned'` gives 0, with control `forwarder` giving 10.
- dotnet `<project>/.tools/dotnet/dotnet --version` prints `10.0.404`. In `<briefs>`, `x430` matches 0 names; control `x428` matches 3.
- Ports 58430-58439:
  - `lsof -nP -iTCP:58430-58439 -sTCP:LISTEN` gives rc 1 (none listening).
  - A word-boundary scan of the 71 non-`.pre-` SEAT kits of 2026-12-09/10 for `5843[0-9]` gives 0. Control `\b443\b` hits.
- Model: row C2 is `fleet/specs/model-routing.md:92`. `models_latest.json` `levels.opus.model_id` is `claude-opus-5-5`. `<project>/CLAUDE.md:7` says newest Opus. The landing rule is SQUASH at `CLAUDE.md:82`.
- Cell count, by the indented pattern:
  - `PlaybookStyleTests.cs` has 4 `[Fact]`, 2 `[Theory]` and 6 `[InlineData`, which makes 10 cases.
  - `PanelFontCellTests.cs` has 2 `[Fact]`.
  - The column-1 count is 0.
  - PREDICTED Total 6222 = 6210 + 12, which matches HANDOVER line 61.
- Class full names: from the `namespace` lines, `Datasec.Suite.Panel.Tests.PlaybookStyleTests` (file line 7/14) and `Datasec.Suite.Server.Tests.PanelCells.PanelFontCellTests` (line 8/15).
- Every quote in RULINGS CARRIED was checked by `grep -c -F` on the cited line and printed 1:
  - ANSWER-1 lines 3, 5, 6, 7, 8.
  - `K` lines 4 (4 quotes), 20, 24, 45, 51, 52, 74, 77.
  - Control 'Main moved: merge' on line 51 gives 0.
- `git archive e0ef74f4` into the drafter's scratchpad gives rc 0. BASE PanelShell.cs from the archive equals `git show` (`3bab820a`); the worktree file differs (`430a9871`). This proves the kit's BEFORE-render source route.

## READ LIST (bytes by `wc -c` per range, 16:27)
| Row | What | Bytes |
|---|---|---|
| R1 | HANDOVER | 6341 |
| R2 | STATUS | 8223 |
| R3 | ANSWER-1 | 2520 |
| R4 | K whole | 30911 |
| R5 | `git diff` of the clone | 49373 |
| R6 | PanelFont.cs + PanelFontCellTests.cs | 1169 + 6399 = 7568 |
| R7 | X395K lines 34, 43-45, 47, 52-55 | 3277 |
| R8 | X366K line 26 | 1209 |
| R9 | base.sh + census_csp.txt + owned_x428.txt | 1308 + 4407 + 2167 = 7882 |
| R10 | heavy.py and hosted3.py, 1-40 each | 7268 |
| R11 | `<project>/CLAUDE.md` | 12166 |
| | Sum of the rows | 136738 |
| | Plus the kit | 14440 |
| | **Total** | **151178 B** (cap 153600) |

- ON DEMAND (not counted): PlaybookStyleTests.cs, 26679 B, ranged; playbook.css, 7486 B; render files, 5627 B. Capped at 30000 B before Step 5.
- `stamp_check`'s own read-list figure is 179577 B. It counts ranged files at full size and misses the R5 diff and census_csp.txt. It PASSES on its rule (a): the kit plus the files read whole come to 67846 B.

## CHAIN INPUTS (each made by an earlier step or present now)
| Step | Inputs |
|---|---|
| R0 | the kit; `<briefs>` (present) |
| R1 | `scratch/base.sh` (present); writes `base_x430.sh` and `gate/commit-message-x430.txt` |
| R2 | R1-R11 (present) |
| Step 3 census | STATUS line 13 red list (present), `owned_x428.txt` (present), ANSWER-1 (present) |
| Step 3 runs | `base_x430.sh` (R1) |
| Mutants | a green build from Step 3 |
| Step 4 chain | Step 3 green, `commit-message-x430.txt` (R1) |
| Step 5 renders | `render/` 5 tools (present), the BASE archive (made in Step 5 itself, before BEFORE renders) |
| Step 6 | `words.py` (present) |
| Step 7 | `hosted3.py` (present), Step 4's rules count |

## D-DECISIONS (the drafter's)
- D1: The seat gets a NEW STATUS and HANDOVER (`B2982A_X430_*`). X428's STATUS and HANDOVER are read only, as in the twin.
- D2: `base.sh` hardcodes `O='B2979A seat X428'`. The seat copies it to `base_x430.sh` and changes only the owner word. Heavy labels are new: `r3-`, `r4-`, `r5-`, `r7-`. The taken labels are base-, s2-, s3-, s3a- and s3b-.
- D3: To stay under the cap, PlaybookStyleTests.cs, playbook.css and the render files are ON DEMAND, and K is read whole.
- D4: X428 made no BEFORE renders, and the clone holds uncommitted work. The kit therefore renders BEFORE from `git archive e0ef74f4 | tar -x -C <lane>/render/base` and never from a checkout or stash in the clone.
- D5: X428 wrote no commit-message file, so R1 writes `commit-message-x430.txt`.
- D6: Stamp slot S8 (RENDER PORT BLOCK) was added, because `K` names no port for the 127.0.0.1 CSP serve.
- D7: The launch line uses `cockpit.sh add` with `BRIEF_SEAT_LEVEL=opus` inside the quotes (DRAFTER_RULES), plus `CLAUDE_CONFIG_DIR` (twin B2786).
- D8: The kit text carries no person's name and no card id. Design rows are cited as "the product owner's three design rows of 2026-12-10, `K` line 4". Underscore-aware scan for the name: 0. Control `_by_<name>_` fired 1.
- D9: The 247/204 class lines are carried by signature, both classes (DRAFTER_RULES OXPd line).

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q1 S8 port block: default 58430-58439 (free and unclaimed at drafting).
- Q2 MOVED-MAIN numbers if X417 lands first: default per the twin. The seat rebases and re-runs, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`, unless S2 names that sha and its numbers. X417's PREDICTED 6213/1213 is in `K` S2. If it lands, the seat's flags would be the moved main's hosted numbers + 12 / + 3.
- Q3 Kit size 14.4 KB against the 6-10 KB target: default accept, since the quotes were commissioned. Alternative: drop the ANSWER-1 quotes to line references only (R3 is read whole), which saves about 1.5 KB.
- Q4 S3 panes: default allow `%0` Tuesday, X417 (READY, may be closed), X429 (no repo, no slot) and unnamed panes. Any other `Datasec/OXPd2-*` pane is a REFUSE. I read tmux titles only and did not run `cockpit.sh status`.

## UNMEASURED
- Whether STATUS line 13's named reds are still the exact owned red set. No run was made: the drafter holds no lock. The kit marks the list RELAYED.
- The xUnit v3 `-class` selector syntax was not run. The kit requires the Total to be printed, and a Total of 0 is a STOP.
- No compile of anything; the kit says so. Mutant texts are `K`'s own.
- The render tool adaptation (X366K's method against the Panel project) has not been done by X428 (HANDOVER line 63).

## OUTSIDE-THE-FENCES DISCLOSURE
- Writes: only the kit, its `.measured` sidecar and this report under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Scratch files were written only to the session scratchpad (`/private/tmp/claude-501/s/776100334921/scratchpad/`), including `base.tar` from `git archive`.
- Under `!CODING`: read verbs only, every one with `--no-optional-locks`. They were status, rev-parse, ls-remote, diff, diff --quiet, show and archive (archive to stdout, redirected to the scratchpad).
- One command was refused by the no-cd hook: a `git stash list` was refused as a write verb, so it never ran. I re-ran without it.
- `gh` was GET only, under OXPd's `GH_CONFIG_DIR`: pulls, pulls/279, pulls/279/files and compare.
- Other reads:
  - `tmux list-panes` (read).
  - `lsof` (read).
  - `dotnet --version` (the project's own binary; it builds nothing).
  - `sed -n 1,40p` of `stamp_check.py` and `heavy.py`.
- Nothing else: no build, test, lock, mail, board, card, Jira, decision_queue, HTTP to any hosted host, az, ssh or docker. I did not read the scoreboard, the ledger, briefs_staged or the WEDNESDAY/FRIDAY trees.

DONE 16:33:45
