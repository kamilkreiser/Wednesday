From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is seat X319 (commission B2737, kit B2737A).** On an OXPd 1.x panel the user signs in with Microsoft's device code on their phone: the panel shows a QR of Microsoft's address, the address and the code in large text, and moves on to Apps when the phone sign-in ends. **You build the smallest slice the product owner can test at the M577:** press Datasec, see the phone page, sign in on the phone, the panel reaches Apps. Every file, folder and branch of yours carries `X319`, `x319` or `b2737a-x319`. **No history.md entry, even at wrap: STATUS only.**

**Never write, in STATUS or anywhere, that the phone sign-in works on the M577 or with Microsoft Entra.** Nothing of it has run on a printer or a tenant; every cell runs against fakes on 127.0.0.1.

You never start azbridge, never touch the M577 or its address, never run `az`, never open a browser; nothing deploys, prints or sends mail. No Jira call. No records file.

Marks as in every OXPd kit (MEASURED = sidecar `.measured`).

Drafted 2026-12-07 by a read-only drafter (Opus 5.5) for Tuesday s464; scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s464/d2737`. **The drafter RAN:** `gh api` GET of main's sha and tree and of eight source files; a blob-hash check of the earlier drafter's 30 copies (30 of 30 equal at `c3f26116`); greps of CLARIFICATIONS, the architecture, X317's STATUS and HP's browser specification (NAS copy); a read of two Microsoft pages and HP's M577 readme. **NOT run:** a clone, build, compile, test, mutant, commit, push, device, tenant or Azure call. **Unlike X316's kit, no edit is frozen: you write the code, to the design note.**

**THE DESIGN is `<briefs>/2026-12-07_B2737_DESIGN-NOTE.md` (read whole; R1).** Sections 2 to 8 are the specification; a place where the code you read differs from a line the note cites is `STOPPED: NEEDS TUESDAY source differs: <what>`.

**BASE is main `c3f26116536ebd5d8694cb851a4b4812f2336fe1`** (MEASURED by the drafter's GET on 2026-12-07), or the later main Stamp S2 names. ONE branch `b2737a/x319-phone-signin` from BASE, ONE commit, push only that branch; Tuesday opens and lands the pull request (`<project>/CLAUDE.md`, "Tuesday lands a pull request by SQUASH").

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`); `<project>/2_Project_Files` READ ONLY. `<lane>` = `<project>/.tools/b2737a-x319`; `<clone>` = `<lane>/clone`. `<briefs>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. **Never `cd`; absolute single-quoted paths; zsh: never an unquoted word starting with `=`; never send stderr to /dev/null.**

model: **claude-opus-5-5** (`<project>/CLAUDE.md:7`). Gate: **ONE G1, class security. NO GO 0 of 2: round 1 of 2.**

## THE AUTHORITY
- **The product owner's ruling** (live board 2026-12-07, verbatim): 11:34 "Thank you for the flow. It would be better if we displayed a QR code and the address. This is acceptable."; 11:35:04 "is there no way to make it work on the printer?", 11:35:39 "in the old browser I mean" (Tuesday answered: not safely). It supersedes, for older printers only, C-143 item 5 (CLARIFICATIONS:2010) and the user half of C-234 (:3076). Its C-entry is owed by a records pass, not by you.
- **Token custody** stays as written (C-282, :3526): the refresh token is held by the broker exactly as the redirect sign-in holds it. No new store.
- The design's choices and every Question's default are Tuesday's (stamped at S4), not the product owner's, except where K-answers in S4 name his tap.

## THE SLICE (what "done" is)
1. `POST /panel/entry` with no token, a device in the table and its panel key (today's start branch, `PanelRoutes.cs:90-99`): for a device whose `UserSignIn` is `Phone` (absent = `Phone`), start a user device-code sign-in instead of the redirect; 303 to `GET /panel/hub/phone` with a host-only binder cookie. `Panel` keeps today's `PanelSignInRoutes.StartAsync` unchanged.
2. `GET /panel/hub/phone`: Waiting draws the page (address, code, QR `<img>`, Continue link, meta refresh 5 s, the keep-alive script while before `ExpiresAt`); Done opens the broker and panel session as `PanelSignIn.cs:325-361` and goes to `/panel/apps`; Declined / Expired / Refused draw an error page with a start-again route.
3. `GET /panel/hub/phone/qr`: PNG of the binder's own `verification_uri`, only when its host is on the K4 list; else 404.
4. `GET /panel/hub/phone.js`: the ES5 keep-alive: `if (window.OXPd && OXPd.resetUIInactivityTimer) { OXPd.resetUIInactivityTimer(); }` on load. No `let`, `const`, arrow, `Promise` or `fetch` anywhere in it.
5. Resume: an entry POST carrying a live binder for the same device takes that entry over instead of starting another.

## THE OWNED PATHS (as a property)
`git diff --name-status --no-renames <BASE>` lists exactly these, with this letter:
- A `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeUserSignIn.cs` (public; scope text `EntraOptions.Scope`; answer must hold access, refresh and id token; `IdTokenReader.Read(..., null)`; returns `EntraUserGrant`)
- M `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeSignIn.cs` (internal sharing only: NO public member added, removed or changed; the admin path's behaviour unchanged)
- M `src/Datasec.Suite.Identity.Entra/DeviceCode/README.md`
- A `src/Datasec.Suite.Panel/Hub/QrCode.cs`, A `src/Datasec.Suite.Panel/Hub/QrPng.cs`, A `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`
- M `src/Datasec.Suite.Panel/Hub/HubPaths.cs`, M `src/Datasec.Suite.Panel/Hub/HubStrings.cs`, M `src/Datasec.Suite.Panel/Hub/README.md` (amend line 45 "No QR code, no device code ...")
- A `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`
- M `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` (EntryAsync's start branch only), M `src/Datasec.Suite.Server/Panel/PanelDevices.cs` (the optional `UserSignIn`), M `src/Datasec.Suite.Server/ServerHost.cs` (one singleton, three `MapGet`), M `src/Datasec.Suite.Server/README.md`
- A `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/DeviceCodeUserTests.cs`, A `tests/Datasec.Suite.Panel.Hub.Tests/QrCodeTests.cs`, A `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, A `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`
**STOP list:** any other path; any csproj, `Directory.Packages.props`, lock file, slnx, `build/**`, `.github/**`, `deploy/**`, `contracts/**`; any package (K3 default: none); `PanelSignIn.cs`, `EntraSignIn.cs`, `EntraTokenRefresher.cs`, `DeviceCodeGrant.cs`, `DeviceCodeOptions.cs`.

