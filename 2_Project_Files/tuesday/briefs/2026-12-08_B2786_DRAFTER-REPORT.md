STARTABLE: YES - X341 continues in X340's lane, clone and branch, which are present and match the HANDOVER (porcelain 2 lines, two cell sha256, 14-file draft digest, gate 7 of 7 = S6, no process, no slot held). The read list is 116500 B (with the kit about 128 KB, under 150 KB). stamp_check rc 0 (16 of 16). 1 Q.

# B2786 drafter report (resume kit for seat X341, commission B2786, Tuesday s478)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2786_SEAT-X341_oxpd2-p3-resume.md` (11573 B, 73 lines, unstamped; 8 slot lines: S1 to S7 and the last line). Sidecar `<kit>.measured` (2214 B). Read-list program (scratch, not kept): `/private/tmp/claude-501/s/645270115606/scratchpad/readlist2786.py`. The first `date` printed `Tue  8 Dec 2026 03:50:58 AEDT` and the last printed 03:55:51.

## BLUF
- The kit is a standalone resume of kit B2785 at Step 3, in the same lane `<project>/.tools/b2785-x340`. That keeps the Step 2 red run and the drafts. The kit leads with the HANDOVER as its recipe. Steps 3 to 9 of B2785 apply with four substitutions: STATUS, last-line forms, HANDOVER name, and the owner word plus new heavy label prefixes.
- **Read list** (MEASURED with `wc -c` per range, summed by program): **116500 B**. The HANDOVER (2517 B) and the drafts are read whole. The 3 NEW drafts are 34826 B. The 7 CHANGED drafts are read as `diff -U3` against BASE, 26515 B in all; reading them whole would be 108 KB. Everything else is read by range. On-demand reading is capped at 30000 B before Step 4.
- **Kit size: 11573 B.** That is about 1.5 KB over the commission's 6 to 10 KB guide. The Stamp section and the launch line take about 1.6 KB. Tuesday may trim the REFUSE paragraph if the size matters.

## Facts re-measured (instrument; control)
- main `892c977a0e3e...` (`gh api -X GET commits/main`, 03:51:41). Open PRs: 0. `matching-refs/heads/b2785`: 0 (control `heads/b27`: 25; it was 24 at B2785's Step 0, and the extra ref is X339's `b2780/x339-enrol-panel-key`). `heads/b2786`: 0.
- Clone (git read verbs, `--no-optional-locks`):
  - branch `b2785/x340-scan-options-draft`; HEAD and origin/main `892c977a`.
  - porcelain is 2 lines (` M OptionPageTests.cs`, `?? ScanOptionRoutesCellTests.cs`); `diff --stat` reads 145 insertions.
  - sha256: OptionPageTests `ae8ebe7e...`, ScanOptionRoutesCellTests `2fbc07bb...`.
- Drafts (14 files): digest `6c6315ce...`. Each file was compared with its blob at BASE and with the clone's copy:
  - NEW: ScanOptionRoutes, PanelJobDraft, PanelDeviceOptions.
  - CHANGED: CommonPaths, ScanOptionsPage, OptionLayout, OptionStrings, OptionViews, PanelRoutes, ServerHost.
  - Equal to BASE: PanelSessions.cs, Options/README.md, OptionPageTests.cs.
  - Equal to the clone: ScanOptionRoutesCellTests.cs.
  - This matches the HANDOVER's line 10.
- Gate: 7 of 7 sha256 equal to B2785 S6.
- Absent: `keep`, `keep-compile`, `out`, `mutants_x341.json`.
- The 8 lock folders are all in `_quarantine/locks`. No `wave1-heavy.lock.d*` folder exists (ls of `.tools`).
- `heavy-slots` holds `2\n` (od -c). dotnet prints 10.0.404.
- `pgrep -fl 'b2785-x34[0]'` printed nothing, rc 1. Control: `tmu[x]` fired.
- Panes (03:52:22): `tuesday` and `Datasec/OXPd2-X339`. No X340 or X341 pane is live.
- Briefs: `b2786|x341` count 0; `x340` count 3.
- HANDOVER sha256 `2d1469ea...`. X340 STATUS last line `HANDOVER B2785-X340: next 3 | done 0,1,2`. Logs agree with STATUS: s2-tserver `Total: 1044 ... Failed: 46`, s2-tpc `Total: 77 ... Failed: 5`, b-tserver 998, b-tpc 72.
- Partition: X339's pushed branch (compare BASE...branch, 9 files) against owned_x340 (14) overlaps 0. Control: planting `PanelRoutes.cs` gives 1, FIRED.
- Reset path: OptionPageTests `Rst` = `/panel/onedrive/scan-reset` is a test view input. The draft routes use `/panel/<app>/scan-options/reset`, and the SQ cells use `Reset(options)` = options + `/reset` (cells file line 620). These are consistent, and the kit tells the seat to leave them as they are.
- Kit scans: 0 non-ASCII bytes. Person-name hits: 0 (underscore-aware; control `_by_Kam_` fired). No card id in the kit.

## D-decisions
- D1: X341 continues in X340's folder. There is nothing to lose there, and the lane is clean and verifiable by hash.
- D2: The 7 changed drafts are read as diffs against BASE, not whole. This saves about 81 KB.
- D3: MOVED-MAIN: if main moves and there is no overlap with the owned paths, the seat commits, rebases and re-runs the chain, then STOPS for the hosted numbers, unless S2 already gives them. B2785 has no explicit moved-main section to quote.
- D4: `--total` 5701 = 5650 (RELAYED, B2785 line 40) + 46 + 5 (DERIVED).

## Chain inputs
| Step | Inputs | Produced by / present at |
|---|---|---|
| R0 | the Stamp; lane, clone, drafts, gate, HANDOVER | Tuesday; seat X340 Steps 0-2 (MEASURED present) |
| R1 | origin; X340 STATUS | GitHub; X340 |
| R2 | the read list | clone at BASE + cells; `<draft>`; gate |
| 3-9 | as kit B2785 (lines 36-42); mutant rows written after Step 3 | R2 and Step 3 |

No step needs a file that a later step makes.

## Q for Tuesday
- **Q1 (MOVED-MAIN numbers):** if X339 lands before X341 pushes, where do `--total`, `--rules` and the guard counts come from? **Default:** the seat stops and asks after re-running the chain. If X339 has landed by stamp time, Tuesday writes the new sha and its numbers in S2.

## UNMEASURED
- The drafts have not been compiled, and P4/P5 are X340's predictions.
- The production reader has no device-stub cell (X340's FOR TUESDAY).

## Outside-the-fences disclosure
- No write outside these three files.
- Git read verbs only. One `git stash list` was refused by the hook before it ran.
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- One `pgrep -fl 'tmu[x]'` printed another seat's environment line, which carries a token. It is not copied into any file.
- No build, test, lock, mail, board, card or Jira action.
