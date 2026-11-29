STARTABLE: YES, after Tuesday's stamp (S1 to S8 and the READ-WHOLE line), with S4 answering the three STOP-CLASS questions Q1, Q2 and Q3 in words. No other precondition: BASE `main` d483f570 is the kit's, the lane folder and the branch are free, and the moved-main rule carries any lane that lands first.

# B2229 DRAFTER REPORT: kit `2026-11-29_B2229_SEAT-X116_oxpd2-teams-slice3-message.md` (seat X116, Teams slice 3)

Read-only drafter (Opus, claude-opus-5-5) for Tuesday s339, commission B2229 (section 5 of wave 4, B2225-B2228). First `date`: Sun 29 Nov 2026 12:02:04 AEDT; last before this report: Sun 29 Nov 2026 12:27:36 AEDT. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s339/d2229/`.

## BLUF
- **One kit, NOT split** (Q1 default a): about 50 heavy jobs and 7 files (4 A, 3 M), the same size as slice 2, which landed in the same 300-minute frame.
- **Owed half (round 2 of 2 of Teams slice 2):** gate B2222 F1 becomes two T04 rows (`<valid id>\n`, `<valid id>0`) and two frozen mutants (`mTeamEndDollar`: `\\z` back to `$`; `mTeamTailOpen`: anchor removed). `TeamsBrowser.cs` does not change. Each B2222 Info item that names the Teams module is a FIX or a NAMED LIMIT, by row (THE OWED ROWS): F3 FIXED for the message (the stored file is read again from Graph), F5 fixed in words (the commit subject makes no service claim), F2, F4 and F6 named limits, F7 and F8 not the module's.
- **Message half (round 1 of 2 of Teams slice 3):** `TeamsMessages.PostFileAsync(teamId, channelId, driveId, folderId, ChannelFile file, tokens, ct)`.
  - It checks every argument first.
  - It reads the stored file again: `GET drives/<d>/items/<id>?$select=id,name,eTag,webUrl,file,parentReference`. It takes the answer only if it is the file given, in the drive and folder given, with an eTag GUID and an https web address.
  - Then it sends ONE `POST teams/<t>/channels/<c>/messages` with ONE `reference` attachment, per A2 call 15.
  - Failures: `MalformedFileItem` (no post) and `MalformedMessage` (after the post).
  - Cells: M01 to M10 (56 cases), plus the 2 T04 rows. 16 mutants.
- **The recipe at its source:** A2 line 317 is quoted whole in the kit. What it does NOT state is UNMEASURED and goes to Q2 STOP-CLASS, with a default:
  - where the GUID sits in the eTag;
  - whether its case is kept;
  - what the ellipsis after `&action=default` covers;
  - the body's content type and the placeholder's text.
  - **Q2's default** takes the GUID from the eTag's first `{...}`, the landed SharePoint module's place for it (A8 line 108). It does not use SharePoint's `Guid.TryParseExact` (gate B2208 F2). Nothing was invented as fact.
- **PREDICTED:**
  - Teams executable: 102 -> 160 (pin-first 104).
  - Whole solution: 2855 -> 2913 (linux succeeded 2909).
  - Rules: 818 -> 822.
  - Guards stay 28 / 29; FLOOR stays 117.

## Facts re-measured (instrument, clock)
- **Origin** (`gh api -X GET`, project GH_CONFIG_DIR, 12:03:52 and 12:17:16; main re-read 12:27:36):
  - `main` = d483f570ae8b0c9dd7cdad4496c054d41e835e1d, tree d8abba33, one parent, PR 72's subject.
  - Open pull requests 0; pulls 72; 0 from `b2229/`; `matching-refs/heads/b2229` 0 (control `heads/main` 1).
  - private true, push true.
  - `contents/src/Datasec.Suite.Teams` 11, tests 7, control OneDrive 10.
- **Main's push run** (`hosted3.py` from my seat-tools copy, 12:16:27): `HOSTED d483f570...: PASS` at 2855 / 818 / skipped 4 and 21 / guards 28 and 29 / unit 117 / floor 117 / hardened scan. Control `--total 2856`: `FAIL 4`, rc 1. Matches Tuesday's `fleet/state/s339/maind483/hosted.out` (last line PASS, read).
- **Tarball and scratch repo:** the tarball of d483f570 has 818 files. A scratch git repo `<d>/sim` (commit 7327b097) has `HEAD^{tree}` = d8abba33 = main's tree.
- **Teams files:** the 18 Teams files hashed (FACTS 3). TeamsBrowser `7392c16f` and TeamsFiles `8ef09745` equal gate B2222's green-file hashes.
- **Machine (12:05:52):**
  - dotnet 10.0.404 (one version print, no build); gitleaks 8.30.1.
  - heavy-slots holds `2`. `wave1-heavy.lock.d` is present (another lane's job).
  - Load 3.31 / 11.52 / 13.31; 825 GiB free.
  - Panes holding OXPd: `Datasec/OXPd2-X105`.
  - **At 12:27:36 the panes are `Datasec/OXPd2-X113` and `Datasec/OXPd2-X114`; X105 is not listed.** S3 should name what is live at the stamp.
- **Gates B2223 and B2224:** neither has a `VERDICT.md` yet (`ls`).
- **Drafter tool runs:**
  - `checks_teams3.py`: over BASE's index `CHECKS: 2 of 10 PASS` (all 10 controls FIRED); over the simulated staged tree `CHECKS: 10 of 10 PASS`. Counts: Fact 12 -> 15, Theory 13 -> 20, InlineData 90 -> 145, column-1 0. `added.txt` is 693 lines.
  - `mutants_c3.py --list`: prototype rows `LIST: 16 mutants, 1 suites, 34 cells` rc 0; bad row `LIST REFUSED: rows mBad` rc 1. Apply/undo of all 16 over the prototype: 16 applied, 16 `equal True`. The scratch tree is clean after (7 staged rows only).
  - `words.py`: `--control` `CONTROL FIRED: 13 of 13`; over `commit-message.txt` + `added.txt` `WORDS: clean (2 files)`. B-number count 0 and 0 (control: the commission 8).
  - gitleaks: control rc 1, moved to `<d>/_quarantine/gl-control`; 16 neutral-named files (prototype, tools, rows) rc 0.
  - Python model (DERIVED, `<d>/gen/model.out`):
    - T04: head takes 0 rows; `mTeamEndDollar` takes the `\n` row; `mTeamTailOpen` takes both new rows. Valid ids: 5 of 5 under all three.
    - M06: head null for every shape; `mGuidUnchecked` takes notguid, plus, short.
    - M07: head equal 4 of 4; `mCutDropped` differs on rows 1 and 3.
    - M08: `mMessageIdUnchecked` takes badid and longid, not emptyid.
  - `stamp_check.py` (kit): `223 claims, 223 measured, 0 not measured`, rc 0. One TODO pass was moved to `<d>/_quarantine/measured-init1` after a quote fix, then re-inited.
- **Kit and sidecar hashes at writing (12:27:36):** kit sha256 `174a1c01...` (294 lines, 121919 bytes); sidecar `94a240f6...`. Name scan (underscore-aware, ban list): 0, control fired. Card ids: 0. Non-ASCII in the kit: only the verbatim A2 ellipsis and a `§` in the 02 quote. Neither goes into the repo; the README avoids both and check 5 enforces it.
- **Tools:** `<d>/seat-tools/` holds 8 files.
  - Five are `cmp`-equal to kit B2213's: clone, hosted3, mutants_c3, run_step, words.
  - `heavy.py` is `cmp`-equal to B2172: 89223aca.
  - New: `checks_teams3.py` 666100b4, `commit-message.txt` f498770e (308 bytes, 3 lines, subject 250 characters).

## Mutant rows: building by reading (the wave rule)
- Every frozen NEW line is written out whole in the kit's table, with its OLD line, from `<d>/gen/substituted.txt`, generated by program.
- **Precedence was checked for every mix:**
  - `!X && Y` (rows 8 to 11);
  - `A || B ? x : null` (rows 12 and 13: `||` binds tighter than `?:`);
  - `id is null || !(P || id.Length > 0)` (row 16, parenthesised the way ANSWER-1 does it).
- **Null safety:** every `.Length` sits on a non-null value: a ThrowIfNull'd parameter, the right side of `id is null ||`, or `address` after a true `TryCreate`.
- **No degenerate NEW text:** no NEW text is a constant condition, and none leaves a member unused (both regex patterns stay called).
- **NOT COMPILED:** the kit says so, and tells the seat to STOP on a row that does not build, never to amend it.

## D-decisions (Tuesday's defaults, each a Q)
- D1: one commit.
- D2: one message, one attachment, no typed text.
- D3: the file is read again from Graph (B2222 F3, second branch).
- D4: the answer must be the file given, in the drive and folder given.
- D5: GUID = first `{...}`, hex 8-4-4-4-12, kept as written.
- D6: cut at the first `&action=default`. The address must be https, with no user info, at most 8192 characters. Body: `html` plus `<attachment id="...">` plus one `reference` attachment.
- D7: message id rule `^[A-Za-z0-9]{1,64}\z`.
- D8: two new `TeamsFailure` members.
- D9: four id strings + `ChannelFile` (its constructor is internal; the tests see internals through the csproj's `InternalsVisibleTo`).
- D10: new cells only.

## Questions for Tuesday (each with its default; S4 answers Q1 to Q3 in words)
- **Q1 STOP-CLASS. One kit or the split.** Default a: one commit, both halves. Alternative: the B2222 rows alone.
- **Q2 STOP-CLASS. The recipe's unstated parts.** Default a: built as D5 and D6, each marked UNMEASURED. Alternative b: before the stamp, read the source app's `ScanPreviewPresenter.kt:257-302` at the NAS path A2 cites (the project CLAUDE.md allows "open the path a report cites"; my fences did not), and/or Microsoft's channel-message page, then amend.
- **Q3 STOP-CLASS. Where the eTag and webUrl come from.** Default a: read the file again from Graph. Alternative b: from the upload's answer; this changes `TeamsFiles.cs` and `ChannelFile.cs` and leaves B2222 F3 open.
- Q4. Default: four strings + the file. Alternative: a `ChannelFolder`.
- Q5. Default: message id 1 to 64 letters or digits. Alternative: any non-empty string of at most 256.
- Q6. Default: no typed text. Alternative: html-encoded caller text.
- Q7. Default: the layer re-sending the POST on 429, 503 or 401 is a named limit (a duplicate message is possible, UNMEASURED). Alternative: a Graph-layer no-resend option (another lane).
- Q8. Default: one G1 gate, Opus, 300/270, pane X116.
- Q9. Default: main at S2 with the moved-main rule; never beside the IAppModule kit.
- Q10. Default: the counting runner 89223aca.
- Q11. Default: B2222 F2's trailing-dot id stays a named limit. Alternative: refuse it.
- Q12. Default: B2222 F4's duplicate keys stay a named limit. Alternative: a duplicate-key pass.

## UNMEASURED (each in the kit by name)
- How Graph answers the read and the post.
- Whether `$select` is honoured on one item, and whether `parentReference` carries the folder's `id`.
- The eTag's form and the GUID's place and case in it.
- The webUrl's form and host; what A2's ellipsis covers.
- Whether `html` and the placeholder text are accepted.
- A message id's form.
- Whether a re-sent POST duplicates a message.
- Whether case-only name variants collide.
- Every mutant's red (PREDICTED, NEVER RUN); every total (PREDICTED); whether the prototype compiles (no compiler has read it).

## Chain inputs (rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; the Stamp slots | Tuesday's stamp |
| 1 | `<src>`; `<repo>` local values; origin main + 18 Teams files; BASE's push run | the drafter's scratch (exists); `<repo>`; GitHub (PR 72 landed) |
| 2 | BASE files; A2, A8, 02, 03; B2222 VERDICT and FOR-RECORDS | Step 1 clone; the project folders; Tuesday's briefs (exist) |
| 3 | the two rows (3a); C1 to C3, the rig, the cells (3b) | this kit; Step 1 |
| 4 | the pinned tree; C4; the rows file (written in Step 4 before its run) | Steps 3 and 4 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `checks_teams3.py`, `words.py`, `commit-message.txt` | Steps 5 and 1 |
| 7 | the commit; origin/main; `run_step.py`, `hosted3.py` | Steps 7a and 1 |

## NEVER RUN (STOP-severity checks nobody has run on a real output of this lane)
- `checks_teams3.py` on real code.
- `mutants_c3.py run`.
- The pin-first, pin and green runs.
- `run_step.py`'s neutral scan on this lane.
- `hosted3.py` on a head of this lane.

The kit marks each as NEVER RUN: a failure the seat can trace to the kit's wording is `STOPPED: NEEDS TUESDAY`.

## Outside-the-fences disclosure
- **Writes:** only the kit, its `.measured` and this report in `tuesday/briefs/`, plus my scratch `fleet/state/s339/d2229/`.
- **Scratch git repo:** `git init`/`add`/`commit` ran in the scratch copy `<d>/sim`, with a scratch identity (`drafter-scratch`, `scratch@example.test`, `-c` on the scratch repo only). It is not a project repository and has no remote.
- **One move:** my own first `--init` sidecar was moved from `tuesday/briefs/` to `<d>/_quarantine/measured-init1`. Nothing was deleted.
- **Hook refusals:** two shell calls were refused by hooks before anything ran: an unquoted `======` separator, and a `git -C $D/sim init` whose variable path the hook could not resolve. Both were redone with literal paths in the scratch.
- **Reads:** GitHub by `gh api -X GET` only (commits, pulls, matching-refs, contents, the tarball, check runs and job logs through `hosted3.py`). `dotnet --version` once. gitleaks over scratch only. `tmux list-panes`, `ls` of `<project>/.tools/`, `cat heavy-slots`. No lock taken, no dotnet job, no az, no Jira, no mail.
- **Not read:** no `Source_Documents/`, no NAS library, no `4_Credentials/` beyond the GH_CONFIG_DIR, no WEDNESDAY or FRIDAY tree, no sibling project, no decision card, no `fleet/briefs_staged/`.
- **Project files read:** `CLAUDE.md`, `Analysis/A2`, `A8`, `K2` (Analysis folder), and `Design/02`, `03` by grep and awk.
