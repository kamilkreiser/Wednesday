From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X328 (kit B2753A): the phone sign-in page draws a QR image for Microsoft's real device address `https://login.microsoft.com/device`.** One host, one new panel cell, ONE commit on a new branch. Round ends at READY FOR QA: Tuesday opens the PR, gates and squash-merges the reviewed head; CodeQL never bypassed. No deploy (Tuesday's next kit). No history.md entry, even at wrap: STATUS only.

No M577, `az`, deploy, mail, Jira or records file. Marks: MEASURED (sidecar), DERIVED, RELAYED (file named), PREDICTED. Drafted 2026-12-07 evening (at drafting) by a read-only drafter for Tuesday s466; it compiled and ran nothing.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY). `<lane>` = `<project>/.tools/b2753a-x328` (absent at drafting); `<clone>` = `<lane>/clone`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<old>` = `<project>/.tools/b2737a-x319/scratch` (read only); `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730c/seat-tools` (READ ONLY). **BASE** = main `f25abc4c2a6804722478b870312e1abab119fc0d`. **BRANCH** = `b2753a/x328-qr-host` (404 on origin at drafting). Never `cd`; absolute single-quoted paths; no stderr to /dev/null; never delete (MOVE to `<lane>/_quarantine/`). Model **claude-opus-5-5**. Gate G1.

## THE FACTS
- F1 MEASURED: BASE `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:65` is `QrHosts` (five hosts, no `login.microsoft.com`); `:115` is the exact-host match, after https, default port and empty user info (`:111`-`:114`).
- F2 RELAYED (X326 STATUS, FOR RECORDS, 18:29:18): Microsoft's real device-code start gave `https://login.microsoft.com/device`; the page drew no image.
- F3 MEASURED, **who chooses the address**: no caller. It is read only from Microsoft's start answer (`src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeSignIn.cs:192`, checked at `:208`), kept at `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:94`, drawn at `:515`. The start address is configured (`DeviceCodeOptions.cs:40`), never a request value.
- F4 MEASURED: the list is also written in `src/Datasec.Suite.Panel/Hub/README.md:54-56` and `src/Datasec.Suite.Server/README.md:292-293`.
- F5 **D1: add `login.microsoft.com` only.** The Microsoft Learn page read (`learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code`, updated 2026-12-05) names no verification host.
- F6 DERIVED: BASE's tree equals X323's head tree (both `aa30e3b6`, GET), so X323's totals hold at BASE (RELAYED, X323 STATUS :67, :81, :84, :113-114): Hub 71, solution 5406, rules 1145, guard 48/46/49/47, unit 162. You re-measure at Step 3.

## REFUSE AT ONCE (Step 0)
A stamp slot unfilled, or the last line not `READ-WHOLE-BY-TUESDAY: DONE...`; two `Datasec/OXPd2-X328` panes; `<lane>` exists; origin main not BASE; BRANCH on origin; a `<src>` tool not equal to S6; `gh` not logged in under `<project>/4_Credentials/.gh-config`; `<project>/.tools/dotnet/dotnet --version` not 10.0.404.

## PRIOR WORK CHECK (in STATUS)
GET `pulls?state=all&per_page=30` and `branches?per_page=100`: a PR or branch after PR 223 naming the QR host list is a STOP. Print `git -C '<clone>' log --oneline -5 BASE -- src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`.

