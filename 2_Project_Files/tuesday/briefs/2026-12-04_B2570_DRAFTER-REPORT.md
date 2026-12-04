STARTABLE: YES for kit A (X236) on the stamp | NO for kit B (X237) until X236 lands AND a tool vm2570.py is built and stamped

# B2570 DRAFTER REPORT (read-only drafter, Opus, for Tuesday s376)

Drafter's first `date`: `Fri  4 Dec 2026 13:51:16 AEDT`; kit A finished, stamp_check rc 0, at `14:05:17 AEDT`; kit B finished, stamp_check rc 0, at `14:08:40 AEDT`.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s376/d2570/` (BASE tarball `base/`, hosted logs `hosted/`, sidecar tools `tools/`, override files `ov-*.txt`).

## KITS
- **A** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570A_SEAT-X236_oxpd2-blank-body-fix.md` (+ `.measured`, 165 claims, `stamp_check.py` exit 0, "165 claims, 165 measured, 0 not measured"). X236 (PREDICTED free: highest SEAT-X in briefs and OXPd Briefs is X235, MEASURED `ls | grep -o -i 'SEAT-X[0-9]*' | sort | tail`; `matching-refs/heads/x236` 0 rows).

- **B** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2570B_SEAT-X237_oxpd2-vm-server-to-main-retest.md` (+ `.measured`, 64 claims, `stamp_check.py` exit 0, "64 claims, 64 measured, 0 not measured"). X237 (`matching-refs/heads/x237` 0 rows; PREDICTED free). **STARTABLE: NO** until (1) X236's change has landed (S2 names that main), (2) `vm2570.py` exists with a passing selftest (a tool drafter's job, Q-B1 default a), (3) the stamp.

