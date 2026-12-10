# B3030 drafter report (OXPd_2 Lane R panel rail kit, seat X453)

- Fri 11 Dec 2026 07:22:27 AEDT: started; kit file absent, drafting.
- Fri 11 Dec 2026 07:23:32 AEDT: read commission, template kits B3019A/B3011A + reports, BACKLOG 488/497/485/486, project CLAUDE.md, C-375..C-388 (none newer); main GET 244ec064; scratch clone at 244ec064; designing.
- Fri 11 Dec 2026 07:28:03 AEDT: design chosen (PanelRail scope + HttpContext.Items, 4 M paths); census done; frozen texts clean; writing kit.
- Fri 11 Dec 2026 07:32:04 AEDT: kit written (size trim in progress); next sidecar.

STARTABLE: YES after the stamp. Kit X453 (Lane R) is BACKLOG 488 only. It owns 4 paths (all `M`, 0 `A`): PanelShell.cs, PanelRoutes.cs (the one Server path), ShellFrameTests.cs and CommonRoutesCellTests.cs. It adds two cells (F11, CI14), has three mutants, and changes no README. No extra item fits.

## Outputs
- Kit `2026-12-11_B3030A_SEAT-X453_oxpd-lane-r-panel-rail-switched-off-apps.md`: 10235 B (`wc -c`). Stamp S1-S7 are `____`; the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 2830 B, 20 claims, 20 measured. `stamp_check.py` gives rc 0 in launch mode. In stamp mode (`STAMP_CHECK_REPO` = my scratch clone at 244ec064) it also gives rc 0 and passes on rule (a) RANGES: the read-list total is 178726 B as an upper bound, and the kit plus the whole-read files come to 22401 B.
- **Seat read list** (`git show 244ec064:<path> | awk` ranges, `wc -c`): ranges 30352 B + CLAUDE.md 12166 B = **42518 B**. With the kit it is **52753 B**, under 60 KB.
- **My own read list** (`wc -c`): the commission, the B3019A kit, the B3019 report, the B3011A kit, ANSWER-1 and the project CLAUDE.md come to 53030 B. On top of that: BACKLOG 488, 497, 485 and 486 (extracted by awk), CLARIFICATIONS C-375, C-376 and C-386 to C-388 (lines 4354-4442; the file ends at C-388 and no newer entry exists), and the source ranges named in the kit.

## Facts measured (main GET 244ec064bad2632746f70645023d2b939e1177c8, 07:22:37; open PRs: none)
- **Where the switched-off apps are known.** They are known only in the Server: `PanelSession.IsOff`/`SwitchOff` (`PanelSessions.cs:391-410`). A root-list Graph 403 switches an app off (`PanelRoutes.cs:235`; the Mailflow, SharePoint and Teams routes do the same). The launcher reads `IsOff` (`PanelRoutes.cs:160-166`, which also makes Mailflow unavailable at Compact), and so does each app gate (403 NotAllowed, e.g. `PanelRoutes.cs:194-198`, `CommonRoutes.cs:95,102`). The Panel's `InternalsVisibleTo` names test projects only, so the Server can call only public Panel API.
- **How PanelShell is handed them.** Every rail page is written by the Server through ONE place, `PanelRoutes.WriteAsync` (`page = render();` at `:912`, a synchronous delegate). Every rail route gets its session through `LiveSessionAsync` (`:731-752`; 26 call sites in 7 route files). Sign-out at `:592` uses `SessionOf` and ends the session.
- **Design in the kit.** A new public `PanelRail.Render(IReadOnlySet<PanelApp>, Func<RenderedPage>)` in PanelShell.cs scopes a `[ThreadStatic]` set around one render and restores it in `finally`. `Rail` reads `PanelRail.IsOff`. The Server keeps the live session in `HttpContext.Items` in `LiveSessionAsync` and wraps `render()` in `WriteAsync`. A switched-off app becomes BASE's existing `rl-b rl-x` span, the same mark Universal Print has, so no class and no stylesheet change. **A Server path is needed: `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` only.** It is not one of X449's four files: X449 is READY at fba2c5a7 with StoreCertificate, ScanRoutes, the Server README and CompositionCellTests, so the two are disjoint.
- **Who else can call the new input.** `PanelRail.Render` is public, so any assembly that references Panel (Server, tests) can name any apps. The only effect is that those apps are not links on that one page's rail. Nothing is HP-facing. The `Items` key is a private object of PanelRoutes.
- **Census (rule 1).** `rl-x` appears on 6 test lines (ShellFrameTests:64, ShellPlacesTests:28,51, StatePageTests:39, PlaybookStyleTests:405, Panel.Teams TeamsPlacesTests:18). All of them render without a scope, so they stay unchanged. `rl-b` appears in 0 Server.Tests files (control: 4 Panel.Tests files). No Server cell compares a rail page of a session that has an app off: L11 compares row names only, G02/G03 the launcher, CI04's control the status, and the other SwitchOff cells assert error pages, which use PanelFrame and have no rail. mLeak is PREDICTED-MINIMUM with the named extra reds.
- **Rule 3 checks.** `PanelRail` has 0 hits in src+tests (control: PanelShell in 30+ files). `HttpContext.Items[` has 0 hits in src. F11 has no hit in ShellFrameTests and CI14 none in CommonRoutesCellTests (controls F10 and CI13 hit). `<lane>` b3030a-x453 is absent. `matching-refs/heads/b3030a` gives 0 (control b2836 gives 4). Briefs names with x453 give 0 (control x449 gives 2). dotnet is 10.0.404.
- **Rule 5 (PB01-PB12).** PanelStyle is untouched. The mark uses `rl-b rl-x rl-on-app lt-i lt-<icon> rl-t`, all already in `PanelStyle.cs:442,485-489`. PB06 and PB11 (`PlaybookStyleTests.cs:235-256,368`) render without a scope, so they stay unchanged.
- **Rule 4 counts.** Panel.Tests +1, Server.Tests +1, total T+2 is PREDICTED and unmeasured. Tracked files +0 (4 `M`), so RULES = S2's.