## THE TESTS (each named in STATUS with its result; none is frozen)
- **Entra (fakes as `DeviceCodeFakes.cs`):** U01 the start form holds `client_id` and the full scope text, no `client_secret`, no `client_assertion`, no Authorization header; U02 a 200 poll with access, refresh and a passing id token yields a grant with the id token's `oid`; U03 no refresh token is `AnswerInvalid`; U04 no id token, or one of another tenant or audience, is refused; U05 declined, expired, other word as the admin path; U06 no message or `ToString` holds a code, token or address. **The landed admin `DeviceCodeTests` stay green, unchanged.**
- **QR:** Q01 Reed-Solomon codewords for the 1-M data codewords of ISO/IEC 18004 Annex I equal the standard's listed EC codewords (copy the bytes from the standard into the test with its clause; if you cannot cite the clause, STOP); Q02 format bits for each level and mask equal the standard's table; Q03 finder, timing and dark module placed; Q04 an in-test byte-mode reader recovers `https://microsoft.com/devicelogin` from the matrix; Q05 the PNG starts with the PNG signature, its CRCs check, IHDR size = (modules + 8) x scale. **Q04 is circular: the real decode check is the product owner's phone at the M577 (NOT RUN by you).**
- **Page:** P01 waiting page holds the address and code as text, the `<img>`, the refresh meta, the script tag; P02 the page and `phone.js` hold no `let `, `const `, `=>`, `Promise`, `fetch`; P03 no script tag at or after `ExpiresAt`; P04 HTML-escaped code and address.
- **Server cells (fakes on 127.0.0.1):** C01 `Phone` device: entry POST answers 303 to `/panel/hub/phone` with the binder cookie (`__Host-` prefix, Secure, HttpOnly, SameSite=Lax, Max-Age=900); C02 absent `UserSignIn` behaves as `Phone`; C03 `Panel` still answers today's 302 to Microsoft (the landed cells stay green); C04 page without binder or with a wrong binder: 403 SignInAgain, nothing started; C05 fake grant arrives, next GET sets the panel cookie, clears the binder, goes to `/panel/apps`, one broker sign-in; C06 declined, expired, refused pages; C07 QR route 404 for an address off the K4 list and without a binder; C08 resume: second entry POST with the live binder starts no second device code; C09 held-entry bound answers 503 TryLater; C10 no log line, page or exception holds the user code, device code or a token (scan).
- **Mutants (you write them, each a one-line revert you prove kills a cell):** M1 drop the binder comparison (C04 must fail); M2 always serve the script (P03); M3 accept an id token of another tenant (U04).

## PRIOR WORK (Step 1, each with a positive control)
(a) `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2737a --jq length` is 0 (control `heads/b27` not 0). (b) `git -C '<clone>' grep -c -i -F 'resetUIInactivityTimer' HEAD -- src` prints nothing, rc 1 (control: `-F 'PanelSignInFlow'` prints rows). (c) `grep -c -i -F 'X319'` over `<project>/5_Project_History/history.md`, `BACKLOG.md`, `CLARIFICATIONS.md` and the `Briefs/` names: 0 (control `OXPd` at least 1). Work already on main is `STOPPED: NEEDS TUESDAY already on main: <what>`.

