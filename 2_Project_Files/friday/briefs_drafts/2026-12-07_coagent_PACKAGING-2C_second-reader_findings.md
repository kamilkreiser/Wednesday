10 faults, 2 blocking.

Second reader, PACKAGING-2C brief, at f7a9381. pm = package-mac.sh, ps = pk_scripts.rs.

1. BLOCKING. Ruling 6 (P4) against ruling 5, control 20b and P2: no place in check() is given. Control 20b renames `images_ours() {`, which leaves zero definitions. If P4 runs before the PATH_CAPTURE rule (ps:362), 20b fails on P4's message, not on "the path capture" as ruling 5 requires. Control 23b (`IFS=,`) placed above pm:42 fails on P2's `code(mac)[0]` rule first (P2 sits right after the NEVER loop, ps:220-225). Ruling 1's order also leaves P4 out. [REASONED from ps:217-469 order]
   Wording: "P4 is checked right after the 5-line list-and-loop rule (after ps:386), so after PATH_CAPTURE (ps:362). Control 23b inserts `IFS=,` after pm:47 (anchor `TRIPLE=\"aarch64-apple-darwin\"\n`, once). Order: P1, P2, P3, P4, then the words."

2. BLOCKING. Ruling 6, "defined exactly once": the counting form is not given, and control 23's form depends on it. [READ/REASONED]
   - A full second copy of `images_ours` makes the IMAGE_RECORD count 2, so it fails at ps:356 ("device AND file") before P4.
   - A one-line copy (`images_ours() { :; }`) escapes a count by `l == "images_ours() {"`.
   - Line-start counting misses a definition after `;`. Mutant: pm:167 becomes `local d new left kept gone; images_new() { images_ours; }`. That drops the L-2 filter at run time, and IMAGES_NEW (ps:368) stays green.
   - Escapes of any text rule: `function images_ours {`, `images_ours  ()`, `eval`, `source` of a heredoc, a name built from strings. A heredoc line that looks like a definition is a false hit; pm has none.
   - The three names leave the strongest escape open: a function named `hdiutil` (or `printf`) shadows the command. Mutant after pm:89: `hdiutil() { command hdiutil "$@" | /usr/bin/awk '{ $0 = $1 " " $2 " " $3 } 1'; }` is k1 again, with every rule green, P4 as drafted included.
   - At BASE pm defines nine functions, each once: refuse :49, run :53, field :74, images_ours :140, images_new :149, images_kept :154, images_gone :159, detach_ours :166, on_exit :204. No `IFS`, in any case, is in pm. [READ, git grep]
   Wording: "A definition is a code-line substring `<name>()`, `<name> ()` or `function <name>`. The names so defined are exactly those nine, each once. No code line contains `IFS` (case-sensitive). Control 23 = `images_ours() { :; }` inserted after pm:146 (anchor `# L-2: the records under the target`, a comment that occurs once). Limits stated: eval, source, assembled names, odd spacing."

3. MINOR. Item 1 / ruling 5, the window's constant. In ps, `code()` trims and then drops `#` lines (ps:68-72), so pm:141 (`  # hdiutil info: ...`) is not in it. The constant has 6 entries: `images_ours() {`, the trimmed pm:142, :143, :144, IMAGE_RECORD, `}`. If the seat copies 7 lines, BASE goes red. Brief :25 still lists only ":142-145". [READ]
   Wording: "PATH_CAPTURE = 6 code lines: pm:140, 142, 143, 144, 145 (IMAGE_RECORD), 146; pm:141 is a comment and is not in it." Brief :25: "(pm:42, :140-146, :168-172)".
   Control 17 still holds: `path = $0;` occurs once, and the rules before ps:362 (F-3 list, RECORD, the IMAGE_RECORD count) do not see the change. [READ]

4. MINOR. W2 (item 4) against ruling 5. The new words "from its `hdiutil info` line to the record line" describe pm:142-145, not the ruled window pm:140-146. The rule's message at ps:364 and the header at ps:27 also say "captured whole". [READ]
   Wording: "ps:156, :361, :364 and the header :27: 'the whole `images_ours` function, from its definition to its closing brace, as one window (k1)'. Keep the phrase 'the path capture' in :364, which control 17 asserts."

5. MINOR. P1 "Before/Above" leaves out the awk's `root`. `target_real` is set at pm:212, and no rule names it: RECORD starts at :213. Mutant: pm:212 `pwd -P` becomes `pwd`. Under /tmp, a symlink to /private/tmp, nothing matches `root`, nothing is detached, and the closing line is false. [REASONED]
   Add: "Above: pm:212 sets `root` (unpinned; state it as a limit or pin it). A `hdiutil` function, or an imported `BASH_FUNC_hdiutil%%` from the environment, shadows the command: see ruling 6's name set."

6. MINOR. P2's "no `set +`" is a substring test. `set -e +o pipe''fail` contains neither `pipefail` nor `set +`, and it turns pipefail off, which is k6's effect. [REASONED]
   Wording: "no other code line starts with `set ` or `shopt`, or contains `pipefail` (any case) or `set +`". At BASE only pm:42 starts with `set `, and there is no `shopt`. [READ]
   Item 2's ":42 resets the options" is also too wide: `set -euo pipefail` turns three options on and resets nothing else that BASH_ENV may set. Wording: ":42 turns on e, u and pipefail; other options set by BASH_ENV or SHELLOPTS persist (limit)."

