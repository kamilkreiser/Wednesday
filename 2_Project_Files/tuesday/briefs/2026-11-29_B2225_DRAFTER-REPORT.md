STARTABLE: YES (at Tuesday's stamp, on BASE = main as read then; nothing unlanded is needed. Launch only while no lane that writes `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**` or `HostRig.cs` is live: none is at drafting.)

# B2225 DRAFTER REPORT: seat X113, lane L3b slice 1, the host route of the OXPd 1.x authentication agent

Drafter: read-only, Opus, for Tuesday s339, commission `2026-11-29_B2225-B2228_OXPD-WAVE4-KITS_COMMISSION.md` section 1. First `date`: Sun 29 Nov 2026 11:50:28 AEDT; this report written after 12:21:06 AEDT (`date`). Kit: `tuesday/briefs/2026-11-29_B2225_SEAT-X113_oxpd2-l3b-agent-route-slice1.md` (sha256 `87e6274a...` at 12:21:06, 280 lines, 119585 bytes, ASCII only), sidecar `.measured` (210 claims, 210 measured; `stamp_check.py <kit>` exit 0). Scratch: `fleet/state/s339/d2225/` (seat tools in `seat-tools/`, the simulated trees `sim` and `simbase`, every output in `gen/`, the scripts in `scripts/`).

## BLUF
1. **The smallest L3b slice that lands on its own is the OXPd 1.x agent route, not the Entra wiring.** It is on the working copy's critical path (L1d on Mon 7 Dec needs the route on the host), discharges every owed L3b line of gates B2207 and B2221 in full, and needs one project reference (the Agents project has no reference and no package, so each Server lock file gains exactly one project entry). The Entra wiring needs settings, a secret, a second HTTP client and a flipped L3a cell (W10): slice 2.
2. **What it builds** (10 paths, 4 A / 6 M, all in the two Server folders): `POST /oxpd1/agents/authentication`, HTTPS only (403 first, the OXPd 2 form); the landed `Oxpd1AuthenticationAgentEndpoint.AnswerAsync` gets the body stream, content type and `RequestAborted`; its reply written as made. `BoundedAgentHandler` bounds the host's handler at 4 s (`Oxpd1AgentHostOptions.HandlerBound`), cancels its token on the time-out and rethrows, which the endpoint's round-2 filter answers as a Receiver fault. `NotWiredAgentHandler`: prompt calls throw (Receiver faults, nothing signs anyone in), sign-out and its repeat done. R7: two catches in the route (aborted: nothing written; else 400 empty; no text, no log).
3. **One landed cell flips on purpose:** H12 pins the server's project references; its expected list gains `Datasec.Suite.Adapters.Oxpd1.Agents` first (ordinal sort). Written by program (`checks_l3b.py --write-frozen`), as are the project-file line and ServerHost.cs's eight lines.
4. **Cells A01 to A10, 18 cases** (6 Facts + 4 Theories of 3+3+4+2 rows) over a NEW `AgentRig` (the host on 127.0.0.1:0, reusing `CompositionRig`, `HostRig.BoundedAsync`, `MemorySecretStore`, `LogCapture` unchanged) plus two cells that drive the route alone over a `DefaultHttpContext` with a throwing body. **12 mutants**, each NEW text written in full, none mixing `&&`/`||`.
5. **PREDICTED:** Server executable 43 -> 61; solution 2855 -> 2873; rules 818 -> 822; release guards 28/29 -> 30/31 (the agent `.dll` and `.pdb` join the publish; the L3a precedent 14 -> 28 shows `.pdb` files are published). The seat measures the publish difference against a BASE publish at Step 1 and uses its own Step 5 counts for the hosted run.

## Facts re-measured (instrument, control)
- Origin (`gh api -X GET`, 11:51:04 and 12:08:57 and 12:19:02 AEDT): main `d483f570ae8b0c9dd7cdad4496c054d41e835e1d`, tree `d8abba33...`, parent `ba673425`, PR 72; open PRs 0; `matching-refs/heads/b2225` 0; private true, push true; `contents/src/Datasec.Suite.Server` 7 entries (no `Oxpd1`), control Agents folder 4.
- Main's push run: my own `hosted3.py` over d483f570 `--total 2855 --rules 818 --guard-linux 28 --guard-windows 29` -> `HOSTED ...: PASS`; control `--total 2856` -> `FAIL 4` rc 1. Tuesday's `fleet/state/s339/maind483/hosted.out` last line also PASS (read). Server.Tests executable 9.4 s linux, 13.1 s windows (job logs).
- Tarball of d483f570 into `<d>/src_d483` (818 files); a scratch repo of it reproduced tree `d8abba33` exactly.
- `checks_l3b.py`: BASE index `CHECKS: 4 of 12 PASS`, every control FIRED; simulated staged tree `12 of 12 PASS`. `repo_rules.py` (no source documents) `RULES: clean (822 files)` with the R5 NOT RUN note. `words.py --control` 13 of 13; `WORDS: clean (2 files)` over the added lines and the commit message. `gitleaks dir` over the 10 staged blobs plus message, checks, rows and mutants tool: no leaks; planted control rc 1. `mutants_c3.py --list`: `LIST: 12 mutants, 1 suites, 10 cells`; a bad row under the Agents folder: `LIST REFUSED: rows mBad` rc 1; apply/undo of all 12 over the simulated tree: 12 `equal True`, the tree's diff empty after.
- Panes (12:08:57): only `tuesday`; slot 1 held by `B2224_gate` (Tuesday's X109 gate), slot 2 free; heavy-slots `2\n` sha `53c234e5...`; `<lane>` absent; X113 in no SEAT kit or STATUS of 11-28/11-29 (underscore-aware, control fired); load 3.76; 825 GiB free. STATUS last lines read: X105 READY dc571667, X108 READY efc2646d, X109 READY 7b75c4b6.

## D-decisions (Tuesday's as coordinator; each a Q)
D1 slice = route only; D2 the next slices named (Entra wiring; then the sign-in routes, the stateful handler, AZ-1X's credential; registry separately); D3 one path, no path value, HTTPS only; D4 reply written whole; D5 R7 in the route; D6 4 s bound with explicit cancel (no `CancelAfter`: a timer racing the `using` would have made A06 flaky, found while drafting); D7 not-wired handler throws; D8 H12 flips; D9 new cells only, no local CodeQL.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS, in words): the slice.** Default **a**: the agent route only. Alt b: Entra wiring first; c: both.
- **Q2 (in words): the route form.** Default **a**: `POST /oxpd1/agents/authentication`, HTTPS only, no path value (the device named by `serverContextId`, 02:831). Alt b: per-device path with a serial rule.
- **Q3: the bound.** Default 4 s, a registered option, no configuration. Alt: 3 s, 5 s, a `Suite:` setting.
- **Q4: the not-wired handler.** Default: prompt calls throw (Receiver faults; the OXPd 2 sink precedent). Alt: `Failed()` or `Canceled()` (M577 behaviour of each UNMEASURED).
- **Q5: R7's answer.** Default: aborted -> nothing; else 400 empty. Alt: 500; or a SOAP Sender fault (needs the Agents project's internal writer: STOP class for L1/AZ-1X).
- **Q6: H12 flips** (no alternative maps the route without the reference).
- **Q7: gate/level/windows.** Default one G1 gate, Opus, READY Step 0 + 300, push by + 270, pane `Datasec/OXPd2-X113`. Alt: G2.
- **Q8 names** (`.tools/b2225-x113`, `b2225/x113-l3b-agent-route`, `2026-11-29_B2225_X113_*`). **Q9 runner** (the counting runner B2172, heavy-slots 2). **Q10 BASE** = S2 exactly; the rebase rule carries moves (an Agents `.cs` change from X114 is allowed with Steps 4-6 re-run; an Agents project/lock change or any Server-path change is a STOP).

## Chain inputs (each from an earlier step or BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp slots, heavy-slots | stamp; seat X111 (present) |
| 1 | `<src>` 13 files, `<repo>` local values, origin, BASE run, FACTS 3 files | scratch (exists); `<repo>`; GitHub; BASE |
| 2 | BASE files, 02/03, authentication.xsd | Step 1 clone; design folder |
| 3 | `--write-frozen` (BASE blobs), THE CODE, prototype, restored clone | Step 1 `<lane>/gate`; kit |
| 4 | pinned tree, C6, mutants tool, rows (written here before run) | Step 3; kit; Step 1 |
| 5 | green tree, BASE publish listing | Step 4; Step 1 |
| 6 | staged tree, checks, words, message | Step 5; Step 1 |
| 7 | commit, origin/main, run_step, hosted3, Step 5 guard counts | 7a; fetch; Step 1; Step 5 |

## UNMEASURED / NEVER RUN
- No compile of the prototype; no test; no mutant run; `checks_l3b.py` never ran over real code or NuGet's lock files (the simulated lock files are mine).
- .NET/ASP.NET Core behaviours the cells assume (each a STOP class if wrong, named in THE CONTROLS): GET on a POST-only route -> 405; the route table through `((IEndpointRouteBuilder)app).DataSources`; the minimal API binding the endpoint parameter from services (the landed `CallbackEndpoint` precedent); `DefaultHttpContext` default 200 and null content type; `Task.WaitAsync(TimeSpan, ct)` -> `TimeoutException`; `StringContent` header form `application/soap+xml; charset=utf-8`; the compiler accepting `catch (InvalidCastException)` after a filtered `catch (Exception)` (mBodyEscapes; CS0160 is for an unfiltered earlier catch).
- The +2 guard files (DERIVED from the L3a precedent). The device's real framing, statuses and time-out handling.

## Notes for Tuesday (may name cards)
- Owed lines DISCHARGED on landing: B2207 FOR-RECORDS L3b lines; B2221 FOR-RECORDS "To L3b" incl. R7. For R348's records pass.
- Owed to slice 2 (not here): B2194 FOR-RECORDS items 1-3 (Entra client no redirect/no default Authorization, start-route auth and rate limit with MaxPending sized, certificate undisposed) and its open F1-F3; B2196 FOR-RECORDS L3b items (refresher, MyDriveFiles download client, F1, F2, F4, F5); L3a's registry custody (B2188 D1).
- Coupling with sibling X114 (AZ-1X, Agents project): disjoint folders, but L3b references Agents. The kit's rebase rule lets an Agents `.cs` change through (re-run from Step 4; a compile break is a STOP) and stops on an Agents csproj/lock change. If X114's kit puts its credential check into the endpoint's signature, L3b's route needs a follow-up: say which lands first.
- Subject line of the commit is 257 characters (X109's was 241); shorten in `commit-message.txt` before the stamp if the project has a limit (none found).

## Outside-the-fences disclosure
Read only outside my two files plus the sidecar and my scratch. Reads: the commission and its form files (wave-3, wave-2, weekend commissions; DRAFTER_RULES; kits X109 whole, X97/X100/X106 by grep), plan r2 whole, B2156 by lines, gates B2207/B2221/B2194/B2196 FOR-RECORDS (and parts of B2194/B2207 VERDICT), the project's CLAUDE.md lines, 02/03 by line, three STATUS last lines in the project's Briefs, models_latest.json and model-routing.md by line. Commands: `gh api -X GET` only (under the project GH_CONFIG_DIR), a tarball by sha into scratch, git write verbs only in my scratch repos, `hosted3.py` (GETs), the kit's non-dotnet tools, `gitleaks dir` over scratch, `tmux list-panes`, `uptime`, `df`. No lock, no dotnet, no az, no Jira, no card read, no write in the project, no `cd`, no delete (a gitleaks control token file is left in `gen/glctl/`, outside any clone). Not read: Source_Documents, 4_Credentials (beyond GH_CONFIG_DIR), key folders, scoreboard, ledger, briefs_staged.
