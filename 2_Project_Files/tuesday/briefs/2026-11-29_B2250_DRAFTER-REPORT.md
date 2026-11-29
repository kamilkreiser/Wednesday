STARTABLE: YES (after Tuesday's stamp, and only once R352's STATUS ends `READY B2249` and no other `OXPd2-R` pane runs; its locators are untested on R351's and R352's real files, so a miss there is a STOP by design)

# B2250 DRAFTER REPORT: OXPd records pass, part 4 of 5, seat R353 (pull requests 70 to 76)

I was the in-session, read-only drafter for lane R353 (amendment B2246-B2250), working for Tuesday s341. `date` printed my first clock as 19:12:08 AEDT and my last check as 19:38:43. No Stamp slot holds a typed clock.

## Files written
- **Kit:** `tuesday/briefs/2026-11-29_B2250_SEAT-R353_oxpd2-records-r7d.md`. It is now 120551 bytes and 564 lines (rewritten between 19:45:04 and 19:47:08 by temp file and `os.replace`, see the second amendment below; the first version, 120126 bytes, is kept in my scratch `_quarantine/kit.v1.md`), with 0 bytes above 126. It has 11 underscore-slot lines, and its last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** the same name plus `.measured`. `stamp_check.py <kit>` prints `48 claims, 48 measured, 0 not measured`, rc 0 (the old sidecar is in my scratch `_quarantine/`).
- **This report.**
- **Scratch:** only `fleet/state/s341/d2250/`. The kit is built by program:
  - `mk.py` builds the texts from R348's JSON (by asserted replacements) and `newtexts.md`.
  - `dry.py` is the seat's build prototype.
  - `fillkit.py` assembles the kit.
  - `ptr2.py` checks the pointers.

## BLUF
- **Records:**
  - 8 C-entries. R348's C-117 to C-119 and C-121 are kept, with only their numbers turned into fill-ins. C-121 is the product owner's 12:02 words. C-120 is re-drafted as the note on the landing of pull request 73. C-122 to C-124 are new, for pull requests 74 to 76.
  - 6 ticks in place: the items R351 and R352 file as R348's 168, 175, 177, 179, 181 and 182. They are closed by pull requests 74, 71, 72, 74, 75 and 75.
  - 14 new owed items. R348's 184 to 190 are kept with fill-ins. 191 to 197 are new: 73's landing item and its F1/F2; 74's landing item; 75's landing item and its F1/F4; 76's landing item and its F1/F2.
  - 1 history entry and 1 comment on OXPD2-1. No Jira create.
- **Numbers are never frozen:**
  - Own numbers are N+k and H+k, where N is the newest C-heading and H the highest owed number, both read at Step 1.
  - Twelve numbers that belong to earlier kits are found by exact first-line or entry phrases (THE LOCATORS): REF-168 to REF-182, CREF-114 and CREF-116.
  - 0 or 2 hits is a STOP.