## BLUF
1. **Shape 1 (the X228 button) is the empty 405** B2568 found: GET on the POST-only `/panel/entry` (`ServerHost.cs:194`). Confirmed at main `1f21ed82`.
2. **Shape 2 (Sign In with our agent) is, at source, most likely an empty 500, not a 405.** The agent record's prompt page is `https://<host>/oxpd1/signin` (`Oxpd1OnboardAgentVerb.cs:261`, written as `userPromptTarget` binding Plain, `Oxpd1Writer.cs:958-961`), which IS mapped for GET (`ServerHost.cs:192`). HP: the first request carries `OXPd.AuthenticationContextId` and is a GET without a format string (auth spec `:148`, `:152`). With the header, `flow.Start` resolves the Entra sign-in; the mock server has NO `Suite__Entra__*` settings (main's compose 0 keys; the VM's compose gained only store/device keys, X232 RELAYED), so `GuidOf` throws `SuiteHostException`, which `StartAsync`'s filter does not catch, and the host's exception handler answers 500 with no body. **The landed cell S13 pins that exact 500** (`SignInCellTests.cs:428`). DERIVED, not measured on the VM (the host logs no request lines; B2568's finding stands: no VM log-read seat drafted, as the commission said).
3. **Commission deviation (premise):** "the agent route is POST-only too (`AgentRouteCellTests.cs:78,81`)" is true of the agent SERVICE (`/oxpd1/agents/authentication`, the device's SOAP calls), not of the browser URL. Kit A leaves that cell unchanged and changes S13 instead.
4. **Commission deviation (X235):** the commission says X235 is NOT landed; Tuesday's mid-task correction says it is (PR 163 -> `c7f57511`, then PR 164 -> `1f21ed82`). **Verified at source:** the BASE tarball of `1f21ed82` holds `src/Datasec.Suite.Panel/Hub/` with 8 files (`ls`), `HubPaths.cs:11` `/panel/hub/sign-in`, `:20` `/panel/hub/microsoft`, `SignInPromptPage.cs:14`, and `tests/Datasec.Suite.Panel.Hub.Tests/HubPageTests.cs` (grep hits at `:102`, `:132`). So kit A calls the landed H1 renderer; no wait, no own page.
5. **The Microsoft step cannot be live in kit A:** the records hold a test user (with software OATH, X130), an app registration and admin consent made by agents under the product owner's sign-in (CLARIFICATIONS entry after C-126, RELAYED), but BACKLOG item 225 (open, `BACKLOG.md:1714`) still owes "the redirect address on the server's host name at `/oxpd1/signin/callback`, the permission User.Read, the three settings and the secret's name in the vault", and no record shows `Suite:Entra:*` or `entra/client-secret` on the mock server. Kit A draws H1 with the Microsoft link drawn, not live. NEEDS KAM 1 below.

## D-DECISIONS (Tuesday's, each a Q in kit A)
- D-A1 GET `/panel/entry` and `/panel/hub/sign-in` -> 200 H1, Microsoft only, Standard (Q-A1, Q-A2). Badge cards omitted: no badge route is served.
- D-A2 GET `/panel/hub/microsoft` -> 503 ErrorPage General (Q-A4; TryLater's "busy" would be untrue).
- D-A3 entry's early 415/413 -> ErrorPage General, 400 -> SignInAgain; not-HTTPS 403 stays bare (`PanelRoutes.cs:25-26`).
- D-A4 `/oxpd1/signin`: missing setting -> 200 H1 (Q-A6; nothing started); 429 and 503 -> ErrorPage TryLater; the header-less 400 text/plain left as is (Q-A5).
- D-A5 lab `--button-post` (Q-A7); not used by the retest (the X228 button stays a GET, which now draws H1).
- **The cut (commission: Step 0 + 150 instead of X235's 240):** 8 mutants over two suites (X235: 13), 9 paths (7 M, 2 A), no new folder, no design markup frozen (the pages are landed), no new strings. The cost of the cut: the mutants of the 415/413 lines and of the 503 catch are omitted (each pinned by a cell row instead), and the Server suite's per-mutant run time is UNMEASURED (it dominates heavy time).

## FACTS RE-MEASURED (instrument; all at `1f21ed82` unless said)
- main = `1f21ed82abcc179ed5009cf50c1edea5c938d76f` (`gh api git/ref/heads/main`, 13:51:29); open PRs 0; `matching-refs/heads/b2570`, `/x236`, `/x237` 0 rows each (control `heads/b25` 24 rows, `b2561b/x235-signin-hub-pages` among them).
- main's push run `47233556283` attempt 1 success; linux/windows `total: 4770` (2 lines each), skipped 4/21, failed 0, guards 48 (46 oxpd1) / 49 (47); rules `Ran 149 tests`, floor 149/149, `RULES: clean (1097 files)`; CELL-WATCH 0 (control `total: 4770` 2).
- BASE tarball: 1352 entries, 0 under `certificates`, `/keys/`, `.key`, `.pem` (`tar -tzf | grep -c -i -E`).
- `.tools/heavy-slots` `2\n` (`od -c`); load `1.00 1.30 1.32` at 13:56; 694 GiB free; dotnet `10.0.404`.
- CLARIFICATIONS: last heading `## C-226` at line 2962, 226 headings; file UTF-8 with non-ASCII (`file`). So the records step's entry is PREDICTED `C-227`.
- **The product owner's words:** the words file `0_Brain/reference/2026-12-04_oxpd-k2-screens/README.md:6-7` holds TWO spaces after "flow." in both messages (`grep -o -E 'flow\. +This is what'` and `'registration flow\. +when'`); the commission text renders the 13:38:36 one with ONE space. Kit A tells the seat to copy from the file by program.
- The census of literals kit A changes: `git grep`-equivalent `grep -r -F` over the BASE tests: `/panel/entry` 3 hits (legal-link lists), `MethodNotAllowed` 1 (the agent service cell), `InternalServerError` 16 (only `SignInCellTests.cs:428` is this lane's), `button-post` 0 (control `--button-position` 1), usage assertions read the prefix only.

## KIT B: WHY IT IS NOT STARTABLE, AND ITS SHAPE
- **The route is X226's, cut to the three image keys.** Main's `boot.sh` at `1f21ed82` hashes `dcaece3c...` (MEASURED), equal to what X226 put on the VM and to `vm2547.py`'s `BOOT_PIN` (`:87`), so the boot script is not rewritten. `compose.json` names the image by `${SUITE_SERVER_IMAGE}` (`packaging/linux/compose.json:4`), so X232's changed compose and boot env (store/device keys, five secret names; RELAYED X232 STATUS `:165`, `:192`) stay untouched.
- **`vm2547.py` cannot be reused:** its `upd` requires X129's before values (`OLD` at `vm2547.py:82-84`, MEASURED), and the VM now holds X226's (`suite-images-86a7a2f13df5.tar`, `227e67f5...`, `datasec-suite-server:86a7a2f13df5`; X226 STATUS `:88`, RELAYED). It would print `UPD-FAIL step 1`. Kit B names the successor `vm2570.py` (new `OLD`, no boot-script write, no `dns-a`, plus `js` store-names read and a `jp` on-VM page probe with judges `storecheck` and `pagecheck`). **Tool drafter needed (B2570T).**
- **Store records:** read before and after by name (`js`, X233's form: `RECORDS 2`, `oxpd1/admin/m577` and one `oxpd1/callback-hashes/<hash>`); they live on the data disk (X233 `jd`, RELAYED), so the image swap should keep them (DERIVED; the after-read proves it).
- **Retest (K3):** AZ1 up by X233's Step 12 recipe (`X233_BRIEF.md:51`), a curl self-check of `/health` and of `GET /panel/entry` (PREDICTED 200 text/html with the H1 title) from the Mac, then ONE NEEDS KAM line asking for both presses with photos, `<conn>` counted, AZ1 down, keychains quarantined. No device write. `<mac>` `192.168.20.220` (MEASURED `ipconfig getifaddr en0` at drafting).
- **Noted discrepancy (RELAYED):** X233's kit said `-L <mac>:443`, its STATUS shows azbridge listening on `0.0.0.0:443`; kit B keeps `<mac>:443` and asks any other bind to be named.

## CHAIN INPUTS (DRAFTER_RULES MEASURED LITERALS item 4)
Kit A:
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` tools; the origin; S2's numbers | drafter's scratch (s373/d2561B, hashes MEASURED); GitHub; the stamp |
| 2 | the files at BASE | Step 1's clone |
| 3 | THE DECISIONS; the reading | the kit; Step 2 |
| 4 | built BASE; the lane's files; `<lane>/redproof`, `<lane>/keep-compile` | Steps 1, 3 |
| 5 | compiled tree; `mutants_x236.json`; `<lane>/keep` (made in 5) | Steps 3, 4 |
| 6 | the green tree | Step 5 |
| 7 | staged tree; `words.py`; message file | Steps 6, 1, written before 7 |
| 8 | the commit; origin/main; `hosted3.py`; S2 | Steps 7, 1; the stamp |
| 9 | `CLARIFICATIONS.md`; the words file | present now (not repository files) |
Kit B:
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0-2 | the kit; S1-S8; `clone.py`, `heavy.py`, `dep2339.py`, `vm2570.py` | stamp; s373/d2561B (MEASURED); s350 (RELAYED); the tool drafter (NOT BUILT) |
| 3 | S2's main holding X236 | X236's landing (Tuesday) |
| 4-10 | Part A's tarball and `boot.sh`; the login | Step 3; the tool |
| 11 | the azbridge recipe and env; the mock root's public certificate; Tuesday's ANSWER-1 | X233's kit; `<project>/.tools/ca-ceremony-20261201/public/` (present, listed only); Tuesday during K3 |
No step needs a file a later step makes (DERIVED from the tables), EXCEPT kit B's `vm2570.py`, which no step makes: hence STARTABLE NO.

## PORTS
Kit A: no port block (the rigs bind `127.0.0.1:0`, `HostRig.cs:109`, MEASURED). Kit B: azbridge on `<mac>:443` only (X233's form); no `lsof` was run by the drafter (no listener started).

## CHECKS OF THE KITS NOT RUN (DRAFTER_RULES: STOP-severity checks)
Kit A's Step 7 checks (1)-(8) and the red-proof error-code rule were never run on a real output (no C# of this lane exists); kit A marks them NEVER RUN, so a failure traceable to the kit's wording is the seat's `STOPPED: NEEDS TUESDAY`. Kit B's judges belong to a tool not built.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- Q1: Stamp kit A as it stands (default yes). The STOP-class answers it needs in words: Q-A1 (Microsoft only), Q-A4 (503 General), Q-A6 (200 H1).
- Q2: Kit A's gate: ONE G1 (default) because the OXPd 1.x sign-in route's answers change.
- Q3: Card NEEDS KAM 1 now, before kit A lands (default: yes; it is independent of the code).
- Q4: Commission a tool drafter B2570T for `vm2570.py` now, in parallel with X236 (default: yes; kit B's PART B is its spec).
- Q5: Kit B's retest needs the product owner at the printer; the commission's "Monday morning or this evening" window goes into Stamp S7 (default: Tuesday asks him on the board when X236 is READY).

## NEEDS KAM (for cards; the kits never message him)
1. **The live Microsoft step on the mock server** (his target "divert to the Microsoft login screen and flow"): an agent, under his datasec-rd sign-in, (a) adds the redirect address `https://printsuite.mock.datasec-rd.com/oxpd1/signin/callback` to the project's existing app registration (or names which registration), (b) makes ONE client secret on it and writes it to the mock vault, given to the server as `entra/client-secret`, and (c) checks the delegated permissions the sign-in asks (`User.Read`, and `Files.ReadWrite` since pull request 105, RELAYED from the CLARIFICATIONS landing note at line 2284: "The sign-in now asks `Files.ReadWrite` beside `User.Read`") have his admin consent; then a server-VM kit sets `Suite__Entra__TenantId` and `Suite__Entra__ClientId`. Option b: he does (a)-(c) himself from click steps. Without this the agent's page shows our sign-in prompt with a Microsoft button that is not live.
2. **The retest press** (kit B): one press of the X228 button and one Sign In with 'Datasec X233 agent' chosen, with photos, after kit B's server update (azbridge up per X233's guard).
3. (Not a card yet, FOR RECORDS) His 13:38:36 card flow (first tap -> registration; linked card -> MFA only) needs a design decision on how a card maps to a user and a login hint; no lane is drafted for it.

## UNMEASURED
- What the M577 actually requested and what our server answered (no request log; DERIVED from source).
- Whether the M577 renders a 4xx/5xx body or shows an error dialog (HP browser spec `:244`, RELAYED).
- Whether the DI container wraps the factory's `SuiteHostException` (S13's own comment; kit A's helper walks inner exceptions).
- Whether `PanelRig` exposes the app's endpoints for E05 (kit says DEVIATIONS if not).
- Whether the existing app registration carries the redirect address or any secret.

## OUTSIDE THE FENCES (disclosure)
- Reads outside the commission's named files, all read-only: `0_Brain/tasks/NEXT-PICKUP-TUESDAY.md` (grep and a slice of lines 12-80 for the OXPd FIRST section, as the commission asked); `0_Brain/dashboard/data/chat_tuesday.json` (grep for the two messages: 0 hits); the OXPd `BACKLOG.md`, `CLARIFICATIONS.md`, `CLAUDE.md`, `SETUP_RUNBOOK.md` (grep counts); X130, X226, X232, X233 STATUS files (grep/slices); `fleet/state/s371/d2548T/seat-tools/vm2547.py` (header and grep, never run); HP spec `.md` files of the library copy (grep). No key folder, `.env` or `4_Credentials` file was opened; `GH_CONFIG_DIR` used only as an env var for `gh api -X GET`.
- Two shell commands were refused by hooks (a zsh `===` separator; an unscoped recursive grep) and re-run in a compliant form.
- Writes: kit A and kit B with their sidecars, this report, scratch under `fleet/state/s376/d2570/`. Nothing else. `ipconfig getifaddr en0` was read once (local, no network).
