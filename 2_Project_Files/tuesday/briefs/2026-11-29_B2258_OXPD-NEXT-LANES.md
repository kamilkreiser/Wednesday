# B2258: OXPd_2, the next disjoint build lanes (a ranked lane plan, not kits)

Read-only planner for Tuesday s342, commission `tuesday/briefs/2026-11-29_B2256-B2258_NEXUSAI-L3-L4-AND-OXPD-NEXT-LANES_COMMISSION.md`, section B2258 only. `DRAFTER_RULES.md` read whole. Clocks by `date`: first read `Sun 29 Nov 2026 20:37:09 AEDT`; GitHub reads 20:37:32 to 20:43:50; writing started `20:45:07 AEDT`. Scratch: `fleet/state/s342/d2258/` (tree of main, the two compares, the disjointness script and its output, copies of the files read by GET). Nothing was written in the project folder, GitHub, Jira, Azure, cards or mail; no dotnet, test or lock; `Source_Documents/` and `4_Credentials/` not opened (only `GH_CONFIG_DIR` was pointed at).

Marks: **MEASURED** (instrument named), **DERIVED** (my reading or arithmetic), **RELAYED** (read in someone else's record, not re-checked), **UNMEASURED**. Card ids appear only in the grants table, a Tuesday-tree quote; no kit text here.

## BLUF

1. **Main is `e0419ca0`** (PR 81), the same main Tuesday read at 20:32:38. 81 of 81 PRs closed with a merge time, **0 open** (MEASURED: `gh api -X GET repos/datasecau/OXPd_2/commits/main` and `pulls?state=all`, 20:37:32).
2. **Most of plan r2's code lanes have landed.** These are built: L0, L1c, L1x (two rounds), L1 (two rounds), L2, L3a, the L3b agent route, L5, L6 (round 1), AZ-1, AZ-1X, L8 slice 1, the SharePoint, Teams and Mailflow first slices, and UP rounds 1 and 2 (PR titles 57 to 81, MEASURED). **The gaps that block the working copy are all in what joins those modules together.**
   - Nothing signs a user in today. The host's OXPd 1.x handler is `NotWiredAgentHandler`, and the landed post-prompt answer has no `Succeeded`.
   - No panel page exists. `Datasec.Suite.Panel` is three skeleton files.
   - The host has no scan or print route, and its print sender is not wired.
   - No server VM exists in Azure.
3. **Six lanes can start NOW** on `e0419ca0`. Each needs no Kam ruling and no device, tenant or Azure write, and each is path-disjoint from b2239, b2240 and b2245 and from the other five. The proof is in §3: 0 overlaps, with both controls firing.
4. **The top three, by value toward a working copy before Christmas:**
   - **N1: wire sign-in into the 1.x agent route.** Owns `Server/**`, `Server.Tests/**` and the agent-answer file in `Adapters.Oxpd1.Agents`. G1, 2 rounds.
   - **N2: the server VM template and boot.** Owns `deploy/azure/**` and `packaging/linux/**`. It runs no dotnet and takes no slot. G1, 2 rounds.
   - **N3: the panel pages.** Owns `Panel/**`, `Panel.Tests/**` and `Panel.OneDrive.Tests/**`. G1, 2 rounds.
5. **The next Server lane cannot start now.** N7 (scan and print routes, mounting N3's pages) owns the same `src/Datasec.Suite.Server/**` as N1, so it follows N1 and N3. It is on the longest chain to WC-0.
6. **The owed register lags.** `BACKLOG.md` ends at item 171, the records of PR 62 (MEASURED: last `^[0-9]+\. ` line is 1266/1273). It does not yet record PRs 63 to 81; the R350 to R354 records chain is in flight (RELAYED from today's brief list). Owed item 168 is still unticked although PR 74's title says "OneDrive item ids end at the end of the text" (MEASURED: title). That is a records point, not a lane.

## 1. Plan r2 items: built, open, or not built (frame: plan r2 §3 lanes and its "after the window" list; built = a merged PR title names it)

| Plan item | State on `e0419ca0` | Evidence |
|---|---|---|
| L0 scaffold | built | PR 60 `0ee3b091` (MEASURED title) |
| L1c 1.x contracts | built | PR 63 |
| L1x context calls | built (2 rounds) | PR 69, PR 75 |
| L1 agent host (auth agent ops) | built (2 rounds) | PR 66, PR 71 |
| L2 Entra token code | built | PR 62 |
| L3a host composition | built | PR 64 |
| L3b agent route | **half built**: route and 4 s bound; **sign-in not wired** | PR 77 title "no prompt answered until sign-in is wired"; Server `README.md:6` "Not wired yet: ... Entra sign-in (the token refresher throws), the device's credential on the OXPd 1.x route and the app modules"; `AgentHandlers.cs:71` `NotWiredAgentHandler` (MEASURED by GET at e0419ca0 and `grep -n -F`) |
| L5 OneDrive slice 2 | built | PR 61 (+ id rule in PR 74) |
| L6 1.x scan calls | built round 1; **round 2 in b2245** | PR 81; X124 STATUS `WORKING: Step 4 (mutants running ...)` (MEASURED tail) |
| AZ-1 Bicep foundation | built (what-if only) | PR 65 |
| AZ-1X callback credential | built in the agent library; **not checked on the host route** | PR 76; Server `README.md:6` (above) |
| L8 card path | slice 1 built (accessories callback endpoint); **no host route, no sign-in actor wiring** | PR 80; README routes table lists 4 routes, none accessories (MEASURED: `grep -c -E '^\| \`(GET|POST) '` = 4) |
| SharePoint, Teams, Mailflow libraries | SharePoint s1 + r2, Teams s1 + s2, Mailflow s1 built; **Teams s3 in b2240, Mailflow s2 in b2239** | PRs 67, 68, 70, 72, 74; compares below |
| UP registration | rounds 1, 2 built (nothing sent) | PR 73, PR 79; off the WC path (B2154 B1 "not on the WC path", RELAYED) |
| **L-C76 panel test page** | **not built** | `src/Datasec.Suite.Panel/` = csproj, lock file, `AssemblyMarker.cs` "It holds no logic yet" (MEASURED, tree + GET) |
| **L4 panel pages** + app pages `Panel/Apps/<App>/**` | **not built** | same; the four `Panel.<App>.Tests` hold only `SkeletonTests.cs` (MEASURED tree) |
| **L7 onboarding v1** | **not built** | `src/Datasec.Suite.Onboarding/` = 3 skeleton files (MEASURED tree) |
| **Host routes for scan, print and app pages** (plan's L3b/L4/L6-run host side) | **not built** | README routes = 4 (above); `README.md:101` "The print sender is not wired" (MEASURED) |
| **AZ-4 server VM, disks, storage, backups** | **not built** (foundation only) | `deploy/azure/README.md:17` "Not in the template yet: the server VM, its disks and public IP, storage, data collection, backups, role assignments and any secret" (MEASURED) |
| AZ-2R, AZ-5, AZ-6, AZ-7, AZ-8, AZ-3R, AZ-CA | Azure/tenant/device: §5 | owed item 166 (RELAYED: foundation made, no server, no lab path to the Relay) |
| AZ-CX product connector + L0b scaffold | not built; after WC by plan r2 and C-102 ("azbridge for now") | C-102 (MEASURED read, CLARIFICATIONS lines 1498-1558) |
| L1d, L10 WC-0/WC-1, L-C76 run, L6/L4/L7/L8 device runs | device: §5 | plan r2 §3 |
| CI image publication (signed OCI) | not built: CI builds `datasec-suite-server:ci` and pushes nothing | `ci.yml:52`; `grep -i -c -E 'ghcr|docker push|packages: write'` = 0, control `docker build` = 1 (MEASURED) |

## 2. The three open lanes and their owned paths (the frame for disjointness)

| Lane | Ref | Owned paths | Instrument |
|---|---|---|---|
| **b2239** X122 Mailflow slice 2 (gate B2253 running) | `4ecaf232`, ahead 1, behind 0 of `e0419ca0` | 8 files: `src/Datasec.Suite.Mailflow/{MailComposeException,MailComposer,MailDraft}.cs` (A), `MailReader.cs`, `README.md` (M); `tests/Datasec.Suite.Mailflow.Tests/{ComposeFakes,ComposeTests}.cs` (A), `MailTests.cs` (M) | `gh api -X GET compare/main...b2239/x122-mailflow-slice2` 20:37:56 (MEASURED, `compares.txt`) |
| **b2240** X123 Teams slice 3 (gate B2254 running) | `c4fa94b4`, ahead 1, behind 0 | 7 files: `src/Datasec.Suite.Teams/{ChannelPost,TeamsMessages}.cs` (A), `README.md`, `TeamsBrowseException.cs` (M); `tests/Datasec.Suite.Teams.Tests/{TeamsMessageFake,TeamsMessageTests}.cs` (A), `TeamsTests.cs` (M) | same, MEASURED |
| **b2245** X124 L6 round 2 (building) | **not on origin**: `git ls-remote origin` prints rows for b2239, b2240 and main but none for b2245 (MEASURED; control: the b2239 row printed) | 2 files, both M: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs`; no add, delete or rename | its kit's OWNED PATHS, `Briefs/2026-11-29_B2245_SEAT-X124_...md:136-140` (RELAYED from the stamped kit, read by `sed -n`) |

None of the three touches a shared file (`Datasec.Suite.slnx`, `Directory.*.props`, `NuGet.config`, `global.json`, `.github/**`, `build/**`, `contracts/**`): the two compares list none, and the b2245 kit forbids them at its line 113 (MEASURED/RELAYED). The records chain (R350 to R354) writes the project's records files (`CLARIFICATIONS.md`, `BACKLOG.md`, `history.md`), outside the repository. No code lane below writes them.

## 3. Lanes that can start NOW, ranked (value toward WC-0/WC-1 before Christmas)

The disjointness instrument is `python3 -I -B fleet/state/s342/d2258/disjoint.py` over the main tree (850 blobs, `truncated false`) and `compares.txt`, at 20:43:50. It printed **`overlaps total: 0`** across 6 new lanes × 3 open lanes, plus the 15 new-lane pairs. Its controls fired: `src/Datasec.Suite.Adapters.Oxpd1/**` against b2245 gave **1** hit, and `src/Datasec.Suite.Mailflow/**` against b2239 gave **5** (MEASURED, `disjoint_out.txt`). No new lane's paths fall under a shared file.

| Rank | Lane | Owned paths (closed by property: these folders and files only; any other path, prove it or STOP) | Why this rank | Gate | Slot |
|---|---|---|---|---|---|
| **1** | **N1 sign-in wired on the 1.x route** | `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs` (+ at most one new file beside it), `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/**` | Every WC step starts with a sign-in, and none is possible today. It is on plan r2's longest chain (L1 → L1d → L3b → ...) | G1 (row 108) | heavy |
| **2** | **N2 server VM template and boot** | `deploy/azure/**`, `packaging/linux/**` | The WC is unreachable without the server in Azure (plan r2 BLUF 2). It has the longest outside lead: deploy, role assignments, Kam's CA ceremony, DNS, azbridge. It takes no slot | G1 (deploying) | none (no dotnet; AZ-1 precedent, RELAYED B2191 kit line 1) |
| **3** | **N3 panel pages** | `src/Datasec.Suite.Panel/**`, `tests/Datasec.Suite.Panel.Tests/**`, `tests/Datasec.Suite.Panel.OneDrive.Tests/**` | WC-0's browse, scan, print and sign-out happen on panel pages, and none exists | G1 (renders user-controlled names: an injection surface) | heavy (light: own test projects) |
| 4 | N4 onboarding v1 (library, against fakes) | `src/Datasec.Suite.Onboarding/**`, `tests/Datasec.Suite.Onboarding.Tests/**` | Plan L7. The lab's write verbs (rows 3, 4, agent register) already let a device run onboard by hand, so it is not the first gate for WC-0 (DERIVED) | G1 (device-write design) | heavy |
| 5 | N5 Entra round 2: owed 170 (fail closed on another subject at refresh) and 171's credential failure path | `src/Datasec.Suite.Identity.Entra/**`, `tests/Datasec.Suite.Identity.Entra.Tests/**` | Sign-in correctness before a real user signs in. 170 is a coordinator's design call (BACKLOG 170 "Why deferred"), not Kam's. **N1 must use Entra by its public API only**, or N5 waits for N1 | G1 | heavy |
| 6 | N6 hygiene: owed 161 (UP test seam can hang) and 163 (lab `oxpd1 echo` opens the credentials file twice) | `src/Datasec.Suite.Lab/Commands/Oxpd1/**`, `tests/Datasec.Suite.Lab.Tests/**`, `tests/Datasec.Suite.UniversalPrint.Tests/**` | 163 bites the device runs' runner, which feeds the guest credential through a pipe (BACKLOG 163, RELAYED). 161 is a test-host hang risk | G2 (row 109) | heavy |

**Ready by path, held for value or for Tuesday's call:**
- AZ-CX + L0b (the connector). Needs `Datasec.Suite.slnx` and `Directory.Packages.props` and a supervised Relay SDK fetch (plan r2 §3, Tuesday's call). It comes after WC, per C-102.
- CI image publication. Needs `.github/**`; the org rule says no `secrets.` (CLAUDE.md additions).
- The 1.x client's 256-character cut (gate B2243 I2). It changes `Oxpd1Client.cs` and every caller's ids, `Oxpd1Scan.cs` among them, so it waits for b2245 to land (X124 kit Q1, RELAYED).
- Owed 159 (Server). It shares N1's paths, so it folds into N1 or N7.

**Not startable now; next after N1 + N3:**
- **N7, the host's app routes.** Mount N3's pages. Add the scan receiver route with OneDrive upload of the scan, and print from OneDrive through `PrintJobSender` with the printer's certificate pin (`README.md:101`). Map the accessories route for L8 (PR 80's endpoint). It shares `src/Datasec.Suite.Server/**` with N1, so it runs after N1, never beside it (plan r2: L3a/L3b never side by side, RELAYED).
- **L8 slice 2** (sign-in actor wiring for a card tap). Needs N1's `Succeeded` answer and N7's route.

### Kit outline N1: sign-in wired on the OXPd 1.x route (rank 1)

**Owned paths:**
- `src/Datasec.Suite.Server/**` (`Server.csproj` gains ProjectReferences to `Identity.Entra` and `SignIn`, so the Server and Server.Tests `packages.lock.json` change inside the owned folders).
- `tests/Datasec.Suite.Server.Tests/**`.
- In `Adapters.Oxpd1.Agents`: `Oxpd1AuthenticationAgent.cs`, plus at most one new user-info file, and its tests.
- No other project, no slnx line and no package line (DERIVED: no new package is needed; Entra's token code uses `HttpClient`, PR 62's title).

**The gap, MEASURED by GET at e0419ca0:**
- HP's `authenticationagent.xsd` lists `Succeeded` for both result codes (lines 100 and 132), carrying `authenticatedUserInfo` (line 16).
- The landed answers make only Continued, Canceled and Failed for pre-prompt (`Oxpd1AuthenticationAgent.cs:155`, `:158`, `:163`) and only Canceled and Failed for post-prompt (`:183`, `:187`).
- The landed agent writer registers `enablePrePromptCheck` false, with a `userPromptTarget` URI (`Oxpd1Writer.cs:896-899`). So for a panel sign-in the device opens the server's prompt page and then asks `GetPostPromptResult` (DERIVED).

**Cells (sketch):**
- (a) a post-prompt `Succeeded` written to HP's committed schema with the user's name and e-mail, checked against the xsd in a contract test;
- (b) the prompt-page route sends the panel to Entra's authorize address with PKCE, state and nonce, through PR 62's `SignInStart`;
- (c) the Entra callback route redeems a code once; it refuses a replayed code and a state mismatch, and no token appears in a log or a page;
- (d) a post-prompt for a context whose sign-in completed answers `Succeeded`; an unfinished one answers `Failed` inside the 4 s bound (`AgentHandlers.cs` `HandlerBound`);
- (e) a sign-out notification ends the session and the broker forgets its tokens;
- (f) the route checks PR 76's device callback credential and answers 401 before it reads the body;
- (g) `TokenBroker` is bound to `EntraTokenRefresher` instead of the refresher that throws;
- (h) owed 171's host guarantees as cells: no default Authorization header and no redirect on the token client, the sign-in start route limited per caller, the pending bound sized and stated.

**Rounds and gate:** round 1 plus one fix round ("NO GO n of 2"). G1 on Opus (row 108; build row C3, line 93; OXPd `CLAUDE.md:7` says Opus for every agent).

**Blockers:**
- **How the device links the prompt page to its `authenticationContextId`.** `userPromptTarget` is a `common:BrowserTargetCommon` (`authentication.xsd:95`). Whether the device adds the context id or the server context id to the page's address is UNMEASURED. The kit's drafter must read HP's pinned 1.8.4.1 documentation in the NAS library copy and cite it, or STOP (Q1).
- The 1.x route's caller check depends on how a device sends the credential. Server `README.md:157` says that is UNMEASURED; the cells use the landed endpoint's contract.

### Kit outline N2: the server VM template and boot (rank 2)

**Owned paths:**
- `deploy/azure/**`: `main.bicep` grows, or gains a `server.bicep` module beside it, plus its README.
- `packaging/linux/**`: a compose file for the server and PostgreSQL containers beside the landed `Dockerfile`, and the boot script (cloud-init).
- No dotnet job and no lock, as the AZ-1 lanes ran (RELAYED: B2191 kit line 1, "runs NO dotnet job and takes NO lock").

**What it declares (from plan r2 §1 and B2169, RELAYED):**
- An Ubuntu B2s VM in the server subnet with **no public IP**: the panel reaches `printsuite.mock.datasec-rd.com` through the connector's LAN address.
- A managed identity that reads its secrets from `oxpd2-mock-kv` at boot into the local store (no Key Vault provider, K-4).
- The **outbound-deny rule that `deploy/azure/README.md:46` says is "owed to the server lane"**, with named allows: the private-endpoint subnet on 443 and 9400-9599, plus what Entra and Graph need (Q2).
- azbridge installed on the VM (AZ-3R's VM half) and the backup storage account.

**Cells (properties, as B2191 had):**
- (P1) `bicep build` warning-free with the pinned CLI;
- (P2) what-if against `oxpd2-dev-rg`: every existing resource `NoChange`/NOISE, every new one `Create` and on a closed list;
- (P3) a planted difference per new resource is seen by what-if;
- (P4) the NSG's outbound deny is the last rule;
- (P5) the monthly cost from the retail price list, added to the foundation's A$11.80, stays inside A$120 (RELAYED, owed 166).

**Nothing is deployed by this lane.** The deploy is a separate Azure seat under the grant (§5). Round 1 plus one fix round. G1 (row 108, "anything deploying").

**Blockers:**
- **Image delivery.** CI pushes no image (`ci.yml:52`, MEASURED), and a registry is a new paid resource near the cap (Q3).
- **Whether azbridge can bind beyond loopback on the VM is UNMEASURED** (plan r2 §5, RELAYED).
- **How the lab reaches a Relay whose public access is Disabled is NOT settled** (C-102, owed 166).

### Kit outline N3: the panel pages (rank 3)

**Owned paths:**
- `src/Datasec.Suite.Panel/**`: page renderers as pure functions over the lane's own view models, so no ProjectReference is needed (DERIVED; a reference to OneDrive's `DriveEntry` would change the Panel and test lock files, also inside the owned folders).
- `tests/Datasec.Suite.Panel.Tests/**` and `tests/Datasec.Suite.Panel.OneDrive.Tests/**`.

**Pages:** the app launcher, OneDrive browse (folders, an opaque next-page cursor), scan to a chosen folder, print a chosen PDF (PDF only: DOCX needs WP0.9, B2154 RELAYED), sign-out, and an error page. The OneDrive pages go under `Panel/Apps/OneDrive/**` (B2156:165, RELAYED).

**Cells:**
- (a) ES5 only: a scanner cell refuses `let`, `const`, arrow functions, `class` and template literals in emitted script;
- (b) every page within the weight budget, printed (plan: 2 to 3 MB, RELAYED B2154 M3);
- (c) every dynamic value HTML-encoded: a planted file name `<img src=x onerror=...>` renders inert, with a control that the raw string fires;
- (d) no `window.open`, no inline event handler, a CSP value stated per page, no origin but the server's;
- (e) no token, id token or secret in any page.

**Strings:** text comes from the lane's own resource table. **No Workpath string is copied** (WP3.12 is open, OXPd CLAUDE.md additions, MEASURED).

**The host does not serve these pages yet** (N7). Round 1 plus one fix round. G1 (security surface).

**Blockers:**
- Whether Microsoft's sign-in page and these pages render on the M577's WebKit is UNMEASURED until the C-76 device test. ES5 is the conservative baseline.
- The QR device-code fallback (K14) is not built (C-106) and has not been put to Kam (plan r2 §5).

## 4. Slots now

- `<project>/.tools/heavy-slots` reads `2` (MEASURED `cat`).
- `wave1-heavy.lock.d` is held by `B2253_gate`, running `dotnet build tests/Datasec.Suite.Mailflow.Tests...` (slot 1, 20:43:31; MEASURED `owner.txt`).
- X124 is in its mutant step (MEASURED), so both slots are contended.
- **Recommended order (DERIVED):**
  1. **N2 now.** It takes no slot.
  2. **N1 next**, on the first free slot.
  3. **N3** when b2245 or a gate releases a slot.
  4. N4 to N6 only into idle slots.

## 5. Items that need a device, the M577, the tenant or Azure (with the grant line that covers them)

Grants: `0_Brain/tasks/EXPIRING-GRANTS.md`, 13 lines naming OXPd (MEASURED `grep -i -c`), of which these apply.

| Item | Needs | Grant (EXPIRING-GRANTS.md line) |
|---|---|---|
| Deploy N2's template: server VM, disks, storage, backups (AZ-4, AZ-6) in `oxpd2-dev-rg` | Azure write | **line 10** (mock environment, up to A$120 a month always on) and **line 20** (create in `oxpd2-dev-rg` by the agent login) |
| Role assignments: VM identity → Key Vault Secrets User; Relay Listener/Sender; Monitoring Metrics Publisher | Owner-level, outside the agent login | **line 10** ("the non-CA role assignments ... under Kam's datasec-rd sign-in", each listed on the board) |
| AZ-CA ceremony: Certificates Officer window, root passphrase | Kam's hands | **line 10 NOT granted** ("the CA part ... his hands") |
| AZ-5 `printsuite` record in the public zone `mock.datasec-rd.com`, server certificate signed by the issuing key | Azure write (zone inside the group); registrar delegation is Kam's (tap 'Done' recorded in owed 166; delegation itself UNMEASURED) | **line 10** (zone); the issuing key needs the CA part (not granted) |
| AZ-3R azbridge on the lab Mac and the VM; how the lab reaches a Relay with public access Disabled | Azure + lab | **line 10** (azbridge stand-in); the private-access path is NOT settled (C-102) |
| AZ-7 redirect URI and certificate credential on the test app registration; N1's live sign-in | tenant write | **no grant read** naming it (plan r2 C10 says the registration was done by agent, RELAYED) |
| TOTP registration for the test user | tenant, browser | **no grant read** naming it (C-100 tap a, "Agents do it via our own admin app", MEASURED read) |
| Licence assignment for the test user | tenant | **line 11** (Kam buys; an agent assigns) |
| L1d: register the sign-in agent at `printsuite.<domain>`; panel sign-in | M577 | **line 12** (the M577 is ours for the project) and **line 19** (set up the printer) |
| L-C76 Microsoft page on the panel; N3's screens; L6 scan run; L7 writes (CA, agent, button); L8 card taps; L10 WC-0/WC-1 | M577 (+ reader by 7 Dec, K3 RELAYED) | **line 12**; firmware change or reset: one board line first (line 12's own note) |
| AZ-8 M577 ↔ Azure server through the connector, TLS with the mock root | M577 + Azure | **lines 12 and 10** |
| The pace and priority | all lanes | **line 13** (OXPd first, as many agents as possible, through Fri 2026-12-18) |

## 6. Questions for Tuesday (each with a default)

- **Q1 (STOP-CLASS for N1's kit): how the prompt page learns its context.** Default: the N1 drafter reads HP's pinned 1.8.4.1 documentation in the NAS copy for `BrowserTargetCommon` and the prompt-page parameters, and cites the file. If HP passes nothing, the kit STOPs for Tuesday's design call before any cell is fixed. A guess is not a default.
- **Q2: N2's outbound allow-list for Entra and Graph.** Default: service tag `AzureActiveDirectory` plus a stated Graph allow, with the list closed and printed. If no tag covers Graph, the rule allows 443 to Internet, written as a deviation line. UNMEASURED which tags cover `graph.microsoft.com`.
- **Q3 (STOP-CLASS, money): image delivery to the VM.** Default: no new paid resource. The gated commit's image is built by `docker build` on the lab Mac and sent as a `docker save` tarball through the backup storage account, which the VM reads by managed identity. A container registry only by a card. The plan already reaches A$116.28 of A$120 (RELAYED owed 166), and the registry's price is UNMEASURED.
- **Q4: N2's what-if.** It is an Azure read under the agent login, as AZ-1 did; it is not a write. Default: yes. If Tuesday reads the commission's fence as no Azure contact at all, cut the gate to `bicep build` only and move what-if to the deploy seat.
- **Q5: N3's gate tier.** Default G1, because it renders user-controlled names. G2 only if Tuesday rules the encoding cells mechanical.
- **Q6: owed 170 (N5).** Default: fail closed. The refresher returns a grant naming the other subject, so the broker ends the session. This is the coordinator's call (BACKLOG 170), not Kam's.
- **Q7: N1 vs N5 on Entra.** Default: N1 uses `Identity.Entra` by its public API only. Any Entra change N1 finds it needs is a STOP, not an edit.

## 7. UNMEASURED and disclosures

- b2245's owned paths come from its stamped kit, not a compare, because the branch is not on origin. Its head may change in round 2's push. Re-measure by `compare` once it is pushed.
- Every rank is DERIVED. No size or day was estimated; plan r2's dates are not re-cut here.
- Device behaviour (prompt-page parameters, panel WebKit, credential framing) is UNMEASURED, as marked.
- Not read whole:
  - `02_architecture.md`, `03_plan-of-attack-and-build.md`, B2156, B2165 and B2169;
  - `BACKLOG.md` beyond items 166 to 171 and the numbered-line census (171 numbered lines, MEASURED `grep -c`);
  - `history.md` beyond its headings;
  - the X122 and X123 kits (their owned paths were taken from the compares).
- Read whole:
  - the commission;
  - `DRAFTER_RULES.md`;
  - plan r2 (146 lines);
  - OXPd `CLAUDE.md` (89 lines);
  - CLARIFICATIONS C-100 to C-106 (lines 1426-1590).
- No Jira read, no card read, no board count (no board number is cited). No HTTP to any hosted host. The heavy lock's `owner.txt` and `heavy-slots` were read with `cat`, nothing else under `.tools/`.

READ-WHOLE-BY-TUESDAY: s342 at 2026-11-29 20:47:29 +1100 (Read tool, lines 1-222). Defaults TAKEN as Tuesday's: Q1 STOP-class kept in N1's kit; Q2 default; Q3 default (no new paid resource; a registry only by a card); Q4 yes (what-if is a read under the agent login); Q5 G1; Q6 fail closed (Tuesday's design call); Q7 default. Commissioned: kits for N1, N2, N3 (B2259-B2261).
