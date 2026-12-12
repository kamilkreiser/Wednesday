
## BLIND LIST

**File list of `git diff H N3 --name-only` (own command, with `--numstat`), 7 paths:**

| added/removed | path | mark |
|---|---|---|
| 5/0 | BACKLOG.md | OWNED (lane brief section 3, "`BACKLOG.md`: APPEND ONLY") |
| 2/2 | apps/desktop/README.md | OWNED (section 3, `apps/desktop/README.md`) |
| 3/1 | apps/desktop/src-tauri/src/launch/plan.rs | OWNED (section 3, `src/launch/**`) |
| 1/1 | apps/desktop/src-tauri/src/service/uninstall.rs | OWNED (section 3, `src/service/**`) |
| 4/3 | apps/desktop/src-tauri/src/service/workfolder.rs | OWNED (section 3, `src/service/**`) |
| 80/0 | apps/desktop/src-tauri/tests/sv_end_restart.rs | OWNED (section 3, `tests/sv_*.rs`) |
| 11/0 | apps/desktop/src-tauri/tests/sv_work_folder.rs | OWNED (section 3, `tests/sv_*.rs`) |

None OUTSIDE.

**Found by program over `git diff -U0 H N3 -- <src>/tests`:** 1 test added (`sv_end_restart_over_a_program_not_ours`, row e), 4 rows added to `sv_work_folder_rule`; control (one planted test and one planted row) found 1 and 1.

