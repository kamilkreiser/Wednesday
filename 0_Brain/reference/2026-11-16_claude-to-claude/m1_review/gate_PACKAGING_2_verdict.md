GO WITH NOTES
head ae0714ec1b16b2dc87dd3c03707b38e61030c5b1

# QA-PACKAGING-2: check of PART 1 of lane PACKAGING-2

Seat QA-PACKAGING-2 (Opus), 2026-12-07 10:53-11:12 AEDT. Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2_check_brief.md` (+ its RULED section, + AFTER-BLIND). STATUS: `coagent/5_Project_History/STATUS_QA_PACKAGING_2.md`. Evidence: `m1_review/gate_packaging_2_tests/` (MANIFEST.sha256). Q = `/private/tmp/qa-g2-f8533b`.

## BLUF
1. **PART 1 is done as ordered and stays in its seven files.** The identifier is `live.coagent.desktop` in the conf (one `-`/`+` line) and in my real build's Info.plist. `pk_identifier_one_place` passes. hooks.nsh changed only in comment lines. Two commits, no merge. No `--for-owner` build and no attach by the lane's controls.
2. **Every new rule is real.** R2, L-1 and L-2 went red first, each on its own assertion. R3, N-a and the pin rule already held at BASE: their in-test controls fire, and K-2 (pin) is red on its own assertion. L-1 fires on a real unremapped app (CARGO_HOME 426) and on every planted, unset, empty and short case. L-2 detached only the new image in my own stand-in; BASE also detached the foreign one.
3. **No NO GO item holds. Two Minors are against the lane:**
   - The L-2 test does not pin the filter. One edit (`package-mac.sh:144` → `echo "$d"`) keeps every test green while the script detaches the owner's earlier image (K-4).
   - When a `/dev/diskN` number is reused, the script's closing lines are false: they say "no image this build attached … is attached" while the bundler's image is attached.
4. **Limits.** My two N-a mutants were caught first by older rules (my poor first choice). R3 has no mutant of mine: the bound of four was spent. Both rest on the lane's firing in-test controls plus reading. I also left a stray `rm -rf /dev/null` in one loop. It could not act, and it is recorded.

## Facts (section 0) [facts_0.txt, hdiutil_0.txt]
- `ls-remote origin packaging-2 main`: packaging-2 `ae0714ec…`, main `71a85fcd…` (= BASE, not moved).
- `merge-base --is-ancestor BASE head`: exit 0. Merges: none.
- `log --format='%h %p %s' BASE..head`:
  - `ae0714e 1d39ef9 PACKAGING-2 item 2: the owner's identifier; tool homes fail the bundle check; detach only new images`
  - `1d39ef9 71a85fc PACKAGING-2 item 1: tests first`
- `diff --numstat`:
  - check-bundle.sh 21/7
  - package-mac.sh 25/10
  - tauri.conf.json 1/1
  - pk_identifier_one_place.rs 84/8
  - pk_nsis_hooks.rs 37/5
  - pk_scripts.rs 202/0
  - hooks.nsh 6/5
- Per commit: `1d39ef9` touches only the three tests; `ae0714e` touches the other four files.
- Lane STATUS ends `ae0714e…` / `READY FOR QA PACKAGING-2`.
- `hdiutil info`: 0 images at the start. The end matches the start exactly.

## Blind list, times, comparison
- BLIND LIST written 10:56:15. AFTER-BLIND first opened 10:56:15, after it. Both are in STATUS.
- My lists are the reference. They disagree with the lane's claims in two places:
  - **L-2's test** checks only that the record line comes before the trap, plus the two loop counts (`pk_scripts.rs:265-279`). It does not check the filter at `package-mac.sh:144`, so the lane's "L-2 … with red" is wider than its test (K-4).
  - **A failing `hdiutil info` before the build** (`:177`) ends the script with no message of its own. The lane does not mention this.
