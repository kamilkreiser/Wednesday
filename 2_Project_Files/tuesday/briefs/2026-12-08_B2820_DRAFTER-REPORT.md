STARTABLE: YES. The kit can start once Tuesday stamps it.
- It builds on main `f0daf6364d1875f34ad496c4165d104d343b619b`, which still held at 19:23:27 by GET.
- It shares no path with X356, which is building now.
- It does not wait on PR 242 or on L3b.
- `heavy-slots` reads 2, so one slot is free beside X356.

# B2820 drafter report (Tuesday s484, Tue 2026-12-08; drafter clocks by `date`: 19:16:34 first clone, 19:28:38 last measure)

## BLUF
- **The kit.** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2820_SEAT-X358_oxpd2-qr-page-5min-timeout.md`
  - Size: **11517 bytes**, sha256 eb4c98e4...e20e.
  - Sidecar: 27 claims, 27 measured; `stamp_check.py` rc 0.
  - It is about 1.5 KB over the 10 KB band. It covers two modules (Hub and Server), 9 mutants, 6 cells, 6 changed existing cells, and the fences the PR 242 partition needs.
  - **Read list:** 108875 bytes by program (ranges named), under the 250 KB ceiling.
- **Gate tier: G1, code only.**
  - The kit adds no route, no parameter and no token path.
  - The one change on the grant path is a refusal: a grant that arrives at or after the end is disposed, and cell C19 pins it.
  - So I found no security surface that needs a second round.
- **Owned paths (6, all M):**
  - `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`
  - `src/Datasec.Suite.Panel/Hub/README.md`
  - `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`
  - `src/Datasec.Suite.Server/README.md`
  - `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`
  - `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`
  - The list is `fleet/state/s484/d2820/kit-tools/owned_x358.txt`.
- **Predicted counts:** hosted total 5823 + 6 = **5829**; rules count 1167 (no file is added).
- **Test-server redeploy (not in this kit):** use X349's deploy kit form, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2807_SEAT-X349_oxpd2-test-server-a6245b77.md` (commission B2807), so Tuesday can card the product owner for the timing.

