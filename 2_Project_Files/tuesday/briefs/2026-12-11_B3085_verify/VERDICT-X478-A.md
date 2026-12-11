# VERDICT X478 Reader A (B3085, G1 round 1, whole lane), kit B3068B, OXPd_2 flow-1 card pages

Reader A, model claude-opus-5-5. Started Fri 11 Dec 2026 20:13:24 AEDT (`date`); written 20:15 (`date` printed 20:15:03). Read only; this file is my one write. No build or test run by me: every run below is RELAYED from the seat's STATUS.

## Read whole
Commission B3085; commission B3075 (shape); kit `2026-12-11_B3068B_SEAT-X478_oxpd-flow1-card-pages.md` (73 lines, stamped, last line `READ-WHOLE-BY-TUESDAY: DONE`); its `.CHECK-RECEIPT.md` (B3073B PASS, 24 rows) and `.REBASE-RECEIPT.md` (B3078B, CORRECTIONS 3, carried in S2); rulings B3072 (lane B section = S4: Q1-Q4 (a), texts are drafts, screens PDF to the product owner before any host serves the pages); drafter report B3068 (61 lines); STATUS `<OXPd_2>/1_Project_Definition/Briefs/2026-12-11_B3068B_X478_STATUS.md` (last line `READY B3068B-X478: 76695fcf...`); `<OXPd_2>/CLAUDE.md`. No `2026-12-11_B3068B_X478_ANSWER-*.md` exists in Tuesday's briefs (`ls | grep X478_ANSWER`: no hit; the same `ls` listed the kit's other X478 files).

