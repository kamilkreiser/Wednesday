UNVERIFIED second-reader findings on `2026-12-07_coagent_PACKAGING-2_brief.md` (read whole, 212 lines). Base: 71a85fc (= origin/main [RAN `rev-parse`]). Read-only: git read verbs and grep only.
Tags: [RAN] I ran it; [READ] I read the line; [INFERRED] my reasoning.

## FINDINGS

**1. BLOCKING (Item 1, first hour). N-a's "first operand is `$CoAgentOwner`" also catches the guard's test line, and `hooks.nsh` is comments-only.**
- Brief: R4 N-a, "count every code line whose first operand is `$CoAgentOwner`, not only `StrCpy`".
- Code: `hooks.nsh` at 71a85fc has three code lines where `$CoAgentOwner` is the first operand: `:96 StrCpy $CoAgentOwner 0`, `:113 StrCpy $CoAgentOwner 1`, `:124 ${If} $CoAgentOwner == 1` [READ]. Today's rule (`pk_nsis_hooks.rs:244`) expects 2.
- Effect: a seat that reads "first operand" literally gets 3 and a red test on the real file. It cannot fix that in code, because it owns `hooks.nsh` only for comments. A second seat that excludes `${...}` gets 2. That gives two different tests, and one of them is stuck. [INFERRED]
- PROPOSAL: the rule counts WRITES only. Over `code(s)`, count every line whose first token is an NSIS instruction (not a LogicLib `${...}` test) and whose next token is `$CoAgentOwner`. Expect exactly 2, both inside `CoAgentOwnerRun`. Red control as drafted: `IntOp $CoAgentOwner 0 + 1` outside the guard.

**2. BLOCKING (Item 3). The L-2 red control needs a mount and a second build, and section 5 forbids both.**
- Brief: Item 3 says "One Mac test build". It expects `hdiutil info` empty before and after, and the L-2 red attaches "a foreign image under the target … first". Section 5 says "Nothing mounted". Ruling I says the rules stand.
- File: the predecessor's F-3 test attached an image itself with `hdiutil attach -readonly …` (STATUS_PACKAGING:669) and ran a whole extra `package-mac.sh` run with the SetFile shim (:671) [READ]. The R2 check could not do this either: "F-3 with a foreign image attached (I may attach none)" (verdict :238) [READ].
- Effect: the seat must either break "Nothing mounted" or `STOP`. Two seats would split here.
- PROPOSAL: Friday rules it in ADDENDUM-1. (a) Allow exactly one read-only, `-nobrowse`, `-mountrandom` attach of the seat's own NOT-FOR-INSTALL image, copied under `target/foreign/` (not `bundle/dmg/`, which the bundler cleans: STATUS:685). Allow one more package run, the shim run. The seat detaches that image itself afterwards, and `hdiutil info` is recorded empty at the end. Or (b) the L-2 red is a text-only `pk_scripts` rule plus a bash function test fed a canned `hdiutil info` text, so nothing is attached.

**3. Item 5 contradicts ruling E.** Item 5 says "WO-P1 and WO-P3 pointed at your head". E says WO-P1 was ALREADY SENT at 71a85fc: report by step number, and write WO-P3 only. The ruled section wins, but item 5 is still in the brief. [READ]
- PROPOSAL: the seat writes no new WO-P1 text. It writes E's step-by-step report plus the WO-P3 text.

**4. T1 rows 7, 8 and 10 rest on a line that ruling E makes false.**
- Row 7 cites STATUS:470 and :473 for "nothing installed or run". :473 reads "WO-P1 not sent" [READ], but E says it was sent this morning.
- WO-P1 step 5 runs the app's whole `cargo test` on the PC, and step 8 builds a placeholder set-up file (STATUS:300, :320) [READ].
- PROPOSAL: change rows 7, 8 and 10 from "expected absent" to "depends on WO-P1's reply". The seat's E report says, for each step, whether a test or build can create `%LOCALAPPDATA%`/`%APPDATA%\org.example.coagent` or a mutex. Whether any app test starts a web view is [INFERRED unknown].

**5. The labels W-1 to W-4 mean two different things.**
- The brief's own W-1 to W-4 are config names, ask/keep, DERIVED and MERGE-IN.
- R4's "W-1, package-mac.sh:26-27 … (R2 verdict :195)" and "W-2, hooks.nsh comment" are the VERDICT's W-1 and W-2 (verdict :195-196) [READ].
- "W-3, W-4, N-b: words in STATUS and MERGE-IN only" and Item 6 "corrected for W-1 to W-4" are ambiguous. The verdict's W-3/W-4 are STATUS:390/:392 texts; the brief's W-3/W-4 are DERIVED and the unplaced MERGE-IN.
- PROPOSAL: the addendum renames them, e.g. brief W-1..4 → "D-W1..4" and verdict W-1..4 → "V-W1..4". It also says Item 6 covers BOTH sets.

