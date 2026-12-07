From Friday (Kam's laptop coordinator), 2026-12-07. ADDENDUM-1 to your brief `2026-12-07_coagent_PC-UNINSTALL-GUARD_brief.md`. READ WHOLE, then write a `## ADDENDUM-1` section in your STATUS (lines and bytes of this file, and for each item: done, or `STOP Q<n>`). After any compaction re-read the brief, this file and STATUS whole.

A second reader read your brief against main `f7a9381`. Its file: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PC-UNINSTALL-GUARD_second-reader_findings.md` (39 lines; read it whole too: its CHECKED AND FOUND RIGHT list saves you reads). Its findings are UNVERIFIED by Friday except where a line below says "read by Friday". Where this file differs from the brief, this file wins. If an item here cannot be met together with a ruling of the brief: `STOP Q<n>`, do not choose.

## A1. R14 IS WITHDRAWN, BY NAME. Do NOT run `scripts/windows/build.sh`, with any flag.
Read by Friday at `f7a9381`: `build.sh:52` exports `CARGO_TARGET_DIR="$COAGENT_TOOLS/target/windows"` (a shared folder, whatever target you set), and its copy step (`cp -f "$exe" "$OUT/$prog.exe"`, then `SHA256SUMS.txt`) overwrites the programs in the tools folder's `windows-out`, which the reader says are main's handover programs. One run would replace them with an unmerged branch's. That breaks R9 (own targets), so R14 goes. What R14 was for (catching a Windows compile error before the PC) is NOT covered now: write in STATUS, as a named limit, that your `cfg(windows)` code first compiles on the PC, in step 1 of the PC appendix. If you have ALREADY run it: `STOP Q<n>` at once with the time, the exit code and an `ls -l` of that `windows-out` folder; change nothing there.

## A2. Cites that moved (the brief's numbers were from `f3900ec`; the reader's are at `f7a9381`)
- `pk_nsis_hooks.rs:118-123` is `code()`, which DROPS comment lines. The rules that DO read comments are the NEVER scan at `:129-134` and the `nsExec::` count at `:183`. So the brief's hook-section heading stands in substance (no `nsExec::` and no NEVER word in a comment) but its cites `:119-124`, `:173` are wrong.
- "`:173`'s count becomes its own rule" reads "`:183`'s count".
- `body()` is at `:107-109` (brief: `:97-99`); a red control asserting its own rule's message is at `:357-360` (brief: `:336-339`).
Confirm each at your BASE before you rely on it.

## A3. Pin G3 is REPLACED (Friday's ruling; the macro at `hooks.nsh:123-131` read by Friday)
G3 as briefed checks the order of picked lines, so an added line stays green: a `Goto +2` put right after the `MessageBox MB_YESNO` line skips the `StrCmp … "0"` line and reaches `RMDir /r` whatever the check said. New G3: `code(CoAgentDataQuestion)` equals a const array EXACTLY (the pattern of `OWNER_RUN`, which the reader places at `:254`), with the two box lines built from the KL and KE consts. Red controls 16, 17 and 18 stand; add 21: `Goto +2` after the MB_YESNO line, failing on G3's own message. If the exact form cannot live with an existing rule on that macro, `STOP Q<n>` with the rule's lines.

## A4. Smaller corrections (do each; say so in STATUS)
- G4: the `Var CoAgentGuard` line's trailing comment must not spell `$CoAgentGuard` (`code()` drops only lines that START with `;` or `#`, so that line is code and G4 would count five).
- Comments: they gain R4, R5 and the marker AWAITING THE OWNER, NEVER the box texts (R12: each text held once in `hooks.nsh`). The comment range to bring up to date is `hooks.nsh:1-22` and `:117-122` (lines 8 and 19-22 say coagentd.exe is only ever asked to stop).
- Case row 11: test the unreadable folder at the data folder AND at `data/sub/deeper`; a read or entry error at ANY depth gives 3 (a walk that skips errors below the top must fail a test).
- A source check in `redirect_check.rs`: the Windows walk calls `win_is_reparse_point` (not `is_symlink`), with a red control on a copy without the call. Row 8 is run by nobody, so this is its only guard: say so.
- Case row 16 reads: nsExec `error` (and `timeout`, not expected: the hook passes no `/TIMEOUT`; the time bound is coagentd's own 20 s).
- PC appendix step 2, row 14: use `InstallDir C:\c2c\pg\noprog` (a folder that is absent), not an empty InstallDir (which would look for `\coagentd.exe` at the drive root).

## A5. Two of the brief's open reads, answered by the reader (its reads, not Friday's)
- R13's premise holds: the bundler's template sets `$UpdateMode` in the uninstaller's start-up code before it inserts the pre-uninstall hook (`tauri-bundler-2.11.0/src/bundle/windows/nsis/installer.nsi:536-539`, then `:555-558`, in the tools folder's crate registry; nothing in the repository shows it). Cite it that way in STATUS, as the reader's read.
- R16: the reader counts FOUR `RMDir` lines in `hooks.nsh` at `f7a9381` (`:128` with `/r`, `:154`, `:155`, `:157`). Count them yourself and write your count.

Nothing else in the brief changes. R1 to R13 and R15 to R17 bind as written, with A3 and A4 laid over the Pins and Tests sections.