## Subject, by GET (GH_CONFIG_DIR = project's, `gh api -X GET`, 20:13:49)
- main `49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445` (unchanged since the seat's re-read).
- compare 49ed8c93...76695fcf: `ahead 1 behind 0 files 5`: `added CardSignIn/CardSignInPage.cs +90`, `added CardSignIn/CardSignInStrings.cs +99`, `added CardSignIn/README.md +39`, `modified States/README.md +4 -3`, `added tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs +189`. Equals the kit's OWNED PATHS (M SRM; A CSP, CSS, CSR, CST) exactly; nothing else.
- One commit, parent 49ed8c93; author and committer `kamil.kreiser@datasec.com.au` (the repo's configured identity; no override seen).
- `matching-refs/heads/b3068b`: one ref, `b3068b/x478-oxpd-flow1-card-pages 76695fcf...`.
- check-runs at 76695fcf: `windows completed success`, `linux completed success`, `secret-scan completed success`, `rules completed success`. No CodeQL run on a branch push (read on the PR).
- File reads: `git --no-optional-locks show 76695fcf:<path>` in the lane clone (read verbs only; clone HEAD = 76695fcf, `status --short` empty).

## 1. Diff against kit, S4 rulings (no ANSWER file exists)
- SPEC 1 (CSS): `internal enum CardSignInText` from 1, 21 members; `internal static class CardSignInStrings.Get`, default arm `ArgumentOutOfRangeException(nameof(key))`. All 21 texts compared one by one to kit SPEC 1: equal.
- SPEC 2a (`RenderLinked`): `_ = PanelShell.BodyClass(profile)` first (CSP:41); done tag from `StateRules.Tag(StateTag.Done)`; Compact and Standard/Large content strings match the kit's markup character for character (CSP:43-50); steps through `HubFrame.Step` with PLAIN text (Step encodes, HubFrame.cs:50-51); title `PanelHtml.Text(LinkedTitle)` (HubFrame.Render takes an encoded title, HubFrame.cs:15,19); footer left `string.Empty`, right `StateRules.Button(new StateAction(Continue, PanelPaths.Apps), true)` with the PLAIN label (Button encodes, StateAction.cs:54). Correct: an encoded label would double-encode.
- SPEC 2b (`RenderRefused`): the switch on `refusal` runs first, default `ArgumentOutOfRangeException(nameof(refusal))` (CSP:62-71); then `StatePage.Render(profile, StateKind.BadgeUnknown, StateStrings.Get(StateText.SignInApp), detail, null, new StateAction(StartAgain, HubPaths.Prompt))` (CSP:72-78); `StatePage.Render` reads the profile first (StatePage.cs, `PanelShell.BodyClass` before anything). The six five-tuples equal kit SPEC 2b row for row.
- Public surface: `CardSignInRefusal` (HeldByAnother = 1 .. Ambiguous) and `CardSignInPage` with two public methods; private helpers `Text`, `Detail` only. No public member takes a string; no static writable field in the namespace.
- SPEC 3 (CSR): renders 2a and 2b; outcome per refusal (names checked against `src/Datasec.Suite.Identity/CardLookup.cs`: `AssociationInvalid` :13, `Ambiguous` :16, `CardLimitReached` :48, `ValueLimitReached` :51, `HeldByAnotherUser` :54; LinkingOff tied to the site setting at `Hub/LinkBadgePage.cs:8`); nothing serves it; phone-approve page left to the phone link (Q1); Limits: 480x272 fit and wording UNMEASURED, texts drafts (adds S4's "drafts", checker note N4). All required parts present.
- SPEC 4 (SRM): diff is exactly the kit's replacement text at SRM:40-42 (rewrapped; new lines 79/101/93 chars, file max 121 before and after) and `but the one above` -> `but the two above` at :54 (same width, 113). Nothing else in SRM.
- CELLS: CS01-CS06 present in class `Datasec.Suite.Panel.Tests.CardSignInPageTests`, `using Datasec.Suite.Panel.Scanning;`; each asserts what the kit names (CS01 7 checks incl. the head-before-ctx equality with `Link your badge` -> `Badge linked`; CS02 byte equality against `StatePage.Render` with literal texts, "Sign in", "Start again", "/panel/hub/sign-in"; CS03 the five throws; CS04 21, non-empty, ' '..'~', none of `<>&"'`, equal to `PanelHtml.Text`, distinct; CS05 exports, parameter types, property name words; CS06 pairwise distinct, each message on exactly one page). CS05 also pins the method NAMES (`RenderLinked`, `RenderRefused`): stricter than the kit, not contrary to it (Info).
- Changes none of kit/S4 names: NONE found.

## 2. Comments, READMEs and the commit message TRUE at the head
- CSP:6-31, 35-37, 55-58 doc comments: true (BodyClass first, refusal first then profile, Continue to apps, Start again to the prompt, nothing serves them).
- CSP enum docs: CardLimit "most badges and phones" true (`CsaLimits.cs:13` "one blob per card (and per phone)", `CardsPerUser` :17). HeldByAnother/ValueLimit/AssociationInvalid/Ambiguous match CardLookup.cs docs.
- CSS docs: true. CSR:3-6 (no project, no package, no token, no route; default build serves what it did): true (no csproj/Server file in the diff). CSR:10-13 step words equal `HubStrings.cs:235-237`; CSR:15 signed-out header (StatePage.cs:64 per kit, BadgeUnknown) true; CSR:28-29 true.
- SRM new text: true (the two callers exist at the head; "not served" true).
- Commit message (read by GET above): every sentence checked against the diff: true. Subject equals the kit's frozen subject. No seat id, B-number or person name (the seat's Step 6 regex run is relayed; my read of the message and the five files: no `X4nn`, `B3nnn`, `b3068`, `Kam`, `Tuesday`); the `Co-Authored-By: Claude Opus 5.5` trailer names a model, not a person.
- ASCII: `LC_ALL=C grep -c '[^ -~]'` on each of the five files at 76695fcf: 0, 0, 0, 0, 0.

## 3. Gates relayed from STATUS (seat's runs, not mine)
| Gate | Kit predicts | STATUS records | Verdict |
|---|---|---|---|
| New cases | 25 (CS01 3, CS02 18, four Facts) | Panel.Tests 202 -> 227 (+25); Panel.Hub.Tests 108 -> 108 | as predicted |
| Red-first (stubs) | 24 red, 1 green (CS05) | failed 24 (CS01 x3, CS02 x18, CS03, CS04, CS06), succeeded 1 (CS05) | as predicted |
| Build | 0 warnings | 0 warnings 0 errors (after the seat fixed its own xUnit2029 in CS05, before red-first) | PASS |
| mWrongState | CS02 | CS02 (18 of 25) | PASS |
| mContinueHub | CS01 | CS01 (3) | PASS |
| mCompactSteps | CS01 | CS01 (1, Compact) | PASS |
| mTextTwice | CS04 | CS04 + extra CS02 x12 (the four NextAsk refusals x 3 profiles; kit: extras recorded, not a STOP) | PASS |
| mStringParam | CS05 | CS05 (1) | PASS |
| Whole run local | failed 0 | 6458 = 6433 + 25, failed 0, skipped 4; no class 247/204 event | PASS |
| repo_rules | S2 count + 4 | 1253 = 1249 + 4 (main moved: 1249 is 49ed8c93's) | PASS |
| words / X4nn / B3nnn / non-ASCII | 0 | clean, 13 of 13 controls; 0 and 0, controls fired; 0 | PASS |
| HOSTED | --total T+25 at main's run | hosted3.py PASS at 76695fcf: --total 6458 (main 49ed8c93 run 48747868964: 6433, PR 309 added 22 over S2's 6411), skipped 4/21, guards 50/51, unit 168 floor 168, RULES 1253, secret-scan controls fired, no leaks | PASS |
Main moved (68180453 -> 49ed8c93, PR 309) before the commit: the seat moved the work, re-ran Steps 1, 4, 5 at 49ed8c93 (STATUS 19:58:05 line); the kit's Main moved rule is met.

## Findings
- Info 1: STATUS records one read-only command that carried a `cd` into the clone (kit rule "never cd"); no write; self-reported.
- Info 2: STATUS records the kit's sha256 now 9246460482e59c9b vs S1's 8a3818fdafc9fd5b (S1 hashed before the stamp text was added); recorded, not a refusal. Tuesday may wish S1 to hash the stamped file in future.
- Info 3: CSR:36-37 "the phone link's waiting page serves it, with a hint line to follow": the waiting page exists (`PhoneSignInPage`, Hub/README.md:27-40) but nothing yet routes a known card to it; present tense reads as built. Wording only, for lane F or a later README touch.
- Info 4: CSR:13 "the linking signed the person in": the premise of Q2 (a) (the H4 identity step is a Microsoft sign-in, HubStrings.cs:237); nothing in this lane signs anyone in. Lane F must make it so before Continue to `/panel/apps` is served (an unsigned person reaching the launcher is lane F's to prevent).
- Info 5: CS05 pins method names as well as parameter types (stricter than the kit; mStringParam still reds it for the kit's reason).
- No Blocker, Major or Minor.

## What a later lane must cover before these pages are served (NOT RUN here, not counted against this lane)
Route (lane F: outcome-to-page map, host routes; nothing serves them now); printer render and fit on a 480x272 panel; panel browser render; wording on a device (texts are drafts, the product owner may reword); Tuesday's screens PDF of every page and state to the product owner before any host serves them (S4); CodeQL on the pull request.

## PR BODY
**Panel: card sign-in end pages (badge linked and its refusals), not served**

What changed
- New folder `src/Datasec.Suite.Panel/CardSignIn/` with two pure renderers:
  - `CardSignInPage.RenderLinked(PanelProfile)`: "Badge linked" in the hub frame of linking a badge, every step done (Done tag), a note on how to sign in next time; on Compact one line and the note. Continue goes to the apps (`/panel/apps`).
  - `CardSignInPage.RenderRefused(CardSignInRefusal, PanelProfile)`: six refusals (`HeldByAnother`, `CardLimit`, `ValueLimit`, `LinkingOff`, `AssociationInvalid`, `Ambiguous`) on the state template's badge-unknown state, each with its own message and four declarations; Start again goes to the sign-in prompt.
- `CardSignInStrings`: the 21 texts, plain ASCII, distinct. They are drafts.
- `CardSignIn/README.md`: what the folder renders, the Identity outcome each refusal is for, limits.
- `States/README.md`: names the two callers of the state template (held-jobs list error; card sign-in refusals, not served).
- No public member takes a string; no page draws a card, a blob, a name, a mail or any caller value. No new layout or style. No project, package, csproj, lock or route change.

Why
- The product owner asked for flow 1 (card tap): an unregistered card starts a registration (linking); a registered card goes "straight away" to MFA (live board 2026-12-11 17:25). These are the end pages of that flow. The choices of which page and which Continue target are the coordinator's rulings (defaults (a)), not the product owner's.

Measured (relayed from the seat's STATUS)
- Cells CS01-CS06 in `CardSignInPageTests`: 25 new cases. Panel.Tests 202 -> 227, Panel.Hub.Tests 108 unchanged, 0 warnings.
- Red-first against stubs: 24 red, 1 green (CS05), as predicted. Five mutants each red their named cell (one extra red recorded).
- Whole run 6458 (main 6433 + 25), failed 0. Repo rules clean, 1253 files.
- Hosted at 76695fcf: linux, windows, secret-scan, rules all success; total 6458 both legs.

NOT RUN
- No route (nothing serves these pages), no printer, no browser render, no fit check on a 480x272 panel, no wording check on a device.

For records
- Before any host serves these pages, a rendered screens PDF of every page and state goes to the product owner.
- The texts are drafts; the product owner may reword them.
- The known-card "approve on your phone" page is the phone link's waiting page plus a hint line, later.
- Which outcome draws which page, and the routes, are the wiring change's.

Not deployed; not wired.

VERDICT B3085A: GO
