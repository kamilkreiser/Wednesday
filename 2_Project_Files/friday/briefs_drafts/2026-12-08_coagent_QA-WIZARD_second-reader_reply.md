**Second reader: QA-WIZARD pair**

## 1. Summary
- **Counts:** BLOCKER 0, MAJOR 9, MINOR 10.
- **MAJOR 1 (leak):** (P) lists the four gaps in the page-test stand-in that only the AFTER-BLIND §4 should hold.
- **MAJOR 2 (leak):** (W) points the seat at what reload and LAUNCH do after a Save during a session. That is the drafter's [DR] in §4.
- **MAJOR 3 (leak):** (C) names exactly the rows behind the page-typed work folder finding, the shared-name exclude rule and the waiting-invitation choice. Runs only start after the AFTER-BLIND is open, so moving these rows there costs nothing.
- **MAJOR 4 (leak):** the brief's line 53 says which functions read the process's environment, which contradicts the lane promise quoted on line 16. That is a defect reading.
- **MAJOR 5:** `env.sh` points CARGO_HOME and RUSTUP_HOME into `<tools>`, so cargo writes under `<proj>`. Two rules in the brief forbid that.
- **MAJOR 6:** under N7, an offline `cargo deny` that fails only for want of the network would be a NO GO. Ruling 3 says report it.
- **MAJOR 7:** N2's clause "or a page file calling one" contradicts ruling 8 and AFTER-BLIND RULED 4.
- **MAJOR 8:** ruling 4 is incomplete. The brief gives no command, never says "reported, not repaired", and ignores that other processes write that folder. There are six other claude seats on this project right now.
- **MAJOR 9:** ruling 6 asks the verdict to say in plain words which folders a page could save. The pair is missing that sentence.

**FOR FRIDAY**
- (a) Confirm the `<tools>` exception in block 5. The only alternative is a Q/tools with its own registry, which needs a fetch.
- (b) Confirm my N7 wording for a deny step that fails offline.
- (c) Set the grade for a lane page file that calls the dialog and is refused. I wrote "finding, not N2"; Major is my proposal.
- (d) Ruling 4 cannot separate the suite's writes from the owner's own CoAgent or another seat's suite. Say whether a difference is ever graded.
- (e) Ruling 2 against the brief's "cut MW-6 first": I kept all six mutants.
- (f) Ruling 6: a page can save `~` or a `~/.claude`-shaped folder, and LAUNCH then starts Claude there. Grading that as a Note may undersell it. Your call; I did not reopen it.
- (g) I ran `cargo-deny --version` once. It built nothing and used no network, but it breaks "run no cargo" as written.

**NOT CHECKED**
- Whether cargo-deny 0.20.2 runs `check licenses` offline, and which flags it takes.
- The Tauri mock runtime.
- Whether the dialog crate's `build.rs` writes into the registry under `<tools>`.
- The `index.html` ids and side blocks; the bodies of wz_folders, wz_writes_confined and wz_words.
- Whether the owner's real CoAgent folder exists (not looked at).
- Whether `<bl2>` cell (N) fits this lane.

=== BLOCKS FOR check_brief_DRAFT.md ===

