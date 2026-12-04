# VERDICT B2601: G2 gate of X250 (OXPd panel shell: owed 280's Script and R03 parts, owed 291's remainder; kit B2600B), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 01:45:49 AEDT, last GET 01:51:20 AEDT, written 01:52 AEDT 2026-12-05.
Head `25b7a68a46b7b46029f408586fd3c113a1a32898` on `b2600b/x250-panel-shell-owed-280-291` (pull request 175, open; `mergeable`
true, `mergeable_state` `blocked` at 01:47:39 while its checks ran, `clean` at 01:51:20); one parent
`eb63df22d95734980b6fedaf5774f190c98e54c2` = `commits/main` at 01:51:20. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it
read). Tarballs of head and of `eb63df22` unpacked under `fleet/state/s391/d2601/{head,base}`; `diff -rq base head` lists exactly
the five paths; `diff -ru` (`d2601/diff.txt`; 117 added lines, 26 removed) is the diff read below. Each changed file read whole
at head (diff hunks plus the regions named below). The five AFTER sha256 and `MessageDialog.cs`'s (`44a58078...`, unchanged)
equal the kit's THE FILES column (`shasum -a 256` over my copies).

## Answers

1. **Yes, the page script's value is unchanged, byte for byte.** My own Python (`d2601/script_value.py`) over the C# literals:
   BASE `PanelAssets.cs:11`-`:26` raw literal (14 content lines, closing-line indent 8 removed, no final line feed) and head
   `PanelAssets.cs:15`-`:29` (14 ordinary literals, the only escape `\n`) each give 402 ASCII bytes, 13 LF, 0 CR, sha256
   `3e93e3651d856aba8a383f358ce38d885c3ff043f698fa0ac0fa1c95313546dd`; `byte-equal True`. Neither source file holds a CR.
   - F09's pinned constant (`ShellFrameTests.cs:17` `ScriptSha256`) is that same value; RP-A (`s4-rpa-run-x250.log`: BASE's
     `PanelAssets.cs` under the new cells, `Total: 168, Errors: 0, Failed: 0`, 0 `[FAIL]`) is the compiler's agreement. All three agree.
   - `PanelCellTests.cs:612` (P19, `Assert.Equal(PanelAssets.Script, <served body>)`) compares the served body with the SAME
     constant. **If the value moved, P19 would stay green**: it proves served == constant, not the value. The only cells that
     would go red on a moved value are F09 (hash, length, LF count, start, end) and R02 only if ES5 or `var ` broke. See m2.
2. **Yes, RP-W (a) shows the raw literal took the CRLF.** `s4-rpw-a-f09-x250.log`: `Total: 1, Failed: 1`,
   `Assert.DoesNotContain() Failure: Sub-string found ... (pos 14) String: "(function () {\r\n ..." Found: "\r"`, after
   `crlf_x250.py` on BASE's bytes (`cr 34`). (b) the plain-literal file under the same CRLF: `Total: 1, Failed: 0`.
   - The CR refusal is real for both values: `ShellFrameTests.cs:192` (Script) and `:193` (Stylesheet), ordinal. The
     mutants `mScriptCarriesCr` (red at `:192`) and `mStylesheetCarriesCr` (F09 and F06 red) fire them.
   - It reads the value the browser gets: `PanelRoutes.cs:574` and `:577` serve exactly `PanelAssets.Stylesheet` and
     `PanelAssets.Script`, and P19 (`PanelCellTests.cs:611`-`:612`) pins served == constant over HTTP.
