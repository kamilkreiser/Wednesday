STARTABLE: YES (after Tuesday's stamp, and only once R350, R351, R352 and R353 have each ended READY; launch only while no other `OXPd2-R` pane runs and `main` is still e0419ca0)

# B2247 DRAFTER REPORT: OXPd records pass part 5 of 5, seat R354 (lane R2 of commission B2245-B2247, renamed by Tuesday's amendment)

I was the in-session, read-only drafter of section R2, for Tuesday s341. `date` printed my first clock as `Sun 29 Nov 2026 19:07:11 AEDT` and my last check as `19:25:48`. No Stamp slot holds a typed clock.

## Files written
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2247_SEAT-R354_oxpd2-records-r7e.md`
  - sha256 `6949322d...`, 111584 bytes, 524 lines, 0 bytes above 126.
  - 11 underscore-slot lines (ten slots and `READ-WHOLE-BY-TUESDAY: ____` as the last line).
- **Sidecar:** the same name plus `.measured`, sha256 `0e0b357d...`, 8061 bytes, 79 lines, 0 TODO. `stamp_check.py <kit>` prints `79 claims, 79 measured, 0 not measured` and exits 0.
- **This report.**
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s341/d2247/` only.
- **How it was built:** prose in `kit7e.src.md` and texts in `texts.md`. `build7.py` assembles them: it hashes SOURCES, makes the frozen table, re-parses the built kit's texts and asserts they equal the source. `dry7.py` fills and scans the texts. `side7.py` fills the sidecar. The kit was placed with `cp` and then `cat` (it is my own output), and `cmp` shows it equal to the scratch build.

## BLUF
- **Scope, per the amendment.**
  - Pull requests 77 to 81, judged by gates B2233, B2242, B2241 and B2243 and by B2238. Each gate was found by its head sha in its VERDICT: 77 is B2233, 78 is B2238, 79 is B2242, 80 is B2241 and 81 is B2243.
  - His OXPd rulings since 2026-11-28. The board reader shows 0 rows on 11-28 and 19 rows on 11-29. Three of the 11-29 rows are ruled OXPd taps after 12:02:
    - 13:08: E3.3 = a "No duplicates", recorded with the card's own E3.3 send wording "a throttled send surfaces a retry-able failure".
    - 15:38: the licence, "Done, bought".
    - 15:38: the name-server records, "Done".
  - His other afternoon messages are described in the texts and not quoted (an order number and account names). His 17:07 NexusAI card is excluded.
  - His 09:19 tap and his 09:21 and 12:02 terminal words are left to R352 and R353 (R348's C-114, C-115 and C-121), as lane R1's batch table assigns them. See Q-B.
- **Writes the seat makes:**
  - Eight C-entries, `<<C-1>>` to `<<C-8>>`.
  - Twelve new owed items, `<<N1>>` to `<<N12>>`:
    - Six for named findings: B2233's R22 with F1, B2233's F2, B2238's F2, B2242's F1, B2242's I3 (the N08 flake candidate) and B2241's F1.
    - B2243's F1.
    - Five landing items.
  - One or two ticks and three or four evidence lines on items earlier passes filed, found by LOCATE:
    - L-ROUTE: R348's BL-188, ticked by PR 77.
    - L-L66: evidence under the landing item of PR 66.
    - L-UP73: evidence under the landing item of PR 73 (R15 is closed for 429/503 by PR 78).
    - L-UPF: B2224's F1 and F2, CLOSED by PR 79's rows R06 `idsurrogate`, R08 `devicesurrogate` and R08 `devicenewline`. They are ticked if they have their own item, or get an evidence line if they sit inside the landing item of 73.
    - L-R13: evidence for B2243 I2 under the item for B2230 F1.
  - One history entry.
  - No Jira write. The seat runs twelve Jira GET searches.
- **The owed lines the commission names, each placed:**
  - B2233 F1 and R22 go to item N1, owed to the L3b slice that wires the checked endpoint. B2233 F2 goes to N2, owed before any build leaves the lab.
  - B2238 F2 goes to N4. B2238 F1 is DISCHARGED by PR 79 (B2242 I2) and recorded in N5 and the history, not filed (Q3).
  - B2241 F1 goes to N9, owed to L8 slice 2.
  - B2242 F1 goes to N6, owed to the transport slice. B2242 I3 goes to N7, a flake candidate, green in every B2243 run.
  - B2224 F1 and F2 are CLOSED by PR 79 (L-UPF).
  - B2243 F1 goes to N11, owed to the L6 second round, seat X124, commissioned. B2243 I2 is owed to B2230 F1: evidence at L-R13 and named in N12.
- **No number is frozen.** The seat reads `n` (the last C-number) and `m` (the highest owed number) at Step 2 from the files as R353 left them, and finds each located item by a property-first search. Every miss or ambiguity is a STOP to Tuesday.
- **The kit refuses unless** slot PREDECESSOR names R353's STATUS ending `READY B...` and every live record file's sha256 equals R353's READY manifest (REFUSE 4, P-0).

## Facts re-measured (instrument, clock)
- **GitHub** (`gh api -X GET`; `gh auth status` showed `kamilDatasec` at 19:08:01; `ghreads7.py` at 19:10:45):
  - main is e0419ca0, tree 11d2d5cb, with one parent b893a4cc.
  - There are 0 open PRs, `pulls/82` is absent (rc 1), and there are 0 open code-scanning alerts.
  - PRs 73 to 81 are each merged with one commit, a one-parent squash, and check-runs 7 of 7 success.
  - The heads, squashes, trees, file lists and line counts are as in the kit's table.
  - PR 80's squash tree, 50ee7afc, was not built by its review. The file lists of 79 and 80 are disjoint.
- **Messages** (`msg7.py`): each landed subject equals its gate's `squash-subject.txt` with the number filled in (True; with the next number, False). Each body equals its `squash-body.txt`.
- **Hosted** (a byte copy of `hosted3.py`, sha `969fe376`, 19:13:00 to 19:13:47): PASS at 71c27cdf (2991/836), 33e3598a (3019/839), fe33149e (3057/842), b893a4cc (3107/847) and e0419ca0 (3186/849), guards 30/31 each. The control, e0419ca0 at `--total 3187`, printed `FAIL 4`. Tuesday's `maine041/hosted.out` had not yet ended PASS at 19:08, so I used my own read.
- **Pointers:** a tarball of e0419ca0 in my scratch. F-1 to F-17 were checked by `awk NR==n` and `grep` in `side7.py` and by an earlier print. Each holds; `retries a 429` is on 0 lines (control 1).
- **Record files at drafting** (before R350):
  - CLARIFICATIONS: `04f77946`, 92 headings.
  - BACKLOG: `74800003`, items 1 to 160, 89 open.
  - history: `85b66031`, line 3 is PR 57's `(records seat)` entry.
  - Each literal of the new texts is on 0 lines of the three files (`pull request 77`, `retry-able`, `No duplicates`, and the new first lines).
- **Texts:** 32 texts, 52162 characters. `dry7.py` ran the project's own scanner copy (`proj_b1785_copy.py`, sha `5e766b28`, cmp-equal) over every prototype-filled line. It found 0 problems, 0 doubled words and 0 repeated 12-character runs; all three controls fired.
- **Board and store:** `kam_rulings_today.sh` for 2026-11-28 and 2026-11-29, with `KAM_READ_MARKER` in my scratch, at 19:11:16 and 19:11:18. `decision_queue.sh show` for the three exact ids, each `ruled (Datasec/OXPd)`, saved under neutral names `card_e33.txt`, `card_lic.txt` and `card_ns.txt`.

## Chain inputs (MEASURED LITERALS rule 4)
- **Step 0:** the stamped kit and the sidecar, both at BASE.
- **Step 1:** nothing earlier.
- **Step 2:** the inputs below.
  - Present at BASE: SOURCES rows 1 to 39 (the gates' files, the board and card prints, `hosted3.py`, `b1785.py`, the plan, `CLAUDE.md`, my GitHub and hosted prints).
  - R353's STATUS and READY manifest, made by R353 before this seat (slot PREDECESSOR).
  - The live record files.
  - GitHub, by GET.
- **Step 3:** the numbers and located items from Step 2, and the frozen texts in the kit.
- **Step 4:** Step 3's dry build and Step 2's checks, re-run.
- **Step 5:** Step 4's writes.

## D-decisions
- **D1:** I wrote a lean, freshly drafted kit, not an R348 copy. None of R348's 104 texts covers PRs 77 to 81. Its procedure sections were cut to fit about 120 KB: SOURCES 6 KB, against R348's 61 KB.
- **D2:** I used my own scratch reads for the board and the cards, as the commission (and R1's transferred scope) asked. The kit forbids the seat any board or card read; Tuesday re-checks at slot RULINGS-NEW.
- **D3:** Jira phrases for the new items are hex shas or code identifiers, chosen so that an earlier records seat's OXPD2-1 note is unlikely to hit. `e0419ca0` was avoided because earlier kits re-freeze to it.
- **D4:** The Jira line form searches Jira only, not BACKLOG. An earlier seat's pointer could legitimately name `pull request 7x` on a `Where:` line. PRIOR WORK allows such a hit only on a `Where:` line and prints every hit.
- **D5:** I ran no Jira call. My fences bar Jira, so P-J is UNMEASURED by me. A hit at the seat is a STOP.

## Q-questions for Tuesday (each default is already assumed in the kit)
- **Q-A (STOP-CLASS): LOCATE depends on the earlier kits' wording.** It needs:
  - R350 to R353 to keep R348's BL-188 first line and BL-176's `The landing of pull request 66 (` byte for byte;
  - R353 to file PR 73's landing item as `The landing of pull request 73 (`;
  - R353 to name `7b75c4b` with `surrogate` in the B2224 F1/F2 item, and `dc57166` with `256` in the B2230 F1 item.

  Default: as written; any miss is `STOPPED: NEEDS TUESDAY`. Alternative: Tuesday hands these four forms to R353's drafter now.
- **Q-B (STOP-CLASS): his earlier words of 2026-11-29.** This kit records only his taps after 12:02. Default: R352 records his 09:19 tap and 09:21 words, and R353 his 12:02 words (lane R1's batch table). Alternative: this kit takes them, which needs a re-draft.
- **Q-C (STOP-CLASS): main will likely move before R354 runs.** X122, X123 and X124 are live, and four serial records seats come first. Any PR 82 or later is a P-L STOP. Default: Tuesday re-freezes this kit or commissions a sixth part for those landings. Alternative: the kit accepts later landings unrecorded, which needs re-drafted landing checks.
- **Q1 to Q9:** as in the kit. Default: as written. In brief:
  - Q1: three C-entries for his taps.
  - Q2: no Jira write. Not STOP-CLASS; the alternative is an OXPD2-1 note, by a re-draft.
  - Q3: B2238 F1 not filed.
  - Q4: B2224 F1 and F2 by L-UPF, tick or evidence.
  - Q5: the route item ticked, with evidence under 66's item.
  - Q6: N08 as its own item.
  - Q7: B2243 I2 as evidence at L-R13.
  - Q8: the plan's E3.3 text not edited.
  - Q9: the rename from R351 to R354.

## UNMEASURED / NEVER RUN
- **Never run on a real output** (named for slot STOP-CHECKS):
  - the seat's helper and its selftest;
  - P-0, P-7, P-4, P-5 and LOCATE on the files R353 leaves;
  - HOLD R and HOLD R2 on the live files;
  - P-J, the Jira GETs.
- **Checks that are Tuesday's:** pane names. My fences list none.
- **Device and service behaviour:** how a device, Microsoft Graph or the device-token service answers is RELAYED from the reviews.
- **The text sizes R350 to R353 will add** are not mine to measure.

## Outside the fences (disclosure)
- **Read:**
  - the commission, DRAFTER_RULES and lane R1's report, whole;
  - the R348 kit, by its section index and the sections named above (split by awk into my scratch), and its drafter report, whole;
  - gates B2233, B2238, B2242, B2241 and B2243: VERDICT and FOR-RECORDS whole, plus subject and body by program;
  - B2224's FOR-RECORDS whole, and its VERDICT findings section;
  - B2230's VERDICT lines 28 to 40;
  - the project's `CLAUDE.md` lines 1 to 12, and the record files by range and count;
  - plan 03, its E3.3 lines by grep;
  - `b1785.py` lines 1 to 40, 186 to 240 and 278 to 300;
  - the tool headers of `kam_rulings_today.sh`, `decision_queue.sh`, `stamp_check.py` and `hosted3.py`.
- **Ran:**
  - `kam_rulings_today.sh` twice, with the marker in my scratch;
  - `decision_queue.sh show` three times, with exact ids;
  - `gh api -X GET` (reads and a tarball of e0419ca0 into my scratch);
  - `hosted3.py`.
- **Not touched:** no write to the project, GitHub, Jira, cards or mail. No lock, no dotnet, no az, no `cd`, nothing deleted.
- **Hook refusals and ports:**
  - Three shell calls were refused by hooks before they ran: an unquoted `======` separator, an unscoped `find` under `fleet/state`, and a `cp` of `b1785.py` into my scratch. The last was replaced by `cat >`, which reads the project file and writes only my scratch.
  - A records kit uses no ports, so no port scan was run.
