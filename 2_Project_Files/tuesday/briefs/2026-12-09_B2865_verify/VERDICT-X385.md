# VERDICT B2865 G2 round 1, seat X385 (kit B2860B), HEAD b7963b50f51b5bb29cd5a13d480380260f8682c4

STATUS last line: `READY B2860B-X385: b7963b50f51b5bb29cd5a13d480380260f8682c4` (as the commission expects). Compare by GET main...head: ahead 1, behind 0, 1 file (TeamsMessageTests.cs, +23 -0). Main still 2f709cf7; open PRs 0.

## FOUND
1. Info/Minor, TeamsMessageTests.cs M18 (HostWith): the host rows put the non-ASCII letter only in the FIRST label, directly after "files". A product change that checks only the first label, or only the path, would be caught (the path-only case by M05 webaccent). A change that lets a non-ASCII letter through in a LATER label (example, test), the port or the end of the host stays green. No such row exists. Instrument: read of the diff and of TM:223 (IsPrintableAscii runs over the whole cleaned text, so the product is sound; the hole is in what the rows can detect). Not a blocker; M16 and M18 together cover only one position.
2. Info, commit message trailer `Co-Authored-By: Claude Opus 5.5` (STATUS D7, declared). Not a defect.

No Blocker, no Major.

## ANSWERS
(1) YES. M18 rows pass through ContentUrlOf: TM:220 cut, TM:223 IsPrintableAscii(cleaned), then TM:224 Uri.TryCreate. Host is `https://files<letter>.example.test/s/scan-0001.pdf`. AssertAddressRule asserts (MalformedFileItem, 0, 0, 1 request) and the exact message for accenthost and cyrillichost, and for digithost it asserts 2 requests with contentUrl equal. Holes: see FOUND 1 only (later labels, other letters such as full-width, not tried; Q1 (a) chose three rows).
(2) YES. The diff is M18 and HostWith and the two summaries. The letters are `é` and `а` escapes. Added lines containing a byte >= 0x80: 0. No `-` lines, no existing cell, helper or row touched.
(3) YES, the rows can fail. logs/mt-mHostUnchecked.log lists exactly 3 [FAIL]: M05 weblead, M18 accenthost, M18 cyrillichost. The latter two fail at TeamsMessageTests.cs:385 (via AssertAddressRule's Equal at :441), expected (MalformedFileItem, 0, 0, 1), actual (null, -1, -1, 2), so a real assertion failure and not a time-out. digithost is not listed as failing, as predicted. Total 194, Failed 3. Census: logs/census-test.log, Server tests Total 1180, Errors 0, Failed 0.
(4) NO existing cell changes, skips or stops reaching its check. Diff is additions only and no existing member is renamed.
(5) YES. Push run 48136646924 on b7963b50: ci completed success, 4 jobs success (rules, secret-scan, windows, linux). Job logs: `total: 5932` on linux (x2) and windows (x2); `RULES: clean (1172 files)`; `Ran 162 tests`; GUARD clean 48/46 (linux) and 49/47 (windows). The `--allow-escape-sequences` flag does not exist in this gh; `gh run view --job <id> --log` printed the logs.
(6) Clean. No secrets, real addresses, B-numbers, seat ids or names found in the added lines (grep of the diff) or in the commit message; 0 non-ASCII bytes added.
(7) PRIOR WORK section is consistent with the repo: M18 and HostWith are absent at main, and the compare shows only one file touched. I did not re-run its branch-by-branch walk.

## TESTED
Diff read whole; TM:205-248; AssertAddressRule and ItemShape; kit and STATUS read whole; commit message; compare, run and job GETs; mutant and census logs.
## NOT TESTED
No build or test was run by me (commission forbids it). The IDN premise holds only on macOS arm64 (measured by the seat); hosted Linux and Windows run the ordinary rows green but without the mutant. Full-width and later-label hosts untested (FOUND 1).
## HOW
Read-only git verbs in the seat's clone, gh api GET and gh run view with the OXPd_2 GH_CONFIG_DIR, file reads.

GATE B2865-X385: GO WITH FINDINGS
