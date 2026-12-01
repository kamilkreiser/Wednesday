DONE

# B2388 lane D: OXPd_2, the next parallel app lanes on main `21764321` (a plan; kits X164 and X165 beside it)

Read-only drafter (Opus) for Tuesday s354, commission `tuesday/briefs/2026-12-01_B2388_OXPD-WAVE-AFTER-X161_COMMISSION.md` (read whole), `tuesday/DRAFTER_RULES.md` (read whole). Clocks by `date`: first GitHub read `Tue  1 Dec 2026 18:06:54 AEDT`; facts printed by `18:15:42 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388D/` (`tree.json`, `tree.txt`, `prs.txt`, the scratch clone `clone/` at `21764321`, `tools/disjoint.py` and `disjoint_out.txt`, `tools/facts.py` and `facts.out`, the two owned-blob lists). Nothing written in the project, GitHub, Jira, Azure, the board or mail. No dotnet, no test, no lock.

Marks: **MEASURED** (instrument named), **DERIVED** (reading or arithmetic), **RELAYED** (another record), **UNMEASURED**, **PREDICTED**.

## BLUF

1. **Main is `21764321695af27d50539d0b32dceed20dce7e28`** (PR 106, committed 2026-12-01T07:03:23Z); 0 open pull requests; tree 1192 entries, `truncated` false; 948 tracked files (MEASURED: `gh api -X GET commits/main`, `pulls?state=open`, `git/trees?recursive=1`; `git ls-files | wc -l` in the scratch clone). Its push run: `HOSTED 21764321...: PASS`, `total: 3767` both legs, skipped 4 / 21, `GUARD: clean (34 files)` / `(35 files)`, `RULES: clean (948 files)`, `UNIT-TEST FLOOR: ran 121, floor 121` (RELAYED from `fleet/state/s354/main_21764321/hosted3.out`, re-read by the drafter at 18:12).
2. **Since plan B2356 everything it ranked NOW has landed:** W1 writer record (PR 101), the SharePoint, Teams and Mailflow panel pages (98, 99, 100) and their cut cells (103), the scrub order (104), N7a (105), X161 (106). What stays on the WC-0 path is **N7b (lane A, X162, Server)** and then the **device chain**: the sign-in agent, the CA and one home-screen button written onto the M577 with the W1 record, and the device's own sign-out.
3. **Nine lanes are named below; seven can start NOW** with no device run, no tenant or Azure act and no product-owner word. The program printed `pairs 36; overlaps total: 0` over lanes A, B and the seven, and against the shared files; its three planted controls fired (1, 2, 3) (§2).
4. **Kitted, the top two by value toward WC-0:**
   - **X164: the onboarding binding** (owed item 229; item 245's owed list names "the onboarding binding"). It binds `IOxpd1OnboardingDevice` to the landed OXPd 1.x client and writer, so the engine can put the CA, the sign-in agent (with W1's network credential, sign-out notification) and the home-screen button (with W1's format string) onto a device. Without it no device run of WC-0 can begin. Kit `2026-12-01_B2388D1_SEAT-X164_oxpd2-onboarding-binding.md`.
   - **X165: the device's own sign-out call `EndUserSession`** (owed to a library lane by kit X152 r1 line 357 and kit X162's D-N4), plus the W1 body-against-schema cell owed by items 243 point 4 and 245 point 4. WC-0's "sign out" ends with the panel back at its home screen only through this call. Kit `2026-12-01_B2388D2_SEAT-X165_oxpd2-oxpd1-end-user-session.md`.
5. **Held, never kitted (§4):** the Server wiring of the sign-out call and of the onboarding (after X162 lands: Server paths), the OXPd 2 build switch of the product owner's answer 2 (Server csproj and CI), every new panel screen (his answer 9, Gate B), every device run (cards K6/K7), the tenant scope check, and Azure.

## 1. The WC-0 chain on `21764321` (DERIVED from the pull titles in `<d>/prs.txt` and the READMEs read in the clone)

