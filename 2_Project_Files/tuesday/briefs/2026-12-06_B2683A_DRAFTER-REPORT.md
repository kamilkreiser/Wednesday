STARTABLE: YES — kit B2683A (seat R425) writes C-313 (PR 204) and C-314 (PR 205), ticks 320 and 350, a note under 275, new owed items 373 (B2682 M-1) and 374 (the caller sentence), one history entry; JIRA NONE; selftest 103/0 in 3 prototype lanes; stamp_check 81/81, rc 0.
SEAT READ LIST: 67910 bytes in all = `<project>/CLAUDE.md` 12166 + the kit 55744 (`wc -c`). Nothing else is read whole. Optional: C-312 by range (9 lines). A STOP can send the seat to a source; THE SOURCES gives each file's bytes and the line range to read.

# B2683A DRAFTER REPORT (commission B2683, Tuesday s439)

Drafted on 2026-12-06 from 05:44:14 to about 05:57 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s439/d2683a/` (`<d>`).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2683A_SEAT-R425_oxpd2-records-prs-204-205.md`. 55744 bytes, 271 lines, sha256 `15bd7a815c53698e217d6862e7f61c3864ea08cb916efced2699a3b29ba67f8c`. Last line `READ-WHOLE-BY-TUESDAY: ____`. `grep -c -E '_{4}'` = 10 (nine slots and the READ-WHOLE line). The sidecar `<kit>.measured` sits beside it (81 lines, 0 TODO).
- Tool: `<d>seat-tools/b2683a.py`, 1238 lines, sha256 `b377a04c96efc6326a47bbcc6e2365358dc6789533696b1d54358da4ab5813ef`. Built from R424's b2679a.py (its generator parts copied into `<d>gen/`, the original untouched; `<d>gen/b2679a.orig-copy.py` cmp-equal, sha256 a0433338...). Changes:
  - New head: pins, numbers (n 312, m 372, X 177), fills (C-313, C-314, 373, 374), 5 sources, 31 source literals, 20 line facts and 11 counts over 5 repository files at cdd36548, last lines of 275, 320, 350, 372 by sha256, the BACKLOG search.
  - **A `Wait` class:** a check-run or push run of a squash that is not yet completed makes `check` print `WAIT:` and exit rc 4 (never a pass); a completed run that is not a success is a STOP. The kit's Step 2 retries every 5 minutes up to 30 minutes, then STOPPED. This is how "the C-entry for PR 205 from what the seat MEASURES" is enforced: the frozen texts say 7 of 7 and the push run success, and the tool writes nothing unless the seat's own GET reads exactly that.
  - Squash check-runs now required all `completed` and `{'success': 7}` for both squashes; the push runs 47554193278 (e00d8a19) and 47555086084 (cdd36548) must read `completed success`.
  - Still no Jira code (selftest case proves it); temp suffix `.b2683a.tmp`; manifest line names PRs 204 and 205.
- Order: CLAR (C-313 PR 204, C-314 PR 205), then BACK (2 ticks with Closed lines; note under 275; new 373, 374), then HIST (one entry, one bullet per PR). No Jira step.
- Size: one seat (no split): two ticks, one note, two items; the whole prototype write sequence ran in 17 seconds.

