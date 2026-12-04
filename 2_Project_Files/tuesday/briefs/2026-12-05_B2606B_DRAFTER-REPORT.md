STARTABLE: yes — kit B2606B (seat R407, MPS records) is re-measured at MPS code main 604358bc (the squash of MPS #241, merged); every text has been scanned clean by MPS's own scanner copy; stamp_check exits 0; every slot is Tuesday's to stamp.

# B2606B DRAFTER REPORT: seat R407, MPS records (sweep lane MR2), commission B2606 lane B

Read-only drafter (Opus). Clocks are from `date`: first 03:32:02, last before this report 03:41:09 AEDT, Sat 2026-12-05. Scratch is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s394/d2606b/`. It holds:
- `jr.py`, a copy of B2581G's Jira reader;
- `mps/`, 13 keys read whole;
- `gh/`, PR 241 and two hosted web logs;
- `raw/`, the files at `604358bc`;
- the pointer check: `pointers.tsv`, `pointers_planted.tsv`, `evid.py`;
- the texts and their check: `texts_src.txt`, `build.py`, `scan.out`, `scan.py`, `jt1.txt`.

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2606B_SEAT-R407_mps-records-121-pr241-and-v4-landing-notes.md`, **44560 bytes**. Its sidecar `.measured` (5726 bytes) has 43 claims, all 43 measured, and `stamp_check.py` gives rc 0. Four-underscore lines: 10 (9 slots plus the last line).

**Reading total:** about 92 kB. That is:
- the kit, 44.6 kB;
- B2582 VERDICT, 11 kB;
- the Findings sections of B2565 and B2579, about 5 kB;
- R397's `jira2561e.py` (13.9 kB) and `post2561e.py` (16.8 kB), read as shapes.

This fits one Opus window with room to spare, so no split is needed.

## Differences from the sweep (my GET wins)
1. **MPSCALC-121: PR 241 has LANDED and fully meets the regression clause.** The sweep says "PR 241 against its regression clause".
   - Merged 2026-12-04T05:43:37Z as squash `604358bc`, which is main now. Head `45f6e983`, trees equal.
   - Checks: 9 of 9 on the head and 8 of 8 on the squash.
   - Both hosted web jobs ran the new mode-000 test green: 263 passed, 17 skipped, 0 failed lines.
   - Review B2582: `GATE B2582-M189: GO`, with Blocker, Major and Minor all 0.
   - The Vitest half was already met (comments 41137 and 41701). The words question was answered (41660, C-201/C-206) and built (#238).
   - So under C-79 the ticket can move. That is slot MOVE-121 (Q-1).
2. **MPSCALC-440's Q4_26 line: nothing to record.**
   - That line can only be met by a measurement with the confidential price book. No records pass opens the book.
   - Comment 41700 already says NOT MEASURED, and no project file or brief since 12-04 measured it (`grep -F Q4_26` over the MPS Briefs of 12-04/05 found only R397's own files).
   - The kit writes nothing on 440 (Q-4). Of the sweep's 9 items, 8 can be written and 1 is named as not written.
3. **Kit B2581G (seat R400) was never launched.** There is no B2581G STATUS in the MPS Briefs folder, and none of its markers is on the board (`REC-LAND-239-434-04DEC` and `REC-DONE-431-04DEC` each 0).
   - This kit reuses its V4 and move texts (V4-LINE sha256 values byte-equal) with new 05DEC markers.
   - It supersedes B2581G for MPSCALC. **Do not launch B2581G.** Its Composer half is lane C's.
4. Everything else is as the sweep says:
   - 434 to 438: Backlog, 0 comments each.
   - 431: Backlog, 1 comment.
   - 297: Backlog, 8 comments.
   - No comment from a human on any key: every comment ends with a bracketed records marker.
   - Board totals: Done 272, not Done 169. `updated >= "2026-12-05"` gives 0 rows.

## What the kit writes (at most 9 comments and 3 moves, MPSCALC only, each behind a slot)
- C121 on MPSCALC-121, plus the move by slot.
- JT-1 on 434: B2575's frozen ruling text, sha `e7ff0d23`, checked by program.
- V4A on 434 and 438, and V4B on 435, 436 and 437. These are landing notes for #239, with #240 on 434 and 438. They never move a ticket.
- C431 and C297, plus moves, only if MOVE-OLD names them.

No value is filled in at run time. All shas, clocks and counts are frozen and were scanned. The one choice is between whole paragraphs, C121-P4-MOVE or C121-P4-STAY.

## Facts re-measured (instrument; control)
- **GitHub, under the MPS `GH_CONFIG_DIR`, with `gh api -X GET`:**
  - PRs 239, 240 and 241: merged, squash shas, single parents, trees equal to their heads, file counts and check runs, as in the kit's CHAIN.
  - `compare` for `ec281cfb`, `c295071b`, `37e43b95`, `56be6107`, `88b8cb93` and `3a029558` against `604358bc`: each ahead with behind 0. Control: an all-zero sha gives 404.
  - Open PRs 0. `pulls/99999` gives 404. Code-scanning and dependabot open alerts: 0 and 0.
- **Hosted web logs, read with `--allow-escape-sequences`:**
  - Bytes: 217842 and 222588.
  - Each holds `Tests  1756 passed (1756)`, `263 passed` and `17 skipped`, plus 1 line for `spec.ts:68:1`.
  - `grep -i -c -E '[0-9]+ failed'` gives 0 (control `[0-9]+ passed` gives 4).
- **Pointers:** `evid.py` at `604358bc` reads `ROWS 8 PASS 8 DIFF 0`. The planted control reads `ROWS 8 PASS 7 DIFF 1`. Each row's last-character mutant reads 0.
- **Test cells:** the new spec has 2 `test(` lines (44 and 68), both at column 1, counted both ways. At `3a029558` it had 1.
- **Jira:** `jr.py` paged every comment of 13 keys. `MPSCALC-99999` gives 404. All 9 markers of THE ROW give 0. Controls `REC-LAND-238-121-04DEC` and `-440-04DEC` give 1 each.
- **Scanner:** a `cat` copy of `<MPS>/.tools/b2529a/scan.py` (sha256 `d21a053d...`, equal to the source). This is the project's own records scanner, not a list of mine.
  - All 11 controls fired.
  - 26 labelled texts, each scanned as written and with underscores read as spaces: 0 hits.
  - My wrapper (double quote, URL, newline, byte above 126, key 442 or higher): 0 hits. Its 4 firing controls fired and its quiet control stayed quiet. The wrapper is marked as the drafter's in the kit.
- **The MPS Done rule:** CLARIFICATIONS line 1727 (`awk NR==1727`), read whole.
- **Panes:** `tmux list-panes -a` at 03:37:26 showed `%0 tuesday`, four `Datasec/OXPd2-X25*` panes and 11 unnamed panes. No MPS pane.

## Chain-step inputs (DRAFTER_RULES, MEASURED LITERALS 4)
| step | inputs | made by |
|---|---|---|
| 0 | the kit (stamped), the scanner source, the `.env` key names | at base |
| 1 | raw files, web logs and Jira reads (READ WHOLE 3 to 5); `pointers.tsv` and `evid.py` copied from the drafter's scratch; the VERDICTs | the GETs of step 1; the scratch at base |
| 2 | marker list (THE ROW), Jira | the kit at base |
| 3 | the Step-0 kit copy, the scanner copy (step 0), the B2575 kit (for the JT-1 check) | steps 0 and 1 |
| 4 | payloads (step 3), slots (the stamp), `snap_before` | step 3 and step 4 itself |
| 5 | `snap_before` and `snap_after`, the request log | step 4 |

## STOP-severity checks run on real output
- C121 check (i) to (vii): each read true on my reads.
- V4 check: the V4-LINE hashes equal B2581G's, and JT-1 equals B2575's sha.
- The 26-label parse: 26 labels, 0 mismatches against `texts_src.txt`, by program.
- Duplicate guard: 0 for every marker, and the controls fired.

## D-decisions (mine)
- **D-1 Jira only.** The kit follows R405's form and writes no records file. The commission's lane row lists Jira keys only. B2604C's MR2 dropped B2580's "MPS root records pass" item. The root records pass is Q-5.
- **D-2 Notes only for 434 to 438.** They get landing notes, not an acceptance reading or a move. This follows the sweep's wording and B2581G's design. Reading every acceptance line against B2565 is a judgement pass of its own (Q-2).
- **D-3 Frozen texts.** I froze #240's fills (time `15:52:05 AEDT`, squash `3a029558...`, checks 9/9 and 8/8), and gave C431 and C297 the date `2026-12-05` and main `604358bc`. That avoids filling anything at run time (the B2589B trap). REFUSE 7 stops the seat if `date +%d%b` is not `05Dec`.
- **D-4 JT-1 kept with its original marker** (`REC-RULING-GROUPSIZE-04DEC`, the ruling's date). It is the stamped build kit's frozen text, quoted from the card through that kit's Stamp S3. No card was read here.

## Q-questions for Tuesday (each with a default)
- **Q-1 MOVE-121:** MOVE, STAY or NONE. Default NONE; I propose **MOVE**. Every line of 121's regression test reads met, review B2582 says GO with no Minor, and there is no red run. That satisfies C-79's three conditions once the slot names it.
- **Q-2 Moving 434 to 438:** no move in this kit (default). A later pass would read each acceptance line against B2565, the C-209 names and #240. Some lines are DERIVED only (B2565 F-4).
- **Q-3 V4-NOTES:** ALL, LANDING or NONE. Default NONE; I propose **ALL**. #239 and #240 have both landed and been reviewed, and JT-1 records the ruling #240 builds.
- **Q-4 MPSCALC-440:** no write (default). Its Q4_26 line needs a measurement kit allowed to read the price book. That is a Kam-adjacent data decision, so it is not drafted here.
- **Q-5 MPS root records pass:** a later kit (default). It would add a C-entry for #238, #239, #240, #241 and the 12-04/12-05 Jira writes, plus the B2565 F-1 roll-forward row and the B2579 F-1 row. The MPS root has `BACKLOG.md`, `JIRA.md` and `history.md` modified but uncommitted (B2529A's appends), and C-210 is the newest entry.
- **Q-6 MOVE-OLD (431, 297):** NONE (default). Nothing new has been measured on either since you kept them open on 12-04 (comment counts unchanged).
- **Q-7 Gate tier:** none (default, per the commission's "no gate for a records-only seat"). C7 still requires you to read THE TEXTS byte for byte before the stamp.

## UNMEASURED
- Whether the CodeQL umbrella check (present on the head, absent on the squash) matters. The squash's four Analyze runs succeeded, and the texts say only "8 of 8 on the squash".
- The flattened ADF read-back shape on MPSCALC. It is RELAYED from R397's STATUS ("flattened body equal").
- Whether any MPS pane opens between drafting and the stamp (REFUSE 6 re-reads it).

## Outside the fences
None.
- I ran only GitHub GETs and Jira GETs under MPS's own credentials, read in-process and never printed.
- No git verbs in any project repo beyond `log`/`status` with `--no-optional-locks`, plus `hash-object` on my own scratch files.
- I made no write in any project, read no card or board, sent no HTTP request to any host, and ran no az, ssh or docker.
- The kit names `decision_queue.sh` and `kam_rulings_today.sh` only as forbidden.

LAST READ: 03:41:09
