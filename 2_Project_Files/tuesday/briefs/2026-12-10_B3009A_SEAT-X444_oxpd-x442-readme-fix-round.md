From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X444 (kit B3009A): words-only fix round on X442's `a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2`** (Tuesday's ruling after G1 round 1 GO/GO, not the product owner's). ONE new commit on the same branch; Tuesday lands both (squash) after G1 round 2 (one reader). **No code, test or reply change; one file.** Drafter ran no build: a failure traced here is a STOP question.

## WHY (MEASURED by drafter B3009, `git show a47cf0a7:<path> | awk`, after `date` read 23:55:03; `ODR` = `src/Datasec.Suite.OneDrive/README.md`, `MB` = `src/Datasec.Suite.OneDrive/MyDriveBrowser.cs`)
- **Fix (i), verdict B Minor B1:** `ODR:47-48` say a next link that differs "only by case" is requested once more. Wider than the code: case in the host is folded and caught as a loop; case in a fixed segment fails `IsChildrenPath` (refused, never requested). Code at a47cf0a7:
```
MB:96   HashSet<string> requested = new(StringComparer.Ordinal);
MB:253  || !string.Equals(next.Host, _base.Host, StringComparison.OrdinalIgnoreCase)
MB:256  || !next.AbsolutePath.StartsWith(_base.AbsolutePath, StringComparison.Ordinal)
MB:257  || !IsChildrenPath(next.AbsolutePath[_base.AbsolutePath.Length..]))
MB:259  throw new OneDriveBrowseException(OneDriveFailure.NextLinkElsewhere, page, 0);
MB:262  string target = next.GetLeftPart(UriPartial.Query);
MB:263  return requested.Contains(target) ? throw new OneDriveBrowseException(OneDriveFailure.PagingLoop, page, 0) : target;
MB:272  ["me", "drive", "root", "children"] => true,
MB:273  ["me", "drive", "items", string item, "children"] => IsItemId(item),
MB:274  ["drives", string drive, "root", "children"] => IsItemId(drive),
MB:275  ["drives", string drive, "items", string item, "children"] => IsItemId(drive) && IsItemId(item),
```
So a case change survives only in an id (`string item`/`string drive`) or in the query (kept by `GetLeftPart(Query)`, compared ordinal). BACKLOG 132's own words (`<project>/BACKLOG.md:1006`, project folder, read with main at 087be3f3): "a next link that differs from a requested one by the case of an id or of a query name, an escaped comma or dollar sign, or an empty query is requested once more before its repeat is caught".

