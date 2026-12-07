From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail, nothing on the board: Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X324 (commission B2747, kit B2747A): ONE switch, "allow public client flows", turned ON on the TEST app registration `OXPd Test Server` in the test tenant, by the OXPd agent login only.** No history.md entry.

Authority: the product owner's tap, live board 2026-12-07 16:39:19, card `datasec-oxpd-public-client-flows-1207` = a, "Turn it on, test registration"; its detail: "One switch on the existing test registration, done by an agent, posted on the board." Under the grant `OXPd EMULATED CLIENT ENVIRONMENT` (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`): the OXPd project's OWN identity and AZURE_CONFIG_DIR, `az account show` before every az call, an authorization error reported and never worked round. Not production, not a customer tenant. Why: the phone (device-code) sign-in sends no client secret, so the registration must allow public client flows (design note B2737 section 2, RELAYED).

Marks as in every OXPd kit (MEASURED = sidecar `.measured`). Drafted 17:28-17:35 AEDT 2026-12-07 by a read-only drafter (Opus 5.5) for Tuesday s464. **The drafter ran no az command and no Graph call.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<lane>` = `<project>/.tools/b2747a-x324` (new). `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<gate>` = `<project>/.tools/b2730a-x314/gate` (READ ONLY). Never `cd`; absolute single-quoted paths (`!`); zsh: no unquoted word starting with `=`; never send stderr to /dev/null. model **claude-opus-5-5**.

## THE FACTS
- **Tenant** `ec01829b-fdcb-4503-9834-eb2ffbd99169`, subscription `a6b8fe11-d1b5-4293-8727-b34aba08a705` (`<gate>/dep2339.py:86-87`, MEASURED).
- **The registration** (`<gate>/vm2729.py:128` holds `ENTRA_CLIENT = "07ae7bd7-6179-46fa-9a69-b523a9e7b625"`, MEASURED; the test server's `Suite__Entra__ClientId`, X237 STATUS :73, RELAYED): appId `07ae7bd7-6179-46fa-9a69-b523a9e7b625`, displayName `OXPd Test Server`, single tenant (X238 STATUS :43, RELAYED). `isFallbackPublicClient` before: UNMEASURED (the card says "off").
- **Agent login** = `AZURE_CONFIG_DIR` `<project>/4_Credentials/.azure-oxpd2-sp` (`dep2339.py:78` `CFG["agent"]`, MEASURED). Its login is made by `dep2339.read_sp` + `run_with_tty_secret` (secret on az's own prompt, never on argv), checked by `dep2339.identity_ok(raw, "agent", appId)`: tenant, subscription, servicePrincipal named the login file's appId (`dep2339.py:552-576`, MEASURED).
- **Who changed this registration before:** X238 made its redirect and secret under the PRODUCT OWNER's sign-in (`4_Credentials/.azure`), not the agent login (X238 STATUS :51, :56, RELAYED). No record gives the agent login a Graph permission or ownership of the registration. PREDICTED (DERIVED, UNMEASURED): the agent's read or write is refused (`Insufficient privileges` / `Authorization_RequestDenied`). That is the boundary working: STOP. **Never use `4_Credentials/.azure` (the owner's sign-in) in this kit.**

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot unfilled (four underscores), or the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- A live pane `Datasec/OXPd2-X324` beside yours, or any other pane or process running `az` under `.azure-oxpd2-sp` (`pgrep -fl az`, read the lines).
- `<lane>` exists; `<gate>/dep2339.py` sha256 not the S5 value.

## THE TOOL (`<lane>/x324.py`, you write it; under 120 lines)
Loads `<gate>/dep2339.py` by path after a sha256 check (S5), as `vm2729.py:56-57` does. Every az call runs `dep.AZ` with `dep.env_for(dep.CFG["agent"])`. Subcommands, each saving `<lane>/logs/<label>.{argv,out,err,rc}` and printing rc and byte counts:
- `login`: `read_sp(dep.SPFILE)`, refuse if its tenant is not the pinned one, then `az login --service-principal --username <appId> --tenant <tenant> --output json` via `run_with_tty_secret`; the secret masked from every saved file (`dep.mask`); one login per lane.
- `acct <label>`: `az account show --output json`, then `identity_ok(..., "agent", appId)`; prints `IDENTITY: PASS` or `IDENTITY: FAIL` (exit 1). **Every other az subcommand runs `acct` first itself and refuses on FAIL.**
- `read <label>`: `az ad app show --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --query "{appId:appId, isFallbackPublicClient:isFallbackPublicClient, displayName:displayName}" --output json`.
- `write`: refuses unless the last `read` answered displayName `OXPd Test Server` and `isFallbackPublicClient` not true; records `ATTEMPT` before sending; ONE attempt per lane; `az ad app update --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --is-fallback-public-client true`.
- `logout`: `az logout` under the agent folder only, then `az account show` must fail.
- Anything else, or a stderr naming `Authorization`, `Insufficient privileges`, `Forbidden` or `403`: prints `AUTHZ: REFUSED BY AZURE` and exits 9. **Hard-coded refusals:** any `--id` but the one appId, any other `ad app update` flag, `credential`, `owner`, `permission`, `delete`, `role`, the owner folder `.azure`.
- `--selftest` on a fake az (a script in `<lane>/fake/`): fire and refuse paths for each rule above, last line `SELFTEST: <n> of <n> PASS`.

## THE WORK
0. STATUS `<briefs>/2026-12-07_B2747A_X324_STATUS.md`, first line `PROGRESS B2747A-X324: PENDING` within 5 minutes; REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`, sha256).
1. Write the tool; `--selftest` all PASS; record its sha256.
2. `login`, then `acct acct-1`. FAIL: `logout`, `STOPPED: NEEDS TUESDAY the agent identity failed <rows>`.
3. **Before:** `read before`. Copy the JSON into STATUS. Exit 9: `logout`, then STOP (Step 7, `read`). Already `true`: no write; `logout`; last line `READY B2747A-X324: ALREADY ON, no change`.
4. **The ONE change:** `write`. Exit 9: nothing changed by you; `logout`; STOP (Step 7, `write`). Never retry, never another identity, never another flag.
5. **After:** `read after`: `isFallbackPublicClient` must be `true`, appId and displayName equal before. Else `logout`; `STOPPED: NEEDS TUESDAY after-read <value>`.
6. `logout`. STATUS: before and after JSON; times AEDT from `date` in the same command; the tool's sha256; the board and undo lines below. LAST LINE `READY B2747A-X324: isFallbackPublicClient false -> true on OXPd Test Server (07ae7bd7) | agent login | A$0`.
7. **STOP on authorization:** STATUS records the az error line (no token, no secret), which step, and that nothing was changed (or, at `write`, the after-read if a read works). LAST LINE `STOPPED: NEEDS TUESDAY agent login refused at <read|write>; the switch needs the product owner's sign-in`. Tuesday then cards him a click-path. You never use his sign-in.

