# DRAFTER REPORT B3048 (Fri 2026-12-11, drafter for kit B3048A, seat X465)

Clocks come from `date`: the first read was at 13:51:43, the measures at 13:54:20, 13:55:25, 13:58:15 and 13:59:30, and this report was closed after 14:01:17 AEDT. Model claude-opus-5-5. I wrote three files plus the kit's sidecar, all in `tuesday/briefs/`. Every GitHub call was `gh api -X GET` under OXPd_2's own GH_CONFIG_DIR. I took no printer, tenant, Azure, board, mail or Jira action and wrote nothing under `!CODING`.

## Outputs
- **Kit** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3048A_SEAT-X465_oxpd-sunday-printer-test-window.md`: 14362 B. It has 9 `____` slot lines: S1 to S8, plus READ-WHOLE (S5 carries three clock blanks). Its last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar** `....md.measured`: 4875 B. Made with `stamp_check.py --init`, then filled. `stamp_check.py <kit>` reports 34 claims, 34 measured. Read list in launch mode: 62623 B.
- **Step sheet** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3048_STEP-SHEET.md`: 26 steps. Steps 16 and 18-21 are marked "only if", and one sentence in step 10 is marked to drop.

## FOUND
- **Sunday:** `date -j -f %Y-%m-%d 2026-12-13 +%A` printed `Sunday`.
- **Card** `datasec-oxpd-sunday-test-time-1211` (`tools/decision_queue.sh show`): ruled `choice='b'`, `ruled_ts=2026-12-11T13:43:51`, option b "1pm Sunday, path open 12.45pm to 3pm".
  - The commission's `fleet/decision_queue.sh` path does not exist. The tool is under `tools/`.
  - The card's text promised "a fresh lab image built from main with the tap fix ... if it has landed by then, and Universal Print parts as they land". It also says: if the fix has not landed by Saturday evening, Tuesday tells Kam on the board and the test runs on the current image.
- **Kam's words** (`kam_rulings_today.sh`, live, 10 rows): his 10:07, 10:08 and 13:43 rows are quoted in the kit's WHY. X454's ANSWER-1 S3 has his 10:10 correction ("massive delay", "at least 3min").
- **Lab now:**
  - X440's STATUS last line is READY `3a52f970d0bb`.
  - Only one STATUS newer than X440's names a `datasec-suite-server:` tag: X454's, which is its own copy of X440's line.
  - X454 READY reads `his lines 2 | printer signed in | L conn 10 | inbound peers 1 | forwarders stopped, 443 closed`.
- **main** = `7d93e45f3a7065f9b85b2c22959f22621ae9a37f` (PR 303). `compare/3a52f970...7d93e45f`: ahead 14, behind 0, 73 files.
  - Build inputs changed: 0. That covers Dockerfile, boot.sh, csproj, slnx, lock and Directory.* files.
  - `boot.sh` at 7d93e45f has sha256 `dcaece3c...ae0d`, which is the BOOT_PIN.
  - No new config read was added. Open PRs: 0.
  - The `rules` check-run on 7d93e45f still reads `in_progress success` at 13:58:15. This is the stale field the daily note met at 13:44. The kit's REFUSE line counts the conclusion, not the status.
- **What the PRs between 3a52f970 and main put on the panel.** I derived this from the 14 merged PR titles and bodies and their `src/` file lists (GET).
  - **303:** the tap mark (pressed card: blue border and outline, white fill), the pressed rail button, the 5-minute idle, sign-out ending the session at once, and the timing line, which only shows in the log. Its NOT RUN items: WebKit 534 `:active` and onclick, and marks restored by Back.
  - **296:** the signed-out state pages (SessionExpired and the others) keep no left strip.
    - The "You are signed out." page after Sign out is `SignOutPage.RenderDone` on the hub frame, so 296 does not change it. On the sheet, 296 is therefore tied to step 24, the idle expiry page, not to step 22.
    - The launcher's Universal Print change is comments only. The tile text "Not available on this printer yet" is unchanged: `PanelStrings.cs:156` at 7d93e45f, count 1.
  - **301:** OneDrive pages cut long folder and document names (ON05-ON07).
  - **300:** the Universal Print pick page's per-row Print and Print selected. It is reachable only once the tile is on.
  - **292:** server-side hardening of the phone sign-in, with no change to an ordinary sign-in's replies. The sign-in steps name it.
  - **298:** the rail marks an app switched off for the session. No plain step reaches that state, so it is not on the sheet.
  - **291 and 293** (sizeless upload or download refused), **297** (certificate at build, text), and **290, 294, 295, 299, 302** (agents adapter, release guard): nothing a person sees in a normal walk.
- **UP2** (kit B3039B, X461): the lab source sits behind `Suite:UniversalPrint:LabHeldJobs`, OFF by default. The kit's OUT list puts the launcher tile (BACKLOG 486) as a FOLLOW-UP. So the Universal Print steps need UP2, the tile change and the key all on.
  - How a `boot.env` key reaches the container is UNMEASURED. `boot.sh:272` runs `docker compose --env-file "$ENV_FILE" -f "$COMPOSE_FILE"`, and `compose.json` lives on the VM, not in the repo.
  - X440's tool refuses any `boot.env` key other than the three image keys.

