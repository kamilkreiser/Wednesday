STARTABLE: YES for R453 after the stamp. `stamp_check.py` rc 0: 8 of 8 claims measured, 0 TODO. Read list 33446 B by its count: the kit 10197 B, `<project>/CLAUDE.md` 12166 B and the R452 STATUS 11083 B. That is under the 60 KB cap. The verdicts are substring-checked only and are not on the list.

# B3006 DRAFTER REPORT: kit R453 (records), Datasec / OXPd_2

Drafter B3006 (claude-opus-5-5), Thu 2026-12-10. Clocks by `date`: first read 23:26:58, records measured 23:27:12, PR 291 GET 23:27:27, panes 23:28:13, `<H>` GETs 23:28:47, sidecar measurements 23:30:31.

Writes: the kit `2026-12-10_B3006A_SEAT-R453_oxpd-records-pr291-landed-x437-verdicts.md` (10197 B, sha256 76d98c5b0e33d186, ASCII), its `.measured` file (8 lines, sha256 5e8ee00069906ee1) and this report. Scratch: `/private/tmp/claude-501/s/760489234080/scratchpad/b3006/`. The `--init` skeleton was moved there with `mv` (not deleted) before the filled sidecar was written. Nothing was written under `!CODING`.

## BLUF
- **No C-entry is owed.** The board words of 20:16:41 are already in CLARIFICATIONS as **C-386** (CLAR:4428, verbatim, double spaces kept). `Build as much of the apps` gives 1 in CLARIFICATIONS and 0 in BACKLOG. The control `keep going with the OXPd build` (C-388) also gives 1. Your commission's item 5 is therefore closed by grep, and the kit writes no CLARIFICATIONS byte. Step 4 re-runs the grep; a 0 there is a STOP.
- **Records are R452's after-state.** CLARIFICATIONS 45fd536852ae9667 (4442 lines, top C-388), BACKLOG 05754489b219a6b9 (3955 lines, top 495). The next free numbers are C-389 (not used) and **496**. R452's READY line matches your handover and ends `| 0 code bytes | 0 GitHub writes`.
- **Pull request 291 is MERGED.** By GET: merged true at 2026-12-10T11:17:57Z, merge 087be3f3, head 73a0af43. Main is 087be3f3 at 23:27:27 and 23:30:31, so main did **not** move. 087be3f3's tree f3f997b8 equals 73a0af43's. Check-runs: 7 of 7 success. Open PRs: 0.
- **Branch b2994a moved:** it is now at 277a23b9, one commit on a76762cd touching only PhoneLinkRoutes.cs and the Server README. This is X443's fix round, pushed and not landed. The kit's Notes cite `<H>` = a76762cd, the head the verdicts read.
- **One BACKLOG write.** It adds Notes (437's form, "this item is not ticked") on 132, 169, 193, 202 (PR 291, part met), 462, 463, 437 (the X437 verdicts) and 466 (status only). It files one new item, 496. **Nothing is ticked.**
- **PR 291's part-met lines.** I measured each at 087be3f3 by raw GET:
  - MF:141, MF:99, ODR:77-78
  - ODR:47-48, SPR:141-142, TR:147-148
  - SB:158, SPR:44-45
  - MB:12-14, which equals MB:267-275
  - the cells F07 nosize FT:138-140, F15 FT:320, S06 ST:146-148, S17 ST:449, S18 ST:464, U12 TU:244

  What stays open is at MF:187 (the download still takes a sizeless item), ODR:5 ("Nothing else.") and SB:131-133 (still "absent or empty"). Item titles were measured at BACKLOG 1004, 1299, 1483 and 1554.
- **193 and the shared Minor.** The Note says "comment fix in flight (Lane H part 2)", with no seat id, and no item is filed for it. X442's kit Rule 2 rewrites SB:132-133 (MEASURED in its kit).
- **Item 3d goes under 437 (no question needed).** 437's own Symptom is "TryHold returns the link's state without checking the key once the link is no longer Away", and V7B i1 is that exact path. At 087be3f3, PL:244-247 returns `_state` unchecked.
- **Item 496 is new (V7B m1).** `MaxSpent`, `TooManyPending`, `MaxHeld` and `phone table` each give 0/0 in CLARIFICATIONS and BACKLOG.
  - The nearest item is **448**: the agent sign-in's unauthenticated starts filling Entra's 64. It is a different path (the agent start, not expired phone links), so 496 says "See also 448" and does not duplicate it.
  - Where, at 087be3f3: PP:37-42 (MaxSpent 16, "leave the agent's sign-in 16"), PP:262 (counts Away and Matching only), PL:346-359 (time-outs end Expired).
- **462 and 463 are not ticked.** Both readers say 462 is half-met. For 463 the code is met but it has no cell. In any case nothing of X437 has landed. 466 gets the one status line "awaiting the product owner's ruling".
- **Frozen spans:** 12, each found once in its verdict (Python) and quoted once in the kit. All are FORBID-clean (r449 lines 27-29 plus the name rule). No seat id and no branch name goes into the records.

## Partition: do X442 and X443 allow a records seat beside them?
Panes at 23:28:13:
- %0 Tuesday
- %2185 "OXPd_2 X437 README fix round" (X443)
- %2188 "OXPd_2 lane H2 graph modules" (X442)
- %1519, %1520, %2186, %2187, %2189 and %2190 are host-titled shells

The two kits answer differently:
- **X442 (B3004A).** Its PARTITION row names "**records seats** (CLARIFICATIONS.md, BACKLOG.md)" as a beside row, so the paths are allowed. But its S3 says "Allowed beside: Datasec/OXPd2-X443 ... Any other OXPd2 pane appearing: STOP q." **An R453 pane would trip X442's S3 as written.** Its STATUS shows it passed Step 0 at 23:26:06. **It needs your ANSWER** naming Datasec/OXPd2-R453 as allowed beside.
- **X443 (B3005A).** Its S3 names only X442 ("X442 may launch beside later"). Its pane check is in REFUSE AT ONCE (Step 0, already passed at 23:23:36), and its PARTITION STOPs only on a seat that writes SRD or PR, which R453 does not. So it is **probably not tripped**. An ANSWER that names R453 beside keeps the two-sided rule.

## D-decisions
- **D1:** the kit keeps R452's shape and tools (`r452_prove.py` byte copy, sha d930ee38674759b7). Its one write is BACKLOG only, so the prover runs once. No staging is needed: Notes and the new item are inserts only, with no tick.
- **D2:** the kit is 10197 B, at the cap. The file:line list sits once in MEASURED, and Step 5 cites it by alias.
- **D3:** the read list is the kit, CLAUDE.md and the R452 STATUS (the template's form).

## Questions for Tuesday (defaults)
- **Q-1 Jira:** (a) none, S7 HOLD. (b) A comment on OXPD2-115 (item 463) naming the Note. 462 has no key, and 466's OXPD2-117 is untouched by the commission.
- **Q-2 437's Note:** (a) file it now, measured at a76762cd and marked not landed. (b) Wait for the landing.
- **Q-3 history.md:** (a) none.
- **Q-4 (report only):** the ANSWERs to X442 (needed) and X443 (advisable) naming R453 beside them. Default: send both at the stamp.

## UNMEASURED
- Jira was not queried, because I do not open credentials.
- The verdicts' mutant and red/green claims are RELAYED.
- Kam's board words are RELAYED by the commission, but C-386 holds them byte-equal to the commission's text (one grep hit for each of two sentences).
- Item 466's decision card is RELAYED.

## Outside the fences
None crossed. I used only read verbs: `gh api -X GET` under OXPd_2's GH_CONFIG_DIR, plus grep, sed, wc, shasum and ls. Hooks refused three commands before they ran, and each was re-issued clean:
- an unquoted `=====` separator, twice
- a stray `cd` at the end of a loop

DRAFTER B3006: DONE
