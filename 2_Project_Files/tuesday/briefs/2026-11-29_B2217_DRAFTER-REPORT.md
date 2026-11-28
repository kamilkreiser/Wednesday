STARTABLE: YES (after Tuesday's stamp; launch only while no `OXPd2-R` pane runs and `main` is still e078e6f6)

# B2217 DRAFTER REPORT: OXPd records pass, seat R347 (supersedes the unlaunched R345, kit B2201)

I was the in-session, read-only drafter of section 7 of commission B2211-B2219, for Tuesday s338. `date` printed my first clock as `Sun 29 Nov 2026 09:22:57 AEDT` and my last check as `09:58:40`. No Stamp slot holds a typed clock.

**What the YES needs.** These held at my last reads (09:58:22 to 09:58:40):
- `main` was e078e6f6, with 0 open pull requests.
- The record files equalled B2140's manifest: `04f77946`, `74800003`, `85b66031`, `0f1fccc0`.
- His newest board row was 2026-11-29T09:19:46 (the certificate vault tap). That row is recorded as C-115.
- No pane name held `OXPd2-R`. No `.tools/b2217` folder existed.

## Files written
Nothing else was written outside my scratch.
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2217_SEAT-R347_oxpd2-records-r5.md`
  - sha256 `a959647ddbecdd19...`, 424465 bytes, 1542 lines, 0 bytes above 126.
  - 11 underscore-slot lines; the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** the same name plus `.measured`, sha256 `2e811ccbfdb61674...`, 256 lines, 0 TODO.
  - `stamp_check.py <kit>` prints `256 claims, 256 measured, 0 not measured`, rc 0.
- **This report.**
- **Scratch:** only `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2217/`.
- **How the kit was built:** by program from B2201's source `kit5.src.md` (a byte copy), with `mk_r347.py` (the texts, plus the new texts in `newtexts2.md`) and `mk_r347b.py` (the prose). Both use asserted replacements. Then `dry.py`, `quotes.py`, `fillkit.py`, `side2.py` run; `build.sh` runs the whole chain.
- **Placement:** like B2201's drafter, I placed the kit and sidecar with `cp`, because of their size. `cmp` shows each equal to its scratch build.

## BLUF
**Kept from R345 byte for byte:** every frozen text except C-102, BL-162, BL-165, BL-166, BL-168, H-HEAD, H-REC, H-JIRA, H-FULL, J-61 and J-1. Each of those changes only where a later fact makes a sentence false: the vault card is now ruled, 138 is ticked, the PR-65 template has landed, and 168's owing round is named. There are now 86 frozen texts (R345 had 53).

**Re-frozen to main e078e6f6.** All 108 of R345's pointers still hold at e078e6f6 (B2201's `facts.py`, control FIRED). Of the 26 files those pointers name, `compare/d9f89115...e078e6f6` (61 files) touches only `HostCellTests.cs` (PR 64, 2/2), and its `:381` and `:421` still hold. `facts2.py` checks all 147 pointers: PASS 147 of 147.

**Added records:**
- **PRs 63 to 69** (gates B2195, B2196, B2204+B2206, B2207, B2208, B2209, B2210):
  - Seven Tuesday's notes, C-107 to C-113.
  - Twelve owed items, 172 to 183. Each landing has its own landing item: 172, 173, 174, 176, 178, 180 and 183.
  - The findings a gate owes to a commissioned round are their own items, each naming that round:
    - 175 (B2207 F1 and F4): round 2 of the agent host's first slice (sect. 2).
    - 177 (B2208 F1 to F3): the Teams module's slice 2 (sect. 3).
    - 179 (B2209 F1, F2, F4, F6 to F8): the SharePoint round 2 with the OneDrive id rule (sect. 4). Item 168 (IsItemId) was re-worded to name this round.
    - 181 (B2210 F1, F4 and F6, plus B2207 F2's line at `Oxpd1Soap.cs:104`): the context calls' round 2 (sect. 1).
    - 182 (B2210 F2, the guest call's password half): an OPEN design item owed to the same round (sect. 1).
- **His words since R345's base:**
  - C-114: his terminal words of 2026-11-29 09:21 ("new account.  please continue with the plan. ..."), relayed from the daily note and pickup file. It also records the two morning cards the coordinator ruled on them, each for the OXPd part only.
  - C-115: his live-board tap of 2026-11-29 09:19:46 on `datasec-oxpd-ca-vault-k3-1127`, option a, "Agent creates the empty vault" (store time 09:20:18.710487).
- **The heavy-runner decision:** C-116, a Tuesday's note recording it as the coordinator's decision.
- **Owed item 138 is TICKED** by its own closing words: "until a runner that ends the group is in use".
  - The counting runner holds `start_new_session=True` and `os.killpg` (P-13).
  - Kits B2197, B2199 and B2198 (PRs 66 to 68) named it in their S8. Their gates ran their jobs through it (relayed).
- **Totals:** 24 C-entries (C-93 to C-116), 6 ticks, 2 evidence lines, 23 new items (161 to 183), one history entry (25 texts), and the same four Jira POSTs.
- **The two Jira comments:** both now start `Records pass after pull requests 58 to 69`, and the SKIP RULE adds that prefix. J-1 gains a paragraph on 63 to 69 and one on his words of 2026-11-29.
- **No new ticket** for the ceremony (Q33).

**Names:** seat R347, pane `Datasec/OXPd2-R347`, `.tools/b2217/`, STATUS `2026-11-29_B2217_STATUS.md`, HANDOVER `B2217`.
- REFUSE 4 also refuses `.tools/b2201` or a B2201 STATUS. REFUSE 5 bars a pane named R345 or R343.
- Model: Opus (`BRIEF_SEAT_LEVEL=opus` inside the quotes; `CLAUDE.md:7`; `models_latest.json:17` reads `claude-opus-5-5`; `brief_seat.sh:31` defaults to Opus).

**PARTITION, from both sides:**
- X103, the Mailflow library: live at drafting.
- X105 to X112, the seats of this commission, by path: X111 the one file `.tools/heavy-slots`, X112 Azure.
- None of them writes a record file. The seat never writes `.tools/heavy-slots`.

## Facts re-measured (instrument, clock)
- **Record files:** `shasum -a 256` at 09:23:52 and 09:58: all nine equal the B2140 manifest. CLARIFICATIONS ends at C-92; BACKLOG holds owed items 1 to 160 (89 open); history.md has 410 line feeds.
- **GitHub (GET only; `gh auth status` showed `kamilDatasec`):**
  - `ghreads3.py` at 09:28:43: main e078e6f6 (tree 8cd196ac, one parent c3e87d6f). PRs 63 to 69 are each merged, each squash has one parent, check-runs 7 of 7 success, and push runs succeeded.
  - `sqcmp.py` at 09:29:11: each squash's compare with its parent lists exactly its PR's files (7 of 7 True; the control is False). This matters because PRs 63, 64, 67, 68 and 69 were made on older mains. The review named the squash tree for 63 (58145d4f), 64 (e9a3684d), 66 (4699fcbe) and 69 (8cd196ac).
  - `msg3.py`: every landed subject and body equals its gate's texts (7 of 7; the controls are False).
  - Code scanning: 30 rows, results 0. Open alerts 0. `pulls/70` and `pulls/71` answer 404.
- **Hosted (byte copy of `hosted3.py`, sha 969fe376):** PASS at all seven squashes, 09:29:30 to 09:30:26:
  - e1802e24 at 2539/774 with guards 14/15.
  - aa520ba5 2564/780, 7ca5e4ce 2564/782, 249560b9 2607/784, 46bbf00a 2654/792, c3e87d6f 2700/805 and e078e6f6 2739/807, each with guards 28/29.
  - The control, e078e6f6 at `--total 2740`, printed `FAIL 4` (09:30:35).
- **P-8:** `p8c.py` over the eight new reviews, 121 of 121 (09:42:26). B2201's `p8b.py` gave `P8-LATER BAD 0`, and B2182's `p8.py` is all True. Controls FIRED.
- **P-1:** the eight new READY lines, read at 09:54:45, are each the reviewed head. X99's line is 65's first commit and X104's is its head.
- **Board:**
  - `kam_rulings_today.sh 2026-11-28` (09:25:32): 0 rows.
  - `kam_rulings_today.sh 2026-11-29` (09:25:38): 1 row.
  - `kam_msgs.sh 3`: the newest of 33 rows is 09:19:46.
  - `TAPPED-BUT-OPEN: none`; `passw` 0.
  - I read cards only with `decision_queue.sh show <exact id>`, into scratch: ca-vault (ruled a), dns-ns-records (open), buy-licence-steps (open; status only, read through a filter), mock-env-spend (ruled b), and morning-plan-1128, morning-plan-1129 and weekly-usage-96pct-1128 (all ruled a on his 09:18 words).
- **Jira** (GET-only fence fired on POST, PUT, DELETE and PATCH; 09:31:04 to 09:52:24):
  - Census 63, unchanged.
  - Kamil-action tickets are OXPD2-56 to 61 and 63.
  - OXPD2-1 has 19 comments, the newest 41547. OXPD2-61 has 0 comments.
  - All 34 new phrases (zzqxnonexist among them) find 0 issues; the controls hit.
- **P-3 (`probe.py`, 09:52:24):** every zero literal reads 0 and every control is at least 1.
- **P-W (`quotes.py`):** `QUOTES 181 BAD 0` over the written kit.
- **Dry build:**
  - CLARIFICATIONS: 1236 to 1690 line feeds.
  - BACKLOG: 1212 to 1381; 169 lines added, 6 changed; owed items 1 to 183 (106 open, 77 ticked).
  - history: 410 to 436.
  - `scan_record`: 0 problems over 421 lines. Doubled words and groups: 0, after one fix (H-LAND65 "2 of 2 of").
  - Jira codes are unchanged (J-1 has none).
- **Seat id:** R347 is in no file name. It stands in 4 SEAT kits: three siblings' PARTITIONs (X106, X108, X111) and an unrelated MPS kit B873.

## Chain inputs (MEASURED LITERALS rule 4)
These are as R345's: Step 0 works at BASE, Step 2 reads origin and BASE, Steps 3 and 4 consume earlier steps' outputs. The new inputs are SOURCES rows 101 to 174, all present at BASE (the runner, the card prints and the board rows are in my scratch or the coordinator's tree).

## D-decisions
- **D1:** the commission says "Record PRs 59 to 69". No records pass has run since B2140 (PR 57): the manifest is equal and C-92 is the last entry. So R347 records 58 to 69, keeping R345's records of 58.
- **D2:** the commission's numbers for B2210 differ from its VERDICT's:
  - The commission's "F3" (a caller cancellation after the request left) is the VERDICT's F4.
  - The commission's "F4" (a fault code carrying a context id) is the VERDICT's F6.
  - The kit uses the VERDICT's numbers (item 181).
- **D3:** C-102's NOT-settled sentence on the vault is re-frozen, because his 09:19:46 tap answered it. J-1's paragraph and BL-166 are re-frozen in the same way.
- **D4:** BL-162, BL-165 and H-REC said 138 "stays open" or is "not yet in use". They are re-worded, because 138 is ticked.
- **D5:** I followed DRAFTER_RULES fence 1 (never `decision_queue.sh list`) over the launch prompt's "show/list". I found card ids from the board rows, the daily note and Tuesday's saved list of open cards.
- **D6:** `.tools/heavy-slots` was written by X111 at 09:39 (its content is `2`). The kit's texts stay true either way; the sidecar line for it is corrected to my 09:58 read.

## Q-questions for Tuesday (each default is already assumed in the kit)
- **Q30:** tick 138; C-116 records the heavy-runner decision. Default: as written. Alternative: keep 138 open until the runner ends a real hang.
- **Q31:** one note per landing, C-107 to C-113. Default: as written.
- **Q32:** C-114 (his terminal words plus the two morning cards, OXPd part only; the weekly-usage card not recorded) and C-115 (the vault tap). Default: as written.
- **Q33:** no ticket for the ceremony (the vault is an agent's step; the ceremony's date is the coordinator's plan). Default: as written. Alternative: a third create.
- **Q34:** C-107 records it as the coordinator's reading that the clarifications cover HP's OXPd 1.x description files. HP's terms are unmeasured (gate B2195). No question to the product owner. Default: as written. Alternative: a question on OXPD2-1.
- **Q35:** items 172 to 183 as above, each owed finding naming its commissioned round. Default: as written.
- **Q36:** B2210 F2 (the guest password half) as OPEN design item 182, decided by evidence in the context calls' round 2. Default: as written. Alternative: Tuesday rules now and C-113 and item 182 are re-frozen.
- **Q1 to Q29 and Q-RUNNER:** as R345 (Q8 narrowed to 76; Q25 reworded for the ruled vault). Default: as written.

## UNMEASURED / NEVER RUN
- As in R345: the seat's helper and selftest, HOLD R and R2 on the live files, the live writes and the four POSTs.
- The counting runner ending a real orphan at its bound is unmeasured (BL-CLOSE-138 says so).
- What the guest password must be is unmeasured (item 182).
- HP's licence terms for the OXPd 1.x files are unmeasured.
- The VERDICT findings were read whole for B2196, B2207, B2208, B2209 and B2210. For B2195, B2204 and B2206 I read the findings sections and the FOR-RECORDS whole.

## Outside the fences (disclosure)
- **Board:** read only, with `KAM_READ_MARKER` in my scratch. Seven `decision_queue.sh show` reads of exact Datasec ids. I read the licence-steps card only through a filter on its status lines.
- **Coordinator files:** I read Tuesday's own `fleet/state/s338/open-cards.txt` and the saved hosted outputs (read only), the daily notes and pickup file by program (counts and one line), and the counting runner's source.
- **Sibling kits:** I opened none; `seat.py` scanned the briefs folder for the R347 id only.
- **Not touched:** no write to the project, GitHub, Jira, Azure, cards or mail; no lock; no dotnet; no `cd` was executed (one call holding `cd` was refused by the hook before it ran); nothing deleted.
- **Panes at my last read (09:58:22):** `%0 tuesday` plus `Datasec/OXPd2-X105`, `X106`, `X107` and `X108` (code seats, not a bar). X103's pane no longer appears. There is no `OXPd2-R` pane.