## FOR TUESDAY (the seat copies these into STATUS)
- **Board line:** `OXPd test tenant: "allow public client flows" turned on for the test app registration OXPd Test Server (07ae7bd7...), by the OXPd agent login, for the phone sign-in test; A$0`
- **Undo:** under the same identity checks, `az ad app update --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --is-fallback-public-client false`, then the read.

## STANDING LINES
One write, one registration, one identity. Nothing on the printer, VM, vault, server settings or repository.

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole): STAMPED 17:31 AEDT 2026-12-07 by Tuesday s464. Read whole: this kit and its drafter report.
- (S2) CARD (the ruling read by `decision_queue.sh show`, its choice and ruled_ts; the X323 words of 16:39 reconciled): card datasec-oxpd-public-client-flows-1207, read by `decision_queue.sh show` at the stamp: choice='a', ruled_ts 2026-12-07T16:40:00 (his tap on the board 16:39:19). His 16:39:18 words ("test is as a seperate app. Lets not change the existing app at them moment.") are about the printer button and its entry, now landed as a separate entry (PR 223, main f25abc4c); this switch is the registration change his own card asks for, and the redirect sign-in keeps sending its secret. Tuesday's reading: the kit runs. The agent login only; never his stored sign-in.
- (S3) PANES (no other OXPd pane using `.azure-oxpd2-sp`; heavy-slots): no OXPd pane open at the stamp (census 0); no `az` process printed by pgrep. heavy-slots not used by this kit.
- (S4) MODEL-AND-LEVEL (model id, routing row, level): `claude-opus-5-5`, routing row C2 and `<project>/CLAUDE.md` line 7; level opus.
- (S5) GATE MODULE (sha256 of `<gate>/dep2339.py`): d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40 (hashed by Tuesday at the stamp).
- (S6) HARD-STOP (latest start; READY by; hard stop): latest start 19:00 AEDT; READY by Step 0 + 45 minutes; HARD STOP 20:00 AEDT, 2026-12-07.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X324 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2747A_SEAT-X324_oxpd2-public-client-switch.md'"`

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s464, 17:31 AEDT 2026-12-07