## Facts re-measured (instrument, at the time)
- **Records pins** (`shasum -a 256` at 05:44:19): CLAR `27523487832d...`, BACKLOG `1d5cb87f4308...`, history `cf9b80ae15c6...`. **Equal to the commission's pins and to R424's Manifest** (its STATUS lines 124 to 132, read by `sed`). Sizes 764715, 1022800, 275843; modified 04:45:25/:27/:30. n 312, m 372, X 177. `C-313`, `C-314`, `pull request 204/205`, `e00d8a19`, `cdd36548`, `1c35c8b9`, `5b3bc575` each 0 in all three files (case-blind; controls `C-312` 1/9/2, `pull request 203` 2/21/1).
- **PR 204** (GET 05:45:37): merged 18:31:11Z (05:31 AEDT) as `e00d8a19`, head `1c35c8b9`, one parent `f00bb7f2`, tree `334af8ca` = head tree, 1 file +5 -1. Check-runs 7/7 completed success; push run 47554193278 completed success (updated 18:39:46Z, before PR 205's push at 18:40:20Z: not cancelled). Matches Tuesday's 05:41 note (7 of 7).
- **PR 205**: merged 18:40:17Z (05:40) as `cdd36548`, head `5b3bc575` (made on f00bb7f2), one parent `e00d8a19`, tree `cd6e5288` ≠ head tree `28a86acd`, 2 files (MailComposer.cs +6 -2, Mailflow README +6 -2). **Check-runs at 05:45:37: 5 success, `Analyze (csharp)` and `linux` in_progress, push run in_progress; at 05:53:37: 7/7 completed success, push run 47555086084 completed success (attempt 1, updated 18:46:07Z).** The prototype `check` at 05:53:24 printed `run 47555086084=success`. main = cdd36548; open pull requests 0.
- **Sources** (`shasum`; every reported line matched): ST288 `74cd1e60...` (READY 1c35c8b9 at :170; OUTSIDE from :143; FOR RECORDS from :158), ST289 `e1e397a3...` (READY 5b3bc575 at :160; OUTSIDE from :93; FOR RECORDS from :145), ST424 `f206f8b0...`, V2681 `afdb06ef...` (GO WITH FINDINGS, Info 5; I4 at :79, I5 at :80, as Tuesday's notes say), V2682 `b3331f9e...` (GO WITH FINDINGS, Minor 1 M-1 at :106, Info 4 at :121/:129/:137/:142).
- **At cdd36548** (gh raw): UniversalPrintPageTests.cs (sha `de3a9460...` = the review's head hash) :418 `[InlineData("J1 j1", "", "J1 j1")]`, :408 the ordinal summary; HeldJobsPage.cs :100 `StringComparer.Ordinal`, `OrdinalIgnoreCase` 0 (control 2) → **350's text holds: TICK**. Mailflow README :81 `ONE reconcile after each send of unknown outcome (below)`, MailComposer.cs :24 the same in lower case → **320's asked sentence holds: TICK**. MailComposer :113 `A reference reconciles once for each unknown send.`, `draft.MarkUnknown();` at :141/:146/:152; ReconcileTests R04 :214, :232 `Assert.Equal(1, box.SendPosts);`, :236 `(1, 2, 0)` → M-1 holds as read. README :149 `Nothing in this module enforces that wait`, :150 `No project under src/ calls ReconcileSendAsync yet` (MailComposer 0: the README's only).
- **Jira** (GET 05:46:01): OXPD2-92 Backlog 10052, comments 41663/41715/41771; OXPD2-76 Backlog, comments 41644/41648/41730; OXPD2-99999 404 (control). Neither PR serves a route or restyles a page OXPD2-92 names → **JIRA NONE**.
- **BACKLOG searches** (case-blind, control `OXPd` 723): `one reconcile` 2 (items 276 ticked, 320); `unknown outcome` 2 (276, 286, both ticked); `MarkUnknown` 0; `ReconcileSendAsync` 0; `wires the reconcile` 1 (275); `ReadRelease` 1 (350); `posted case` 0; `HeldJobsPage` 4 (303, 350). **M-1 and the caller sentence are held by no item.** 275's text (the second send's guard, "owed before any caller wires the reconcile") does not cover M-1's wording, so M-1 is a new item, not a note under 275 (commission rule; Q2).
- **B2681 I4 and I5:** notes. I4 (the row cannot tell Ordinal from another case-sensitive comparer) asks for no change. I5 (ReadRelease has no caller under src): owed item 303 already names the host's call of the reader (its 2026-12-05 note: "the host's call of the reader stays the host's"), so no new item.

## What I ran
- Three prototype lanes with `B2683A_PROTO`, each against copies of the live records:
  - **proto0** (WRITE, draft kit): selftest; check (real GitHub GETs, rc 0 at 05:53:24); build; then write CLAR, BACK, HIST, each followed by check and build again ("BUILD AGAIN: EQUAL"); prefix cmp rc 0, both probe cmps rc 0; `write HIST` again → `STOP: HIST already written`; `write JIRA` → `STOP: this kit makes no Jira write`; manifest.
  - **proto-hold** (HOLD, final kit): selftest, check, build OK; `write CLAR` → `STOP: write refused: slot RECORDS is HOLD`.
  - **proto-final** (the placed kit, cmp-equal): full sequence; its CHECK and BUILD lines equal the kit's (`grep -c -F -x` 1 each); its CLARIFICATIONS and BACKLOG cmp-equal to proto0's.
- Every lane printed `SELFTEST: 103 cases, 0 FAIL`.
- Build: CLAR probe `a234ac542d08`, BACK `56e2747f39c9`, history probe `16c5694518fd`; 42 record lines scanned, 0 problems (the project's `scan_record`, copy of b1785.py sha 5e766b28, plus card-id and IPv4 rules). Headings C-313 at 3828, C-314 at 3838.
- STOP-class checks fired on prototype output in the selftest: frozen table; slot JIRA WRITE; source plant; 7 repository-line plants and a count plant (the caller sentence added to the composer); parent, tree both ways, head; **205 check-run in progress → WAIT; push run in progress → WAIT**; a failure, a cancel, 6 runs, each push run's conclusion; misplaced Closed lines and note; ticks not made; 275 ticked; 303, 367, 372 ticked; new items ticked; already ticked; each of 4 last lines; 3 BACKLOG search plants; 6 PRIOR plants and its control; card id, IPv4, coordinator path, underscore name; state, order, `write JIRA`, atomic write, BASE, the date/lane/HOLD refusal.
- `stamp_check.py --init` (81 TODO), my `<d>gen/sidecar.py` (temp + `os.replace`), then `stamp_check.py <kit>`: **81 claims, 81 measured, rc 0**.
- Name scan of the kit (underscore-aware pattern, control `_by_kam_` fired): 0 names; card ids 0 (control fired). The project scanner over the whole kit flags only the unfilled `<<...>>` placeholders and coordinator paths outside the texts (the filled texts scan 0 at build).
- Reads, bounded: the commission, B2679, B2675, B2665, B2656, DRAFTER_RULES whole; the B2684 commission whole (5764 B, to decide M-1's home); the model kit B2679A whole (stamped copy, 66668 B, required as THE FORM) and its report; the model tool's generator parts (tool_core, tool_selftest, tool_head) whole; R424 STATUS lines 120-138; X288 STATUS lines 1-30 and 135-170; X289 STATUS 1-14 and 88-160; V2681 whole (10173 B); V2682 lines 1-20, 59-67, 104-153 plus a grep; BACKLOG items 275, 276, 286, 301, 303, 320, 350, 367, 372 by an item-range program. CLARIFICATIONS was never read beyond counts.

## What I did NOT run
- No Jira write and no Jira code in the tool. No az, no build, no test of OXPd code, no git verb in a project repository. No write in the project, GitHub or Jira. No `decision_queue.sh` and no `kam_rulings_today.sh` (RULINGS-NEW is a stamp slot). No lane under `<project>/.tools/`. No tmux seat command; I only listed panes.

## D-decisions
- D1: JIRA NONE, and no Jira code (as R424).
- D2: one C-entry per landing (C-313, C-314) and one history entry with one bullet per PR.
- D3: ticks follow the items' own texts: 350 (its row is at :418), 320 (its asked sentence is at README :80-83 and the composer's :23-25), with M-1 carried to 373.
- D4: 275 a note, not a tick: only its text half landed.
- D5: M-1 → 373 and the caller sentence → 374, two items (two changes with different triggers: a wording fix now; a rewrite owed by whichever change first wires a caller).
- D6: PR 205's green is enforced by the tool (WAIT/STOP), not by a fill: the texts stay frozen, and they are only written when the seat's GET agrees with them.

## Q-questions for Tuesday (each default assumed in the kit; the kit's Q1 to Q6)
- Q1: 350. Default: TICK; I4 and I5 named as notes.
- Q2: 320 and M-1. Default: TICK 320; M-1 → new 373 (the guard lane B2684 is commissioned to rewrite the sentence; its records pass ticks 373). Alternative: a note under 275.
- Q3: 275. Default: a note (text half landed, behaviour half not built; SC-M4, SEC-06 stay open).
- Q4: the caller sentence. Default: new 374. Alternative: a note under 275.
- Q5: Jira. Default: NONE, no comment on OXPD2-92 or OXPD2-76.
- Q6: B2681 I1-I3 and B2682 I-1 to I-3. Default: notes in the C-entries.

**6 Qs (none STOP-class).** The closed list fits one seat, so there is no split Q.

## The closed list, verdicts
1. Ticks: **350 TICK** (PR 204); **320 TICK** (PR 205); **275 open, a note**.
2. History and C-entries: **one entry, two PR bullets**; **C-313 (204), C-314 (205)** (n = 312).
3. Gate findings: B2682 M-1 → **373**; the X289 caller sentence (B2682 I-4) → **374**; B2681 I1-I5 and B2682 I-1 to I-3 are notes.
4. Jira: **NONE**.

## UNMEASURED
- The seat's pane and `$TMUX_PANE`.
- Whether main moves past cdd36548 before R425 runs (a NOTE, not a STOP; the guard lane may land first). The repository lines are pinned to cdd36548 by ref.
- That the review's census (no call of `ReconcileSendAsync` under src outside the module) still holds: I read no tree-wide census myself (no checkout); the kit relays it and checks the README and composer lines only.

## Candidates (outside the closed list; not in the kit)
- X288 FOR RECORDS: every `release_guard.py` run prints `GUARD-WARN: development CA deny-list holds 0 fingerprints (owed)` ("already an owed note in the repository's own words").
- X289 OUTSIDE (ii)-(iv): `MailDraft.cs:159-163` already names one reconcile (the same M-1 looseness, a third place the guard lane may want); item 212's register row.
- B2682 I-2: no cell exercises a throttled reconcile read (relayed to item 276's history).

## Outside-the-fences disclosure
- I placed the kit with `cp -n` from `<d>gen/kit_final.md` (cmp rc 0), not with the Write tool, because it was assembled by `<d>gen/assemble.sh` with its frozen table generated.
- The sidecar was written by `stamp_check.py --init` and then by `<d>gen/sidecar.py` (temp file + `os.replace`).
- I wrote this report with Write.
- The project `.env` was read only in-process by key name (`<d>jira_get.py`, copied from the s436 sibling). No credential was printed.
- Hooks refused two Bash calls before they ran (a `======` separator; an unquoted `$T` command variable). Neither wrote anything.
- GitHub reads were `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`: PRs 204 and 205, 4 commits, check-runs of both squashes (cdd36548 twice), runs by head sha, 2 runs, main, open pulls, and 5 raw files at cdd36548.
