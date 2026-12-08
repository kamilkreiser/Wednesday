From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X362 (kit B2822A): a fix round on the held phone-link screens branch: (1) bring in the main that holds the 5-minute QR time-out, with the one cell that change owes; (2) the link QR must fit and scan on the 480 x 272 (Compact) panel.** Two commits (a merge, then the fix), gate **G1** (a stylesheet part and one class; no route, no token path). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **Nothing frozen: you write the code to the rules. The drafter compiled and ran nothing; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## SCOPE (the product owner's 2026-12-08 rulings, RELAYED)
IN: the Compact QR fault only, and the merge. **OUT, moved to the separate redesign lane: the phone number's size, the phone button's label position, and ANY look of a phone page (`PhoneLinkPage`) or of the number-match page (`RenderMatch`).** A change that would alter how either looks: STOP question. Landing waits on the product owner's approval of the redesign: Tuesday's, never yours.

## STARTS ONLY AFTER (REFUSE AT ONCE otherwise)
The 5-minute time-out lane has landed: main by GET differs from `f0daf6364d1875f34ad496c4165d104d343b619b` and equals S2, and `git grep -l -F 'WaitLife' <S2> -- src/Datasec.Suite.Panel/Hub` prints `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`. The branch by GET is `29b3bcbfc61472349101ca2e432b9a002b959829` (pull request 242, open).

