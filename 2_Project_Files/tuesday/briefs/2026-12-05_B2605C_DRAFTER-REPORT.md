STARTABLE: yes — owed 296 and 315 re-measured OPEN at main e5faf6b5 and prototyped green (Ran 159 OK, 17 of 17 mutants MATCH, CHECKS 10 of 10); python only, no slot; stamp_check exit 0 (81 of 81)

# B2605C drafter report: lane C, seat X255, sweep B2604C row OXR (release and CI), OXPd_2

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605C_SEAT-X255_oxpd2-release-checks-binding-and-zlib-pins.md`, **53181 bytes** (`wc -c`), + `.measured` (81 claims, 81 measured; `stamp_check.py <kit>` rc 0). 9 stamp slots left as four underscores. **Seat reading total about 191 KB** with the kit (MEASURED `wc -c`; plus CLARIFICATIONS' last six entries, not measured). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s392/d2605c/` (tools in `seat-tools/`, earlier prototypes moved to `_quarantine/`, nothing deleted). Drafter clocks: first `date` 02:48:47, last before this report 03:13:08 AEDT, Sat 5 Dec 2026.

## BLUF
- **Main** by my GET: `e5faf6b545c7094df66a2e5995013003da4c9124` (= relayed); open PRs 0; last commit on `build/`/`.github/` `aa688c6d` (PR 169).
- **Built in the kit:** owed **296** (closed image-tag class; job and workflow keys read against a closed list, fail closed; a Dockerfile parser directive before the first keyword line makes it unread; tool and step-between limits named) and owed **315** (K22 pins all 158 bytes outside the zlib text set and the 98 inside; K23 pins that an error while judging a file or a ZIP member fails the run). Three files M: `build/tests/test_oxpd1_edition.py`, `build/tests/test_release_followups.py` (K22 to K26), `ci.yml` FLOOR 154 -> 159. **`release_guard.py` unchanged.** 171 lines added, 11 removed. One G1 gate.
- **Dropped with evidence:** 11, 23, 27 (pin half), 274 and OXPD2-25. They go to the records pass (table below).

## Items, re-measured at e5faf6b5
| Item | State | The read |
|---|---|---|
| owed 296 | OPEN -> built | `test_oxpd1_edition.py:52` `-t \S+ \.`; `jobs()` `:84`-`:99` drops header lines; `:171` skips every `#`; `:222` names three tools only |
| owed 315 | OPEN -> built (pins) | `release_guard.py:139` ZLIB_TEXT; K20 `test_release_followups.py:445` plants `\xc3\xa9`, `\xff` only; walk `:369` and member `:349` have no catch, and no cell pins that. Dictionary forms stay named at `:68`-`:69` |
| owed 11 | no code left; records | the gaps left are named limits at `release_guard.py:67`-`:69`. Inside a non-ZIP archive is a G3 finding (`:69`-`:70`) |
| owed 23 | no code left; records | compressed single-file host: G3 via `is_bundle` (`:225`, `:309`). Base64 limits named (`:62`-`:67`). JSON tab belongs to owed 129 (129 not read) |
| owed 27 | pin half closed; records | `ci.yml:37`/`:102` `0f4a354d...` = `v6.1.0` = `releases/latest` (GET today; control v6.0.0 `a98b5685...`). `.pdb`/`web.config` half: packaging decision (Q-C5) |
| owed 274 | closed but one part; records | G4 at any boundary `release_guard.py:154`; uploads bound (K05, K08); E08 widened = K03 `test_release_followups.py:118` over `server_sources()` `:40`-`:47`; edition host start HELD (needs .NET run) |
| OXPD2-25 | closed in code; records/Jira | shapes closed by PR 19 (its 2026-11-23 comment); H8 `repo_rules.py:54`-`:55` + K07 `:178`; five spellings `repo_rules.py:72`-`:74` + K19 `:432` |

## Facts (instrument; control)
1. BASE whole unittest `Ran 154 tests`, `OK`. Census 4+12+7+21+43+54+13 = 154 = FLOOR (indented `def test_` per file; column-1 count 0).
2. Main's push run 47365121052 (job logs by GET), counted with `grep -o -E | uniq -c`:
   - linux: `total: 4909` x2, `skipped: 4`, guards 48 and edition 46.
   - windows: `total: 4909` x2, `skipped: 21`, guards 49 and edition 47.
   - rules: `Ran 154`, `RULES: clean (1113 files)`.
