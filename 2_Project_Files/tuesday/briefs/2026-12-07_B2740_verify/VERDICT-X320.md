VERDICT: GO

G1 code-only, round 1 of 2. Head 7380876b7361731bd376ed306dbdaa1a5fc5f327, base c3f26116536ebd5d8694cb851a4b4812f2336fe1 (main still equals base). Instrument: gh GET compare diff, contents at head, run logs.

## Answers
- Setting still off Basic: none. OptionLayout.cs:60-61 maps all eight ScanSetting values to Basic; the default arm still throws (:62). O17 asserts every enum value (8) is Basic.
- Cell still pinning the old split: none. Repo-wide code search for ScanGroup lists only OptionLayout.cs, ScanOptionsPage.cs, OptionViews.cs, OptionPageTests.cs. The tests diff updates O02, O03, O04, OptionPages(), C1 constants, and adds O17. Left-footer Next in C1BasicLeft is consistent with a 5-row Standard first page of 8 rows.
- Step-3 reds the only ones: STATUS reports 15 of 62 failed, exactly the kit's list (O01 x3, O02, O03, O04 x3, O06, O08, O10, O11, O12, O15, O17), with O17 showing Expected Basic / Actual Image. Not re-run by me (code-only gate).
- Files outside owned paths: none. Compare lists exactly OptionLayout.cs, Options/README.md, OptionPageTests.cs, each modified (+4/-6, +2/-3, +50/-22).
- README sentence (README.md diff): "Basic holds every scan setting, so Image and Pages hold none. A group with no setting is not linked, and drawing one is refused." True of the code.
- Empty tabs hidden: ScanOptionsPage.cs:41-48 (read at head) links a group only if a choice is in it; OptionViews.cs:169-172 throws for a group with no choice. Neither file changed. O17 asserts no ?group=image or ?group=pages link and both views refused.
- Hosted PASS: run 47727155004 on head, conclusion success. Logs: total 5343 (x2 per leg), skipped 4 and 21, Ran 162 tests, RULES clean 1136 files. Main's push run 47707375234 (c3f26116, success, push): total 5342, skipped 4 and 21, 162 tests, rules 1136. So 5342+1=5343 and rules +0 agree.

## Findings
- None blocking.
- F1 (note, not a defect): the commit message carries no Co-Authored-By trailer (STATUS D5, frozen text). Tuesday's call.
- F2 (note): the lone Basic link and eight one-row pages on Compact are accepted design (Q-1 a), unchanged.

## TESTED (read by me)
Full branch diff; OptionLayout.cs whole head file to line 90; ScanOptionsPage.cs 15-60 and OptionViews.cs 160-180 at head; STATUS and kit; head and main run conclusions and log numbers; repo code search for ScanGroup.

## NOT TESTED
No build, no test run, no clone; Step-3 red list and the 62 total rest on STATUS, not re-run. CodeQL, M577 look, host routes not covered. Rendered HTML constants (O01 per-profile) not byte-checked by hand; hosted green on both OSes is the proof.
