STARTABLE: YES after the stamp (kit B3009A, seat X444). Words-only round on X442's a47cf0a7; main still 087be3f3 at 23:57:50.

# B3009 DRAFTER REPORT: OXPd_2 X444, the X442 words-only fix round

Drafter B3009 (claude-opus-5-5), Thu 2026-12-10. `date` reads: 23:54:47 (start), 23:55:03, 23:57:29, 23:57:50 AEDT. The kit did not exist at start.

Files written:
- kit `2026-12-10_B3009A_SEAT-X444_oxpd-x442-readme-fix-round.md` (8990 B, ASCII only, Stamp S1-S7 `____`, last line `READ-WHOLE-BY-TUESDAY: ____`);
- its `.measured` sidecar: 15 of 15 claims measured; `stamp_check.py` rc 0 in launch mode, and rc 0 in stamp mode with `STAMP_CHECK_REPO` = the X442 lane clone at a47cf0a7 (clone `status --porcelain` 0 lines after);
- this report.
Scratch: `/private/tmp/claude-501/s/183735985223/scratchpad/b3009/` (`proto/` prototype files, `tools/proto.py` the round-trip program, `tools/words.py` a copy of the `<src>` scanner).

## BLUF
- ONE frozen replacement in `src/Datasec.Suite.OneDrive/README.md:48`: `only by case,` becomes `only by the case of an id or of a query name,`; the rest of the sentence (47-49) kept.
- Blob by round trip of the kit's own text: a2b0977ff1 (a47cf0a7) -> `e48c3863e0d0cfba2ef8a148b495ad5f5fe38be4`; 112 lines; line 48 becomes 142 characters (the file already holds lines of 255, 305 and 334).
- Message frozen (10 lines, sha256 `b9486c2d6427a842057382fd5b50f2b5a5f38f61518ee1ef5ba03a7b9a29aab8`).
- Checks: build 0 warnings; OneDrive tests total 99, failed 0 (RELAYED from X442 `logs/green-OneDrive.log`); `RULES: clean (1217 files)`; words, X4nn, non-ASCII; hosted `--total 6254 --rules 1217` (guards 48/49), or moved main's numbers +5.
- No whole-solution run (Q1 a; the template's rule: a whole run is for code rounds). Gate after: G1 round 2, one reader.

## Re-measured base (by GET, OXPd_2 GH_CONFIG_DIR, 23:55:03 and 23:57:50)
- Branch `b3004a/x442-oxpd-graph-modules-h2` = a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2 (the only `heads/b3004a` ref; control `heads/b2836` 4; `heads/b3009` 0).
- main = 087be3f3ba9b8251d806ed97f546a18bd657afbf (not moved). Open PRs: 292 only (`b2994a/...`, head 277a23b9, open, merged=false).
- `<lane>` `.tools/b3009a-x444` absent; no `x444` name in `<briefs>`. dotnet 10.0.404. `<src>` sha256 first-16: clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (= X442's S6).

## The fix beside its code (printed in the kit, at a47cf0a7)
- MB:96 `requested` set ordinal; MB:253 host compared OrdinalIgnoreCase (and `GetLeftPart` MB:262 normalises the host), so host case is caught as a loop; MB:256 base path `StartsWith` ordinal and MB:257 `IsChildrenPath` (MB:272-275, list patterns on literal `me`/`drive`/`drives`/`root`/`items`/`children`) refuse fixed-segment case as NextLinkElsewhere (MB:259). Case survives only in an id (`string item`/`string drive`) or in the query. True as the NEW text says.
- BACKLOG 132's words: `<project>/BACKLOG.md:1006` (project folder file, not a repo path; line 1011 says it was read at main 087be3f3): "by the case of an id or of a query name". `grep -ic` 1.

## Words checks on the frozen subject and message (as commissioned, ledger s537)
- `python3 -I words.py commit-message-x444.txt added.txt` -> every class 0, bytes outside ASCII 0, `WORDS: clean (2 files)`, rc 0.
- `words.py --control` -> `CONTROL FIRED: 13 of 13`, harmless line 0, rc 0. Extra control: a file holding "a review here" -> rc 1.
- `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: message 0, added line 0; control `x _X444_ y` 1.
- Added lines: 1. Non-ASCII: 0 in message, added line, whole edited README, kit.

## Read list (`wc -c`)
Kit 8990 + `<project>/CLAUDE.md` 12166 + ranges at a47cf0a7: ODR 40-52 1208, MB 94-97 and 240-279 2543, BACKLOG.md 1004-1011 4239 = **29146 B**, under 60 KB. (stamp_check counts ranged files whole as an upper bound and passes them under its rule (a).)

## D-decisions
- D1. Single-line OLD/NEW (the template's form) rather than a rewrap of 47-49: no repo rule on README line length (repo_rules.py has none; the file has longer lines), and a one-line diff keeps the round words-only and the check trivial.
- D2. Owned check after a rebase is `HEAD~1..HEAD` = `M` ODR, plus `<main>..HEAD` = X442's 9 and count 2. The template's `diff <old sha> HEAD` form would list PR 292's paths after a rebase, a false STOP.
- D3. The message carries the Co-Authored-By trailer (template shape); a47cf0a7's own message is the subject alone.
- D4. Plant is MB (X442's read-only path); lock files: X442 changed none (diff 087be3f3..a47cf0a7 0 lock files).
- D5. Main moved: hosted `--total` = moved main's + 5 (X442's +5; this round adds none), guards and rules from main's push run.

## Questions for Tuesday (each with a default)
- Q1 (in kit) whole-solution run: default (a) none; hosted is the whole check.
- Q2 (in kit) main moved: default (a) rebase + `--force-with-lease=b3004a/x442-oxpd-graph-modules-h2:a47cf0a7...`.
- Q3 (report only) also widen to "the case of an id or of a query name or value"? A query value's case also survives the ordinal compare, but the commission says BACKLOG 132's own words. Default: no, BACKLOG's words as ruled.

## UNMEASURED
- Any build or test of the edited file (none run; README only, no test reads it: not re-grepped this round, RELAYED from B3005's README grep pattern).
- Panes and heavy slot (Tuesday's S3).
- Whether PR 292 lands before the seat starts.

## Outside the fences
None crossed. Read-only git verbs (`--no-optional-locks` show, ls-tree, diff, log, rev-parse, status, cat-file) on the X442 lane clone; `gh api -X GET` only; one `dotnet --version`; nothing written in `!CODING`; no `4_Credentials`/`3_Access_Keys` file opened. Hooks refused two Bash calls before they ran (an unquoted `======`; an unquoted `$G` command word); both re-run in fixed form.

DRAFTER B3009: DONE
