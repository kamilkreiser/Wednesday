From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail, nothing on the board: Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X327 (commission B2750, kit B2750A): ONE switch, "allow public client flows", turned ON on the TEST app registration `OXPd Test Server`, under the PRODUCT OWNER's STORED datasec-rd sign-in.** The same switch as X324 (kit B2747A), which STOPPED: the agent login got `Insufficient privileges` at the read. No history.md entry.

Authority: card `datasec-oxpd-public-client-switch-signin-1207` = b, "An agent uses my stored sign-in, this switch only" (live board 17:48:01). Grant row "this switch only" in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`, scope word for word: "One read (`az ad app show`), one change (`az ad app update --is-fallback-public-client true`), one read-back, on that appId only, under `<OXPd_2>/4_Credentials/.azure` (his stored sign-in; `az account show` first, the datasec-rd tenant ec01829b). NOT covered: any other registration or property, any secret, redirect or permission change, any other az call, keeping the login for later work." **The grant is SPENT when this kit runs or stops.**

Drafted 17:50-18:05 AEDT 2026-12-07 by a read-only drafter (Opus 5.5) for Tuesday s465. MEASURED = sidecar `.measured`. **The drafter ran no az command.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<lane>` = `<project>/.tools/b2750a-x327` (new). `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<gate>` = `<project>/.tools/b2730a-x314/gate` (READ ONLY). `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s465/d2750/tool` (READ ONLY). Never `cd`; absolute single-quoted paths (`!`); never send stderr to /dev/null; never delete. model **claude-opus-5-5**.

## THE FACTS
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`, subscription `a6b8fe11-d1b5-4293-8727-b34aba08a705` (`<gate>/dep2339.py:86-87`, MEASURED). Registration appId `07ae7bd7-6179-46fa-9a69-b523a9e7b625`, `OXPd Test Server` (`vm2729.py:128`, MEASURED; X238 STATUS :43, RELAYED).
- **Identity: `AZURE_CONFIG_DIR` = `<project>/4_Credentials/.azure`** (`dep2339.py:78` `CFG["owner"]`, MEASURED). X238 used it on 2026-12-05 21:34 with no sign-in asked: `IDENTITY owner PASS` on tenantId, subscription and "user is a user account of the datasec-rd.com domain (name masked)" (X238 STATUS, RELAYED). No expiry was met then; whether the refresh token still holds today is UNMEASURED.
- `isFallbackPublicClient` before: UNMEASURED (X324 was refused at the read).
- **You never run `az login`, a service-principal login or `az logout`.** It is his login, not the lane's: it stays as it is.

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot unfilled (four underscores), or the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- A live pane `Datasec/OXPd2-X327` beside yours, or any process running `az` (`pgrep -fl az`, read the lines).
- `<lane>` exists; `<gate>/dep2339.py` sha256 not S5; `<src>/x327.py` or `<src>/fake/az` sha256 not S7.

## THE TOOL (`<lane>/x327.py`, written and selftested by the drafter, 126 lines)
x324.py with these changes only: the identity is `dep.CFG["owner"]` (the real-mode guard refuses any other folder, and the agent folder `.azure-oxpd2-sp` by name); no `login` or `logout` subcommand, and `login`/`logout` are hard-coded refusals; az runs with stdin closed and a 120 s timeout, so it can never prompt; a stderr naming `az login`, `AADSTS`, interactive, multi-factor, `MFA`, expired or device code prints `SIGNIN: STORED SIGN-IN NOT USABLE` and exits 8; `acct` runs `identity_ok(..., "owner", ...)` and prints `SIGNED-IN: user type <type> | tenant <tenantId>` (never the name, never a token; the saved account JSON has the name masked); `read <label>` also saves `read-<label>.json`; new `check <before> <after>`. Kept: the one appId, the one property, `ATTEMPT` before ONE write, the read gate before the write, every hard-coded refusal (`credential`, `owner`, `permission`, `delete`, `role`, any other `--id` or update flag). Exit 9 = `AUTHZ: REFUSED BY AZURE`.

## THE WORK
0. STATUS `<briefs>/2026-12-07_B2750A_X327_STATUS.md`, first line `PROGRESS B2750A-X327: PENDING` within 5 minutes; REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`, sha256).
1. `mkdir -p '<lane>/fake'`; `cp -n` `<src>/x327.py` to `<lane>/x327.py` and `<src>/fake/az` to `<lane>/fake/az` (one file per call); sha256 each equals S7. `TMPDIR=<a scratch folder of yours outside the project> python3 -I '<lane>/x327.py' --selftest`: last line `SELFTEST: 52 of 52 PASS` (MEASURED at the drafter). Any FAIL: STOP.
2. `python3 -I '<lane>/x327.py' acct acct-1`. Copy the SIGNED-IN line and the three rows into STATUS. Exit 8, or any az prompt for a login, a code or MFA: STOP at once, last line `STOPPED: NEEDS TUESDAY stored sign-in expired`. Exit 1 (not the datasec-rd tenant ec01829b, not a datasec-rd.com user): `STOPPED: NEEDS TUESDAY owner identity failed <rows>`. You never sign in.
3. **Before:** `read before`. JSON into STATUS. Exit 8: as Step 2. Exit 9: Step 7 (`read`). Already `true`: no write; last line `READY B2750A-X327: ALREADY ON, no change | owner stored sign-in | A$0`.
4. **The ONE change:** `write`. Exit 8 or 9: Step 7 (`write`). Never retry, never another identity, never another flag.
5. **After:** `read after`, then `check before after`: must print `CHECK: PASS`. Else `STOPPED: NEEDS TUESDAY after-read <value>`.
6. STATUS: before and after JSON; times AEDT from `date` in the same command; the tool's sha256; `pgrep -fl az` after (no az left); the FOR TUESDAY lines. No `az logout`. LAST LINE `READY B2750A-X327: isFallbackPublicClient <before> -> true on OXPd Test Server (07ae7bd7) | owner stored sign-in, kept | A$0`.
7. **STOP on authorization:** STATUS records the az error line (no token), which step, and that nothing was changed (at `write`, the after-read if a read works). LAST LINE `STOPPED: NEEDS TUESDAY owner sign-in refused at <read|write>`.

