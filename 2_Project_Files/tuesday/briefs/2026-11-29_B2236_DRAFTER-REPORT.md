STARTABLE: YES (on Stamp S4 answering Q1 "a" and Q2 "a" in words; both are STOP-CLASS)

# B2236 DRAFTER REPORT: lane U, seat X120, Universal Print registration second part

Drafter B2236 (Opus, read-only, in-session) for Tuesday s340, commission `2026-11-29_B2236-B2237_OXPD-WAVE5-KITS_COMMISSION.md` section U. First `date` 15:15:58 AEDT; last read of the origin 15:41:45 AEDT (main still `3e53a9da`, 0 open pull requests).

- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2236_SEAT-X120_oxpd2-up-round2.md`, 121591 bytes, sha256 `b26967070f9b708093644ea157323752b9ce829c47db9f8677175609261dc29b` (at 15:41:45; the stamp changes it).
- Sidecar: `...up-round2.md.measured`, 224 lines. `stamp_check.py <kit>` printed `224 claims, 224 measured, 0 not measured`, rc 0.
- Seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2236/seat-tools/` (15 files, hashes in the kit's THE TOOLS and in `<d>/gen/tools.sha256`).
- Scratch: `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2236/`.

## BLUF
1. **Scope as drafted (D2 / Q2, STOP-CLASS).** The kit carries gate B2224's F1 and F2: three rows. F1 is R06 `idsurrogate` and R08 `devicesurrogate`. F2 is R08 `devicenewline`. Each is proved by a mutant that narrows the catch or the end anchor it needs. The kit also starts the plan's "UP device token and polling" line, but only with what lands on its own: the MESSAGES of the device-token request, built and read, with nothing sent. That covers the challenge form, the nonce read from its answer, the RS256 assertion signed through a caller's `IDeviceAssertionSigner`, the token form, and the token read from its answer as a `CloudDeviceToken`.
   - **Why the send is left out:**
     - (i) The Graph layer always sends a Bearer, so the request needs a transport of its own.
     - (ii) Gate B2224's FOR-RECORDS says a host rule must exist before anything is sent to either completion endpoint. A3 section 4.2.11 names no device-token host, so that rule cannot be written yet. This is UNMEASURED until the first service run under the separate test registration.
     - (iii) The registration material never returns its private key, so the signer is an interface here. Its real implementation belongs in `RegistrationKeys`.
2. **Placement (D1 / Q1, STOP-CLASS).** The new code goes in `src/Datasec.Suite.AdminApi/UniversalPrint/`, beside round 1. It uses round 1's `PrintRegistrationCompletion` and changes no project, lock file or package.
3. **The commit.** It touches 6 paths: 3 A and 3 M.
   - Added: `IDeviceAssertionSigner.cs`, `DeviceTokenMessages.cs`, `DeviceTokenMessagesTests.cs`.
   - Changed: `PrintRegistrationException.cs` (`SignatureRefused` appended last), `README.md`, and `PrintRegistrationTests.cs` (six FROZEN added lines, none removed).
   - It adds 38 cases: D01 to D11 give 35, from 8 Facts and 3 Theories with 9 + 3 + 15 rows, and the three owed rows give the other 3.
   - Mutants: 13, FROZEN in `mutants_x120.json`.
   - **PREDICTED:**
     - The AdminApi test executable goes from 54 to 57 after the owed rows alone, then to 92.
     - The solution goes from 2973 to 3011, and rules from 832 to 835.
     - The guards stay at 28 / 29.
4. **Graph coupling (D7 / Q4).** Nothing here goes through Graph.
   - **When X117 lands:** the landed submit, a POST, ends `GraphFailure.NotResent` on a 429 or 503 and leaves the module unwrapped. The poll does not change.
   - **No `GraphResend.Allowed`:** the default is to give the submit none, because a second submit could make a second cloud printer.
   - **Nothing is written against `GraphResend`:** it has 0 occurrences in BASE's `src` and `tests`.
   - **README:** the re-send Limits line is reworded so it reads true both before and after X117 lands.
   - **Moved-main rule:** rule (b) says a Graph change is NOT a stop: rebase, run green again, and print the `GraphResend` count.
5. **Runner.** v3 (`df9add82...`), as the commission names it. HEAVY cites v3's line pointers, printed by `grep -n`: `:405`, `:347`/`:352`, `:314`/`:355`, `:337`, `:410`, `:420`, `:426`, `:302`/`:394`, `:253`, `:217`, `:287`. The B2232 adoption line is in: a `STALE` line is not the seat's to undo.

## Facts re-measured (instrument; control)
| Fact | Value | Instrument | Control |
|---|---|---|---|
| main | `3e53a9da150e254cf6e326c6f082f2737ddbfc64`, tree `1eafbb7d`, parent `1707f14f`, PR 76 | `gh api -X GET commits/main` at 15:16:54, 15:30:58 and 15:41:45 | scratch tree `<d>/sim` `HEAD^{tree}` = `1eafbb7d...` |
| open PRs; `b2236` refs; PRs from `b2236` | 0; 0; 0 | `gh api -X GET` | `.private`, `.permissions.push` true |
| BASE push run | `HOSTED 3e53a9da...: PASS` (2973, 832, 4/21, 28/29, 117) | `hosted3.py`, `<d>/gen/hosted-base.out` | `--total 2974` gives `FAIL 4`, rc 1 |
| AdminApi folders | 13 files, each sha256 in kit FACTS 3; UniversalPrint 5 entries | `ls-tree` and `shasum` over the tarball; `gh api` contents | OneDrive 10 entries |
| who references AdminApi.csproj | only its test csproj (and the slnx) | `grep -l` over every csproj and the slnx | slnx hit |
| Server csproj names adminapi | 0 | `grep -c -i` | n/a: a zero, which the guards' unchanged counts on BASE corroborate (28/29) |
| landed R tests script 429/503 | 0 | `grep -c -i -E` | `Forbidden` 2 |
| `GraphResend` / `srv_challenge` at BASE | 0 / 0 | `grep -r -c` over src+tests | `GraphOptions` in 12 files; `registration_id` 6 |
| anchors (PrintRegistrationClient `:123` `:152` `:161` `:188` `:262` `:82` `:100`; Tests `:165` `:166` `:184` `:229` `:230` `:253`; CloudDeviceToken `:17`; holder options `:13` `:16`; A3 `:157` `:161` to `:164`, `:147`, `:297` to `:302`, `:313`) | as the kit states | `grep -n` and `awk`, `<d>/gen/anchors.out` | each anchor found (a hit is presence) |
| prototype line pointers | as THE CODE states (for example R08 moves to 234, R06 to 167) | `grep -n` over `<src>/proto`, `<d>/gen/proto-anchors.out` | n/a |
| toolchain | dotnet `10.0.404`, gitleaks `8.30.1` | `--version` at 15:29:02 | n/a |
| machine | load `6.44 8.49 9.63`; 823 GiB free; slot 1 held by `B2233_gate pid 13787` (live, Tuesday's own scratch); slot 2 free; panes: `tuesday`, `Datasec/OXPd2-X117`, 4 unnamed; `heavy-slots` = `2\n`, sha256 `53c234e5...` | `uptime`, `df`, `cat owner.txt`, `tmux`, `od -c`, `shasum` | n/a |
| seat id X120 | 0 of 183 files (today's and yesterday's SEAT kits and every OXPd STATUS file) | underscore-aware python scan | `a_X120_b` fired |
| tools | 5 tools byte-equal to B2231's; heavy.py byte-equal to `fleet/state/s339/d2232/runner-v3/heavy.py` (`df9add82...`) | `cmp` | n/a |
| checks | BASE index `CHECKS: 6 of 12 PASS` (all 12 controls FIRED); simulated staged tree `12 of 12` | `checks_x120.py`, `<d>/gen/checks-base.out`, `checks-sim.out` | each check's own control |
| words | `CONTROL FIRED: 13 of 13`; `WORDS: clean (2 files)` over added.txt and the message | `words.py` | `--control` |
| rules / unit | `RULES: clean (835 files)` with the R5 NOT RUN note, rc 0; `Ran 117 tests`, `OK` | `repo_rules.py` (no `--source-documents`), unittest over `<d>/sim` | `test ! -e <d>/sim/1_Project_Definition` rc 0 |
| gitleaks | the planted control gives rc 1, then is moved to `<d>/_quarantine`; the 14 seat-tool and prototype files under neutral names give rc 0; a second pass over the rows file, checks and message gives rc 0 | gitleaks 8.30.1 `dir` | planted token |
| mutants | `LIST: 13 mutants, 1 suites, 23 cells` rc 0; a bad row gives `LIST REFUSED: rows mBad` rc 1; apply then undo of all 13 over the simulated tree: `applied:` 13, `equal True` 13, status unchanged | `mutants_c3.py`, `<d>/gen/mutants-list.out`, `apply-undo.out` | the bad row |

## D-decisions (all Tuesday's as coordinator)
- **D1:** the module is placed in AdminApi.
- **D2:** messages only; nothing is sent.
- **D3:** the owed rows go at the ends of their lists.
- **D4:** the form rules: A3's text, and an assertion alphabet of base64url plus `.`.
- **D5:** the assertion:
  - Header and claims in A3's member order, each part base64url without padding.
  - `x5c` is the standard base64 of the certificate bytes.
  - The client id is a lower-case D-form `Guid`.
  - The signer is asked once, after the argument checks.
  - A signature that is not 256 bytes is `SignatureRefused`.
- **D6:** the answer rules: one reader catching both exception types; `Nonce` matched with its exact case; the holder's bounds; `expires_in` as a number or as a string of 1 to 5 digits.
- **D7:** the Graph coupling (above).
- **D8:** new cells only.
- **D9:** the README.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS): where the messages live.** Default a: AdminApi/UniversalPrint. Alternative b: the UniversalPrint library's `Registration/`, beside the key. Alternative c: a new connector project.
- **Q2 (STOP-CLASS): the scope.** Default a: the owed rows and the messages, nothing sent. Alternative b: add the transport with no host rule, which goes against gate B2224's FOR-RECORDS. Alternative c: the owed rows only.
- **Q3: the client id.** Default: a caller's `Guid` parameter, with no value in code. Alternative: a settings type.
- **Q4: `Allowed` on the submit.** Default: no, and nothing written against `GraphResend`.
- **Q5: the token answer's forms.** Default: a number or a 1-to-5-digit string; `token_type` not read.
- **Q6: the signature check.** Default: exactly 256 bytes, else the new `SignatureRefused`.
- **Q7: gate, level and windows.** Default: G1, Opus, READY at Step 0 + 300 min, push by Step 0 + 270, pane `Datasec/OXPd2-X120`. The round count:
  - round 2 of 2 of the registration-call lane, for its F1 and F2;
  - round 1 of 2 of the device-token messages.
- **Q8: names.** `.tools/b2236-x120`, `b2236/x120-up-round2`, `2026-11-29_B2236_X120_*`, as the commission gives them.
- **Q9: the runner.** v3 `df9add82...`.
- **Q10: BASE.** S2 exactly; launch beside S3's panes. Allowed beside it: X117 (live, Graph) and the X119/X121 siblings (disjoint).

## UNMEASURED / NEVER RUN
- No dotnet job, compile, test or mutant run was done. Every total and every mutant red is PREDICTED.
- **.NET behaviours the kit assumes.** If one fails, the pin rule makes it a STOP:
  - `Uri.EscapeDataString(":")` writes `%3A`;
  - `int.TryParse("000001", NumberStyles.None)` reads 1;
  - `JsonElement.GetString` throws `InvalidOperationException` on `\uD800` (gate B2224 measured this for the registration readers; the new reader is RELAYED from that);
  - `RSA.SignData` on a 2048-bit key gives 256 bytes;
  - .NET's `$` matches before a final `\n`.
- Whether the xUnit analyzers raise a warning on any prototype line is NEVER RUN. Under `TreatWarningsAsErrors` that is the seat's to fix, unless the line is FROZEN or a mutant's OLD text; then it is a STOP.
- Things nobody on the project has measured: how the device-token service answers, whether it accepts this assertion, and the device-token endpoint's host.
- RFC 7515 (base64url without padding; `x5c` as standard base64) is RELAYED from the drafter's reading. It was not fetched.

## CHAIN INPUTS (MEASURED LITERALS item 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, the Stamp slots (S2, S3, S4, S8), `heavy-slots` | Tuesday's stamp; present (`2\n`) |
| 1 | `<src>` (15 files), `<repo>` local values, the origin, BASE's push run, the 13 AdminApi files | drafter scratch (exists); `<repo>`; GitHub; BASE |
| 2 | files at BASE, A3, gate B2224 VERDICT and FOR-RECORDS | Step 1 clone; the project analysis folder; Tuesday's briefs (all exist) |
| 3 | C5, then C6, then C1 to C3; the restored and built clone | the kit and `<lane>/gate/proto`; Step 1 |
| 4 | the pinned tree, C4, `mutants_c3.py`, `mutants_x120.json` | Step 3; the kit; Step 1 (FROZEN copy) |
| 5 | the green tree with mutants undone | Step 4 |
| 6 | the staged tree; `checks_x120.py`, `words.py`, `commit-message.txt` | Step 5; Step 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7(a); the fetch; Step 1 |

## Outside-the-fences disclosure
- **Writes:** only the kit, its `.measured` and this report under `tuesday/briefs/`, and my scratch under `fleet/state/s340/d2236/`.
  - A temporary `kit.measured.new` sat in `tuesday/briefs/` for about a minute. It was then MOVED, not deleted, to `<d>/_quarantine/kit.measured.new`.
  - The planted gitleaks control was moved to `<d>/_quarantine/leakctl`.
- **Scratch repositories:** I committed in two scratch repositories of my own (`<d>/sim`, `<d>/simbase`) with `git -c user.name=drafter -c user.email=drafter@example.test`. These are NOT project repositories and have no remote; it is the same pattern B2231's drafter used. In the OXPd project's repositories I ran only `gh api -X GET` (including a tarball GET).
- **A `cd`:** one Bash call carried a harmless no-op `$(cd "$D/seat-tools" ...; true)` inside a `for` that did nothing. That was my mistake. It touched only my own scratch, and the hook did not refuse it.
- **Reads:** I read the live slot-1 `owner.txt` (Tuesday's gate B2233), `tmux list-panes`, the OXPd STATUS files (for the seat-id scan only), A3 (an analysis file, not `Source_Documents`), the project CLAUDE.md, CLARIFICATIONS (sha only) and the design files (sha only). I did not read `4_Credentials` contents, `Source_Documents/`, key folders or the NAS library.
- **Not done:** no dotnet, no lock, no write in the OXPd folder, no push, no Azure, no device, no tenant, no mail, no Jira, no card read.
- **Name in the kit:** the commission's sentence naming the product owner by name is written in the kit as his role (DRAFTER_RULES 7).
