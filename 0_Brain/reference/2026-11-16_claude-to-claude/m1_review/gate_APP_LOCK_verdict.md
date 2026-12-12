VERDICT: GO WITH NOTES — head 4e6673a3e92e539b97cfbb142682ef680f11bb2f

Check seat QA-APP-LOCK (Opus), first independent check of lane APP-LOCK, 2026-12-12 17:35 to 18:10 AEDT. `Q` = `/private/tmp/qal-c2fcc7`. B = `7034b233cfd781eec5802c97550e67fd95d0bacb`. Brief: `2026-12-12_coagent_QA-APP-LOCK_check_brief.md`; its AFTER-BLIND file binds it. Evidence: `gate_app_lock_tests/`.

## BLUF
- **The fault is real at the base and gone at the head.** At B the locked app build is refused (exit 101) before it compiles anything; at the head it builds.
- **The change is exactly what was ordered:** two files, five added lines each, no line removed. The lock gains `coagent-scanner` and its name in the daemon's list, nothing else, and cargo's own re-resolve leaves it byte-identical.
- **Every locked command passes at the head**, from a clean copy and empty targets: build, clippy, root build, tests 164 passed / 0 failed / 0 ignored, the bundler pin, four licence runs.
- **Ready to land:** `main` still read B at 18:09, so the joined tree is the head itself. Lanes cut from an older `main` need their own merge-in of `main` after the landing. No finding asks for a lane fix; the notes are a wording correction in BACKLOG and points for the coordinator.

## Section 0 facts
- `ls-remote` 17:35:36 to 17:35:38: `app-lock` = HD, `main` = B (= MI). Both `commit`. `B HD` rc 0, control `HD B` rc 1. `B..HD` is one commit with the one parent B, dated 2026-12-12 17:05:21 +1100.
- The lane's last two lines: HD, `READY FOR QA APP-LOCK`. Folder count 0 before, 1 after. Node v26.8.1, Python 3.12.15.
- Toolchain proof: `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)`. Every cargo log prints `Q/tools/cargo/bin/cargo` and `rustc 1.100.0 (0ef1bc386 2026-11-09)`; none installs anything.
- `COAGENT_RED*` variables 0 (control `HOME` 1). Disks 48/31 GiB at the first read, 37/31 at the last.