## RULES (CLOSED; any other edit, or a count not 1: STOP)
1. Apply by ONE program, OLD1 counted exactly 1 in `ODR`, replaced, written temp + `os.replace`. OLD1 and NEW1 are each the whole text after `OLD1: ` / `NEW1: `:
```
OLD1: requested only by case, by an escaped comma or dollar,
NEW1: requested only by the case of an id or of a query name, by an escaped comma or dollar,
```
2. Then `git hash-object ODR` = `e48c3863e0d0cfba2ef8a148b495ad5f5fe38be4` (drafter's round trip of this kit's text on a47cf0a7's blob; 112 lines; `ODR:48` 142 characters, the file has longer). Else: STOP question, never hand-edit. Verdict B's B2, B3, B4 and verdict A's Infos are records only: no edit for them.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3009a-x444`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3004a/x442-oxpd-graph-modules-h2` (push only it); launch name `Datasec/OXPd2-X444`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder, first on `PATH`. Tuesday lands by SQUASH (`<project>/CLAUDE.md:82`); the seat opens no PR, never merges.
**OWNED PATHS** (`<lane>/gate/owned_x444.txt`): `diff --name-status --no-renames HEAD~1 HEAD` exactly `M` of `ODR`; `diff --name-status --no-renames <main> HEAD` exactly X442's 9 (`M` each; `ODR` among them); `rev-list --count <main>..HEAD` = 2. **Any other path: STOP.** PARTITION: a seat beside on `ODR`: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3004a` not exactly the one branch at `a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2` (by `gh api -X GET`); main not S2's (S2 may name a move); dotnet not 10.0.404; an `x444` name in `<briefs>` but this seat's; a pane S3 refuses; blob `ODR` at a47cf0a7 not `a2b0977ff1`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B3009A_X444_STATUS.md`: `PROGRESS B3009A-X444: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command; temp + `os.replace`).
1. **Setup.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools; owned list; `<lane>/gate/commit-message-x444.txt` (Step 1a), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch` to the branch at `a47cf0a7`. Main past a47cf0a7's parent `087be3f3` (PR 292 may land first; its paths are disjoint): `rebase` onto main (conflict on any path: STOP), and Step 5 pushes with `--force-with-lease=b3004a/x442-oxpd-graph-modules-h2:a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2`; not moved: a plain push. **PRIOR WORK** (`gh api -X GET`): an open PR on `ODR`, or a branch other than this one changing it unlanded: STOP. WHY lines re-printed by `grep -n` (mismatch: STOP question).
1a. Message file, whole, frozen (10 lines, LF, final LF; sha256 `b9486c2d6427a842057382fd5b50f2b5a5f38f61518ee1ef5ba03a7b9a29aab8`, else STOP):
```
OneDrive README: the next-link repeat note names the case of an id or of a query name

- The OneDrive README's next-link limit now says that a link differing
  only by the case of an id or of a query name is requested once more.
  Case in the host is folded and caught as a repeat; case in a fixed
  path segment is refused before any request.

Words only: no code, test or reply changes.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```
2. **Rules 1-2.** Then via `heavy.py` (`CI=true -p:NuGetAudit=false`; restore `--locked-mode`): restore; build Release, `0 Warning(s)` and `0 Error(s)`; `dotnet test --project tests/Datasec.Suite.OneDrive.Tests/Datasec.Suite.OneDrive.Tests.csproj` total `99` (RELAYED: X442 lane `logs/green-OneDrive.log`), `failed: 0`; total 0: STOP. **No whole-solution run** (Q1 a: the template's whole run is for code rounds; hosted runs every leg). No other test project (no other path).
3. **Chain:** `git add` the 1 by name; OWNED PATHS by program (plant `MB`: fires; quarantine); lock files equal a47cf0a7; `python3 -I build/repo_rules.py .` prints `RULES: clean (1217 files)` (main moved: main's count, read from main's push run).
4. **CHECKS (X442's Step 5):** `words.py` on the message and the added lines, `WORDS: clean (2 files)`, exit 0; `--control` `CONTROL FIRED: 13 of 13`; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both, 0 (control `_X444_` fires); non-ASCII ADDED 0; added lines 1.
5. **Commit, push, hosted.** ONE commit `-F` the message; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -2`; push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total 6254 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (a47cf0a7's run 48547725646). Main moved: `--total` = moved main's hosted total + 5, `--rules` its count, guards its counts (read by `hosted3.py` on main's push run). Hosted red: STOP, never re-run.
6. ~70% context no new step; ~75% `<briefs>/2026-12-10_B3009A_X444_HANDOVER.md`, last line `HANDOVER B3009A-X444: next <step> | done <steps>`.
7. STATUS: PRIOR WORK, the blob, rebased or not, the build and test lines, 247, 204, NOT RUN; FOR RECORDS: verdict B Minor B1 met at `<sha40>`. **LAST LINE:** `READY B3009A-X444: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` range at a47cf0a7: `ODR` 40-52; `MB` 94-97, 240-279; `<project>/BACKLOG.md` 1004-1011. 247 (a Server.Tests cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`; `Assert.Single()` empty or `TimedOut`/`Answered`): RECORDED, never a STOP; hosted red: STOP. No Graph, printer, tenant, Azure, human message; quarantine; no B-number or seat id in the repo. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 whole-solution run: (a) none, hosted is the whole check; (b) one local. Q2 rebase if main moved: (a) rebase + lease push; (b) STOP.

## Stamp
- (S1) STAMP: Tuesday s538 at 00:00 (Opus 5.5). Checklist run: kit and drafter report read whole with the Read tool; who-decided: the fix round is Tuesday's ruling after G1 round 1 (B3008A/B GO), written as such, no product-owner claim; every WHY line re-printed by Tuesday from git show a47cf0a7 (MB 96, 253, 256, 257, 259, 262, 263, 272-275; ODR 47-49): all as the kit says; BACKLOG.md:1006 holds 'by the case of an id or of a query name' (count 1). Rule 1 round-tripped by Tuesday on a scratch copy of a47cf0a7's blob a2b0977ff174: OLD1 count 1, NEW blob e48c3863e0d0cfba2ef8a148b495ad5f5fe38be4; Step 1a message sha256 b9486c2d... and 10 lines reproduced; words.py on message + added line WORDS: clean (2 files) rc 0, --control 13 of 13; seat-id regex 0 and 0 (control 1). MAIN MOVED since drafting: PR 292 landed (squash 70711e0b, 12:59:17Z, 10 files: Entra, Server/Oxpd1, Server README and their tests; disjoint from X442's 9); the frozen texts name it only as 'may land first', true; the seat takes the rebase path.
- (S2) BASE (branch sha40; main sha40; hosted Total; rules count): branch b3004a/x442-oxpd-graph-modules-h2 = a47cf0a7a4cb124cbc39911b9b9d01ee27923ae2 (drafter's GET 23:57:50; seat re-checks at Step 0); main = 70711e0b6c28d9ff78efee2be572e76f9f27b2f1 (gh GET 23:59:23; MOVED from 087be3f3 by PR 292, one parent 087be3f3). Rebase onto 70711e0b, lease push. Hosted --total = main 70711e0b's push-run hosted total + 5, --rules and guards from that run, read by hosted3.py (not measured at this stamp: main's push run was in progress at 23:59).
- (S3) PANES AND SLOT: No OXPd seat pane live at the stamp (tmux list-panes -a: 3 panes, 0 OXPd titles); heavy slot free; load1 3.54 at 23:59. Kits X445 (Lane P), X446 (Lane A), X447 (Lane F) are being drafted for other directories; none touches ODR. A seat beside on ODR: STOP.
- (S4) Q-ANSWERS: Q1 a (no local whole-solution run; hosted is the whole check). Q2 a (main HAS moved: rebase onto 70711e0b + --force-with-lease pinned to a47cf0a7). Q3 (report only): NO, keep BACKLOG 132's words: a query VALUE's case is significant to Graph (a token differing in case is a different link), so only a query NAME's case is a missed repeat.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json 2026-12-10 23:53:08) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 58%.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum at this stamp; equal to X442's S6).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 00:15; push by 01:15; READY by 01:45; hard stop 02:15 (HANDOVER per Step 6).

READ-WHOLE-BY-TUESDAY: DONE
