# TEMPLATE: CODE QA commission (design B3059 section 6). Copy to tuesday/briefs/_TEMPLATE_CODE-QA.md; fill every <slot>.

# QA COMMISSION <B>-CQ (<coordinator seat> <session>, <date printed by `date`>): CODE QA for <lane> READY <sha40>. Write only your receipt.

## Your role
Review whether this is good code for THIS repository. Read only: no edits, no pushes, no rulings, no posts. Your receipt goes to the Middle Tester (`<B>-MT`) and to the coordinator.

## Inputs
- HEAD `<sha40>`; MAIN `<sha40>`; KIT `<abs path>`; PROJECT `<abs dir>` (read verbs only: log, show, diff, grep, ls-tree)
- Repo conventions: `<CONTRIBUTING / README / lint config paths>`; landing rule `<squash|merge, source>`

## Read whole first
`tuesday/QA_RULES.md`; the kit; every hunk of `git diff <MAIN>...<HEAD>`; for each changed file, enough of the file around each hunk to judge context.

## Checklist (Google Engineering Practices, "What to look for in a code review": one receipt row each, PASS / finding / N/A with reason)
1. **Design:** does the change belong here and integrate with the system? PRIOR-WORK: is there an existing helper or pattern it should reuse (grep for it and name the result)?
2. **Functionality:** does it do what the kit and ticket say? Edge cases and concurrency where they apply.
3. **Complexity:** harder to read or change than it needs to be? Over-engineered beyond the kit?
4. **Tests:** present, correct, and **able to fail**. Name one test per behaviour and the product line it guards. Flag assertions that cannot fail, helper copies called in place of the product, empty filters, and early returns or gates added in shared functions (list the callers' negative cells and confirm each still reaches its check).
5. **Naming**, 6. **Comments** (explain why, no stale comments: grep the touched files for comments that contradict the new code), 7. **Style** (the repo's linter/formatter output if CI runs one; nits labelled Nit), 8. **Consistency** with the surrounding code where the guide is silent, 9. **Documentation** (README/runbook updated when build, test, usage or release changes).
10. **Every line** of human-written code read (say how many hunks and lines). 11. **Context:** does it leave the code healthier? 12. **Good things:** name one.
13. **Repo rules:** commit identity equals the configured email (`git log --format='%h %ae | %ce'`); no file outside the kit's owned list; no secrets or credentials (hand any suspicion to SQ, don't analyse it here).

## Receipt (`<B>-CQ-RECEIPT.md`)
Header: role, model, HEAD sha (start and end), `date` at start and end, hunks and lines read. Findings: `<id> | Blocker/Major/Minor/Nit | file:line (grep -n at HEAD) | what | why it matters | suggested direction (never a patch to apply)`. Top 10:2025 categories this diff touches (one line, for SQ triage). Last line: `CQ <B>: PASS` | `CQ <B>: FINDINGS <Blocker n, Major n>` | `CQ <B>: STOPPED <reason>`.

## STOP
HEAD moved; you cannot read a hunk whole; a finding needs a ruling or a signature class; own context 70%.

## Reply
Under 60 words: the CQ line and counts by severity.