## WHY (MEASURED at 29b3bcbf unless marked)
F1 (RELAYED, render report B2819): on Compact the link QR is cut off, its steps hidden, and CoreImage reads `NO QR FOUND`. Cause: the QR PNG is 270 px (45 modules at `QrScale = 6`, `HB/PhoneSignInPage.cs:160`); the content area is `.p-c .cnt { top: 92px; bottom: 56px; }` (`src/Datasec.Suite.Panel/PanelStyle.cs:66`) under `overflow: hidden` (`:65`), so 124 px high (DERIVED). The img is drawn at `HB/PhoneSignInPage.cs:219`. The stylesheet's parts are pinned (`tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs:124-128`, `:170-177`: DesignSystem by sha256, Shell 2 selectors, Legacy 5 rules, Legacy last), so the fix is a NEW part between Shell and Legacy; those pins stay.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2822-x362`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2822/kit-tools-a`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `HB` = `src/Datasec.Suite.Panel/Hub`, `HT` = `tests/Datasec.Suite.Panel.Hub.Tests`. Branch `b2814/x354-phone-link-screens` (the existing one), push only it, fast-forward only; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE RULES TO BUILD
1. **Merge.** `git merge --no-ff -m 'Merge main into the phone link screens branch' origin/main` (any conflict: `git merge --abort`, STOP). Then **P09** (`HT/PhoneSignInPageTests.cs`, the mismatch end): the page holds `PhoneSignInPage.ReturnLine` once and `PageScan.All` runs on the page with that one line removed (as the time-out lane's P04 does); nothing else in P09 changes.
2. **One part.** `PanelStyle.cs`: `internal const string SignIn` (no final line feed, the file's literal style). `PanelAssets.cs:36`: `Stylesheet = DesignSystem + "\n" + Shell + "\n" + SignIn + "\n" + Legacy + "\n"`. Every selector of `SignIn` starts `.p-c ` and names the class `lqr`; only the nine colours (none needed); no other part names `lqr`.
3. **One class.** `RenderLinkWaiting` writes `<img class="lqr" src=...>` at every profile; no other renderer writes `lqr` (not `RenderWaiting`'s Microsoft QR at `:172`). At Standard and Large no rule names `lqr`, so they draw as before.
4. **The fit (Compact).** The QR is drawn at a whole number of px a module (PREDICTED 2 px: 90 x 90), beside the steps; all four content paragraphs of the page (line 1, the QR, step 2, the life line) end inside `.cnt`, with the fallback button off AND on.
5. **Folds from the gate's Info list (one line each):** Info-3 `HT/HubPageTests.cs:293` "41 keys" to "65 keys"; Info-4 swap expected and actual at `HT/PhoneSignInPageTests.cs:233`, `:304`, `:305`. Not folded (named): Info-1, Info-2, Info-5, Info-6 (the next lanes').
6. **Docs:** `PanelStyle` and `PanelAssets.Stylesheet` summaries say four parts; `src/Datasec.Suite.Panel/README.md` 50-54 names `PanelStyle.SignIn`; `HB/README.md` one line. The class-check helpers (`HT/HubPageTests.cs:497`, `HT/PhoneLinkPageTests.cs:157`) may also read the new part where a page holds `lqr`; no other widening.
**Who else can call this with a value they choose:** nobody (no route, no parameter; a class and a fixed stylesheet).

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE> HEAD` lists exactly the 11 rows of `<src>/owned_x362.txt` (2 A, 9 M). Any other path: STOP. **`HB/PhoneLinkPage.cs`, `HT/PhoneLinkPageTests.cs`, `HB/HubStrings.cs`, `HB/HubPaths.cs` must be byte-equal to 29b3bcbf** (merge aside): any edit, STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not S6; `<lane>` exists; STARTS ONLY AFTER unmet; `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x362` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2822A_X362_STATUS.md`: `PROGRESS B2822A-X362: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock (same command).
1. **Setup, PRIOR WORK.** `<lane>/{logs,scratch,render,pdf,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `git switch b2814/x354-phone-link-screens`; HEAD = 29b3bcbf. PRIOR WORK: `git grep -c -i -E 'lqr|PanelStyle\.SignIn' -- src tests` prints nothing (control: `PanelStyle.Shell` prints counts). Read the READ LIST.
2. **Merge (rule 1).** Build `0 Warning(s)`; Hub tests whole: P09 is the only red (PREDICTED); fix it; Hub and Panel test totals (0: STOP). **BEFORE renders** (Step 5's method) of the waiting page, Compact fallback off and on, Standard, Large.
3. **Tests first, then the change (rules 2-6).** New cells after P09: **P10** the stylesheet is the four parts in order, `SignIn` holds at least one rule, every selector starts `.p-c ` and names `.lqr`, no other part names `lqr`; **P11** `lqr` once on the link waiting page at each profile, 0 on every other Hub page and phone page. Build fails only on `SignIn` (CS0117). Then the change: build `0 Warning(s)`; Hub Total = Step 2's + 4 (P10 one, P11 three rows; PREDICTED), Failed 0; Panel tests Failed 0.
4. **Mutants:** `<lane>/scratch/mutants_x362.json` (`mutants_c3.py` form, lines 1-40), its sha256 in STATUS before the run; compile each NEW once (error: STOP question); ONE `run`, owner `'B2822A seat X362'`; all MATCH, all undone. **mUnscoped** (one selector without `.p-c `): P10. **mPartLeftOut** (Stylesheet without SignIn): P10. **mClassGone**: P11. **mClassOnCodePage** (`:172` img gets `lqr`): P11.
5. **Renders (B2819's method, RELAYED):** `gate/render-RenderTool.csproj` + `gate/render-Program.cs` as a throwaway project at `<clone>/render-tool/` (never staged; quarantine it before Step 6), headless Chrome inside an iframe of the exact size, `sips` crop to 480x272, 800x600, 1280x800. Properties: (a) `swift gate/qrread.swift` on the AFTER Compact PNG prints `https://printsuite.mock.datasec-rd.com/p/q7Lm2xR9vT4kPz0aBc8dEf`, fallback off and on (control: the BEFORE Compact PNG prints `NO QR FOUND`); (b) a wrapper in `<lane>/render` (never in the repo) prints each content paragraph's bottom and `.cnt`'s bottom: every one inside; (c) Standard and Large AFTER pixel-equal to BEFORE by a program you name (a difference: STOP). **PDF:** `<lane>/pdf/compact-qr.pdf`, 4 pages (Compact before and after, fallback off and on), no internal name, seat id or B-number; its path, bytes and sha256 in STATUS. Tuesday sends it.
6. **Chain** (every restore, build, publish `CI=true`, `--locked-mode` on restore, `-p:NuGetAudit=false`): `git add` the changed paths by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count + 2 (242's two new files; PREDICTED).
7. **CHECKS:** OWNED PATHS by program (plant `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs`: fires); `gitleaks git --staged` clean (planted `ghp_` control finds 1, quarantined); `words.py` on the added lines of `git diff <BASE>`, the merge message and the commit message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in staged files 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
8. **Commit, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x362.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); `git log --format='%h %ae | %ce' -2`. GET the branch: not 29b3bcbf, STOP; GET main: moved from S2, STOP. `git push origin HEAD:refs/heads/b2814/x354-phone-link-screens` (fast-forward; never force). `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 11 + 4> --rules <Step 6's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
9. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2822A_X362_HANDOVER.md` (done / in hand / next / processes / decisions), last line `HANDOVER B2822A-X362: next <step> | done <steps>`.
10. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS. **LAST LINE:** `READY B2822A-X362: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (lines at 29b3bcbf)
`<project>/CLAUDE.md`; `HB/PhoneSignInPage.cs` 150-233; `src/Datasec.Suite.Panel/PanelStyle.cs` 1-70 and 290-312; `src/Datasec.Suite.Panel/PanelAssets.cs`; `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs` 120-184; `HT/PhoneSignInPageTests.cs` 200-340; `HT/HubPageTests.cs` 268-300 and 496-520; `HT/PageScan.cs` 1-40; `gate/` headers.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot through `<lane>/gate/heavy.py`, a new label per job; never move another lane's lock; a restore error but NU1900 is a STOP. Local classes 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED; any hosted red is a STOP.
**Partition** (`d2822/partition2822.py`, run by the drafter): 0 shared paths with X356, L3b (X357), and sweep lanes O3, O4, O6; 3 shared with the time-out lane, ORDERED (it lands first; the merge brings it in). Control (`PhoneLink.cs` planted) FIRED. No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole, to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 bring main in: (a) a merge commit, no force push (squash-landing drops it); (b) rebase with a force push. Q2 the Compact QR size: (a) 2 px a module beside the steps; a real phone scan at that size is UNMEASURED. Q3 the typed-code page's Microsoft QR on Compact: (a) out of this round (UNMEASURED whether it clips). Q4 fold Info-3 and Info-4: (a) yes.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main after the time-out lane; hosted total and rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X362 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2822A_SEAT-X362_oxpd2-screens-fix-round.md'"`

READ-WHOLE-BY-TUESDAY: ____