## Frozen texts checked at drafting (extracted from the kit by program)
- Commit message M1-M5: 372 B, sha256 `df848eebf8d4c8fb429716c4241f3bc8c44a49b60feeecbc67f753fea09cfee4`. The kit's sha16 `df848eebf8d4c8fb` is rebuilt from the kit's M lines.
- `words.py kit_msg.txt kit_T.txt` gives `WORDS: clean (2 files)`, rc=0. `words.py --control` gives `CONTROL FIRED: 13 of 13`.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: message 0, T1-T10 0; control `_X453_` gives 1. Non-ASCII: 0 in both.
- T1-T10 lengths are 114, 84, 115, 117, 117, 59, 49, 108, 100 and 27 chars, all at most 120. The leading spaces of T8-T10 (12/16/16) were checked by program.

## Extra items: none taken (each read whole)
- **497** (PB11 summary vs PB12) lives in PlaybookStyleTests.cs, not in this fix's files. X450's READY commit f83d74fc (not on main; diverged 2/2 from 244ec064) touches PlaybookStyleTests.cs, with the subject "PB12 pins the stylesheet shapes PB11 can read", so it may already carry 497.
- **485**: the markup half was met by PR 296 (records Note). The render half needs a device or browser.
- **486**: the tile stays off until the host wires the Universal Print job source (`LauncherPage.cs:54,150`). That is a Server/product wiring, not the rail.

## Questions for Tuesday (defaults)
- **Q1** Design. (a) **Default:** the ambient scope `PanelRail.Render` plus `HttpContext.Items`, 2 src files. (b) An explicit parameter through every page renderer: about 27 Panel page files plus their route calls across about 8 route files, in many other lanes' paths.
- **Q2** Mailflow at Compact, which the launcher shows as unavailable. (a) **Default:** not marked on the rail. The rail is not drawn at Compact (`PanelStyle.cs:477` `.p-c .rail { display: none; }`), and marking it would turn every Server cell that compares a Compact rail page against an unscoped render red. (b) Mark it, which widens the census.
- **Q3** (a) **Default:** 497, 485 and 486 stay out of Lane R, as above.
- **Q4** Kit size is 10235 B, at the 10 KB top. (a) **Default:** accept. (b) Trim.

## UNMEASURED / PREDICTED
- Nothing was built. F11 and CI14's reds at Rules 2-3 with `SH:71` as at BASE, the three mutants' reds, and that `[ThreadStatic]` raises no analyzer warning under TreatWarningsAsErrors are all PREDICTED (kit Q3 covers the last). BASE T and S2's counts are Tuesday's.
- That a page renders on the thread that set the scope rests on `WriteAsync` calling the delegate synchronously (`:912`, read).

## Outside the fences
None crossed. On the project I used only read git verbs (`rev-parse`, `show`, `grep`, `log`, `cat-file`). Write verbs (`clone`, `checkout`) ran only in my scratch clone (`/private/tmp/claude-501/s/211390045359/scratchpad/b3030/m`, cloned locally from the x449 lane clone, detached at 244ec064). A hook refused one clone command that used a `$S` path variable; nothing ran, and I re-ran it with literal paths. GitHub calls were `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. I ran one `dotnet --version`, opened no `4_Credentials`/`3_Access_Keys` file, and used no `cd`. PanelPhone*/PhoneLink* files are not touched.

DRAFTER B3030: DONE
