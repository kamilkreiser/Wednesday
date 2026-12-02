STARTABLE: YES (once Tuesday places `heavy.py` in `<src>` (S8) and fills S2 with main's windows job numbers; BASE `a0b323bf` has no open pull request, and no lane has touched THE OWNED PATHS. Launch L11 round 2 only after this lane lands: both edit `PanelRoutes.cs`)

# B2523 lane A (seat X211): OA2 Server round 2 drafter report

Drafter: read-only, Opus, for Tuesday s367. First `date` was `Thu  3 Dec 2026 09:29:03 AEDT`. The kit was written by 09:40; the sidecar, the fixes and the checks were done by 09:43:31.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2523A_SEAT-X211_oxpd2-oa2-server-round2.md` (+ `.measured`). `stamp_check.py` prints `207 claims, 207 measured, 0 not measured`. The kit has 9 unfilled slots: S1 to S8 and the last line (`grep -c -F '____'` -> 9).

Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s367/d2523A/`:
- `base/`: the `a0b323bf` tarball, 1026 files.
- `hosted/`: main's `linux` and `rules` job logs.
- `seat-tools/`: 5 tools. Tuesday places `heavy.py`.
- `card-graph-scopes.txt`: one `decision_queue.sh show`.
- `tools/fill_sidecar.py`: the sidecar measurer.
- `sidecar-init.bak`.

## BLUF
- **Main is `a0b323bf`** (the squash of PR 147). No pull request is open. X207's Mailflow branch `712deb8d` touches only Mailflow paths.
- **Five items, nine files, one G1 gate. This is round 2 of 2, with NO GO 0 of 2 so far.** The kit adds 18 cases (`Total: 399 -> 417` for the Server executable) and 13 mutants. The hosted run is predicted at `--total 4404 --rules 1027` (4386 + 18, 1026 + 1) and unit/floor 146.
- **M1:** refuse the build when BOTH `PORT` and `TOKEN` are set. The refusal names the key `TOKEN` and never a value. This is the same shape as round 1's forwarded-key rule. Cell F04 has 4 rows.
- **I2:** add two `AddFilter(..., None)` lines for `Kestrel.Http2` and `Kestrel.Http3`. Cell F05 is a census of `LoggerFilterOptions` covering all 5 host rules, 3 of which already pass at BASE (that is the control).
- **M2:** `app.UseExceptionHandler(...)` before the guard, writing a bodiless 500, so the guard's earlier `OnStarting` still sets no-store. Cell NS03 makes the sign-out ender throw. It asserts `NoStore` but does not pin the exact value, because the handler adds its own `no-cache,no-store` (a string present in the dll; which value wins is GENERAL KNOWLEDGE). Kestrel's pre-pipeline answers are named in the README's Limits.
- **Scope change:** `ExtraScopes = [GraphDefaultScopeOf(options)]`, which uses the Graph origin of the configured cloud plus `/.default`.
  - Commercial gives exactly the approved `https://graph.microsoft.com/.default`.
  - GccHigh, DoD and Custom get their own resource (Q-A6).
  - No change in `Identity.Entra` is needed: `EntraOptions.Scope` already joins the base scopes and the extras.
  - The README gets a new `## Permissions to grant` section with 13 rows.
- **"Switches itself off", smallest form:** today the host cannot read the granted scopes. The token answer's `scope` field is not parsed, there is no `scp` anywhere in `src/`, and OneDrive is the only app served. So a Graph `403` on the OneDrive ROOT listing turns OneDrive off for that panel session:
  - the browse answers `403` NotAllowed (today it answers `503`);
  - the launcher shows the landed "not available" tile;
  - the next browse makes no Graph call;
  - a folder's `403` answers NotAllowed but keeps the app on.
  The switch is keyed by `PanelApp`, so the routes L11 round 2 adds can reuse it. Reading the real granted scopes is Q-A5 and needs three other modules.

## Facts re-measured (instrument; control)
- **GitHub GETs** (OXPd `GH_CONFIG_DIR`):
  - main is `a0b323bf` at 09:29.
  - pulls 138 to 147 are all closed. 143 to 147 merged between 21:25 and 22:26 UTC on 12-02.
  - open pulls: 0.
  - `matching-refs/heads/b25`: 8 refs. `b2523`: 0.
  - `compare a0b323bf...712deb8d`: ahead 1, behind 2, 7 files, all Mailflow.
- **Main's push run `46985073746`** (in progress at 09:32):
  - `linux` success: `total: 4386` x2, `skipped: 4`, `failed: 0`, `GUARD: clean (40 files)`, `(38 files; edition oxpd1)`.
  - `rules` success: `Ran 146 tests`, `UNIT-TEST FLOOR: ran 146, floor 146`, `RULES: clean (1026 files)`.
  - `windows` was still in progress, so those numbers are for **S2**. CodeQL csharp was also still in progress.
- **BASE census** (indented patterns; column 1 reads 0): `[Fact` 86, `[Theory` 63, `[InlineData(` 294, `[MemberData` 1, which gives 399 cases. X209's saved `s5-server.log` printed `Total: 399` on the same Server tests (PRs 144 to 147 touch no Server test). Label `G` is unused.
- **The pointers** were all printed by `grep -n`/`awk NR` at BASE and recorded in the sidecar:
  - `LibraryWiring.cs:154` is the scope line, and `:123` is `EntraOptionsOf`.
  - `PanelRoutes.cs:119/126/134` are AppsAsync and its OneDrive tile; `:149/192` are BrowseAsync and its catch; `:538` is the ender call.
  - `PanelSessions.cs:151` is `PanelSession`.
  - `ServerHost.cs:38/66/98-101/103/150`.
  - `GraphOptions.cs:76-77` are the GccHigh/DoD presets.
  - `EntraOptions.cs:15/83/103`.
  - `GraphClient.cs:491`: only 401 is refreshed.
  - `T/PanelCellTests.cs:623-637` is P20, the only reader of the scopes (`"scope"` 1 line in `T/`).
  - `T/PanelFakes.cs:87/138/460-461/509/617`.
  - `SignInFakes.cs:42`.
- **Framework strings** (UTF-16 in the drive-local 10.0.15; control `zzqxnonexist` 0):
  - Kestrel.Core: `...Kestrel.Http2` 5, `...Http3` 1, `...BadRequests` 1.
  - Diagnostics: `ExceptionHandlerMiddleware` 1, `no-cache,no-store` 1.
  - IISIntegration: `UseIISIntegration` 1, `MS-ASPNETCORE-TOKEN` 2.
- **Deployment:** `deploy/azure/main.bicep:492` is `Microsoft.Compute/virtualMachines`. There is no `web.config` within 4 levels (`find`). So no supported deployment uses IIS.
- **Seat tools:** the 5 sha256 values equal kit X209's list. dotnet is `10.0.404`. heavy-slots reads `2\n`. `.tools` holds 0 `x211|b2523` names (control: 9 `x20` names). 0 live OXPd2 panes. Load at 09:36 was `2.27 3.43 7.65`.
- **Model:** OXPd `CLAUDE.md:7`; `models_latest.json:17` `claude-opus-5-5`; routing rows C2 `:92` and G1 `:108`.
- **The ruling card** (`decision_queue.sh show datasec-oxpd-graph-scopes-sharepoint-teams-mail-1202`, read into scratch, id count 1): `ruling: choice='a' ruled_ts=2026-12-03T08:29:32`. The card's text does not show the note the commission mentions. The kit cites "the product owner's 2026-12-03 ruling" and the 09:12:33 message as RELAYED through the commission.

## D-decisions (Tuesday's defaults in the kit)
- **D1 M1:** `IisPortKey`/`IisPairingTokenKey`; refuse when both are set, naming `TOKEN`.
- **D2 I2:** Http2 and Http3 set to `None`.
- **D3 M2:** `UseExceptionHandler` with a bodiless 500 handler, placed before the guard.
- **D4 scope:** `GraphDefaultScopeOf(options)` taken from the cloud's Graph base, computed after the authority step.
- **D5 switch-off:** `PanelSession.IsOff/SwitchOff`; a root `403` switches off and a folder `403` gives NotAllowed only; launcher and browse only.
- **D6 README:** the no-store bullet reworded; the launcher and browse lines; a Settings row for `PORT`/`TOKEN`; the scope paragraph; the new 13-row permissions section; Limits.
- **D7:** P20 renamed (`..._the_graph_default_scope`), with its 3 scope assertions moved to `.default`.
- **Cells:** F04 (4), F05 (5), NS03, G01 (5), G02, G03 (2). Each one uses product members new this round only by reflection, so the red proof compiles against BASE.
- **Mutants:** the 13 mutants are written in a non-constant form (X209's `&& X.Length == 0`, read from its saved json), so CS0162 should not fire under TreatWarningsAsErrors.

## Q-questions for Tuesday (default first)
- **Q-A1:** is owed 262 (the scan stub device) in this round? **Default: no.** The commission's lane A does not list it; it goes to records as a future lane. Note that round 1's Q-B1 had called it "round 2".
- **Q-A2:** M1. **Default: refuse when BOTH `PORT` and `TOKEN` are set.** Alternatives: refuse on `TOKEN` alone, or name it in the README only.
- **Q-A3:** M2's 500. **Default: use the framework's exception handler before the guard.** Alternative: README only.
- **Q-A4:** how far does the switch-off reach? **Default: the launcher and browse only.** Alternative: also the scan and print GET/POST routes (4 more edits and rows in the file L11 shares).
- **Q-A5:** read the granted scopes (the token answer's `scope`)? **Default: no.** That would need Entra, Sessions and `SessionGraphTokens` changes; make it a separate later lane.
- **Q-A6:** which resource does the scope name? **Default: the configured cloud's Graph origin** (Commercial is exactly the approved literal). Alternative: the literal `https://graph.microsoft.com/.default` for every cloud, which is wrong for GCC High and DoD (GENERAL KNOWLEDGE).
- **Q-A7:** I2. **Default: hold Http2/Http3 at `None` with census cell F05.** Alternative: name it in Limits only.
- **Q5:** Opus, one G1 gate, round 2 of 2.
- **Q6:** names `X211`, `b2523a-x211`, branch `b2523a/x211-oa2-server-round2`, pane `Datasec/OXPd2-X211`. READY by Step 0 + 300; push by Step 0 + 270.
- **For the stamp:**
  - S2 must carry main's windows numbers (total, skipped 21?, guards 41/39) and CodeQL's result on `a0b323bf`. If X207 lands first, the total and rules move.
  - FOR TUESDAY: launch L11 round 2 only after this lane lands.

## Chain inputs (each produced earlier or at BASE)
- **Step 0:** the kit and the stamp.
- **Step 1:** `<src>`, `heavy.py` (S8), the origin, S2's numbers.
- **Step 2:** the clone at BASE (Step 1).
- **Step 3:** THE DECISIONS and Step 2's reading.
- **Step 4:** the restored and built BASE (1), the files (3), the four BASE blobs from `git show`, and `keep-compile` (1).
- **Step 5:** the compiled tree (4), the json (3), and `keep`, made empty in 5.
- **Step 6:** the green tree (5).
- **Step 7:** the staged tree (6), `words.py` (1), and the message file, written before 7.
- **Step 8:** the commit (7), `origin/main`, `hosted3.py` (1), S2.
- No step needs a file that a later step makes.

## UNMEASURED / NEVER RUN
- **Nothing was compiled or run by the drafter.** That covers every cell, every mutant and every red-proof prediction.
- **Framework behaviour is GENERAL KNOWLEDGE.** That includes:
  - that the IIS integration reads `PORT`/`TOKEN` from configuration and needs both;
  - that `UseExceptionHandler` keeps the guard's earlier `OnStarting` (NS03 asserts only `NoStore`);
  - that `.default` combines with `openid profile offline_access`;
  - that Graph answers a missing delegated permission with `403`;
  - that `GetLeftPart(UriPartial.Authority)` drops the path.
  The red proof is the first measurement of each.
- **A possible risk, flagged in Step 2:** D4 makes the Entra wiring refuse a Custom cloud that has no base address. The drafter found no cell resolving `EntraOptions` on such a rig: `Graph:Cloud` appears on 3 lines in `T/`, two with a base address, and the third is W09's Graph-client-only row. The seat re-checks this.
- **A possible risk on the log side:** an extra Error log line from the exception handler in NS03 might trip a rig-level log assertion. UNMEASURED.
- The Step 7 checks are NEVER RUN on a staged tree.
- `heavy.py`, `hosted3.py`, `clone.py`, `run_step.py` and `mutants_c3.py` were NEVER RUN by me.
- 68 sidecar lines record a literal as "absent at BASE" (`grep -c -i -F 'NOT a BASE literal'`; 29 more are `awk NR` pointer lines). Each one is a NEW name, a command or a kit fragment the seat writes or runs, measured with a count of 0 against a control that fired. Every `file:line` pointer has its own `awk NR` line.

## Outside-the-fences disclosure
**What I read beyond the named sources:**
- kit X209 whole, plus its ANSWER-1/2 and ADDENDUM-1/2/3;
- gates B2514 (whole), B2515 F1-F4, B2518 I-3/I-4 and B2519's tail;
- the B2520, B2521 and B2522 commission heads (for the partition);
- X209's saved lane logs (READ ONLY): the `s5-mutants.out` MUTANTS line, the `s5-server.log` Total, and `gate/mutants_x209.json` (for the mutant form);
- the `decision_queue.sh` header and one `show` of the exact card id;
- the `kam_msgs.sh` header. I did NOT run it: it reads a hosted board, which fence 4 forbids.

**What hooks refused** (nothing was written by either):
- an `echo ====` separator (zsh `=` expansion);
- an unscoped `grep -r` over `fleet/state`, which I re-ran with `--include`.

**What I did not do:**
- I wrote nothing outside the kit, its sidecar, this report and `fleet/state/s367/d2523A/`.
- I made no clone with a key, ran no build, made no push, and made no Jira, mail, tenant or device call.
- I made GitHub GETs only.
- I did not copy `heavy.py`.