### REPLACE 1 (finding 10)
<<<OLD
passes emptily, or fires for another reason than the one it prints (the page tests' stand-in document included);
OLD>>>
<<<NEW
passes emptily, or fires for another reason than the one it prints;
NEW>>>

### REPLACE 2 (finding 11)
<<<OLD
show --remerge-diff X` (git 2.36 or later; say your version)
OLD>>>
<<<NEW
show --remerge-diff --format= X` (git 2.36 or later; say your version; `--format=` keeps the merge's message out of the blind part)
NEW>>>

### REPLACE 3 (finding 12)
<<<OLD
--format='%H %P %s'
OLD>>>
<<<NEW
--format='%H %P'
NEW>>>

### REPLACE 4 (finding 13)
<<<OLD
`ls -la ~/Library/LaunchAgents | shasum -a 256` (record 0);
OLD>>>
<<<NEW
`mkdir /private/tmp/qwz-00e5f63` (it did not exist: `STOP Q1` above), then `ls -la ~/Library/LaunchAgents > /private/tmp/qwz-00e5f63/la0.txt` and its `shasum -a 256` (record 0; other programs on this Mac write that folder, so at the end a difference is laid out name by name, and only a name holding `coagent` (any case) that appeared or changed during the check is a finding);
NEW>>>

### REPLACE 5 (finding 5)
<<<OLD
Nothing under `<proj>` but your STATUS file.
OLD>>>
<<<NEW
Nothing under `<proj>` but your STATUS file, with one exception you never write yourself: cargo and rustup run with `CARGO_HOME` and `RUSTUP_HOME` inside `<tools>` (what `env.sh` sets) and keep their own lock and cache files there; with `--offline` they download nothing. Never give `<tools>` or a path under it to any command as a place to write.
NEW>>>

### REPLACE 6 (finding 15)
<<<OLD
the clean copy the suite runs in; never edited)
OLD>>>
<<<NEW
the clean copy the suite runs in; never edited by you: a build writes `apps/desktop/src-tauri/gen/`, which the repo's `src-tauri/.gitignore` names, into each tree it builds)
NEW>>>

### REPLACE 7 (finding 16)
<<<OLD
each mutant `Q/m<n>` (from `H`, one edit).
OLD>>>
<<<NEW
each mutant `Q/m<n>` (from `H`, one edit), and `Q/hk` for (G)'s optional run only.
NEW>>>

### REPLACE 8 (finding 14)
<<<OLD
Every cargo command runs `--offline` and `--locked`, with `CARGO_NET_OFFLINE=true` in its environment, and `CARGO_TARGET_DIR` set.
OLD>>>
<<<NEW
Every cargo `build`, `clippy` and `test` runs `--offline` and `--locked`; EVERY cargo command (`fmt` and `deny` too, which the README runs without those flags) runs with `CARGO_NET_OFFLINE=true` in its environment and `CARGO_TARGET_DIR` set.
NEW>>>

### REPLACE 9 (finding 16)
<<<OLD
`Q/tm<n>` (each mutant).
OLD>>>
<<<NEW
`Q/tm<n>` (each mutant), `Q/thk` ((G)'s optional run).
NEW>>>

### REPLACE 10 (finding 4)
<<<OLD
`setup::addon::at_start`, `addon::run`, `addon::last` and `setup::state` take the PROCESS's environment and would write the add-on into the HOME they find. Your harness never calls any of them nor any `cmd_*`; it calls only the functions that take their environment and folders as arguments (
OLD>>>
<<<NEW
Before you write the harness, list in STATUS every function under `src/setup/` at `H` that reads the PROCESS's environment rather than taking it as an argument (find them yourself, with every function they call). Your harness never calls any of them nor any `cmd_*`; it calls only functions that take their environment and folders as arguments, each checked at `H` (
NEW>>>

### REPLACE 11 (finding 16)
<<<OLD
Optional, only in your own copy `Q/hx`, only if it builds with `--locked --offline` and changes no `Cargo.lock` byte: Tauri's mock runtime (its `test` feature) asked for `plugin:dialog|open` with the app's real capability; if you cannot make it load the app's capability, say so and leave it READ.
OLD>>>
<<<NEW
Optional, only in its own copy `Q/hk` (from `H`; its only changes are your one test file and the `test` feature on `tauri`, both shown by `diff -r -x gen Q/h Q/hk`), its own empty target `Q/thk`, built `--locked --offline` with `CARGO_NET_OFFLINE=true`: Tauri's mock runtime asked for `plugin:dialog|open` with the app's real capability. No window, no network, no `Cargo.lock` byte changed (`cmp` of `Q/hk`'s lock against `Q/h`'s after the build). If it would need any of those, or you cannot make it load the app's capability, it is not run: say so and leave it READ.
NEW>>>

### REPLACE 12 (finding 3)
<<<OLD
a work folder that is `/`, the home itself, CoAgent's own folder, a folder shaped like a Claude Code settings folder inside the home, a relative text,
OLD>>>
<<<NEW
a work folder that is `/`, a relative text,
NEW>>>

### REPLACE 13 (finding 3)
<<<OLD
nine names deep, sharing a name with the work folder's own path;
OLD>>>
<<<NEW
nine names deep;
NEW>>>

### REPLACE 14 (finding 3)
<<<OLD
(fields missing, wrong types, a session ended with a pairing waiting, a non-object)
OLD>>>
<<<NEW
(fields missing, wrong types, a non-object, and others of your choosing)
NEW>>>

### REPLACE 15 (finding 1)
<<<OLD
what its stand-in document does and does not model (how an element comes to exist, what `querySelectorAll` answers, the order of event listeners, the `side` blocks)
OLD>>>
<<<NEW
what its stand-in document does and does not model (your own list, from the file)
NEW>>>

### REPLACE 16 (finding 2)
<<<OLD
Each laid against the code at `H` as it stands, including what `Service::reload` and lane LAUNCH's start actually do after a Save, before and during a session, on the Mac and on the PC.
OLD>>>
<<<NEW
Each laid against the code at `H` as it stands, followed to what that code does on the Mac and on the PC.
NEW>>>

### REPLACE 17 (finding 14)
<<<OLD
with `--offline` on every cargo step,
OLD>>>
<<<NEW
with `--offline` on the build, clippy and test steps (`CARGO_NET_OFFLINE=true` covers `fmt` and `deny`),
NEW>>>

### REPLACE 18 (finding 15)
<<<OLD
`diff -r Q/h Q/m<n>` that hunk only),
OLD>>>
<<<NEW
`diff -r -x gen Q/h Q/m<n>` that hunk only; `gen/` is what Tauri's build writes into a tree it builds),
NEW>>>

### REPLACE 19 (finding 7)
<<<OLD
- **(N2)** (G): a `plugin:dialog|*` command or the plugin's page script able to show a dialog or reach a file from the page as the app's capability stands at `H`, by your READ of Tauri's code or by a run; or a page file calling one. **At most 1.**
OLD>>>
<<<NEW
- **(N2)** (G): a `plugin:dialog|*` call from the page ANSWERED (not refused) as the app's capability stands at `H`, by your READ of Tauri's code or by a run. The plugin's page script and global API on every page are not by themselves a reason. A lane page file calling the dialog in any form, refused at run time: a finding against the lane, not an N2. **At most 1.**
NEW>>>

### REPLACE 20 (finding 6)
<<<OLD
- **(N7)** (T): any step failing at `H`; a figure or warning you cannot account for. **At most 1.**
OLD>>>
<<<NEW
- **(N7)** (T): any step failing at `H` for a reason in the product; a figure or warning you cannot account for. A `deny` step that fails only because it would need the network (its output says so) is NOT an N7: it is reported with its output, never retried online (RULED 4), and that target's licences go under What was NOT checked. **At most 1.**
NEW>>>

### REPLACE 21 (finding 5)
<<<OLD
write nowhere but `Q`, your STATUS, the verdict and its evidence folder.
OLD>>>
<<<NEW
write nowhere but `Q`, your STATUS, the verdict and its evidence folder (cargo's and rustup's own files under `<tools>` aside, section 3).
NEW>>>

### REPLACE 22 (finding 13)
<<<OLD
LaunchAgents record 1 = record 0;
OLD>>>
<<<NEW
LaunchAgents record 1 laid against record 0 as section 0.3 says;
NEW>>>

### REPLACE 23 (finding 8)
<<<OLD
Around (T) only, you record `stat -f '%i %m %z %N'` of `~/Library/Application Support/CoAgent` and of each name directly in it, before and after the suite (if it does not exist, record that), to show whether the suite wrote there; no other record of it.
OLD>>>
<<<NEW
Around (T) only, you record the inode, modification time and size of `~/Library/Application Support/CoAgent` and of each name directly in it, before and after the suite, by exactly (UNRUN): `/bin/test -d "$HOME/Library/Application Support/CoAgent"; echo "exists $?"`, then, only if it printed `exists 0`, `/usr/bin/find "$HOME/Library/Application Support/CoAgent" -maxdepth 1 -exec /usr/bin/stat -f '%i %m %z %N' {} + > /private/tmp/qwz-00e5f63/real_before.txt` (after the suite: `real_after.txt`); with each, `pgrep -fl coagentd` and `pgrep -fl coagent-app` quoted (the owner's own CoAgent or another seat's suite may write there while yours runs). Never a file's contents, never a name below the first level, no other record of it. A difference is REPORTED (both records side by side, with the processes seen), never repaired; both records go to the evidence folder.
NEW>>>

### REPLACE 24 (finding 17)
<<<OLD
If time must be cut, cut (M)'s MW-6 first, then (G)'s optional mock-runtime run, each into What was NOT checked.
OLD>>>
<<<NEW
If time must be cut, cut only (G)'s optional mock-runtime run, into What was NOT checked; the six mutants stay (RULED 5).
NEW>>>

=== BLOCKS FOR AFTER-BLIND_DRAFT.md ===

### REPLACE 1 (finding 18)
<<<OLD
You append `\"<script src=\\\"setup.js\\\" defer></script>\",` (`[&str; 3]`) and the line `<script src=\"setup.js\" defer></script>` after `index.html:9`.
OLD>>>
<<<NEW
You append `"<script src=\"setup.js\" defer></script>",` (`[&str; 3]`) and the line `<script src="setup.js" defer></script>` after `index.html:9`.
NEW>>>

### REPLACE 2 (finding 19)
<<<OLD
(`folders.rs:100-117`)
OLD>>>
<<<NEW
(`folders.rs:100-115`)
NEW>>>

### REPLACE 3 (finding 19)
<<<OLD
(`addon.rs:117-125`)
OLD>>>
<<<NEW
(`addon.rs:117-123`)
NEW>>>

### REPLACE 4 (finding 19)
<<<OLD
(`addon.rs:128-140`)
OLD>>>
<<<NEW
(`addon.rs:128-138`)
NEW>>>

### REPLACE 5 (finding 19)
<<<OLD
answers `[]` (`:45`)
OLD>>>
<<<NEW
answers `[]` (`:43`)
NEW>>>

### REPLACE 6 (findings 9 and 3)
<<<OLD
otherwise as a Note for the coordinator, with your proposal.
OLD>>>
<<<NEW
otherwise as a Note for the coordinator, with your proposal. Either way, the verdict's For the owner part states in plain words which folders a page could save as the work folder at `H` (the owner will be told). **Rows added to the brief's (C) closed set** (moved here so they did not steer your blind list; each once, a fresh home each): a work folder that is the home itself, CoAgent's own folder, a folder shaped like a Claude Code settings folder inside the home, and one system folder of your choosing; an exclude sharing a name with a name of the work folder's own path; `in_use_from` given a status with the session ended and an invitation waiting.
NEW>>>

## 3. Findings

1. **MAJOR, leak, (P) line 86.** The parenthetical names the four gaps of `wz_support/page.js`: elements made on first lookup (`:17-34`), `querySelectorAll` answering `[]` (`:43`), the dispatch order (`:82-85`) and the side blocks. These are the AFTER-BLIND §4 [READ] items word for word.
2. **MAJOR, leak, (W) line 89.** "what `Service::reload` and lane LAUNCH's start actually do after a Save, before and during a session" is the AFTER-BLIND §4 [DR] on Save during a session (`service/mod.rs:1505-1507`, `launch/mod.rs:370`).
3. **MAJOR, leak, (C) lines 80-81.**
   - The rows "the home itself, CoAgent's own folder, a folder shaped like a Claude Code settings folder" are the drafter's page-typed work folder reading, and line 82's "what a hostile page can make it do" makes the pointer stronger.
   - "Sharing a name with the work folder's own path" points at the `check_exclude` shared-names rule (`settings.rs:181`).
   - "A session ended with a pairing waiting" points at the waiting-invitation choice (`addon.rs:132`).
   - All harness runs come after the AFTER-BLIND is opened (section 2), so moving these rows there loses no coverage.
4. **MAJOR, leak, line 53.** It states that `at_start`, `run`, `last` and `setup::state` take the process environment. That directly contradicts the lane promise on line 16 ("Every function takes its folders (and, for the add-on, the environment) as arguments"): `setup/mod.rs:32-38` calls `addon::last()`, and `addon.rs:117-123` falls back to running the step with the process environment. Safety does not depend on the sentence: the same line already points HOME and every `paths_with` variable inside `Q`.
5. **MAJOR, writes under the project.**
   - `scripts/env.sh:19-22` at `H` exports `CARGO_HOME="$COAGENT_TOOLS/cargo"` and `RUSTUP_HOME="$COAGENT_TOOLS/rustup"`. With `COAGENT_TOOLS='<tools>'`, cargo keeps its package-cache lock and last-use cache under `<proj>/tools`.
   - That contradicts line 48 ("Nothing under `<proj>` but your STATUS file") and line 133 ("write nowhere but…").
   - QA-LAUNCH-2 avoided this with linked `Q/tools`, but it did a `cargo fetch`, which this check may not do. So the honest fix is to name the exception.
6. **MAJOR, N7 against ruling 3.** N7 makes "any step failing" a NO GO. A deny step that fails offline would therefore become a NO GO, although ruling 3 says such a failure is reported.
7. **MAJOR, N2 against ruling 8.** "or a page file calling one" makes a refused call a NO GO. AFTER-BLIND RULED 4 says NO GO only if the call is answered. The brief is read first and would mis-grade.
8. **MAJOR, ruling 4 incomplete.**
   - Brief RULED 6 gives no runnable command. A zsh glob over that folder would abort if it matched nothing and would miss dotfiles.
   - It never says a difference is reported, not repaired.
   - `pgrep -fl -i coagent` shows six live `claude` build seats on this project. Any of their suites, or the owner's own CoAgent, can write that folder, so the step's result rests on state the product does not own (check g).
9. **MAJOR, ruling 6.** AFTER-BLIND RULED 7 lacks "Either way the verdict states in plain words which folders a page could save".
10. **MINOR, leak.** Blind item (5)'s "(the page tests' stand-in document included)".
11. **MINOR.** Line 39 lets the seat run `git show --remerge-diff X` during the blind part. Without `--format=`, that prints X's commit message, which line 40 forbids. The conflict hunk itself still shows W's and M's subjects; that is unavoidable and harmless.
12. **MINOR.** Section 0.3's `%s` prints the subjects of MB..H before the blind list, while line 40 forbids those commit messages.
13. **MINOR, check g.** The LaunchAgents hash: other apps write `~/Library/LaunchAgents`, so "record 1 = record 0" can fail for reasons unrelated to the product.
14. **MINOR.** Lines 50 and 91 say every cargo command or step takes `--offline`. The fmt and deny lines do not take it, and the README (`apps/desktop/README.md:104-117` at `H`, verified) does not use it on them either.
15. **MINOR.** `src-tauri/.gitignore` holds `/gen/` and `build.rs` calls `tauri_build::build()`, which writes `src-tauri/gen/` into every built tree. So "Q/h never edited" is false as worded, and `diff -r Q/h Q/m<n>` "that hunk only" shows `gen` entries.
16. **MINOR, ruling 5.** Line 49 defines `Q/hx` as "H plus your harness file only", but the mock-runtime run needs the `test` feature edit. Also, "no window" and "no network" were not said for that run. The `test = []` feature is at `tauri-2.13.0/Cargo.toml:116` (verified).
17. **MINOR, ruling 2.** Brief RULED 8 cuts MW-6 when time runs short, but the ruling is six mutants.
18. **MINOR.** The R-A3-2 quote is not byte-equal to ADDENDUM-3 B5: it adds backslashes before the quotes.
19. **MINOR.** Four line cites in AFTER-BLIND §4 are off at `H`: `save` is `:100-115`, `last` is `:117-123`, `in_use_from` is `:128-138`, and `querySelectorAll` is `page.js:43`. The FOR-FRIDAY note says every number was re-checked.

