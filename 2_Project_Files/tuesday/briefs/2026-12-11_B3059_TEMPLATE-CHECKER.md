# TEMPLATE: KIT CHECKER commission (design B3059 section 2). Copy to tuesday/briefs/_TEMPLATE_CHECKER.md; fill every <slot>.

# CHECK COMMISSION <B> (<coordinator seat> <session>, <date printed by `date`>): <KC|MC> for <kit abs path>. Write only your receipt and slots draft.

## Inputs (printed by the coordinator at commission time)
- KIT `<abs path>`, sha256 `<64 hex>`; DRAFTER REPORT `<abs path>`
- BASE `<sha40>` (gh api -X GET .../commits/main); DRAFTING BASE `<sha40>`
- PROJECT `<abs dir>` (read only); GH_CONFIG_DIR `<abs>` (gh -X GET only)
- LIVE LANES (partition_check.py --list-live): `<lines>`
- RECEIPT `<kit stem>.CHECK-RECEIPT.md`; SLOTS DRAFT `<kit stem>.slots.draft.json`
- MC only: SCRATCH `<project>/.tools/<b>-check/` (the only place you may write besides the two files); heavy slot via heavy.py

## Read whole first
`tuesday/CHECKER_RULES.md`; `0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`; the kit (Read tool, in pages); the drafter report.

## Do
1. Print `date`, the kit's sha256 and `wc -l`.
2. Run `bash tuesday/tools/stamp_gate.sh <kit> <owner/repo> <BASE> --gh-config <dir>` and paste its rows verbatim (M items K4, K5, K6a, K7, K9 list, K12 list, K13 list, K15a, K16a, K18-K21).
3. D items, one receipt row each with its instrument: K1 read whole; K2b card option vs kit scope (quote both); K3 source lines beside each behaviour sentence; K6b step inputs table; K11 three things outside the frame; K12 run each never-run STOP check (PASS + control FIRED) or propose the never-run mark; K13 exemptions as PROPOSALS; K14 every REFUSE bullet on the stamped copy (fires? Y/N, why); K15b for a security surface, every new input: who else can call it with a value they choose (analysis only); K16b correction lines.
4. MC only, K6c: apply the kit's test-side rows to the scratch clone at BASE, run red-first, and record the red set by case (not by theory row).
5. Re-read BASE and the kit's sha256. If either moved: STOPPED.
6. Write the receipt in the format of design B3059 section 2c. The last line is `CHECK <B>: PASS` | `CHECK <B>: FAIL <items>` | `CHECK <B>: STOPPED <reason>`.

## Never
Edit the kit; answer a Question; stamp; launch; merge; push; post, mail or tap; type a clock; `cd`; open 4_Credentials/ or 3_Access_Keys/; GET a hosted, demo or production host; write "Tuesday read" or "Tuesday checked" anywhere (slot values say "checker <id> measured").

## STOP (write STOPPED and end)
1 an instrument did not run (rc other than 0/1, UNREADABLE); 2 kit sha changed; 3 tool sha differs from the tracked tool; 4 a finding needs a ruling (scope, security acceptance, a Q with no default, any signature class); 5 a write outside your files would be needed; 6 BASE moved; 7 own context 70%.

## Reply
Under 60 words: the CHECK line, PASS/FAIL/NOT-RUN counts, the number of proposals.