3. Red-first: `Ran 159`, 17 failures (K24 6, K25 6, K26 4, floor 1). After the edition edit only the floor fails. After the FLOOR edit: `Ran 159 tests`, `OK`. K22 and K23 are pins: green at BASE, and their mutants turn them red.
4. Mutants: `MUTANTS: 17 of 17 MATCH, 17 of 17 undone equal`. `LIST: 17 mutants, 1 suites, 6 cells`. The first probe run (expected unset) fixed each expected set before the rows were frozen.
5. `repo_rules.py` over scratch gits of BASE and the prototype: `RULES: clean (1113 files)` both.
6. `checks_x255.py` over a scratch git whose index holds the prototype: `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`.
7. Added-line scans:
   - `words.py` over the added lines and a sample message: `WORDS: clean (2 files)`. Its first run caught `instructions` (the verb class), so I renamed it to `keywords`.
   - Lines over 120 characters: 0. Non-ASCII bytes: 0.
   - Underscore-aware ID scan: 0 (control fired 3).
8. Partition, by `disjoint_c.py`: `PAIRS 21 overlapping 0` over C, A (from the commission), B (from X254's kit), D, kit D, X239 and R404. Controls: 6 of 6 fired.
9. Repository settings and panes:
   - `.private` true, `.permissions.push` true, `gh auth status` logged in, gitleaks `8.30.1`.
   - tmux: 0 OXPd panes. `.tools` holds 0 `x255|b2605c` (control `x24` 10).

## Q-questions (defaults assumed in the kit)
- **Q-C1** 296 + 315 in one round; 11, 23, 27, 274, OXPD2-25 to records (default).
- **Q-C2** job/workflow keys as a fail-closed closed list (default), not a limit-only line.
- **Q-C3** list members exactly what ci.yml uses today (default).
- **Q-C4** no local .NET run (default).
- **Q-C5** owed 27's `.pdb`/`web.config` not this lane (default).
- **Q-C6** owed 274's edition-host start HELD (default).
- **Q-C7** ONE G1 gate on Opus 5.5, round 1 of 2 (default).
- **Q-C8** names X255 / `b2605c-x255` / branch `b2605c/x255-release-checks-binding-and-zlib-pins`; READY Step 0 + 90, push by + 60 (default).

## NEEDS KAM
None.

## UNMEASURED / NOT RUN
- `hosted3.py`, `clone.py`, `mutants_c3.py` run mode: not run.
- No commit or push in a project repo, so the seat's merge-base and identity reads are unmeasured.
- GitHub's own parser on the K25/K26 shapes (GENERAL KNOWLEDGE).
- Owed 129's state.
- CLARIFICATIONS: not read.
- Free disk space.
- One edge: K26 refuses a directive form after a blank line, which Docker reads as a comment (fail closed, pinned on purpose).

## Outside the fences (disclosure)
- **Read in Tuesday's tree:**
  - the commission, DRAFTER_RULES, commission B2581 and B2561's lane rules;
  - sweep B2604C (head, sections 2, 5, 6, 7);
  - kit X242 (B2581C) whole and its report;
  - B2600C and X254 kit headings and owned paths;
  - the B2601, B2602 and B2603 verdict finding lines;
  - the tail lines of the B2546, B2583 and B2587 verdicts;
  - the ledger's 12-04 headlines;
  - `launch_when_cool.sh` and `stamp_check.py` headers.
- **Read in OXPd_2:**
  - `BACKLOG.md` items 11, 23, 27, 67, 274, 296, 315;
  - `CLAUDE.md` lines 7 and 82 by grep;
  - the `.tools` and `Briefs` listings;
  - the checkout's local config (user.email rc only).
- **Remote reads:** Jira OXPD2-25 by GET; GitHub by `gh api -X GET` only.
- **Not done:** no write in any project, no Jira or GitHub write, no mail, no az/ssh/docker, no host HTTP.
- **Git writes:** only in my scratch copies (init/add/commit with a scratch identity).

LAST READ: 03:13:08 AEDT Sat 5 Dec 2026