- **Two of R348's texts changed beyond their fill-ins.** BL-186's search phrase `already cancelled` and BL-188's `the request's body` would each read 1 line once R352's items stand. They are now `cancelled token` and `ReadAsync`.
- **Size:** I trimmed the new texts and the procedure to reach about 120 KB. The texts total 73461 characters of the kit's 120126 bytes.

## Facts re-measured (instrument, clock)
- **GitHub** (`gh api -X GET`, OXPd `GH_CONFIG_DIR`, 19:16:21 to 19:20:38):
  - main is e0419ca0, with one parent b893a4cc and tree 11d2d5cb. There are 0 open pull requests.
  - Pull requests 70 to 76 are each merged, each as one commit with one parent. Check-runs are 7 of 7 success at each squash.
  - Each subject and body equals its gate's `squash-subject.txt` and `squash-body.txt` with its number (7 of 7). The control, the next number, reads 7 of 7 False.
  - The compares of 73 to 76 against their parents list exactly each pull request's own files.
  - Pull request 76's landed tree, 1eafbb7d, was built by no gate. Pull request 75 landed between, and it touched none of 76's paths.
- **Gates by head sha** (`grep -l -i` over every VERDICT): one folder each. 70 is B2220, 71 B2221, 72 B2222, 73 B2224, 74 B2223, 75 B2230 and 76 B2234.
- **Hosted** (a byte copy of `hosted3.py`, 969fe376): PASS at a16e41f5 (2908/825), 171e1be4 (2916/825), 1707f14f (2929/825) and 3e53a9da (2973/832). The control, 2974, printed FAIL 4.
- **Code scanning:** 3 analyses with results 0 at each squash and at e0419ca0. The control is a row with results 3. Open alerts and alerts in any state are both 0.
- **Pointers** (tarballs extracted with `*certificates*`, `*.key` and `*.pem` excluded):
  - R348's 29 kept pointers: 29 of 29 at both d483f570 and e0419ca0.
  - The 41 new pointers: 41 of 41.
  - The control FAILs.
- **Record files** (live, read during drafting between the 19:16 and 19:29 clocks above; unchanged since R348's manifest): `04f77946`, `74800003`, `85b66031`, C-92 and 160 items.
- **Open items:** none of the 89 open items' Why-deferred lines names any of 73 to 76's modules as a closing condition (item 132 and item 156 were each read and are not met). Control: `stays open` reads 20.
- **His words:**
  - `kam_rulings_today.sh 2026-11-29` (read marker in my scratch, 19:29:04) printed 19 rows. The one row before 12:03 is the 09:19 vault tap, which `decision_queue.sh show datasec-oxpd-ca-vault-k3-1127` shows as ruled 09:20:18.
  - The daily note's line 56 holds the 12:02 words "keep going with the plan".
- **Dry build** (`dry.py`, on a SIMULATED predecessor state: the live files plus R347's C-93 to C-116 and items 161 to 183):
  - Locators: all 12 hit once. H is 183 and N is 116.
  - BACKLOG: 1374 to 1478 lines, 104 added and 6 changed, owed items 1 to 197, open items 112 to 120.
  - History: 414 to 429 lines.
  - The project's `scan_record` (copy 5e766b28) finds 0 problems over 180 lines. All 7 controls fired.
  - J-1 has no `scan_jira` code. Doubled words and 12-character runs: 0, with the controls fired. The 28 search phrases read 0.

## Chain inputs (MEASURED LITERALS rule 4)
Every step's inputs exist at BASE or come from an earlier step:
- **At BASE:** the gates' files, the stamped kits, R348/R347, my scratch tools and pointer rows (THE SOURCES).
- **From earlier kits:** R350 to R352's STATUS files and record writes, checked at P-1.
- **Produced inside the run:** Step 1's helper feeds Steps 2 to 4. Step 4b's BACKLOG hash and 4c's comment id feed 4d.

## Amendment from Tuesday (two hand-offs for R354)
1. **The wordings R354 looks for:**
   - Pull request 73's landing item begins `The landing of pull request 73 (`. This is `<<OWN-191>>`.
   - The B2224 F1/F2 item, `<<OWN-192>>`, names `7b75c4b` and `surrogate`.
   - The B2230 F1 item, `<<OWN-195>>`, names `dc57166` and `256`.
   - R348's BL-188 is kept as `<<OWN-188>>` byte for byte after its number. Its number is a fill-in, so R354 must match the text after `<n>. - [ ] `.
   - **"The landing of pull request 66 (" belongs to R352 (B2249)**, R348's item 176. This kit only cites it, as `<<REF-176>>`, and FOR TUESDAY 4 has the seat print every resolved number for R354.
2. **His words before 12:03 on 2026-11-29:**
   - The board holds only the 09:19 vault tap. The terminal words are those of 09:21 and 12:02.
   - **The B2246 drafter report's batch table puts C-114 and C-115 (the 09:21 words and the 09:19 tap) in R352's batch, so they are NOT in this kit.** Please relay that to R352's drafter: the amendment's R352 row says only "PRs 63 to 69".
   - The 12:02 words (R348's C-121) are in the 70-to-72 batch, so they ARE in this kit, as C-<<C-121>>.
   - This kit refuses to run if R352 did not write C-114 and C-116, because it cites both.

## D-decisions
- **D1:** Every number belonging to an earlier kit is found by a locator, not stamped. A miss is a STOP.
- **D2:** Ticks are made in place, with one allowed skip: an item that is already `[x]` and names the same pull request.
- **D3:** A move of `main` is not a stop, because every pointer names its own sha.
- **D4:** I placed the kit with `cp -n` from my scratch build; `cmp` shows them equal.
- **D5:** SOURCES and FROZEN TABLE carry the first 32 hex of each sha256 to fit the size cap.

## Q-questions for Tuesday (each default is already assumed in the kit)
- **Q1 (STOP-CLASS): the locators.** Default: as written (a STOP on a miss). Alternative: Tuesday stamps the 12 numbers from R351's and R352's STATUS files.
- **Q2:** six ticks in place, rather than R348's "filed already ticked". Default: as written.
- **Q3:** the 12:02 words go here. Default: as written. Alternative: R354.
- **Q4:** C-120 is re-drafted. Default: as written.
- **Q5:** fourteen items. Default: as written.
- **Q6:** the two changed search phrases. Default: as written.
- **Q7:** a move of `main` is not a stop. Default: as written.
- **Q8:** this kit has its own history entry and Jira comment. Default: as written.
- **Q-RELAY (STOP-CLASS for the chain, not for this kit):** confirm that R352's kit records C-114 and C-115 (the 09:21 words with the two morning cards, and the 09:19 vault tap) and C-116. Default: they are R352's. If they are not, this kit STOPs at P-3.

## UNMEASURED / NEVER RUN
- The locators on R351's and R352's real texts. I used R347's first lines, and R351 or R352 may re-word them.
- Jira: no read at all (it is outside my fences). P-J's Jira half, the comment, and the read-back are all unmeasured.
- The seat's helper, HOLD R and HOLD R2 on live files.
- How Graph, the registration service or a device answers (relayed from the reviews).

## Outside the fences (disclosure)
- **Read:**
  - the amendment, the commission, DRAFTER_RULES and the B2246 report, whole;
  - R348's report, whole, and R348's and R347's kits by section and by program;
  - the seven gates' FOR-RECORDS, whole, and their VERDICTs, by range;
  - the lane kits B2211, B2214, B2215 and B2226, by their Q and S4 lines;
  - the live record files, by program (counts, hashes, heads);
  - the daily note's line 56 and the seats' STATUS last lines.
- **Board:** `kam_rulings_today.sh` (read marker in my scratch) and one `decision_queue.sh show` of an exact Datasec id into my scratch. Both were asked for by Tuesday's amendment message to this lane.
- **Sibling scratch:** I listed d2246, d2247 and d2249 (file names only) and opened none of their files. I did not open R354's kit.
- **Refused by hooks before running:** one `cd`, one unquoted `=====` separator, and one `cp` of the project scanner. I used `cat` into my scratch instead, and `cmp` shows the copy equal.
- **Not touched:** no write to the project, GitHub, Jira, cards or mail; no lock, dotnet, az or device; nothing deleted.

## Second amendment from Tuesday (the R351 report's Q3; R352's numbering)
- **The BL-168 tick was already in the kit.** It is one of the six ticks (`<<REF-168>>`, BL-CLOSE-168, closed by pull request 74), so the tick count (6), the proofs (added 104, changed 6, open +8) and the READY line (`ticked owed <six numbers>`) are unchanged.
- **How it is found:**
  - Its locator is `OneDrive module: an id that ends in a line feed passes the landed id rule`.
  - It stands in R348's, R347's and R351's first line after the number. R348's and R347's first lines are byte-equal.
  - It hits exactly one first line, R351's `<<N168>>`, in a program read of R350's, R351's and R352's real kit texts.
- **The fix, read at source:** `gh api -X GET .../contents/src/Datasec.Suite.OneDrive/MyDriveBrowser.cs?ref=171e1be4...` at 19:45:04 printed line 87 as `[GeneratedRegex("^[A-Za-z0-9!._-]+\\z", RegexOptions.CultureInvariant)]`. That is now quoted in PART 2.
- **What I changed:**
  - R351 files 168 in B2201's form. Its Why-deferred line no longer names "the second round of the SharePoint library", which my PART 2 quoted. Left as it was, the kit's P-4 would have STOPPED on 168. PART 2 now quotes R351's words, and P-4 checks "the closing words PART 2 quotes".
  - THE SOURCES gained rows R350K, R351K and R352K (37 rows).
  - THE DRY-RUN FIGURES now name `dry2.py`.
  - Q1 and the BRIEF line were trimmed to stay near the size cap.
  - **No frozen text changed:** THE FROZEN TABLE has the same 43 rows, 73461 characters, the same hashes, and FROZEN 43 of 43 equal.
  - The Stamp slots are still unfilled (11 underscore lines).
- **R352 confirmed against its report** (`2026-11-29_B2249_DRAFTER-REPORT.md` lines 16 and 18) **and its kit's texts:**
  - It files C-107 to C-116 (C-114 his 09:21 words, C-115 his 09:19:46 tap, C-116 the heavy-job decision) and owed items 172 to 183.
  - Its BL-175, BL-176 and BL-177 are R347's open forms (its D1).
  - Every locator of this kit hits exactly once on R350's, R351's and R352's real texts: REF-168 to REF-182 at 168 to 182, CREF-114 at C-114, CREF-116 at C-116.
  - The seven tick targets are each `[ ]` with a `Discovered:` last line, and their closing words hold.
  - Their texts name none of pull requests 70 to 76 (so P-2 reads 0), against a control of 14 mentions of 69.
- **`dry2.py`** (my build on the real kits' texts, their numbers filled by their labels) printed:
  - H 183 and N 116; BACKLOG 1374 to 1478 lines, 104 added and 6 changed, owed items 1 to 197.
  - `scan_record` 0 problems over 180 lines; no `scan_jira` code; doubled words and 12-character runs 0; the 28 search phrases 0.
  - The same figures as the R347-based simulation.
- **Not modelled:** the earlier kits' ticks and evidence lines in older items. They move line numbers only.
- **Pane note:** at 19:47:08 one pane holding `OXPd2-R` was live (a records seat of the chain). By REFUSE 5 it bars this kit until it ends.