## OWNED PATHS (a property)
Against BASE exactly 4 rows, all M: `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, `src/Datasec.Suite.Panel/Hub/README.md`, `src/Datasec.Suite.Server/README.md`, `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`; the test file deletes 0 lines (`git diff --numstat`). Any other shape: STOP.

## THE WORK
0. STATUS `<briefs>/2026-12-07_B2753A_X328_STATUS.md`, first line `PROGRESS B2753A-X328: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`, sha256. Every clock from `date` in the command that writes it.
1. **Lane.** `mkdir -p` `<lane>/{gate,logs,scratch,dotnet-home,_quarantine/locks}`. `cp -n` one per call the six S6 tools into `<lane>/gate/`; sha256 each. `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `git -C '<clone>' switch -c b2753a/x328-qr-host BASE`. Copy `<old>/{job,four,chain}_x323.sh` to `<lane>/scratch/*_x328.sh`, changing ONLY the `L=` path, the owner word (`B2753A seat X328`) and the job script name; print each diff. Copy `<old>/checks_x323.py` to `checks_x328.py`: OWNED the four rows above; SERVED the page only; check (5) becomes "the test file deletes 0 lines" (control: a copy with one deleted line fails). Write `mutants_x328.json`: suite `Hub` (the Hub test csproj, its Release executable, prefix `src/Datasec.Suite.Panel/`, cells `PhoneSignInPageTests.P01`, `.P05`), rows of Step 4.
2. **Predictions** (`<lane>/scratch/predictions_x328.txt`, first): P05 red on BASE; after: Hub 72, Panel 180, Entra 123, Server 818; solution and hosted 5407; rules 1145; guard 48/46/49/47; unit 162; mutants 2 of 2.
3. **Red first.** `four_x328.sh base restore`: BASE's four totals (Hub not 71: STOP). Add ONLY this cell after the last P04 method, product unchanged; build, run Hub: P05 red, all else green.
   ```
   [Fact]
   public void P05_microsofts_device_address_draws_the_image_and_its_lookalikes_do_not()
   {
       Uri device = new("https://login.microsoft.com/device");
       Assert.True(PhoneSignInPage.QrHostAllowed(device));
       Assert.NotNull(PhoneSignInPage.QrPng(device));
       string html = PhoneSignInPage.RenderWaiting(new PhoneSignInView(Code, device, End), PanelProfile.Standard, Before).Html;
       Assert.Equal(1, Count(html, QrImage));
       Assert.Equal(1, Count(html, ">https://login.microsoft.com/device<"));
       foreach (string address in new[] { "https://login.microsoft.com.evil.example/device", "https://xlogin.microsoft.com/device", "https://login-microsoft.com/device", "http://login.microsoft.com/device", "https://login.microsoft.com:8443/device", "https://user@login.microsoft.com/device" })
       {
           Assert.False(PhoneSignInPage.QrHostAllowed(new Uri(address)), address);
           Assert.Null(PhoneSignInPage.QrPng(new Uri(address)));
       }
   }
   ```
4. **The change.** `:65` ends `"microsoft.us", "login.microsoft.com"];`. Both READMEs: the host added to the list sentence, no other word. Nothing else. **Mutants, frozen** (compile each NEW text once, undone after; a compile error is a STOP question): M1 old `"microsoft.us", "login.microsoft.com"]` new `"microsoft.us"]`, expected P05. M2 old `Array.IndexOf(QrHosts, address.IdnHost.ToLowerInvariant()) >= 0` new `QrHosts.Any(h => address.IdnHost.ToLowerInvariant().EndsWith(h, StringComparison.Ordinal))`, expected P01 and P05.
5. **Green:** build 0 warnings; four totals (Hub 72); P01-P05 pass by name. `mutants_c3.py` run with NEW keep folder `<lane>/scratch/mkeep_x328`: `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`.
6. **Chain** `chain_x328.sh c BASE publish`: solution failed 0, total 5407; locks rc 0; guard 48/46/49/47; `Ran 162`; rules 1145.
7. **Checks:** `checks_x328.py '<clone>' BASE '<lane>/gate/words.py' '<lane>/scratch/commit-message-x328.txt'` 5 of 5 PASS, 5 controls FIRED; gitleaks `--staged` plus its planted-token control in a NEW `<lane>/scratch/leakctl_x328`.
8. **ONE commit**, the repo's configured identity only (never `git -c user.*`, never author or committer env overrides); message file ends with the Co-Authored-By line; no B-number, seat id, key or name. Main moved onto an owned path: STOP; else no rebase. Push the branch only, never force; ref GET equals your sha; compare ahead 1 behind 0. `hosted3.py <sha40> '<lane>/logs/hosted-head-x328' --wait --total 5407 --rules 1145 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`; red is a STOP, never re-run (a job-name-twice FAIL with every run success, attempt 1, by GET: recorded, not a STOP).
9. **Context band:** about 70%: no new step; about 75%: stop safe, write `<briefs>/2026-12-07_B2753A_X328_HANDOVER.md`.
10. STATUS: every number; `git log --format='%h %ae | %ce' BASE..HEAD` equal to the clone's `user.email`; DEVIATIONS; FOR TUESDAY (G1 range BASE..sha). LAST LINE one of `READY B2753A-X328: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | `HANDOVER B2753A-X328: next <step> | done <steps>`.