- Everything else on my lists matched the code and the lane's words. That covers the R1-R5 evidence, the L-1 table, the reused-`/dev/diskN` row (the lane has it as a BACKLOG line), T2's rows, and the MERGE-IN sections (present; AFTER-BLIND's trap 9 does not hold).

## S. Scope (by program) [S_scope.txt]
| Check | Result |
|---|---|
| `diff --name-only BASE...head` filtered by the seven-file pattern | **0** printed (7 matched). Control `83e5387...BASE`: 66 |
| Conf lines changed | `-  "identifier": "org.example.coagent",` and `+  "identifier": "live.coagent.desktop",` only |
| hooks.nsh non-comment changed lines | **0**. Control `3ad2bf4..e3b9346`: 37 |
| `git grep -c -F live.coagent.desktop head` | `apps/desktop/src-tauri/tauri.conf.json:1` only. Control `org.example.coagent` at BASE under apps/desktop: 3 files |

## T. Tests [T_h.log, T_m0.log, T_m0b.log]
**Q/h** (`Compiling coagent-app v0.0.1 (/private/tmp/qa-g2-f8533b/h/apps/desktop/src-tauri)`):
- `cargo fmt --all --check`: exit 0.
- `clippy --all-targets --locked -D warnings`: exit 0.
- The seven tests: 7 × `test result: ok`, exit 0, with `pinned: tauri-cli-2.13.0 …` (`COAGENT_TAURI_CLI_SRC` read-only, ruling 6).
- Red-control lines, by program: pk_scripts 14, as_web_view_rules 10, pk_nsis_hooks 8, pk_identifier_one_place 3, pk_bundler_pin 3, pk_expected_lists 2, pk_no_auto_merged_config 1 = 41.

**Red-first.**
- **Q/m0** (BASE + the head's three tests): exit 101.
  - R2: `pk_identifier_one_place.rs:197:31 … "the conf's identifier \"org.example.coagent\" is the placeholder named in placeholder-identifier.txt"`.
  - L-1: `pk_scripts.rs:355:15 … "check-bundle.sh: HOME, CARGO_HOME and RUSTUP_HOME are not each counted and failed on"`.
- **Q/m0b** (+ the head's check-bundle.sh): L-2 is red on its own: `"package-mac.sh: the images under the target are not recorded before the trap and the bundler"`.
- **Rules whose subject already holds at BASE:**
  - R3: its control "DERIVED lacks the login file row" fires. No mutant of mine (see NOT CHECKED).
  - N-a: control 8 fires and is asserted to fire for its own reason. My K-1 and K-3 were both red, but on older rules.
  - Pin rule (STATUS_PACKAGING :1067): controls 12 and 13 fire, and K-2 is red on its own assertion.

**Rows of my (a)/(b) and their tests.**
- R1 value: no test (ordered so, ADDENDUM-1). It is shown by the conf and by my build's Info.plist.
- L-1 rows: TOOL_HOMES text window, plus my runs.
- L-2 rows: text rule only. The filter row has no test (K-4).
- N-a rows: the quoted second token, a later operand, a `\` continuation, `!insertmacro M $CoAgentOwner` and `!define` have no test.
- V-W1 and V-W2: words only.

## R. Runs that build nothing
**T2** [T2.log], under `env -i` with HOME, PATH=/usr/bin:/bin, COAGENT_TOOLS and PK_B only. Each row printed "tools folder: EXISTS, EMPTY", "PK_B exists" and "COAGENT_RED vars: 0". The placeholder copy differs from Q/h only in conf line 4.
| Row | Result |
|---|---|
| refusal (`--for-owner`) | `refused: the app identifier is still the placeholder; see the identifier card`, exit 4. No "no Tauri CLI" line |
| placeholder, no flag | `refused: no Tauri CLI at /private/tmp/qa-g2-f8533b/t2tools/tauri-kit/bin/cargo-tauri (lane PACKAGING RULING 9)`, exit 2 |
| must-succeed (head, `--for-owner`) | same as above, exit 2 |
| test build (head, no flag) | same as above, exit 2 |
| PC | UNRUN |
Both folders were still empty afterwards. These are the lane's results.

**L-2** [L2_standin.log, l2world.sh, l2run.sh], with my own stand-in `hdiutil`.
- No real attach anywhere: 0 `attach` calls, 0 UNEXPECTED.
- Real `hdiutil info` showed 0 images before and after.
| Scenario | head | BASE |
|---|---|---|
| a: foreign disk91 under the target + disk92 outside; the bundler's image is disk93; the build fails | detaches disk93 only; "left alone … disk91" | detaches disk91 and disk93 |
| e: nothing under the target before | detaches disk93 | detaches disk93 |
| b: disk91 recorded, gone during the build, the bundler's image gets disk91 | detaches nothing, prints "no image this build attached … is attached" (false) and "left alone … disk91" (false) | detaches disk91 |
| c: the first `hdiutil info` fails | exit 1 before the build, with only hdiutil's own error | builds, fails, detaches nothing, reports both images |

**L-1, real** [L1_real.log]: a copy of the R2 check's unremapped app. The head's check prints `  CARGO_HOME in coagent-app: 426 (must be 0: /private/tmp/qa-p2-853625/tools/cargo)`, FAILED, exit 1. The BASE check on the same copy says `reported, not checked … CARGO_HOME=426`, OK.

**L-1, planted** [L1_planted.log], on copies of my build's app:
- Each tool home planted once: each prints its own `<V> in <program>: 1 (must be 0: …)`, exit 1.
- Unset or empty: `could not check <V> … unset or empty`, exit 1.
- 1 or 3 characters: `… shorter than four characters`, exit 1.
- 4 characters: counted.
- Clean copy: OK.
- A home path in `Contents/Resources`: not scanned, OK (that scope was already there before this lane).

**T1 Mac rows** [T1_mac.txt]: the same as the lane's table, read with `test -e`, `stat` and `lsof -U` only:
- The placeholder socket is present (0 bytes, held by no process).
- `~/Library/{WebKit,Caches}/coagent-app` are present.
- Every other listed name is absent.

## B. The one build [B_build.log, hdiutil_B_before/after.txt]
- **Copy and environment:** Q/hb is a git clone at ae0714e, equal to the archive. HOME, tools, TMPDIR and target are all inside Q. No flag.
- **Run:** exit 0, 11:02-11:04. `Compiling coagent-app v0.0.1 (/private/tmp/qa-g2-f8533b/hb/apps/desktop/src-tauri)`.
- **`check-bundle: OK`**, with every copy root, HOME, CARGO_HOME and RUSTUP_HOME count at 0 (so no STOP Q2).
- **`plutil -extract CFBundleIdentifier raw`:** `live.coagent.desktop`.
- **Image:** `CoAgent_0.0.1_aarch64-NOT-FOR-INSTALL.dmg`, 8523147 bytes, sha256 `39589f83a97da24a9cecf3dd30c71048283db29323eb073d6ffb2518d15632ce`. Never opened.
- **`hdiutil info`:** identical before and after (0 images).
- **Leftover:** the bundler left one empty `createdmg.tmp.*` file in the user's own temp folder, even though TMPDIR pointed into Q. This is the known leftover and has a BACKLOG line. It was left in place.

## K. Mutants (four; archives of the head, one edit each) [T_k*.log, K_diffs.txt, K4_standin.log]
| # | Edit | Result |
|---|---|---|
| K-1 | `ReadEnvStr $CoAgentOwner COAGENT_OWNER` after the guard runs | red on an OLDER rule (`"ReadEnvStr " appears 2 times, not 1`, `pk_nsis_hooks.rs:278`): not N-a's own assertion |
| K-2 | pin block moved after `run bash "$here/stage-programs.sh" mac` | **red on its own assertion** (`pk_scripts.rs:355`, "the bundler pin line … is not once before the first build line") |
| K-3 (K-1 redone before it ran) | `Pop $CoAgentOwner` at the same place | red on the OLDER guard-shape rule (`"the data question is not behind the owner-run guard"`) |
| K-4 | `package-mac.sh:144` filter → `echo "$d"` | **survives**: all three tests pass. In the stand-in it detaches the recorded foreign disk91 and still prints "left alone … disk91" |

## W. Words
**True:**
- The check-bundle.sh header.
- The hooks.nsh:117-122 comment (the ruled words).
- The V-W1 createdmg sentence: bundle_dmg :481 and :513 read, and my build left one such file.
- The DERIVED rows (T1 confirms the web view and socket rows). The login row is true until SERVICES lands.

**Wider than true:**
- `package-mac.sh:19-32`: "says what it did, what is still attached and what it left alone" (false in scenario b).
- `package-mac.sh:132`: "detach the images under OUR target folder" (only new ones are detached now).
- `pk_scripts.rs:15-20`: the header's claim of what the test shows (K-4).
- MERGE-IN README step 2: the same as `package-mac.sh:19-32`.
- MERGE-IN identifier paragraph: "any other file under apps/desktop/" (SKIP_DIRS is not scanned). It also states the socket name flatly, though the name is only reasoned.

**Narrower than true:** `package-mac.sh:14-15`, step 3 (the check now counts the tool homes too).

**False:** none outright at the head.

**Documents:**
- "WO-P1 as sent" (ruling E): CHECKED BY READING against STATUS_PACKAGING :282-326.
- WO-P3: CHECKED BY READING. It holds `{{WOP3_BUNDLE_SHA256}}`, `{{WOP3_BUNDLE_BYTES}}`, `{{LANDED_MAIN}}`, `{{P2_HEAD}}` and `{{NSIS_COPY_NAME}}`, exactly these five.
- V-W3, V-W4 and N-b template lines: CANNOT JUDGE (`installer.nsi` not re-read).

## Findings against the lane
1. **Minor: the L-2 test does not pin the filter.**
   - Where: `apps/desktop/src-tauri/tests/pk_scripts.rs:265-279`; the subject is `apps/desktop/scripts/package-mac.sh:144`.
   - Reproduction: K-4 (`:144` → `echo "$d"`) keeps pk_scripts `ok`. In the stand-in scenario a, the script then calls `hdiutil detach /dev/disk91` on the recorded foreign image, whose last step is `-force`.
   - Fix: require `case " $images_before " in *" $d "*) ;; *) echo "$d" ;; esac` inside `images_new`, with a red control 10b that drops it. Or test `images_new` over canned `hdiutil info` text.
2. **Minor: false closing lines when a `/dev/diskN` number is reused.**
   - Where: `package-mac.sh:158-166`.
   - Reproduction: stand-in scenario b. It prints "no image this build attached under … is attached" while the bundler's image is attached, and names that image under "left alone".
   - Fix: record `image-path` together with the device and compare both (which also closes the BACKLOG item), or word the lines by device number. The lane's BACKLOG line should then mention the message.
3. **Note: silent exit when `hdiutil info` fails before the build.**
   - Where: `package-mac.sh:177`.
   - Reproduction: stand-in scenario c. The script exits 1 before the build with no package-mac.sh line.
   - Fix: a `refuse` line, or a BACKLOG line. It errs on the safe side.
4. **Note: N-a write forms the test does not catch.**
   - Where: `pk_nsis_hooks.rs:258-270` (AFTER-BLIND ruling 4).
   - Not counted: a quoted second token `StrCpy "$CoAgentOwner" 1` (by reading, `:262` compares the bare token), a later operand, a `\` continuation, `!insertmacro M $CoAgentOwner`, and `!define`.
   - Whether makensis accepts a quoted output variable is UNVERIFIED (no makensis here). It becomes Minor only if it does.
   - The placement that would change the decision (between the guard and `${If}`) is already pinned by the older QUESTION_HEAD rule.
5. **Note: the pin rule pins order and the `pinned:` lines, not the "differs" refusal.**
   - Where: `pk_scripts.rs` `pin_before_build`; the subject is `package-mac.sh:102-105`.
   - By reading: replacing that `refuse` with a no-op keeps the rule green.
6. **Note: stale or wider comments and MERGE-IN words**, as listed under W.

No lane RAN claim was contradicted by my runs. Reproduced: T2, the L-2 head and BASE results, the build facts (the identifier, OK, the 0 counts, the image name) and the L-1 reds.

## Against the coordinator (apart)
- **C-1. Two brief literals failed; each was corrected once.**
  - The Q tools folder lacked the Tauri kit and the CLI and bundler sources that `package-mac.sh:83` and `:95` need. I linked the kit and copied the two crates (as the R2 check's C-1 did).
  - Archive copies cannot drive `package-mac.sh`, because stage-programs.sh:63-66 needs a git work tree. The build and the stand-in runs used local clones.
- **C-2. `8f2ead0` is written into a test** (`pk_identifier_one_place.rs:40` row text and `:138` `contains("8f2ead0")`). When SERVICES lands, "branch services, not on main" turns false while the test stays green. At that landing, `:40`'s text must change, and `:138`'s needle with it.
- **C-3. R1's value is pinned by no test** (ADDENDUM-1's order). A wrong non-placeholder identifier keeps the suite green. Only the conf line and a built Info.plist show it.
- **C-4. `apps/desktop/README.md:108-112` still calls the old value the placeholder** until WIZARD's part 2.
- **C-5. The R3 mutant cannot fit the bound.** AFTER-BLIND ruling 1 asks for my own mutant for R3, but the brief's K list (K-1 N-a, K-2 pin, K-3 and K-4 from my (d)) leaves no slot for it within four.
- **C-6. A real build cannot stay entirely inside Q.** The bundler's empty `createdmg.tmp.*` file goes to the user temp folder regardless of TMPDIR.

## For the owner
The app now carries your identifier, `live.coagent.desktop`. A test build here showed it, and nothing was installed or opened. If a failed build ever stops part-way, the packaging script no longer touches a disk image you had open before it started. One small test gap and one misleading message remain to tidy, and neither changes anything on your Mac today.

## NOT CHECKED
- The PC: package-windows.ps1, hooks.nsh compiled or run, WO-P1's reply, NSIS's copy name.
- PART 2 and WO-P2.
- The image's contents (never mounted).
- A real failed build with a real `hdiutil detach`: the stand-in only, and its `hdiutil info` shape is mine.
- An independent mutant reaching N-a's own assertion (both of mine hit older rules first) and an R3 mutant: the bound of four was spent. One addendum would allow two runs of about a minute each.
- The lane's clean-clone suite, licence runs and byte scan: not re-run. I ran the seven named tests only, not the whole suite.
- The limits of each closed set:
  - L-1's needles: the three variables only, and `Contents/MacOS` only.
  - L-2: five stand-in scenarios.
  - N-a: the forms listed in finding 4.
  - T1: the named paths only.
  - W: the sentences added or changed by the lane only.
