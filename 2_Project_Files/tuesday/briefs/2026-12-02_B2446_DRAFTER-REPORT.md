STARTABLE: YES

# B2446 drafter report: kit R382 (OXPd records: the product owner's 10:37 answers, the 11:09 OXPdLib ruling and its failed check, DEV-14 to DEV-19, 03 WP1.6, R07, the design system's history line)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2446_SEAT-R382_oxpd2-records-kam-answers-and-day.md` (338 lines, sha256 `1de9d6d1...` at 12:12 AEDT, before Tuesday's stamp). Sidecar: `....md.measured` (88 lines; `stamp_check.py <kit>` rc 0, 88 of 88 measured). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s360/d2446/` (`measure.py`, `sidecar.py`, `jget.py`, card prints, Jira answers, `dry_*` files).

## BLUF
The kit is startable. It writes 2 C-entries (C-191: the 10:37 message plus his answers document whole, the question texts and the photo reading of the three card readers; C-192: his 11:09 tap on the Q32 card plus the check, which FAILED at TLS, with the follow-up card stated as open). It moves register rows DEV-14 to DEV-19 to APPROVED. That edit follows the register's own form: the section `Approvals, 2026-11-23` did the same for DEV-22 and DEV-23. It replaces 03 line 310 (F-R1) and adds one change-log paragraph. It adds a note under owed item 226 and a new owed item 267 for R07, plus one history entry and one Jira comment on OXPD2-1. It does not rebuild or upload any Word or PDF and does not comment on OXPD2-68. All 18 frozen texts are hashed in THE FROZEN TABLE. The drafter's full dry build in scratch passed every proof, and the project's own scanner (a copy) read 0 problems with all controls fired.

**Decision for Tuesday at the stamp: Q3 (DEV-18).** The question list's own detail for question 38 said "approve all except DEV-18, which waits for its test". His answer `yes but note these so we know` answers the question, which names all six. The default approves all six and states the DEV-18 caveat in the register section. If you read his `yes` as following the recommendation, use alternative A (re-draft).

## Facts re-measured with instruments (drafter, 11:55 to 12:12 AEDT)
- R379 READY `21936db4...`; manifest sha256 equal; the live CLARIFICATIONS `45f1668b`, BACKLOG `1ab1b4c3`, history `edf813fa`, 03 `81d8dfbe`, register `cce9dbf3`, 02 `5bb1759b`: each EQUAL to R379's manifest line (shasum).
- C headings 1 to 190 with no gap; owed items 1 to 266 with `[x]` 99; item 204 is `[x]`; item 226 spans lines 1707 to 1714; item 266 ends at line 2015; history line 3 is R379's heading (program).
- His document: re-running `textutil` on the attached .docx (sha `2ab7183d`) gives text sha `5304f31b`, equal to `answers.txt`. It holds 20 bullets, 17 en dashes and 3 lines with trailing spaces (program).
- THE VERBATIM CHECK: 22 of 22 answer lines, 20 of 20 question lines and the message line are EQUAL. Both controls fired (21 of 22; 0).
- Cards, read by `decision_queue.sh show` of each exact id into scratch, each id read 1 time:
  - `datasec-oxpd-q32-oxpdlib-or-own-client-1202`: ruled a, `2026-12-02T11:09:55.490997+11:00`.
  - `datasec-oxpd-oxpdlib-check-failed-1202`: OPEN (recommends c).
  - `datasec-oxpd-design-system-approval-b-1202`: OPEN.
- X188 STATUS (`344a5353`): `CHECK B2442: FAILS tls` on 2 lines; L01/L02 ended at 11:44:43 and 11:44:48; `callback calls 1`; C02 exit 0; same certificate before and after.
- Gate B2443 VERDICT (`267aee50`): F-R1 is at 03 line 310. Live 03: `| WP1.6 |` reads 1 line (310) and equals DOC-310-OLD; OQ-6 is at line 536; the change log heading is at 643.
- Register: rows DEV-14 to DEV-19 are lines 32 to 37, 8 cells each, status `NEEDS APPROVAL (`03:378`)` in 6 of 6; `APPROVED:` reads 2 lines; its 8 bytes above 126 are all on line 3.
- Jira, by GET with the in-process login:
  - OXPD2-1: Backlog, 25 comments (last 41624), attachments 23991 and 23992.
  - OXPD2-68: Backlog, 1 comment 41626.
  - OXPD2-99999: 404 (control).
- Code repository by `gh api -X GET`: main is `eb3a3efc` (PR 124), with no open PRs. PrintTests.cs at eb3a3efc: R07 at line 120, `--timeout-seconds 2` at 124, `Assert.Single(stub.Seen)` at 128; last changed e39396f9 (2026-11-23).
- Dry build (scratch only):
  - CLARIFICATIONS: headings 1 to 192; `<<CL-Q38>>` = 2475.
  - Register: 75 to 78 line feeds; `APPROVED:` 8 lines.
  - 03: 918 to 920; body `frame or full page, per S4` 0; whole-file 2 (773, 920); `OXPD2-66` 25 to 27.
  - BACKLOG: items 1 to 267, `[x]` 99.
  - History: one heading with the marker.
  - Each whole filled text reads 0 in its live file and 1 in its dry file.