## TESTED (read only)
- Tool sha256 at 13:55:25 equal X454's S2 and X440's S6:
  - watch_x315 `8a3a1346...`, azbridge `be57da39...`, root.crt `650c9e06...`
  - vm2995b `8e8fb667...3bc0`, stamp2995.json `c68c11ee...`, mk2995b `bee00be0...`
  - dep2339 `d6b09c23...`, clone `6dc83945...`, heavy `df9add82...`
- Probes at 13:55:25:
  - azbridge pgrep rc 1, with the zsh control rc 0.
  - 443 LISTEN rc 1.
  - `inet ` count 2.
  - lane `b3048a-x465` absent.
  - `<B>` b3048|x465 count 0 (control b3033|x454: 2).
- Panes at 13:57:08: %0 tuesday, %2260 Datasec/OXPd2-X464, %2257 Datasec/OXPd2-X463, and %1519, %1520, %2258, %2259, %2261, %2262 with no cockpit name.
- Grant rows are at lines 16, 18 and 25 of EXPIRING-GRANTS.md. The spend after X440 is "environment about A$116.37" (X440 STATUS lines 121 and 161-169).
- `stamp_check.py` rc 0 on the kit with its sidecar (launch mode).

## HOW (the kit's shape)
- **One seat, two parts.**
  - PART A is X440's redeploy, by reference (`X440K` Steps 1-9 with X426's labels). The STORE rule and storecheck come from `X440A2`.
  - PART B is X454's window, by reference (`X454K` RECIPE and Steps 3-7). E1-E11 stay folded in.
  - The forwarder opens only after `LOGGED-OUT: PASS` and an empty azure-cli pgrep.
- **New in this kit:**
  - PART A's closing line.
  - A STOP if PART A is not READY (Q-4).
  - A one-time copy of X464's STATUS last line at W0.
  - An `image <sha12>` field in the READY line.
  - Window 12:45 to 15:00, up and health-checked by 12:50, watcher END 15:00.
- **Tool `vm3048.py`/`stamp3048.json` is owed to the stamp prep and was NOT CUT**, as X440's kit did. It is to be cut from vm2995b one seat on, with these before values from X440's STATUS:
  - image `3a52f970d0bb`
  - blob `fe578abc...`, 278254592 B
  - EXISTING A$116.37
  - NEVER_BESIDE plus X440 and X454
- The size is held at 14 KB by reference. The stamp_check read list caught X440K and X454K. It did not catch `X426K`, `X440A2` or `<W>` lines 1-20, which are small or ranged.

## SLOTS FOR TUESDAY
- **S1** STAMP.
- **S2** BASE: the main sha at the stamp, whether it holds UP2 and 486, check-runs by conclusion, the compare, build inputs.
- **S3** STEP SHEET:
  - Drop step 16 unless X464 is READY. With the printer at 180 s, the screen resets before 4 minutes.
  - Drop steps 18-21 unless UP2 and 486 are both in BASE and Q-3 is (b).
  - If 18-21 stay, also drop the "[drop this sentence ...]" sentence in step 10.
  - Renumber after dropping.
- **S4** PANES and beside.txt. X463 and X464 were live at drafting.
- **S5** LATEST LAUNCH, WRITE-START, DEPLOY DONE BY. The window times are already written from the card. For a guide, X440 ran build 21:05:06-21:07:16, writes 21:31:04-21:32:52, and READY 21:37 on 12-10.
- **S6** Q-answers.
- **S7** tool shas and last lines once cut.
- **S8** MODEL.

## QUESTIONS (each with its default)
- **Q-A Launch day:** (a) launch the seat Sunday morning, so the deploy and the window run in one session; (b) launch Saturday for PART A and HANDOVER, then relaunch Sunday for PART B. Default (a). A seat idle for about 20 hours is a context and clock risk.
- **Q-B (kit Q-3) Lab test jobs on:** default (a) off. Switching them on is a setting change that needs a measurement of the VM's `compose.json` and a tool re-cut. Tuesday rules this at the stamp only if UP2 and 486 are both in BASE.
- **Q-C (kit Q-2) Container log read** for PR 303's timing lines: default (a) none. His stopwatch seconds are the record.
- **Q-D X464 order:** the printer timeout seat should be READY before the window. The kit only records X464's line. Default: Tuesday never runs X464 during 12:45-15:00 (S4 lists it as never beside).
- **Q-E Sheet length:** 26 steps (21 if steps 16 and 18-21 drop). Step 24 is a 6-minute wait that needs a second sign-in. Default: keep it. It is the only step that reaches the idle expiry page PR 296 changed.

## NOT COVERED
- PR 298's switched-off rail mark: no plain step switches an app off.
- PR 291 and 293's sizeless items.
- The pull dialog of UP2: no label was measured.
- HP Forma: still unset.
- The pick page's Enter key behaviour.

DRAFTER B3048A: DONE
