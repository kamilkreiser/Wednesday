STARTABLE: YES (two kits, A docs X220 and B guard X221, path-disjoint from each other and from every live OXPd lane; stamp_check 131/131 and 120/120; one open measurement: the whole-suite unittest on kit B's final prototype is stalled by a machine-level `git init` hang, the three judging modules are green and the whole suite was green before a wording-only rename)

# B2534 drafter report (read-only drafter, Opus), 2026-12-03 11:21:33 to 12:05 AEDT

## BLUF
- **Two kits, not one.** F (docs) and N (guard) are path-disjoint, but they need different gate tiers (F: G2 code-only; N: G1 on a security surface) and different heavy work (A builds and runs panel executables; B runs no .NET at all). Together they would be one M-size lane under two gate tiers.
  - **Kit A**: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2534A_SEAT-X220_oxpd2-panel-docs-round2.md` (+ `.measured`). Paths: `src/Datasec.Suite.Panel/README.md`, `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`, `src/Datasec.Suite.Panel/Apps/OneDrive/BrowsePage.cs`. Size S. Five frozen edits: F1 to F4 and the Info F5.
  - **Kit B**: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2534B_SEAT-X221_oxpd2-release-binding-round3.md` (+ `.measured`). Paths: `build/tests/test_oxpd1_edition.py`, `build/tests/test_release_followups.py`, `.github/workflows/ci.yml` (FLOOR line only). Size M. Three cells (K14 to K16), 11 mutants, FLOOR 146 -> 149, `REVIEWED_WORKFLOW` unchanged.
- **Seat numbers: X220 and X221, not X219.** At commission time X218 was the newest. At drafting, `ls tuesday/briefs | grep -o -i 'SEAT-X[0-9]*' | sort -t X -k2 -n -u | tail -3` printed `SEAT-X217`, `SEAT-X218` and `SEAT-X219`. X219 is taken by kit B2535B1, written by a sibling drafter during this commission (`2026-12-03_B2535B1_SEAT-X219_oxpd2-library-owed-268-271-277.md`). That drafter's scratch also prepares `.tools/b2535b-x219`. So X220 and X221 are the next unused numbers.
- **The rule that binds N1 to N4 is followed.** Every change narrows the binding; no recogniser is widened. Every unknown shape fails closed:
  - N2: a guard step is read only in its plain shape (name and one run line).
  - N1, N4: a Dockerfile is unread on a continued line, a `RUN --mount`, or a keyword outside a closed list.
  - N3, N4: every step that names docker, podman or buildah is packaging, and it is read only as one plain `docker build -f X -t T .` line (or the three verb forms that were already landed).
  - The two places where a judgement on safe shapes remains are put as Questions with defaults: kit B's Q-B2 (the keyword list) and Q-B3/Q-B4 (no `docker push` exemption, no `./` context).

## Facts re-measured with instruments (scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s370/d2534/`)
- **origin main and pull requests.**
  - `gh api -X GET .../git/ref/heads/main` read `d4b212aa78225eded6ff12fcd648bd47ba214a58` at 11:21:51. That is PR 149 (X212), merged 2026-12-02T23:30:27Z.
  - Open pull requests: 0.
  - The tarball has 1027 files, with 0 key or certificate paths.
- **GitHub reads failed after that.** Every later GET answered HTTP 404: check-runs twice, `matching-refs/heads/b2534`, and a re-read of `main` and `pulls` at about 12:00. So:
  - BASE's hosted numbers are NOT measured by me. Each kit leaves them to Stamp S2.
  - The PREDICTED total of 4401 and rules count of 1027 are RELAYED: gate B2525's hosted run of the PR 149 head tree, and the tarball's file count.
  - **Tuesday should check that the OXPd `GH_CONFIG_DIR` token still reads before stamping.**
- **Kit A (docs).**
  - `apply_b2523c.py check`: BASE printed `CHECK: 5 at base, 0 applied, 0 other`; the prototype printed `CHECK: 0 at base, 5 applied, 0 other`. A second `apply` printed `REFUSED: 0 of 5 edits at base` (rc 2).
  - Census: `base` mode rc 0. `head` mode is rc 0 on the prototype and rc 1 on BASE (the red proof). The F5 plant control fired (`elsewhere 1`, rc 1). The `elsewhere` count was 0 over all 1027 files.
  - `diff -rq` lists 3 files. Line counts: README 86 -> 88, SharePoint README 74 -> 74, BrowsePage.cs 234 -> 234.
  - `words.py` clean; the id scan found 0.
  - Each D2 fact has a `file:line` printed by `grep -n`. F5 rests on 8 `method="post"` forms and 8 `name="key"` inputs, in the same 6 files, with equal counts in each file.
- **Kit B (guard).**
  - The three BASE files hash to kit X210's PREDICTED head values, so PR 147 landed them unchanged.
  - Red first (followups module only): `Ran 16`, `FAILED (failures=28)`, plus the floor cell in `test_pipeline_controls.py`. That is the 28 expected rows exactly; every control row is green at BASE.
  - After `apply_edition`: only the floor cell is red. After `apply_ci`: all three modules OK (16, 12 and 7 tests). It printed `FLOORS [149] PLANTED 149` and `REVIEWED_WORKFLOW ... unchanged True`.
  - Mutants: `MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`. `mutants_c3.py --list` printed `LIST: 11 mutants, 1 suites, 11 cells`.
  - On the real `ci.yml` at the prototype: `packaged_folders` of the image step is `['out/linux']`; `packaging_without_guard` is `[]`; `uploads_without_release_guard` is `[]`; both linux guards are still read.
  - `repo_rules.py` in a scratch git: `RULES: clean (1027 files)` at BASE and on the pre-rename prototype.
- **Live OXPd panes** (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, at 11:22 and again at 12:05): X211, X214, X215, X216, X217 (5). No newer pane.
- **Partition.** Each live kit's OWNED rows and path prefixes were read by `grep -o -E` and intersected with both kits' paths: 0 for X211, X214, X215, X216 and X217, and 0 for the not-yet-live X219 (B2535B1). Every live kit's property forbids `build/**` and `.github/**`, and X216 forbids the module `README.md`.

## D-decisions
- **D1: two kits.** The reasons are in the BLUF.
- **D2: Gate B2525's findings, item by item.**
  - Taken: F1, F2, F3, F4, and F5 (Info, now measured).
  - F6: the gate found it TRUE and asked for no action.
  - F7: `PanelRoutes.cs:22` is in live X211's OWNED list (`S/Panel/PanelRoutes.cs | M`). That is a collision, so it is split out to a round after X211 lands.
  - F8: it is only incomplete after X211 lands, so it goes to the same later round.
  - F9: style only; no rule covers it.
- **D3: F4 and F5 are worded generically, without closed lists.** Live X216 adds `UniversalPrintStrings.cs` and two POST forms with the form key (its kit, lines 51, 53, 55 and 147). A closed list would go false when X216 lands.
- **D4: N1 to N4 in kit B.** N2 also closes kit X210's named limit on a guard step's `if:`, `continue-on-error:` and `working-directory:` keys; that docstring sentence is replaced. `DOCKERFILE_OPTION` and `raw_run_text` lost their only reader, so they are removed.
- **D5: gate tiers and models.**
  - Kit A: ONE G2 gate, code-only (`model-routing.md:109`, row G2 "docs"). The commission allows "none"; that is Q-A4.
  - Kit B: ONE G1 gate (`:108`, security surface).
  - Both kits run on Opus: OXPd `CLAUDE.md:7` names Opus for every agent, overriding row C2 (`:92`). Kit B also cites row C3 (`:93`).
  - Model id `claude-opus-5-5` (`models_latest.json:17`).
- **D6: kit B runs no local .NET job at all**, because no .NET file changes. Its HEAVY section says so.

## Q-questions for Tuesday (each with a default; also listed in the kits)
- **Kit A:**
  - Q-A1: take F5. Default: yes.
  - Q-A2: generic wording. Default: yes.
  - Q-A3: build and panel executables only. Default: yes.
  - Q-A4: one G2 code-only gate. Default: yes; the alternative is no gate.
  - Q-A5: names. Default: X220.
- **Kit B:**
  - Q-B1: fail closed by shape, not by parsing. Default: yes.
  - Q-B2: the 12-keyword `DOCKERFILE_READ` list. Default: yes. This is the one list of safe things, judged by GENERAL KNOWLEDGE of the Dockerfile reference.
  - Q-B3: no `docker push` exemption, so a future push or save step is a packaging finding. Default: yes.
  - Q-B4: `./` as a context is a finding. Default: yes.
  - Q-B5: no local .NET run. Default: yes.
  - Q-B6: G1 on Opus. Default: yes.
  - Q-B7: names. Default: X221.
- **Report-only Q-R1:** do you want kit B to wait for its whole-suite run on the final prototype before the stamp (see UNMEASURED)? Default: no. The seat's Step 4 and Step 5 run the whole suite in its own clone, and its RED FIRST predicts `FAILED (failures=29)`.

## Chain inputs (each produced by an earlier step or present at BASE)
- **Kit A.**
  - Step 1: `<src>`, `heavy.py` (S8), the origin, S2.
  - Step 2: the clone at BASE and the json.
  - Step 3: the clone, `apply`, the json, `frozen/` and `census_head`.
  - Step 5: Step 3's tree.
  - Step 6: Step 5's tree.
  - Step 7: the staged tree, `frozen/`, `words.py`, and the message file (written before 7).
  - Step 8: the commit, `origin/main`, `hosted3.py`, S2.
- **Kit B.**
  - Step 1: `<src>`, the origin, S2.
  - Step 2: the clone.
  - Step 4: the clone and the three programs (Step 1's `<lane>/gate`).
  - Step 5: the green tree, `mutants_x221.json` (Step 1), and `<lane>/keep` (made in Step 5).
  - Step 6: Step 5's tree.
  - Step 7: the staged tree, `words.py`, and the message file.
  - Step 8: the commit, `origin/main`, `hosted3.py`.
- No step needs a later step's file.

## UNMEASURED
- **BASE's hosted job numbers and `matching-refs/heads/b2534*`.** These were HTTP 404 to my GETs; Stamp S2 reads them.
- **`dotnet --version`.** The call stalled for several minutes, then printed `10.0.404` (`<project>/.tools/dotnet/dotnet --version`, finished after both kits were written). The kits still say RELAYED from kit X212; the value agrees.
- **Kit B's whole `unittest discover` on the FINAL prototype.**
  - Started at about 11:52; `<d>/green-full.out` was still empty at 12:05.
  - The cause is a `test_repo_rules.py` cell's `git init` in a temp folder. It sleeps for minutes (pid `64687`, `/Library/Developer/CommandLineTools/usr/bin/git -C /var/folders/.../repo init -q`). It hung the same way earlier (pid `53368`, 7 minutes).
  - A sibling folder `fleet/state/s370/d2536/` holds `sample_git.txt` and `securityd_starts.txt`, so another lane seems to be investigating this machine-level stall.
  - The whole suite DID run green once: `Ran 149 tests`, `OK`, on the pre-rename prototype (`<d>/_quarantine/round1/green.out`).
  - The final prototype differs from it only by the wording `instruction` -> `keyword` (in labels, docstrings and one method name). All three judging modules are green on the final prototype.
- **The whole-suite run ended at 12:43** (after this report's first draft), so it is now measured:
  - The run took 3175 s. The usual time is about 11 s.
  - It printed `Ran 149 tests` and `FAILED (errors=4)`.
  - All four errors are `test_boot_azbridge.AzbridgeStepOfTheBoot` cells. Each is a `subprocess.TimeoutExpired` from `bash .../packaging/linux/boot.sh` timing out after 120 seconds.
  - Kit B does not touch `test_boot_azbridge.py` or `boot.sh`: both are byte-equal to BASE in the prototype.
  - So these are the same machine stall, not this lane. Every cell kit B owns or reads passed in this run.
  - Log: `<d>/green-full.out`.
  - The seat's own whole run in its clone is the check. If the stall persists there, the seat stops on those four cells: STOP rather than RECORD, per the kit.
- **`repo_rules.py` on the final kit B prototype**, in the same call: `RULES: clean (1027 files)`.
- **`repo_rules.py` on kit A's prototype.** Not run: it is text-only and adds no file, so the count is S2 + 0.
- **Docker, YAML and GitHub semantics** (the `buildx b` alias, `bake`, `--build-context`, `RUN --mount`, `ONBUILD`, `# escape=`, YAML plain-scalar folding) are GENERAL KNOWLEDGE or RELAYED from gate B2519. The cells prove the code, not the tools.
- **`CLARIFICATIONS.md`.** Not read by me; each kit's Step 0 reads its last six entries.

## Outside-the-fences disclosure
- **Writes.**
  - The two kits, their two sidecars, and this report, in `tuesday/briefs/`.
  - Everything else is under `fleet/state/s370/d2534/`: base tarball, prototypes, seat tools, outputs and scratch gits (made by `git init` inside my scratch only).
  - Two `.measured.auto` helper files were briefly written beside the sidecars in `tuesday/briefs/`, then moved (not deleted) into `d2534/`.
  - Superseded prototypes were moved to `d2534/_quarantine/`.
- **Hook refusals.** One `rm -rf` of my own scratch prototype was refused by the no-rm hook before it ran; nothing was deleted. One scratch `git init` was refused because a variable path hid its target; I re-ran it with literal scratch paths.
- **Process stopped.** I stopped (TaskStop) my own background unittest that hung on `git init`. Its child processes exited.
- **Fences kept.** No write in any project, and no git write verb in a project repo. GitHub use was GETs only, under OXPd's `GH_CONFIG_DIR`. No Jira, device, Azure, browser, board or mail.
- **Reads outside the commission's named sources** (all read-only):
  - the kits of the live lanes X211 and X214 to X217;
  - the sibling kit B2535B1 and the B2535 commission (for seat numbers and partition only);
  - kit X210's drafter scratch `fleet/state/s367/d2513/`;
  - kit X212's seat tools `fleet/state/s367/d2523C/seat-tools/`.
