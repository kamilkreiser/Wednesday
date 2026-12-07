From Friday (Kam's laptop coordinator), 2026-12-07. ADDENDUM-1 to your brief `2026-12-07_coagent_PACKAGING-2C_brief.md`. READ WHOLE, then write a `## ADDENDUM-1` section in your STATUS (lines and bytes of this file; for each item B1 to B10: done, or `STOP Q<n>`). After any compaction re-read the brief, this file and STATUS whole.

A second reader read your brief against main `f7a9381`. Its file: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PACKAGING-2C_second-reader_findings.md` (69 lines; read it whole: it gives the source lines for each item below, and its CHECKED AND FOUND RIGHT list saves you reads). Its findings are UNVERIFIED by Friday except where a line says "read by Friday": confirm each at your BASE. Where this file differs from the brief, this file wins. An item here that cannot be met with a ruling of the brief: `STOP Q<n>`, do not choose. `pm` and `ps` as in the brief. The closed list is unchanged: `ps` only.

## B1. Ruling 6 (P4) gets its place and its order (the brief gave neither; Friday's fault)
- Order of work and of rules: P1, P2, P3, P4, then the words.
- P4 is checked AFTER the five-line list-and-loop rule (the reader places that after `ps:386`), so after the path-capture rule. Reason: control 20b renames `images_ours`; if P4 ran first, 20b would fail on P4's message, and ruling 5 requires "the path capture".
- Control 23b inserts `IFS=,` after `pm:47` (the reader's anchor: the `TRIPLE="aarch64-apple-darwin"` line, once), NOT above `pm:42`, where P2's first-line rule would fire first.

## B2. Ruling 6 is REWRITTEN: what "defined once" means (the brief's form could not be built into a control)
- A definition is a code line holding, as a substring, `<name>()`, `<name> ()` or `function <name>`.
- The set of names so defined is EXACTLY the functions `pm` defines at your BASE, each once. The reader counts nine (refuse, run, field, images_ours, images_new, images_kept, images_gone, detach_ours, on_exit): list them yourself from BASE and write the list in STATUS. A tenth name fails the rule: that is what stops a function named `hdiutil` or `printf` from shadowing the command.
- No code line contains `IFS`.
- Control 23: the one line `images_ours() { :; }` inserted after `pm:146` (a full second copy would fail on the record-count rule first). Control 23c (new): a one-line function named `hdiutil` inserted after `pm:89`, failing on P4's own message. Control 23b as in B1.
- State as limits in the test's header and STATUS: `eval`, `source`, a name assembled from strings, odd spacing, a function imported from the environment.

## B3. P1's const has SIX entries
`code()` drops comment lines, and `pm:141` is a comment (read by Friday at `f7a9381`). The window is the code lines of `pm:140, 142, 143, 144, 145, 146`. Seven entries would turn BASE red. The brief's closed-list line that says ":142-145" reads ":140-146".

## B4. The words follow ruling 5
W2's new words describe the whole function, not the awk alone: "the whole `images_ours` function, from its definition to its closing brace, as one window (k1)", at the reader's four places (`ps:156`, `:361`, `:364`, header `:27`). Keep the phrase "the path capture" in the rule's message: control 17 asserts it. The header paragraph for this round goes AFTER the existing 2a and 2b paragraphs (the reader: after `ps:31`), replacing neither.

## B5. P2 is tightened
The rule: the first code line is `set -euo pipefail`; no OTHER code line starts with `set ` or `shopt`, or contains `pipefail` (any case) or `set +`. Control 21d (new): a line `set -e +o pipe''fail` after `pm:42`, failing on "(the shell options)". The brief's ":42 resets the options" is wrong: write instead that `:42` turns on e, u and pipefail and that other options set from the environment persist (a limit).

## B6. Three unpinned lines the reader found: pin them, shape proposed by you first
The reader's mutants, each green under every rule: `pm:208` (the `detach_ours` call inside `on_exit`) turned into `true`; `pm:174` or `:177` (the `hdiutil detach "$d"` lines) turned into a no-op; `pm:212` (`pwd -P` where `target_real` is set) turned into `pwd`. Friday has NOT read these lines. Read them at BASE, write in STATUS the pin you propose for each (the exact code line or window, what the line before it or a setting above it could undo, its message, its red control: 24, 24b, 24c), then build them as P5 after P4. If one of them cannot be pinned as text without a false red at BASE, write why and leave it as a named limit: no STOP.

## B7. The dev run needs the toolchain
A shell that never changes directory has no `cargo` and no toolchain file. Use the form the lane's own suite uses (the reader: `suite-nolic.sh:6-7`): `. '<wt>/scripts/env.sh' && RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR='<B>/dev2c' cargo test --locked --manifest-path '<wt>/apps/desktop/Cargo.toml' --test pk_scripts -- --nocapture` (UNRUN by Friday and by the reader). Quote the `rustc --version` line once in STATUS.

## B8. Note 6 is reading only
"Open in `ps`: fix" in item 5 is WITHDRAWN. A Note 6 line you find open: write it open in STATUS; change it only if it is one of B4's lines.

## B9. Control count
With 20, 20b, 21, 21b, 21c, 21d, 22, 23, 23b, 23c, 24, 24b, 24c the new controls are thirteen by Friday's count of the names here, so 88 + 13 = 101 if all of B6 is built. Count yours; write both numbers and the reason if they differ.

## B10. Limits to state in the header and STATUS (not pinned this round)
`$kit` first in PATH (`pm:89`); the limits of B2 and B5; any B6 line left unpinned.

Nothing else in the brief changes.
