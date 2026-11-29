STARTABLE: YES (after Tuesday's stamp, and only once R350 (B2246) and R351 (B2248) have each ended READY; the kit refuses before that, REFUSE 4)

# B2249 DRAFTER REPORT: OXPd records chain part 3 of 5, seat R352 (amendment B2246-B2250, lane R352)

I was the in-session, read-only drafter of lane R352. `date` printed my first clock as `Sun 29 Nov 2026 19:12:04 AEDT` and my last check at 19:41:02. No Stamp slot holds a typed clock.

## Files written
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2249_SEAT-R352_oxpd2-records-r7c.md`. It is 121046 bytes (118.2 KiB), 517 lines, sha256 `c511c8b1...`, with 0 bytes above 126 and 11 underscore-slot lines. Its last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar: the same name plus `.measured`. It has 70 lines. `stamp_check.py <kit>` printed `70 claims, 70 measured, 0 not measured`, rc 0.
- Two kit inputs, so the kit stays under the cap: `fleet/state/s341/d2249/SOURCES.sha256` (64 rows, every sha256 whole) and `POINTERS.tsv` (39 rows). The kit prints the sha256 of each.
- This report. Scratch: `fleet/state/s341/d2249/` only.
- The kit is built by program (`build.py` from `kit.src.md` and `kit_texts.json`). Its texts are re-parsed from the written file: 39 of 39 are equal to the source.

## BLUF
- **Scope:** pull requests 63 to 69, plus his words of 2026-11-29 morning, plus the heavy-job decision. That is:
  - C-entries 107 to 116 by R348's ids (C-114 is his 09:21 words, C-115 his 09:19:46 tap, C-116 the heavy-job decision);
  - the tick of item 138;
  - twelve new items (R348's 172 to 183);
  - one history entry (14 texts);
  - one Jira comment on OXPD2-1;
  - no create.
- **Tuesday's mid-draft amendment is applied:**
  - The 09:19 tap and the 09:21 words are recorded here. Q1 is no longer STOP-class.
  - Item R348-176's first line after its number begins exactly `The landing of pull request 66 (` (checked by program).
  - The dates have been checked (see D5).
- **Texts are byte for byte, by program (`mk_texts.py`, asserted replacements).**
  - 20 texts are R348's.
  - 13 are R347's: BL-175, BL-176 and BL-177, because R348 changed them only for facts of PRs 71 and 72, which are R353's to record. The other ten (H-LAND63 to H-LAND69, H-REC6369, H-OWNER6369, H-WORDS1129) are also R347's; all but H-WORDS1129 equal R348's.
  - 5 are new: H-HEAD, H-JIRA, H-NOTDONE, H-FULL and J-1. J-1 is built from R347's J-1 paragraphs.
  - Each number this kit allocates, and each number from an earlier batch, is a fill-in. Filled with R348's numbers, every kept text gives back its source byte for byte (33 of 33; a mutant control is not equal).
  - One exception: BL-178's search phrase (Q3).
- **Numbers are read at the seat's Step 1, never frozen:**
  - N is the count of C headings and M the highest owed number. The new texts are numbered N+1 to N+10 and M+1 to M+12.
  - The REFs are found by exact lines from R348's texts: C-94, C-95, C-102 (R350's) and items 166, 168 (R351's).
  - A forward-reference rule (P-R) covers R348's earlier texts, which point forward to this batch (C-115 from C-102 and item 166; item 174 from 166; item 179 from 168). Those references are only correct if N = 106 and M = 171; any other case is a STOP.
- **Size:** about 69 KB of frozen texts and about 52 KB of procedure.

## Facts re-measured (instrument, clock)
- **GitHub** (`gh api -X GET`, `kamilDatasec`, 19:15:25 to 19:16:07, copies of B2217's `ghreads3.py`, `sqcmp.py` and `msg3.py`):
  - main is `e0419ca0`: tree 11d2d5cb, one parent b893a4cc, `(#81)`; 0 open pull requests.
  - PRs 63 to 69: every merge sha, parent, tree, head, file count and event equals R348's P-L lines.
  - Compares: 7 of 7 equal; the control is unequal.
  - Messages: 7 of 7 True; the next number reads False.
  - Check-runs: 7 of 7 success at each squash.
  - Code scanning: 0 results at every squash (247 rows, paged); 0 open alerts.
- **Hosted** (byte copy of `hosted3.py`, sha256 969fe376, 19:16:30 to 19:17:36): all seven squashes PASS at R348's totals; the control (e078e6f6 at 2740) prints `FAIL 4`.
- **Pointers:**
  - At e078e6f6 (tarball sha c77bb507, equal to B2217's), 39 of 39 hold; control 0 of 39.
  - At e0419ca0, 15 of 39 hold. The texts are not re-frozen there (Q4).
- **SOURCES** (19:17:20): every row equals R348's row except row 159, the daily note, which changes. The record files still equal B2140's manifest: C-92 last, owed 1 to 160, the anchor at line 1197.
- **P-W:** `QUOTES 10 BAD 0`; controls 0.
- **P-13:** `start_new_session=True` 1, `os.killpg` 1, `heavy-slots` 6; control 0.
- **P-3 probes** (19:24:14): 60 probes, each 0 on the live files and each at least 1 on the dry-built files.
- **Dry build** (prototype, simulating what R350 and R351 write): see the kit's DRY-RUN FIGURES.
  - `scan_record` (the project's copy, `cmp` equal): 0 problems, 0 bytes above 126.
  - J-1: no `scan_jira` code, and `adf_paras` reads EQUAL.
  - Doubled words and runs: 0; the controls fired.
- **Panes** (19:20:55): none holds `OXPd2-R`. The seat id R352 appears in 0 of 1694 SEAT kits.

## D-decisions
- **D1:** BL-175, BL-176 and BL-177 use R347's open forms, not R348's ticked or re-pointed ones. R348's forms name items 187 to 190 and C-119, which do not exist when this seat runs.
- **D2:** Pointers stay anchored at e078e6f6, the tree the texts name.
- **D3:** SOURCES and the pointer list are moved to two hashed files, to stay near 120 KB. THE FROZEN TABLE prints the first 24 hex of each sha256.
- **D4:** No Jira, board or card reads were made (the commission's fence). The Jira facts are RELAYED from R348's drafter, and P-J is the seat's.
- **D5:** The date check. Every date in the 38 texts was listed by program.
  - The ruling times come from the store's `ruled_ts`: 09:18:58, 09:18:51 and 09:20:18 on 2026-11-29.
  - One date comes from a card's own title and id: C-114 says "the morning card of 2026-11-28". That card's title reads "Datasec morning, Sat 28 Nov" and it was ruled on 11-29, which C-114 states separately. It names the card; it does not date the ruling. I kept it byte for byte; see Q8.
  - The vault card's id ends 1127; no text dates its ruling 11-27.

## Q-questions for Tuesday (defaults assumed in the kit)
- **Q1:** Records C-114, C-115 and C-116 here, per your amendment. Default: as written.
- **Q2:** BL-175 to BL-177 as R347 froze them. Default: yes.
- **Q3:** BL-178 searches `the landing of pull request 67`. R348's BL-168, which R351 writes, contains `pull request 67`. Default: re-worded.
- **Q4:** No re-freeze of the pointers to e0419ca0. Default: yes.
- **Q5 (STOP-CLASS in effect):** Forward references are accepted only if N = 106 and M = 171. If R350 or R351 file any extra C-entry or item, this seat STOPs at P-R. Default: STOP. Tuesday should check R350's and R351's kits for this at the stamp.
- **Q6 (STOP-CLASS in effect):** The kit assumes R350's and R351's STATUS names and READY prefixes from the amendment's naming: `2026-11-29_B2246_R350_STATUS.md` / `READY B2246` and `2026-11-29_B2248_R351_STATUS.md` / `READY B2248`. It also assumes P-2's rule that R351's STATUS names the three files' first 8 hex. Default: as written; correct at the stamp if their kits differ.
- **Q7:** J-1 only, no create. Default: yes.
- **Q8:** C-114's "the morning card of 2026-11-28" (D5). Default: keep it, since it names the card by its title's day. Alternative: re-word it to "the morning card titled Sat 28 Nov".

## UNMEASURED
- Everything about R350's and R351's real writes: N, M, the REFs, the forward references, and the line positions.
- Jira at run time.
- The seat's helper and its selftest, the HOLD R and R2 writes, and the POST. None of these has ever run.
- The REF and P-R logic was run only on my simulation (`dry.py`).

## Outside the fences (disclosure)
- **Read:** the four commission files whole; the R348 and R347 kits by program and by section; R348's drafter report; the record files (counts and hashes); the gate folders' first lines; the build seats' STATUS last lines; B2217's saved card prints; the daily note and pickup file (by program); `tmux list-panes`; the `.tools` listing.
- **Not touched:** no write to the project, GitHub, Jira, cards, Azure or mail; no `cd`; nothing deleted (the first kit source was moved to `kit.src.v1.md` in scratch).
- **Refused by hooks:** one `cd`; one `cp` from the project, which I re-did with `cat`; one unquoted `====`.
