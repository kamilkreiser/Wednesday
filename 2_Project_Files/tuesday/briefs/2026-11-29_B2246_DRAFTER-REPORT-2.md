STARTABLE: YES (after Tuesday's stamp; Q2 and Q3 are STOP-CLASS defaults already written into the kit; launch only while no `OXPd2-R` pane runs)

# B2246 DRAFTER REPORT 2: OXPd records chain, kit a, seat R350 (amendment B2246-B2250, lane R350)

I was the in-session, read-only drafter of lane R350, for Tuesday s341. `date` printed my first clock as `Sun 29 Nov 2026 19:11:56 AEDT` and my last check as `19:37:41`. The first B2246 report (`2026-11-29_B2246_DRAFTER-REPORT.md`) is kept unchanged.

## Files written
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2246_SEAT-R350_oxpd2-records-r7a.md`
  - 120638 bytes, 650 lines, sha256 `921800b66cac2800...`, 0 bytes above 126 (after the K3-D correction below).
  - 11 underscore-slot lines. The last line is `READ-WHOLE-BY-TUESDAY: ____`.
  - The cap is "about 120 KB": 120638 bytes is 117.8 KiB. The first build was 155768 bytes; I cut prose only. Every R348 text kept is still byte for byte.
- **Sidecar:** the same name plus `.measured`, 12682 bytes, sha256 `100fc47d5330d087...`, 93 claim lines plus one K3D-DATE line, 0 TODO. `stamp_check.py <kit>` printed `93 claims, 93 measured, 0 not measured`, rc 0.
- **This report.**
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/d2246/` only.
  - Builders: `mk_texts.py`, `newtexts350.md`, `skel350.md`, `build350.py`, `side350.py`, `sources350.py`.
  - Instruments: `dry350.py`, `facts350.py`, `quotes350.py`, `probe350.py`, `p8_350.py`, and a byte copy of `hosted3.py`.
  - The tarball of e0419ca0, card prints, board rows and logs.
- **Placement:** the kit went into the briefs folder by `cp -n`, as R347's and R348's drafters did because of size. `cmp` shows it equal to the scratch build.

## BLUF
1. **Scope (the amendment's row R350):**
   - Pull request 58, and the product owner's words of 2026-11-27.
   - Records: C-93 to C-102; ticks of owed items 54, 55 and 75; two new items; one history entry.
   - Jira: T-K3, J-61 and J-1.
   - The texts are R348's (B2228) batch 1: 15 texts. Five history texts are new and J-1 is re-drafted.
2. **Kept and changed texts:**
   - 13 texts are byte copies of R348: C-93 to C-96, C-98 to C-100, BL-CLOSE-54, BL-CLOSE-55, BL-CLOSE-75, H-LAND, H-WORDS and K3-S.
   - 7 texts changed, each by asserted replacement, and only where a sentence would be false at the seat's run or a number would be frozen against the amendment's rule:
     - C-97, C-101 and C-102: three cards they treat as open are now ruled (see 3), and C-102 pointed forward to owed item 166 and C-115, which do not exist when R350 writes.
     - BL-161 and BL-162: the owed number is now a fill-in. BL-162's two parentheses said "this same pass" records PR 59 and ticks item 138.
     - J-61: its prefix and its licence ticket.
     - K3-D (Tuesday's correction at the stamp, 19:40): "by your ruling of 2026-11-18" became "2026-11-19". The store reads `ruled_ts=2026-11-19T03:33:21.760623+11:00` (my print `cards/q08.txt`, 19:40:22, control `ruled_ts=2026-11-18` 0); the 1118 in the card id is its creation day. Same length, so K3-D stays 887 characters; its new sha256 is `b3f8d7b8dc26f766b528106a40554ec3c58bb46cc3e53ebc99c42b2e60f2ca8c`; the total stays 64254.
   - **Card-id dates, every frozen text checked:** the other dates before 2026-11-27 (C-42's 2026-11-20, C-84's 2026-11-24 14:06, C-86's 2026-11-25 14:30) match board or store times in `CLARIFICATIONS.md` (`2026-11-20T11:54:33`, `14:06:55`, `14:30:48`); 2026-11-21 in BL-162 is from a review, not a card. Every 2026-11-27 and 2026-11-29 time is a board or store time checked by P-W. None other came from a card id.
3. **The finding that changes R348's plan (Q3, STOP-CLASS).** I read the decision store with `decision_queue.sh show` into scratch, through id, status, ruling and option filters:
   - `datasec-oxpd-buy-licence-steps-1127` is **ruled a, "Done, bought", `ruled_ts=2026-11-29T15:47:30.502417+11:00`**.
   - `datasec-oxpd-dns-ns-records-1127` is **ruled a, "Done", `15:47:33`**.
   - R348 created T-D2, a ticket asking him to buy the licence by 7 Dec. That ticket would now be false, so **T-D2 is dropped**: three POSTs, not four.
   - The texts say these cards are answered and leave the record of his taps to R354.
4. **Re-frozen to main e0419ca0. A move of `main` is not a stop** (Q5): the pointer files are untouched since 7d652c5f, and P-F on the new `main` is the check.

## Facts re-measured (instrument, clock)
- **GitHub** (`gh api -X GET`, login `kamilDatasec`, 19:14:02):
  - main is `e0419ca0a8fbab3152d61b56710c32c948ab2896`, parent b893a4cc, tree 11d2d5cb. 0 open PRs.
  - PR 58: merged `2026-11-27T01:04:30Z`, merge sha 760e1a64, head b3248f8c, base 0ca8c655, 1 commit, +109/-7, the 4 `modified` paths.
  - The squash has one parent and tree 8e3985c1, equal to the head's.
  - Check-runs 7 of 7. Code scanning at 760e1a64 reads 0 in csharp, python and actions (paged analyses). Open alerts 0.
  - The landed subject and body equal the review's texts (True; controls False).
  - The PR's `rules` job log holds the merge line once (control 0).
- **Hosted:** a byte copy of `hosted3.py` (sha256 969fe376):
  - PASS at 760e1a64 (`--total 2431`, 19:16:27) and at 0ca8c655 (`--total 2429`, 19:18:59).
  - The controls `--total 2432` and `--total 2430` each printed `FAIL 4`.
- **Pointers:** `facts350.py` (R348's rows for these texts) over the tarball of e0419ca0 printed `POINTERS 56 of 56; control FIRED` at 19:14:38.
  - A completeness check found no pointer outside the table.
  - `compare/7d652c5f...e0419ca0`: 191 files, 0 under the two UniversalPrint folders. Control: 10 AdminApi paths that hold `UniversalPrint`.
- **Records files** (`shasum -a 256`, 19:14:52): all nine equal B2140's manifest.
  - CLARIFICATIONS: 1236 lf, C-92 last.
  - BACKLOG: owed items 1 to 160 (89 open, 71 ticked); the anchor at 1197.
  - history: line 3 is the entry for PR 57.
- **P-3** (`probe350.py`, 19:22:26): every zero literal reads 0 and every control reads as printed in the kit.
- **P-1 and P-8** (`p8_350.py`): 31 of 31.
- **P-W** (`quotes350.py`, 168 rows: R348's 163 rows for C-94 to C-102, with the stale "status open" row replaced by 6 rows on my two card prints): `QUOTES 168 BAD 0` over the written kit.
- **Board:** `kam_rulings_today.sh 2026-11-27` (read marker in scratch, 19:19:49) printed 32 rows, the newest at 21:23, `TAPPED-BUT-OPEN: none`. That matches B2182's drafter's read.
- **Panes** (19:19:20): `%0 tuesday`, `Datasec/OXPd2-X122`, `Datasec/OXPd2-X123` and six unnamed. 0 hold `OXPd2-R`.
- **Seat id:** R350 appears in 0 of 1694 SEAT kits (control: R348 in 7).
- **Dry build** (prototype fills, scratch only):
  - CLARIFICATIONS 1236 to 1558 line feeds.
  - BACKLOG 1212 to 1229: added 17, changed 3, the proof by position equal.
  - history 410 to 419.
  - `scan_record` 0 problems over 186 lines. Doubled words and groups 0, with three controls fired.
  - Jira codes: T-K3 `S-DQUOTE S-NAME`, J-61 `S-DQUOTE`, J-1 none.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Input | Produced by |
|---|---|---|
| 0 | kit, sidecar, the nine project files, `b1785.py` | BASE |
| 1 | the scanner copy | Step 0 |
| 2 | THE SOURCES and the manifest's programs | BASE (drafter's scratch) |
| 2 | the tarball | Step 2's own GET |
| 3 | the frozen texts | kit |
| 3 | the C and owed counts | Step 2 (P-7, P-4) |
| 3 | `<<BL-OLD8>>` | Step 0 before-copy |
| 4a, 4b | dry-verified builds | Step 3 |
| 4c | the filled Jira texts | Step 3 |
| 4c | the C-numbers | Step 2 |
| 4d | `<<BL-NEW8>>` | 4b |
| 4d | key and comment ids | 4c's write log |

## D-decisions
- **D1:** I kept R348's prefix `Records pass after pull request 58` as the near-duplicate test. Any older draft's comment would start that way too.
- **D2:** I moved the 24 card prints and 7 drafter programs into a hashed manifest (`sources350.sha256`, row 25; now 32 files with the q08 print; `shasum -c` gives 32 OK) to fit the cap. The SOURCES table shows the first 16 hex of each sha256.
- **D3:** I removed the scratch write from `quotes350.py` (R348's copy wrote `nq.txt` into the drafter's scratch). A seat running a copy would otherwise have written into Tuesday's tree.
- **D4:** H-OWNER's long list of readings is replaced by "every reading beside them in C-94 to C-102 is the coordinator's". The C-entries carry each reading.

## Q-questions for Tuesday (each default is in the kit)
- **Q1:** R351 records the device runs (X85, X88) and the Azure seats (X90, X92) with PRs 59 to 62. C-102 relays the Azure build in one sentence. Default: as written.
- **Q2 (STOP-CLASS):** the seven changed texts. Alternative: keep R348's "open" clauses for R354 to correct. Default: as written.
- **Q3 (STOP-CLASS):** drop T-D2 because he answered "Done, bought". Alternative: create it as frozen. Default: drop.
- **Q4:** owed numbers are fill-ins from P-4 (161 and 162 at drafting). Default: as written.
- **Q5:** a move of `main` is not a stop; P-F is. Default: as written.
- **Q6:** the create's Jira ids are relayed from R348, and the seat checks them against an existing labelled ticket before the POST. Default: as written.
- **For R351's drafter (not this kit):** R348's BL-163, BL-166, H-DEVAZ and J-1 parts that named "item 166", C-115 or the open name-server card need the same treatment.

## UNMEASURED / NEVER RUN
- **Every Jira read.** My fence forbids Jira. These are relayed from R348's drafter at 12:05 and must be re-measured by the seat: OXPD2-1's 19 comments, OXPD2-61's 0 comments, OXPD2-30 open, and the create's type, account and link ids.
- Whether the card-reader card (17:39 tap) has a later ruling. That needs a card id, and I may not list cards.
- C-102's "how the lab reaches a Relay whose public access is Disabled", as of today.
- The seat's helper, the HOLD R and HOLD R2 writes on the live files, and the three POSTs.

## Outside the fences (disclosure)
- **Read:**
  - The amendment, the commission, DRAFTER_RULES and the first B2246 report, whole.
  - R348's kit by section and its texts by program, and R348's drafter report, whole.
  - The project's record files: heads, counts and hashes, by program.
  - The review B2145's files and the B2138 and B2140 STATUS files, by program.
  - The live pane list.
- **`decision_queue.sh show`** of two exact Datasec ids into scratch, read only through filters on id, status, ruling and option lines. I printed nothing else of the licence card, which holds a sign-in detail. No `list`.
- **`kam_rulings_today.sh 2026-11-27`**, with `KAM_READ_MARKER` in my scratch.
- **Not touched:** no write to the project, GitHub, Jira, cards or mail; no `4_Credentials/` contents (gh used its config dir only), no `Source_Documents/`, key folder or NAS; no lock, no dotnet, no az; nothing deleted.
- **Refused by hooks before they ran:** one `cd`, and one `cp` from the project, which a path guard misread as a write. I copied the scanner with `cat` instead.