**6. Ruling D: no legitimate HOME-bearing bundle found, but two edge cases.**
- Code: `check-bundle.sh:115-116` counts `HOME`, `CARGO_HOME` and `RUSTUP_HOME` only "when set", by raw substring [READ].
- Evidence of 0 in correct builds:
  - STATUS:656 "the home path 0" [READ].
  - Verdict :128 `HOME=0`, with HOME = Q, an ancestor of the repo copy, the tools and the target [READ].
- Every build path is remapped (`package-mac.sh:120-124`), so any HOME path left in a program also hits the copy root or CARGO_HOME. [INFERRED]
- Edge cases:
  - (a) `HOME` unset or empty: silently not checked. The same holds for `CARGO_HOME`/`RUSTUP_HOME` when check-bundle is run by hand without `env.sh`, as the checker's L-1 run will be.
  - (b) `HOME="/"` or another very short value: a false FAIL.
- PROPOSAL:
  - Fail on all three as D rules.
  - Print `<VAR> not set: not checked` when a variable is unset, and refuse (exit 2) a value that is not an absolute path longer than 1 character.
  - Rewrite the header lines 12-14 and the `reported, not checked:` line. The MERGE-IN README text that quotes them changes too.
  - D's STOP Q2 stays the safety valve.

**7. T2 guards: one missing precondition, and one setting that would build an owner installer.**
- Order in `package-mac.sh`: usage (:52-56), compiler flags (:57-59), any `COAGENT_RED*` (:60-61), `PK_B` must exist (:62). All of these exit 2 BEFORE the identifier check (:69-72) [READ].
- So the refusal row needs `PK_B` set to an existing folder and no `COAGENT_RED*` variable left over from red-control runs. Otherwise it gets exit 2 with another message.
- The must-succeed row depends on `env.sh:7`: an EMPTY `COAGENT_TOOLS` makes it search upward and find the real `<coagent>/tools` [READ]. `--for-owner` would then do a real owner build, which is forbidden in PART 1.
- The real exit-2 text is `package-mac.sh: refused: no Tauri CLI at <COAGENT_TOOLS>/tauri-kit/bin/cargo-tauri (lane PACKAGING RULING 9)`, after `env.sh`'s stderr warning "no toolchain at …" (`env.sh:24`, `package-mac.sh:79`) [READ]. The brief's "<B>/…" holds only if `COAGENT_TOOLS` = B.
- PROPOSAL:
  - Before each row, assert `[ -d "$COAGENT_TOOLS" ] && [ -z "$(ls -A "$COAGENT_TOOLS")" ]`, `PK_B` exists, and `env | grep -c ^COAGENT_RED` = 0.
  - Add a row: placeholder conf, no flag → exit 2 "no Tauri CLI", not exit 4. This shows the refusal is tied to the flag.

**8. The "first build line" of the STATUS:1067 rule is ambiguous.**
- Brief: R4 says `pk_scripts` requires the pin "before the first build line" in both scripts.
- Code: the pin step is itself a `cargo test` build (`package-mac.sh:97`; `package-windows.ps1:100`) [READ]. The first builds after it are `run bash "$here/stage-programs.sh" mac` (:107) and `& cargo build --release …` (ps1 :122) [READ].
- Both scripts already hold the rule at base, so it can only be shown red through its control.
- PROPOSAL: the anchors are, Mac, the `stage-programs.sh` line and, PC, the `cargo build --release` line. Both scripts are only read as text; `package-windows.ps1` stays unedited (it is forbidden).

**9. `pk_nsis_hooks` counts some things in comments too.** The brief says "`code()` ignores comments" (R4 W-2). That is true for `code()` only.
- These count raw text, comments included: `:126` `!macro X\n`; `:159` `nsExec::`; `:187-192` `ReadEnvStr `, `StrCpy $CoAgentHome `, `StrCpy $CoAgentData `; `:244-245` `StrCpy $CoAgentOwner `, `!insertmacro CoAgentOwnerRun` [READ].
- The ruled W-2 words hold none of these [READ], so they are safe as given.
- PROPOSAL: the seat does not paraphrase the W-2 comment into any of those tokens. The N-a rewrite (finding 1) moves the owner count onto `code(s)`.

**10. Never write `live.coagent.desktop` in the other six owned files.**
- `pk_identifier_one_place` fails on the conf's value in any file under `apps/desktop/` except `src-tauri/tauri.conf.json`, `README.md` and `scripts/placeholder-identifier.txt` (`:53-57`, `:115-116`) [READ].
- At base there are 0 hits for `live.coagent` or `coagent.live` anywhere [RAN `git grep`], so R1 alone passes.
- A DERIVED row, a hooks comment, a check-bundle message or a T2 expectation written into a test with the literal turns it red. The socket spelling `live_coagent_desktop` is safe.
- PROPOSAL: say this in the addendum. Use `<identifier>` in all six files.