## REFUSE AT ONCE (Step 0, before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot unfilled (four underscores in your Step-0 copy), or the last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- A pane named `OXPd2` that is not yours or not allowed by S3, or two `Datasec/OXPd2-X319`.
- PRIOR WORK (a) not 0; `<lane>` exists with no HANDOVER of yours.
- `gh` not logged in under `<project>/4_Credentials/.gh-config`; `.tools/dotnet/dotnet --version` not 10.0.404; less than 25 GiB free; `core.sshCommand`, `user.name` or `user.email` missing in `<repo>`.
- S4 does not answer K1 to K6. Load, a held heavy slot or a moved main is NOT a refuse.

## THE WORK
0. STATUS `<project>/1_Project_Definition/Briefs/2026-12-07_B2737A_X319_STATUS.md`, first line `PROGRESS B2737A-X319: PENDING` within 5 minutes; REFUSE AT ONCE; copy this kit and the design note into `Briefs/` (`cp -n`, `cmp`, sha256).
1. Lane, clone (the gate tools named at S7), branch from S2, PRIOR WORK; BASE's locked restore, build (`0 Warning(s)`, `0 Error(s)`) and the four touched test projects whole; record each `Total:`.
2. Read R1 to R6; write `<lane>/scratch/predictions.txt` before any change.
3. Tests first, red on BASE (compile errors count as red only for the new types; say which).
4. The product, green: build 0 warnings; the four test projects; the three mutants killed and undone (hash the files before and after).
5. The chain as the newest OXPd kit (X316's Step 6 forms, `CI=true`, `--locked-mode`, `-p:NuGetAudit=false`): whole solution `failed: 0`; the four publish legs and `release_guard.py` (file counts may change by the added files: print BASE's and yours and the arithmetic); `unittest` under `build/tests`; `repo_rules.py .`.
6. CHECKS: `gitleaks git --staged` with a planted-token control; the owned-paths property by program; an ES5 scan of every string the panel serves that you added (control: plant `=>` in a scratch copy, it fires).
7. ONE commit (repository identity only), MAIN MOVED (fetch; a landing on any owned path is `STOPPED: NEEDS TUESDAY main moved under <path>`; else rebase, any conflict aborts and stops), push by sha, `compare` ahead 1 behind 0, the hosted run (numbers re-derived from the push run of the main you are on; a red hosted job is a STOP, never re-run).
8. CONTEXT BAND: at about 75% stop at a safe boundary and write `..._X319_HANDOVER.md`.
9. LAST LINE exactly one of: `READY B2737A-X319: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2737A-X319: next <step> | done <steps>`.

## THE READ LIST
R1 the design note (whole). R2 `DeviceCode/README.md` and its six files. R3 `PanelSignIn.cs`, `PanelRoutes.cs` lines 37-130 and 800-868. R4 `EntraSignIn.cs`, `EntraUserGrant.cs`, `IdTokenReader.cs`, `EntraOptions.cs`. R5 `Hub/` (all), `PanelFrame.cs`, `PanelAssets.cs`, `ServerHost.cs` lines 95-110 and 190-210, `PanelDevices.cs`. R6 X316's kit Steps 6 to 8 for the command forms only. Not `Source_Documents/`.

## STANDING LINES
No message to any human, no mail, no Jira. Never skip a failure. Never delete: MOVE to `<lane>/_quarantine/`. Every count with a positive control by `/usr/bin/grep -i`. No B-number, seat id or person's name in repository text. No package, csproj, lock file, `InternalsVisibleTo` or `FLOOR` change. No token, code or user name is stored, logged or printed by you or by the code. **Nothing is deployed: the M577 test is a later lane (deploy seat + a printer window with the product owner).**

## OUTSIDE THE FRAME (name each in STATUS; no cell)
(i) Entra's real answers to the user device-code start and poll, and whether it sends an id token and a refresh token; (ii) whether the confidential refresher redeems that refresh token (K2); (iii) whether the M577 follows the meta refresh, keeps the binder cookie across Home, exposes `window.OXPd.resetUIInactivityTimer`, and renders the PNG; (iv) whether a phone decodes the QR; (v) a tenant whose Conditional Access blocks device code.

## FOR RECORDS (RELAYED into STATUS)
- The ruling of 2026-12-07 11:34-11:35 needs a C-entry; the Hub README rule on QR and device code is amended by this lane; owed item 302 (admin-only fence) is changed in meaning: device code now serves users on `Phone` devices too.

