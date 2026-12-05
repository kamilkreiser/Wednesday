STARTABLE: YES — kit B2635A (seat R416) writes C-289 to C-292, 3 ticks (336, 337, 338), 3 notes (212, 299, 303), new owed item 340, and 1 history entry, in the order CLAR, BACK, HIST. 280 stands. No Jira. Selftest 61/0. The whole sequence passed on copies. stamp_check exits 0 (92/92, sidecar in scratch). Read Q5 before you stamp.

# B2635A drafter report (commission B2635)

## Read these first
1. **Q5 is STOP-CLASS for the stamp, not for the seat: the card on owed item 299 rests on a premise that holds only loosely.**
   - The card (yours) said a README names the set of default options, "reported, unverified".
   - I read all 43 READMEs at main 9033a91a. None names DEFAULT print and scan options per app. The search found 1 file (SharePoint's `editable columns`); the control `default` alone found 26.
   - The nearest set is `src/Datasec.Suite.Panel/Apps/Common/Options/README.md`:
     - the scan groups at `:45`-`:47`;
     - the print preview's essential settings at `:19`-`:20`;
     - both for OneDrive, SharePoint or Teams (`:11`). Nothing names Mailflow or Universal Print.
   - The panel module README names no option at all.
   - Default: C-290 and the note under 299 quote his tap word for word and quote that nearest set with its lines, and they settle nothing ("whether that is the set his tap means is NOT settled"). 299 stays open.
   - Alternative: hold both texts and put a corrected card to him first (a re-draft).
2. **A gap in the project's scanner.** `b1785.py` `scan_record` refuses a card id only when a letter follows the prefix (pattern `datasec-oxpd-[a-z]`). Both card ids of this pass go on with a digit (`...-212-...` and `...-299-...`), so the scanner would let them through. The new tool also refuses the prefix in any case; the selftest shows both the gap and the new rule. This is a candidate fix for the project's scanner (not this kit's).
3. **The commission asked for C-entries "quoting the label and the card id" (Q2).** The project's form since C-125 and C-281 is "so that no card id stands in this file", and DRAFTER_RULES rule 7 says the same.
   - Default: the C-entries quote the title, the label, the option's detail and the store's time, and no card id.
   - The map from card to C-number goes in the seat's `C-NUMBERS` section and its READY line: C-289 is the card on owed item 212 and C-290 the card on owed item 299. Mark the cards delivered from there.
4. **Pull request 189 landed at 14:19:18 (`9033a91a`), and main is still there.** No pull request is open. Seat X269 (lane D) is in flight; seat X272 was also running at 14:42. If either lands, the tool prints `NOTE MAIN moved` and carries on, because every cited line is read at 9033a91a.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2635A_SEAT-R416_oxpd2-records-prs-188-189-and-rulings-212-299.md`
  - 64896 bytes, sha256 `311ca28ff0642ba487ddaa26bd6dac1ce0805ffca90a82a302ee4149d04b5601`.
  - Last line: `READ-WHOLE-BY-TUESDAY: ____`. There are 9 `____` lines: eight Stamp slots and the READ-WHOLE line.
  - Placed with `cp -n` from `<d>kit_final4.md`; `cmp` rc 0.
- **Tool:** `<d>seat-tools/b2635a.py`, sha256 `5cf75d118e50b7b2d643df8dd25565903627416824d76ba2f9ace385c78e84e2` (S15 in the kit).
  - `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s413/d2635a/`.
  - It is B2634A's tool with the Jira path, the fence and the R414 machinery removed. It adds a CLAR write, item 280's "stands" check, card-quote checks, a same-blob check and the slot BASE.
  - It opens no `.env`.
- **Stamp slots (8):** STAMP, RULINGS-NEW, QUESTIONS, RECORDS (HOLD or WRITE), BASE (40 hex), MODEL-AND-LEVEL, HARD-STOP, PANES.
  - The tool reads only RECORDS and BASE.
  - BASE must be 9033a91a or a descendant of it (checked with the compare API).
- **Pins (the live hashes, read at 14:35:05 and unchanged through 14:59):**
  - CLAR `057202db…` (R414's write);
  - BACK `6a47eccf…` and HIST `f588f0fe…` (R415's after-hashes).
  - n 288, m 339, X 150.
- **Fills:** C-212 = 289, C-299 = 290, C-L188 = 291, C-L189 = 292, N1 = 340, WRITE-DATE 2026-12-05. `HDATE`/`HHMM` come from `date` at the write.
- **Texts:** 16, all new: CT-212, CT-299, CT-L188, CT-L189, T-336, T-337, T-338, BL-NOTE-212, BL-NOTE-299, BL-NOTE-303, BL-I1, and five history lines.
  - The project's `scan_record` and the card rule scan each one: 58 lines, 0 problems.

## The closed list: my verdict on each item
| # | item | verdict |
|---|---|---|
| 1 | Owed item 336 (PR 188, main 06cfc211) | **TICK** (Closed line cites C-291): the conservative rule, cell K28 and the on:-after-jobs row are all on main (`test_oxpd1_edition.py:141`-`:147`, `:69`, `:136`-`:137`; `test_release_followups.py:647`, `:659`, `:664`) |
| 1 | B2633 m1 (VERDICT `:103`), m2 (`:104`) | already in owed item 339 (R415). PR 188's body was corrected before the squash (its Limit paragraph names R6's spelling rule; read by GET) |
| 1 | B2633 I1 `:105`, I3 `:107`, I5 `:109`, I6 `:110` | named in C-291 only (their dispositions: no action, records only, recorded) |
| 1 | B2633 I2 `:106` (DEL row) | no new item (Q9); named in C-291 |
| 1 | B2633 I4 `:108` (title vs subject) | settled at the squash: the subject starts `OXPd release checks:` |
| 2 | PR 189 landing (main 9033a91a) | C-292 and the history entry |
| 2 | B2628 m1 `:132` and I1 `:133` = owed item 337 | **TICK** (the residual goes to 340): `AgentFrameRecorder.cs:48`-`:58`, `AgentRoute.cs:43`, FR09/FR10/FR11. B2638 says "Gate B2628 m1: CLOSED" and "I1: CLOSED for the two streams' own code" |
| 2 | B2628 I5 `:137` = owed item 338 | **TICK**: README `:135`-`:136`, `:607`-`:608` (was `:596`), item `:137`-`:145`, Settings `:386`. B2638 says "I5: CLOSED" |
| 2 | B2638 m1 `:117` | **NEW owed item 340** (BL-I1): `AgentRoute.cs:166`-`:170`, summaries `AgentRoute.cs:115`-`:116` and `AgentFrameRecorder.cs:85`-`:86`, README `:143`-`:144` (the pool sentence is on `:143`-`:144`; B2638 said `:142`-`:144`, and `:142` is the FR09 sentence) |
| 2 | B2638 I1 to I7 `:118`-`:124` | named in C-292 only (Q9) |
| 3 | Card on 212 = a | C-289 plus a **NOTE** under 212 (Q4: the register row DEV-24 still holds the old 500/502/504 words and reads NEEDS APPROVAL, so 212 stays open until that row is rewritten). The as-built rule was verified at `MailComposer.cs:161`-`:174` @9033a91a; the file's blob is equal at bc60ff07 and 9033a91a |
| 4 | Card on 299 = a | C-290 plus a **NOTE** under 299 (see Q5). **F43 and D19 need the design document changed** (`02_architecture.md:104`, `:977`). A records file cannot close them. The next documents pass changes them, commissioned by Tuesday; never this seat |
| 5 | Owed item 303 | **NOTE**: m2 has been on main since PR 160 (`0b61c05f`; `UniversalPrintStrings.cs:121` changed between b7757fef and 0b61c05f; `:190` @9033a91a). No pass noted it: C-254 recorded the landing without naming 303, and R415 wrote no note under 303. m1, i1, i2 and the layout keep it open |
| 6 | Owed item 280 | **STANDS**, nothing written. Lane E's "nothing left" was "for this lane". PR 175's parts are on main and already recorded in 280's own evidence line of 2026-12-05. The restyle part is still named open by the panel module README (`src/Datasec.Suite.Panel/README.md:76`-`:77`) |
| 7 | Owed item 339's Jira | **NONE owed**. Its line reads `Jira: none (no comment of this pass names this item)`. The project `CLAUDE.md` (`:12`, `:42`) has no rule that every owed item carries an issue, and R415's stamped Q5 said none. So the kit has no Jira step and no fence |

## What I ran
- **Reads:**
  - `gh api -X GET` under OXPd's `GH_CONFIG_DIR`: PRs 188, 189 and 160; commits and trees; check-runs of both merges and both heads; the diffs of 188 and 189; the bodies of both PRs; files at 9033a91a, 0b61c05f, b7757fef and bc60ff07; all 43 READMEs; the compare bc60ff07…9033a91a; open PRs.
  - `decision_queue.sh show` of both cards (twice: 14:35:29, and saved to `<d>cards/` at 14:42:45).
  - `kam_rulings_today.sh` (read only).
  - tmux list-panes.
- **Prototype lanes** (`B2635A_PROTO` set; every write went to `<d>proto*/records/`, which are copies of the live files; the GitHub reads were real):
  - `proto-last` ran this exact kit with the RECORDS and BASE slots filled; its kit differs from the placed kit only in those two lines (`diff`). The sequence was selftest, check, build, write CLAR, check, build, write BACK, check, build, write HIST, check, build, manifest. Each rc was 0. `SELFTEST: 61 cases, 0 FAIL`. `MANIFEST 02e7d102…`.
  - `proto-final` ran the same sequence plus refusals: write HIST before CLAR, then a second write BACK, each rc 3 with `STOP: HIST out of order: CLAR first` and `STOP: BACK already written`. Then cmp prefix rc 0, cmp of the CLAR probe rc 0 and cmp of the BACK probe rc 0.
  - `proto-hold` (slot HOLD): selftest 61/0, with its last case refusing as it should; check and build OK; write CLAR and write BACK each `STOP: write refused: slot RECORDS is HOLD`; the records unchanged.
  - Earlier runs (`proto0`, `proto1`, `proto`, `proto-w2`) were over drafts that differ only outside the texts, the table and the Stamp.
- **CHECK OK, as the prototype printed it:** `CHECK OK: n 288 m 339 X 150; texts 16; sources 13 equal; card quotes 8; P-G 188 189 equal; P160 merged 0b61c05f; lines 59 hold; same blob 1; main 9033a91a…; base 9033a91a…; open PRs []`.
- **BUILD OK:** CLAR probe `7038355d1df9`, BACK probe `e77cf694ed51`, history probe `8fb22cb30ba9`. The BACKLOG diff has 8 hunks; the CLAR probe holds C-289 to C-292 once each.
- **stamp_check:**
  - `--init` was run on `<d>stampcheck4/kit.md`, a byte-equal copy of the placed kit (`cmp` rc 0). That gave 92 claims.
  - I filled each claim by program (`<d>gen/fill_sidecar.py`).
  - Then `stamp_check.py <d>stampcheck4/kit.md` printed rc 0 and "92 claims, 92 measured".
  - The sidecar is `<d>stampcheck4/kit.md.measured`. It is not beside the kit, because the commission allows only two files there; copy it to `<kit>.measured` for your own check.

## What I did NOT run
- No write in the project, no Jira call (not even a GET), no mail, no `decision_queue.sh` verb but `show`.
- The seat's tmux and `cp` steps.
- I read B2628's VERDICT in its findings table and its counts and last lines, not whole. I read B2633 and B2638 whole.
- `NOTE MAIN moved` and `NOTE open PRs` were never printed in any run (main did not move, and no PR was open). The kit marks both as UNMEASURED.
- The seat-mode branch of the date refusal in `require_write` (it is skipped under PROTO).

## Questions (defaults assumed in the kit): 11
| Q | Topic | Default |
|---|---|---|
| Q1 | A C-entry per landing | yes, C-291 and C-292 |
| Q2 | Card ids in CLARIFICATIONS | none in the file; the map is in STATUS/READY |
| Q3 | Order of writes | CLAR → BACK → HIST |
| Q4 | 212: tick or note | note (DEV-24 not yet rewritten or approved) |
| **Q5 (STOP-CLASS for the stamp)** | 299: which set | record the tap word for word, quote the nearest set, settle nothing |
| Q6 | 303 | note (m2 met since PR 160) |
| Q7 | 280 | stands, nothing written |
| Q8 | Jira for 339 | none |
| Q9 | Info findings (B2633 I2, B2638 I1, I6) | no new items |
| Q10 | History | one entry |
| Q11 | Date | WRITE-DATE 2026-12-05; a write on another date is refused |

## Candidates (outside the closed list; nothing filed by this kit)
1. The deviation register's row DEV-24 needs rewriting as built (500/502/504 now keep the draft) and marking approved under C-289. Card option a's detail says "into the deviation register". `Registers/` belongs to no records seat in these kits, so this needs a commission. Owed item 212 closes with it.
2. A documents pass to write the option set into F43 and D19, after Q5. Owed item 299 closes with it.
3. The scanner gap described above (`datasec-oxpd-[a-z]` misses ids that go on with a digit).
4. B2633 I2 (a DEL row), B2638 I1 (two async-copy mutant rows) and B2638 I6 (Kestrel's transport buffers, for the next device kit).
5. Lane F (X271) is reported to hold 303's m1, i1 and i2. When it lands, a later pass ticks 303.

## Chain step inputs
The table is in the kit under "Chain step inputs". Every input exists at BASE or is made by an earlier step.

## UNMEASURED
- His board rows show `11:50` and `11:51` without seconds. The C-entries quote those minutes and the store's full times.
- How GitHub's parser reads LIMIT-Q's shapes (unchanged, item 339).

## Outside the fences (disclosure)
- Three Bash calls were refused by hooks before they ran, and I re-issued each: one `=====` separator, one unquoted `for … in $PAR`, and one call holding `cd` (a heredoc). Nothing ran in any of them.
- In my scratch lane `proto0` I copied the tool over the lane's own copy twice (`cp` without `-n`) while I fixed two selftest cases. Scratch only; nothing was deleted.
- Everything else is under `<d>` only. The two target files were written only once each.

LAST READ: Sat  5 Dec 2026 14:59:42 AEDT