## Facts re-measured (MEASURED unless marked)
- **Main and branches** (GitHub GETs under OXPd's `GH_CONFIG_DIR`, passed as a variable):
  - Main = f0daf636.
  - PR 242 is open with head 29b3bcbf.
  - `matching-refs/heads/b2820` returns 0; the control `b2814` returns 1.
- **Hosted numbers at f0daf636.** `hosted3.py` (GET only) on push run 48015939155 printed `HOSTED f0daf636...: PASS`:
  - total 5823 on both legs, skipped 4 and 21;
  - `RULES: clean (1167 files)`, `Ran 162 tests`;
  - guards 48 and 49.
- **Where `ExpiresAt` comes from:**
  - `Identity.Entra/DeviceCode/DeviceCodeSignIn.cs:231`: `life = min(stated expires_in, MaxWait)`.
  - `:236`: `ExpiresAt = now + life`.
  - `DeviceCodeUserSignIn.cs:20`: `MaxWait = 15 minutes`.
  - `PanelPhoneSignIn.cs:94` puts it into the page's view.
- **The `ExpiresAt` value** is min(Microsoft's `expires_in`, 900 s).
  - Microsoft's real `expires_in` is UNMEASURED in this project: no OXPd STATUS I searched records it.
  - The cells' fake answers 900 (`PanelPhoneSignInCellTests.cs:885`).
  - The code comment calls 15 minutes "Microsoft's stated default" (RELAYED).
- **A refinement of Tuesday's DERIVED reading** (DERIVED from the code):
  - The host's wait does end, at ≤15 minutes, as Expired.
  - The script's state load would then take the page to the Expired page.
  - That Expired page has no refresh and no script, so it stays up with no time limit.
  - The script resets the inactivity timer for up to about 20 minutes (400 × 3 s).
  - Whether the M577 ever completes the state image load is UNMEASURED.
  - Either way, the screen does not go back to a start screen today.
- **The start screen:** `HubPaths.Prompt` = `/panel/hub/sign-in` (`HubPaths.cs:12`).
  - GET is served at `ServerHost.cs:209` by `PanelRoutes.EntryPageAsync`.
  - That draws `SignInStart` = `SignInPromptPage.RenderStart(PanelProfile.Standard)` (`PanelRoutes.cs:828`), the page that says how to start a sign-in (press the app button on the home screen).
  - It is not the printer's own home screen. Going there needs an OXPd call that is not in the repository, and is UNMEASURED.
  - Once the script stops resetting, the printer's own inactivity time-out may take it home. Its length on the M577 is UNMEASURED.
- **The page scanner refuses a refresh line.** `PageScan`'s allowed attributes (`HT/PageScan.cs:22`) do not hold `http-equiv`, and P04 runs `PageScan.All` on the ended pages. So the kit tells P04 to scan an ended page with the one return line removed, and pins that line exactly in T03.
- **`SettledAsync` would hang after the change.** At `PanelPhoneSignInCellTests.cs:741` it treats any `http-equiv="refresh"` as still waiting, so an ended page with a return line would never settle. The kit narrows it to the exact waiting line `content="5"`.
- **Prior-work words are absent:**
  - `WaitLife` and `ReturnLine` read nothing at f0daf636, at 242's head, and in X356's frozen `PhoneLink.cs`.
  - The control `resetUIInactivityTimer` prints 2 and 2.
  - The cell names T01-T03 and C17-C19 are absent at main and at 242. The control (P0x tests) prints 7 and 11.

## Partition (by program, firing controls)
- **The program:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2820/partition2820.py`.
  - Output in `partition2820.out`, rc 0.
  - It finds each planned edit region at f0daf636 by an anchor text, then compares it with 242's `git diff -U0` hunks taken from the merge-base 09642cbb.
  - A hunk within 1 line of a region counts as meeting it.
- **Against X356:** X358 shares 0 of X356's 2 paths.
- **Against PR 242:** X358 shares 3 of 242's 8 files (`PhoneSignInPage.cs`, Hub `README.md`, `PhoneSignInPageTests.cs`). **REGIONS MEETING 242: 0** of 10.
  - This holds only because the kit fences the seat away from three regions: the class summary of `PhoneSignInPage.cs` (242 inserts after line 53), `RenderEnded`'s switch (242 inserts after line 128), and Hub README lines 54-62.
  - The seat edits only `RenderEnded`'s return line (:133), and places T01-T03 after P03, not at the class end where 242 appends.
- **Against L3b (X357):** X358 shares 3 Server files (`PanelPhoneSignIn.cs`, `PanelPhoneSignInCellTests.cs`, Server `README.md`). L3b has not started and starts only after this lands, so this is ordered, not a conflict.
- **Controls** (`partition2820_control.out`, rc 1):
  - Planting `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs` printed `X358 vs X356 shared paths: src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs`. FIRED.
  - Planting a region at `PhoneSignInPage.cs:128` printed `MEETS 242 128-129`. FIRED.
- **STOP in the kit:** any edit to an X356 path (OWNED PATHS line, and the Step 6 plant).
- **Merge order (Tuesday's lean, kept): this lands FIRST; 242 re-bases after.** What 242's re-base owes (DERIVED from 242's head):
  - (a) Its P09 runs `PageScan.All` on `RenderEnded(Mismatch)`. That will red, because Mismatch also gets the return line. P09 must scan with that line removed, as this kit's P04 does.
  - (b) Its link-waiting page reuses `HubPaths.PhoneScript`, so it inherits the 5-minute cap.
  - (c) Its P02 count line (:97) does not overlap.

## D-decisions (the drafter's)
- **D1. Not frozen: the seat writes the code to six numbered rules**, in the B2817B form.
  - The change spans two modules, and uncompiled frozen C# has cost stops before (DRAFTER_RULES, s356).
  - In place of a staged-blob compare: the OWNED PATHS property, the seat's mutant table sha256 in STATUS, and the G1 gate.
- **D2. The ONE value is `PhoneSignInPage.WaitLife`**, public in the Panel library.
  - The Server references Panel, not the other way round.
  - `MaxPolls` and the script's delay are derived from it.
  - `Script` becomes `static readonly`, declared after its inputs. If the order is wrong it prints `polls > 0`, and T01 catches that.
- **D3. The host's end is applied in two places:**
  - in `Sweep`, which every read already runs (6 calls, measured);
  - in the wait's finish.
  - So a grant that lands after the end without any read in between is still refused (C19 pins it).
- **D4. Returning to the start uses a refresh line with a URL, on ended pages only.**
  - This is not a refresh while the person signs in, so the no-flicker ruling holds.
  - An ended page has no polling script to carry a timer.
  - Whether the M577 follows `content="10;url=..."` is UNMEASURED. The plain refresh line was seen working on it (RELAYED, the flicker report).
- **D5. The agreement with the text "The code works for 5 minutes." cannot be one shared constant here.**
  - `HubText.PhoneLinkLife` exists only on held 242.
  - `PhoneLink.LinkLife` is in X356's file, which this kit may not touch.
  - So the cell that pins all three as equal is R14 in the B2817B amendment. L3b is the first lane where all three exist.

## Questions with defaults
- **Q1 (the product owner's; a product choice):** should the ended page go back to the start page by itself? (a) **yes, after 10 s** (Tuesday's lean); (b) no, it stays, and the printer's own inactivity time-out takes it home (UNMEASURED timing).
- **Q2 (Tuesday):** every end returns: Declined, Expired, Refused, and Mismatch after 242's re-base. (a) yes.
- **Q3 (Tuesday):** the script's cap counts from the page's own load. A page re-drawn by Continue could poll for up to 5 more minutes, but only if every state load fails; the host's end otherwise ends it at its next load. (a) accept.
- **Q4 (Tuesday), on the B2817B amendment:** when does the printer's link wait end at 5 minutes? (a) **whether the link is Linked or Away**; (b) Linked only.
  - (a) bounds design D3's Away wait, because the shared script stops at 5 minutes anyway and Away would otherwise leave a dead screen.
  - It needs the product owner only if he wants Away longer.
- **Q5 (Tuesday):** accept the kit at 11.5 KB. (a) yes.

## B2817B amendment (unstamped, not stamped by me)
- **The kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2817B_SEAT-X357_oxpd2-phone-link-routes.md`, 11196 → **12076 bytes**.
- **Lines changed:**
  - **21:** new design item 11, the clause. It needs kit B2820 landed (`WaitLife`, else REFUSE). The printer's link wait ends at `PhoneLink.LinkLife` from the link's start; the state route answers the image; the ended page returns to the start; the state is `Cancel`led; no polling or resetting after that.
  - **32:** Step 2 now reads R01 to R14.
  - **34:** Step 4 now reads at least 13 rows.
  - **42:** cell R14, with mutant **mLinkWaitOutlives**.
  - **53:** the dated line `AMENDED 2026-12-08 19:28:08 AEDT ...`, placed before `## Stamp`.
- **Sidecar:** the inserted line shifted 13 claim ids, so I re-measured them at f0daf636 and appended them. The old 1733 bytes are kept as an equal prefix (checked by program). `stamp_check.py` reads 17 of 17, rc 0.
- **Before-copies** (made with `cp -n`) are in `fleet/state/s484/d2820/B2817B_before.md{,.measured}`.
- **For Tuesday's S2 of L3b:** its BASE will hold this lane, so the 09642cbb line ranges in its READ LIST and its cited `PanelPhoneSignIn.cs` lines will shift.

## Chain inputs (X358)
| Step | Inputs | Made by |
|---|---|---|
| 1 | `<src>` (7 files), the clone | drafter / Step 1 |
| 2 | the clone at BASE, the READ LIST | Step 1 |
| 3 | Step 2's tests | Step 2 |
| 4 | Step 3's tree, the seat's `mutants_x358.json` | Step 3 / Step 4 |
| 5-7 | Step 3's tree, `commit-message-x358.txt` | Step 3 / drafter |

## S6 for Tuesday (sha256; full list in `fleet/state/s484/d2820/tools_sha256_x358.txt`)
- clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62
- commit-message-x358.txt bb5422bb73da058da880d9d401187aef63d9bb27c091c931800a1893c77159d4
- heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28
- hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce
- mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27
- owned_x358.txt f16f55f887f8234b820c8bdacbb41bdac28c3e807cefeff51c0818befdd55d73
- words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea

The five tools are `cp -n` copies of s483's kit-tools, equal by `cmp`. The commit message: `words.py` reads clean, its control printed `CONTROL FIRED: 13 of 13`, and it has 0 bytes outside printable ASCII.

## UNMEASURED / never run
- **No build, compile, test or mutant run of any kind.** The seat's Step 4 compiles each mutant; a compile error is a STOP question.
- **Never run on a real output:** the T01-T03 and C17-C19 cell texts and the 9 mutant predictions.
- **UNMEASURED on the device and service:**
  - whether the M577 follows a refresh line with a URL;
  - its inactivity time-out length;
  - Microsoft's real `expires_in`;
  - whether the phone still shows "signed in" when the person finishes at Microsoft after the 5-minute end (the printer refuses it; the code at Microsoft stays valid up to its own life). This is DERIVED, a possible confusion on the phone.

## Outside the fences
- **Written:**
  - the kit, its `.measured`, and this report;
  - the B2817B amendment and its `.measured`, both rewritten through a temp file and `os.replace`;
  - scratch under `fleet/state/s484/d2820/`.
- **Scratch clone.** `clone.py ... draft` made `d2820/clone`, with push URL `invalid://no-push`.
  - It used the project's deploy key via its `core.sshCommand` in-process. No key or credential file was opened.
  - After that, only read verbs were used.
- **Not touched:** no decision card was read; no HTTP to any hosted host, Microsoft or a printer.
- **One refused command.** One Bash call carried a stray `cd`. The hook refused it and nothing ran; I re-issued it without the `cd`.