**Verified as stated:**
- `H`, `M`, `X`, `W` and `MB`; `merge-base M H` = `M`; the four first-parent commits; X's tree `640c7aee…`; the remerge-diff shows only `+pub mod setup;`.
- 27 paths in M...H, with numstat matching what the brief says. Cargo.lock is 99 added, 0 removed. The merge's `lib.rs` hunk is `@@ -12,6 +12,7 @@`.
- `lib.rs:28`, `:53`, `:54`; `commands.rs:235` and `:257-273`; `settings.rs:135-165` and `:167-187`; `words.rs:23`, `:103-104`, `:136`, `:139`; `setup.js:32`, `:53-58`, `:64`; `launch/mod.rs:370`, `:763`; `service/mod.rs:1505-1507`; `write.rs:157-166`; `tauri.conf.json:9`; capability `"permissions": []`.
- The dialog crate's `lib.rs:203-228` and `build.rs:9`; `webview/mod.rs:2205-2263`; `authority.rs:462-489`; `resolved.rs:159-161` and `:414-419`.
- In the lane STATUS: lines 65, 113, 244, 283-289, 322, 345, 348, 361, 388-401, 406-421 and 453, and its last two lines.
- The README block at `:96-117` / `:104-117`, with the node paragraph at `:119-120`.
- `Q` is 24 bytes and `Q/it` 27; the socket arithmetic holds; `Q`, the verdict file, the evidence folder and `STATUS_QA_WIZARD.md` are all absent.
- The name shapes match the LAUNCH-4 pair.
- No `unwrap()`, `expect(` or `panic!` under `src/setup/`. No lane test calls `at_start()` or `setup::state`, and its only `last()` comes after `remember` (`wz_start.rs:119-120`).
- `{{LSREMOTE_TIME}}` appears twice and is untouched. Rulings 1, 2, 7 and 9 are stated correctly.