## The blind part
Blind list complete 17:37:23; AFTER-BLIND first opened 17:37:23 (the next command). The list is whole in STATUS_QA_APP_LOCK.md: BL-1 and BL-2 the lock kinds, BL-3 the evidence, BL-4 the entry's ten claims, BL-5 whether any app test reads the app's lock, BL-6 a pin run that compares nothing.
- The AFTER-BLIND held and I did not: the parser trap of M1 ((d) empty must count as outside); the trap that `log 89d2e8b..B` on the app lock also prints `23b11ba`; its seeded wording findings; its expected counts.
- I held and it did not: BL-5 (read: no app test reads the app's own lock); BL-6; a check of the lock's top-level keys; the checksum change as a run.
- Planted mutants already in my list: M1, M2, M3 (each once; my OWN-1 is the same class as M3).

## Point 1. The fault at B: GO
`fault.log`, 17:36:28 to 17:36:38 (10 s), `exit=101`, no `Compiling` line:
`error: cannot update the lock file /private/tmp/qal-c2fcc7/m/apps/desktop/Cargo.lock because --locked was passed to prevent this`
The tree afterwards against a fresh copy of B: 1861 paths, 0 differ.

## Point 2. Scope and lock: GO, GO, GO
`scope.log`, 17:37:47 to 17:37:48. Every control fired.
- Paths: exactly `BACKLOG.md` (5/0) and `apps/desktop/Cargo.lock` (5/0). Root lock blob `ea46eba924903eaa4a40ab3c12b7163ae798b31b` at both. No line under `crates`, the manifests or the app's source (control: 126 files).
- Lock, by my own parser (530 packages old, 531 new, 164 root): (a) removed none; (b) changed none; (c) added `coagent-scanner` 0.0.1 alone (root lock 0.0.1; no source, checksum or dependencies); (d) exactly `coagent-daemon` gaining `coagent-scanner`, losing nothing; (e) none; top-level keys unchanged.
- The five `+` lines: ` "coagent-scanner",` kind 2; `[[package]]`, `name = "coagent-scanner"`, `version = "0.0.1"` and the blank line kind 1. No `-` line.
- BACKLOG: B's file (468 523 bytes) is a byte prefix of HD's (469 585). The 1 062 added bytes are one entry, byte-equal to the order's block with the fills `101`, the error line above (path cut) and `2026-12-12`.

## Point 3. The locked commands at HD: GO
Clean archive of HD, own empty targets, `--offline`, one run at a time under the slot rule. No run was void and none was red.

| step | start to end (AEDT) | s | result |
|---|---|---|---|
| 3a build | 17:50:45 to 17:51:19 | 34 | `exit=0`; 303 `Compiling` lines, with `coagent-app v0.0.1 (/private/tmp/qal-c2fcc7/h/apps/desktop/src-tauri)` |
| 3b clippy | 17:57:04 to 17:57:18 | 14 | `exit=0` |
| 3c root build | 18:03:03 to 18:03:21 | 18 | `exit=0`; `coagent-daemon v0.0.1 (/private/tmp/qal-c2fcc7/h/crates/coagent-daemon)` |
| 3d tests | 18:03:43 to 18:07:27 | 224 | `exit=0`; 68 result lines, all ok: **164 passed, 0 failed, 0 ignored**; no `panicked at` |
| 3e pin | 18:07:49 to 18:07:50 | 1 | `exit=0`; `pinned: tauri-cli-2.13.0 at …/tauri-cli-2.13.0, tauri-bundler-2.11.0, reinstall.nsh:241-246, installer.nsi:468` |
| 3f deny, 4 targets | 17:39:59 to 17:40:05 | 6 | four times `licenses ok`, `exit=0` |

- Counting rule: every line beginning `test result:`, figures added by `sums.py`; the list per target is `sums.log`. The lane claims 164 / 0 / 0 over 68 lines: equal.
- Warnings: one, in the root build: ``unused workspace dependency `rand_core` `` (root manifest, older than this lane).
- Targets: `Q/th` 1.4 GB, `Q/thr` 315 MB. After every run no process of a test was left. The lock in `Q/h` is unchanged after all runs; the build wrote four generated files under `src-tauri/gen/schemas`.

## Point 4. Smallest and stable: GO
17:38:08 to 17:38:14. Before, after `--locked` (exit 0) and after the plain run (exit 0): always `39dcf3b18daf7835ec5e73137f1242b12026c11dadbfe50e599f713dad1987e2`. The plain run prints no Locking, Adding, Updating or Removing line; 0 paths differ from the untouched copy.

## Point 5. The join: GO
Second read, 18:09:19 to 18:09:22: `main` = B = MI. MI is an ancestor of HD, so the joined tree is HD itself and its runs are point 3's.

## Point 6. Names: GO
`names.log`: 0 hits in the added lines and 0 in the message for each group (owner's names, accounts, machine, coordinator seats, home path, volume path, drive, card-id shape). Planted controls 1 and 1. The message carries the tool trailer `Co-Authored-By: …`: listed, not a finding.

## Point 7. Two seats: GO on the runs; GO WITH NOTES by the letter of one row
- Every step log is WHOLE; none is cut. Before 16:44, first seat: fault, metadata, lock diff, helper, deny, pinver, build (16:11:49 to 16:12:24). After 16:56, second seat: clippy, root, test, pin, then prefix, commit, F1, names, remote. The table is in STATUS.
- No result the READY rests on comes from an unfinished run. Clippy, test and pin reused the first seat's finished target; my own runs did not and agree.
- The row "a tree other than B with only the lock changed" is met by its letter: fault and metadata ran on clean B, prefix and commit with BACKLOG.md changed too, F1, names and remote at HD. Each is the tree its step was ordered on. A Note on the record, no defect.

## Point 8. The BACKLOG entry: GO WITH NOTES (one NOTE, by RULED 14)

| claim | read by | result |
|---|---|---|
| No check or merge step builds the app with `--locked` | `grep --locked` at HD over `apps`, `scripts`, `ci`; `scripts/check.sh`:12-13, `ci/proposed-workflow.yml`:26-28 | true: these build the root workspace, which excludes `apps/desktop` (root `Cargo.toml`:20) |
| The app is its own workspace, `apps/desktop/Cargo.toml`:4-6 | `show` | true |
| Locked builds: README:106, :108, :112; `package-mac.sh`:106, :218; `package-windows.ps1`:100, :157 | `show` of each line | true and complete; the other hits are root builds, printed text, comments or test strings |
| 89d2e8b added the dependency and updated only the root lock | `show --stat` | true of the two locks (the commit also changes four source, test and script files) |
| At 7034b233 the locked build exited 101 with the quoted message | my point 1 | true, word for word with the folder cut |
| No check or merge step after that commit built the app locked | none | not testable: What was NOT checked |
| "the repository has no CI" | `ls-tree`, `ci/proposed-workflow.yml`:1, README:31 | **narrower than the tree**: nothing runs, but an inactive proposal exists. The coordinator's words: NOTE |
| The lane owns only the lock and this entry; README:106 is the proposed step | the lane brief, section 3; `show` | true |
| Discovered 2026-12-12, lane APP-LOCK | commit date | true |

## Cell (M). Mutants
Each in a fresh archive of HD, equal to the untouched copy before its edit and different in the lock alone after it; the second application was refused each time.

| mutant | `cargo metadata --locked` | my parser | grade |
|---|---|---|---|
| M1, the daemon's line dropped | exit 101, `cannot update the lock file …` | outside ((d) empty) | killed |
| M2, combine 4.6.9 to 4.6.99 | exit 101, ``error: failed to select a version for the requirement `combine = "^4.1.0"` (locked to 4.6.99)`` | (b) and (e) | killed; a Note on the expected line |
| M3, an unneeded package entry | **exit 0**; the fallback build **exit 0** too (18:08:12 to 18:09:09, 57 s) | (c), no root version | survives both; equivalent, proof below: no finding on the lane |
| OWN-1, unneeded `coagent-mcp` entry | **exit 0**, against what I wrote | (c), an extra entry | survives; equivalent, same proof: GO. Not built |
| OWN-2, combine's checksum changed | exit 101, `checksum for combine v4.6.9 changed between lock files` | (b) | killed as written |

**Equivalence proof, M3 and OWN-1** (`orphan.log`, 17:38:54 to 17:39:06). What is distinguished by no locked command: the packages, versions, sources, features and edges cargo resolves.
1. The whole `cargo metadata --locked` output (2 874 454 bytes, 531 packages, 531 graph nodes) is byte-equal to HD's once the folder name is put back; a one-byte control is seen. The extra entry is not in the graph, so no build can use it.
2. The entry has no source and no package lists it. A plain `cargo metadata --offline` removes it and writes HD's exact lock bytes.

**The limit of that proof:** the file itself is not the smallest lock. The `--locked` commands do not hold "nothing else"; point 4's plain run and the parser do, and both are clean at HD. Only entries without a `source` line were tried.

## Findings against the lane
None that asks for a change. One Note, on the record only: point 7's row met by its letter.

## Findings against the coordinator
1. **BACKLOG wording (NOTE, for the landing).** `BACKLOG.md`:2476 at HD, "the repository has no CI". In words: "the repository runs no CI (`ci/proposed-workflow.yml` is a proposal, not active, and builds only the root workspace)".
2. **The AFTER-BLIND's reasoning on M3 is wrong.** `--locked` accepts a lock with an extra entry that has no source. So the step the BACKLOG entry proposes (a locked app build in merges) catches a missing or wrong entry, not an unneeded one. Fix in words: add a plain `cargo metadata --offline` and require the lock unchanged.
3. M2 is refused with another error line than expected.
4. Point 7's row on the tree should name the locked-command logs only; its letter also covers steps ordered on other trees. The AFTER-BLIND's "every one of those logs" at B with the lock changed is likewise too wide.
5. Wording in the lane brief, confirmed: `package-mac.sh`:106 is a test build, not the app build (:218); the `--stat` last line begins with a space; the added line is 682 at HD.
6. No literal of the check brief had to be corrected.

## Merge readiness
- Rests on `app-lock` = HD (17:35) and `main` = B (18:09). Ready; the landing is the coordinator's act. If `main` moves first, the join is unchecked.
- Other lanes: every lane cut from a `main` before this landing meets the fault in the app's locked build until it merges `main` in afterwards. Only a lane whose work reaches the app's locked build meets it there.

## For the owner, in plain words
The desktop app could not be built from the current main version. One of its record files, the list of parts the app is made of, had not been updated when a new part was added yesterday. This change adds the missing part to that list and nothing else. I built the app's code from a clean copy with the fix, and it builds; all of its automatic tests pass. Once this lands, that obstacle to your own test is gone. Still waiting: the landing itself, and the full installer for Mac or PC, which this check did not make.

## What was NOT checked
- The full Mac package (`package-mac.sh` whole, :218); the PC builds (`package-windows.ps1`:100, :157); any signed or installed app; the owner's own test.
- `cargo fmt` (no source line changes); the README commands without `--offline`.
- Anything landing on `main` after 18:09:22.
- The claim that no check or merge step after 89d2e8b built the app locked.
- An unneeded third-party entry (with a source line) in the lock; a full build of OWN-1.
- RULED 1 made me cut nothing.

## Voids, stops and slips of mine
- No void run, no STOP.
- My chain of heavy runs first read the slot at 17:40:44, before the 5-minute wait from 17:39:06 was over. I stopped it by its own pid before any run and began it again at 17:45.
- Waits: 17:39 to 17:50 (build), 17:51 to 17:57 (clippy), 17:57 to 18:03 (root build).
- My leftover listings show only my own STATUS loop and its shell; it has ended.

## Evidence form and what `Q` holds
- `added.ctl.hex` is stored as hex because it holds a planted name-shaped line; the sha256 of its raw bytes is beside it. `item0.log` and the `left-*.log` files stay in `Q` because they hold this machine's user name or the workspace path; their results are written above and in STATUS.
- `Q` is 3.0 GB: trees, targets, logs, programs. A restart empties `/private/tmp`; the copied logs keep every result, so none needs a re-run unless a binary or tree itself is wanted.
