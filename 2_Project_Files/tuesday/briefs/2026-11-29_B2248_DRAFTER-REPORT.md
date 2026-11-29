STARTABLE: YES (after Tuesday's stamp, and only once R350's STATUS ends `READY B2246:`; Q5 and Q7 are STOP-CLASS only if R350's kit is re-drafted before its stamp)

# B2248 DRAFTER REPORT: OXPd records chain, kit b, seat R351 (amendment B2246-B2250, lane R351)

I was the in-session, read-only drafter of lane R351 for Tuesday s341. `date` printed my first clock as `Sun 29 Nov 2026 19:12:00 AEDT` and my last as `19:44:15`. No Stamp slot holds a typed clock.

## Files written
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2248_SEAT-R351_oxpd2-records-r7b.md`. It is 120241 bytes (117.4 KiB; R350's shipped at 120468), 479 lines, sha256 `01fb6c0ddc6adb12...`, with 0 bytes above 126. It has 11 underscore-slot lines, and the last line is `READ-WHOLE-BY-TUESDAY: ____`. The first build was 139991 bytes; I cut prose only.
- **Sidecar:** the same name plus `.measured`. It is 16706 bytes, sha256 `9f56391f7cb926da...`, 103 lines, 0 TODO. `stamp_check.py <kit>` printed `103 claims, 103 measured, 0 not measured`, rc 0. Twelve of the claims are false picks (prose between two code spans), and the sidecar says so.
- **This report.**
- **Scratch:** only `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/d2248/`. The kit is built by `py/build.py` from `kit.src.md` and `mine/*.txt` (texts by `py/mk_texts.py`, asserted replacements). The instruments are `ghreads.py`, `ptr.py`, `seatchk.py`, `anchors.py`, `probe.py`, `sources.py`, `sim_r350.py`, `proto.py`, `p2.py` and `side.py`, plus a byte copy of `hosted3.py`, three tarballs and two card prints.

## BLUF
1. **Scope:** pull requests 59 to 62, and the device runs (X85, X88) and Azure build (X90, X92) of 2026-11-27, which is the B2246 drafter's batch table. The kit makes four C-entries, two ticks (118 and 121), two evidence lines (103 and 137), nine new items, one history entry, and ONE Jira comment on OXPD2-1. It creates no Jira issue.
2. **Texts:** there are 31. 10 are R348's byte for byte (sha256 equal to R348's FROZEN TABLE). 14 changed by asserted replacement. 7 are new: H-HEAD, H-REC59, H-JIRA, H-OWNER59, H-NOTDONE, H-FULL and J-1. The changes:
   - Every new owed number is a fill-in (`<<N163>>` to `<<N171>>` = H+1 to H+9, read at P-4).
   - BL-165 drops "ticked by this pass" for item 138 (that tick is R352's). It also drops the BACKLOG half of its search claim, because R350's own lines hold `pull request 59` and `7d652c5f`.
   - BL-166 drops `(owed item 174)` and `C-<<C-115>>`, which do not exist when R351 writes. **It also says the name-server card is answered and leaves his tap to a later pass** (your 19:39 amendment).
   - BL-168 takes B2201's form, without R348's forward references to item 179 and to later reviews.
3. **R350's numbers are never frozen.** The seat reads N (C-headings) and H (owed) at its run. It finds R350's `<<C-94>>`, `<<C-95>>` and `<<C-102>>` by first-line fingerprints. I checked these against R350's kit as drafted (`8f0141dd...`): each starts exactly one of its 27 texts.
4. **Dry run on a stand-in built from R350's real kit texts:** every proof passed. CLARIFICATIONS goes 1558 to 1590, BACKLOG 1229 to 1296 (+67, 2 changed), history 414 to 428. Over 108 lines, `scan_record` found 0 problems and the doubled-word checks found 0 (controls fired). `scan_jira` found nothing in J-1. The P-3 probes over the stand-in hit 0 times.

## Facts re-measured (instrument, clock)
- **GitHub** (`gh api -X GET`, login `kamilDatasec`, 19:15:37 to 19:28:03):
  - main is e0419ca0 (tree 11d2d5cb, parent b893a4cc), with 0 open PRs.
  - For PRs 59 to 62 the merged_at, squash, head, base, commit counts, file counts, +/-, parents and trees all match R348's texts. PR 62's head tree is 8efffe15 and its squash tree is aa53e949, as its text explains.
  - Check-runs were 7 of 7 on each. Code scanning showed 0 results in 12 analyses, and there are 0 open alerts.
  - The landed subjects equal `squash-subject.txt` with `#PRNUM` filled (control False), and the bodies equal `squash-body.txt`.
- **Hosted** (byte copy of `hosted3.py`, 19:26:37 to 19:27:23): PASS at 760e1a64/2431, 7d652c5f/2433, 0ee3b091/2445, cf224e1f/2488 and d9f89115/2539. The control at 2540 gave `FAIL 4`.
- **Pointers** (`ptr.py`, three tarballs): 52 of 52 hold at their named commit, and the control fired. At e0419ca0, 50 of 52 hold:
  - `Oxpd1Client.cs:49` has moved to `:58` (kept; Q6).
  - **`MyDriveBrowser.cs:87`'s `$` pattern is gone: PR 74 (171e1be4) made it `\z`.** The item filed from BL-168 is therefore met by 74. It is filed open, and R353 should tick it (Q3).
- **Sources** (`seatchk.py`, 19:19:04): 141 literal checks of R348's P-8 to P-14 over the four gate folders and nine seat STATUS files found 0 differing, and the control fired. Their sha prefixes equal R348's. The kit now checks these sources by sha256 equality.
- **Records files:** all three are unchanged since B2140 (`04f77946`, `74800003`, `85b66031`). History's tail from line 3 has sha `d528d4b7...` (148481 bytes).
- **Cards** (`decision_queue.sh show` of two exact ids, field filter, 19:39:13): the licence-purchase card is ruled a at 15:47:30, and the name-server card is ruled a at 15:47:33. Your message said 15:38; the store says 15:47.
- **Panes** (19:28:03): `Datasec/OXPd2-X122` and `Datasec/OXPd2-X123`. No pane name holds `OXPd2-R`.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Input | Produced by |
|---|---|---|
| 0 | kit, sidecar, the four record files, `b1785.py`, `hosted3.py` | BASE |
| 1 | the scanner copy | Step 0 |
| 2 | R350's STATUS READY line and its sha prints | R350 (P-0, P-2 d) |
| 2 | the tarballs, hosted logs, Jira GETs | Step 2's own reads |
| 3 | N, H and the three R350 numbers | Step 2 (P-4, P-7) |
| 3 | `<<BL-OLD8>>` | Step 0 before-copy |
| 4a, 4b | dry-verified builds | Step 3 |
| 4c | filled J-1 | Step 3 |
| 4d | `<<BL-NEW8>>`, `<<CMT-1>>` | 4b, 4c's write log |

## D-decisions
- **D1:** A move of `main` is named in STATUS but does not stop the seat (Q9). The records name only immutable landing commits.
- **D2:** I replaced R348's long P-8 to P-14 literal lists with source sha equality to fit the cap. The literals are in my scratch `seatchk.py`.
- **D3:** The stand-in was first built from R348's batch-1 texts, then rebuilt from R350's real kit texts once that kit appeared at 19:36. All the figures in the kit come from the second build.

## Q-questions for Tuesday (each default is already written into the kit)
- **Q1:** this kit records the device runs and the Azure build (R350's report agrees). Default: as written.
- **Q2:** BL-166 without the C-115 and 174 references, with the name-server card said answered. Default: as written.
- **Q3:** BL-168 is in B2201's form and filed OPEN although PR 74 met it. Default: as written, and **R353's drafter ticks it.** Alternative: file it ticked here.
- **Q4:** the two clauses changed in BL-165. Default: as written.
- **Q5 (STOP-CLASS only if R350's kit changes):** no P-3 or P-J phrase stands in R350's kit texts as drafted. Default: as measured; a hit at the seat's run is a STOP.
- **Q6:** BL-CLOSE-121 keeps `:49` at its named commit. Default: as written.
- **Q7 (STOP-CLASS only if R350's kit changes):** the fingerprints. Default: slot C-FINGERPRINTS `as printed`.
- **Q8:** the history entry goes above R350's, and there is one POST. Default: as written.
- **Q9:** a move of `main` is not a stop. Default: as written.
- **Q10:** J-1 leaves out the vault and his words. Default: as written.
- **Q11:** the two cards ruled on 2026-11-29 are said answered, and their taps are left to R354. No licence ticket. Default: as written.
- **Q12 (your chain constraint, from R352's Q5 and Q6):** the kit adds exactly C-103 to C-106 and items 163 to 171. P-4 now STOPS unless H = 162, and P-7 unless N = 102. With N = 106 and M = 171 filled, my texts hold 0 forward references (C above 106, item above 171), so R352's P-R reads none of its four. BL-166's and BL-168's first lines after the number equal R348's, which is how R352 finds them. STATUS `2026-11-29_B2248_R351_STATUS.md`; READY begins `READY B2248:`; Step 5 prints each record file's full sha256 after the writes (R352's P-2 looks for the first 8 hex). P-0 refuses unless R350's last line begins `READY B2246:`. R352's own Q3 (it re-words BL-178 because R348's BL-168 names `pull request 67`) is now unnecessary: my BL-168, in B2201's form, does not name 67. Its re-wording is harmless. Default: as written.

## UNMEASURED / NEVER RUN
- **Every Jira read.** My fences bar Jira. The 18 phrase searches, OXPD2-1's snapshot and comment ids are relayed from R348's drafter (12:05) and are measured first by the seat.
- **R350's real output:** its STATUS, its sha prints and its entries do not exist yet. The stand-in is a test input only.
- **The seat's side:** its helper, its fences, HOLD R and R2 on live files, and the one POST.

## Outside the fences (disclosure)
- **Read:**
  - the commission, the amendment, DRAFTER_RULES, both B2246 reports and R348's report, whole;
  - R348's, R345's, R347's and R350's kits by section and their texts by program;
  - the four gate folders and nine seat STATUS files, by program (counts, first and last lines);
  - the record files (heads, counts, hashes), the project `CLAUDE.md` line 7 and the header of `b1785.py`;
  - the earlier drafters' hosted outputs in s336, s337 and s339 (read only);
  - the pane list.
- **Cards:** `decision_queue.sh show` of two exact Datasec ids, as your 19:39 amendment asked; no `list`. My first filter printed the cards' option text, which holds a billing sign-in name and a registrar name. I copied neither into the kit or this report.
- **Not touched:** no write outside my two files, the sidecar and my scratch. Nothing was written to the project, GitHub, Jira, cards or mail. No `4_Credentials/` contents, `Source_Documents/`, key folder or NAS. No lock, dotnet or az. Nothing deleted: the first sidecar skeleton was moved to scratch `old_measured_init.txt`.
- **Refused by hooks:** one `cd`, one `$S/..` redirect and one unscoped glob grep, each before it ran.
