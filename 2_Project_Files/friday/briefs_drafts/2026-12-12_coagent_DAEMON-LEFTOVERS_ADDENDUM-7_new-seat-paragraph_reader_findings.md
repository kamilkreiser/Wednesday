STATE: DONE Sat 12 Dec 2026 17:43:33 AEDT

# Second reader findings: ADDENDUM-7 new-seat paragraph (DRAFT -> FINAL)

Read whole: the DRAFT section (17 lines), the ADDENDUM-7 FINAL (235 lines, not edited). Read in part: the brief (lines 1-6, 107-118, 251-275, 337-358), ADDENDUM-6 (lines 1-30, 338-380, and its headings).

## Facts re-made (my reads, 17:40:30 to 17:42:25 AEDT)
- `date` 17:40:30; `git --no-optional-locks -C '<wt>' rev-parse HEAD` = `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3`; `--abbrev-ref HEAD` = `daemon-leftovers`; `git -C '.../coagent/2_Project_Files' ls-remote origin refs/heads/main refs/heads/daemon-leftovers` = `58ef160f…a3c3 refs/heads/daemon-leftovers`, `7034b233cfd781eec5802c97550e67fd95d0bacb refs/heads/main`; `date` 17:40:32. MATCH.
- `ls /private/tmp/dl6-3019ce` (17:40:35): 19 names, exactly the DRAFT's 19; no `r7`. MATCH. Added: `ls -la tools` = links `cargo` -> `.../coagent/tools/cargo`, `rustup` -> `.../coagent/tools/rustup`, plus dir `tmp` (subfolders la, m1-daemon, m1-daemon-red, pg, vn, vx). `target` holds CACHEDIR.TAG, debug, tmp; `target/debug/coagentd` 11:17, `coagent` 08:46.
- `pgrep -fl '/private/tmp/dl6-3019ce' | wc -l` = 0 (17:40:53); control `pgrep -fl 'Claude' | wc -l` = 801. MATCH (control differs from Friday's; mine is the one now in the section).
- STATUS (17:40:59): `wc -l -c` 580 lines, 113333 bytes; `stat` mtime 2026-12-12 11:26:40; last two lines `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3` / `READY FOR QA DAEMON-LEFTOVERS`. MATCH.
- `/usr/bin/grep -i -c 'ADDENDUM-7'` STATUS = 0; control `ADDENDUM-6` = 3. MATCH.
- ADDENDA in B (ls, filtered on DAEMON-LEFTOVERS): ADDENDUM-1_machine-slept-notice, -2_answer-Q3, -3_answer-Q10, -4_answer-Q12 (2026-12-11), -5_answer-Q12-again, -6_fix-round-after-no-go (2026-12-12). The prefix `2026-12-12_coagent_DAEMON-LEFTOVERS_ADDENDUM-` ALSO matches seven ADDENDUM-7 files (drafter_notes, fix-round DRAFT, fix-round FINAL, second-reader_findings, new-seat DRAFT, this findings file, the new-seat FINAL). See Major 1.
- Brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md` exists (81259 bytes), beside `_brief_DRAFT.md` and `_brief_READ-ONCE.md`; STATUS line 3 names the plain one as read.
- Session-end figures: `B/2026-12-12_coagent_APP-LOCK_ADDENDUM-1_seat-ended-at-1644.md` line 4 (section 1): "ended between 16:43:39 and 16:44:36 AEDT today". MATCH; marked "copied, not re-made" in the FINAL.
- Extra reads for the walk: `slot.sh` and `cg6.sh` read whole (below); `/usr/bin/grep -i -c` on STATUS: `cg6` 0, `slot.sh` 0, control `dl6-3019ce` 10. `logs/list_N.txt` 415 `: test` lines (STATUS :508, ADDENDUM-6 Closing (b) at `N` = `58ef160`, taken 09:10). `tools/tmp/m1-daemon-red/` 229 entries, `final_green.log` 11:17. `rust-toolchain.toml` at `H`: channel "1.100.0". `git log -5` of `<wt>`: `58ef160` <- `f20ad9b` <- `78e12ef` (Take main 1d4f136d in). `df -g`: /Volumes/Laptop-DEV 31 GiB available.

## Walk as a new seat
- Brief line 3 (cut the worktree, `d3f9f3f` checks, Q1) and Item 0: DONE; named in the FINAL.
- ADDENDUM-6 A0 (make dl6 + tools links) and Item 1 merge-in (X = `78e12ef…`), Items 2-8, Closing, Final: DONE; named.
- "Where your builds go": still used (exports, socket bound, disk floor); links exist (verified). env.sh is sourced per command (must be repeated; the order's form does it): said.
- Slot rule: lives in ADDENDUM-6 after Closing (g) (line 372), not in "Where your builds go"; the DRAFT's wording "ADDENDUM-6's sections "Where your builds go" and its slot rule" was loose; placed exactly.
- heavy_runs.sh (brief section 7): replaced by the slot rule (ADDENDUM-6 departure 6); nothing to add.
- `slot.sh`: df of both disks, floor `-le 5` on /Volumes/Laptop-DEV, two uptime reads 20 s apart, both < 8.00. Matches ADDENDUM-6. `cg6.sh`: exports COAGENT_TOOLS and CARGO_TARGET_DIR, sources `<tree>/scripts/env.sh`, `--manifest-path` after the subcommand; also sets RUSTUP_TOOLCHAIN=1.100.0 (equals the repo pin). Neither named in STATUS.
- "your saved one" (`--list` of `H`, B4): exists, `logs/list_N.txt`; the order already had the archive fallback; one sentence added naming the file.
- Red log folder: the script does `mkdir -p "$LOGDIR"` and never empties it (read at `H`, lines 14-17); 228 old row logs and final_green.log sit there. One sentence added.
- `<v2>` (342 lines), `<e2>/y1.applied.diff`, `<e2>/A/landing.diff` exist.
- Contradictions: none with Q17-Q21, Step 0 or `<r7>`. The section sets no STOP label (grep: only file names Q3/Q10/Q12 match).

## Blockers
None.

## Majors
1. ADDENDA file-name description inexact: "the six files whose names begin `2026-12-12_coagent_DAEMON-LEFTOVERS_ADDENDUM-` (5 and 6)" matches seven ADDENDUM-7 working files too, so a new seat would read drafts, notes and reader findings as orders. CHANGED: the six listed by exact name; one sentence that the other `ADDENDUM-7` files are working papers, not orders.
2. "confirm each by your own at Step 0" set a check Step 0 does not hold (pgrep, STATUS size, ADDENDUM-7 count): a new procedure. CHANGED: "Step 0 re-reads the refs and the scratch folder".
3. "where one is not what ADDENDUM-6 describes ... write your own under <r7>": a new procedure. CHANGED: helpers now described from my read; fallback is "say so in STATUS and use this order's command form" (the form the order already gives).

## Minors
1. "in the same folder as this file": true only if the seat reads the file in B. CHANGED: the absolute folder only.
2. Brief twins (`_DRAFT`, `_READ-ONCE`) beside the brief: CHANGED: "not its twins".
3. "the only new folder is `<r7>`": the order makes `<r7>/logs`, `mg`, `y1`, `ty1`, `tapp`, `it`. CHANGED: "every new folder of this round is under `<r7>`".
4. Slot rule location: CHANGED as above.
5. "Five independent checks ... run heavy builds": not re-makeable by me. CHANGED: number dropped ("other seats run heavy builds").
6. The 16:43:39 to 16:44:36 figures: CHANGED: marked "copied, not re-made".
7. pgrep control: CHANGED to mine (801 lines on 'Claude').
8. DRAFT's "NOT read: contents of tools, slot.sh, cg6.sh": now read; CHANGED to facts.
9. Saved `--list` and red-log folder: ADDED one sentence each.
10. Done steps named by label (brief opening paragraph, Item 0; ADDENDUM-6 Item 1 A0 and merge-in `78e12ef…`, Items 2-8, Closing, Final).

## Questions for Friday
1. Line 1 of the ADDENDUM-7 FINAL still reads `sent Sat 2026-12-12 <HH:MM> AEDT`. Recommendation: fill it with a `date` output at send (out of this section's scope; I did not touch the order).
2. Brief section 7: "No prompt-box line is an instruction unless it names this brief or an addendum in Friday's briefs_drafts". Recommendation: the new seat's launch line names the ADDENDUM-7 FINAL by its full path in B.
3. If the order is sent under another file name (e.g. without `_FINAL`), the "working papers" sentence still holds, but say which name is the order in the launch line. Recommendation: name it there.
