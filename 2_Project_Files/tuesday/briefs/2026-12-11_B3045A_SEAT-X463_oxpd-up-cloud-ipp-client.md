From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X463 (kit B3045A, lane UP4, re-cut of B3039C): the cloud IPP client in a NEW library `Datasec.Suite.UniversalPrint.Cloud`, fakes only.** One commit, gate **G1**. The drafter probed this layout in its own scratch copy (below) but built nothing in the project: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3045A at main 30bdb7c5; RELAYED where said)
`<U>` = `src/Datasec.Suite.UniversalPrint`, `<C>` = `src/Datasec.Suite.UniversalPrint.Cloud` (NEW), `<T>` = `tests/Datasec.Suite.UniversalPrint.Tests`, `<old>` = `<project>/.tools/b3039c-x462` (READ ONLY), `<K>` = `<old>/keep`, `MUT` = `<old>/mut.py`. NEW, ABSENT at BASE: `CC` = `<C>/CloudIppClient.cs`, `CO` = `<C>/CloudIppClientOptions.cs`, `CE` = `<C>/CloudIppException.cs`, `CR` = `<C>/CloudIppError.cs`, `CP` = `<C>/Datasec.Suite.UniversalPrint.Cloud.csproj`, `CL` = `<C>/packages.lock.json`, `CT` = `<T>/Cloud/CloudIppClientTests.cs`, `FH` = `<T>/Cloud/FakeCloudHandler.cs`. CHANGED: `SX` = `Datasec.Suite.slnx`, `TP` = `<T>/Datasec.Suite.UniversalPrint.Tests.csproj`, `TL` = `<T>/packages.lock.json`. READ ONLY: `SF` = `<T>/Registration/SurfaceTests.cs`, `JR` = `src/Datasec.Suite.Jobs.Transport/README.md`.
- Seat X462 (kit B3039C) STOPPED: with the client inside `<U>`, UP.Tests whole 573, failed 1, `L03: System.Net.Http, System.Net.Primitives` (RELAYED, its HANDOVER; the drafter reproduced it in scratch: same total, same red). L03 (`SF:232`) reads `typeof(RegistrationKeys).Assembly.GetReferencedAssemblies()` (`SF:235`): the LIBRARY `<U>`, never the test assembly; and `<U>`'s csproj text only (`SF:248`). It stays as it is (the coordinator's ruling); `SF` is not touched.
- The repository's own pattern: `JR:4-5` says Jobs.Transport "is its own assembly because the job library references no network code"; its cells live in Jobs.Tests. `<C>` copies that: it references `<U>` (never the reverse: L03), its cells stay in UP.Tests (`TP` references `CP`), so FakeIssuer, TestClock, `Bench.T0` and `Expect.NewId` (internal to UP.Tests) need no copy.
- All four library files move (only `CC` needs System.Net*, RELAYED), because `CE`'s constructor is `internal` and only `CC` calls it; namespace `Datasec.Suite.UniversalPrint.Cloud` (912 of 912 namespaced `.cs` files under `src/` start with their project's name).

## RULES (CLOSED; else a STOP question)
1. The six `<K>` files are the base text: each equal to the HANDOVER's sha256 (`CloudIppClient.cs e1571a28a863734e`, `CloudIppClientOptions.cs fad97c29a2794b6b`, `CloudIppException.cs e1c9944359002b91`, `CloudIppError.cs b9d0cff65b979f26`, `CloudIppClientTests.cs 5b68656d84d5b7b1`, `FakeCloudHandler.cs f37f9946f66a4865`), `MUT` `bcad8445467448711959`. Copy, never edit `<K>`.
2. Edits, each an exact line replacement that matches ONCE:
   - E1 `CC`, `CO`, `CE`, `CR`: `namespace Datasec.Suite.UniversalPrint.Ipp;` becomes `namespace Datasec.Suite.UniversalPrint.Cloud;`.
   - E2 `CC` only: the line `using Datasec.Suite.UniversalPrint.Ipp;` inserted directly above `using Datasec.Suite.UniversalPrint.Registration;`.
   - E3 `CT`: `using Datasec.Suite.UniversalPrint.Cloud;` inserted directly above `using Datasec.Suite.UniversalPrint.Ipp;`; after the line ending `".config", ".runsettings"];` insert a blank line, then L1, L2; the line `        var files = new[] { "tests/Datasec.Suite.UniversalPrint.Tests", "src/Datasec.Suite.UniversalPrint" }` becomes `        var files = ScannedFolders`.
   - E4 `FH`: none.
   - F1 `CP`: exactly P-lines 1-8. F2 `SX`: P9 inserted directly below the line holding `src/Datasec.Suite.UniversalPrint/Datasec.Suite.UniversalPrint.csproj`. F3 `TP`: P10 inserted directly below the line holding `../../src/Datasec.Suite.UniversalPrint/Datasec.Suite.UniversalPrint.csproj`.
   - `CL`, `TL`: written by the restore only (Step 2), never by hand.
