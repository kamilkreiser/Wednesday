# B2920 DRAFTER REPORT: kit B2920A, seat X404, lane L13 (OXPd 1.9 Action agent route), drafter for Tuesday s514, Wed 2026-12-09, written 16:42

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2920A_SEAT-X404_oxpd1-action-route.md` (59 lines, 13760 B at 16:41, ASCII only, 0 bytes > 127). That is about 1.5 KB over the 12 KB ceiling. The extra comes from the verbatim ServerHost line, the Q1 seam signature and the SECURITY section. Stamp slots S1-S7 and `READ-WHOLE-BY-TUESDAY` are left empty.
Scratch: `/private/tmp/claude-501/s/975512772196/scratchpad/b2920/` holds the main tarball, the fetched sources, the jar WSDLs and `overlap.py`.

## FOUND
- F1 MAIN: `898bfb32fb0c1826d6925f38e12840791fc4ccec` (read by GET at 16:31:48, `commits/main` and `branches/main` agree). This matches the commission, and main has not moved. Open PRs: 0 at 16:33:20.
- F2 PRIOR WORK (MEASURED, grep over the tarball of 898bfb32, `src tests contracts`): `ActionTriggered|ActionCompleted|ActionAgent|actionagent` 0, `service/action|service_action` 0, `agents/action` 0. `X-OXPd|OXPd-HMAC|OXPdHMAC` gives 1 hit, but it is a false one (`src/Datasec.Suite.Server/README.md:126`, "linux-oxpd1"). Control `Accessories`: 1918 hits in 47 files. `AG/Action/`, `AT/Action/` and `SV/Oxpd1/Action*` are all absent (control: `Agent*` = 3 files in `SV/Oxpd1`). `matching-refs/heads/b2920a` = 0 and `b2919a` = 0 (control `b2836` = 4). Of 281 branches, 0 match `action|secur|x40[34]|l1[23]` (control `x39` = 7). The Action contract files are not in `contracts/oxpd1/hp`: 13 folders, none of them action (L11's job).
- F3 PROJECTS EXIST (answering the commission): `src/Datasec.Suite.Adapters.Oxpd1.Agents/*.csproj` (ProjectReference Cards, InternalsVisibleTo the tests) and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/*.csproj` (xunit.v3). The kit changes no csproj or lock file. `AG` has no ASP.NET reference: `StringValues` 0 in `AG` (control 68 in `SV`), and `FrameworkReference|AspNetCore` 0 in the AG and Cards csproj and Directory.Build.props (control Server csproj 1). So the seam takes BCL types only (Q1 was corrected for this).
- F4 SERVERHOST LINE CAN GO IN NOW: X398 has landed (main = PR 276). No live lane owns `src/Datasec.Suite.Server/ServerHost.cs` by program: X399 owns `PhoneLinkRoutes.cs`, `PhoneLinkCrossSiteCellTests.cs` and `SV/README.md`; X402 owns `PanelSessions.cs` and two `ST` files; X400, X401, R443 and L12 do not touch it. The line goes directly after `ServerHost.cs:202` (the auth route's MapPost, outside the `#if !SUITE_EDITION_OXPD1` block at `:198-201`). No DI line is needed: `Oxpd1CallbackCredentials` and `Oxpd1AgentHostOptions` are already singletons (`:101-102`), and the route builds the no-op handler and the Off seam itself.
- F5 HP QUIRK (MEASURED, `actionagent.wsdl:53`): HP gives the output wsa:Action of ActionCompleted as `.../IActionAgentService/Action`, not `.../ActionCompleted`. The landed auth endpoint echoes its row's input action in replies (`Oxpd1AuthenticationAgent.cs:415`). This is Q2, default HP's text.
- F6 GUEST VALUE CONFLICT (MEASURED): the xsd example is `"guest:"` -> `Z3Vlc3Q6` (`actionagent.xsd:101`). HP's cloud-auth demo sends `"Guest:"` (`SecureActionAgent.cs:190`, B2912's scratch copy). This is Q4. Which form the M577 accepts is UNMEASURED and falls to L15.
- F7 OPERATIONS OWED TO L16 (MEASURED `actiondomain.xsd`): every HID payload needs an `accessoryContextId` (`:865,917,1009,1049`), and HidStartReading also needs a `callback` WebResourceWithTimeout (`:1023`). Both come from card triggers, so by default the HID builders are L16's (Q3). ReserveAuthenticationContext takes `agentId` (`:660`) and EndUserSession takes `uiContextId` (`:764`).
- F8 L12 INTERFACE: I read B2919A at 16:39, once it existed. Its Rule 3 is `TryVerify(Oxpd1SignedRequest, out string clientId)` (method, host, path, query, header lookup, envelope bytes). Its Rule 6 is `byte[] Sign(ReadOnlySpan<byte>)` plus `PublicKeyPem()`. It says it codes for L13 against Rules 3, 6 and 7, and lists `AG/Action/**` as a STOP. The kit's Q1 seam mirrors those shapes, so the later adapter is one file in `AG/Action/`.
- F9 NEW GAP, NOT IN B2912 OR B2919A: L12's verifier returns a `clientId`, but nothing binds a clientId to a device key. Without that binding, one device's HMAC secret could be presented together with another device's Basic credential. The kit's Q1 requires clientId = the clientId recorded for the credential's device key, and keeps the seam Off until that mapping exists. The mapping belongs to L14's registration. **For Tuesday: L14's kit must record the clientId per device key.**
- F10 LIMIT FOR L16 (SECURITY in the kit): once a card handler is registered, a forged HidReportEventTrigger sent with a stolen device credential could earn a ReserveAuthenticationContext. RECOMMENDATION: L16 refuses card triggers unless the seam is On.
- F11 ROUTE CELL PLACEMENT: a Server-level route cell would sit in `tests/Datasec.Suite.Server.Tests/`. B2909's overlap convention reads X402's test area there broadly. That cell is Q5, default (a): a new file `Oxpd1ActionRouteCellTests.cs`, which Tuesday adds to the overlap list. Its path is disjoint from every owned file.

## OVERLAP BY PROGRAM (`scratchpad/b2920/overlap.py`, fnmatch over owned and STOP lists, 16:36:02)
- Owned lists against owned lists: X399 0, X400 0, X401 0, X402 0, R443 0, L12 0.
- Against STOP lists: X402's own fence `SV/Oxpd1/**` matches `SV/Oxpd1/Action*.cs` (1). This is benign: the fence stops X402 from writing there and is not a write by X402. B2919A's fence `src/Datasec.Suite.Server/**` and `AG/Action/**` is the same kind of match.
- If Q5 = a: X402 counted broadly (`tests/Datasec.Suite.Server.Tests/**`) gives 1. That is the convention flag. The owned files are disjoint.
- Planted controls fired: `SV/README.md` hits X399 1, X402 1 and R443 1; `contracts/oxpd1/hp/x.xsd` hits X400 1 and X401 1; `AG/Security/X.cs` hits L12 1.
- X398 has landed and is not a live lane.

## PREDICTED
Hosted Total at S2 = main's (RELAYED from X398's STATUS: 5981, rules 1174), plus any lane that lands first, plus this kit's new cells. PREDICTED +30 to +40 cells: the Step 2 list plus Q5's 4. Step 2's printed count wins. Rules: +0 PREDICTED; Step 5 prints the count.

## SIDECAR LINES (stamp_check ids at 16:41:25; I did not write the .measured file, the commission forbids it)
- a768d043 | `<lane>`: an instruction (REFUSE AT ONCE: lane absent). Drafter `ls -d <project>/.tools/b2920a-x404` at 16:33 -> No such file (and `b2919a-x403` absent then).
- fbf28703 | `grep -n`: an instruction the seat runs. The drafter's own line reads are in FOUND (tarball of 898bfb32 plus `cat -n`).
- 0db4b9d9, af027d84 | `<J>`: jar `unzip -p` from the zip into scratch, sha256 `c900d787e534a1f2b2c8ef9620e95d349ba1c768ca9893e1f40e83c4cad02966` (16:32). The 16 files of the action, actionagent, domain_action and faults folders were extracted. The cited lines were read with `tr -d '\r' | cat -n`.
- 18a0e21d | `unzip -p`: same run as 0db4b9d9.
- 0c32135d | `Equals`: an instruction (code-read check by the seat). Nothing exists yet to measure.
- 11ff1068 | `repo_rules.py .`: an instruction. The drafter did not run it.
- e6fd7899 | `AG/Action/`: absent at 898bfb32 (`ls -d` -> no such directory; control `AG/Callbacks` present).
- e3f454ce | "has no ASP.NET reference": `grep -r -i -o StringValues` in AG = 0 (control SV = 68). `FrameworkReference|AspNetCore` in the AG and Cards csproj and Directory.Build.props = 0 (control Server csproj = 1). 16:41:35.

## TESTED
GET main (both endpoints), open PRs, matching-refs (with control), the branch list (with control). Tarball of 898bfb32 into scratch, with grep counts and controls. `cat -n` reads of AgentRoute.cs, AgentHandlers.cs, Oxpd1CheckedAgentEndpoint.cs, Oxpd1CallbackCredentials.cs 1-40, Oxpd1AuthenticationAgent.cs 225-470, ServerHost.cs 95-135 and 180-249, AgentRig.cs 1-40, and both csproj. Jar extraction plus actionagent.xsd whole, actionagent.wsdl 28-57, the binding's operations, actiondomain.xsd enumerations and payloads, and common.xsd ServerContextId (`:633-641`, 1-256, equal in BASE and the jar). HP example and demo lines were taken from B2912's scratch, read-only. Overlap script with plants. Kit size and ASCII. `stamp_check.py` (9 claims, listed above).

## NOT TESTED
No build, test, dotnet, `repo_rules.py`, `words.py` or gitleaks. No route was run. The M577 behaviour (guest form, poll trigger name, whether ActionCompleted follows 0 operations) is UNMEASURED: L15. I did not re-extract the cloud-auth demo zip myself. The `SecureActionAgent.cs` and `ActionAgentService.cs` lines are read from B2912's scratch (`/private/tmp/claude-501/s/840439208448/scratchpad/b2912/`), so the seat re-reads them from `<W>/hp-ext-oxpd-cloudauthpullprintdemo-1.0.zip` (RELAYED until then).

## HOW
Code was read only through `gh api` (contents, tarball, refs) with the commission's GH_CONFIG_DIR, into scratch. No local clone holds 898bfb32 (`cat-file` failed in the X398 clone and in `2_Project_Files`), so I ran no git verb in `<P>`. I opened no file under 4_Credentials or 3_Access_Keys. Nothing was written under `!CODING` or `DEV-Working`. I did not launch, message, push or stamp anything. Clocks come from `date`.

## LAUNCH LINE
Seat X404, kit B2920A, launch name `Datasec/OXPd2-X404`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2920a-x404`, branch `b2920a/x404-oxpd1-action-route`, level opus (claude-opus-5-5), gate G1. Launch after Tuesday stamps S1-S7. It can run in parallel with X403. It needs no printer.

## OPEN QUESTIONS (defaults in the kit)
- Q1, the signature seam until X403 lands: (a) the kit's own seam, which mirrors B2919A, ships Off and refuses signed requests; it also requires the clientId-to-device binding.
- Q2, the ActionCompleted reply action: (a) HP's `.../Action`.
- Q3, builders: (a) generic, Reserve and EndUserSession; the HID set goes to L16.
- Q4, the guest value: (a) `Guest:`.
- Q5, the route cell: (a) a new Server.Tests file.
- Q6, the contract read-back cell: (a) none now, owed to L11.
- Q7, state: (a) none; completions routed by the id prefix.
- Q8, main moves: (a) rebase; a ServerHost conflict is a STOP.
- Q9, edition: (a) both editions.

For Tuesday, outside this kit: F9, L14 must store the clientId per device key; F10, L16's kit carries the card-trigger LIMIT.

DRAFTER B2920: DONE