| WC-0 step | Library | Host | Device |
|---|---|---|---|
| sign-in (prompt page, Microsoft's page full-page, post-prompt) | built (PRs 62, 66, 71, 91) | built (PR 90) | needs the agent registered with the network credential (W1, PR 101: built as a record; **written by nobody**: X164) |
| reach the app (home-screen button with the format string) | built as a record (PR 101) | entry route built (PR 105) | needs the button written (X164) and the product owner's K7 |
| browse My Drive | built (PR 50) | built (PR 105) | run UNMEASURED |
| scan to a folder | 1.x scan calls built (PRs 81, 84); upload built (PR 61) | receiver built (PR 105); start = lane A (X162) | run UNMEASURED |
| print a PDF | download (PR 61), IPP sender (PR 35) | lane A (X162) | run UNMEASURED |
| sign out | `EndUserSession` **not built** (`src/Datasec.Suite.Server/README.md:224` "`EndUserSession` on the device is not called."; MEASURED `facts.out`) | sign-out page built (PR 105); the device call owed | run UNMEASURED |

## 2. Lanes that can start NOW (program `python3 -I <d>/tools/disjoint.py <d>/tree.txt`, 18:13:07; frame: the 1192-entry tree of `21764321`, each lane's prefixes and files, and the shared set `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `global.json`, `.github/`, `build/`, `contracts/`, `packaging/`, `deploy/`)

**In flight (frame):**
- **Lane A, X162** (N7b on the new main): `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**` (commission B2388 lane A). 39 blobs at the tree.
- **Lane B, X163** (OneDrive cut cells + Agents wording): `tests/Datasec.Suite.Panel.OneDrive.Tests/**` (the project's real name, MEASURED in the tree), `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/Oxpd1CallbackCredentials.cs`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md`. 7 blobs.
- **Lane C, R370** records: no repository path.

**Output (`<d>/disjoint_out.txt`):** `pairs 36; overlaps total: 0`; controls `planted Server file vs A: 1`, `Callbacks/ folder vs B: 2`, `whole Agents project vs D3: 3`, each required above 0, each fired.

| Rank | Lane (seat) | Owned paths (closed by property; any other path: prove it or STOP) | Blobs | Value toward WC-0 | Gate | Kit |
|---|---|---|---|---|---|---|
| **1** | **D1 the onboarding binding (X164)** | `src/Datasec.Suite.Onboarding/**`, `tests/Datasec.Suite.Onboarding.Tests/**` | 16 | the device chain's first write: no WC-0 device run without it | G1 (device-write design) | **drafted** |
| **2** | **D2 `EndUserSession` + the W1 body cell (X165)** | `src/Datasec.Suite.Adapters.Oxpd1/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**` (ADDITIVE public API only: lanes A and D1 compile against this library) | 28 | WC-0's sign-out on the device | G1 | **drafted** |
| 3 | D3 card path slice 2 (WC-1) | `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/**`, that project's csproj and lock file, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/**`, its csproj and lock file | 9 | WC-1 only (decode HID reports through the landed Cards library); never `Callbacks/` (lane B) | G1 | not kitted |
| 4 | D6 Graph layer hygiene (owed 186, 201) | `src/Datasec.Suite.Graph/**`, `tests/Datasec.Suite.Graph.Tests/**` | 42 | indirect: every app reads through it. **Semantic coupling with lane A** (print downloads through Graph): run it after X162's gate, or its fix rounds move lane A's cells | G1 | not kitted |
| 5 | D4 Mailflow library hygiene (owed 210, 211, 212; answer 11 plain text) | `src/Datasec.Suite.Mailflow/**`, `tests/Datasec.Suite.Mailflow.Tests/**` | 18 | off WC-0 ("all apps") | G2 | not kitted |
| 6 | D5 Teams library hygiene (owed 214) | `src/Datasec.Suite.Teams/**`, `tests/Datasec.Suite.Teams.Tests/**` | 22 | off WC-0 | G2 | not kitted |
| 7 | D7 Universal Print (owed 203; the device-token send and poll against a fake) | `src/Datasec.Suite.UniversalPrint/**`, `src/Datasec.Suite.AdminApi/**`, their two test projects | 69 | off WC-0; its live run needs the tenant (§4) | G1 | not kitted |

**Why D1 and D2 are disjoint in practice, not only by path:** D1 adds a `ProjectReference` from Onboarding to Adapters.Oxpd1 and uses only its public members on `21764321` (FACTS of kit X164). D2's change to Adapters.Oxpd1 is a new file and new test files only (kit X165 forbids changing any landed public member), so D1 compiles whichever lands first, and so does lane A (which adds the same reference from Server and calls `Oxpd1ScanCaller`, a file D2 may not touch). DERIVED.

**Each lane rule (every kit):** no package, no slnx line, no `Directory.*.props`, no `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`; a lane's own csproj and lock files only; a project-scoped heavy job through the seat's own `heavy.py`; the whole-solution run once under the runner.

## 3. Why these two first (DERIVED)

- **X164 before anything else device-side:** plan B2356 §5 put "Onboarding v1 bound to the M577 + L1d" on the critical path. The engine landed (PR 93, C-154) but its README says "The port is not bound to a device yet" (`src/Datasec.Suite.Onboarding/README.md:7`) and lists "The binding of `IOxpd1OnboardingDevice` to the OXPd 1.x client." as not built (`:76`). The W1 record (PR 101) is useless until something writes it. The device run itself still needs K6/K7 (§4): X164 makes that run a matter of a word, not of code.
- **X165 second:** without `EndUserSession` a WC-0 sign-out leaves the panel on our page until the device's own timeout. It is a one-row SOAP call over a sender that exists (`SendContextGuestAsync`, `Oxpd1Client.cs:168`), from HP's committed description (`uiconfiguration.wsdl:486`, credentials "either guest or device administrator" at `:491`). Its host wiring belongs to the Server lane after X162.
- **Why not D3 (card path) second:** WC-1, not WC-0; and the reader (K3) is not plugged in by any record found.

## 4. Needs something first (listed, never kitted)

| Item | What it needs | Earliest |
|---|---|---|
| Server: call `EndUserSession` at sign-out (N7c) | X165 landed AND X162 landed (Server paths are lane A's) | after both |
| Server or Lab: a caller that issues the callback credential and runs the onboarding (owed 245's list) | X164 landed; Server paths after X162, or `src/Datasec.Suite.Lab/**` (disjoint today) | after X164 |
| OXPd 2 out of the 1.x release (his answer 2 in C-143: "a build switch and a release check prove it") | Server csproj (lane A) and `.github/workflows/ci.yml` / `build/**` (shared): no ruling missing, a path conflict | after X162 |
| Owed 247 (hosted Server.Tests stall measurement) | Server.Tests (lane A) | after X162 |
| Any NEW panel screen or restyle | the product owner's Gate B (his answer 9 in C-143: "new panel screens wait for your approval of the v2 components") | his word |
| Onboarding onto the M577, WC-0 device run, scan and print runs | the printer, and cards K6/K7 (plan B2356 §6; C-84 "We ask again before any home-screen app is added", RELAYED) | his word + a device window |
| Sign-in scope `Files.ReadWrite` check (owed 246 point 4) | a tenant act | his word |
| Server on Azure reached by the M577 | Azure + the lab connector (C-159 to C-162) | Azure lane |
| Universal Print live (D7's run), OQ-9 | tenant pieces and his ruling (B2156 C3 D4, RELAYED) | his word |
| Mailflow print of a body, converter WP0.9 | a licence decision (B2156 D8, RELAYED) | his word |

## 5. Seat ids and launches

- `X164`, `X165`: `ls tuesday/briefs | grep -i -c -E 'x16[45]'` printed 0 (control `x16[23]` printed 2); `grep -l -i -E 'X16[45]'` over `tuesday/briefs/2026-12-01_*.md` named only the commission; `.tools` of the project: 0 names with `x16[45]` (control `x16[01]`: 2); `tmux list-panes -a`: 3 panes, 0 titles naming `x164`/`x165` (MEASURED 18:1x). Branch names `b2388/x164-*`, `b2388/x165-*`: `x164`, `x165`, `b2388` each on 0 lines of `src`, `tests`, `build`, `.github` (MEASURED).
- Both on Opus (`<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus", MEASURED by `grep -n`; model id `claude-opus-5-5` from `models_latest.json`, MEASURED).
- **X164 and X165 may run beside each other and beside X162 and X163** (paths disjoint, §2); each runs only its own project's test executable outside the one whole-solution run, which goes through its runner.

## 6. UNMEASURED and disclosures

- Device behaviour of every call in both kits (HP's descriptions only); whether the M577 honours `EndUserSession` (added in OXPd 1.7, "As of MinorRevision 1.1") is UNMEASURED.
- Pane titles may not carry seat names; the pane read is weak (3 panes, titles not shown to carry names).
- Sizes: X164 about 1 lock-day, X165 about 0.5 (ESTIMATE in B2154's unit).
- The scratch clone was a `git clone --depth 1` over HTTPS with `gh auth git-credential` under the project's `GH_CONFIG_DIR`, into scratch (the commission allows it). `3_Access_Keys/` and `4_Credentials/` contents not opened.
- Not read whole: BACKLOG.md (head, the open list by `grep`, items 226, 229, 243 to 247 whole); CLARIFICATIONS.md (C-142, C-143, C-147, C-148 whole; C-144 to C-172 by their first lines).