### The items
- **BL-1 (depth of the name rule).** All four rows put `.claude` at the folder itself or at its direct parent. A rule that looks only at those two places passes every row, yet accepts `x/.claude/a/b`. Shown by: `refused` on that folder. Cells (M) own mutant QO1 and (F).
- **BL-2 (a name that only begins with `.claude`).** No row says that `.claude-notes` is ACCEPTED, so a rule that refuses too much passes. Cells (M) own mutant QO2 and (F).
- **BL-3 (as given against resolved).** `bylink/w` holds the resolved spelling. Nothing holds the given one: a link NAMED `.claude` above the folder that leads to an ordinary folder. A rule over the real path alone passes every row. Cell (F); read only for the mutant.
- **BL-4 (the rows are one loop).** `sv_work_folder.rs:105-108` stops at the first wrong row, so with the name rule gone only `byname/.claude/w` is seen red. Whether the other three each hold on their own needs a probe that asks every row. Cell (M), copy `Q/bm1p`.
- **BL-5 (row e's line stood before).** `move_owner_off` has already set `RunningOutsideUnchecked` before End. A restart arm that meets the stranger and returns WITHOUT going through `found` leaves the same line, the same `None`, the same log inode and the same `["status"]`. Row e cannot tell the two apart. Read only: `sv_end_restart.rs:443, 455`, `service/mod.rs:1505`.
- **BL-6 (why the program is not adoptable).** Row e knows one reason: another pid. A restart arm that takes the recorded pid as proof passes a and e, and adopts the app's own program when its arguments are no longer the ones the settings give. Cell (M) own mutant QO3 with its probe.
- **BL-7 (the README's "two exceptions").** `cd` is an ordinary builtin like `echo`, so a function named `cd` taken from the environment would also replace it: the window could end with neither the refusal line nor the shell's own message. And an `echo` function can do more than print. Cell (L).
- **BL-8 (the locale sentence).** "in another [locale], one byte above 0x7F in any value would stop the list": a valid two-byte UTF-8 letter, or an 8-bit locale, should not stop it. Cell (L), on a copy without `LC_ALL=C `.

### (1) Each added test and row
**Row e, `sv_end_restart_over_a_program_not_ours` (`sv_end_restart.rs:437`).**
- Property: End's restart that meets a program not the app's starts nothing, holds nothing, sends it only `status`, and leaves the not-ours line.
- Fixture: real `coagentd` with an invitation waiting; `reload` puts the restart off to End; the owner is moved off the program by a stranger; a front at the socket passes End's requests to the real program, kills it after `end`, then passes the rest to a second stranger.
- Assertions before the property: inside `waiting_reload` (start line, Start session, pid after reload), `move_owner_off` (page refused, `foreign`, no stops), `stranger` (answers within 20 s), `session_end().expect`. Each could stop the test first, as a set-up red.
- The property's own checks: line (:455), held (:456), log inode (:457), requests (:461), Quit (:465).
- Ways to pass while the code is wrong: BL-5; BL-6; `End`'s returned value is dropped (:447), so a wrong `ended` is not seen; app.log is not read, so a missing log line is not seen; `restart_at_end` left set is not seen.
- Not a way to pass: the restart never looking. Then the line becomes `SessionOff`, or `later` is empty and :461 is red.
- Timing: the front lives 8 s. A slower End would find nothing at the name and START a program: a false red, never a false pass.
- If `COAGENT_TEST_BIN_DIR` is unset the test prints NOT RUN and reads `ok`.

**Inputs the test does not hold:** a program not adoptable for its gate, its log or its arguments with the recorded pid; no record, or an unreadable one; owner `None` or `Silent` before End (only `Foreign`); a live session (only a waiting invitation); End with no reload pending over a program not held; End refused because the first look already meets a stranger (held by other tests, `END_NOT_OURS`); the restart's `NoDataDir` answer; the mode where the program stops between sessions (`Between::Stopped`).

**The four rows (`sv_work_folder.rs:96-99`).**
- Property: a folder named `.claude`, outside the home and `CLAUDE_CONFIG_DIR`, and what is in it, is refused as `Claude` by its name.
- Fixture: `byname/.claude/w`, `byname2/.CLAUDE/w`, and `bylink` a link to `byname2/.CLAUDE`. Set-up assertions: `create_dir_all`, `symlink` unwraps; the twelve older rows come first in the loop.
- The same four run again through a link above the run folder (:149-161), and on the PC (:248).
- Ways to pass while the code is wrong: BL-1, BL-2, BL-3. BL-4 is about what a red shows, not about passing.
- A side effect: the older red control counts folders a text compare accepts through a link (`fired > 0`, :162). The four new rows add to the count for a reason that is not the link (that text compare never knows the name), so the count can no longer fall to 0 even if the older rows stopped firing.

**Inputs the rows do not hold:** letter cases other than all small and all capitals (`.Claude`); depth 2 or more below; names that only begin or end with `.claude` (`.claude-notes`, `x.claude`, `.claude.json`), which must be accepted; a link at the last part that is named `.claude` (answered `NotAFolder`); a link above NAMED `.claude` that leads elsewhere; the data disk's spelling `/System/Volumes/Data/…`; no `HOME` in the environment; a folder that HOLDS a `.claude` (most projects), which must be accepted.

### (2) The code they stand on, and wrong forms the round does not see
| code at N3 | wrong form | a public input that shows it |
|---|---|---|
| `workfolder.rs:173` (`forbidden` in `refused`) | only the folder and its parent looked at | yes: `x/.claude/a/b` |
| same | the real path alone given to `forbidden` | yes: a link named `.claude` above an ordinary folder |
| same | the name rule asked only when `HOME` is set | yes: an environment without `HOME` |
| `checks.rs:274` (`n == ".claude"`) | `starts_with`, `contains` | yes: `.claude-notes` refused |
| `checks.rs:214` `fold` | capitals folded one way only (`.CLAUDE` replaced, not lower-cased) | yes: `.Claude` |
| `checks.rs:227` `spellings` | the resolved form of the whole path only, not of each ancestor | no: the folder always exists when `refused` asks |
| `mod.rs:1504-1509` restart, `Up` | the recorded pid taken as proof | yes: settings saved between End's look and the restart's |
| same | returns without `found` | in the line only when the owner was `Silent` or `None` before End; else only app.log |
| same | returns a fixed `false` for `ended` | yes, with a live session |
| `mod.rs:1496` | `restart_at_end` not cleared | yes: the next End restarts again (older code, in M) |
| `mod.rs:1515` | `NoDataDir` starts nothing | not through a real home |
| `mod.rs:581` `adoptable` | any one condition dropped | yes; older tests aim at these, not the round |
| `mod.rs:657` `not_ours` | the owner not set to `Foreign` | not by row e (it is `Foreign` before); by the older set-up (`foreign()`) |

### (3) The first check's two survivors, from the diff alone
- **QB1.** The rows were written to hold `checks::forbidden(work, env).is_err()` at `workfolder.rs:173`. Mutant: that half of the `||` taken out. Expected red: `sv_work_folder_rule` at `tests/sv_work_folder.rs:106`, message naming `…/byname/.claude/w`, left `None`, right `Some(Claude)`.
- **QB3.** Row e was written to hold the early return at `service/mod.rs:1505-1507`. Mutant: `let _ = self.found(st, s);` then `None`, with no return. Expected red: `sv_end_restart_over_a_program_not_ours` at `tests/sv_end_restart.rs:455`, "e: the line", left `SessionOff`, right `RunningOutsideUnchecked`.

### (4) My own mutants for cell (M) (each anchor counted 1 at N3 by Python)
| name | file:line | edit | attacks | expected |
|---|---|---|---|---|
| **QO1** | `workfolder.rs:173` | the name rule holds only when `.claude` is the folder's own name or its direct parent's, as given or resolved | BL-1, depth | SURVIVES: all four rows sit at depth 0 or 1; deeper rows under the home are held by identity |
| **QO2** | `checks.rs:274` | `n == ".claude"` becomes `n.starts_with(".claude")` | BL-2, a name that only begins so | SURVIVES: no accepted row anywhere has such a name |
| **QO3** | `service/mod.rs:1504` | a program with the recorded pid is adopted without `found` | BL-6, why it is not adoptable | SURVIVES: row a is adoptable anyway, row e has another pid |

### (5) The rewritten sentences, mode by mode (what decides each)
| sentence | modes | what I read |
|---|---|---|
| `workfolder.rs:24-28`, a swap is caught when the real path is no longer the saved one; another real folder passes | link put there / real folder put there / nothing there / swapped after the compare | `plan.rs:274-280`: link refuses; real folder passes; nothing there: `cd` fails, exit 1; after the compare: not caught. Holds in each, to be run in (L) |
| `uninstall.rs:86`, the added half: with `COAGENT_APP_DATA_DIR` elsewhere the folder kept is the one that holds that data folder | variable unset / default folder / elsewhere | `client.rs:321`, `daemon.rs:47-51`, `uninstall.rs:182`: holds. A risk of reading: the line also says "you can drag it to the Trash yourself", and the folder above a chosen data folder may hold other files (the module doc says so at :10-11) |
| `plan.rs:214-217`, another locale stops the list at one byte above 0x7F; the names after it stay, the three in capitals excepted | C / UTF-8 with a lone byte / UTF-8 with a valid letter / an 8-bit locale; names before / after the byte; capitals / small letters | `plan.rs:224`. The last line's `-u` covers the three capitals. The first half looks too wide for a valid letter and for an 8-bit locale (BL-8) |
| README:81, any folder named `.claude` in any letter case and any folder inside one | itself / inside at any depth / letter case / through a link / a link so named | `checks.rs:272-284`, `workfolder.rs:173`: holds |
| README:81, folders are ALSO compared by what they are on the disk | letter case / link above | `workfolder.rs:99, 163-178`: holds |
| README:87, each refusal is one line, with two exceptions | folder gone / link / name with a break / `echo` function / `cd` function / `sh` is bash, dash or zsh | `plan.rs:224, 274-280`: the two exceptions hold by reading; a `cd` function looks like a third (BL-7) |
| `sv_work_folder.rs:76-78` comment | the four rows | holds |
| `sv_end_restart.rs:389-391, 430-435` comments | - | hold by reading; "turns e red: the line becomes `SessionOff`" is QB3's run. The module table (:7-20) has no row e |

**Same claim, not touched by the round:** `plan.rs:219-223` ("for either the file prints one line and exits 1", and only `[` named as replaceable): the `echo` corner. `plan.rs:204-205` ("What the launch file prints when…"). `launch/words.rs:25-27` (a conditional sentence: with such a function the window may show neither sign). `workfolder.rs:15-18` ("never by text", beside the rule by name at :13-14). `state.rs:78` (does not name the `.claude` rule).

