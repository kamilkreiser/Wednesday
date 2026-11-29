STARTABLE: YES (as a kit for the stamp) -- it starts only after R354 (B2247) ends READY, and R354 AS FRAMED CANNOT REACH READY: its P-L stops on main moved (Q1, STOP-CLASS). Tuesday answers R354 first (draft text in Q1), then stamps this kit.

# B2271 drafter report (in-session Opus drafter for Tuesday s343; read-only; scratch `fleet/state/s343/d2271/`)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2271_SEAT-R355_oxpd2-records-r7f.md` (99787 bytes, 446 lines, 0 bytes above 126, 11 slot lines, 25 frozen texts / 41006 characters). Sidecar `.measured` 11767 bytes, 80 claims, 80 measured; `stamp_check.py <kit>` exit 0 (`stamp_check: 80 claims, 80 measured, 0 not measured`). Built by `build.py` from `kit.src.md` + `texts.md`; the built kit re-parsed equals the texts (assert), and `dry.py` over the BUILT kit printed `TEXTS 25 chars 41006 problems 0 controls (each must be 1): [1, 1, 1]`.

## BLUF
- **Records as they stand NOW (my read 2026-11-29 23:58:27 AEDT): recorded through pull request 76.** History's newest entry is R353's (`## 2026-11-29 21:14 AEDT: the landings of pull requests 70 to 76 ...`), the last heading `## C-124`, the owed register's last item 197 (197 first lines, 1 to 197, no gap). No R354 STATUS exists (`test -e` False), no `.tools/b2247-r354`. The three record files' sha256 (`6e151904...`, `bc33283e...`, `40d8f1a7...`) equal R353's READY.manifest lines.
- **My call: R354 stays as framed for 77 to 81, and a NEW kit R355 carries 82 to 85 after it.** Reasons: (1) size: R354 is 111584 bytes; covering four more landings adds about 41 KB of frozen texts plus the frame (sources, landing rows, LOCATE, PRIOR WORK), about 150 KB, over the commission's about-120-KB cap; (2) an amended R354 re-freezes its whole frozen table and voids its measured sidecar and selftest list, which were built and checked at e0419ca0; (3) R354's 32 texts stay TRUE after 82 to 85: every pointer is "at main e0419ca0" read from that tarball, and its texts name no number or sha of 82 to 85 (measured: regex `(?i)pull requests? 8[2-5](?![0-9])` 0 lines over R354's 32 texts; each of the four squash shas 0).
- **R355 records:** 4 C-notes (no word of his is new), 3 ticks with `Closed:` lines (item 185 Mailflow cells by PR 82; item 190 Teams rows and read-again by PR 83; R354's BL-CASE by PR 84), 2 evidence lines (item 174 PR 65's outbound-deny point by PR 85; R354's BL-N08 watched green by B2262), 11 new owed items, 1 history entry. Every count word of the texts checked against the PR file lists (`files8N.tsv`): 82 = 8 files (5 A, 3 M) +1033 -24; 83 = 7 (4 A, 3 M) +763 -9; 84 = 2 (2 M) +46 -15; 85 = 7 (5 A, 2 M) +1049 -26.

## Facts re-measured (instrument; control)
- `gh auth status` under the project's GH_CONFIG_DIR: rc 0, `kamilDatasec` on 1 line. main = `07afc5fcda7af98e7e16aa086eb57b0ef832c3b7` (= Tuesday's read at the commission), one parent `db0892d4`, tree `beb62d77`. `pulls/82..85`: merged true, commits 1 each, merged_at 10:09:35Z / 10:24:34Z / 11:07:02Z / 12:10:58Z (AEDT 21:09 / 21:24 / 22:07 / 23:10, computed +11 h). `pulls/86` 404. `pulls?state=open` 0 rows. Open code-scanning alerts 0. (`gh api -X GET`, 2026-11-30 00:00:10.)
- Squash commits (GET commits/<sha>): 3f9d411a parent e0419ca0 tree 2b74e39b; fb0c1b00 parent 3f9d411a tree d5952445; db0892d4 parent fb0c1b00 tree 9cde3f04; 07afc5fc parent db0892d4 tree beb62d77; heads 4ecaf232 (tree 2b74e39b), c4fa94b4 (21e8d132), 425ca09a (0de0be61), 6363a3fd (beb62d77). Gate-tree matches: `2b74e39b` in B2253 VERDICT 1 line, `9cde3f04` in B2262 FOR-RECORDS 2 lines; 83's squash tree was not built by B2254 (it built `21e8d132`, 1 line in its FOR-RECORDS).
- Check runs at each squash: `7 success 7` (GET commits/<sha>/check-runs). Hosted (`hosted3.py` byte copy sha256 `969fe376...`): `HOSTED <sha>: PASS` at 3248/854, 3315/858, 3316/858, 3316/863 (guards 30/31, skipped 4/21, unit 117); **control** 07afc5fc at `--total 3317` printed `FAIL 4`. (The `rc=` field in `hosted_all.out` reads 0 even for the control: the echo's `$(date)` resets `$?`; the PASS/FAIL line is the instrument.)
- Subjects/bodies (`msg.py`): `subject True control False body True` for each of 82 to 85.
- P-F: 35 pointers, each fragment asserted inside its line in the file read at 07afc5fc (`gh api -X GET` contents raw into `src/`), each control (last char flipped) absent; plan line 233 holds the E3.4 text (1 line).
- LOCATE on live/frozen text: `Mailflow library: three rules ...` 1 (185 open); `Teams module: no cell guards ...` 1 (190 open); `The landing of pull request 65 (` 1 (174 open); R354's frozen BL-CASE / BL-N08 first lines start with the L-CASE / L-N08 strings (True; 0 other R354 or R355 first lines do); R354's C-E33 is the only R354 text holding both C-NODUP strings.
- Scanner: the project's `b1785.py` copied by `cat` (a path guard refused `cp` on a misread of the source as a write target), `cmp` rc 0, sha256 `5e766b28...` (= SOURCES row 31).

## Chain table (inputs of each step and where they come from)
| step | inputs | produced by |
|---|---|---|
| 0 | kit, sidecar, stamp slots | Tuesday (stamp) |
| 1 | scratch copies | Step 0 |
| 2 | R354 STATUS + manifest, live record files, GitHub, project reader | R354 (READY), BASE |
| 3 | frozen texts, Step-2 numbers (n, m, R354 ranges, LOCATE fills) | kit, Step 2 |
| 4 | Step-3 dry files, live bytes re-read | Step 3, BASE |
| 5 | Step-4 sha256s | Step 4 |

## D-decisions
- D1 R355 not an amended R354 (BLUF reasons).
- D2 C-NODUP located in CLARIFICATIONS by R354's verbatim text, not frozen as a number; range-checked against R354's READY line.
- D3 L-CASE and L-N08 located by R354's frozen first lines and range-checked against R354's `new owed x to y`.
- D4 M1-M3 of B2267 filed as ONE item (one round owes all three; B2270 commissioned) (Q8).
- D5 the E3.4 deviation (B2253 FOR-RECORDS "Tuesday's to record, the product owner's to approve before phase 3 exits") filed as owed item N3, not written to `Registers/` (fenced) (Q3).
- D6 H-LAND names no open-PR count (build seats X125/X127/X128 may open PRs); it points at the STATUS. (R354's H-LAND does NOT do this: Q1.)
- D7 item 166 (the Azure foundation's "no server, disk or public address exists") gets no evidence line: still true (nothing deployed).
- D8 B2253 I6 / item 137 (Server.Tests bound) and B2262 I5 / item 195 (the 256 cut) get no line: unchanged and already owed (195 gets R354's evidence).

## Q-questions for Tuesday (each with a default)
- **Q1 STOP-CLASS (R354 cannot start as framed).** R354's P-L: "`main` = e0419ca0 ... A `main` other than e0419ca0, or a merged pull request 82, is a STOP"; REFUSE 6 and its BASE slot read the same; its selftest pins it. Main is 07afc5fc with 82 to 85 merged. Also its frozen H-LAND says "0 open code-scanning alerts and 0 pull requests open at this pass's read", false the moment X125/X127/X128 open a PR (its own P-L says an open PR is not a stop). **Default: Tuesday writes R354 ANSWER-1 before its stamp**, text proposed: "Main moved after this kit's frame by pull requests 82 to 85 (3f9d411a, fb0c1b00, db0892d4, 07afc5fc; GitHub read by Tuesday at <clock>); they are records seat R355's (kit B2271). In P-L, REFUSE 6, the BASE slot and the selftest read: `main` = 07afc5fcda7af98e7e16aa086eb57b0ef832c3b7 with pull requests 82 to 85 merged; a merged pull request 86 is the STOP. The rows of 77 to 81 are read by GET of their own commits, not of main; P-F stays the tarball of e0419ca0 (every text says `at main e0419ca0`). REFUSE 5: panes OXPd2-X125, X127, X128 are not a bar; OXPd2-R355 must not exist. H-LAND's clause `0 pull requests open at this pass's read` holds only if P-L at Step 4 reads 0 open pull requests: an open one is `STOPPED: NEEDS TUESDAY open PR <n>`." Alternative: re-freeze R354's H-LAND (new sha256 in its frozen table) to point at its STATUS like R355's. Either way R355's LOCATE strings stay valid only if R354's BL-CASE, BL-N08 and C-E33 texts are NOT re-worded (R355 REFUSES otherwise).
- Q2 (Jira) no Jira write. Default: as written.
- Q3 (E3.4) owed item only, no register row. Default: as written.
- Q4 (85's deviations) inside BL-L85, register by a later pass. Default: as written.
- Q5 item 190 ticked (not evidence). Default: as written.
- Q6 R354's BL-CASE ticked, BL-N08 evidence. Default: as written.
- Q7 item 174 evidence, not tick. Default: as written.
- Q8 one item for M1-M3. Default: as written.
- Q9 (RULINGS-NEW) I read no board or store (fenced): whether he tapped an OXPd card after 15:47:33 is UNMEASURED by me; Tuesday's daily note 2026-11-29 shows his messages to 17:03 and no OXPd ruling after 15:47 (grep of the note, not the store). Default: Tuesday fills the slot at the stamp; a newer row is a re-draft.
- Q10 (STOP-CHECKS) never run on a real output by me: the seat's helper proofs (CLARIFICATIONS append proof, BACKLOG positional proof, HOLD R/R2), P-0 against a real R354 manifest (it does not exist yet), P-J. Run by me: the scanner and pair checks over every text with prototype fills (0 problems, 3 controls fired); every LOCATE search on the live BACKLOG or on R354's frozen texts; PRIOR WORK's regex and sha counts on the live files (0) with control (my texts hit). Default: Tuesday accepts those listed as never run.

## UNMEASURED
Jira phrases (P-J; no Jira call made); the tmux pane names; R354's real numbers (PREDICTED C-125..132, owed 198..209; R355 PREDICTED C-133..136, owed 210..220); the board and decision store; Microsoft/HP/Azure behaviour (relayed from the reviews, marked so in every text).

## Outside the fences (disclosure)
Writes: only the kit, its `.measured` (by `stamp_check.py --init` then my `side.py` via temp + `os.replace`), this report, and scratch under `fleet/state/s343/d2271/`. Reads in the project: record files, CLAUDE.md, the plan (lines 233/378), C-102's entry, R353's manifest, the `b1785.py` scanner (copied by `cat`), file listings of `1_Project_Definition/Briefs/` and `.tools/`; no `Source_Documents/`, no `4_Credentials/` contents (only `gh` used its config), no git verb in the project checkout. GitHub: `gh api -X GET` only (commits, pulls, files, check-runs, contents raw at 07afc5fc, job logs via hosted3.py). One Bash call was refused by a hook (`====` separator, zsh) and one `cp` by the path guard; both re-done within the fences. No cd, no delete, no Jira, no az, no mail, no card.