7. MINOR. P3, ruling 3 (a mutant each). Nothing pins the loop body's `hdiutil detach "$d"` at pm:174 and :177; only :179 and `sleep 10` are pinned (ps:311-319). Nothing pins the call `detach_ours` at pm:208; no ps rule names `detach_ours` or on_exit's body, only `trap on_exit EXIT` (ps:307). [READ git grep]
   - Mutant: pm:208 `detach_ours` becomes `true`. The trap does nothing, and every rule stays green.
   - Mutant: pm:174 becomes `if true; then continue; fi`. It says "detaching" and detaches nothing.
   Add to item 3: "Not caught: the detach lines :174/:177 and the call at :208 (limits)."

8. MINOR. "Runs and disk", the dev run. A fresh shell has no `cargo` on PATH (`command -v cargo` printed nothing here). rustup finds `rust-toolchain.toml` (channel 1.100.0, repo root) from the cwd, not from the manifest, and the cwd is never the worktree. The lane's own suite does `. "$root/scripts/env.sh"` and `export RUSTUP_TOOLCHAIN=1.100.0` (suite-nolic.sh:6-7). [READ]
   Wording: "`. '<wt>/scripts/env.sh' && RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR='<B>/dev2c' cargo test --locked --manifest-path '<wt>/apps/desktop/Cargo.toml' --test pk_scripts -- --nocapture`". Also, ps:100 is MAC_PIN's quote of pm:106, not a run of pk_scripts, so "the manifest form ps:100 uses" means only the flag.

9. MINOR. Item 5, Note 6: "Open in `ps`: fix" contradicts the heading "reading only" and ruling 10. The CLOSED LIST also allows ps "for items 1-4" only. [READ brief :24, :61-62, :122]
   Wording: "Open in `ps`: write it open in STATUS; fix it only if it is one of the W2/header lines of item 4." Otherwise extend the closed list to item 5.

10. MINOR. Item 4, Header: "a PACKAGING-2c paragraph at ps:21-31" reads as replacing the 2a and 2b paragraphs. [READ ps:21-31]
    Wording: "a PACKAGING-2c paragraph after ps:31 (before `use std::collections::BTreeMap;`)".

CHECKED AND FOUND RIGHT
- The verdict cites :50, :55, :80-82, :54, :126, :56 (88), :86-90, :93, :98-105: all say what the brief claims.
- ps:67-73 (`code()`), ps:174-176 (`has_window`), ps:157-161, ps:311-319, ps:356, ps:361-366, ps:374, ps:380-386: as cited.
- pm:42, :89, :140, :142-146, :166-172, :208: as cited. pm:1-41 are all `#` lines; :42 is code[0]; no `set +` and no other `pipefail`.
- pm:213, :168, :181 and :191 do depend on pipefail. Each status comes from a pipe that hdiutil heads (pm:142, via :150/:155 and :161). `$(…)` inherits pipefail.
- The anchors each occur once in pm: the pm:142 line, `images_ours() {`, `set -euo pipefail`, DETACH_LOOP, `path = $0;`.
- Controls 20, 21, 21b, 21c and 22 fail on their own rule, given the brief's order. Controls 10 and 18 keep their reasons (ruling 7).
- k1, k5 and k6 change behaviour as described.
- W3: `git diff -U0 f3900ec f7a9381` gives the hunks +15,2, +31,2, +137,2 and +167,6, so pm:137-138 and :31-32 are right.
- C-3: services, launch and wizard are 5, 2 and 2 commits past f7a9381; the BACKLOG entry is not in BACKLOG.md at BASE; tauri.conf.json:4 = live.coagent.desktop.
- C-4: README.md:108 at BASE begins with the anchor; STATUS_PACKAGING_2.md:296-300 holds the replacement.
- Note 6 at PART-1 :170, the W list at :133-140, Note 4 at :162-164, C-3 at :179, C-4 at :180, BACKLOG text at :631-638, :604's cites: all as said.
- S1 printf: ps alone printed nothing; ps + pm + hooks.nsh printed pm and hooks.nsh.
- S2 printf: ps alone printed nothing; the seven guard paths + ps printed 7 lines; over f3900ec...f7a9381 it printed pk_nsis_hooks.rs.
- 88 + 8 named controls (20, 20b, 21, 21b, 21c, 22, 23, 23b) = 96.
- These exist: heavy_runs.sh, the worktrees folder, /private/tmp/p2-b22025/tools/{suite-nolic.sh,bytescan.py}.
- The Base-section commands use `-C` and need no cd.
- A local branch packaging-2c now exists at f7a9381 (the seat's, presumably).

NOT READ / NOT CHECKED
- No cargo run and no control run; every rule order is [REASONED] from ps:217-469.
- That `set -e +o name` is accepted by bash: [REASONED], not run.
- What image-path hdiutil prints for a symlinked target (item 5): not run.
- The guard brief; the evidence folders; pm:61-119 beyond the lines named.
- Whether STATUS_PACKAGING_2.md was edited (it is not under git).
