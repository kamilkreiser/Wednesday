# DRAFTER REPORT B3135 (Sat 2026-12-12): seat X465 re-drafted for main ea74931e, card tap switch in the tool

Clocks are from `date`: first read 11:04:40, the last GET at 11:29:49 AEDT. Model claude-opus-5-5. All GitHub calls were `gh api -X GET` under OXPd_2's own GH_CONFIG_DIR. There was no az call (the fake az of the tool's own selftest only), no printer, no seat, no push, no mail and no board. I wrote nothing under `!CODING`. Scratch is in `/private/tmp/claude-501/s/239360872576/scratchpad/b3135/`.

## BLUF
- **The card tap cannot be switched on by the X465 deploy as the commission ordered it.** MEASURED at ea74931e:
  - With `Suite:Oxpd1:CardTap=on`, the host reads the OXPd 1.9 response key from its secret store at start. With no key there it refuses its build by `Suite:Oxpd1:CardTap`, so the server would not come up (`ServerHost.cs`; `CardTapWiring.cs:171-187`; README Settings row).
  - Only `oxpd1-register-card-reader --execute` writes that key (`Oxpd1RegisterCardReaderVerb.cs:169-172`). That is a printer write, run with the server stopped, on an image that has the verb. 3a52f970 does not have it.
  - The lab store holds X307's three records plus at most one session (RELAYED, X440 STORE).
  - **So B3132's item-15 order (switch on, then the verb) is reversed.** It must be: PART A on BASE with the switch off, then the verb, then a second compose write and a restart, then the first tap. The verb and the second write are a "PART C", which is not this seat's. That is Q-5.
- **Nothing at ea74931e records the Authorization scheme or a signature header** for the first trigger that card 1212 = a asks for (MEASURED: `ActionRoute.cs:30`; the frame recorder serves the authentication route only, `AgentRoute.cs:43`). TLS ends on the server, so the forwarder seat cannot see them either. That is Q-6.
- **Delivered:**
  - Kit B3135A: 15347 B, 0 non-ASCII. It says SUPERSEDES B3048A in its first line. Sidecar: 40 of 40 claims measured, plus m01-m13. `stamp_check` launch mode rc 0, and stamp mode with `STAMP_CHECK_REPO`=the ea74931e tarball rc 0. Read list 63621 B.
  - Step sheet `2026-12-12_B3135_STEP-SHEET.md`: 7022 B.
  - Tool folder `kit-tools-x465b/`. `kit-tools-x465/` is untouched; its 4 file sha256 prefixes were re-read at 11:29 and are equal to B3050B's.
- **Tool:**
  - SELFTEST 397/397 (lab off, tap off), 405/405 (lab on, the installed stamp) and 408/408 (lab on, tap on), all from the installed bytes.
  - 2 mutants, each killed by a behaviour case.
  - The re-cut from scratch is byte-equal to the installed file.

## MEASURED (commands)
- **main** (`gh api commits/main`, at 11:04:40 and again at 11:29:49): `ea74931e7177473824812344cb567f01b5911f17`. Open PRs: 0.
- **PR 328**: closed, merged at 00:00:25Z, merge sha ea74931e, head 8080ece6. Its body was read whole.
- **check-runs on BASE:** 8 at 11:11:06, all `completed success`. At 11:04:48, 4 were still in_progress. The count is 8, not the 7 that B3048A wrote: the CodeQL Analyze runs are csharp, swift, actions and python.
- **compare/3a52f970...ea74931e**: ahead 39, behind 0, 214 files.
  - Build inputs changed: `Datasec.Suite.slnx`, 3 csproj (Server, UniversalPrint.Cloud, UniversalPrint.Tests) and 5 `packages*.lock.json`.
  - No Dockerfile and no `packaging/` file changed. `boot.sh` sha256 `dcaece3c...ae0d` is the BOOT_PIN, and `compose.json` `b63f3d72...` is the same as at b5569e92.
  - b5569e92...ea74931e: ahead 24. `PanelPhoneSignIn.cs` and `PhoneLink.cs` are not changed in that span.
