From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X375 (kit B2846A): one round so three phone screens match the drawing the product owner approved on 2026-12-08.** Gate **G2 UI** (CSS, one markup literal, README, tests; no sign-in path). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`). Marks: MEASURED, DERIVED, PREDICTED. **Drafter compiled nothing; it prototyped the CSS in Chrome on the landed HTML.**

## SCOPE (MEASURED by the drafter: row bands, pixel diff vs `<mocks>`)
F1. Link page: badge and all below it sit **16 px** high (text bands 200/226/271/342 vs drawn 216/242/287/358; panel top 322 vs 338); heading and button match (the mock's svg margin collapses through the badge).
F2. Ended badges draw a clock (`PanelStyle.cs:378-379` at BASE); drawn: a ring with "!". The link badge's printer is coarser than drawn.
F3. `HB/README.md:13-14` says no page uses the `.v1` frame (the phone pages do); `:33` says "three ends" (four: Declined, Expired, Refused, Mismatch); `:57` gets the two badges named.
OUT: printer screens, `m3-number`, `HubStrings`, `PageScan`, Server.

## PLACES
**BASE** = S2's main; STARTS ONLY AFTER `git grep -c -F '.ph-badge-w::after { left: 35px' <S2> -- src/Datasec.Suite.Panel/PanelStyle.cs` prints 1. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2846a-x375`; `<clone>` = `<lane>/clone`; `<x366>` = `<project>/.tools/b2829-x366` (READ-ONLY; copy the 15 `gate/` and `render/` files S6 names); `<mocks>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2823/png`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `HB` = `src/Datasec.Suite.Panel/Hub`; `HT` = `tests/Datasec.Suite.Panel.Hub.Tests`. Branch `b2846a/x375-phone-badges-as-drawn`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## FROZEN CSS (replaces the seven `.ph-badge` lines `PanelStyle.cs:373-379`, in the file's `"...\n" +` form)
```
.ph-badge { position: relative; width: 72px; height: 72px; margin: 16px auto 24px auto; border-radius: 36px; background-color: #E5F3FA; }
.ph-badge::before { content: ""; position: absolute; -webkit-box-sizing: border-box; box-sizing: border-box; left: 26.75px; top: 4.75px; width: 18.5px; height: 10.25px; border: 2.5px solid #0075AD; border-bottom-width: 0; background-color: #E5F3FA; /* nontext bg:#E5F3FA */ }
.ph-pr { position: absolute; left: 19.75px; top: 13.75px; -webkit-box-sizing: border-box; box-sizing: border-box; width: 32.5px; height: 16.5px; border: 2.5px solid #0075AD; border-radius: 4.25px; /* nontext bg:#E5F3FA */ }
.ph-pr::before { content: ""; position: absolute; left: 4.5px; top: 6.5px; -webkit-box-sizing: border-box; box-sizing: border-box; width: 18.5px; height: 12.5px; border: 2.5px solid #0075AD; background-color: #E5F3FA; /* nontext bg:#E5F3FA */ }
.ph-pr::after { content: ""; position: absolute; left: 21.05px; top: 2.05px; width: 3.4px; height: 3.4px; border-radius: 1.7px; background-color: #0075AD; /* nontext bg:#E5F3FA */ }
.ph-badge-w { margin: 0 auto 24px auto; background-color: #F1F5F9; }
.ph-badge-w::before { left: 19.75px; top: 19.75px; width: 32.5px; height: 32.5px; border: 2.5px solid #475569; border-radius: 16.25px; background-color: #F1F5F9; /* nontext bg:#F1F5F9 */ }
.ph-badge-w::after { content: ""; position: absolute; -webkit-box-sizing: border-box; box-sizing: border-box; left: 34.1px; top: 26.5px; width: 3.8px; height: 18.9px; border-style: solid; border-color: #475569; border-width: 13px 0 3.8px 0; border-radius: 1.9px; /* nontext bg:#F1F5F9 */ }
```
Markup `HB/PhoneLinkPage.cs:118`: the link badge holds one empty `<span class=\"ph-pr\"></span>` (`span`, `class` allowed by `PageScan`). Drafter's `StyleFindings` port on this CSS: 0 (control `navy`: 1).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2846A_X375_STATUS.md`: `PROGRESS B2846A-X375: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock (same command).
1. **Setup.** `<lane>/{logs,scratch,render,pdf,_quarantine/locks,dotnet-home,gate}`; copy S6 tools, sha256 = S6; `clone.py '<clone>' seat`; branch at BASE. PRIOR WORK: `git grep -c -F 'ph-pr' <BASE> -- src tests` prints nothing (control `ph-badge` prints counts). Hub and Panel tests whole at BASE, Totals (0: STOP). BEFORE renders (Step 4).
2. **Tests first** (`HT/PhoneLinkPageTests.cs`). **L07**: the link page holds `<div class="ph-badge"><span class="ph-pr"></span></div>` once, the other phone pages 0 `ph-pr`; `PanelStyle.PhoneSignIn` holds FROZEN lines 1-5 (the link badge) once each. **L08**: it holds FROZEN lines 6-8 (`.ph-badge-w`) once each and `border-width: 0 0 3px 3px` 0 times. L06's link literal (`:180`) takes the span. Red only L06-L08. Then the change and README per F3. Compile once first (error: STOP). Build `0 Warning(s)`; Hub and Panel Failed 0.
3. **Mutants** `<lane>/scratch/mutants_x375.json` (`mutants_c3.py` form, suite `hub`), sha256 in STATUS; ONE `run`, owner `'B2846A seat X375'`; all MATCH, undone. mBadgeUp (`.ph-badge` margin 16px -> 0): L07. mClockBack (`border-width: 13px 0 3.8px 0` -> `border-width: 0 0 3px 3px`): L08. mWLow (`.ph-badge-w { margin: 0` -> `16px`): L08. mSpanGone (span dropped): L06, L07.
4. **Renders and proof** (`<x366>`'s method; BEFORE at BASE, AFTER at HEAD): every `pages.txt` screen (4 sizes) plus `w320_m1-link` (320x568). `<lane>/render/proof.txt`, by program: (1) `pxdiff` vs `<mocks>`: 12 printer screens and `m3-number` 0 px; `m1-link`, `m2-ended`, `m4-notfinished`, `w320_m1-link` at most 400 px, rows only in the badge (120-151 link, 334-367 ended; prototype 307, 208, 208, 307); (2) row bands (a channel under 231) per phone screen, DRAWING / BEFORE / AFTER / offset px: AFTER 0, BEFORE -16 on the link page; (3) disc's first row at x 165 = drawing (131 link, 331 ended); (4) CSP 0 violations (control fires); (5) error, sign-out, launcher HTML byte-equal. **PDF** `<lane>/pdf/phone-badges-as-drawn.pdf`: DRAWING / BEFORE / AFTER per changed screen, offsets under each; read back; internal-name grep 0 (control fires). Path, bytes, sha256 in STATUS.
5. **Chain** (`CI=true`, `--locked-mode`, `-p:NuGetAudit=false`): `git add` by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = 1171 (PREDICTED, no new file).
6. **CHECKS:** OWNED PATHS by program (plant `HB/PhoneSignInPage.cs`: fires); `gitleaks git --staged` clean (planted `ghp_` finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); non-ASCII added 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, push, hosted.** ONE commit `-F <lane>/gate/commit-message-x375.txt`: title `Phone sign-in screens: the link badge sits as drawn and draws a printer; ended pages draw an exclamation mark`, body one paragraph (margin, printer, mark, README, L07-L08). Configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); `git log --format='%h %ae | %ce' -1`. GET main: moved: `STOPPED: NEEDS TUESDAY main moved to <sha40>`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total 5880 --rules 1171 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (e23abb9d push run 48063485779: 5878, 1171; +2 PREDICTED). Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2846A_X375_HANDOVER.md`, last `HANDOVER B2846A-X375: next <step> | done <steps>`.
9. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS. **LAST LINE:** `READY B2846A-X375: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## OWNED PATHS
`git diff --name-status --no-renames <BASE> HEAD` lists exactly 4 rows, each M: `src/Datasec.Suite.Panel/PanelStyle.cs`, `HB/PhoneLinkPage.cs`, `HB/README.md`, `HT/PhoneLinkPageTests.cs`. Any other path: STOP.

