STARTABLE: YES
(after Tuesday's stamp S1 to S8: heavy.py placed and its sha in S8; Q-B1 and Q-B4 answered in words)

# B2561B drafter report: lane B (OP2, the sign-in hub's first screens), seat X235

Read-only drafter (Opus) for Tuesday s373. First `date` `Fri  4 Dec 2026 09:15:04 AEDT`; kit written after `09:22:33`; sidecar filled and checked `09:29:58`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s373/d2561B/`.

Files written (only these, plus scratch):
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561B_SEAT-X235_oxpd2-signin-hub-pages.md` (273 lines, 9 unfilled slots S1 to S8 and the last line).
- Sidecar: `...SEAT-X235_oxpd2-signin-hub-pages.md.measured`: `stamp_check.py <kit>` rc 0, "239 claims, 239 measured, 0 not measured".
- This report.

## BLUF
1. **OP2 is startable now, with no shared file.** BASE = OXPd main `86a7a2f13df587f4852a81c0a2300ab05f8b4a54` (re-read by GET at 09:15: unmoved from the commission's base; 0 open pull requests). The lane builds H1 (the sign-in prompt), H2 (confirming the account) and H4 (linking a first badge) as pure renderers in a NEW folder `src/Datasec.Suite.Panel/Hub/` (8 files) with cells in the landed, empty test project `tests/Datasec.Suite.Panel.Hub.Tests/` (2 files): 10 added paths, 0 modified.
2. **The one design problem, solved without a shared file:** the shell (`PanelShell.Render`) always writes a link to the apps and a sign-out link, which a person who is not signed in must not get, and which the approved hub pages do not draw. The landed state template already writes the right header for its signed-out states (`States/StatePage.cs:141`, `SignedOutHeader`). The kit has the hub write its own frame (`Hub/HubFrame.cs`), byte-equal to the shell's apart from that signed-out header. Two cells pin it: H02 checks the header against `StatePage`, and H03 checks the rest against `PanelShell` with the two links removed. So a later change to either landed form turns a hub cell red. My prototype found the property true at all three profiles. This is Q-B1 (STOP-class).
3. **18 cells, 42 cases, 13 mutants** (recounted by program from the kit's own tables). Hub executable `Total: 1` -> `43`; hosted total `4692` -> `4734`; rules `1083` -> `1093` (PREDICTED; BASE numbers MEASURED from the push run's job logs). G1 gate on Opus 5.5, round 1 of 2.
4. **Partition is clean.** Lane A (X234) owns Server paths only, and this lane owns only `Hub/` and `Panel.Hub.Tests/`. The device seats' kits (X228, X233) name no Panel path. There is no shared root file, no csproj, no lock file and no slnx line.

## Facts re-measured (instrument, control)
| Fact | Value | Instrument / control |
|---|---|---|
| main | `86a7a2f1...` (PR 162 squash) | `gh api -X GET git/ref/heads/main` 09:15 |
| open PRs | 0 | `pulls?state=open` length |
| BASE push run | run 47070268187 attempt 1 success; linux/windows `total: 4692` (2 lines each), skipped 4/21, failed 0; guards 42/40 and 43/41; rules `Ran 149 tests`, `UNIT-TEST FLOOR: ran 149, floor 149`, `RULES: clean (1083 files)`; CELL-WATCH 0 | job logs by GET `--allow-escape-sequences`, colour stripped; control `total: 4692` counts 2 |
| Hub folder absent | 0 files under `src/Datasec.Suite.Panel/Hub*` | `find` over the tarball; control `Apps/UniversalPrint/` 8 files |
| Hub test project | 3 files; slnx `:50`; IVT `Datasec.Suite.Panel.csproj:8`; lock `cmp` equal to UP's (rc 0); `[Fact` 1, column-1 0 | `grep -n`, `cmp`, `grep -c` |
| PageScan copies | Panel.Tests and UP.Tests both `af120ffc...`; four app copies `ce6f7923...` | `shasum -a 256` |
| OXPd 1.x prompt | `SignInRoutes.cs:27` `/oxpd1/signin`; `:109` a 302 (no page drawn) | `grep -n -F` |
| Signed-out header | `StatePage.cs:141-143`; `StateText.SignInApp` "Sign in" `StateStrings.cs:114` | `sed`, `grep -n -F` |
| Approved H1/H2/H4 | texts, classes and controls at 800x600 and 480x272 (kit FACT 4) | python3 extract of the `frame` subtree; `grep -c -F` of each frozen text in the approved page -> 1 |
| C-143 answer 5 / 10 | `CLARIFICATIONS.md:2010` / `:2020` | `awk` |
| C-207 | `:2742` | `grep -n` |
| OXPD2-71 | Backlog; "Done when ... H1 shows only the methods the tenant's policy makes eligible and never a simulated QR ..." | project Jira helper (copy of the sweep's `jq.py`), `.env` in-process |
| Toolchain | `<project>/.tools/dotnet/dotnet --version` -> `10.0.404` | run |
| heavy-slots | `2\n` | `od -c` |
| `.tools` | 0 names matching `x235|b2561` | `grep -i -c`; control `x23` -> 3 |
| refs | `matching-refs/heads/b2561` 0; branches matching `hub|x235`: only `b1961/c7-hub-registration-wait` (unrelated) | GET; control `heads/b25` 22 |
| Prior PRs | 132 (scaffold), 133 (states, the signed-out header), 90 (OXPd 1.x sign-in start), 153 (H5/H6) | closed-PR list (162 rows) by GET |
| Seat tools | 5 copied `cp -n` from `s372/d2552/seat-tools/`, sha256 equal to kits X230/X216; X230's `heavy.py` `df9add82...` | `shasum -a 256` |
| Load | `3.75 2.35 1.65` at 09:18; 698 GiB free | `LC_ALL=C uptime`, `df -g` |

**The prototype** (`<d>/tools/proto.py`, output `<d>/proto-run.txt`, pages `<d>/proto-out/`, counts `<d>/cellcounts.txt`) restates the frozen markup and the page rules (tags, attributes, the link rule, defined classes with the body `p-s` exemption, secrets, ASCII). It covers 42 pages: H1 at seven method combinations, H2 at six method and stage pairs, and H4, each at three profiles. Results: 0 fail; largest page 1059 bytes; the `<img>`, `zzq` and off-panel link controls fired; frame equality True x3; 31 prototype strings, 31 distinct, all ASCII (30 hub keys plus the reused app name); `passkey`, `device code`, `qr` and `code` counted 0 on every H1 page, against a control of 75 for `sign in`. This is my own restatement, not the project's C#. The seat's run is the proof.

## D-decisions (Tuesday's defaults in the kit)
D1 paths `/panel/hub/{sign-in,confirming,link-badge,microsoft,cancel}`, all links. D2 30 texts (the approved pages' words plus Tuesday's words for combinations the pages do not draw); the app name and Cancel reuse the landed `StateText.SignInApp` and `PanelText.Cancel`. D3 views: `SignInPromptView(badge, digital, microsoft)` refuses none; `ConfirmingView(method, stage)` refuses undefined values; enums start at 1. D4 the hub frame (above) and the step line, the Waiting tag (class `tag`, the design's word) and the Cancel link. D5 H1: Standard/Large show up to three cards; Compact shows one joined badge card plus the Microsoft button; no QR, device code or passkey. D6 H2: the method line plus three tagged steps (Done / Working / Waiting, or Done / Done / Working), with a one-line Compact form. D7 H4: three tagged steps, with a Compact line plus a note. D8 the README in the UP README's form. D9 a byte copy of `PageScan.cs`.

## Q-questions for Tuesday (each default is in the kit)
- **Q-B1 (STOP-class): the hub's own frame or a shell overload?** Default: an own frame (`Hub/HubFrame.cs`) pinned to both landed forms, so no shared panel file changes. Alternatives: a signed-out overload of `PanelShell.Render`, which needs a shell round and re-runs every app test project; or the shell as it is, which puts a link to the apps and a sign-out link on a page for a signed-out person.
- **Q-B2: which folder?** Default: `src/Datasec.Suite.Panel/Hub/`, following plan B2474 lane L8. The hub is not a launcher app, and `PanelText` has no hub app name (MEASURED `AppHub` 0, control `AppUniversalPrint` 2). The sweep's row wrote `Apps/<Hub>/`.
- **Q-B3: draw the QR reserve?** Default: no. QR sign-in is not built, and drawing none satisfies "never a simulated QR".
- **Q-B4 (STOP-class): how do controls work, and who decides which methods show?** Default: every control is a link, and the host sets the three eligibility flags. The pages decide nothing.
- **Q-B5: how much of H4 to build?** Default: only the linking step, as the approved page draws it. Refusals and duplicates go to the landed `BadgeUnknown` state, and completion is the host's redirect.
- **Q-B6: what about method combinations the pages do not draw?** Default: Tuesday's words (`Use your digital badge`, `Use your work account`, `Tap your digital badge`, the SigningIn stage, two method lines).
- **Q-B7 gate:** G1 on Opus 5.5. **Q-B8 model:** Opus (`<project>/CLAUDE.md:7`). **Q-B9 names/window:** X235, `b2561b-x235`, branch `b2561b/x235-signin-hub-pages`, pane `Datasec/OXPd2-X235`; READY at Step 0 + 240.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp | Tuesday |
| 1 | `<src>` + `heavy.py`; origin; S2 numbers | drafter scratch; Tuesday S8; GitHub |
| 2 | files at BASE; approved pages | Step 1 clone; `Panel_Screens_v2/` |
| 3 | DECISIONS; reading; `Panel.Tests/PageScan.cs` | kit; Step 2; Step 1 |
| 4 | built BASE; own files; empty `keep-compile`, `_quarantine` | Steps 1, 3 |
| 5 | compiled tree; `mutants_x235.json`; empty `keep` | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; `words.py`; message file | Steps 6, 1 |
| 8 | commit; origin/main; `hosted3.py`; S2 | Steps 7, 1; stamp |

## UNMEASURED / NEVER RUN
- No C# was compiled. Every cell, mutant and Step 7 check is NEVER RUN. `mWaitingAsWorking` puts the same value on both arms, so a compiler warning under `TreatWarningsAsErrors` would be a compile STOP; the kit says so.
- Lane A's own kit was not written when I drafted, so its path list is UNMEASURED beyond the commission's table and the sweep's row. Tuesday should check disjointness when stamping both.
- The `ci.yml` lines at `86a7a2f1` were not re-printed (RELAYED from X216 and X193). The job logs at BASE echo `dotnet restore --locked-mode` and `bound=480` twice each.
- Whether the cards fit on a real panel (estimates in kit FACT 6, DERIVED); how the panel browser draws anything; the host's method policy.
- The wave-lock state beyond `heavy-slots` reading `2`.

## Disclosure (outside the fences)
- Reads only, apart from my three files and scratch. GitHub and Jira were GET only (Jira through the project's own helper, token never printed). There was no `cd`, no recursive search under a project folder (every project file came from the tarball by GET, apart from READ ONLY reads of `CLAUDE.md`, `BACKLOG.md`, `CLARIFICATIONS.md` and `Panel_Screens_v2/`), and no read of `Source_Documents/`, a key folder, `decisions.json` or any card. No `decision_queue.sh` was used: no card was needed, since every ruling the kit leans on is quoted from `CLARIFICATIONS.md`.
- I read four other Tuesday kits as form, as the commission allows: X230 B2552S (whole), its gate VERDICT B2556 (whole), X216 B2531C (whole) and plan B2474 (whole). I also read the device kits X228 and X233 with one `grep -o` for path prefixes only.
- The one temporary file outside scratch is `/private/tmp/claude-501/s/952791475228/scratchpad/sc.out` (the stamp_check output) in my session scratchpad.