- **UP2 and 486 are in BASE.** PR 305's head is `a107346e`, which equals `READY B3039B-X461: a107346e...`. PR 306's body says "Backlog 486 met in markup".
- **The two stamped texts** (`grep -c -F` at ea74931e):
  - "Sign-in does not start on this page": HubStrings.cs 1, PanelStrings.cs 0.
  - "You need to sign in to use the apps.": HubStrings.cs 0, PanelStrings.cs 1.
  - Control: "Universal" in PanelStrings.cs 10.
- **Card tap configuration keys** (grep of `"Suite:` over src, then the code was read):
  - **`Suite:Oxpd1:CardTap`** (`CardTapWiring.cs:21`): absent, empty or `off` means off, and that is the default. Exactly `on` turns it on and needs `Suite:HostName`. Any other value refuses the build.
  - **`Suite:Oxpd1:CardTapAgentId`** (`:24`): read only when the tap is on. It must be a GUID that is not the empty one (the build is refused otherwise). It is "the id of the authentication agent a reserve names".
  - **`Suite:HostName`**: already a member on the VM (`Suite__HostName: ${SUITE_HOST_NAME}`, the same as the repo compose).
  - **The PR 328 token fallback** needs no other key: the same switch with the signature seam on (`ActionRoute.cs:33`, `Tokens = tap.ActionTokens`, set only on the tap that is on) plus the token record the verb writes.
  - Other keys at BASE, none of them needed for the tap: `Suite:UniversalPrint:LabHeldJobs`, `AutoRelease`, `SignInRelease`, `PullSignOutSeconds`, `Suite:PhoneBadge:Proximity`, `Suite:UniversalPrint:Registration` and `Oxpd1:AgentFrameRecorder`.