## REFUSE AT ONCE (Step 0)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; an S6 sha256 differs; `<lane>` exists; `matching-refs/heads/b2846a` by GET not 0 (control `heads/b2830` not 0); STARTS ONLY AFTER unmet; `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x375` name in `<briefs>` (STATUS and kit copy excepted).

## READ LIST (about 55 KB)
`<project>/CLAUDE.md`; `PanelStyle.cs` 365-395; `HB/PhoneLinkPage.cs` 105-170; `HB/README.md` 10-60; `HT/PhoneLinkPageTests.cs` 155-230; phone PNGs of `<mocks>`.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`; never move another lane's lock; a restore error but NU1900: STOP. Local 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch): RECORDED; any hosted red: STOP.
**Partition** (drafter, program): 0 of 4 paths shared with X367, X372-X374 or open PRs 245-251; control FIRED.
No device run, deploy or relay. A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 one empty `span` for the printer (two pseudo-elements cannot draw four shapes; `shadow` is refused): (a) yes. Q2 anti-alias pixels in the badge: (a) accepted under 400 px, shown in the PDF.

## Stamp
- (S1) STAMP: Tuesday s492, Wed 2026-12-09 00:22:35 AEDT (clock printed by the stamping command). Checklist run: read whole (Read tool); who-decided = card `datasec-oxpd-phone-screens-redesign-approve-1208` = a (live board 2026-12-08 20:11, in kam_rulings_today), Q1/Q2 are Tuesday's defaults; cited lines PanelStyle.cs:373-379, PhoneLinkPage.cs:118, HB/README.md:13-14 and :33, HT/PhoneLinkPageTests.cs:180 printed at S2 by GET and hold as the kit says; `ph-pr` at S2 0 (control `ph-badge` 9); STARTS ONLY AFTER anchor at S2 = 1. **CORRECTIONS (main moved past the drafting base, checklist 16):** Step 5 `repo_rules.py .` = **1172** (not 1171); Step 7 `hosted3.py ... --total 5904 --rules 1172` (S2 measured 5902 + 2 PREDICTED new cells L07, L08; not 5880/1171). Everything else stands.
- (S2) BASE (main sha40, hosted total, rules): **f4748798bb7469021b6969dfa797423659e2cc2c** (OXPd PRs 245-252 landed; main_checks_wait MAIN GREEN 7 of 7). Hosted MEASURED by Tuesday from its push run 48067582599 job logs (GET): linux total 5902 failed 0 skipped 4; windows total 5902 failed 0 skipped 21; rules clean (1172 files). None of PRs 245-252 touched the four OWNED PATHS (drafter partition vs 245-251; 252 = Onboarding + 2 test files). A main moved again before your push is a STOP as Step 7 says.
- (S3) PANES AND SLOT: allowed beside you: Datasec/OXPd2-X372 (%1944), Datasec/OXPd2-X373 (%1947), Datasec/OXPd2-X374 (%1950) (paths disjoint: drafter partition, 0 shared). Any other OXPd2 pane = REFUSE. Heavy: ONE OXPd slot via heavy.py (a wait is not a refuse).
- (S4) Q-ANSWERS: Q1 = (a) one empty span; Q2 = (a) anti-alias pixels under 400 px accepted, shown in the PDF. Both are Tuesday's defaults, not the product owner's.
- (S5) MODEL-AND-LEVEL: `claude-opus-5-5` (the project file `<project>/CLAUDE.md:7`: every agent on this project runs on the newest Opus; it wins over the routing table's Sonnet row for this tier). Default effort.
- (S6) TOOLS-SHA (`<x366>` files): the 15 sha256 lines in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2846A_S6_tools.sha256` (re-hashed by Tuesday, identical to the drafter's 15). Copy exactly those 15 files; `shasum -a 256` each = that file.
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by Wed 09 Dec 00:52 AEDT; push by Wed 09 Dec 03:22 AEDT; READY by Wed 09 Dec 04:22 AEDT; stop (HANDOVER) at Wed 09 Dec 05:22 AEDT.

READ-WHOLE-BY-TUESDAY: DONE
