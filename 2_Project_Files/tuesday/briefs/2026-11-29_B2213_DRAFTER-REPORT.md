STARTABLE: YES (after the Stamp: S2 BASE, S3 panes, S4 answers Q1, Q2 and Q3 "a" in words, S8 the runner's sha256)

# B2213 DRAFTER REPORT: seat X107, Teams slice 2 (the id-rule fixes of gate B2208, then the upload into a channel's files folder)

Read-only drafter (Opus) for Tuesday s338, commission `2026-11-29_B2211-B2219_OXPD-WAVE3-KITS_COMMISSION.md` section 3. First `date`: Sun 29 Nov 2026 09:22:42 AEDT; kit written about 09:42; sidecar about 09:47; this report after 09:48:28. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2213/` (below `<d>`).

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2213_SEAT-X107_oxpd2-teams-slice2-upload.md` (274 lines, sha256 `d09618f5...` at 09:48) + `.measured` (233 claims, 233 measured; `stamp_check.py <kit>` rc 0; 9 unfilled slot lines = S1 to S8 and the last line). Seat tools: `<d>/seat-tools/` (8 files). Prototype (no compiler has read it): `<d>/sim` (scratch git repository, BASE commit `19fba803`, tree `8cd196ac` = main's tree; the prototype staged). Filler and notes: `<d>/scripts/fill.py`, `<d>/scripts/manual.txt`.

## BLUF
1. **One kit, both halves, NOT split** (Q1). The fix half changes five lines of `TeamsBrowser.cs` and adds six rows: `\z` for the channel and drive patterns (F1), a channel id may not end in a dot (F3), and the team rule becomes one hexadecimal 8-4-4-4-12 pattern with `Guid.TryParseExact` removed (F2, "made as narrow as its description"). The upload half adds `TeamsFiles.UploadAsync` and `ChannelFile`: one `POST drives/{d}/items/{folder}:/{name}:/createUploadSession` with the `fail` body (A2 call 14), then the pieces through `GraphClient.UploadAsync`. It also adds cells U01 to U11 (48 cases) in a new test file. The diff is 8 files (4 A, 4 M), with no project or lock file. That comes to about 50 heavy jobs, 16 of them mutant pairs. Slice 1 landed with 39 jobs in the same 300-minute frame, so this should fit one seat.
2. **Lessons from the sibling gates, built in from the start.** A stored answer with no size is REFUSED (gate B2209 F1, the SharePoint shape). The stored name must equal the name sent (Q3). The README names the unbound session host (B2209 F3) and the caller's default Authorization header (B2209 F4).
3. **Red-first is possible for the fix rows, and the kit uses it.** With only the six rows written, the landed code is PREDICTED to show `Total: 54, Failed: 6`. Gate B2208 measured each of the six shapes passing the landed rules (RELAYED). The upload cells see their red only through mutants.
4. **No project file changes, so no unlocked restore.** Every restore is `--locked-mode` with `CI=true`. Check 3 asserts both lock files and both project files are byte-equal to BASE.

## Facts re-measured (instrument, clock)
- **Origin** (`gh api -X GET` under the project GH_CONFIG_DIR, 09:23:27 and 09:36:26):
  - `main` = `e078e6f60b6bc8061ee7088bd437cbb3d461145d` (tree `8cd196ac`, PR 69). Open PRs 0. `pulls?state=all` 69, none from `b2213/`. `heads/b2213` 0 (control main 1). `.private` and `.permissions.push` true.
  - Contents at main: Teams src 9 entries, Teams tests 5 (control: OneDrive 10).
- **`hosted3.py` on main** (09:35:26): `PASS` at 2739 / 807 / 4 / 21 / 117 / 117 / guards 28 / 29. Control `--total 2740` gave FAIL 4, rc 1. This matches Tuesday's `fleet/state/s338/maine078/hosted.out`.
- **Teams folders at BASE:** 14 files. Their sha256 are in the kit's FACTS 3, by `shasum` over the tarball. `TeamsBrowser.cs` = `67cd8e9b...`, the hash gate B2208 read.
- **Landed attribute counts at BASE:** Fact 6, Theory 8, InlineData 42. So the BASE Teams executable total of 48 is DERIVED; gate B2208 MEASURED `Total: 48` (RELAYED).
- **Server references:** `grep -i -c Teams` over the server csproj gave 0, so the guard counts stay 28 / 29. `grep -rl -F Datasec.Suite.Teams` finds 13 files: every one is in the two folders, plus the slnx.
- **Anchors at BASE:** each printed by `grep -n` and found once (kit FACTS 4).
- **Sources** (`shasum -a 256`): `CLAUDE.md`, `CLARIFICATIONS.md` (ends at C-92), A2 and 02 are equal to the slice-1 kit's hashes.
- **Machine:** `dotnet --version` gave 10.0.404 and gitleaks gave 8.30.1 (09:26:35). Load was `4.79 3.66 2.04`; 828 GiB free.
- **Checks:**

| Run | Result |
|---|---|
| `checks_teams2.py` on BASE's index (a scratch clone `<d>/simbase`) | `CHECKS: 2 of 10 PASS`, every control FIRED |
| `checks_teams2.py` on the staged prototype | `CHECKS: 10 of 10 PASS` |
| `mutants_c3.py --list` | `LIST: 16 mutants, 1 suites, 24 cells`, rc 0 |
| `mutants_c3.py --list` on a bad row | `LIST REFUSED: rows mBad`, rc 1 |
| `apply` then `undo` of each of the 16 mutants | `equal True` 16 times; afterwards the sim's working tree equals its index |
| `words.py --control` | `CONTROL FIRED: 13 of 13` |
| `words.py` over the 741 added lines and the commit message | `WORDS: clean (2 files)` |
| B-number count (`B2[0-9]{3}`) over the same two files | 0 and 0 |
| gitleaks control (a token built from halves) | rc 1 |
| gitleaks over 11 neutral-named prototype and tool files | rc 0 |

- **Python model of the rules** (Python's `$` and `\Z` standing in for .NET's `$` and `\z`; DERIVED, not .NET):
  - At the head, every refused row of T04, T06, T09, U03 and U04 is refused, and every good id of T03, T05, U02 and the files passes.
  - Each rule mutant opens exactly the rows the kit's table names.
- **State after the kit was written** (09:48:28):
  - `<project>/.tools/heavy-slots` now EXISTS and holds `2` (sha256 `53c234e5...`, file time 09:39). Seat X111 has run.
  - Live panes: `Datasec/OXPd2-X103`, `-X106` and `-X108`, all disjoint from Teams.
  - Lane folders `b2212-x106`, `b2218-x111` and `b2219-x112` exist; `b2213-x107` does not.

## Chain inputs (every step's input exists at BASE or comes from an earlier step)
| Step | Inputs and where they come from |
|---|---|
| 0 | The Stamp |
| 1 | `<src>` (exists), `<repo>` local values (exist), origin and BASE's push run (exist) |
| 2 | The clone (Step 1); A2, 02 and the two gates' VERDICT files (exist) |
| 3a | The six rows (the kit) on the clone as restored and built in Step 1 |
| 3b | THE CODE and the cells (the kit) |
| 4 | The pinned tree (Step 3); the rows file (written in Step 4, before its run) |
| 5 | The green tree (Step 4) |
| 6 | The staged tree (Step 5); the tools (Step 1) |
| 7 | The commit (7a), the fetch, the tools (Step 1) |

## D-decisions (the kit's D1 to D10, Tuesday's as coordinator)
- **D1** One commit, both halves.
- **D2** The team rule is one hex pattern; the GUID reader is removed.
- **D3** `\z` on the channel and drive patterns; the channel rule refuses a last-character dot (the pattern is tested first, so an empty id is never indexed). The drive rule keeps OneDrive's dots rule.
- **D4** The destination is two strings (`ChannelFolder.DriveId` and `ItemId`), each checked again before the request.
- **D5** Sessions only. A2 call 13 (the small `PUT /content`) is not built.
- **D6** The session address uses the landed rule (https, absolute, no user info, at most 8192 characters); its host is not bound.
- **D7** The stored answer must have an id in the drive rule, the name sent, a file facet, no folder facet, and a size that is required and equal.
- **D8** `TeamsFailure` gains `MalformedSession` and `MalformedUpload`; `TeamsBrowseException` is reused with page 0 and item 0.
- **D9** No channel message, no eTag and no webUrl.
- **D10** New cells only, plus six rows in landed cells. No landed row or assertion changes; check 6 asserts that no line of `TeamsTests.cs` is removed.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS): one kit or the split.** Default a: one commit, both halves. Alternative b: the fixes alone (C1, six rows, five mutants, about 28 heavy jobs), with the upload as the next kit.
- **Q2 (STOP-CLASS): gate F2.** Default a: narrow the rule to the hex pattern. Alternative b: keep the GUID reader and document `+` and `0x`.
- **Q3 (STOP-CLASS): the stored answer.** Default a: the name sent, plus a required and equal size. Alternative b: the landed OneDrive and SharePoint form (looser; it keeps B2209 F1's shape).
- **Q4** Default: two strings. Alternative: a `ChannelFolder` argument.
- **Q5** Default: the drive rule keeps OneDrive's form with `\z`, so a trailing dot is allowed. Alternative: refuse a trailing dot, which diverges from OneDrive's rule (owned by X108).
- **Q6** Default: sessions only. Alternative: build A2 call 13.
- **Q7** Default: no message, eTag or webUrl. Alternative: expose eTag and webUrl now.
- **Q8** Default: one G1 gate. The fix half is round 2 of 2 of slice 1; the upload half is round 1 of 2 of slice 2. Opus, 300 / 270 minutes, pane `Datasec/OXPd2-X107`, about 120 minutes of lock waits.
- **Q9** Default: main at S2 plus the moved-main rule. It may run beside X103, X105, X106, X108, X109 and X110, and never beside the IAppModule kit. Alternative: wait for X103 to land.
- **Q10** The counting runner B2172 (`89223aca...`), the commission's wave decision. The canonical runner only if Tuesday withdraws that decision.
- **For Tuesday at the stamp (not a seat question):** check whether a ruled card bears on Teams uploads. I read no card (fence 1: only `decision_queue.sh show <id>`, and no Teams card id was known to me). CLARIFICATIONS ends at C-92, and its four `teams` hits (`grep -n -i -c` gave 4) sit under C-1 (line 9, the project start), C-58 (line 476, "it is their token and therefore their access"), C-82 (line 1024, the T-08 permissions answer) and C-83 (line 1060, F81 Recent not built). None of them changes this lane.

## UNMEASURED
- How Microsoft Graph answers the session call, the pieces, a name already taken (the fake answers 409), and the stored item's `name` and `size`.
- Which hosts serve session addresses.
- Whether Graph trims a trailing dot of a drive or item id segment.
- Whether .NET's `Regex` `$` vs `\z` behaves on Windows exactly as the gate measured on macOS. The patterns are culture-invariant managed code: DERIVED, not run on Windows.
- Every test total and mutant colour is PREDICTED. The prototype was never compiled, so analyzer warnings are possible; the kit makes any fix the seat's, without changing the cells.
- The red-first prediction `Failed: 6` rests on gate B2208's probes of the same code (RELAYED), not a run of mine.

## Outside-the-fences disclosure
- I wrote only my outputs (kit, sidecar, this report) and files in my scratch `<d>`. No lock, no dotnet build, test or restore, no az, no Jira, nothing to any person, printer, tenant or Microsoft host. I fetched no web page.
- **I started one dotnet program: `'<project>/.tools/dotnet/dotnet' --version` (09:26:35), a version print, before I recalled that kit B2199 relayed this value rather than running it.** It built nothing, took no lock, and wrote nothing in the project as far as I know. The kit discloses it in its first paragraph and FACTS 5.
- Git write verbs (`init`, `config`, `add`, `commit`, `clone`) ran only in scratch repositories `<d>/sim` and `<d>/simbase`, using a repository-local scratch identity (`drafter@example.test`) in my scratch repo, never in a project repo. One `git stash list` (a read) ran on `<d>/sim`.
- One `cp -Rc ... && git -C $D/sim init` chain was refused by a hook before it ran (unexpanded variable); I re-issued it with literal paths. One heredoc edit failed on a non-ASCII byte in my own tool and was redone. The tool is now ASCII-only, with ` ` escaped.
- `hosted3.py` read GitHub Actions logs by `gh api -X GET` only (two runs: the PASS and the control).
- I opened no `Source_Documents/`, no `4_Credentials/` beyond the gh config dir, no key folder, no NAS and no card. Read-only reads in the project: `CLAUDE.md`, `CLARIFICATIONS.md` (by grep), A2 lines 255 to 330, and 02 by grep. Read-only listings of `<project>/.tools/` and `tmux list-panes`.