## HOLDS
- Local reds RECORDED, never a STOP: (247) a Server cell at its 120 s bound with a CELL-WATCH `step start` line; (204) a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05` or `Oxpd1WriteTests.V04` with `Assert.Single() Failure: The collection was empty` or a TimedOut/Answered mismatch. Every hosted red: STOP.
- Heavy jobs: `CI=true`, `--locked-mode`, `-p:NuGetAudit=false`; a restore error not NU1900: STOP.
- PARTITION: seat X326 (`<project>/.tools/b2748b-x326`, M577 chain) writes no repository file; never touch its lane. Sweep B2752's CP1 lane will own the Server README (its line 18): a CP1 branch on origin at Step 0 is a STOP.

## STANDING LINES
Change only what THE WORK names. Never skip a failure. Counts with a positive control. No message to any human.

## Stamp
- (S1) STAMPED 18:43 AEDT 2026-12-07 by Tuesday s466; read whole: this kit (Read tool), its .measured sidecar; F1 checked at source by Tuesday (PhoneSignInPage.cs at BASE by GitHub GET: :65 QrHosts, :108-:116 QrHostAllowed with https, default port, empty user info, exact IdnHost match; :71 RenderWaiting, :119 QrPng); Step 3's test names its helpers as BASE's test file holds them (PhoneSignInPageTests.cs by GET: Code :15, QrImage :21, End :27, Before :29, Count :152; P01-P04 present, no P05). Predicted totals are PREDICTED; you measure them.
- (S2) HEADS: origin main f25abc4c2a6804722478b870312e1abab119fc0d (ls-remote at the stamp); BRANCH b2753a/x328-qr-host absent and no x328, qr-host, cp1 or b2754 branch among all 227 heads (uncapped ls-remote; control refs/heads/main 1); open PRs 0 (GET).
- (S3) PANES: no OXPd pane (tmux list-panes: %0 tuesday and two unnamed home-folder shells). X326 is DONE (READY 18:36, pane closed; it wrote no repository file). heavy-slots file reads 2; no heavy lock folder under `<project>/.tools/` at the stamp.
- (S4) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json) -- `<project>/CLAUDE.md:7` (every agent on the newest Opus) -- level opus -- weekly gauge 56%.
- (S5) DECISIONS: D1 ONE host only, `login.microsoft.com` (the drafter's reading of Microsoft's device-code page, approved by Tuesday; not the product owner's word). Server README IN SCOPE for the one host word: the CP1 lane (kit B2754A, not launched) touches the same file on other lines and lands after you.
- (S6) GATE TOOLS, re-hashed by Tuesday at the stamp, 6 of 6 equal: clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; run_step.py ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278; words.py 6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb.
- (S7) HARD-STOP: latest start 19:30 AEDT 2026-12-07; push by 21:45; READY by 22:45; hard stop 23:30 AEDT 2026-12-07.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X328 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2753A_SEAT-X328_oxpd2-qr-host-login-microsoft-com.md'"`

READ-WHOLE-BY-TUESDAY: DONE s466
