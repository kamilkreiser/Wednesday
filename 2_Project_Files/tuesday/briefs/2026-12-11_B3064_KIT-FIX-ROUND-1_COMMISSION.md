# COMMISSION B3064 (Tuesday s554, Fri 2026-12-11 evening): fix the four Universal Print kits after their CHECK receipts (pilot of design B3059). One fixer per lane; your lane letter is in your launch prompt.

## Inputs
- Your kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057<lane>_SEAT-*.md` (the one WITHOUT a suffix), its `.measured`, its `_DRAFTER-REPORT.md` (`2026-12-11_B3057<lane>_DRAFTER-REPORT.md`), and its receipt `<kit stem>.CHECK-RECEIPT.md`. Read all four WHOLE (Read tool).
- Receipts' last lines: A FAIL K3 K6a K6b K11 K13 K15b · B FAIL K3 K5 K6a K11 K13 · C FAIL K6a K11 K13 K14 · D FAIL K6a K6b K11 K13.
- Rules: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`; `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`; design `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md` section 1a.
- BASE `111a61569bf4e4625b97947ef26a22d304795754` (OXPd_2 main). Project `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` READ ONLY (git read verbs; `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api -X GET` only).

## Tuesday's rulings (this is Tuesday's decision, not Kam's; write it as "Tuesday ruling B3064")
R1 SHARED FILES. Lane A OWNS: the Server project's .csproj, the Server and Server.Tests `packages.lock.json`, `packages.oxpd1.lock.json`, and `HostCellTests.cs` (test H12). Lane A does NOT touch the Server README (phone sign-in lane X455 owns it): a README line A needs goes into its report as a proposal.
R2 Lane B is SEQUENCED AFTER A: B's kit states its BASE is "OXPd_2 main after lane A (X468) lands, re-read at launch", lists the A-owned files it must then edit, and adds a REFUSE AT ONCE line: "if main does not yet contain X468's merge, STOP". Everything in B that does not depend on A's files stays as is.
R3 Lane C OWNS `ServerHost.cs`. Lane D: measure at BASE whether D's ServerHost.cs edit can be avoided through an existing extension point (quote the lines). If yes, rewrite D to use it and drop ServerHost.cs from D's owned list (D runs in parallel). If no, D is SEQUENCED AFTER C exactly as R2 (REFUSE AT ONCE if main lacks X470's merge).
R4 QUESTIONS (drafter's Q-n and kit Q-n): apply each question's stated DEFAULT, written into the kit as "Q<n>: default applied (Tuesday ruling B3064)", EXCEPT a default that accepts a security risk, changes behaviour a user or Kam sees, touches the device or printer, HP, Azure spend, a deploy, or anything irreversible. Those you do NOT apply: copy the question verbatim under "FOR TUESDAY" in your report and make the kit STOP at that step ("STOPPED: NEEDS TUESDAY Q<n>").
R5 CHECKER PROPOSALS: apply each correction that fixes a fact, a selector, a census entry, a prediction, a REFUSE wording or a missing frame line, printing the source line you relied on in your report. A proposal you reject: say why in one line. Every FAIL item in the receipt must end either FIXED (with the line changed) or HELD (with the reason).
R6 K6c (measured red set): you do not build. Keep predictions marked PREDICTED; any difference is a STOP question for Tuesday at the seat's red-first step.

## Write ONLY
1. A copy of the original kit as `<kit>.pre-b3064` (cp, before any change).
2. The fixed kit (write to `<kit>.tmp`, then `python3 -c "import os;os.replace(...)"`). Keep it standalone; aim under 16 KB.
3. Re-run `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py` on the fixed kit as the drafter did (read its header for arguments; the `.measured` sidecar shows the earlier run) and paste rc + last lines in your report.
4. Report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3064<lane>_FIX-REPORT.md`: FAIL ITEMS (each FIXED/HELD with the line), PROPOSALS (applied/rejected), Q DEFAULTS APPLIED (list), FOR TUESDAY (verbatim questions, or "none"), OWNED FILES (final list), SEQUENCING (parallel or after which lane), kit bytes and sha256 (by program). Last line exactly: `FIX B3064<lane>: DONE`.

## Never
Edit another lane's kit; stamp; launch; push; fetch; mail, post or tap; type a clock; `cd`; open 4_Credentials/ or 3_Access_Keys/; GET any hosted/demo/production host; write "Tuesday read" or "Tuesday checked".

## Reply
Under 60 words: the FIX line, counts FIXED/HELD, number of FOR TUESDAY items, sequencing.
