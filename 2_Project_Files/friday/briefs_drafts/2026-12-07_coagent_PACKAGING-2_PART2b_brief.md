From Friday, coordinator of General/Claude to Claude (CoAgent). For the seat PACKAGING-2 only: round PART 2b. Written by a brief drafter and RULED by Friday on 2026-12-07 after reading it whole (her rulings are the section RULED BY THE COORDINATOR near the end; they bind). Report in `coagent/5_Project_History/STATUS_PACKAGING_2.md` under "## PART 2b". Lines marked [at f3900ec] were read there by the drafter with `git show`; nothing was run; where the code says otherwise, say so in STATUS and do what the code supports. Read this brief whole first.

# PACKAGING-2 PART 2b: four test pins, one closing line, the words

## THE SPLIT
**Yes.** (b) = items 1-5 below, on main `f3900ec28af9ea481ef8123a842ca453dc4878d8` today: three files, none touched by `services`, `launch` or `wizard` (by `git diff --name-only <merge-base> origin/<b>`: 0 of 38, 0 of 30, 0 of 10). (c) = the build for the owner, at the end. The things that cannot be placed in (b) are named in items 5c and 5d and in section (c).

## WHAT BINDS
- Still binding: the lane brief `2026-12-07_coagent_PACKAGING-2_brief.md` section 5 (B = your `/private/tmp/p2-b22025`; network crates.io only), ruling C (no README/BACKLOG words committed; MERGE-IN only), no real attach/detach and no `--for-owner` build; ADDENDUM-1 (stand-in `hdiutil` only); ADDENDUM-4 rulings 3, 4, 10 (text rules only in `pk_scripts.rs`; behaviour by stand-in runs in B; comments updated in the same commit).
- Overtaken: the lane brief's PART 1 items and "PART 2" outline, ADDENDA 2, 3, 5.

## RULED BY THE OWNER (each verbatim from `decision_queue.sh show`)
- `general-c2c-installer-app-identifier-1206` = a, "Use your coagent.live domain": "The identifier is live.coagent.desktop. It is a domain you own, which is what Apple and Microsoft expect when the app is signed later." (Already in the conf; item 5c.)
- `general-c2c-installer-uninstall-data-1206` = a, "Ask, with keep selected": "Uninstall asks whether to keep the data; keep is already selected, so one more click keeps everything." On the PC `hooks.nsh:117-130` [at f3900ec] already does this. This round does not change it; item 4 makes its test stricter.
- **Friday's ruling, not the owner's:** the Mac uninstall's delete arm belongs to SERVICES, not to packaging.

