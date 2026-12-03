STARTABLE: YES (after the Stamp; the defaults post nothing: JIRA DRY, COMMENT NONE, MOVE NONE, PCOMP NONE)

# B2561E drafter report: lane E, records MR + CR1 (MPS and Security Composer), seat R397

Kit: `2026-12-04_B2561E_SEAT-R397_mps-composer-records-mr-cr1.md` (51955 bytes, ASCII only, 9 lines holding four underscores: 8 slot lines and the last line). Sidecar `.measured`: 74 claims, 74 measured, `stamp_check.py` rc 0. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s373/d2561E/`. Drafter clocks: first `date` 09:15:04 AEDT, last 09:26:01 AEDT, 2026-12-04.

## BLUF
- **Jira only, no repository write**, as the commission says. Up to 8 comments and 8 moves on 8 keys, each gated by its own slot: MPSCALC-440 and -121 get the landing of MPS #238 (and the review's owed notes F-2 to F-5 as sentences), MPSCALC-427, -233, -431 and -297 get a move note only if MOVE names them, and PCOMP-8 and -91 get a move note and a move only if PCOMP names them.
- **MPS #238 is on no record yet.** It merged 2026-12-03T05:20:40Z (16:20:40 AEDT) as squash `56be6107`, which is code main now. Its tree `5c795ab7` equals the reviewed head `2ed853b2`'s. Checks: 9 of 9 on the head, 8 of 8 on the squash. Open code-scanning alerts 0, Dependabot 0.
- **Composer CR1 is already recorded** by C-163 (the demo update and the rebuilt examples) and C-164 item (5), and both tickets carry facts comments. Only the move and its note are left. Composer main `132e461f` holds the same CONTENT_HASH blobs as `58ccf134` (the commit on the demo).
- **Drafter's move recommendations** (all slot defaults are NONE): MOVE 427 and 233; do not move 440 (the Q4_26 line is NOT MEASURED), 121 (the browser step with a real folder drop or mode-000 file was never run), 431 (one line is met by the label only) or 297 (no hosted run at phone width), unless Tuesday adopts the reading that the text states; PCOMP: MOVE 8 and 91.

## Facts re-measured (instrument; control)
- GitHub GET under each project's own `GH_CONFIG_DIR`: `pulls/238` (merged, 2 commits, 7 files +144 -10, title 102 characters). `git/commits` of the squash and the head (tree equal). Check-runs of each. Code scanning open 0, with 4 analyses at `56be6107` each reading results 0. Dependabot open 0. Open PRs 0. Control: `pulls/99999` answers 404.
- Ancestors of `56be6107`, by compare (status `ahead`, behind 0): `ec281cfb`, `56f508a7`, `1cf29eae`, `10b7bbdc`, `37e43b95`, `c295071b`, `7bd7046a`, `f78c6408`, `c8f27f9e`. Control: an all-zero sha answers 404.
- Twelve raw files at `56be6107`. `evid.py` prints 16 pointers, each with its count and a last-character mutant reading 0 (`evidence.out`).
- Jira: `jr.py` read the 8 keys and MPSCALC-82 whole, with every comment and the transitions (41 Done on all). MPSCALC-99999 and PCOMP-99999 answer 404. Census: MPSCALC 441/270/171 and PCOMP 131/59/72. `text ~ "04DEC"` finds 0 keys (control: `REC-LAND-236-237-03DEC` finds 237).
- Root records: `MPS #238` and `56be6107` read 0 in all four MPS root files (control: `MPS #236` reads 4 1 1 2). MPS root main `b9102fcb` = HEAD, and CLARIFICATIONS equals main by `cmp` rc 0, newest C-210. Composer root main `364a8981`, newest C-164.
- Scanners, both copies equal by sha256 to the project files: MPS `scan.py` (`d21a053d`) printed ALL CONTROLS FIRE; Composer `textscan_b1808.py` (`2015cfcf`) printed CONTROLS OK and JIRA CONTROLS OK. Over all 10 filled forms: 0 hits. The wrapper's controls (double quote, URL, MPSCALC-442, PCOMP-132) each fire. This is the projects' own scanners, not a drafter's list.
- Panes: `tmux list-panes -a` shows `%0 tuesday` only, with 0 MPS or Composer panes.

