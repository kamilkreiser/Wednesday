STARTABLE: YES — owed 355 is open at main 1dd593c6 (the PR 197 squash, no later main, no open PR); kit X282 changes 5 READMEs with 8 frozen edits (17 lines added, 13 removed), the census proves stale 8 -> 0 with Universal Print's line 97 kept, and nothing beyond the eight is IN; no build, no heavy slot; QA proposed: none.

# DRAFTER REPORT B2666A (seat X282, OXPd 2 owed 355: launcher README sentences), Tuesday s430, Sun 2026-12-06

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2666A_SEAT-X282_oxpd2-readmes-launcher-links-355.md`
- 44351 bytes, 220 lines, 0 bytes outside printable ASCII; 8 stamp slots, all `____` (S1 to S7 + `READ-WHOLE-BY-TUESDAY: ____` last).
- `stamp_check.py <kit>` exit 0: **61 claims, 61 measured** (sidecar `<kit>.measured`). Many of the 61 are prohibition words stamp_check picks up (paths, rule fragments); those lines say "not a matched literal" with what the drafter did read.
- Name scan (underscore-aware; control `x_by_Kreiser_y` fired) 0; card-id scan 0 (control fired).

**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s430/d2666a/` (`<d>`). Seat tools in `<d>/seat-tools/` (8 files, sha256 in the kit's THE TOOLS). Clone `<d>/clone` (push URL `invalid://no-push`; prototype branch `proto-x282`, one scratch commit `9493e92`), worktree of BASE `<d>/base`, `<d>/proto.diff`, `<d>/census-{before,after,control}.txt`, `<d>/checks{,-control}.txt`, `<d>/facts.txt`, `<d>/hosted/` (BASE's push-run job logs), `<d>/closed_prs.tsv`.