- **What the verb writes** (`Oxpd1RegisterCardReaderVerb.cs:163-221`):
  - It prints two UNDO lines first.
  - Store: `oxpd1/security-response-key` (only if none), `oxpd1/security-secrets/<sha256 client id>`, `oxpd1/security-clients/<sha256 serial>` and `oxpd1/action-tokens/<hash>` (the token's SHA-256 and the device; the record is removed on No and kept on Unknown).
  - Printer: RegisterSecurityAgent (client id, secret, public key PEM, action agent id), then RegisterActionAgent (target, token).
  - Its arguments are `--serial --action-target --addressing 2004|2005 [--execute]`. The target must be `https://<Suite:HostName>/oxpd1/agents/action`. The host is stopped while it runs (README Operator verbs). ENTRYPOINT is `dotnet Datasec.Suite.Server.dll` (Dockerfile:9).
- **Re-hashed** (shasum at 11:12): `.tools/b2807-x349/gate/` dep2339 `d6b09c23...4c40`, clone `6dc83945...8f62`, heavy `df9add82...9c28`. All equal to B3048A's.
- **Seat state** (11:24:21):
  - Lanes b3048a-x465 and b3135a-x465 are absent. `<B>` b3048a|x465|b3135 count 0 (control b3132a|x498: 2).
  - X440's STATUS last line is still READY 3a52f970. The only newer tag line is X454's copy.
  - 443 LISTEN rc 1.
  - X464 STATUS: `DONE B3047A-X464: BEFORE 180 AFTER 300`, so sheet step 16 stays.
  - EXPIRING-GRANTS: B3048A's lines 16, 18 and 25 now hold other rows. The OXPd rows are now at lines 19 (emulated client environment), 21 (mock client environment, A$120) and 23 (the M577 is ours: "sign-in agents ... without a per-action ask").

## THE TOOL: `kit-tools-x465b/`
| File | Bytes | sha256 |
|---|---|---|
| `vm3135.py` | 286287 | `bbcdeab74e6c571c5437c1a261a9bb509d91a27190e7a0b661c58c34fa77f43f` |
| `stamp3135.json` | 241 | `50e19a9e46d31313fb39290fe7b303fb8417c6022661cdc437389eee6314c569` |
| `mk3135.py` | 35830 | `e8a52a2440afbc05ad24d71e3fbbd5acba216dfe3580b9571c94df69d0f63cba` |
| `SELFTEST.txt` | 98173 | `82b639b6d35aef353d450b750f3c6816ee7b1df2fd9181f19db16e0bea46c0c8` |

- **Recipe:** `mk3135.py` makes 50 exact replacements on vm3048.py (pin `1d4d6b76...`).
- **Pins:** `pins2807.py --write` re-pinned js (`dcf84920...`) in the off pass and upd-tap-template (`0a776cd3...`) in the tap pass. The lab pass changed nothing. JS_BODY_PIN is now `24ff6ed2...`.
- **Stamp keys:** `base`, `start_text`, `again_text`, `lab_held_jobs`, `card_tap` and `card_tap_agent_id`.
  - Installed values: base ea74931e, lab "on", card tap "off", agent "".
  - Refused (exit 4): card tap "on" without lab "on"; an id that is not a lower-case GUID, or is the empty GUID; an id with the tap off.
- **ON member set:**
  - `Suite__UniversalPrint__LabHeldJobs=on`; with the tap on, also `Suite__Oxpd1__CardTap=on` and `Suite__Oxpd1__CardTapAgentId=<id>`.
  - The id is the template's one fill, checked as a GUID at render.
  - All members go into the one compose part in `upd`, with one `UPD-LAB` line each. updcheck, keep and result judge every member.
  - `back` puts compose.json back from upd's backup, so every member it added is removed.
- **New refusals with the tap on:**
  - The precheck FAILs unless the store holds exactly one `oxpd1/security-response-key`.
  - `upd` step 1 refuses on the same condition before any write.
  - The js read now prints the verb's 4 classes by their prefix only, never the hex. With the tap off they are still foreign records, so vm3048's rule and every existing refusal are kept.
- **Selftest:** OFF 397/397, LAB 405/405, TAP 408/408, all rc 0, run 11:21:57-11:22:31.
  - TAP config case: the container env differs from OFF by exactly 3 lines.
  - Control: with no key in the store, UPD-FAIL step 1, no backup folder made, and both files unchanged.
- **Mutants**, each a 407/408 result:
  - (a) The response-key check made always true, re-pinned. Killed by "the card tap upd refuses a store with no response key".
  - (b) The store-rule key test removed. Killed by "STORE RULE, card tap ON: no response key FAILs".
- **DRYRUN fire** (fake az, lab and tap): `DRYRUN fire: PASS (54 of 54 steps as wanted; NEVER RUN ON AZURE)`.
  - Lab: `UPD: PASS (... compose.json gained 1 member(s) Suite__UniversalPrint__LabHeldJobs=on ...)`, `STORE: PASS (RECORDS 3 before, 3 after`, and the RESULT line ends `| Suite__UniversalPrint__LabHeldJobs=on added`.
  - Tap: 3 members, RECORDS 4 (the seeded key).
- **S7 last lines**, identical in all 3 modes:
  - LIST `LIST: 39 entries, 5 write entries (up-img, upd, restart, back, restart-back), 1 probe, 19 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 2 of 2 write templates on their pins`
  - PLAN (`plan ea74931e... 192.168.20.220`) `PLAN: 48 az commands (3 writes), nothing sent; NEVER RUN ON AZURE`
  - DRY-RUN `DRY-RUN: the plan above plus 4 way-back az commands (2 writes, conditional); nothing sent, no az called`
  - Control: plan b5569e92 gives rc 2, REFUSED.

## QUESTIONS (each with a default; all in the kit)
- **Q-1** Certificate on the phone: (a) he taps through Safari's warning. Default (a).
- **Q-2** Container log read after CLOSE: (a) none. Default (a).
- **Q-3** Universal Print lab jobs: (b) "on", as installed, because BASE holds UP2 and 486. Default (b).
  - If (b), Tuesday drops the step 10 sentence.
  - With (a), set stamp `lab_held_jobs` to "off" and drop sheet steps 18-21.
- **Q-3b** Card tap in PART A: (a) "off". Default (a). "On" FAILs the precheck: the store holds no response key (DERIVED).
- **Q-4** PART A not READY: (a) Tuesday decides through ANSWER-1. Default (a).
- **Q-5** Card reader registration (PART C, never X465). Default: **(b) if a PART C tool is cut and selftested by Sat 22:00 and the VM-to-printer SOAP reach is measured; otherwise (a)**: card tap is not live, sheet steps C1/C2 are dropped, and he gets a board line before the window.
  - **Who:** a separate seat with its own kit and a new tool cut, under the agent login. It is covered by grant line 23 (Tuesday's reading); if Tuesday wants him asked, a card for Kam instead.
  - **When:** Sunday, after PART A READY and before 12:45.
  - **Against what:** the M577, through the VM's device entry 0, by one run-command that:
    - stops the server;
    - runs `oxpd1-register-card-reader --serial <entry 0> --action-target https://printsuite.mock.datasec-rd.com/oxpd1/agents/action --addressing 2004 --execute` (2004 because the M577 answered 2004/08 with 200 and 2005/08 with 400, RELAYED history.md:611);
    - adds the two card tap members;
    - then one restart.
  - **What it writes:** as MEASURED above.
  - **Needed and not yet available:**
    - `card_tap_agent_id`. The only recorded authentication agent id is X233's `33ece68e-1b3a-42d6-a1fa-93bda4ad0abf` ("Datasec X233 agent", 2026-12-03, its unregister not run). Whether it is still on the M577 is UNMEASURED.
    - The VM device entry's host and whether the VM reaches the printer's SOAP port: UNMEASURED. Mac azbridge is `-L` only.
- **Q-6** First-trigger record (card 1212 = a). Default: (a) only if it lands with PART C; otherwise (c), and he is told before the window.
  - (a) A lab-only code change that adds two fixed words (scheme class, signature present yes/no) to the action route's line, plus one container log read after his first tap. That read needs the forwarder DOWN, an az read, then UP.
  - (b) The status only.
  - (c) None: UNMEASURED.
- **Q-7** Close on his word: (a). Default (a).

## STEP SHEET (`2026-12-12_B3135_STEP-SHEET.md`)
- It keeps B3048's 26 steps.
- Step 16 has lost its X464 marker, because X464 is DONE.
- UP steps 18-21 are conditional on Q-3, which defaults to on. The PR tags were corrected to 305/306/300.
- **Card tap:** step **C1** sits before Step 1, so a fix and restart fit inside the window as card 1212 = a says. C1 is the first tap. Then he waits for `C2 GO` while he carries on with sign-in.
- Step **C2** sits after step 23. Both are "only if PART C READY".
- No words are put in his mouth. The C1 text says what is MEASURED: this lab build does not sign anyone in by card. The source is `CardTapWiring.cs:80`: "nothing here signs a person in".
- In the kit, W3a sits at C1 (the seat's FIRST TRIGGER section).

## STAMP SLOTS PRE-FILLABLE (Tuesday re-measures)
- **S2:** BASE ea74931e...; check-runs 8, all success (11:11:06); compare 39/0/214; build inputs csproj 3, lock 5, slnx 1, no Dockerfile or packaging; `<sha12>` ea74931e7177.
- **S3:** keep 1-26, and C1/C2 only with Q-5 (b). Drop the step 10 sentence (Q-3 b).
- **S4:** never beside X440, X454, X464, any PART C seat or any forwarder seat.
- **S6:** the defaults above. stamp3135.json as installed.
- **S7:** the table and last lines above, plus `<W>` `8a3a1346...`, `<AZB>` `be57da39...`, `<ROOT>` `650c9e06...` (RELAYED from B3048, not re-hashed by me).
- **S8:** claude-opus-5-5.
- **S1:** grant rows at lines 19, 21 and 23.

## FOR TUESDAY
- **1.** Before the stamp, tell Kam that card tap on Sunday needs PART C (the verb registers two agents on his printer). Without it, the 1212 = a first-trigger check cannot happen. Even with it, the scheme is invisible unless Q-6 (a) lands.
- **2.** The kit is 15347 B, at the upper edge of the guide.
- **3.** `kit-tools-x465b` gets past PART A with the tap off only, by design. The tap-on mode exists so that a PART C tool can reuse its member set and refusals. It is not usable from X440's before state.

DRAFT B3135: DONE