- Names free: R382 0 and B2446 0 in briefs before writing (control R379 3); `.tools` b2446 0. OXPd panes at drafting: only `Datasec/OXPd2-X182`. Ports: none used.

## D-decisions (the drafter's, each in the kit)
- D1: two C-entries in R358's live-board form (Q2).
- D2: the register is edited in the form of its own `Approvals, 2026-11-23` section rather than with a C-entry plus BACKLOG note (Q3; the commission asked me to choose).
- D3: no Word/PDF rebuild. C-82 requires every new version on OXPD2-55, and commission item 6 forbids any Jira write except OXPD2-1 and 68, so this is a note under 226 instead (Q4).
- D4: R07 becomes a new owed item 267, because 204 is ticked (Q5).
- D5: no OXPD2-68 comment (Q6).
- D6: card-reader serial numbers and FCC ids are not copied (Q7).
- D7: a change-log paragraph (CL-310) accompanies the one-line change, following the document's own rule. 03 line 195 (S4, `recorded: frame or full page`) is left and named (Q4).
- D8: the seat cannot read the decision store (R371 precedent). A card ruled mid-run reaches it through an ANSWER or ADDENDUM file that Step 4 lists before the writes.
- D9: the three trailing spaces in his document are dropped and the normalisation is stated in the entry, so the frozen texts survive editors and the stamp.

## Q-questions for Tuesday (defaults are assumed in the kit; full text in the kit's Questions)
- Q1: his verbatim words name a person (the 10:37 message, line Q43). Default: verbatim in C-191 only, as C-80 already does (`Steve` appears 31 times in CLARIFICATIONS). J-1 and the coordinator's text name nobody. That name is not on `scan_record`'s list (scanned 0).
- Q3: DEV-18 (see BLUF). Default: all six.
- Q4: 03 line 310 only, with no Word/PDF. Default: as written.
- Q5: new item 267. Default: as written.
- Q8: not recorded by this kit, outside the closed list: his board words of 09:56, 09:59, 10:02 (OXPD2-68 ruled c), 10:55 to 10:57, and the landings of PRs 122 to 124 (main eb3a3efc; history stops at PR 121). Default: a later records kit records them. H-DS names the design system without a C-number for the 10:02 ruling.
- Also: his answers to Q47 (tokens) and Q48 (admin passwords) may bear on DEV-18 and on the design's token and password lines. C-191 says the entry compares none of them. Default: Tuesday routes that comparison.

## The chain's inputs (each produced by an earlier step or present at BASE)
| step | inputs | from |
|---|---|---|
| 0 | the stamped kit, the project files, the scanner | BASE |
| 1 | helper `b2446.py` (seat writes), scratch copies | Step 0 |
| 2 | SOURCES 1 to 13, pinned files, Jira GETs | BASE |
| 3 | fills.json | Step 2; `<<CL-Q38>>` from Step 3's own dry CLARIFICATIONS |
| 4a | CLARIFICATIONS built in Step 3 | Step 3 |
| 4b | register; needs `<<CL-Q38>>` | 4a (re-computed from the written file) |
| 4c | 03 | Steps 2 and 3 |
| 4d | BACKLOG; needs `<<L310>>`, `<<N1>>` | Step 2 |
| 4e | J-1; needs `<<C-1>>`, `<<C-2>>` | Step 2 |
| 4f | history; needs `<<J1-ID>>` | 4e |

## UNMEASURED
- His board message text and its time 10:37:04 are RELAYED from the coordinator's daily note (line 162); the drafter did not read the board. Tuesday's RULINGS-NEW slot covers this.
- The board time 11:09:35 of his tap is RELAYED. Only the store's `ruled_ts` was measured.
- The photo reading is the coordinator's (KAM-ANSWERS.md). The drafter did not open the photos.
- Whether X182's STATUS keeps its P-R literals until the seat runs: it was WORKING at drafting (row 8 differences are printed, not a STOP; a missing literal is a STOP).
- The seat's own helper and selftest do not exist yet; the drafter compiled or ran no seat code.

## Outside the fences (disclosure)
- I read the project's `4_Credentials/.env` in-process by name only for the Jira GETs (OXPD2-1, 68, 55, 99999) and once for its key names (JIRA_BASE_URL and JIRA_EMAIL present, JIRA_SITE absent). No value was printed or written.
- `gh api -X GET` ran under `GH_CONFIG_DIR=<project>/4_Credentials/.gh-config`, as DRAFTER_RULES rule 4 names. The commission's fence says "never enter 4_Credentials"; this is gh reading its own config. I did not list or open the folder.
- I listed the file names of `1_Project_Definition/Embedded_Design_System_v1/` once (`ls`, 6 names) and opened none of its files.
- `decision_queue.sh show` ran three times on exact Datasec ids into scratch. I never ran `list`.
- I ran `textutil` on the product owner's attachment in `fleet/state/kam_attachments_1202/1037/` (read only) and read lines of today's coordinator daily note.
- Read-only `tmux list-panes`, `lsof` count, `ls` of `.tools` and Briefs.
- I never opened `Source_Documents/` or `3_Access_Keys/` and never touched any WEDNESDAY or FRIDAY tree, scoreboard or `_ledger.md`.
- Writes: only the kit, its `.measured` sidecar, this report and scratch under `fleet/state/s360/d2446/`, including a copy of the project scanner there for scanning.