## FOR TUESDAY
- **THE G1 BRIEF (security, round 1 of 2):** read `<BASE>..<head>` whole. Ask: does any route draw a code, QR or address without the binder and the panel-key start; does any path log or echo a code or token; is the keep-alive bounded by `ExpiresAt`; is the id token checked for tenant and audience; does the admin device-code path behave exactly as before; does the PNG route draw only K4 hosts; is every panel string ES5.
- **The test at the M577 is a separate lane:** a test-server deploy of the landed main, then one press with the product owner (press Datasec, scan, sign in, Apps), measuring section 5's three UNMEASURED points.

## Questions with defaults (none STOP-class; defaults are built above)
- **K1** per-device `UserSignIn`, absent = `Phone` (default). Alt: every OXPd 1.x device, no setting.
- **K2** "allow public client flows" on the existing user registration (default; an admin action on the tenant, NOT this seat's). Alt: a separate public registration (a new setting; re-draft).
- **K3** hand-written QR encoder and PNG writer, no package (default). Alt: QRCoder (lock files, release guard; re-draft).
- **K4** QR hosts `microsoft.com`, `www.microsoft.com`, `login.microsoftonline.com`, `login.microsoftonline.us`, `microsoft.us` (default).
- **K5** the phone page lands in the existing hub style before its v2 design (C-143 item 9, Gate B) (default yes).
- **K6** the printer's Inactivity Timeout stays 60 (default).
- **Q-7 (window):** READY by Step 0 + 240 minutes (default; this is a larger lane than X316).

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole): STAMPED 11:54 AEDT 2026-12-07 by Tuesday s464. Read whole by s464: this kit, its drafter report and the design note B2737. The product owner's ruling is quoted in THE AUTHORITY as he wrote it (live board 11:34, 11:35:04, 11:35:39).
- (S2) BASE (40 hex; its push run's total, rules, unit, floor; open pull requests; `matching-refs/heads/b2737a`): `c3f26116536ebd5d8694cb851a4b4812f2336fe1`, main read by GET by s464 (7 of 7 checks green, read by s463). Its push run's numbers: RELAYED from gate B2733's derivation, total 5342 and rules 1136; unit and floor NOT read at the stamp: re-derive all four from that push run (hosted3.py) before Step 7. Open pull requests: 0. matching-refs/heads/b2737a 0 (control heads/b27 13). A landing of seat X320's change (item 394, `src/Datasec.Suite.Panel/Apps/Common/Options/**` and its tests, no shared path with yours) may move main while you build: a named MAIN MOVED, not a STOP.
- (S3) PANES (live panes allowed beside this one; `<lane>` absent; heavy-slots): allowed beside you: `Datasec/OXPd2-X320` (item 394, the options screens: disjoint paths) and any `Datasec/OXPd2-R*` records seat, and `Datasec/OXPd2-X321` (the printer clock: no repository path). `<lane>` absent at the stamp. heavy-slots reads 2.
- (S4) K-ANSWERS (K1 to K6 and Q-7, each with whose answer: the product owner's tap or Tuesday's default): K1 default (Tuesday's): per-device `UserSignIn`, absent = `Phone`. K2: NOT this seat's in any case; the tenant switch is on the product owner's open card `datasec-oxpd-public-client-flows-1207`; build and test against fakes. K3 default (Tuesday's): hand-written encoder and PNG, no package. K4 default (Tuesday's). K5: on the product owner's open card `datasec-oxpd-phone-signin-gate-b-1207`; its default lets you BUILD and push the branch; Tuesday does not land it until he answers. K6 default (Tuesday's): 60 stays. Q-7 default: READY by Step 0 + 240 minutes.
- (S5) MODEL-AND-LEVEL (model id, routing row, level; port block): `claude-opus-5-5`, routing row C2 and `<project>/CLAUDE.md` line 7; BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR inside the launch quotes; port block none (fakes on 127.0.0.1, ports chosen by the test host).
- (S6) HARD-STOP (latest start; READY; push by; hard stop): latest start 13:00 AEDT; push by Step 0 + 210 minutes; READY by Step 0 + 240 minutes; HARD STOP 17:30 AEDT, 2026-12-07.
- (S7) GATE TOOLS (the tool folder `<src>` and the sha256 of each tool, incl. `heavy.py`): `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730c/seat-tools` (READ and COPY only), from seat X316's lane: clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; run_step.py ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278; words.py 6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27 (each hashed by Tuesday at the stamp). Use them as X316's kit Steps 1 and 5 to 8 use them (its kit: `<briefs>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md`, read for command forms only).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X319 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2737A_SEAT-X319_oxpd2-older-printer-phone-signin.md'"` (added by Tuesday at the stamp; the drafted kit had no launch line).

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s464, 11:54 AEDT 2026-12-07