3. **R03.** Bounded as claimed: `PageRuleTests.cs:215` runs `Block` (`\{([^{}]*)\}`, innermost braces only) over the text with
   `Comment` replaced by a space, splits on `;`, takes the part after the first `:` (`:219`-`:225`), words `[A-Za-z-]+` (so
   `white-space` is one word, not `white`). Selectors and at-rule preludes sit outside the braces: not read (OUTSIDE THE FRAME iii).
   - **It cannot fire on an app page's own markup:** `StyleFindings` has one caller set, R03 (`:78` over `PanelAssets.Stylesheet`,
     `:80`-`:89` literal controls); `grep -rn StyleFindings` over head `src`+`tests`: 11 lines, all in `PageRuleTests.cs`.
   - **The comment-removal gap is real; graded Minor (m1).** My port (`d2601/css_probe.py`) over the stylesheet rebuilt from
     `PanelStyle.cs` literals: 92 comments, 0 named-colour words in declaration values with comments kept or removed; the Empty
     control `a{color:#0D293C; ...} /* navy */` gives `[]` with or without removal (the comment is outside the block). So a finder
     that skipped `Comment.Replace` passes R03. `a{color:#0D293C /* navy */}` gives `[]` with removal and `['navy']` without it:
     **one `Assert.Empty` row of that string is the right close** (it sits inside the block and after the colon).
   - **The seventh-digit refusal is real at source:** `:204` `at + 7 < css.Length && char.IsAsciiHexDigit(css[at + 7])` (`#` at
     `at`, six digits `at+1..at+6`). RP-R (`rpr_x250.json`: the whole BASE finder back under the new R03) went red at
     `PageRuleTests.cs(84,0)` = `Assert.NotEmpty(StyleFindings("a{color:#0D293C80}"))`: the control named. See I1.