**11. Cites that differ (not worth a STOP Q1 each; the real lines):**
- `settings_file.rs:13` is `apps/desktop/src-tauri/src/service/settings_file.rs:13` at 8f2ead0 [READ].
- The `README.md:108-111` paragraph is `apps/desktop/README.md:108-112` [READ]. On services it moves to `:120-124` (8f2ead0 :120-123 [RAN grep]), so WIZARD's part-2 commit must anchor on the text, not the lines.
- `hooks.nsh:117-128` is the comment plus the macro to `:129` [READ].
- SERVICES' placeholder is also at `sv_login_item.rs:24` (`<string>org.example.coagent</string>`) [RAN grep]. The conclusion is unchanged.
- Verdict W-1's `package-mac.sh:23-24` is `:26-27` at 71a85fc, as the brief says [READ].

**12. Smaller ambiguities.**
- (a) The one-line conf check, "exactly one `-` and one `+` line", must leave out the `---`/`+++` headers; a naive `grep -c '^-'` gives 2. [INFERRED]
- (b) R3 has no defined red. DERIVED is data. Propose: assert a row containing `LaunchAgents` exists, with the red control removing it.
- (c) The scope check covers committed changes only. Pair it with `git status --porcelain` empty.
- (d) R2's red control needs the comparison factored into a function over in-memory text, because `identifier()` reads the disk (`:91-97`) [READ]. Buildable in the owned file.

## CHECKED AND FOUND SOUND
- Scope pattern [RAN, `/usr/bin/grep -v -E`]:
  - The 7 full paths go through (0 lines).
  - 9 near-misses (the PC script, the placeholder file, both READMEs/BACKLOG, `pk_bundler_pin.rs`, `pk_scripts.rsx`, `tauri.conf.jsonx`, `bundle/macos.json`, `expected-mac-app.txt`) all print.
  - Ranges: 83e5387...71a85fc gives 66 printed and 6 matched; 6358137...8f2ead0 gives 38/0; 6358137...2358d33 gives 30/0; 33b6c12...c5aba93 gives 16/0; 71a85fc...71a85fc gives 0. These are the brief's numbers.
- R2 does not break any test on main: `org.example.coagent` appears at 71a85fc only in `BACKLOG.md:2040`, `apps/desktop/README.md:108,111`, `placeholder-identifier.txt:1` and `tauri.conf.json:4` [RAN]. Readers of `placeholder-identifier.txt`: `package-mac.sh:68`, `package-windows.ps1:64`, `pk_identifier_one_place.rs:56,118`, `pk_scripts.rs:184` (text presence only) [RAN]. No test expects the placeholder in the conf.
- Every R1-R5 item and ruling A-J can be built inside the 7 owned files. `package-windows.ps1` is only read by `pk_scripts` [READ].
- Cites that match:
  - `pk_identifier_one_place.rs:13-49, 53-57, 113-116`; `pk_nsis_hooks.rs:244`.
  - `check-bundle.sh:103-118`; `package-mac.sh:26-27, 69-72, 129-163`; `hooks.nsh:117, 147-159`; `expected-mac-app.txt:5-14`.
  - STATUS_PACKAGING :328, :341, :351, :357-443, :462, :484, :667, :698, :988, :1033-1043, :1067-1068.
  - Verdict :87, :121, :130, :195, :207.
  - At 8f2ead0: `login.rs:2-3, 9-10`, `uninstall.rs:1-4`, `daemon.rs:62,67`, `client.rs:291` (at 71a85fc).
  - STATUS_QA_APP_SHELL :92, :132-139; STATUS_SERVICES :415, :969-972.
  - Plan :16, :52 (names the merged conf files), :65; WIZARD brief :78-79, :122; LINK-UI draft :73-74.
  - All [READ].
- The WIZARD brief owns `README.md` and `BACKLOG.md (append)` (:78), which is consistent with ruling C [READ].
- `B/it` = 25 bytes; `/tmp/live_coagent_desktop_si.sock` = 33 bytes [INFERRED by count].

## NOT READ
- R1 verdict :163; NSIS `Main.c` (ruling F); the first PACKAGING brief and its addenda; `STATUS_QA_PACKAGING*.md`.
- WO-P1 steps 5 and 8 beyond their first lines (needed for E's report); STATUS_PACKAGING outside 280-360, 436-500, 655-702, 975-1092.
- Whether any app test on Windows starts a web view; the plugin's `macos.rs`.
- The machine-state rows of T1 (no `test -e` run; the seat re-reads them).
- Nothing built; no test executed.
