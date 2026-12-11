# COMMISSION B3071 (Tuesday s556, Fri 2026-12-11 evening): fix the four OXPd flow-1 kits after their CHECK receipts (B3070), same shape as B3064. One fixer per lane; your lane letter is in your launch prompt.

## Inputs
- Lanes: A = kit B3068A (X477, card blob codec); B = kit B3068B (X478, card pages); C = kit B3069A (X479, 1.9 card trigger handler); D = kit B3069B (X480, 1.9 device registration). Your kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_<kit id>_SEAT-*.md` (the one WITHOUT a suffix), its `.measured`, its drafter report (`2026-12-11_B3068_DRAFTER-REPORT.md` for A and B, `2026-12-11_B3069_DRAFTER-REPORT.md` for C and D: only your lane's part is yours), and its receipt `<kit stem>.CHECK-RECEIPT.md`. Read all of them WHOLE (Read tool).
- Receipts' last lines: A FAIL K11 K12 K13 K14 · B FAIL K13 K14 · C FAIL K11 K13 K15b · D FAIL K11 K13.
- Rules: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`; `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`; design `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md` section 1a.
- BASE `111a61569bf4e4625b97947ef26a22d304795754` (OXPd_2 main). Project `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` READ ONLY (git read verbs; `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api -X GET` only).

## Tuesday's rulings (this is Tuesday's decision, not Kam's; write it as "Tuesday ruling B3071")
R1 PARTITION: all four checkers found NO overlap; every lane runs in PARALLEL. Keep each kit's partition lines; add nothing shared.
R2 BRANCH REFUSALS: every `matching-refs/heads/<x>` refusal names the kit's OWN full lowercase id (`heads/b3068a`, `heads/b3068b`, `heads/b3069a`, `heads/b3069b`), never a shared prefix that a sibling lane's branch would trip; its control stays a branch that exists (e.g. `heads/b3050a`).
R3 SYNTHETIC SECRETS IN TESTS (lane D K13, and any lane with the same HOLDS conflict): HOLDS keeps its ban on any REAL secret, client id, key or token; it gains one exemption: cells may use made-up values that are visibly synthetic (a fixed test prefix, e.g. `test-` or all-zero / repeating bytes), defined once in the test file, never printed by product code into logs or output, and never resembling a real one. Write the exemption into HOLDS with this ruling's name.
R4 QUESTIONS: as B3064's R4 below, unchanged: apply each stated default EXCEPT one that accepts a security risk, changes behaviour a user or Kam sees, touches the device or printer, HP, Azure spend, a deploy, or anything irreversible: those go verbatim under FOR TUESDAY and the kit STOPs at that step.
R5 CHECKER PROPOSALS: as B3064's R5: apply each correction that fixes a fact, a selector, a census entry, a prediction, a REFUSE wording, a missing cell or a missing frame line, printing the source line you relied on. A proposal you reject: say why in one line. Every FAIL item ends FIXED (with the line) or HELD (with the reason).
R6 K6c: you do not build. Predictions stay PREDICTED; any difference is a STOP question at the seat's red-first step.
R7 Step 6 regex checks (lane A K12): a check that fires on text the SPEC itself requires (e.g. a base64 alphabet) is narrowed so it cannot match that text, and the kit says why; the narrowed check still fires on its planted control.

## Write ONLY
1. A copy of the original kit as `<kit>.pre-b3071` (cp, before any change).
2. The fixed kit (write to `<kit>.tmp`, then `python3 -c "import os;os.replace(...)"`). Keep it standalone; aim under 16 KB.
3. Re-run `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py` on the fixed kit as the drafter did (read its header for arguments; the `.measured` sidecar shows the earlier run) and paste rc + last lines in your report.
4. Report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3071<lane>_FIX-REPORT.md`: FAIL ITEMS (each FIXED/HELD with the line), PROPOSALS (applied/rejected), Q DEFAULTS APPLIED (list), FOR TUESDAY (verbatim questions, or "none"), OWNED FILES (final list), SEQUENCING (parallel or after which lane), kit bytes and sha256 (by program). Last line exactly: `FIX B3071<lane>: DONE`.

## Never
Edit another lane's kit; stamp; launch; push; fetch; mail, post or tap; type a clock; `cd`; open 4_Credentials/ or 3_Access_Keys/; GET any hosted/demo/production host; write "Tuesday read" or "Tuesday checked".

## Reply
Under 60 words: the FIX line, counts FIXED/HELD, number of FOR TUESDAY items, sequencing.