4. **K03: yes.** `StateLinkTests.cs:93` `IndexOf("</div></div>\n", start)` matches the footer's close plus the dialog's close
   written at `MessageDialog.cs:42`; the actions are `<a>` elements, so no earlier match exists (`mt-mDialogNeither.log`: Actual
   `"<div class="dlg-f">"`, the slice ending exactly at the footer's close). `:91`-`:92` puts the footer after `class="dlg"`;
   `:95`-`:97` is equality. Mutants: `mDialogNoSecondary` (primary doubled, secondary missing), `mDialogNoPrimary` (secondary
   doubled, primary missing), `mDialogNeither` (both missing) each turn K03 red at `:97` (and Y08). See I2 on "extra".
5. **README: yes.** `README.md:77`-`:80`: 82 words BASE and head, equal in order; lines 1-76 and 81-89 equal; head line lengths
   115/116/113/58, none over 120 (by program). No README sentence is untrue of the code: `:37`-`:40` "only the nine colours"
   is now tested more strictly; `:51`, `:54`, `:58`, `:61` about the script remain true; no README line names the literal's form.
6. **The six mutants are real.** `s5-mutants.txt`: `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`; each row's `applied` hash
   differs from the AFTER hash; `gate.log` order per row `mb-<name>` then `mt-<name>` (01:30:41 to 01:30:50); each `mb-*.log`
   `Build succeeded. 0 Warning(s) 0 Error(s)`; `[FAIL]` counts per `mt-*.log`: CarriesCr 1, FinalLf 1 (`Expected: 402 Actual: 403`),
   StylesheetCarriesCr 2 (F06, F09), the three mDialog 2 each (K03, Y08); every `Total: 168`. **No red beyond the expected cells.**
   `mutants_x250.json` sha256 `7873e201...` = THE TOOLS. COMPILE FIRST (`s4-compile-pass.txt`): 6 of 6 built, 6 of 6 undone equal.
7. **The commit: clean.** One parent `eb63df22`; name-status 5 rows, all `M`, exactly THE FILES; author and committer
   `Kam Kreiser <kamil.kreiser@datasec.com.au>` = the clone's `config user.name`/`user.email`; message 341 bytes, 0 non-ASCII,
   subject 282 chars, body the one Co-Authored-By line; scan for B-number, seat id, `seat|brief|tuesday|wednesday|kam|card|ruling|oxpd2`:
   0 hits. Added lines: 117, 0 non-ASCII, 0 CR; `token|secret|bearer|password|credential|authoriz|cookie|session|graph|msal|http`
   0 hits (control `colour` 10). **No added line reads, stores, logs or relays a token**; Kam's 2026-12-04 14:35 word is untouched.
   Seat's gitleaks over the staged tree: `no leaks found`; hosted secret-scan success.
8. **PR 175 checks (GET 01:51:20): all 12 check-runs `completed success`.** PR run (suite 128066271180): linux, windows, rules,
   secret-scan success; CodeQL default setup (suite 128066250963): Analyze (actions), (csharp), (python) success; CodeQL
   (github-advanced-security) success, "No new alerts in code changed by this pull request" (it read `neutral`, "1 configuration
   not found", at 01:47 while csharp ran). Push run 47355488007: linux, windows, rules, secret-scan success. A queued `xcode-cloud`
   suite has no check-run. `main` still `eb63df22`.
   - PR title and body numbers match the diff (`--numstat`: 20/17, 3/3, 65/4, 18/0, 11/2; 5 files +117 -26); one body sentence: m2.

## Findings

- **m1 Minor** `tests/Datasec.Suite.Panel.Tests/PageRuleTests.cs:89` (and `:215`): no R03 input makes the comment removal decide a
  result; a finder without `Comment.Replace` passes R03 and the landed stylesheet (92 comments, 0 named-colour words: my port and the
  seat's `scratch/css_names.txt` agree). The kit's "No cell is vacuous ... R03's new Empty control fails a finder that fires ... on
  comments" holds only for a finder unbounded by blocks. Close: one row `Assert.Empty(StyleFindings("a{color:#0D293C /* navy */}"))`
  (MEASURED by port: `[]` with removal, `['navy']` without). Not a behaviour defect; follow-up.
- **m2 Minor** PR 175 body, Detail bullet 1: "The page script's value is unchanged: a landed cell compares it by equality and stays
  green." The landed cell (`tests/Datasec.Suite.Server.Tests/PanelCellTests.cs:612`) compares the served body with the same constant,
  so it stays green whatever the value; it is not evidence that the value is unchanged. The claim itself is true (my byte comparison,
  F09 at `ShellFrameTests.cs:17`/`:197`, RP-A); the cited reason is not what the diff or that cell does. Fix: name F09 and RP-A.
- **I1 Info** RP-R red-proves only the first new control (`PageRuleTests.cs:84`); xunit stops at the first failed assert, so the
  named-colour controls `:86`-`:88` and `#0D293CA` (`:85`) have no compiled red proof against a finder lacking each branch (the
  drafter's Python port only, DERIVED).
- **I2 Info** No mutant writes a third action (an "extra" beyond the doubled ones); K03's equality at `StateLinkTests.cs:95`-`:97`
  would refuse it (DERIVED from source, not run).
- **I3 Info** Whether the hosted windows checkout writes CRLF stays UNMEASURED: `job-windows.log` `autocrlf|eol` 0 lines (control
  `checkout` 7); OUTSIDE THE FRAME (v), as named. F09 ran green inside windows `total: 4893, failed: 0`.

Counts: Blocker 0, Major 0, Minor 2, Info 3.

## FOUND / TESTED / HOW

- **FOUND:** the script's value is byte-equal at BASE and head and equals F09's pin and RP-A; RP-W (a) MEASURED the raw literal
  carrying CRLF; the CR refusals are real and read the served values; R03's new branches are real and bounded, read only the
  stylesheet; K03's slice is the footer exactly; README words kept; six mutants real with no stray red; commit clean, no token
  handling; PR 175 all checks green including CodeQL. Two Minors (m1 control gap, m2 a body sentence's reason), three Infos.
- **TESTED (read-only):** the commission; kit B2600B whole (two pages) with its Stamp; STATUS whole; the B2599 VERDICT for the form;
  the head diff; at head `PanelAssets.cs:25`-`:40`, `MessageDialog.cs` whole, `StateLinkTests.cs:60`-`:105`, `PageRuleTests.cs:60`-`:95`
  and `:180`-`:240`, `README.md:30`-`:90`, `PanelCellTests.cs:595`-`:620`, `PanelRoutes.cs` asset lines; lane `logs/` listing with times,
  `gate.log`, `s4-compile-pass.txt`, every `mb-`/`mt-` log, RP-A/W/R/K run logs, `s1`/`s5` panel logs, `s5`/`s6` solution summaries,
  `s7-gitleaks.txt`, `s8-hosted3.txt` tail, hosted windows log greps; `gate/mutants_x250.json`, `rpr_x250.json`, `crlf_x250.py` (and
  hashes); GETs tarballs, `pulls/175`, check-runs, check-suites, actions runs by head_sha, `commits/main`.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet); the stylesheet's exact bytes (my literal-join is 19198 bytes vs
  the seat's 19179: method difference, comment count 92 agrees); publish and guard logs beyond STATUS; PR-run job logs (conclusions only).
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`-ru`, `sed -n`, `/usr/bin/grep -i` with positive controls,
  `shasum -a 256`; `python3 -I -B` only over my copies in `fleet/state/s391/d2601/`; `git -C <lane clone> --no-optional-locks`
  `log`/`diff`/`config` (read verbs). Nothing written in any project; no credential file opened.

GATE B2601-X250: GO WITH FINDINGS
