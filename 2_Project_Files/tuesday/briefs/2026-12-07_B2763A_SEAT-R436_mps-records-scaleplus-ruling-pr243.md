From Tuesday (Datasec coordinator seat), Datasec / MPS Commercial Calculator, commission B2763, kit A. **Your STATUS file is the channel and the wrap** (no mail, no board). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Anything the product owner must do is a line `NEEDS KAM: <one sentence>`. Every file and folder of yours carries `R436`, `r436` or `b2763a`.

Marks: **MEASURED** (scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s469/d2763/`), **RELAYED**, **DERIVED**, **UNMEASURED**, **NEVER RUN** = the git write steps (the build ran on COPIES of the three files in a scratch repo). Drafted 2026-12-07 from 20:39 AEDT by a read-only drafter; GitHub GET only; no Jira, no git write in the project.

# BRIEF B2763A | SEAT-R436 (records), MPS: the product owner's ruling on the API value ScalePlus, the landing of MPS #243 (MPSCALC-442 refusal half) and its review's findings

**Outcome.** ONE commit in the MPS ROOT records repo (no remote) on branch `records/b2763a`, landed `merge --ff-only`, adding: `1_Project_Definition/CLARIFICATIONS.md` two entries, C-<CA> (the ruling, quoted) and C-<CB> (the landing of MPS #243 with its review); `BACKLOG.md` (project ROOT) ONE row `[B2763A-OWED-1]` (the review's three Low findings); `5_Project_History/history.md` one entry after line 2. `<CA>` is the next free C number read by the tool (C-220 at drafting; C-219 the last heading, MEASURED), `<CB>` = `<CA>`+1. **MPSCALC-442 stays open** (the names half is not built; the Done rule C-79 needs every clause). **NO JIRA, NO CODE BYTE, NO PUSH, no GitHub write, no host, no `JIRA.md`.**

## PLACES
- `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator`; `<B>` = `<P>/1_Project_Definition/Briefs`; `<lane>` = `<P>/.tools/b2763a-r436` (absent at drafting, MEASURED). STATUS `<B>/2026-12-07_B2763A_R436_STATUS.md`.
- Root repo at drafting (MEASURED 20:41): HEAD = main = `621c8f4387fb1859f73f268403389c45b872af53`; `status --porcelain --untracked-files=no` prints nothing; no `.git/index.lock`, no `.tools/.git-lock`; no `records/b2763a`; configured email the Datasec one (never quote it).
- Sources (RELAYED into the frozen texts): the ruling (frozen by the coordinator; you read no decision record); MPS #243 by `gh api -X GET repos/datasecau/MPS-Commercial-Calculator/pulls/243`; the review's verdict, sha256 `bb0d90d4f9932dcbc1fae219b6128ccfb90d475a88b633b5176a8f485567f7d4` at `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2757_verify/VERDICT-M191.md` (read lines 1-8 and 88-103 only).

## THE TOOL AND THE TEXTS (`<d>`)
| File | sha256 | Proof (MEASURED) |
|---|---|---|
| `b2763a.py` | `51cf0d099ecf3bc7795dd0777c11516c4a75fc3ca5f96cff848382896aa48dc2` | `selftest` last line `SELFTEST: 12 of 12 PASS` (TMPDIR `<d>tmp`; its `STOP:` lines are planted cases) |
| `texts_b2763a.txt` | `1255e5b5951040f7fd0c9a2cd911974288bbba6a2c69ea85826d8a36ba2b7249` | 28 labelled lines, 0 bytes above 126; the commit message is label MSG |
| scanner | `d21a053d40faa9c0e94c8ab7fc51bc1ad0094b38a75082d2d5e9abeca94e2514` | the project's `<P>/.tools/b2529a/scan.py`, copied by `cat`; `ALL CONTROLS FIRE` |

The texts are FROZEN. The tool fills only `{CA}`, `{CB}` and `{HHMM}`, scans every added line with the scanner copy plus a wrapper (quote, URL, pipe, path, card id, unfilled slot, non-ASCII, owner's mouth; the closing line exempt), refuses prior work (`MPS #243`, `7d2b54da`, `B2763A`, `ScalePlus`, the row tag: 0 each in all three files, control `MPSCALC-442` fires in each) and builds the three files as probes. **Dry run on copies of the three files (MEASURED 20:45):** `PROBE CLAR +19`, `PROBE BACK +6`, `PROBE HIST +5`, `BUILD OK: C-220 and C-221, BACKLOG [B2763A-OWED-1], history 1 entry at ~2045, scan 0 hits`; then `git diff --numstat` read 19, 6 and 6 lines added (history: the entry and one blank), 0 removed.

## THE WORK
Quote every path (`!`). No `cd`. `python3 -I -B` for every Python call. Output of each step into `<lane>/logs/<step>.log`.
0. **Step 0.** `date`; REFUSE AT ONCE; STATUS first line `RECORDS B2763A: PENDING` within 5 minutes; `cp -n` this kit to `<B>/2026-12-07_B2763A_R436_BRIEF.md`, `cmp`. After each step append `WORKING: <step> <clock from date in the same command>`.
1. **Lane and tool.** `umask 077`; make `<lane>` with `logs work tmp _quarantine`; `cp -n` tool, texts and `<P>/.tools/b2529a/scan.py` into `<lane>`; three sha256 equal to the table; `TMPDIR='<lane>/tmp' ... selftest '<lane>/scan.py' '<lane>/texts_b2763a.txt'`, last line `SELFTEST: 12 of 12 PASS`; else STOP.
2. **Read.** `<P>/CLAUDE.md` whole, this kit, the tool, the texts. From the records only the lines a STOP needs; **never read `CLARIFICATIONS.md` or `BACKLOG.md` whole**. `gh auth status` under `GH_CONFIG_DIR='<P>/4_Credentials/.gh-config'` (a directory passed, never a file opened): the Datasec account. Print by GET: `pulls/243` merged true, merge commit `7d2b54da044aaf37576f41ce439357f546930bde`, head `6ef17168b7175d460cf110d2a46718097dd3d737`, 2 files, +147 -0; the trees of both equal; check-runs head 9 of 9 and squash 8 of 8 success; main now. A difference is a STOP; main past `7d2b54da` is only said in STATUS.
3. **PRIOR WORK and build.** `... build '<P>' '<lane>' '<lane>/scan.py' '<lane>/texts_b2763a.txt' <S2>`: its PRIOR lines go into STATUS under `## PRIOR WORK`; last line `BUILD OK: ...`. A `NOTE numbers moved` is not a STOP: say it, the texts follow the tool's numbers. **If slot S6 reads HOLD, stop: last line `RECORDS DRY RUN ONLY: probes built, nothing written`.**
4. **Commit (S6 WRITE).** Re-run the build (same date; it refuses a held lock, so it runs BEFORE yours). Then atomic `mkdir '<P>/.tools/.git-lock'` (held: WAIT 60 s, three tries, then STOP), holder file with `date`. `git -C '<P>' worktree add -b records/b2763a '<lane>/wt' main`; copy each probe over its file IN THE WORKTREE (never the root tree) by temp file and `os.replace`; `cmp` each against its probe; `git -C '<lane>/wt' diff --numstat` reads CLARIFICATIONS 19, BACKLOG 6, history 6 added and 0 removed; `add` exactly the three paths; ONE `commit -F` with `msg.txt` plus exactly one trailer line (the attribution line your session reminder gives); print `git log --format='%h %ae | %ce' -1` and `git config user.email`: both addresses equal it. `git -C '<P>' merge --ff-only records/b2763a`; holder moved to `<lane>/logs/`, `rmdir` the lock. Then: root HEAD = the commit, `HEAD^` = S2, `status --porcelain --untracked-files=no` empty, `### C-<CA> ` and `### C-<CB> ` once each, the row tag once (`/usr/bin/grep -c -F`). No fetch, pull, push, checkout, reset, stash, rebase or branch delete.
5. **STATUS** (whole to a temp file, then `os.replace`): `## Questions`, `## BLUF`, `## Step 0`, `## PRIOR WORK`, `## PULL REQUEST`, `## BUILD`, `## RECORDS` (sha256 before and after), `## NOT RUN`, `## FOR TUESDAY` (C-<CA>, C-<CB>, the row, the commit sha), `## DEVIATIONS`. **LAST LINE** exactly one of: `READY B2763A-R436: CLARIFICATIONS C-<CA> C-<CB> | BACKLOG [B2763A-OWED-1] | history 1 entry | commit <sha40> | jira none | 0 GitHub writes` | `RECORDS DRY RUN ONLY: ...` | `STOPPED: NEEDS TUESDAY <one question>` | `HANDOVER B2763A: ...`.
6. **CONTEXT BAND.** At about 70% start no new step; at about 75% stop at a safe boundary (commit made or not begun; lock released) and write `<B>/2026-12-07_B2763A_R436_HANDOVER.md` (done / in hand / next, every sha), then the HANDOVER line.

## REFUSE AT ONCE (before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit prints other than 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`; S6 neither HOLD nor WRITE; S2 not 40 hex.
- A sha256 not the table's.
- `<lane>` exists, or `<B>` holds a name holding `B2763A` or `R436` (case-blind; control `B2727B`).
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows another `Datasec/MPS-R` pane (a `Datasec/MPS-M` build pane is allowed).
- The time is past S5's latest start, or `date +%d%b` is not `07Dec`.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`; `<B>/2026-12-07_B2763A_R436_*`; the three root files, only through the probes and the one commit; the branch `records/b2763a`. **Not yours:** `2_Project_Files/` and every code path (a build seat may work there), `JIRA.md`, every other brief, Jira, GitHub writes, the card store. No person's name or card id in any line you write. Files under `3_Access_Keys/` and `4_Credentials/` are never opened. **Never delete:** move to `<lane>/_quarantine/`. Never retry a write. Git: the repo's own configured identity only; never `git -c user.name/user.email`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`. No history entry other than the tool's. PRIOR-WORK CHECK (a READY without `## PRIOR WORK` is returned). No message to any human.

## Questions with defaults
- **Q-1: the ruling's clock** is written 18:48 AEDT. Default as frozen.
- **Q-2: the review is cited by sha256 prefix, not path** (the scanner refuses the path's words). Default as frozen; STATUS names the path.
- **Q-3: one BACKLOG row for the three Low findings; the Info note only in C-<CB>.** Default as frozen. Alternative: three rows.
- **Q-4: MPSCALC-442 stays open, no Jira line.** Default as frozen.
- **Q-5: model** Opus (as the last two records kits). Alternative: Sonnet.

## Stamp
- (S1) STAMP: STAMPED 20:52:16 AEDT Mon 2026-12-07 by Tuesday s469. Read whole by Tuesday: this kit (Read tool, 62 lines) and texts_b2763a.txt (all 28 lines). CA-2 checked against the card's option a detail (decision_queue.sh show, read this session): verbatim. CB-2's check line printed at 7d2b54da by raw GET (SourceDocumentChecks.cs:471 `TierModel != TierModel.ThreeTier`). Q-1 to Q-5: the defaults as frozen (Q-5 Opus).
- (S2) BASE (root HEAD sha40): 621c8f4387fb1859f73f268403389c45b872af53 (rev-parse by Tuesday at the stamp; `status --porcelain --untracked-files=no` 0 lines; no `.tools/.git-lock`; `<lane>` absent).
- (S3) PANES: at the stamp only Tuesday's pane and `Datasec/OXPd2-X329` (OXPd, not MPS) are live; no `Datasec/MPS-` pane.
- (S4) MODEL: claude-opus-5-5 (models_latest.json), level opus.
- (S5) LATEST START AND HARD STOP: latest start 22:30 AEDT Mon 2026-12-07; hard stop 23:30 AEDT Mon 2026-12-07.
- (S6) RECORDS (HOLD or WRITE): WRITE
- (S7) Re-hash and selftest: by Tuesday at the stamp, all three sha256 equal to the table; `selftest` rc 0, last line `SELFTEST: 12 of 12 PASS` (TMPDIR the drafter's scratch).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/MPS-R436 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2763A_SEAT-R436_mps-records-scaleplus-ruling-pr243.md'"`

READ-WHOLE-BY-TUESDAY: DONE
