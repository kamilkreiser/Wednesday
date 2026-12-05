STARTABLE: YES — lane DOCS at main cdd36548 (unmoved, 7 of 7 green, 0 open PRs): owed 368, 370, 351 and 152 (README half) all open, none dropped; kit X292 changes 3 READMEs with 9 frozen edits (44 lines added, 8 removed), census stale 4 -> 0 and new 0 -> 5; no build, no heavy slot; gate G2.
READ LIST: 144527 bytes (kit 47768 + CLAUDE.md 12166 + items 6904 + three READMEs 43674 + code ranges 27854 + edits json 6161), about 141 KB, under 250 KB; no file over 40 KB (LB 34220 read whole).

# DRAFTER REPORT B2687A (lane DOCS, seat X292, OXPd 2 owed 368, 370, 351, 152 README half), Tuesday s440, Sun 2026-12-06

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687A_SEAT-X292_oxpd2-readmes-hub-sharepoint-lab-368-370-351-152.md`
- 47768 bytes, 221 lines, printable ASCII (written through an ASCII encoder); 8 stamp slots, all `____` (S1 to S7 + `READ-WHOLE-BY-TUESDAY: ____` last).
- `stamp_check.py <kit>`: **98 claims, 98 measured, rc 0** (sidecar `<kit>.measured`, 9.7 KB). `stamp_check.py --selftest`: `selftest: OK`. Many claims are prohibition words or rule fragments; those lines say "not a matched literal" with what the drafter did read.
- Name scan (underscore-aware; control `x_by_Kreiser_y` fired) 0; card-id scan 0 (control fired).

**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s440/d2687a/` (`<d>`): `seat-tools/` (8 files), `clone/` (draft clone, push URL `invalid://no-push`, scratch branch `proto-x292`, edits staged, NO commit), `base/` (worktree of BASE), `make_edits.py`, `proto.diff`, `u0.txt`, `ns.txt`, `added.txt`, `census-{before,after,control}.txt`, `checks{,-control}.txt`, `hosted/` and `hosted2/` (BASE's job logs), `disjoint2687a.py`, `disjoint.txt`, `tree.txt`, `branches_touching.txt`, `closed_prs.tsv`, `leakdir/`, `probe152/`, `moved/apply_x282.py`.

## Differences from the sweep and commission (read at source; first)
1. **X290 is now LIVE** (pane `%1608 Datasec/OXPd2-X290` at 06:22:25); the sweep saw no pane. A lock folder `wave1-heavy.lock.d` was listed in `.tools/` at 06:22:25 and was gone at the next read (a heavy job's lock, not this lane's). Not a stop: disjoint by path.
2. **Hosted numbers moved since kit B2666A**: total **5155** (was 5107), rules **1129** files (was 1128). `hosted3.py` over BASE's push run 47555086084 printed `PASS` with these.
3. Item 152's line numbers: the item's Where line names README `:186`-`:187` and LabFiles `:411`/`:421` (at 504ca043); at BASE they are README `:200`-`:203` and LabFiles `:447`, `:452`, `:457` (the sweep's numbers agree).
4. Item 351 needs, besides the section, two more lines the item does not name but the census found stale by the same fact: `LB:8` (the opening's verb sentences) and `LB:10` (the host rule's verb list "(`read`, `write` and `echo`)": `scan-profile` takes a host through the same parser, `Oxpd1Command.cs:41`). Both are IN.

## BLUF
- **BASE = `cdd365488c9830c0f87d676967a0e047b38e6d12`** (GET `commits/main` 06:15:47; `ls-remote` 06:24:18). 7 of 7 check-runs success. Open PRs 0. `matching-refs/heads/b2687a` 0 (control `heads/b26` 31).
- **Items (BACKLOG `56e2747f`, each `[ ]`):** 368 line 2864, 370 line 2878, 351 line 2743, 152 line 1161 (control `^367\. ` 1). None already fixed: census at BASE `stale 4 (S1 1, S2 1, S3 1, S4 1); new 0`.
- **The code** (THE CODE LINES): `ServerHost.cs:188`-`:191` the `#if` block closes before `:193` (start route in both editions); `SignInRoutes.cs:137`/`:140` H1 on a refused setting; `SharePointRoutes.cs:529` the pattern; `Oxpd1Command.cs:1267`-`:1465` the verb (exit codes 2, 4, 5, 6, 7, 8, 9); `LabFiles.cs:447`-`:457`.
- **Prototype** (scratch clone, BASE + 9 edits, staged): `3 files changed, 44 insertions(+), 8 deletions(-)`; `EDITS: 9 of 9 applied`; `CHECKS: 5 of 5 PASS`, `CONTROLS: 5 of 5 FIRED`; census `CONTROL FIRED: 11 of 11`, after `stale 0 ... new 5 (N1 1, N2 1, N3 1, N4 1, N5 1); stay K1 1, K2 1; lines 27; files 37`; `WORDS: clean (2 files)` (control 13 of 13); gitleaks 8.30.1 no leaks (dir and `--staged`); `repo_rules.py` `RULES: clean (1129 files)` on BASE and prototype.
- **Slot basis re-measured:** no test, build file or workflow reads the three files (FACT 6: 14 `readme` lines in tests/build/.github, none a path of the three; csproj/props/targets/sln: 0, rc 1, control 7). No heavy slot.
- **Disjointness:** `disjoint2687a.py` (a copy of `disjoint2685.py`, DOCS row = final list, two DOCS controls added) printed `pairs 78 overlapping 0`, `empty sets 0`, `named files missing from tree 0`, `item files owned by their lane only 28 of 28`, `DOCS 3 files`, every control `True` (8). Tree = the sweep's (same 1129-path set).

## D-decisions (Tuesday's as coordinator; each also a Q in the kit)
D1 hub: the start route named with its condition and "in both editions". D2 number rule as the pattern reads it. D3 six verbs, `scan-profile` in the opening and host-rule lists. D4 a 26-line section (heading with required options only). D5 a Limits line (stub only; device answers UNMEASURED). D6 152: Limits line plus a pointer from the `nothing is owed` bullet; code half stays OXL's.

## Q-questions for Tuesday (each default written into the kit) — **6 Qs, 1 STOP-class**
- **Q-X1 (STOP-CLASS): the frozen wording.** Default: as frozen. Alternative: reflow the short lines (more removed lines, no new fact).
- Q-X2: 152 = Limits line + pointer (default) vs Limits only.
- Q-X3: section heading with required options only (default) vs the full usage (over 237 characters; a K4 exception).
- Q-X4: QA tier **G2 docs gate** (the commission's and sweep's; default) vs no gate as for B2666A.
- Q-X5: READY by Step 0 + 60, push by + 40.
- Q-X6: names X292, `b2687a-x292`, branch `b2687a/x292-readmes-hub-sharepoint-lab`, pane `Datasec/OXPd2-X292` (X292 unused: 0, control X290 3).

**NEEDS KAM: none.** Text only.

## Chain inputs
| Step | Uses | From |
|---|---|---|
| 0 | the stamp | Tuesday |
| 1 | `<src>`, origin, S2 | drafter's scratch; GitHub; stamp |
| 2 | BASE files, edits json | Step 1 |
| 3 | edits json, `apply_x292.py` | Step 1 (`<lane>/gate`) |
| 4 | edited tree, `census_x292.py` | Steps 3, 1 |
| 5 | edited tree; `checks_x292.py`, `words.py`, message file; `repo_rules.py` | Steps 3, 1; BASE |
| 6 | staged tree, message file, `hosted3.py`, S2 numbers | Steps 5, 1; stamp |
No step needs a later step's file.

## FOR RECORDS (R426) and later lanes
- The four items' text halves land with this PR; 152's code half stays open (OXL). SP3 (363) and OXL (152 code) each re-read the sentence this lane writes when they land.

## UNMEASURED / NEVER RUN (said so in the kit)
- Every check on the SEAT's tree is NEVER RUN (each ran on my prototype with its control fired). `clone.py` in `seat` mode not run by me (RELAYED: X259, X282).
- FACT 9: the 152 shape probed with Python on this Mac (listdir lists, exists False; control True); .NET's behaviour at BASE is UNMEASURED (the item's own measure was at 504ca043, before the listing check). E8 states what the code reads (DERIVED).
- How a device answers either profile read (stated as UNMEASURED in E9). The hosted run's duration for this head.
- No build or test was run (none needed, FACT 6).

## Outside-the-fences disclosure
- **Writes:** the kit, its sidecar, this report; scratch under `fleet/state/s440/d2687a/` only.
- **Scratch git:** `clone.py <d>/clone draft` (the checkout's `core.sshCommand` in one process, value never printed); `switch -c proto-x292`, `restore`, `reset`, `add`, `worktree add --detach` of BASE, all in `<d>/clone`; no commit, no push.
- **Moved, not deleted:** `seat-tools/apply_x282.py` (my copy) to `<d>/moved/` after deriving `apply_x292.py`.
- **Hooks refused two commands:** an unquoted `======` separator (zsh), and a `git switch` whose scratch path the hook read through a variable; both re-run in an allowed form; neither touched a project. One census loop first printed a false 0 (a zsh unquoted variable did not split); its control fired, it was re-run with literal paths (24).
- **In the project:** git read verbs only in `<repo>` (`ls-remote`, `rev-parse`, `config --get-regexp`); read `BACKLOG.md` (4 items by `awk`, sha256), `CLAUDE.md` lines 7 and 82, `.tools/` listing and `heavy-slots`. No project write.
- `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`; `gh auth status` counted by grep, not printed. No Jira, mail, board, Artifact, `decision_queue.sh`, az, ssh beyond git, docker or dotnet. No key folder or `Source_Documents/` opened. An OS probe folder `<d>/probe152/` (mode restored to 0700).

LAST READ: Sun  6 Dec 2026 06:28:36 AEDT