## FOR TUESDAY (the seat fills these into STATUS)
- **Board line:** `OXPd test tenant: "allow public client flows" on the test app registration OXPd Test Server (07ae7bd7...) changed <before> -> true at <HH:MM> AEDT, by an agent under the product owner's stored datasec-rd sign-in, for the phone sign-in test; A$0`
- **Undo:** under the same sign-in and identity check, `az ad app update --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --is-fallback-public-client false`, then the read (Tuesday's word; a new grant).

## STANDING LINES
One read, one write, one read-back, one registration, one identity. Nothing on the printer, VM, vault, server settings or repository. The grant is spent at READY or STOPPED.

## Stamp
- (S1) STAMPED 17:53 AEDT 2026-12-07 by Tuesday s465; read whole by Tuesday: this kit (Read tool), the drafter report, and x327.py (126 lines, Read tool: guard allows exactly READ, WRITE, ACCT; hard refusals; ATTEMPT before one write; stdin closed, 120 s timeout; exit 8 on a sign-in prompt).
- (S2) CARD: status ruled, choice='b', ruled_ts=2026-12-07T17:48:21+11:00 (store, read 17:52); his board row 17:48:01. Grant row: EXPIRING-GRANTS line 9, written by s465, scope as quoted above.
- (S3) PANES: 0 OXPd panes at 17:52 (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, control: `tuesday` listed); `pgrep -fl ' az '` printed nothing at 17:51. Seats X325/X326 (another lane, not yet launched) may start beside you; they make no az call under the owner folder. Any az process under `.azure` that is not yours: STOP.
- (S4) MODEL: claude-opus-5-5 -- OXPd CLAUDE.md:7 Opus for every agent -- level opus.
- (S5) GATE MODULE: d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40 (re-hashed by Tuesday 17:51, equal).
- (S6) LATEST START 18:30 AEDT 2026-12-07; READY by 19:00; HARD STOP 19:15 AEDT 2026-12-07.
- (S7) TOOL: x327.py 7554dc24b1544110a4f1c9a47988136f01fe9c5c10beff1281bcc485017d7fd7, fake/az 1435b445cecffdbb31cbb964305c642cc55d727ba3d6a8f312a9f8b668d0cbe4 (re-hashed by Tuesday, equal); selftest re-run by Tuesday outside the project rc 0 `SELFTEST: 52 of 52 PASS`.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X327 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2750A_SEAT-X327_oxpd2-public-client-switch-owner-signin.md'"`

READ-WHOLE-BY-TUESDAY: DONE s465