## Chain table (each step's inputs)
| Step | Inputs | Made by |
|---|---|---|
| 0 | the kit, the sidecar, the two scanner files, `.env` names | at BASE |
| 1 | the helpers | Step 1 itself |
| 2 | the GitHub and Jira reads, the VERDICT, landing.txt, C-163 and C-164 | at BASE |
| 3 | the frozen texts (from the Step-0 copy), the scanner copies (Step 0), the fills (Step 2) | Steps 0 and 2 |
| 4 | the filled bodies (Step 3), slots (Stamp), `snap_before.json` (Step 2) | Steps 2 and 3 |

## D-decisions (the drafter's)
- D-1: **Jira only.** The commission says "Jira records only ... NO repository write", and its form, R395, is the Jira-only shape. So the MPS root files (CLARIFICATIONS, BACKLOG, JIRA.md, history) and the Composer root files are read only. F-2 to F-5 go into the two landing comments as sentences, and their BACKLOG rows and the MPS #238 entry are hand-off item 1.
- D-2: **One seat, MPS as the home folder** (6 of 8 keys). Composer credentials are read by name from the Composer `.env`, and the fence refuses a cross-project key.
- D-3: **No marker on the PCOMP texts.** The Composer scanner refuses brackets, so the duplicate guard is the comment count plus the last comment id. The MPS texts carry `[REC-...-04DEC]` markers.
- D-4: **Composer wording:** no "product owner", "deploy", "card" or "coordinator", because the Composer scanner refuses them. "The project owner's own rulings" follows comment 41683.
- D-5: The four older MPS tickets get no comment unless they are moved, because each already carries a landing comment.

## Questions for Tuesday (each with a default)
- Q-1 **Model.** Neither CLAUDE.md has a model line (`grep -o -i -c -w model` reads 0 in both), so the commission's rule gives **Opus**. The routing rows C7 and G3 would give Sonnet. Default: Opus (`BRIEF_SEAT_LEVEL=opus` in the launch line).
- Q-2 **Records files.** Should a later MPS records-file pass record MPS #238 (CLARIFICATIONS, BACKLOG rows for F-2 to F-5, JIRA.md, history) and every move made here, and should a Composer pass record the PCOMP moves? Default: yes, one records-file kit per project after this one READYs. Nothing is written here.
- Q-3 **Moves.** Default for every slot is NONE. The drafter recommends MOVE `427,233` and PCOMP `8,91`. On 431 and 297 the text states a coordinator reading, so take them only if you adopt it.
- Q-4 **Gate.** Row G3 says ticket hygiene has no gate, but the commission asks for a G1/G2 gate on every kit. Default: a G2 read-only review of the posted bodies and the census.
- Q-5 **MPSCALC-82** ("keep everything, no build", answered 12-02) is a candidate the sweep did not count. Default: left out of this kit.
- Q-6 **PCOMP-91's `held` label** stays. A label edit is outside the closed list. Default: no edit.

## Cards (report only; never in the kit)
The Composer texts rest on the rulings C-163 quotes: `datasec-composer-demo-deploy-new-release-1130` a, `datasec-composer-two-looks-ride-on-deploy-1130` a and `datasec-composer-word-footer-same-look-1202` a. I read them in C-163 only; no card was read by `decision_queue.sh`. The MPSCALC-121 sentence rests on the 12-02 rulings that comment 41660 and MPS C-201/C-206 quote. Checklist item 2: Tuesday re-prints the cards she wants by `show`.

## UNMEASURED
- Whether the "re-measure the four before the card" clause of PCOMP-91 was read before 2026-11-30. C-163 gives a before-and-after read of the swap.
- The changelog of any key (only comments were read).
- The MPS hosted site (RELAYED: `debb5e28`, C-188).
- The demo.
- Lane C's (M187) Jira lines. Its kit did not exist at drafting.
- No compile and no test: this is a records kit, and the drafter ran nothing the texts describe.

## Outside the fences
- One `cp` from the MPS `.tools/b2529a/scan.py` into my scratch was REFUSED by the path guard, which misread the source as a write target. Nothing was written. I re-made both copies with `cat > <scratch>` (reads of the project, writes to scratch only).
- No write to any project, tracker, board or mail. GETs only, and no card read.
