STARTABLE: YES — resume kit B2667B finishes lane SRVSP from Step 3 in seat X283's lane, clone and branch, which are all present and unchanged; read list 200393 B at boot plus 20284 B for PART T; stamp_check rc 0 (56 of 56); 0 Qs.

# B2667B drafter report (commission B2670, Tuesday s432)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2667B_SEAT-X283_oxpd2-sharepoint-scan-345-346-resume.md` (23623 B, 113 lines, unstamped; 8 slots: S1 to S7 and the last line). Sidecar `<kit>.measured` (6479 B). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s432/d2667b/`. First `date`: `Sun  6 Dec 2026 01:25:33 AEDT`. Last `date`: 01:33:10.

## BLUF
- The new seat reads B2667A's frozen sections by line range (DECISIONS, OWNED PATHS, CELLS, MUTANTS, REQUIRED, CONTROLS, WORK 3-10, FILES, SHARED, HEAVY, STANDING, HOLDS, plus Stamp S2/S4/S7/S8 and lines 31 and 33). It does NOT read B2667A's READ WHOLE list.
- Read list (MEASURED, `<d>/tools/readlist2667b.py` -> `<d>/readlist.txt`): BOOT 200393 B (the HANDOVER 4465 B, reading.md 8874 B, B2667A sections 48552 B, B2259 HEAVY 2919 B, source ranges 135583 B). PART T is read only when PART T starts: 20284 B. Of the 220677 B in all, 169206 B is source. With the kit (about 24 KB) the whole read is about 245 KB, under the commission's 250 KB bound. Read on demand: at most 40000 B before Step 5, each range printed in STATUS. Logs are read by grep and tail only.
- R0 refuses when the lane, clone or branch is missing, or when the clone's diff is not the HANDOVER's IN HAND. Three checks pin IN HAND: the porcelain line, the working file's sha256 `310c3e6c...` and the HANDOVER's sha256 `a330e3ae...`. R1 re-runs nothing heavy: Total 598, the census and predictions are carried, RELAYED.
- STATUS is new (`2026-12-06_B2667B_X283_STATUS.md`). The last-line forms are `B2667B-X283`, the HANDOVER is the B2667B one, and the heavy owner text is `'B2667B seat X283'`. A substitution table maps each to B2667A's Steps 3-10 and changes nothing else.

## Facts re-measured (instrument; control)
- main `43bbc0bd5d0b...` by `gh api -X GET commits/main` 01:25:54. Open PRs 0. `matching-refs/heads/b2667a` 0 (control `heads/b26` 24).
- Clone (git READ verbs, `--no-optional-locks`):
  - branch `b2667a/x283-oxpd2-sharepoint-scan-345-346`; HEAD and origin/main `43bbc0bd`.
  - BASE RULE rc 0 for both shas.
  - porcelain is 1 line, ` M .../PanelSessions.cs`; diff stat `1 file changed, 27 insertions(+)`. The diff was read and matches the HANDOVER's IN HAND.
- Lane:
  - gate 6 of 6 sha256 equal to B2667A THE TOOLS (heavy.py `df9add82...`).
  - `keep` absent, `keep-compile` empty, no `mutants_x283.json`, new cell file absent (`test -e` rc 1 each).
  - predictions.txt `fcd86e47...`.
- Processes and slots:
  - `pgrep -fl 'b2667a-x28[3]'` printed nothing. Control: `'b2668a-x28[4]'` printed X284's job. The bracket stops the seat's own shell from matching itself (a plain pattern would false-fire).
  - slot 1 `owner.txt` names X284; its x283 count is 0 (control `seat` 1).
- Panes (01:28:37): `tuesday`, `Datasec/OXPd2-X284`. No X283 pane is live.
- `heavy-slots` `2\n`. BACKLOG 345/346 `[ ]` (control 344 `[x]`). Briefs `b2667b` 0 (control `b2667a` 3).
- Partition (`<d>/tools/disjoint2667b.py`): KIT 7 vs X284 5, overlapping 0. The planted ServerHost.cs control fires.
- Kit scans: 0 non-ASCII bytes; 0 person-name hits (underscore-aware, control `_by_Kam_` fires); 0 card-like ids.

## D-decisions (drafter's, within the commission)
- D-R1: the lane's `scratch/status.py` hard-codes the B2667A STATUS path (MEASURED `:13`). The seat copies it to `status_b2667b.py` with TARGET and BODY changed and never runs the original.
- D-R2: a HANDOVER at the PART SP/T boundary, or between Steps 4 and 5, is a normal end. The band otherwise stays 70/75 as in B2667A.
- D-R3: if X284 lands first, the seat rebases per B2667A's SHARED FILES (X284's paths are not on its STOP list) and re-derives `--total`.

## Q-questions for Tuesday
None. B2667A S4 stands and every STOP-class Q stays as stamped.

## Chain inputs
R0 depends on the stamp and seat X283's lane, clone and HANDOVER (present). R1 depends on GitHub and the B2667A STATUS. R2 depends on the clone. Steps 3-10 follow B2667A's table. No step needs a later step's file.

## UNMEASURED
- The seat's real context use per KB (the 35% figure is the commission's).
- Whether X284 lands first.
- Every PREDICTED number of B2667A (no build or test was run).
- The in-hand PanelSessions.cs has not been compiled.

## Outside the fences
None. All writes stayed in the kit, its sidecar, this report and `<d>`. No write in `<lane>`, `<clone>` or `<project>`. gh used GET only. No az, Jira, mail, board, device or decision-queue call. Pane names were read with `tmux list-panes`, and processes with `pgrep`.
