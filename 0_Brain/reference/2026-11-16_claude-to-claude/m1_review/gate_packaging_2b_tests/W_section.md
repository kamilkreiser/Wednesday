
## T. r0 and the six mutants [RAN 13:00-13:05; T_r0.log, T_k1..k6.log, K_diffs.txt; lean profile CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0, --offline, seven tests, each its own empty target Q/t_<copy>; df before each: /private/tmp 73→67 GiB, /Volumes/Laptop-DEV 85 GiB; heavy_runs 0 each]
Each log shows `Compiling coagent-app v0.0.1 (/private/tmp/qa-2b-3a0440/<copy>/apps/desktop/src-tauri)`.
- **r0** (BASE + head's two test files): RED, `pk_scripts.rs:474:15`: `called Result::unwrap() on an Err value: "package-mac.sh: a failed hdiutil info when the images to detach are listed is not said (no detach was tried)"`. The other six tests ok, pk_nsis_hooks among them (items 1, 3, 4 pin what BASE has), as the blind list said.
- **k1** (D3, item 1: `    { $0 = $1 " " $2 " " $3 }` before pm:143): **SURVIVES**: 7 × ok, `=== test exit 0`, its 54 control lines = the head's. Stand-in world e (target `tar get`): no detach, `no image this build attached under <T> is attached` while disk93 stays attached. K-9's effect without K-9's edit.
- **k2** (AFTER-BLIND K-11, pm:169's echo removed): RED at ps:474 on `"…is not said (no detach was tried)"`: item 2's own assertion. Six others ok.
- **k3** (AFTER-BLIND K-12, ps1:101 `$code = 0`): RED at ps:474 on `"package-windows.ps1: the pin's refusal is not tied to the pin's own exit code (the PC guard)"`: item 3's own assertion. Six others ok. (K-8 = control 19, red at the head.) Ruling 4: neither survives.
- **k4** (item 4 on disk, `    Pop "$CoAgentOwner"` in POSTUNINSTALL): RED at `pk_nsis_hooks.rs:299:15` on `"$CoAgentOwner is named in other code lines than its two writes and its one read: [\"StrCpy $CoAgentOwner 0\", \"StrCpy $CoAgentOwner 1\", \"${If} $CoAgentOwner == 1\", \"Pop \\\"$CoAgentOwner\\\"\"]"`: item 4's own assertion (N-a passed it: a quoted operand). Six others ok.
- **k5** (D1, `  new="$(images_ours)"` between pm:171 and :172): RED, NOT as the blind list predicted: `pk_scripts.rs:738:5` `assertion left != right failed`, i.e. control 18's own `assert_ne!` (its replacen anchor, the five lines pm:168-172 as one text, no longer matches). No `check()` rule fails (`check(&t).unwrap()` at :474 passed). Six others ok. So the list-to-loop tie that BASE's loop line carried is held at the head only by control 18's search text, not by a rule; world a shows the harm a rule would have to stop: disk91, the before-record's foreign image, detached.
- **k6** (D2, pm:42 `set -eu`): **SURVIVES**: 7 × ok, 54 control lines = the head's. World g: BASE's output (no NEW line, no detach). Item 2's line, and 2a's RECORD and NOT-known lines, rest on pm:42, which no rule pins.

## W. Words (read against the runs above) [13:06]
Comments added or changed (true / wider / false):
- pm:14-16 "counts the repository's path, HOME, CARGO_HOME and RUSTUP_HOME in every program of the bundle (each must be 0)": TRUE (check-bundle's loop, pinned ps:78-97; unset/short also fails, not said: narrower, not false).
- pm:27-32 header, "if it fails when the images to detach are listed, that no detach was tried": TRUE (rows g, g0, f at head).
- pm:137-138 F-3 "detach only the images under OUR target folder that are not in the record made before the build": TRUE (rows a, b).
- ps:21-26 ("K-4's edit in this shape", "the refusal made a no-op"): TRUE (controls 10b, 15, 16).
- ps:27-31 (red 17/18/19 = K-9, the old silent loop, K-8; closing lines shown by stand-in runs): TRUE.
- ps:149 DETACH_LIST, ps:162 WIN_GUARD, ps:373, ps:396: TRUE.
- ps:156 "the path captured whole ($0)" and ps:361 "the file captured whole, not its first word (a target with a space)": WIDER than the rule (k1: the file cut at its first space, every rule green).
- pn:13-16 "(any case, any form) are exactly its two writes and its one read … Not caught: a name built by `!define` (`$${X}`)": "any form" WIDER (its next sentence names a form not caught); the limit NARROWER than the gap: a macro PARAMETER (`!macro M V` / `StrCpy $${V} 1` / `!insertmacro M CoAgentOwner`) is not caught and is not a `!define` (by reading; makensis not run). Product effect: none found (OWNER_RUN and QUESTION_HEAD are exact, so no write can sit between the guard's computation and its read).
- pn:80, pn:281, pn:363: TRUE for the forms named.
Closing lines the script prints, at head: the NEW line (pm:169) TRUE in g, g0, f (no detach call follows). "no image this build attached under <T> is attached" TRUE in e, g0, k, n, a, b (state after holds no image of this build under T); FALSE only in mutant k1. NOT known lines TRUE in f, h, k. "still attached"/"left alone"/"not attached now" TRUE against the state after in g, s, a, b.
MERGE-IN (lane STATUS, as documents, against f7a9381):
- 5b identifier paragraph (:629): "outside the folders `target`, `gen`, `binaries` and `node_modules`" = SKIP_DIRS, pk_identifier_one_place.rs:67, skipped by folder name at any depth (:85): TRUE. The socket marked "(reasoned from the plugin's source; no app was started)": TRUE as a label. Appended under `## PART 2b`.
- 5b README step 2 (:630): its anchor "…if it fails afterwards, it says it cannot tell what is still attached" is the 2a appended line :524 (the anchors chain); the added clause TRUE (rows g, g0, f). Appended.
- 5c BACKLOG line (:631-638): workspace shape; facts TRUE (ALLOWED pk_identifier_one_place.rs:61-65; nothing pins the value). Appended.
- 5d C-4: README.md:108-112 at f7a9381 still begins "The identifier `org.example.coagent` is a placeholder" (git show): the lane's claim (:606) TRUE; the replacement at :296-300 still applies, its anchor holds.
- Appended, not rewritten: the C-4 text is at :296-300, the lines the PART 2b brief (12:35, before the round) cites; the new lines are at :628-638. The lane STATUS is not under git: an edit above :296 that kept the line count cannot be excluded (NOT CHECKED further).
- Lane line numbers (:604): F-3 comment "`package-mac.sh:136-137`" is pm:137-138; header "`:28-31`" (changed lines pm:31-32). Note.
- Ruling 8: `/private/tmp/qa-2a-d02748` last modified 11:40; `find … -newermt '2026-12-07 12:00'` → 0 files: nothing written there in the round (the lane's :649 holds).