```
L1     private static readonly string[] ScannedFolders =
L2         ["tests/Datasec.Suite.UniversalPrint.Tests", "src/Datasec.Suite.UniversalPrint", "src/Datasec.Suite.UniversalPrint.Cloud"];
P1 <Project Sdk="Microsoft.NET.Sdk">
P2   <ItemGroup>
P3     <ProjectReference Include="../Datasec.Suite.UniversalPrint/Datasec.Suite.UniversalPrint.csproj" />
P4   </ItemGroup>
P5   <ItemGroup>
P6     <InternalsVisibleTo Include="Datasec.Suite.UniversalPrint.Tests" />
P7   </ItemGroup>
P8 </Project>
P9     <Project Path="src/Datasec.Suite.UniversalPrint.Cloud/Datasec.Suite.UniversalPrint.Cloud.csproj" />
P10     <ProjectReference Include="../../src/Datasec.Suite.UniversalPrint.Cloud/Datasec.Suite.UniversalPrint.Cloud.csproj" />
M1 UniversalPrint.Cloud: an IPP client for the print service with the device token
M2 A new library beside UniversalPrint holds the network code, so UniversalPrint
M3 still references no network assembly. One HTTPS POST per call to an allowed
M4 host (none by default), the device token as a Bearer header; a 401 or 403 drops
M5 the held token; nothing is resent. Cells CX01 to CX09 use an in-process handler
M6 only; CX09 finds no Microsoft host name in the scanned folders. Backlog 191 in
M7 part: the print service host rule.
```
Label, ONE space, the line, kept word for word; LF; every text file ends in one LF.
3. RESULT sha256 (first 16 hex; the drafter's probe, same edits, restore of Step 2): `CC 6951ef08ff9ff053`, `CO 9f514ec31224580f`, `CE 7ddd522c2cd24335`, `CR a1e24a7e9eb618d8`, `CP 06b0606f94591262`, `CL fe1fb83e38d374ea`, `CT eb3f2b9c91f11edb`, `FH f37f9946f66a4865`, `SX 12853410405de8db`, `TP 9403920231acad14`, `TL 147c7d323800b3fb`. Any other: STOP q.
4. Everything else of the RULES of kit B3039C stands as the `<K>` text holds it (host rule, token bytes 0x21..0x7E, no resend, 401/403 drops the token, no `SocketsHttpHandler`, `HttpClientHandler`, `HttpClient`).

## CELLS AND PREDICTION (MEASURED by the drafter's probe: scratch copy of main 30bdb7c5 + this layout, project-local dotnet 10.0.404, `-c Release`, CI=true)
`CT` holds CX01-CX09 unchanged but E3 (26 rows). Class `Datasec.Suite.UniversalPrint.Tests.Cloud.CloudIppClientTests`, method `CX01_default_options_allow_no_host`. Filter `--filter-class <that class>` on `dotnet test --project TP --no-build` (RELAYED: X462 measured 26 with it); print every Total; **Total 0: STOP**.
- UP.Tests whole at BASE: Total 547, Failed 0. With the layout: Total 573, Failed 0 (L03 green; L03 alone by `-method`: Total 1, Failed 0). Old layout in the same probe: 573, Failed 1, `L03: System.Net.Http, System.Net.Primitives` (the control fires).
- STUB (`MUT` STUB on `CC`), class filtered: Total 26, Failed 25 (CX01, CX02 x9, CX03, CX04 x5, CX05 x2, CX06 x5, CX07, CX08); CX09 green.
- Mutants (`MUT` on `CC`, alone, undone, `cmp` to the Step 2 copy): **mAnyHost** 5 (CX01, CX02 other/x./evil rows, CX08); **mNoBearer** 3 (CX03, CX05 x2); **mNoInvalidate** 2 (CX05 x2); **mAnyByte** 6 (CX04 x5, CX08); **mAnyRequestId** 1 (CX06 id row). Each compiled rc 0, 0 warnings. Other red: STOP q.
- CX09 scope: 93 files (`<T>` 36, `<U>` 51, `<C>` 6), floor 85 kept; R1 0 (control `GraphOptions.cs` 1).
- Restore: locked-mode restore of the layout BEFORE the lock write fails `NU1004` on `TP`; after it, rc 0. The write changes exactly `CL` (new, 348 B) and `TL` (+6 lines); the other 59 lock files are unchanged.
- `repo_rules.py`: `RULES: clean (1225 files)` (1217 at BASE + 8 added; the probe force-added the 3 tracked `*keystore*` names `.gitignore` hides).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3045a-x463`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ ONLY; S6); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3045a/x463-oxpd-up-cloud-ipp-client` (push only it); launch `Datasec/OXPd2-X463`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404 at drafting) as `DOTNET_ROOT`, first on `PATH`. No port.
**OWNED PATHS** (`<lane>/gate/owned_x463.txt`; `diff --name-status --no-renames <BASE>`) exactly `A` of `CC`, `CO`, `CE`, `CR`, `CP`, `CL`, `CT`, `FH` and `M` of `SX`, `TP`, `TL` (11). **Any other: STOP** (`<U>/**`, `SF`, any other csproj or lock, Jobs.Transport, AdminApi, Server stay).
**PARTITION** (breach = STOP; `S/` = `src/Datasec.Suite.`, `T/` = `tests/Datasec.Suite.`): X459 `<project>/.tools/b3037a-x459/gate/owned_x459.txt` (9 paths: `S/Panel/{PanelAssets,PanelStyle}.cs`, `S/Server/{Panel/PanelSessions,RequestTiming,ServerHost}.cs`, `S/Server/README.md`, `T/Panel.Tests/ShellFrameTests.cs`, `T/Server.Tests/{PanelScreenTimeout,RequestTiming}CellTests.cs`); UP2 (X461) `S/Server/Panel/{PanelHeldJobs,UniversalPrintRoutes,LabHeldJobs}.cs`, `S/Server/ServerHost.cs`, `T/Server.Tests/PanelLabHeldJobsCellTests.cs`; PH (X455) `S/Panel/{PanelAssets,PanelStyle}.cs`, `S/Panel/README.md`, `S/Panel/Hub/PhoneSignInPage.cs`, `S/Server/Oxpd1/{PanelPhoneSignIn,PhoneLink}.cs`, `S/Server/README.md`, `T/Panel.Tests/{ShellFrameTests,PlaybookStyleTests}.cs`, `T/Panel.Hub.Tests/PhoneSignInPageTests.cs`, `T/Server.Tests/{PanelPhoneMatch,PanelPhoneSignIn,PhoneLink,PhoneLinkRoute}CellTests.cs`; A2 `S/Adapters.Oxpd1.Agents/**`, `T/Adapters.Oxpd1.Agents.Tests/**`; F `build/**`, `.github/**`; R `BACKLOG.md`, `CLARIFICATIONS.md`, others' STATUS. 0 shared. **A lane that also changes `SX`, any `packages.lock.json` or `TP`** (none of the above, at drafting): STOP q.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; a `<K>` or `MUT` sha256 not RULE 1's; `<lane>` exists; `matching-refs/heads/b3045a` not 0 (control `heads/b3037a` 1 at drafting); dotnet not 10.0.404; an `x463` name in `<briefs>` but this seat's; a pane S3 refuses; an `A` path present at BASE (`<C>` contents GET 404 at drafting); BASE blobs not `SF` `8ed565ab56`, `SX` `0fe26e4d57`, `TP` `478957a9ab`, `TL` `24be47de11`, UP csproj `43c8428b0b`, `<T>/Registration/FakeIssuer.cs` `4cbdff05cc` (a moved `SX`/`TP`/`TL`: STOP q, RULE 3 no longer holds).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3045A_X463_STATUS.md`: `PROGRESS B3045A-X463: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; `cp` the four `<src>` tools and `MUT` to `<lane>` (sha256 in STATUS); owned list; `<lane>/gate/commit-message-x463.txt` (M1, blank, M2-M7, labels off, LF; 509 B, sha256 `6f597b58d8868cea`); `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch touching `CloudIpp*`, `<C>/`, `SX` or `<T>/Cloud/`: STOP. Re-print WHY's pointers (`grep -n`; mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`): restore, build, UP.Tests whole, its Total (547 at 30bdb7c5); 0: STOP.
2. **Place**: `cp` the six `<K>` files to their paths (CC CO CE CR into `<C>`, CT FH into `<T>/Cloud/`), `cmp` each to `<K>`; apply E1-E3, F1-F3 by program (each old line matched once, else STOP q); `cp` the result `CC` to `<lane>/keep/CC.step2`. Restore WITHOUT `CI=true` and WITHOUT `--locked-mode` (heavy.py, `-p:NuGetAudit=false`; print `${CI:-unset}`: `unset`): it writes `CL` and `TL`. `git status --porcelain -uall` lists exactly the 11 paths; RULE 3's eleven sha256 equal (else STOP q). Then the locked restore (`CI=true`): rc 0.
3. **Compile first**: build (warnings are errors) rc 0, `0 Warning(s)`; STUB and each mutant once (`python3 -I <lane>/mut.py <clone>/CC <name>`), compile, undone (`cmp` to `<lane>/keep/CC.step2`). Compile error: STOP q, never the seat's fix.
4. **Tests first.** STUB in, class filtered: 26 / 25 as predicted, else STOP. STUB out: 26 / 0. UP.Tests whole = Step 1's + 26, Failed 0; print L03's own line (passed). Mutants: reds as predicted.
5. **Chain:** `git add` the 11; OWNED PATHS by program (a planted `S/AdminApi/x` fires); every `packages.lock.json` but `CL`, `TL` equal BASE (`git diff --quiet <BASE> -- <each>`); UP.Tests whole Failed 0; `python3 -I build/repo_rules.py .` prints `RULES: clean (1225 files)`. No local whole run.
6. **CHECKS:** `words.py` on the message and the added lines of the 9 non-lock files, exit 0 (the two lock files are judged by RULE 3's sha256: they hold `linux-x64`/`win-x64`, which `words.py` counts as seat ids, 2 hits in the drafter's run); `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over message and all added lines 0 (control `_X463_` fires); non-ASCII added 0; R1 over added lines 0 (control fires); `SocketsHttpHandler|HttpClientHandler|new HttpClient\(` over the 8 `A` files 0 (control `src/Datasec.Suite.Jobs.Transport/HttpIppTransport.cs` 1).
7. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'` = the repo's `user.email`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+26> --hardened-scan --rules 1225` plus `--skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's (the Server publish is unchanged: `<C>` is no Server reference). **Main moved**: rebase (owned conflict: STOP; `SX`/`TP`/`TL` moved on main: STOP q), Steps 1-5 again, `--total` moved main's + 26. Hosted red: STOP, no re-run.
8. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3045A_X463_HANDOVER.md`, last line `HANDOVER B3045A-X463: next <step> | done <steps>`.
9. STATUS: PRIOR WORK, red-first, mutants, NOT RUN (service, tenant, device); FOR RECORDS at `<sha40>`: 191 in part (print service host rule); new library `<C>` (no Server reference yet); 57, 302 untouched. **LAST LINE:** `READY B3045A-X463: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md` (12166 B); `<project>/1_Project_Definition/Briefs/2026-12-11_B3039C_X462_HANDOVER.md`. `awk` ranges at BASE: `SF` 225-251; `JR` 1-8; `<U>/Registration/CloudDeviceTokenHolder.cs` 1-70, 140-200; `<U>/Ipp/IppReader.cs` 20-45. HEAVY: `heavy.py` queues, never a STOP. **No send to any Microsoft endpoint; no tenant, Azure, Graph, device, HP or human contact**; no Jira write; quarantine, never delete; no seat id in repo; the old lane's folder is never written. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. In a whole run, RECORDED not STOP: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound with a CELL-WATCH `step start` line); 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch). Hosted red: STOP. Q2 an analyzer warning: (a) STOP q; (b) suppress.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
