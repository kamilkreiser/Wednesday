From Tuesday, Datasec / Security Composer. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat C120 (kit B2868E): PCOMP-66, the rendered-text credential scan reports a directive that begins inside an exempt label run.** One engine source file and one test file, one commit, one branch. **No deploy of any kind, no content release, no `content/` path, no CONTENT_HASH read for a write or written, no host, no Jira write.** Gate **G1** (security: the credential detector). Model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`; `0_Brain/dashboard/data/models_latest.json:17`); the project's CLAUDE.md names no model. Marks: MEASURED, DERIVED, RELAYED, PREDICTED. Drafted 2026-12-09 from 06:30 AEDT by drafter B2868 (read-only; nothing run in this project).

## THE TICKET (RELAYED from SWEEP-0620; the drafter did not read Jira)
"The rendered-text scan can miss a directive that begins inside an exempt label run: the B350-5 fix opened a sibling bypass in the test-only renderedTextCredentialShapes variant ... Fix shape from the gate: report when EITHER main's alignment OR the resume-at-value-token alignment finds a non-exempt match whose value reads as a secret (both linear, so is the union). Regression cells: the 72 + 18 members; the four B350-5 strings stay flagged." Source of the shape: gate G29's STATUS `<briefs>/2026-10-21_B358_STATUS.md:422`-`:429` and W13's `2026-10-21_B423_STATUS.md:156`-`:159`. **Step 1 reads PCOMP-66 by the project's own Jira reader (token in-process, never printed); acceptance asking for anything else: STOP.** The "deferred" on the ticket was a coordinator's round-size call, not a word held back from the product owner. Who else can call this with a value they choose (DERIVED): whoever writes the text of a document the product renders (answers, notes, imported settings); the variant decides whether a credential in that text is reported.

## FACTS (MEASURED at code main 132e461f by GET and a tarball of that commit)
- main `132e461f4a5d69acff7537ea056cf3a31652781d`, open PRs 0; push runs of it: `Push on main` (CodeQL default setup) success; the repository holds no `.github/workflows/` (no hosted test run: every number is local).
- `packages/engine/src/secrets.ts` blob `88b77292f1cc`, 506 lines: `:44` `const matchesDirectiveValue = ...`; `:51` `every.lastIndex = found.index + found[0].length - value.length;` (the resume at the value token); `:283` the strict `config_directive` uses `matchesWhere`; `:348` `RENDERED_TEXT_SHAPES` swaps in `matchesDirectiveValue` for `config_directive` only; `:389` `export function renderedTextCredentialShapes(text: string): string[] {`. Lines `:38`-`:42` (the B353 comment) hold one first name in an example and one `…` (U+2026).
- Callers of the variant outside tests: `packages/engine/src/index.ts` and `secrets.ts` only (MEASURED by grep over `apps/*/src` and `packages/*/src`; control: `credentialShapes` names 12 non-test files under `src/`). `packages/engine/test/b353-rendered-text-variant-scope.test.ts` pins that scope.
- `packages/engine/test/b330-label-run-credential-shape.test.ts` blob `9d29d54d6160`, 189 lines, 9 indented `it(` (column-1 count 0). Neighbours: `s45-cr-credential-shapes`, `s47-crf-linear-detector`, `s47-crf2-linear-detector` (the differential), `b353-rendered-text-variant-scope`, `w3r2-minor3-credential-shapes`, `packages/renderers/test/policy-document.test.ts`, `render.test.ts`.
- The gate's corpus: `<briefs>/2026-10-21_B358_evidence/runs/r2_E_contradicting_head_G29.json` (a list of 72) and `r2_exh_v7_8_G29.json` (`examples.Econtra`, 18). The members were read by structure only; they may hold a first name as the user word.
- `content/release-demo/CONTENT_HASH` blob `23cd95f58dd0`, `content/release-draft/CONTENT_HASH` blob `09d597c64f07` (a missing path answers 404). Recipe for checks: seat B1569 (`<briefs>/2026-11-15_B1569_STATUS.md` lines 56-66, `.tools/b1569/scripts/heavy.sh`, READ-ONLY, copied and renamed by program); `scripts/ci.sh` read by its header only.

## THE PROPERTY AND THE WORK
**Property:** `renderedTextCredentialShapes(t)` includes `config_directive` exactly when the strict scan's alignment with exempt matches dropped, OR the resume-at-value-token alignment, finds a non-exempt match whose value reads as a secret. A pure title-cased label run stays clean; `credentialShapes` (strict) is byte-for-byte unchanged in behaviour; both passes stay linear.
- **P1** `secrets.ts`, `matchesDirectiveValue` (`:44`-`:58`) and its comment (`:35`-`:43`) only: two passes over the text (lastIndex after the whole match; lastIndex at the value token, as `:51`), each skipping exempt matches, the result their OR. Added lines plain ASCII and naming no person. Removing `:41` (which holds the name and the `…`) is allowed: the banned-name and byte checks apply to ADDED lines only.
- **T1** `b330-...test.ts`, appended cells: **U1** every member of the 72 and the 18, rebuilt by a generator in the test from its shape with a made-up capitalised user word (never copied; the seat proves each rebuilt member is flagged by strict and missed by the variant at BASE); **U2** the four B350-5 strings stay flagged; **U3** CONTROL the four `LABEL_RUNS` stay clean; **U4** linear time: the variant on a 100000-character run of repeated label runs finishes within the bound `s47-crf-linear-detector` uses for its rules (read that file's bound; quote it).
- **Mutants** (one at a time, undone by `cmp`; compile each first, an error is a STOP question): MC1 drop the first pass (red U1); MC2 drop the second pass (red B350-5 rows of U2); MC3 drop the exemption in both passes (red U3). Red sets recorded over the whole engine test run (PREDICTED-MINIMUM: at least the rows named).
- Red-first at BASE: U1 red, U2-U4 green (PREDICTED; the drafter compiled and ran nothing).

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer`; `<lane>` = `<project>/.tools/b2868e`; `<clone>` = `<lane>/clone`; `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2868e/pcomp66-rendered-scan-union`, cut from slot BASE, pushed once; Tuesday opens the PR and squash-lands it pinned to the reviewed head (C-101 and C-161, as `<project>` records, RELAYED via kit B2836E), through CodeQL, never bypassed. Clone as B1569 did (`git clone --no-hardlinks --no-checkout '<project>/2_Project_Files' '<clone>'`, origin `git@github.com:datasecau/Datasec-Security-Composer.git`, every network verb with the project deploy key as kit B2836E's PLACES names it; existence only, never open it). Never `cd`.

## OWNED PATHS
`git diff --name-status --no-renames <BASE>` lists exactly `M packages/engine/src/secrets.ts` and `M packages/engine/test/b330-label-run-credential-shape.test.ts`. Any other path: STOP.

## REFUSE AT ONCE (Step 0; nothing written)
A run of four underscores in your Step-0 copy, or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; `<lane>` exists; `matching-refs/heads/b2868e` by GET not 0 (control `heads/b2529b` 1); a `<briefs>/*_B2868E_STATUS.md` exists; another pane whose name holds `Composer`; code main not BASE (then: the new commits touch neither `packages/engine/` nor `content/`, else STOP); either CONTENT_HASH blob at BASE not as FACTS.

## THE WORK BY STEPS
0. `date`; FIRST line of `<briefs>/2026-12-09_B2868E_STATUS.md` `BUILD B2868E: PENDING`; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. Setup, PRIOR WORK, the ticket. `<lane>/{scripts,logs,scratch,quarantine,runs}`; heavy.sh copied; the clone; branch at BASE; identity ONCE by `git config --local` to slot IDENTITY; `scripts/install-hooks.sh` once. Re-count the variant's callers (FACTS).
2. BASE checks (HEAVY, B1569's table): `npm run lint`, `npm run format:check`, `npm run typecheck`, `npx vitest run packages/engine packages/renderers`, `scripts/secret-scan.sh --tree`, `scripts/test-db.sh`; every rc and count.
3. T1 at BASE: U1 red, U2-U4 green; P1; T1 green; MC1-MC3 red sets.
4. HEAD checks (HEAVY): Step 2's list in an image built from the EDITED tree (B1569's deviation, its STATUS line 56); every count equals Step 2's plus T1's new cells; the differential and linear files green.
5. CHECKS: OWNED PATHS by program (plant `README.md`: fires; quarantine); both CONTENT_HASH blobs equal BASE's; ADDED bytes above 126: 0 (planted `\xc3\xbc` counts 1; removed lines exempt); underscore-aware names scan of every ADDED line and the commit text (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_` fires; removed lines exempt); CodeQL NOT RUN locally.
6. ONE commit (inside the heavy lock: the pre-commit hook runs docker), subject `Engine: the rendered-text scan reports a directive that begins inside a label run (PCOMP-66)`; the configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main again: moved and touching `packages/engine/` or `content/`: STOP. Push the branch by sha, no force.
7. CONTEXT: ~70% no new step; ~75% stop safely, `<briefs>/2026-12-09_B2868E_HANDOVER.md`, last line `HANDOVER B2868E: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, DEVIATIONS, NOT RUN, FOR RECORDS (PCOMP-66 met on merge; not moved here). **LAST LINE:** `READY B2868E-C120: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## HEAVY, PARTITION, HOLDS
`<project>/.tools/composer-heavy.lock` is the project heavy lock: every `docker` verb, lint, typecheck, vitest, `test-db.sh` and the commit run only while holding it, one job at a time, load1 under 24. Never break another seat's lock. Bind mounts from this drive hang: `docker create`/`cp`/`start -a` only.
**Partition** (drafter's `partition2868.py`: 0 shared; planted control FIRED; 0 open Composer PRs; kit B2836E (C119) owns `DEPLOY.md` only). **HOLDS:** no edit of `apps/api/src/secrets.ts` (another file) or of strict `credentialShapes`; no deploy, host, content release, `content/` path, record file or Jira write; never delete (quarantine). A READY without `## PRIOR WORK` is returned. No message to a human. **No history.md entry, even at wrap: STATUS only.** STATUS built whole to a temp file, then `os.replace`d.

## PRIOR WORK (MEASURED 06:42)
207 branches by GET: `pcomp-?66|b2868|label-run|rendered-text` 0 (control `b2529b` 1). 137 PRs, all states: titles matching `PCOMP-66|label run|rendered|credential` 0 (control `deploy guide` 12).

## Questions with defaults
Q1 Corpus: (a) rebuild the 90 members by shape with made-up user words; (b) copy them (refused if any holds a name). Q2 Level: (a) Opus C3, G1 round 1 of 2. Q3 U4 bound: (a) the s47 file's own bound.

## Stamp
- STAMP: ____
- BASE (code main, 40 hex): ____
- IDENTITY (the code clone's `user.name` and `user.email`): ____
- LAUNCH WINDOW: ____
- HARD STOP (clock): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/Composer-C120 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec Security Composer' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2868E_SEAT-C120_composer-pcomp66-rendered-scan-union.md'"`

READ-WHOLE-BY-TUESDAY: ____