## BLUF
- **BASE = `1dd593c6d1433a33b0697ff83f8b49443ce87876`**: `git ls-remote origin refs/heads/main` in the checkout at 00:14:58 printed it (= the commission's sha; no later main). 7 of 7 check-runs success. Open PRs: 0. `matching-refs/heads/b2666`: 0 (control `heads/b26` 23).
- **Item 355 re-read at source:** BACKLOG line **2753** (`grep -n -i '^355\. '`; control `^354\. ` 1), `[ ]`, Where line exactly as the commission states (PN:14; SV:250-251, 310-311, 333, 525; SharePoint :72; Teams :56-57; Mailflow :64-65; UniversalPrint :97 stays true). C-306 read (9 lines): "The launcher links SharePoint, Teams and Mailflow to each app's first page when the session has the app on, Mailflow not at the Compact profile and Universal Print not yet".
- **VERDICT B2663:** M1 row and `q3_readme.out` / `q3_readme_apps.out` read; their eight sentences equal the item's Where line and the census below.
- **The code at BASE** (every new sentence written from it): `LauncherPage.cs:77` link only when `target is not null && tile.Available`; `:107`-`:111` targets (OneDrive browse root, SharePoint sites, Teams joined, Mailflow inbox; `_ => null` for Universal Print); `PanelRoutes.cs:145`-`:149` (`:148` Mailflow `&& profile != PanelProfile.Compact`; `:149` Universal Print `false`); `IsOff` `PanelSessions.cs:294`, set only by `SwitchOff` on a root-list 403 (`PanelRoutes.cs:218`, `SharePointRoutes.cs:268`, `TeamsRoutes.cs:293`, `MailflowRoutes.cs:356`); Mailflow refuses Compact `MailflowRoutes.cs:340`.
- **Prototype (in my scratch clone, BASE + the 8 edits):** `git diff --stat` -> **`5 files changed, 17 insertions(+), 13 deletions(-)`** (Mailflow 3, SharePoint 4, Teams 4, Panel 4, Server 15). `apply_x282.py` `EDITS: 8 of 8 applied`. `checks_x282.py` `CHECKS: 5 of 5 PASS`; `--control` `CONTROLS: 5 of 5 FIRED`. `census_x282.py --control` `CONTROL FIRED: 7 of 7`; BASE `stale 8 (S1 1, S2 3, S3 2, S4 1, S5 1); stay K1 1, K2 1; ... lines 19; files 37`; after `stale 0 ...; stay K1 1, K2 1; ... lines 14; files 37`. `words.py` over the 17 added lines and the commit message: `WORDS: clean (2 files)`. gitleaks 8.30.1 (`dir` over copies, `git --staged`): no leaks. `repo_rules.py` (no `--source-documents`): `RULES: clean (1128 files)` on BASE and on the prototype.
- **Hosted numbers at BASE** (push run 47517874193, logs by GET): total 5107 both legs, skipped 4 / 21, failed 0, guards 48/46 and 49/47, `Ran 162 tests`, floor 162, `RULES: clean (1128 files)`. The seat's head is predicted equal (README text: no test or file count changes).
- **CI on a README-only change runs:** ci.yml `:7` pushes `'b[0-9]*/**'`, `:8` `pull_request:`; PR 21 (one README) carries 12 check-runs incl. `CodeQL` and three `Analyze`, all success (GET).

## The census: the whole set, not the handed list
Frame: the 37 tracked `.md` under `src/` at BASE (43 in the repository; the 6 outside `src/` hold 0 `launcher` lines). Every line naming `launcher` or `not available` (19 at BASE):
- **IN (8 sentences, 13 lines):** exactly the item's list. **No sentence beyond the eight is IN.**
- **OUT:** PN:6 (true), PN:16 (the error page's link), SV:7 (and :10-:11), SV:29 (true), SV:255 (OneDrive off: true, kept, census class K2), SV:523-524 (page form, not links), UniversalPrint:97-98 (true, kept, K1), Common:49 (status words).
- **CANDIDATE (OUT, for the records lane):** `src/Datasec.Suite.Server/README.md:7`-`:11` lists the panel pages as "the launcher, OneDrive browse, the scan page, the print page and sign-out" and says "Not wired yet: ... and the other app modules", while the SharePoint, Teams and Mailflow read pages are served (the same README's :303 onward and :423 say so). The launcher's code did not make it stale; the read routes' landings did. Not in this lane's scope (Q-X2).

## Items re-measured
| Item | State | The read |
|---|---|---|
| Owed 355 | OPEN `[ ]` | BACKLOG:2753; Where line = the 8 sentences; census stale 8 at BASE, each S-hit at the named file |
| UniversalPrint:97 | true, unchanged | `PanelRoutes.cs:149` `false`, `LauncherPage.cs:111` null; sha256 `26436af3...` equal before and after |
| Shared checkout | stale | `<repo>` HEAD `6e2629bc` (does not hold 1dd593c6: `cat-file` failed); read the origin, as the kit says |

## D-decisions (Tuesday's as coordinator, each also a Q)
- D1 PN:14 the renderer's rule (one line -> three). D2 SV:250-251 the host's rule (two -> four). D3 SV:310-311 "OneDrive does not change...; the launcher then shows that app as not available, with no link". D4 SV:333 and :525 drop the launcher's tiles from the not-served lists. D5 the three app READMEs drop the launcher clause from "Not built" and add nothing; SharePoint :71's comma becomes a full stop. D6 UniversalPrint stays.

## Q-questions for Tuesday (each default written into the kit) — **6 Qs**
- **Q-X1 (STOP-CLASS): the frozen wording.** Default: as frozen. Alternative: each app README also says what the launcher does for it (cost: one rule in five places).
- **Q-X2: scope = the eight.** Default yes; SV:7-11 stays a candidate.
- **Q-X3: SharePoint :71** (the only edited line the item does not name: comma -> full stop). Default yes.
- **Q-X4: QA tier.** **Proposed: none (G3-like).** README text only, 17 added lines, each traced to a code line in the kit; the census found nothing IN beyond the eight, so it does not change the expectation. Tuesday reads the 17 lines against THE CODE LINES, the hosted run and the PR's 12 check-runs incl. CodeQL. Alternative: one G2 docs gate.
- **Q-X5: window.** READY by Step 0 + 60, push by + 40.
- **Q-X6: names.** X282, `b2666a-x282`, branch `b2666a/x282-readmes-launcher-links-355`, pane `Datasec/OXPd2-X282` (X282 unused: 0, control X281 2).

**NEEDS KAM: none.** Text only; nothing a user runs changes.

## Chain inputs (each produced earlier or present at BASE)
| Step | Uses | From |
|---|---|---|
| 0 | the stamp | Tuesday |
| 1 | `<src>`, origin, S2 | drafter's scratch; GitHub; stamp |
| 2 | BASE files, edits json | Step 1 |
| 3 | edits json, `apply_x282.py` | Step 1 (`<lane>/gate`) |
| 4 | edited tree, `census_x282.py` | Steps 3, 1 |
| 5 | edited tree; `checks_x282.py`, `words.py`, message file; `repo_rules.py` | Steps 3, 1; BASE |
| 6 | staged tree, message file, `hosted3.py`, S2 numbers | Steps 5, 1; stamp |
No step needs a later step's file.

## UNMEASURED / NEVER RUN (said so in the kit)
- Every check on the SEAT's tree is NEVER RUN (each ran on my prototype with its control fired).
- `clone.py` and `hosted3.py` were not run by me (RELAYED: seat X259 ran both on 2026-12-05).
- The hosted run's duration for this head; whether CodeQL on the PR says "No new alerts" (PR 21's precedent only).
- No build or test was run: none is needed (FACT 6: no test reads these files; 14 `readme` hit lines in tests/build/.github read, one path-shaped hit is a `///` comment).

## Outside-the-fences disclosure
- **Writes:** the kit, its sidecar, this report; scratch under `fleet/state/s430/d2666a/` only.
- **Scratch clone and worktree:** `git clone` of the origin into `<d>/clone` with the checkout's `core.sshCommand` in one process (value never printed); `worktree add` of BASE at `<d>/base`; a scratch branch, `git add`, and ONE commit made with `-c user.name=drafter -c user.email=drafter@invalid` (scratch only; push URL set to `invalid://no-push` before it; never pushed). The commission allows write verbs in a scratch clone.
- **Moved, not deleted:** `seat-tools/apply_x259.py` (a copy I made) moved to `<d>/moved/` after deriving `apply_x282.py`.
- **Hooks refused two commands:** an unquoted `======` separator (zsh), and a `git checkout` whose path the hook read through a variable; both re-run in an allowed form; neither touched a project.
- **In the project:** git read verbs only in `<repo>` (`ls-remote`, `rev-parse`, `config --get`, `cat-file`, `log`, `status --short`); read `BACKLOG.md`, C-306, `CLAUDE.md`, `.tools/` listings, `Briefs/` listing, X259's STATUS. No project write.
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR` (no file in it opened); `gh auth status` counted by grep, not printed. No Jira, mail, board, Artifact, `decision_queue.sh`, az, ssh beyond git, docker or dotnet. No key folder or `Source_Documents/` opened.

LAST READ: Sun  6 Dec 2026 00:26:02 AEDT
