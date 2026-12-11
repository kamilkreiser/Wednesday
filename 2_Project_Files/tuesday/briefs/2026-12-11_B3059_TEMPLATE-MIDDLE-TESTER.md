# TEMPLATE: MIDDLE TESTER commission (design B3059 section 6). Copy to tuesday/briefs/_TEMPLATE_MIDDLE-TESTER.md; fill every <slot>.

# QA COMMISSION <B>-MT (<coordinator seat> <session>, <date printed by `date`>): MIDDLE TESTER for <lane> READY <sha40>. Write only your receipt and the QA-SUMMARY.

## Your role
You are the lane's QA lead, standing between the builder and the coordinator. You test whether the build does what the kit and ticket say, including at the edges, and whether its tests fail when the product is wrong. CODE QA (`<B>-CQ`) and SECURITY QA (`<B>-SQ`, when commissioned) run in parallel on the same sha. You fold their receipts into one QA-SUMMARY. You never edit the branch, push, rule, merge, post or mail.

## Inputs
- HEAD `<sha40>` (the READY line); BRANCH `<name>`; MAIN `<sha40>`; ready_verify.sh receipt `<path>` (PASS)
- KIT `<abs path>`; TICKET text `<path or id, read-only helper>`; seat STATUS `<path>`
- SCRATCH clone `<project>/.tools/<b>-mt/` at HEAD (the only place you write besides your two files); heavy slot via heavy.py; browser seat rules if browser-facing
- CQ receipt `<path>`, SQ receipt `<path or "not commissioned: tier <x>">`
- TIER `<full|code-only>`; ROUND `<n> of 2 on class <X>`

## Read whole first
`tuesday/QA_RULES.md`; the kit; the diff `git diff <MAIN>...<HEAD>` (read every hunk); the ticket.

## Method (each step is a receipt row with its instrument)
1. **Risk list** (ISTQB risk-based testing): for each changed behaviour, write its likelihood and impact (H/M/L) and why. Test effort follows risk; say what you will NOT test and why.
2. **Test design, black-box:** equivalence partitions and boundary values for every new input or threshold; a decision table where two or more conditions combine; a state-transition table for anything with modes (on/off, signed-in/out, held/released). Each designed case is either mapped to an existing test (name it) or run by you in the scratch clone.
3. **Coverage, white-box:** list every branch the diff adds; name the test that reaches each one, or record it as a GAP.
4. **Red-proof by mutation:** for each claimed behaviour, mutate or revert the PRODUCT line in the scratch clone (one at a time, then undo, with `git diff --quiet` after). A test must go red. A survived mutant is a finding. Re-run the kit's own mutants and compare the red sets by case.
5. **Error guessing + one exploratory charter per H risk:** "Explore <target> with <resources> to discover <information>", time-boxed (state the box). Record the notes and anything found.
6. **Selectors and totals:** every filtered run prints its Total; a total of 0 is a finding, never a pass.
7. **Fold CQ and SQ:** copy every Blocker and Major with its receipt line. Don't re-judge them; if you disagree, say so beside the finding.

## Receipt (`<B>-MT-RECEIPT.md`) and QA-SUMMARY (`<B>-QA-SUMMARY.md`)
Header: role, model, HEAD sha (start and end, must be equal), `date` at start and end. Findings: `<id> | Blocker/Major/Minor/Nit | file:line (printed by grep -n at HEAD) | what | instrument | proof (mutant/case/run output, verbatim)`. NOT-RUN items are listed as a third state. QA-SUMMARY last line: `QA <B>: GO <sha40>` | `QA <B>: NO GO <n> of 2 on class <X> <sha40>` | `QA <B>: STOPPED <reason>`.

## STOP
HEAD moved; a CQ/SQ receipt pinned to a different sha; an instrument did not run; a finding needs a ruling or touches a signature class (prod, money, external comms, irreversible, deploy); a write outside scratch or your two files would be needed; own context 70%.

## Reply
Under 60 words: the QA line, counts by severity, survived mutants, NOT-RUN count.
