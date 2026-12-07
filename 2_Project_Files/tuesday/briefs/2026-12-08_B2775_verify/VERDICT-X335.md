# VERDICT B2775 round 1: seat X335, head 5c289de8bb8d2d37b3745f67d16b211045bcdd5c (read-only gate)

## FOUND
- No blocking finding.
- LOW (note, no action): `WithoutHeaderLinks` removes the first occurrence of the links anywhere in the page, not only inside the header right (SharePointV2Tests.cs ~l.360-367, TeamsV2Tests.cs ~l.266-272). A first page that moved its links into the body would still pass. This matches Tuesday's Q-1 ruling ("remove exactly ONE copy"), and the header position is pinned by the PR 226 cells. Instrument: reading the diff.
- NOTE: the hosted check-runs on this head are 4 of 4 success (linux, windows, rules, secret-scan, run 47825556306), but the job logs return no content to this account. The totals 5568 and 1149 could not be re-read.

## Answers
1. NARROWER: yes. "Information" and "App guide" are out of both allowed sets (SV05 name list; Teams `Stray` set). Only one copy of `CommonLayout.HeaderLinks(app)` (CommonLayout.cs:82) is removed, and only for the first pages (SP: P[0] and an empty SitesPage; TM: P[0] and an empty TeamsListPage). A first page without the links fails the "no header links" assert. Deeper pages (SP: P[1..3] + Libraries + Folder; TM: P[1], P[2], Channels) get the full strict scan. Coverage matches BASE: SP 6 pages, TM 5 pages.
2. PLANTS: both present and asserted to red on the right thing. A deeper page with `<p>Information</p>` gives exactly ["Information"]. Links drawn twice: `Count(twice, links) == 2`, then after one removal Strangers/Stray is exactly ["Information","App guide"]. The `zzq` plant is kept, now on the first page with the links removed. By reading the code, the BASE tests allow "Information" and so would not see mSpInfo/mTmInfo, and the new tests red SV05/TV05 only. I did not re-run the mutants.
3. CELLS: no cell deleted, renamed or weakened. SV05, TV05, SR01, TP02 and P17 are kept; the diff has only summaries and the SV05/TV05 bodies. The corrected summaries (SharePointPlacesTests class, SR01, TP02) now state the header-right and context content. I read them against the code as described in the diff, but I did not read the SR01/TP02 asserts in full.
4. SCOPE: compare GET shows ahead 1, behind 0, exactly the 4 test files. The diff shows no product file. A grep of the test projects for B27xx, X33x, Tuesday and seat found nothing in the repository text. Main is still beb80bc7.
5. HOSTED: see NOTE above (conclusions success; totals not re-read).

## TESTED
- Full diff read, both test projects; compare GET; branch main sha GET; check-runs and run/jobs GET; P() page lists and Count helper in the head tree; HeaderLinks callers (SitesPage, TeamsListPage on SP/TM).

## NOT TESTED
- No build, test run or mutant run (read only). Hosted totals 5568/1149. The SR01/TP02 asserts versus summaries in full. S1 items (b) and (c) as recorded in STATUS.

## HOW
git show/diff/grep in the clone (read-only); `gh api -X GET` under the project GH_CONFIG_DIR.

GATE B2775-X335: GO WITH FINDINGS