## BASE, BRANCH, SCOPE
- `git ls-remote origin main` must print `f3900ec…`, else `STOP Q1`. Then `git worktree add --no-track -b packaging-2b '<coagent>/worktrees/packaging-2b' f3900ec28af9ea481ef8123a842ca453dc4878d8`. The name is free (no ref, no folder). Push `packaging-2b` only, never main.
- **Closed list:** `apps/desktop/scripts/package-mac.sh`, `apps/desktop/src-tauri/tests/pk_scripts.rs`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`. Any other file is `STOP Q<n>`. Meanwhile continue with whatever does not depend on it.
- Scope check: `git diff --name-only f3900ec28af9ea481ef8123a842ca453dc4878d8...HEAD | /usr/bin/grep -v -E '^apps/desktop/(scripts/package-mac\.sh|src-tauri/tests/pk_(scripts|nsis_hooks)\.rs)$'` must print nothing. Control: the same grep must print a planted `hooks.nsh` path.

## ITEMS (in this order; each new rule fires on its OWN assertion, quoted in STATUS)
**1. The path-capture pin** (2A verdict, Note 1, K-9).
- `IMAGE_RECORD` (`pk_scripts.rs:116`) pins only `package-mac.sh:142`; K-9 (`:140` `path = $0;` → `path = $1;`) stays green and, with a space in the target, detaches nothing and prints a false "no image … is attached".
- Rule: code lines `:140-142` [at f3900ec] as one exact window, checked AFTER `IMAGE_RECORD` (control 14 keeps "device AND file"). Red control 17: K-9's edit, on the new rule's own phrase.

**2. The skipped detach** (2A Note 2).
- `package-mac.sh:165` [at f3900ec]: `for d in $(images_new | …)` swallows a failed `hdiutil info`; no detach is tried and no line says so.
- Change: take the list first (`if ! new="$(images_new)"; then` a line saying hdiutil info failed and no detach was tried; `new=""`), then loop over `$new`'s device field. Rewrite `DETACH_LOOP`, its rule and control 10 (still on "leave alone"; the `for d in $(images_ours` ban stays). Red control 18: the old silent form, on the new phrase.
- Listings in the trap: L1 = the detach list, L2 = `left` (`:174`), L3 = kept/gone (`:184`).

| row | L1 | L2 | L3 | lines after "failed (exit N) after the bundler started…" | detach calls |
|---|---|---|---|---|---|
| e | ok | ok | ok | detaching disk93; "no image … is attached" | disk93 |
| g | fails | ok | ok | NEW line; "still attached …:" disk93; "left alone" disk91 | none |
| g0 | fails | ok, empty | ok | NEW line; "no image … is attached" (true) | none |
| f | fails | fails | – | NEW line; ":175 … NOT known" | none |
| h | ok | fails | – | detaching disk93; ":175 … NOT known" | disk93 |
| k | ok | ok | fails | detaching disk93; "no image …"; ":185 … NOT known" | disk93 |

- Rows n, s, a, b, c of your 2a table: unchanged lines. All eleven run at the head and at f3900ec, in stand-in worlds in B from the check's `m1_review/gate_packaging_2a_tests/l2world.sh`, `l2run.sh`, plus worlds g0, h (2nd `info` after the bundler fails), k (3rd); target name with a space; `command -v hdiutil` = the stand-in before each run.

**3. The PC guard pin** (2A, against the coordinator, K-8).
- Add a window rule over the code lines `package-windows.ps1:100-106` [at f3900ec], all seven, with `code()`'s trimming. Put it after `pin_before_build(WIN…)`, so controls 13 and 16 still fire on "bundler pin".
- Red control 19: K-8 (`if ($code -ne 0) {` → `if ($false) {`), made only at `:103`. `:125` and `:160` begin with the same text, so anchor the replacement on `:103` plus the next line, and assert that the copy differs at `:103` only. `package-windows.ps1` is not changed.

**4. Note 4: the `$CoAgentOwner` write forms** (`pk_nsis_hooks.rs:258-270`; the comparison is at `:263`).
- Add a rule after the N-a check (`:266`), so control 8 keeps its reason: the code lines whose lower case holds `$coagentowner` are exactly `StrCpy $CoAgentOwner 0`, `StrCpy $CoAgentOwner 1` and `${If} $CoAgentOwner == 1`, once each (`hooks.nsh:96, :113, :125` [at f3900ec]).
- Red controls 9-11, each in an appended `!macro Extra … !macroend`, as control 8 is: `StrCpy "$CoAgentOwner" 1`; `!insertmacro Extra2 $CoAgentOwner`; `StrCpy \` followed by `$CoAgentOwner 1`. Each must reach the NEW assertion, not an older one. If an older rule catches one first, change the control's form (at most twice per control), then `STOP Q<n>`.
- No makensis is needed: the test is text. It is strict whether or not makensis accepts a quoted variable. Limit for STATUS: a name built by `!define` (`$${X}`) is not caught.

**5. Words** (Note 6 of the PART 1 verdict, C-3 and C-4).
- a. Comments [at f3900ec]: `package-mac.sh:14-15` (the check also counts HOME, CARGO_HOME, RUSTUP_HOME); `:135` ("not in the record"); header `:28-30` (item 2's line); `pk_scripts.rs:15-26` and `pk_nsis_hooks.rs:1-12` (new rules and controls; fix "it made a no-op" and "K-4's edit", 2A verdict W).
- b. The MERGE-IN texts in your STATUS, by appended lines; nothing is rewritten:
  - The identifier paragraph: "any other file under apps/desktop/" except `target`, `gen`, `binaries`, `node_modules` (`SKIP_DIRS`, `pk_identifier_one_place.rs:67`). The socket name is marked as reasoned.
  - README step 2: item 2's line.
- c. **C-3** (nothing in the tests pins the identifier's value): no code this round (FOR FRIDAY 1). Add one MERGE-IN BACKLOG line.
- d. **C-4** (`README.md:108-112` still says the identifier is the placeholder): not this lane's file (ruling C). Your replacement text is in STATUS (`STATUS_PACKAGING_2.md:296-300`); re-check it against the head.
- Left out: C-2. It belongs to SERVICES' landing (`pk_identifier_one_place.rs:40`, `:138` "8f2ead0"), and this round does not touch that file.

**STATUS_PACKAGING "FOR THE NEXT PACKAGING ROUND", against f3900ec:** closed: L-1 (`check-bundle.sh:118,121`), L-2 (`package-mac.sh:206`), W-1 (`:31-35`), W-2 (`hooks.nsh:117-119`), N-a, the pin rule (`pk_scripts.rs:354-355`); W-3, W-4, N-b, WO-2 are STATUS words; D-3 ruled. Open, not (b)'s: WO-1/D-4 (`{{NSIS_COPY_NAME}}`, Friday's read) and WO-3's PC count (lane brief :164).

## RUNS AND DISK (/private/tmp had 12 GiB free at 11:55; the floor is 8 GiB)
- No app build, no image, no real `hdiutil` verb but `info`. About 2.5 GiB new: dev runs reuse `B/dev2a`; one red-first copy (the tests commit over f3900ec's script, `CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0`); one suite from a fresh `git archive` (about 1.5 GiB). In-test controls are the proof for items 1, 3, 4: no on-disk mutant copies. Stand-in runs build nothing.
- Before each heavy run: `heavy_runs.sh` and `df -g /private/tmp`; below 8 GiB → `STOP Q<n>`. Delete nothing (FOR FRIDAY 3).
- WO-P3 runs `package-windows.ps1` and `pk_bundler_pin` only (STATUS_PACKAGING_2 WO-P3 step 3). This round changes neither, nor `hooks.nsh`. WO-P3's `{{LANDED_MAIN}}` ("or later") still holds.

## FINAL
- The suite: its `Compiling coagent-app` line from the copy, every red-control line (2a's suite printed 82; expect 82 plus the six new ones, 17-19 and 9-11), `SUITE fail=0`.
- The scope check with its control. The eleven-row table, head and base. `git ls-remote origin packaging-2b main`.
- Update STATUS at least every 20 minutes, with a last line `IN PROGRESS: …`. After a compaction, re-read this brief, the lane brief and your STATUS whole, and say so.
- The last line is `READY FOR QA PACKAGING-2B`, with the head sha alone on the line above it.

## LEFT FOR (c) (after SERVICES, LAUNCH and WIZARD land; the final PC round also after LINK-UI, lane brief :161)
- Merge main. Re-read T1. Re-measure `expected-mac-app.txt`. Run `--for-owner` → the image's path and SHA-256, never opened; say first what the owner is told (lane brief :153-159).
- The value check of C-3 (`plutil` CFBundleIdentifier = the card's value).
- `hooks.nsh` POSTUNINSTALL for SERVICES' and WIZARD's PC files, with a case table. The owner's add-on card `general-c2c-installer-addon-replace-on-click-1207` = a, "Replace on my click": "The setup screen says an earlier add-on differs and shows a Replace button. You click once. Until you do, CoAgent's Claude windows use the earlier add-on's folder as it is." Uninstall must account for the dated earlier copies.
- `general-c2c-installer-unsigned-first-test-1206` = a, "Unsigned for the first test": "One warning to click past on each machine. No spend now." (`--no-sign`, already pinned).
- WO-P2 and its placeholders, WO-3's PC count, `{{NSIS_COPY_NAME}}`.

## RULED BY THE COORDINATOR
Ruled by Friday, 2026-12-07. The numbers follow the drafter's points in the next section.
1. C-3: no test in this round. One MERGE-IN BACKLOG line as item 5c says; the value check belongs to (c).
2. Item 2: a line, no retry.
3. Disk: the figure in the RUNS AND DISK heading is old. Friday's `df -g /private/tmp` at 12:29 today read 79 GiB free, after a clean-up seat removed merged lanes' compiler output from the finished checks' folders. The floor stays 8 GiB. You delete nothing, your own old targets included; if you fall near the floor, `STOP Q<n>`.
4. No clean-clone run and no licence runs by you; keep the byte scan. Friday runs her own clean-clone app check before any landing.
5. Item 4's bound stands as drafted: at most two re-forms per control, then `STOP Q<n>`.
6. NOT in this round, by Friday's ruling: the PC's first work order found that NSIS `RMDir /r` follows a folder link, and `hooks.nsh:128` [at f3900ec, read by Friday] is `RMDir /r "$CoAgentData"`. The guard for that delete arm comes as its own order with its whole case table. `hooks.nsh` is NOT in this round's closed list: do not change it; if an item here seems to need it, `STOP Q<n>`.
7. The section WHAT BINDS is the drafter's reading of your lane brief and addenda. If a line of this brief contradicts a binding ruling of your lane brief that it does not name as overtaken, do not choose: `STOP Q<n>` with both quotes.
8. A second reader is reading this brief now; its findings may reach you as an addendum marked unverified.

## FOR FRIDAY TO RULE
1. **C-3.** A test that pins `live.coagent.desktop` either writes the literal outside the conf (red under `pk_identifier_one_place.rs:124-132`) or pins a hash. Either way the owner's choice stops being a one-line change, against RULING 8 (`:1-5`). Drafter: no test; the check goes to (c) and there is a BACKLOG line.
2. **Item 2: a line or a retry** (the verdict offers both). Drafter: a line. A retry adds a sleep and more rows.
3. **Disk.** `/private/tmp/p2-b22025` holds 14 GiB (old targets 1-1.5 GiB each), the two checks' folders 9 and 11 GiB (`du -sg`). Drafter: Friday clears the checks' folders, or lets the seat remove its merged rounds' targets.
4. **Clean-clone run, licence runs, byte scan:** ADDENDUM-4 ruling 11 dropped them for a script-and-test round. Drafter: the same here; keep the byte scan (cheap; new test text).
5. **Item 4's bound** (two re-forms per control): drafter's choice; older rules read only at `pk_nsis_hooks.rs:243-270`.
