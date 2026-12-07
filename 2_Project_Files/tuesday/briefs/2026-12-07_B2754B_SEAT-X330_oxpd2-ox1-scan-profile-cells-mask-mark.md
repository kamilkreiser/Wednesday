From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X330 (kit B2754B), lane OX1, OXPd 1.x adapter only: owed 349 (scan-profile cells), 155 client half (mark a masked element that held element children), 270 third note (scrub order).** One commit. Gate **G1** (155 changes C# behaviour), round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; `fleet/specs/model-routing.md:92`, C2). No printer, `az`, Jira, deploy, mail or records file. Marks: MEASURED (sidecar), RELAYED, PREDICTED. Drafted read-only for Tuesday s466.

## PLACES
**BASE** = main `f25abc4c2a6804722478b870312e1abab119fc0d` (MEASURED; 0 open pull requests) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2754b-x330`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s466/d2754/kitB-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `OX` = `src/Datasec.Suite.Adapters.Oxpd1`, `OT` = `tests/Datasec.Suite.Adapters.Oxpd1.Tests`. Branch `b2754b/x330-scan-cells-mask-mark`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source, `<project>/BACKLOG.md`)
- **349** (2739-2745): "five checks of the reader have no cell that fails when the check is removed"; owed: rows of S15 "with the five mutants as the rows they must turn red".
- **155** (1186-1193), client half only: "a read that marks a masked element that held element children"; the lab's half landed.
- **270** (2085-2093), third note only: "a secret that is itself a substring of an id leaves that id's other characters in a fault code".

## THE CODE (MEASURED at BASE)
`OX/Oxpd1Scan.cs` checks `:250`, `:297`, `:305`, `:312`, `:322` (as 349 names them); cells `OT/ScanTests.cs:830` (S15) and `:873` (S16). The mask `OX/Oxpd1Soap.cs:364` (`XElement copy = new(element.Name);`); a deny-listed element gets the replacement text and returns at `:378-382`. Scrub before ids: `OX/Oxpd1Client.cs:343-344`, then `Oxpd1Scan.cs:745` and `Oxpd1Context.cs:352` (`WithoutIds`). PR 221 changed `Oxpd1Soap.cs`: re-read `:340-420`, confirm the mask path.

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **349 (proof only; `Oxpd1Scan.cs` is NOT changed).** S15 gains rows `list-text`, `list-attr`, `item-attr` (on `backgroundCleanups`, item `BackgroundCleanup`, value `Value2`), `pair-attr`, `pair-renamed` (first child `mode`), `pair-swapped`, `pair-empty-types` (list 11, built as the `pair-no-types` row is); S16 gains `flag-element`. Each expects `MalformedAnswer`. The six frozen rows of `<src>/mutants_x330.json` (never edited) each turn S15 or S16 red.
2. **155 client half.** When a deny-listed element held one or more element children, its copy's one text node is the replacement text followed by a fixed mark, `internal const string HeldChildrenMark = "[removed:children]"` in `Oxpd1Soap`. No element or attribute is added (a name could collide and throw). Text-only: unchanged. The lab reads the mark in a later lane.
3. **270 third note: recorded, not reordered.** The adapter README's Limits say the scrub runs before the id replacement: a secret inside an id leaves the id's other characters, never one of the secret's; ids first could leave part of a secret holding an id. No product change.

## OWNED PATHS (a property, then at least these)
Only `OX/**`, `OT/**` (33 files, MEASURED), each M: at least `OX/Oxpd1Soap.cs`, `OX/README.md`, `OT/ScanTests.cs`, `OT/ClientTests.cs`, `OT/ScrubOrderTests.cs`; a landed cell pinning a masked text may gain the mark, named. Never: `OX/Oxpd1Scan.cs` (mutants are undone), `...Oxpd1.Agents/**`, any Lab or Server file, a csproj or lock file. A red Lab cell is a STOP (PREDICTED none: the lab counts `id` elements). Any other shape: prove it meets the property or STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A slot unfilled or no `READ-WHOLE-BY-TUESDAY: DONE` last line; a `<src>` file differs from S6; `<lane>` exists; `matching-refs/heads/b2754b` length not `0` by `gh api -X GET` (control `heads/b27`); `gh` not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`; `<project>/.tools/dotnet/dotnet --version` not `10.0.404`; `<project>/.tools/heavy-slots` not `2`; an `OXPd2` pane S3 does not allow.

## THE WORK
0. FIRST line of `<briefs>/2026-12-07_B2754B_X330_STATUS.md`: `PROGRESS B2754B-X330: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` + a `date` clock from the same command.
1. **Setup, PRIOR WORK.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `switch -c` the branch at S2. PRIOR WORK: the `b2754b` refs; `git -C '<clone>' --no-optional-locks grep -c -i -F 'HeldChildrenMark' HEAD -- src` prints nothing, rc 1 (control: `XElement copy = new` over `OX` prints a row); `<briefs>` held no `x330` name. `python3 -I '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x330.json' --list` ends `LIST: 6 mutants, 1 suites, 4 cells`. BASE (HEAVY): locked restore, build, the `OT` executable, its `Total:`.
2. **Read** THE AUTHORITY and THE CODE; a source that differs is a STOP. Predictions to `<lane>/scratch/predictions_x330.txt` (new cases; totals; rules 1145, no file added; guards 48, 46, 49, 47).
3. **Cells, then red.** S15/S16 rows (green on BASE: it refuses them already); `ClientTests.K17`, red on BASE (`networkCredentials` holding an `id`: text = replacement + mark, no `id` descendant, not refused; text-only: no mark); `ScrubOrderTests.O03`, green on BASE (a context and a scan fault code holding an id that contains the secret: no run of the secret). K17, O03 free (MEASURED). An outcome that differs from the prediction, or a `Total:` of 0, is a STOP.
4. **Green.** THE DESIGN 2 and 3; build `0 Warning(s)`; every cell green; mark pinners named.
5. **Mutants:** copy `gate/mutants_x330.json` to `<lane>/scratch/` and add ONE row `mMark` there (the mark not written; expected `ClientTests.K17`), compiled once first; `mkdir '<lane>/keep'`; `python3 -I '<lane>/gate/mutants_c3.py' '<lane>/scratch/mutants_x330.json' '<clone>' '<lane>/keep' run '<lane>' 'B2754B seat X330'`, last line `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal` (PREDICTED). The six frozen NEW texts were never compiled by the drafter: a compile error is a STOP question.
6. **Chain** in the forms of `<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`, owner word `'B2754B seat X330'`: `git add` by name; locked restore (lock files equal BASE); build; whole solution `failed: 0`; publishes, `release_guard.py`; `unittest` 162; `repo_rules.py .` 1145.
7. **CHECKS:** OWNED PATHS by program with a control; `git diff --quiet BASE -- OX/Oxpd1Scan.cs` rc 0; `gitleaks git --staged` clean (planted-token control); `words.py` on added lines and message; CodeQL local NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x330.txt'`, configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Fetch main: a landing on an owned path is `STOPPED: NEEDS TUESDAY main moved under <path>`; else rebase (CP1's and X328's landings touch none), a conflict is `rebase --abort` and STOP. Push by sha, no force; compare ahead 1 behind 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <BASE total + new cases> --rules 1145 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (BASE run 47762954261: 5406, 1145, MEASURED; another main: re-derive by GET). Red is a STOP; never re-run.
9. **CONTEXT BAND:** at about 75% stop safe (every mutant undone); write `<briefs>/2026-12-07_B2754B_X330_HANDOVER.md`.
10. STATUS: a section per step, PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN, FOR TUESDAY. **LAST LINE exactly one of:** `READY B2754B-X330: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2754B-X330: next <step> | done <steps>`.

## HEAVY
ONE OXPd heavy slot via `<lane>/gate/heavy.py` only, as X316's kit line 145; every restore `CI=true`, `--locked-mode`, `-p:NuGetAudit=false`; a restore error not NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`) are RECORDED; a mutant DIFFER whose only extra red is class 204 runs that mutant once more; every hosted red is a STOP.

## PARTITION (by program, `disjoint2754.py` beside `<src>`)
X329 (kit B2754A, CP1): 0 shared files. X328 (QR host, `Hub` and READMEs): 0. X326 (M577, `<project>/.tools/b2748b-x326`): no repository write; never touch it. Control: a planted Hub path in CP1's set makes CP1's X328 overlap 2.

## STANDING LINES AND HOLDS
No message to any human; never skip a failure; never delete (MOVE to quarantine); counts with a control; no B-number, seat id or name in repository text; STATUS via temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned.

## FOR RECORDS / FOR TUESDAY
349 done on landing; 155 open until the lab reads the mark; 270 open (first note). G1: BASE..head whole; can the mark throw, leak or hide a value; each mutant's red row.

## Questions with defaults (none STOP-class)
Q-1 mark as text (default; a password holding its text is refused, as with the placeholder today, and README Limits says so); (b) an element, re-draft. Q-2 270 recorded (default); (b) one joined pass, re-draft. Q-3 start beside X329 when a slot is free.

## Stamp
- (S1) STAMPED 18:53 AEDT 2026-12-07 by Tuesday s466; read whole: this kit (Read tool). Source lines printed by Tuesday at BASE by GET: `OX/Oxpd1Soap.cs:364` `XElement copy = new(element.Name);` and `:378-:382` the deny-list branch adding the replacement text and returning. **SECURITY SURFACE (stamp rule 15):** THE DESIGN 2 changes what a masked secret's copy holds; who chooses the input is the printer's answer (an element under a deny-listed name), so a device can choose the children: your K17 must also show a child holding a secret-looking text leaves none of it in the copy. G1 reads this.
- (S2) BASE f25abc4c2a6804722478b870312e1abab119fc0d (origin main by ls-remote at the stamp); its push run 47762954261: total 5406, rules 1145, unit 162, floor 162 (RELAYED from the drafter's GET, not re-read); open PRs 0; matching-refs heads/b2754b 0 (control heads/b27 15).
- (S3) PANES: ONE OXPd pane allowed beside you: `Datasec/OXPd2-X328` (QR host fix, Hub and READMEs, 0 shared files; holds or will hold one heavy slot). heavy-slots reads 2. X329 (CP1) is NOT launched; it launches after X328 pushes.
- (S4) Q-1 YES the mark as text (default). Q-2 YES 270 recorded, not reordered (default). Q-3 YES. All three are the kit's defaults, approved by Tuesday (not the product owner).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 -- `<project>/CLAUDE.md:7` and routing row C2 (`model-routing.md:92`) -- level opus -- no port used.
- (S6) TOOLS-SHA, hashed by Tuesday at the stamp (7 files in `<src>`): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x330.txt 004c919ffdd9c63f57a4672e34390cccd39dc6d7405e26d21124c3e6ea42e0f6; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; mutants_x330.json c266e416d57decfa41ed0b127864bc690da759c56818ee905fb56c39f51ad1ce; words.py 6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb.
- (S7) HARD-STOP: latest start 20:00 AEDT 2026-12-07; push by 23:00; READY by 23:45; hard stop 00:30 AEDT 2026-12-08.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X330 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2754B_SEAT-X330_oxpd2-ox1-scan-profile-cells-mask-mark.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: DONE s466
