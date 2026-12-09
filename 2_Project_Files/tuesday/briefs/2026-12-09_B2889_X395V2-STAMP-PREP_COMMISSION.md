# B2889: STAMP prep for kit X395 v2 (B2887A), Datasec / OXPd_2 only

Commissioned by Tuesday s509, 2026-12-09. Read-only. Output: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2889_X395V2-STAMP-PREP.md`, last line `B2889 DONE: <n> findings, <m> STOP-class`.

## Job
Kit to check: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md` (read it WHOLE with the Read tool). Its drafter report: `..._B2887_DRAFTER-REPORT.md`. The v1 prep that the v2 answers: `..._B2885_X395-STAMP-PREP.md` (17 findings; check each is fixed in v2 or still stands). Stamp checklist: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (16 items; read whole).

**Main moved since the kit was drafted:** drafted at f810c296; OXPd main is now `586ff2953b9738671fd8f7eb37f8eec6aabf734c` (PR 271, X396: `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, Hub README, `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`). A second lane X397 (`contracts/oxpd2/generator/**`, +8 tests, branch `b2886a/x397-generator-b11-shapes`) may land before X395: give S2 for both orders.

Do, at 586ff295 unless stated, each with MEASURED / DERIVED / RELAYED marks and the instrument inline:
1. Checklist item 3: every kit sentence about what code or tests DO (WHY lines, Rules 1-8, CENSUS, SECURITY, PLACES), source line printed beside it. Note any line that moved because of PR 271 (esp. `HB/PhoneSignInPage.cs:247`, `:313`, `:55`, `HB/README.md:39,51`).
2. Item 2: who decided. Run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/decision_queue.sh show datasec-oxpd-security-defaults-530035-1208` (find the tool with `ls` if the path differs; read its header first). Read `tuesday/briefs/2026-12-08_B2810_SIGNIN-OPTIONS.md` and report what option 3 and option 5 are. Expected (Tuesday's reading, verify): option 3 = one-time link; the kit builds option 3 under Kam's board words 2026-12-08 14:25:24 "lets go with option 3 and 5. Option 3 is immediate and 5 is added as a build path while we are testing the solution" (check with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh 2026-12-08` or its header's date argument). Propose the exact S1 who-decided sentence.
3. Items 5, 6, 13: the four mutants (Step 4). For each: does OLD occur exactly once in the file as it will stand after Rules 1-8 (the anchors A1-A4 of Rule 6), does NEW compile in principle (types, namespaces, `using`s present in that file at BASE: print them), and is its expected red list consistent with the CENSUS (each cell named exists or is new; no red expected outside the 27 labels). Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a/mutants_c3.py` for MATCH semantics (line ~140) and the suite/label rules. Count CENSUS cases: 50 at BASE, DERIVED 47: re-derive.
4. Item 14: each REFUSE AT ONCE line, read against a correctly stamped kit and the tree today (e.g. `matching-refs/heads/b2883a` by GET must be 0; control `heads/b2836` 4; `<project>/.tools/b2883a-x395` must not exist; an `x395` name in Briefs). Say which fire today.
5. Item 15: security surface. For every new input (`Start(device)`, `LinkOf(binder)`, `FindLink(link)`, the QR route, the cookie), who else can call it with a value they choose? Compare with the kit's SECURITY paragraph.
6. Item 16: grep the kit for state words (`not landed`, `in build`, `live`, `drafted`, `stopped`, `owed`) and lane/PR names (X394, X396, X397, PR 269, 270, 271); list each that main 586ff295 falsifies, with the corrected wording.
7. S2 numbers: hosted total and rules count. X396's STATUS (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2883B_X396_STATUS.md`) and X397's (`..._B2886A_X397_STATUS.md`) carry their measured totals; the kit's own delta is -3 (Step 3). Give total and rules for: X395 alone on 586ff295; after X397 lands.
8. S6: sha256 of the five files in `<src>` (clone.py, heavy.py, hosted3.py, mutants_c3.py, words.py), printed by `shasum -a 256`.
9. Kit size: it is 13.8 KB against the 6-10 KB brief rule; say only whether anything in it is now dead (fixed by PR 271) and can be cut at the stamp without new behaviour.

## How
- Code read ONLY by `gh api repos/datasecau/OXPd_2/contents/<path>?ref=<sha>` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`, into your own scratchpad. In the OXPd_2 checkout: git read verbs only, never fetch/checkout/worktree; prefer GET.
- Every zero gets a positive control from the same file. Clocks from `date` in the same command. Never `cd` (a hook refuses it). Never discard stderr.

## Do not
Edit the kit, write a `.measured` file, write anything in any project folder, run a git write verb, launch, message, post or mail anyone. You do not stamp: Tuesday stamps. Recommendations are marked RECOMMENDATION; new behaviour for a state machine is a Question with a default, never a stamp line.
