STARTABLE: X154 YES, X155 YES, X156 YES (each once stamped; no ordering between them or with W1, X151, N7a)

# B2359 drafter report (lane P of commission B2358-B2359: the three panel app-page kits)

Read-only drafter (Opus) for Tuesday s351. Commission `2026-11-30_B2358-B2359_OXPD-W1-AND-PANEL-APP-PAGES_COMMISSION.md`, plan B2356 and its drafter report, `DRAFTER_RULES.md` and kit B2356 SEAT-X152 (the newest OXPd build kit's form, itself kit B2259's, which has a `.pre-stamp`) all read whole. Clocks by `date`: first `20:41:03 AEDT`; kit writing began `21:01:15`; last measurement `21:08:59`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2359/` (`<d>`).

## BLUF
1. **Three kits, all drafted, each one seat's round** (DERIVED: pull request 86 did the shell plus OneDrive in one round, 21 files and +2310 lines, MEASURED; these add 10, 9 and 9 files):
   - `2026-11-30_B2359_SEAT-X154_oxpd2-panel-sharepoint-pages.md`: site list with search, libraries, folder, scan page with column fields. 13 cells (33 cases), 11 mutants.
   - `2026-11-30_B2359_SEAT-X155_oxpd2-panel-teams-pages.md`: joined teams, channels, channel scan page. 10 cells (22 cases), 10 mutants.
   - `2026-11-30_B2359_SEAT-X156_oxpd2-panel-mailflow-pages.md`: inbox, message header (no body), new-message form, send outcome. 11 cells (21 cases), 11 mutants.
   - Each `.measured` sidecar is complete: `stamp_check.py` printed 83/83, 81/81 and 82/82 claims measured, rc 0.
2. **The code and cells are FROZEN in a tool, not described** (kit B2355's `apply2355.py` form). `seat-tools/panel_lane.py` (sha256 `01b5c323...`) holds the MANIFEST sha256 of all 28 files and writes them (`apply`, `--tests-only`, `--dry-run`). Its `check` verb is the owned-paths property. Mutant rows are frozen in `rows_<app>.json`.
3. **Every frozen path was RUN on real input in scratch copies**, with the project's dotnet 10.0.404. These were single-project builds and test executables only: no lock, no slot, no port. MEASURED `<d>/realrun.out`:
   - dry run, then tests only: red build rc 1 with 16 / 6 / 14 `error CS`;
   - whole apply: green, `Total: 33 / 22 / 21, Failed: 0`;
   - `Datasec.Suite.Panel.Tests`: `Total: 63, Failed: 0` beside each lane;
   - `check` PASS, before and after the mutants;
   - `words.py` clean;
   - every mutant through `mutants_c3.py apply/undo` with a direct build and run: `DRAFTER-MUTANTS: 11 of 11 / 10 of 10 / 11 of 11 MATCH`, all undone equal.
   - **Controls fired** (`<d>/controls.out`): re-apply REFUSED 9; planted root edit FAIL 2; PR 86 range FAIL 31; cross-lane check FAIL 19; a tampered frozen byte `SELF: 27 of 28` and apply REFUSED 1, with nothing written.
4. **Partition** (`<d>/disjoint.py`, 20:59:49): frame is 904 BASE blobs plus 28 new paths. It printed `overlaps total: 0` across the three panel lanes, W1 (its kit's six paths), X151, N7a and the shared files (Panel root, `Apps/OneDrive`, the two landed panel test projects, slnx, props, `.github`, `build`, `contracts`). Controls: N7a×X151 29, SharePoint×Panel 8, shared×`PanelStrings.cs` 1, W1×`Oxpd1Writer.cs` 1.
5. **No landed cell changes.** Census at `b09ab9ef`:
   - `/panel/sharepoint|teams|mailflow` and `Apps.<App>` were found in 0 files each (controls: `/panel/onedrive` 3, `PanelText` 8).
   - S01 (launcher) and S09 (31 shell texts) are untouched by design (D2, D3).
   - R07 (no public property named for a secret) stays green beside each lane (MEASURED).

## Facts re-measured (instruments)
- `gh api -X GET commits/main` returned `b09ab9eff67321b47e7fc241fb9dceaa790f4cb1`, parent `ee89ecfd`, at 20:41. Pulls: 96 rows, 94 merged, 0 open. `matching-refs/heads/b2359` 0 rows. The repository read `private=true push=true`. Tree: 904 blobs, `truncated=false`.
- `hosted3.py` at `b09ab9ef` with `--total 3530 --rules 904 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 32 --guard-windows 33` printed PASS (20:43:27). Control `--total 3531` printed FAIL 4. `ci.yml:245` is `FLOOR=121`.
- Predicted head numbers on `b09ab9ef`:

  | Lane | total | rules | the rest |
  |---|---|---|---|
  | X154 | 3562 | 914 | unchanged |
  | X155 | 3551 | 913 | unchanged |
  | X156 | 3550 | 913 | unchanged |

  The Server references no Panel: 9 `ProjectReference` lines, 0 naming the Panel.
- BASE executables print `Total: 1` for each of the three panel app test projects, and OneDrive prints `Total: 31` (MEASURED).
- Machine:
  - `heavy-slots` is `2\n`; no `wave1-heavy.lock.d*`; no `.tools/b2359*`.
  - `lsof` on 47780-47789 found 0 listeners.
  - dotnet 10.0.404, gitleaks 8.30.1, 773 GiB free.
  - No process of mine is left (`pgrep -f d2359` 0).

## D-decisions (defaults; each a Q in its kit)
- **D1:** the pages render their own view models, and no `ProjectReference` is added. The library constructors are `internal` and the Panel's rule is "references no other project".
- **D2:** strings and paths live in `Apps/<App>/`. No root file, no `PanelText` key and no `PanelRenderFailure` member is added.
- **D3:** the launcher is unchanged.
- **D4:** the PR 86 page form.
- **D5:** a byte copy of `PageScan.cs`.
- **SharePoint:**
  - 10 columns at most; text fields, a date hint, a check box;
  - the typed search is shown again up to 255 characters, never in a link;
  - no print.
- **Teams:** the message is always posted; files go to the root of the channel's files folder.
- **Mailflow:**
  - times are shown in UTC;
  - no body (the sanitiser question stays separate);
  - 10 recipients a line;
  - the new-message form has four empty fields and no Bcc;
  - an unknown send outcome is told as "may have been sent".

## Q-questions for Tuesday (defaults in the kits)
- **The kit form:** frozen code applied by a tool, instead of a seat writing to frozen names. Default: the frozen tool. The cost is that the gate reviews drafter-written code, which kit B2355 already did.
- **Q1-Q3 (all kits):** D1, D2 and D3 as above.
- **SharePoint Q4-Q6, Teams Q4, Mailflow Q4-Q7:** as in each kit.
- **Landing:** any order. Main's push run after each landing checks the combined tree. The drafter ran all three folders together in `<d>/btree`, with Panel.Tests at 63 and OneDrive at 31, `Failed: 0`.

## Chain inputs (every step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday |
| 1 | `<src>` (6 programs, `files/`, rows, `heavy.py` by S8), the origin, BASE's push run, S2 blobs | drafter scratch, Tuesday, GitHub |
| 2 | BASE files, `<lane>/gate/files/<app>/`, plan §3 | Step 1 |
| 3 | restored and built clone, `panel_lane.py` | Step 1 |
| 4 | red tree, `panel_lane.py`, `mutants_c3.py`, rows | Steps 3, 1 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree, `words.py`, the frozen message | Steps 5, 1, kit |
| 7 | the commit, `origin/main`, `run_step.py`, `hosted3.py` | Steps 6, 1 |

## UNMEASURED / NOT RUN
- How the M577 panel browser draws a text field, a check box and a GET form, and how it submits them.
- Graph's value forms for SharePoint columns.
- Not run by the drafter:
  - the whole solution, the publishes, the release guard, `repo_rules.py`, the `build/tests` unit run and gitleaks;
  - `mutants_c3.py run`, which needs `heavy.py`. RELAYED: it ran in seat X137's lane, `MUTANTS: 6 of 6 MATCH`.
- Predicted only: the totals of the hosted runs.
- Whether the NuGet restores (locked mode, `CI=true`) reached the network.

## Outside the fences, disclosed
- **Files written:** the three kits, their three `.measured` sidecars and this report. Everything else is in `<d>/`: clone, build trees, tools, logs.
- **Builds and tests:** single-project builds and test executables in scratch copies only, as the commission allows. No wave lock, no slot, no listener. The scratch clone `<d>/clone` was also built for the BASE `Total` reads; `git status --porcelain` there still printed 0 lines.
- **Clone credentials:** the scratch clone used `git clone` over HTTPS with `gh auth git-credential` under the project's `GH_CONFIG_DIR`. No token was printed. `3_Access_Keys/` and `4_Credentials/` contents were not opened.
- **One harness file:** one oversized command output was saved by the harness under `TUESDAY/4_Credentials/.claude/.../tool-results/`. I did not read it, and re-ran the command into scratch.
- **Planted controls:** written only to scratch copies (`t_sp_plant`, `seat-tools-tamper`, `t_tamper`). Nothing was deleted; the two moved-aside folders were moved back.
- No cd, no Jira, no Azure, no board, no mail, no commit, no push, no ref write.
