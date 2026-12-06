VERDICT: GO WITH NOTES — head e3b9346437cc26faf6d6a178715dd3661a49cae1

**Item 1 (the PC uninstaller and the owner's data) is READ FROM THE PINNED TEMPLATE, not run.** Every row of the F-1 table reads `tauri-bundler-2.11.0/src/bundle/windows/nsis/` (installer.nsi, includes/pages/reinstall.nsh, uninstall-confirm.nsh, mod.rs) with `hooks.nsh` at the head laid in. The generated `installer.nsi` was not seen. Nothing was installed, uninstalled or run on a PC. The proof is the PC upgrade test of the work orders (lane WO-P3, not run). Cells that rest on NSIS's own behaviour (where an uninstaller runs from) are marked [GK]: no NSIS source or manual is in any file here, and this check had no network to re-read them.

Check seat QA-PACKAGING-R2 (Opus), 2026-12-06, 20:01-20:21 AEDT. Brief: `2026-12-06_coagent_QA-PACKAGING-R2_check_brief.md` (RULED). No R2 addendum exists. Q = `/private/tmp/qa-p2-853625`. Evidence: `gate_packaging_r2_tests/` (logs, hdiutil records 0-5, listings, counts, sweep; `MANIFEST.sha256`). Working record: `coagent/5_Project_History/STATUS_QA_PACKAGING_R2.md`. O = `3ad2bf4c236242c7ee18f95d8a8eee5361764ac1` (judged by the first check), H = `e3b9346437cc26faf6d6a178715dd3661a49cae1`, B = `83e5387ac1c2c98828e7aae3e4702ae4b44c3b05`.

## BLUF
1. **The owner's data on the PC (read, not run):** no start of the uninstaller by a set-up can now reach "Keep your CoAgent data?" or the delete. That covers upgrade, downgrade, reinstall, passive, silent and `/UPDATE`. The guard asks only on a positive sign: the uninstaller is running as NSIS's own temporary copy, which a set-up never makes. Any missing or oddly spelled value makes it keep the data and ask nothing. My guard mutant turns the lane's test red. The owner's own uninstall still reaches the question, but that rests on NSIS's temp-folder name, which only the PC test can prove.
2. **The paths in the Mac programs:** 0 build-machine paths in all five programs (it was 428). The lane's new bundle check prints 0 and goes red on both a planted copy and a real unremapped build.
3. **A failed image build:** the script detached its own leftover image (`/dev/disk4`), and nothing stayed attached. By reading, it can select only images whose file lies under its own target folder.
4. **The words and the scope:** the round touched only the lane's 8 files, with no merge of main. The corrected words are true, except four Minor or Note wording points. No NO GO and no Major.

**NO GO reasons: 0. Majors: 0. Minors: 7 (L-1, L-2, W-1, W-2, W-3, WO-1, WO-2). Notes: 7.** Verdict: GO WITH NOTES. The merge rests on the template reading; the PC proof (WO-P3) is still to run.

**Disclosure on the blind part.** The launch prompt told me to read the brief whole first, and I did, so its §5 (D-1 to D-5) and the RULED section were in front of me before the blind table. The table rests on my own reading of the pinned template and `hooks.nsh` (file:line in each cell). [V1], [A2], the lane's ADDENDUM-3, its STATUS beyond its last two lines, and the diff were read only after it was in STATUS.

## Section 0 facts (by my own read verbs; no STOP Q1)
- `git rev-parse packaging` = H. `git ls-remote origin packaging` printed nothing: the branch is local only.
- `merge-base --is-ancestor O H`: exit 0. `log --merges B..H`: nothing.
- `log O..H` holds two commits:
  - `c0e5e31` (parent O), "PACKAGING fix round: data question only on the owner's own uninstall; remaps for the app build; detach own images on failure". Its body lists: the guard `CoAgentOwnerRun` (`$EXEDIR = $TEMP\~nsu<1-8>.tmp`); `pk_nsis_hooks` red controls 5-7; new `pk_bundler_pin`; new `pk_no_auto_merged_config`; remaps for `cargo tauri build` in both scripts; check-bundle's copy-root count; the detach on failure; the words.
  - `e3b9346` (parent c0e5e31), "package-mac.sh header names no machine folder" (comment only).
- The lane STATUS ends `head e3b9346…` / `READY FOR QA PACKAGING R2`.
- `diff --numstat O H` (8 files): check-bundle.sh 23/1; package-mac.sh 63/4; package-windows.ps1 10/5; pk_bundler_pin.rs 157/0; pk_no_auto_merged_config.rs 70/0; pk_nsis_hooks.rs 81/2; pk_scripts.rs 105/2; hooks.nsh 55/10.
- `hdiutil info` record 0: no image attached. Disk: 144 GiB free on /private/tmp, 86 GiB on /Volumes/Laptop-DEV. Q is 25 bytes.

## BLIND F-1 TABLE (written 2026-12-06 20:04:13 AEDT by `date`; as written, in STATUS)
**The guard at H** (`hooks.nsh:95-115`, used at `:122-130`) sets `$CoAgentOwner` = 1 only if ALL of these hold:
- not `${Silent}`;
- `$PassiveMode <> 1` and `$UpdateMode <> 1`;
- `$TEMP != ""`;
- `$EXEDIR` begins with `"$TEMP\~nsu"`, ends with `".tmp"`, and has 1 to 8 characters between them;
- `$EXEFILE != "uninstall.exe"`;
- `$EXEDIR != $INSTDIR`.

The question (`:126`) and `RMDir /r "$CoAgentData"` (`:127`, on No only) sit behind `$CoAgentOwner == 1` and `FileExists`. The whole block also sits behind `$UpdateMode <> 1` (`:148`) and a non-empty `USERPROFILE` (`:150`). **It is a conjunction: every unexpected value makes it false, so the answer is "keep, ask nothing".**

**The sign [GK]:** an NSIS uninstaller started WITHOUT ` _?=` copies itself into a `~nsu…tmp` folder under the temp path and runs the copy. Started WITH ` _?=<dir>`, it runs in place. The template confirms only the in-place half (`reinstall.nsh:271-273`).

| start | how started | uninstaller sees | runs from [GK] | guard at H | question? | `RMDir /r` data? | lines |
|---|---|---|---|---|---|---|---|
| (a) Settings → Apps | `UninstallString` `"$INSTDIR\uninstall.exe"` (installer.nsi:468) | no flags, no `_?=` | NSIS copy in `%TEMP%\~nsu?.tmp`, `$EXEFILE` ≠ uninstall.exe | all true **if** NSIS 3.13's folder has 1-8 middle characters [GK] | **yes** (positive control; [GK]) | on **No** only | hooks.nsh:103-113, :124-128 |
| (b) owner double-click / prompt | same | same | same | same | yes (owner's own) | on No only | same |
| (c) owner `/P` | owner | `/P` | copy | `$PassiveMode` = 1 → false | **no** | **no** | hooks.nsh:104; installer.nsi:531-534 |
| (d) owner `/S` | owner | `/S` | copy | silent → false | **no** | **no** | hooks.nsh:103 |
| (e) `/UPDATE` | anyone | `/UPDATE` | — | POSTUNINSTALL body skipped | **no** | **no** | hooks.nsh:148 |
| (f) newer set-up, "Uninstall before installing" | reinstall.nsh:241-246 `ExecWait '"<dir>\uninstall.exe" _?=<PreviousInstallDir>'` | `_?=` | in place; `$EXEFILE` = uninstall.exe | head false AND EXEFILE false | **no** | **no** | reinstall.nsh:220-221, :245-246 |
| (g) "Don't uninstall" | :222-223 `reinst_done` | not started | — | — | no | no | — |
| (h) passive set-up | :155-156 → PageLeave with no dialog, selection 0 [GK] | upgrade: not started; same version: `/P _?=` in place; downgrade: `.onInit` abort (downgrades off, installer.nsi:364-386) or not started | in place | `/P`, head, EXEFILE false | **no** | **no** | reinstall.nsh:155-156, :213-229, :243-246 |
| (i) silent set-up | custom page not run when silent [GK] | not started | — | — | no | no | installer.nsi:241-242 |
| (j) set-up with `/UPDATE` | :208-211 → `reinst_done` | not started | — | — | no | no | reinstall.nsh:209-210 |
| (k) downgrade, option 1 | :225-227 → same ExecWait | `_?=` | in place | false | **no** | **no** | reinstall.nsh:245-246 |
| (l) same version, Add/Reinstall / Uninstall | `reinst_done` / same ExecWait | — / `_?=` | — / in place | — / false | no | no | reinstall.nsh:213-218 |
| (m) WiX branch | :204-205, :237-239 `ExecWait '<msiexec …>'` | not our uninstaller; hooks not involved | — | — | no | no (by our hook) | reinstall.nsh:69-86 |
| (n) a later tauri-bundler | not readable here | — | — | safe only while that set-up keeps ` _?=` (or /UPDATE, /P, silent); without ` _?=` NSIS makes the copy, which IS the owner's sign | **not readable** | same | reinstall.nsh:245 (2.11.0) |

**Fail-safe by input (blind):**
- `$EXEDIR` empty, short, or spelled differently (trailing `\`, 8.3 name, moved folder): the sign fails, so keep. Case alone does not matter: `StrCmp` ignores case [GK].
- `$TEMP` empty: blocked explicitly. Spelled differently from NSIS's copy folder: the sign fails, so keep.
- `$INSTDIR` and `$EXEFILE` are only extra exclusions; they cannot create a sign.
- `$PreviousInstallDir` empty (MANUPRODUCTKEY gone): ` _?=` is still appended, so there is no copy [GK], and `$EXEFILE` = uninstall.exe, so keep.
- `$PassiveMode`/`$UpdateMode` empty count as 0, but they cannot create the sign.

**Under "keep", no line reaches the data folder.** Template deletes are named files plus non-recursive `RMDir` (installer.nsi:565-599; reinstall.nsh:276-277). The hook's other deletes are the two add-on files and non-recursive `RMDir`s. Tauri's own box (`installer.nsi:661-662`) removes `$LOCALAPPDATA\org.example.coagent`, never `CoAgent\data`, while the identifier holds a dot (`pk_identifier_one_place.rs:95`). This was settled after the blind part from `tauri.conf.json` at H.

### Comparison (section 2): my table (the reference) against the lane's (STATUS:542-583) and [V1] (N) (V1:196-216)
- **Every row agrees in outcome with the lane's table at H.** [V1]'s rows "upgrade / same version / passive same version / downgrade: YES on No" were true at O and are closed at H by the guard.
- **One difference in basis:** for (a) my [GK] knew `~nsu.tmp`/`~nsuA.tmp` from an older NSIS. A `~nsu.tmp` folder (0 middle characters) would fail `$CoAgentMid >= 1`, so the owner would never be asked. That would mean option b in practice: a Note, never a deletion. The lane quotes NSIS v313 `Main.c` `wsprintf(… _T("~nsu%X.tmp"), tries)`, fetched by an agent ([S]), which fits the 1-8 window. Neither can be verified here. **The positive side rests on [S]+[GK] until WO-P3 U8.**
- One small row difference: the lane's "downgrade, passive" row omits the `.onInit` abort when downgrades are disabled (installer.nsi:364-386). Harmless: the uninstaller is not started either way. Note.
- The lane's input table (STATUS:574-581) agrees with mine row for row. [V1]'s proposed guard (`$EXEDIR` ≠ `$INSTDIR`) is an inequality and is not fail-safe (D-1). The lane saw that itself and replaced it before committing (STATUS:526, :772-774).

## Item 1. F-1: TESTED (hooks test, mutant) + READ-FROM-TEMPLATE (table); no R-N1, no R-N2
**Final table = the blind table above, uncorrected.** No line I cite showed me wrong; the (a) basis is noted above.

**Fail-safe judgement (THE STANDARD FOR F-1):** the question is reachable only on a POSITIVE sign: `$EXEDIR` has the shape of NSIS's temp-copy folder, plus nine other conjuncts. That sign comes only from a start WITHOUT ` _?=`. The pinned template appends ` _?=` in its one start of our uninstaller (`reinstall.nsh:245`). The lane's grep (STATUS:531) and mine agree: `ExecWait` appears only at `:239` (WiX), `:246` and webview2.nsh. Missing, empty or oddly spelled values (`$EXEDIR`, `$TEMP`, `$INSTDIR`, `$EXEFILE`, `$PreviousInstallDir`, `$PassiveMode`, `$UpdateMode`) can only remove the sign. Its "cannot tell" outcome is "keep, ask nothing". **Fail-safe: yes. No set-up start (f-m) reaches the question or `RMDir /r`; under keep no line reaches the data folder. No R-N1.**

**Positive side:** start (a) reaches the question by reading, on [S]/[GK] (above). It is not a NO GO either way.

**Do I agree with the lane's judgement that no guard can be safe against every FUTURE bundler?** **Yes.** The uninstaller sees only its command line and where it runs. A later set-up that dropped ` _?=` would produce exactly the owner's sign. Only option b (no delete branch) closes that. Against the pinned bundler, the guard is fail-safe. This is D-3, a finding against the coordinator.

**The hooks test at H** (cwd `Q/hs`, target `Q/th`, 15 s; the `Compiling coagent-app v0.0.1 (/private/tmp/qa-p2-853625/hs/apps/desktop/src-tauri)` line is present): `pk_nsis_hooks` ok. All 7 red controls printed, among them:
- 5 `the data question is not behind the owner-run guard: …`;
- 6 `CoAgentOwnerRun is [...]` (EXEFILE condition removed);
- 7 `CoAgentOwnerRun is [...]` (the `"$TEMP\~nsu"` sign removed).

**The rule, quoted** (pk_nsis_hooks.rs, added at H):
- `if code(owner) != OWNER_RUN { … }`. `OWNER_RUN` is the macro's 19 code lines, exact. `code()` drops lines starting with `;`/`#` and trims, so the rule matches CODE text, never a comment.
- `q[..3] != QUESTION_HEAD || q.last() != Some(&"${EndIf}")`, with QUESTION_HEAD = `!insertmacro CoAgentOwnerRun` / `${If} $CoAgentOwner == 1` / `${AndIf} ${FileExists} "$CoAgentData\*.*"`.
- exactly one `${If}` and one `${EndIf}` in the question.
- `s.matches("StrCpy $CoAgentOwner ").count() != 2 || s.matches("!insertmacro CoAgentOwnerRun").count() != 1`.

It matches one exact spelling: a different but equivalent spelling turns it red (safe), and commenting out a conjunct turns it red.
- **Note N-a:** `$CoAgentOwner` set by another instruction outside the guard (e.g. `IntOp $CoAgentOwner 0 + 1`) would not be caught by the "set outside" rule, which counts only `StrCpy`.

**My guard mutant** (written in STATUS before it ran):
- In `Q/hg`, `hooks.nsh:123-125` (`!insertmacro CoAgentOwnerRun` / `${If} $CoAgentOwner == 1` / `${AndIf} ${FileExists} …`) → O's one line `${If} ${FileExists} "$CoAgentData\*.*"`.
- `diff -r Q/hs Q/hg` shows exactly that edit (plus `Only in hs: gen` and two "Directory loop" notes for tracked links, the same in both).
- Run in target `Q/tg`, 23 s: **RED, exit 101**, `pk_nsis_hooks.rs:256:15 … "the data question is not behind the owner-run guard: [\"${If} ${FileExists} …"`. **No R-N2.**

**G1 by program** (hooks.nsh at H):
- kill strings 0; HKLM 0; `.claude` (other than `-plugin`) 0; `ExecWait`/`Exec*` 0; `http` 0; `LOCALAPPDATA` 0; ASCII.
- `RMDir /r` only at `:127` (`$CoAgentData`). Poll bound `>= 20` (`:70`). `Delete` only the two add-on files (`:151-152`).
- Control: a planted `RMDir /r "$INSTDIR"` + `taskkill` are both found.

**The PC upgrade test (lane WO-P3, STATUS:701-767), read as a document:** see "For the work orders". It is there, and it is named in the lane STATUS as THE proof (STATUS:614 "The proof is WO-P3, which has NOT run"). Every command is CHECKED BY READING or CANNOT JUDGE below.

## Item 2. F-2: TESTED; build 1; no R-N3
**How the scripts hand the remaps to the Tauri build (READ at H):**
- `package-mac.sh:91-96` builds `CARGO_ENCODED_RUSTFLAGS` from four remaps (`$repo`=pwd -P, `$CARGO_HOME`, `$RUSTUP_HOME`, `$CARGO_TARGET_DIR`), one field each, joined by 0x1f. It exports them AFTER `stage-programs.sh` (which still refuses pre-set flags at entry, `:54-56`) and before the one `cargo tauri build` (`:135`).
- `package-windows.ps1:81` `$Remaps` = `$Repo` (Resolve-Path), `$cargoHome` (`CARGO_HOME` or `$HOME\.cargo`), `$rustupHome` (`RUSTUP_HOME` or `$HOME\.rustup`). `:118` sets `$Remaps` plus `CARGO_TARGET_DIR=/target` before the Tauri build; `:121` clears it after. **CANNOT JUDGE** what a PC build embeds: no PC build, and the PC script has no count like check-bundle's (WO-3).

| run | result | s |
|---|---|---|
| controls before (profile 3 re-pathed) | `nc -v -z -w 3 192.0.2.1 443` → `Operation not permitted`; `touch /private/tmp/qa-p2-ctl-853625` → `Operation not permitted`; a write inside Q allowed | <1 |
| **build 1**: `env -i` (PATH `/usr/bin:/bin`, HOME/TMPDIR/COAGENT_TOOLS in Q, `RUSTUP_TOOLCHAIN=1.100.0`, `CARGO_TARGET_DIR=Q/ta`, `PK_B=Q/pkb`) `sandbox-exec -f Q/sb/net-write3.sb bash Q/ha/apps/desktop/scripts/package-mac.sh` | **exit 0**; `check-bundle: OK`; `CoAgent_0.0.1_aarch64-NOT-FOR-INSTALL.dmg` 8518129 bytes, sha256 `8144d8f4…` | 77 |

- **Printed commands:** `stage-programs.sh mac`; `cargo build --release --locked --target aarch64-apple-darwin … -p coagent-daemon -p coagent-cli -p coagent-mcp -p coagent-hook --bins` (remapped `Q/ha=/coagent, CARGO_HOME=/cargo, RUSTUP_HOME=/rustup`); `rustc --version`; `cargo tauri --version`; `(remapped: Q/ha=/coagent, CARGO_HOME=/cargo, RUSTUP_HOME=/rustup, CARGO_TARGET_DIR=/target)`; `cargo tauri build --target aarch64-apple-darwin --config src-tauri/bundle/macos.json --no-sign -- --locked`; `check-bundle.sh …`; `mv … -NOT-FOR-INSTALL.dmg`.
- **hdiutil:** records 1 and 2 show no image. `attach_cmp_q.py` 1→2: `equal; nothing of this build attached`; its control prints NEW + OURS-ATTACHED.
- **`createdmg.tmp.*`:** 5 → 6 (one new 0-byte file at 20:11).
- **Sandbox log from 20:10:40** (`/usr/bin/log show … sender == "Sandbox"`): 9 lines match `network-outbound|file-write`, all from system daemons (`coreduetd`, `spotlightknowledged.updater`). **0 network and 0 write denials by the build.**
- **The count** (`python3 -I`, every regular file of the `.app` with a Mach-O magic: 5, all `exec` by `listing.py`'s `kind_of`): Q, `/tmp/qa-p2-853625`, the copy root `Q/ha`, `Q/tools/cargo`, `Q/tools/rustup`, the two real tool paths, the drive root, my real home folder, `/.cargo/`, `/.rustup/` (the owner's needles given only on the command line): **0 for every needle in every program** (it was 428 at O). Ungraded counts, per program (coagent / coagent-app / coagent-hook / coagent-mcp / coagentd):
  - `/coagent/` 0/2/0/0/2 (the remapped repo);
  - `/cargo/` 212/435/69/89/272 (the remapped registry);
  - `/rustc/` 106/152/76/78/156: std's own `/rustc/<hash>/` paths, as shipped by rustup [DR];
  - `/rustup/` 0, `/target/` 0.

  Nothing else remains.
- **The lane's bundle-check line:** in build 1's log it printed `copy root in <each of 5>: 0` and `reported, not checked: HOME=0 CARGO_HOME=0 RUSTUP_HOME=0`.
  - **Planted red control:** `cp -R` of build 1's app into `Q/red/`, plus `printf '%s' Q/ha >> …/coagent-app`. The lane's check → `copy root in coagent-app: 1 (must be 0: /private/tmp/qa-p2-853625/ha)`, `check-bundle: FAILED`, exit 1. **Fires, naming the program.**
  - **Real red control** (build 2's unremapped app, by hand) → `copy root in coagent-app: 2 …`, `CARGO_HOME=426`, `check-bundle: FAILED`, exit 1. **Fires.** My count there: Q 428, the copy root 2, `Q/tools/cargo` 426.
- **Carried cells (L)/(K):**
  - `listing.py` vs `expected-mac-app.txt` at H: `equal to the closed list` (control prints one extra and one missing).
  - bundled = staged = `stage-hashes.txt` = target, all four sidecars.
  - Main program `cmp`-equal to `Q/ta/aarch64-apple-darwin/release/coagent-app`.
  - `bundle/dmg/` holds only the renamed image.
  - Byte probes: `developerExtrasEnabled` 0 ×5, `unsafe precondition` 0 ×5, the base CSP exactly 1 in coagent-app; control (planted) 1 and 1. **No R-N6.**
- **Finding L-1 (Minor):** check-bundle FAILS only on the copy root. `HOME`, `CARGO_HOME` and `RUSTUP_HOME` are "reported, not checked". In an owner build, `CARGO_HOME` = `<project>/tools/cargo` (env.sh) carries the drive, workspace and client folder names: build 2 shows 426 of them against 2 of the copy root. So a regression that dropped only the `CARGO_HOME` remap would ship those names with `check-bundle: OK`. [A2] item 4 asked only the copy root to be checked (see "against the coordinator").

## Item 3. F-3: TESTED; build 2; no R-N4
- **The lane's way of failing** (lane STATUS:661): a PATH shim `SetFile` that exits 1. `bundle_dmg:467` `SetFile -c icnC …` runs inside `if [[ -n "$VOLUME_ICON_FILE" ]]` (`:464`) AFTER the attach at `:431`, under `set -e` (`:10`). **So the lane's test fails after the attach: not hollow. I used the lane's way** (`Q/shim/SetFile`), not the first check's sandbox way.
- **Build 2** (`Q/hf` git copy, one edit: `package-mac.sh:96` `export CARGO_ENCODED_RUSTFLAGS` deleted; target `Q/tf`; `PK_B=Q/pkf`; no sandbox): **exit 1, 68 s**. The shim's line: `QA-R2 shim: SetFile fails on purpose (-c icnC /Volumes/dmg.GGDBqS/.VolumeIcon.icns)`. Then the script printed:
  `package-mac.sh: failed (exit 1) after the bundler started; checking for its images`
  `package-mac.sh: detaching /dev/disk4 (an image under /private/tmp/qa-p2-853625/tf left by the failed build)`
  `"disk4" ejected.`
  `package-mac.sh: no image under /private/tmp/qa-p2-853625/tf is attached`
- **Records 3 and 4:** both show no image; `attach_cmp_q.py` 3→4: `equal; nothing of this build attached`; its control fires. **No image under Q attached after the script exits.** Record 3 held no foreign image, so "never touches another image" is judged by reading (I may attach none myself). No three-step detach by me was needed.
- Leftovers in Q: `rw.80824.CoAgent_0.0.1_aarch64.dmg` (52466176 bytes) under `Q/tf/…/bundle/macos/`; no `/Volumes/dmg.*`; `createdmg.tmp.*` unchanged at 6.
- **By reading** (`package-mac.sh:100-106`): `index(image-path, "$target_real/") == 1`.
  - It is a prefix match on the image FILE's path, with a trailing `/`, against `pwd -P` of the target (`/tmp` resolves to `/private/tmp`).
  - `ours` is reset at each `====` and each `image-path`; only the first `/dev/diskN` line (the whole disk) is printed.
  - It never matches a mount point (`/Volumes/dmg.*`) or a name (`rw.*`) alone.
  - **It cannot select an image outside its own target folder.**
- **Finding L-2 (Minor):** "under its own target" is not "attached by this run". An earlier build's image under the same target that the owner has opened would be detached by a later failed build, with `-force` as the last step. Not R-N4. Fix: list the images before the bundler starts and detach only new ones.
- Not tested: a target reached through a link (does `hdiutil info` then show the resolved path? NOT ESTABLISHED; a mismatch leaves the image attached, which is the safe side).

## Item 4. The words F-4 to F-9, N-1, N-2: READ + by program; rated
**Sweep** (`W_sweep.txt`, 70 lines):
- **Swept:** the added lines of `git diff -U0 O H`; the lane STATUS from `## ADDENDUM-2` (519) to the end; the MERGE-IN NOTE (357-437). Two to nine phrasings per finding (listed in STATUS).
- **Not swept:** the coordinator's texts ([A2], ADDENDUM-3, the briefs); main's files; the lane's R1 record above STATUS:519 (kept unrewritten by rule, with corrections pointing back).

| finding | the lane's sentence at H | tested against | judgement |
|---|---|---|---|
| F-4 | package-mac.sh:16-25 | bundle_dmg:382, :431, :464-467, :481, :508, :550; builds 1, 2 | Mostly true: one attach at a hidden random mount point, detached on success (`:550`). The Finder-failure detach (`:508`) is skipped under CI. The script detaches only images under its target (build 2). The `rw.*.dmg` leftover is real (rw.80824…). **Two parts are wider than true or incomplete (W-1, Minor).** (i) "Every build leaves an empty createdmg.tmp.*": build 2 failed before `mktemp` (`:481`) and left none (6 → 6). (ii) It is silent on the transient `/Volumes/CoAgent` from `hdiutil create -srcfolder` (`:382`): my build-1 sandbox log shows `managedcorespotlightd … deny(1) file-read-metadata /Volumes/CoAgent` at 20:11:53, inside build 1's image step, so the path existed then. The lane calls it NOT ESTABLISHED. |
| F-5 | hooks.nsh:20-22, :53, :71, :77 "It stopped before copying or removing any file in this step; your CoAgent data was not touched." | installer.nsi:401-410, :555-565 | **True**, as scoped by "in this step". [V1]'s own words ("CoAgent's files and data were not touched") were wider; the lane tested and replaced them. |
| F-6 | pk_scripts.rs:4-5; BACKLOG text (STATUS:427-431) | package-mac.sh:149-158 | **True**; the commit message gets its BACKLOG text. |
| F-7 | STATUS:381, :386, :390, :625-626; hooks.nsh:117-121 | my final table | **True for set-ups built by tauri-bundler 2.11.0** (rows f-m). Wider than established (**W-2, Minor**): "every uninstall run by a CoAgent set-up … never during an upgrade" depends on later bundlers keeping ` _?=` (row n; the lane's own BACKLOG line says so). And "asked when the owner uninstalls himself" rests on NSIS's temp-folder name, UNVERIFIED until WO-P3 U8. |
| F-7b | STATUS:390, :626 "its 'Delete the application data' box is the window's browser storage only" | installer.nsi:649-663 | **Wider than true (W-3, Minor):** the box also deletes `HKCU\Software\CoAgent\CoAgent` and its `Installer Language` value (`:652-658`). The contents of the two `<identifier>` folders are UNVERIFIED in the lane's own table (STATUS:453-454). |
| F-8 | STATUS:392 | — | The Gatekeeper sentence is now marked UNVERIFIED. The next sentences (SmartScreen's "Windows protected your PC", Smart App Control) are unmarked general knowledge too (**W-4, Note**). |
| F-9 | STATUS:351, :355 | `tauri-utils-2.11.0/src/lib.rs:383-384` `#[error("resource path `{0}` doesn't exist")]` / `ResourcePathNotFound` (re-read) | **True.** |
| N-1 | new `pk_no_auto_merged_config.rs` | run in `Q/hs`: ok, red control 1 fired; by program vs `parse.rs:41-75`: 18 names, MERGED has 17, the difference exactly `tauri.conf.json` | **True.** |
| N-2 | BACKLOG STATUS:397-401 | [V1] (R) | **True** as measured by [V1] (not re-run: stage-programs.sh unchanged). |

## Item 5. Scope; what is re-run: TESTED; no R-N5, no R-N6
- **Owned-path filter** `git diff --name-only O H | grep -v -E '<owned>'`: prints nothing (8 paths, all owned). Control over `746f8d5..B` (must print): it prints 12 paths, among them `BACKLOG.md`, `apps/desktop/Cargo.toml`, `apps/desktop/README.md`, `src-tauri/src/{client,commands,views}.rs`, five `as_*` tests and `ui/app.js` (`scope.txt`).
- **`git diff --quiet B H -- <protected list>`:** exit 0. Control `746f8d5 B -- apps/desktop/README.md BACKLOG.md`: exit 1. No merge of main (section 0).
- **Map** (written before any run): package-mac.sh → (B), (L), (K) via build 1 and (I). check-bundle.sh → (L). hooks.nsh → item 1 and G1. tests → fmt/clippy/test. stage-programs.sh unchanged → (R) NOT re-run. M-2, M-3, M-4 and M-6 NOT re-run: the rules that caught them are unchanged (only additions in both tests; the `--no-sign`, `CI=true` and refusal lines are unchanged).

| run (cwd `Q/hs`, target `Q/th`) | exit | s |
|---|---|---|
| `cargo fmt --manifest-path apps/desktop/Cargo.toml --all --check` | 0 | 1 |
| `cargo clippy … --all-targets --locked -- -D warnings` | 0 | 28 |
| `cargo test … --locked --test pk_nsis_hooks --test pk_scripts --test pk_expected_lists --test pk_identifier_one_place --test as_web_view_rules --test pk_bundler_pin --test pk_no_auto_merged_config -- --test-threads=1 --nocapture` | 0 (7 × ok) | 15 |

- Red controls printed: as_web_view_rules 1-10, pk_bundler_pin 1-2, pk_expected_lists 1-2, pk_identifier_one_place 1, pk_no_auto_merged_config 1, pk_nsis_hooks 1-7, pk_scripts 1-7.
- **(I) stub runs** (`Q/hp`, the first check's stub shape in `Q/stub`; its control logs 1 line):
  - Run 1 `--for-owner` → `refused: the app identifier is still the placeholder; see the identifier card`, **exit 4, 0 stub lines**.
  - Run 2 → the first stub line is the first build command `cargo argv=[build --release --locked --target aarch64-apple-darwin --manifest-path Q/hp/Cargo.toml -p coagent-daemon -p coagent-cli -p coagent-mcp -p coagent-hook --bins]` with the three remaps (printed `+ cargo build …` by `run`).
- **R-N7:** the lane's RAN claims in ADDENDUM-2 agree with my runs. Its "before" (`copy root … 2`, `CARGO_HOME=426`) equals my build 2 exactly; "after" gives 0 in all five; its F-3 output shape matches build 2. **No contradiction.**

## Findings against the lane
| # | rating | where | what | reproduce | fix in words |
|---|---|---|---|---|---|
| L-1 | Minor | `apps/desktop/scripts/check-bundle.sh:103-118` | Only the copy root fails the check; `CARGO_HOME`/`RUSTUP_HOME`/`HOME` counts are reported only. In an owner build, `CARGO_HOME` (= `<project>/tools/cargo`) carries the drive, workspace and client folder names: 426 occurrences in an unremapped app, against 2 of the copy root. | build 2: `bash Q/hf/apps/desktop/scripts/check-bundle.sh Q/tf/…/CoAgent.app` → `CARGO_HOME=426` "reported, not checked" | Fail when the `CARGO_HOME` or `RUSTUP_HOME` count is above 0, as for the copy root; add a red control |
| L-2 | Minor | `package-mac.sh:100-123` | The detach selects every image whose file lies under the target, not only ones this run attached; an owner-opened earlier image there would be detached (`-force` as the last step) | by reading `images_ours` | Record `images_ours` before `cargo tauri build`; detach only images not in that list |
| W-1 | Minor | `package-mac.sh:23-24`; README text STATUS:370 | "Every build leaves an empty createdmg.tmp.*" is wider than true (a build failing before `bundle_dmg:481` leaves none); the transient `/Volumes/CoAgent` of `:382` is not mentioned (observed in build 1's log) | build 2: count 6 → 6; build 1 log 20:11:53 | "A build that reaches the bundler's Finder step leaves an empty createdmg.tmp.* …; `hdiutil create -srcfolder` also mounts a short-lived volume /Volumes/CoAgent" |
| W-2 | Minor | MERGE-IN README STATUS:381, :386, :390; owner rows :625-626; hooks.nsh:117-121 | "every uninstall run by a CoAgent set-up … never during an upgrade" holds only for set-ups built with the pinned bundler; "asked when he uninstalls himself" is UNVERIFIED until WO-P3 U8 | read row (n) and the lane's BACKLOG line STATUS:422-426 | Add "(set-ups built with this version's Tauri bundler; see BACKLOG)" and mark the owner-start question UNVERIFIED until WO-P3 |
| W-3 | Minor | STATUS:390, :626 | "its 'Delete the application data' box is the window's browser storage only" is wider than true: it also deletes `HKCU\Software\CoAgent\CoAgent` (`installer.nsi:652-658`); the folders' contents are UNVERIFIED | read `installer.nsi:649-663` | "…removes `%APPDATA%\<identifier>`, `%LOCALAPPDATA%\<identifier>` (the window's web data [UNVERIFIED]) and CoAgent's install-location registry key" |
| W-4 | Note | STATUS:392 | SmartScreen and Smart App Control sentences are unmarked general knowledge | — | Mark UNVERIFIED |
| N-a | Note | `pk_nsis_hooks.rs` (the "set outside" rule) | Counts only `StrCpy $CoAgentOwner `; another instruction setting it would pass | — | Count every `$CoAgentOwner` write (any instruction whose first operand is it) |
| N-b | Note | lane STATUS:555 | The "downgrade, passive" row omits `.onInit`'s abort when downgrades are off | — | Add it |

**No NO GO: there is no closed fix list for the build seat.** The Minors can ride with the merge-in or a later lane.

## Findings against the coordinator
- **C-1 (a corrected literal of this brief):** the brief's `cargo fetch` (§3) does not bring `tauri-cli-2.13.0` or `tauri-bundler-2.11.0` into `Q`'s registry, but the lane's new `pk_bundler_pin` reads both from `$CARGO_HOME/registry/src`. I copied the two crate folders from `<reg>` into Q's registry (`diff -r` equal; no network).
- **C-2 (I corrected my own STATUS):** two section times I first wrote were wrong and are corrected in place (said there).
- **D-3 (later bundlers; ruled a finding here, never a NO GO):** the guard is safe only while every set-up that runs this version's uninstaller appends ` _?=` (or /UPDATE, /P, silent). `pk_bundler_pin` turns red when THIS project's kit moves (CLI 2.13.0 → bundler 2.11.0 lock, `reinstall.nsh:241-246`, `installer.nsi:468`, line for line; both red controls fired). It cannot protect a PC that runs a set-up built elsewhere or later. **I agree with the lane:** only option b (no delete branch) is safe against every future bundler. That is the owner's card to decide.
- **D-4 (the positive side's source):** the NSIS 3.13 temp-folder shape (`~nsu%X.tmp`) the guard depends on comes from the lane's agent-fetched quote of `Main.c` v313 ([S]). This check could not re-read it (network closed). Project rule 6 asks documentation behaviour to be re-read that day with its URL. Friday may want that re-read before WO-P3. A wrong shape would make the owner's question never appear (option b in practice), never a deletion.
- **[A2] item 4** ordered only the copy root to be counted as a gate. The tool home paths, which hold the owner's folder names in an owner build, were only to be "searched". L-1 follows from that order.

## For the work orders (item 1's document: lane WO-P3, STATUS:701-767; each command CHECKED BY READING or CANNOT JUDGE)
- **Present:**
  - two builds 0.0.1/0.0.2. The version is changed only in the scratch clone `C:\c2c\mU2` (`tauri.conf.json` `"version"` replace), with `git diff --stat` and `Select-String` checks.
  - a throwaway profile (`USERPROFILE=C:\c2c\up\prof` for every set-up and uninstaller via `cmd /c set …&&`) and a planted `…\AppData\Local\CoAgent\data\marker.txt`: the folder the hook computes (`ReadEnvStr … USERPROFILE`, hooks.nsh:37-44). CHECKED BY READING.
  - walks U0-U9: U1 = (f) upgrade; U2 = (k) downgrade with Tauri's box ticked; U3 = cancel; U4 = (l2); U5 = (g); U6 = (h) same-version passive; U7 = (i) silent downgrade; U8 = (a)'s command line (positive control, answer Yes); U9 = the ruled No.
  - the marker recorded after each walk; a STOP if the question appears in U1-U7.
  - the writes outside `C:\c2c` named (the two HKCU keys and the Start-menu shortcut), with WO-P1's "no registry write" rule explicitly amended for this order ("It differs … in exactly these points") and its own card.
  - named in the lane STATUS as THE proof.
- **WO-1 (Minor):** the process line `Get-CimInstance Win32_Process | Where-Object { $_.Name -like 'Un*.exe' -or $_.Name -eq 'uninstall.exe' }` may miss NSIS's copy. Its compiled name was not read (lane STATUS:540; in the NSIS I know it is `Au_.exe` [GK]). Filter on `ExecutablePath -like '*\~nsu*'` as well.
- **WO-2 (Minor):** the undo is incomplete.
  - `HKCU\Software\CoAgent\CoAgent` (written `installer.nsi:444`) is removed only when Tauri's box is ticked (`:652`), so after U9 (box unticked) it remains.
  - Step 6 does not check it, and step 0's `Test-Path 'HKCU:\Software\CoAgent'` → False would then STOP any re-run.
  - Name it, check it at the end, and say how it is removed (the box in U9, or a named `Remove-Item` on the card).
- **WO-3 (Note):**
  - The walks put the data folder OUTSIDE the install folder (`C:\c2c\up\prof\…\data` vs `/D=C:\c2c\up\inst`). A real install has `data\` INSIDE `$INSTDIR` (`%LOCALAPPDATA%\CoAgent`), where the template's non-recursive `RMDir "$INSTDIR"` (`:599`) and the reinstall page's `RMDir "$PreviousInstallDir"` (`reinstall.nsh:277`) act on the folder that holds `data\`. Add one walk with the install folder = `C:\c2c\up\prof\AppData\Local\CoAgent` [DR].
  - Not walked: the D-1 case (MANUPRODUCTKEY gone before an upgrade, `_?=` empty), a set-up with `/UPDATE` (j), owner `/P`/`/S`/`/UPDATE` uninstalls (c-e), and a passive UPGRADE (h, upgrade). Each is a short walk.
  - The PC script has no copy-root count over its built `.exe` files (CANNOT JUDGE what they embed): add a count of the clone path to WO-P3 step 3's report.
- CANNOT JUDGE: whether the helper can click NSIS pages (the order leaves it to the coordinator); that `set USERPROFILE` leaves `$TEMP` and `$LOCALAPPDATA` unchanged (general Windows knowledge: they come from `TMP`/`TEMP` and the shell folder API, UNVERIFIED); the WebView2 bootstrapper download if the runtime is absent (`webview2.nsh:47-68`, not named in WO-P3; normally present on Windows 11 [GK]).

## For the owner, in plain words
On the PC, installing a newer, older or the same CoAgent over an old one can no longer show "Keep your CoAgent data?": the old uninstaller now asks only when you uninstall CoAgent yourself, and only if it can see it was you. Otherwise it keeps your data and asks nothing. I read this from the installer's template; nothing was run on the PC, and the PC test (WO-P3) is what will prove it. On the Mac, the built app no longer carries any of this machine's folder paths, and a failed image build now cleans up its own hidden disk image (I made one fail on purpose and saw it detached).

## What was NOT checked
- The generated `installer.nsi` (only the pinned template was read); any install, uninstall or upgrade on either machine; NSIS's source and manual (the temp-copy folder shape is [S]/[GK]).
- The PC build (`package-windows.ps1` never parsed or run) and what a PC build embeds.
- The app or any bundled program started; the image's contents (no mount; the `.app` was read in the bundler's output folder).
- Cells not re-run by item 5's map: (R), the integration tests, the README block, the `TAURI_CONFIG` negative, root programs, mutants M-1 to M-6.
- F-3 with a foreign image attached (I may attach none), and with a target reached through a link.
- The limits of every closed set: the 14 rows of the F-1 table; one guard mutant; two builds; the needle list of item 2 (11 graded, 6 ungraded); the word sweep (70 lines, the phrasings listed); the G1 list.
