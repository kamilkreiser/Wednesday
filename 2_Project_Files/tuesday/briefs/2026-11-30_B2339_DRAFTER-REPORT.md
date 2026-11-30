STARTABLE: YES

# B2339 drafter report: kit SEAT-X143 (OXPd S4 resume after X142) and the corrected tool dep2339.py

Drafter: read-only, Opus, for Tuesday s349. Clocks by `date`: first 17:15:20, last 17:34:04 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s349/d2339/` (`seat-tools/dep2339.py`; `ev/` every print; `edits/` the drafter's scripts; `mutants/`; `harness/`; `_quarantine_2026-11-30/` two superseded drafts of my own). Kit `2026-11-30_B2339_SEAT-X143_oxpd2-s4-resume.md` (130 lines, sha256 `ea381739...50bc`), sidecar `.measured` (stamp_check rc 0: 95 claims, 95 measured). Ten slots left as four underscores (S1 to S9 and the last line).

## BLUF
1. **The tool is fixed, both faults, each red-proved.** `dep2339.py` sha256 `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40`. Selftest `SELFTEST: 116 of 116 PASS` (three runs). Thirty mutants, each makes the selftest FAIL (`MUTANTS: 30 made of 30, 30 made the selftest FAIL`).
2. **F1:** `run` keeps refusing `-id` labels. The VM read is `run agent <lane> vm-ident vm-id`. `principals` reads `vm-ident` and checks that the saved `.cmd` of both logs is the right entry's. The selftest makes both logs through `run`, with no hand-written log. Reverting the fix (mutant f1a, `principals` reads `vm-id`) or setting the label back to `vm-id` (f1b) makes the case FAIL.
3. **F2 is narrow.** A difference is exempt only when the path ends `.etag`, the leaf change type and `after` are the same, and only `before` differs. The row's change type and leaf paths must also be the same. Over X142's REAL answers (scrubbed; `REALPOST: 11 of 11 as required`):
   - dep2337 rc 1, which reproduces X142's FAIL;
   - dep2339 rc 0, `POST: PASS (same 22, etag re-issued 1, ...)`;
   - each plant rc 1: a non-etag leaf, an etag with another change type, an etag with another `after`, a VM leaf;
   - the unplanted control rc 0.
4. **The resume kit has no deploy.** `deploy-stage` and `deploy-open` are refused entries (exit 3, nothing sent). Step 1 re-reads the namespace and rule set, and `state` must PASS (proved on X142's real `ns-after`/`nrs-after`; control `ns-before`/`nrs-before` gives `STATE: FAIL 2`). Then B2337's Steps 5 to 8 follow.

## FACTS RE-MEASURED (instrument; control)
- Origin (gh GET 17:27). `main` = `ee89ecfd3f93c1fcfafb577021ecc38691582871`, one parent `0fd92a55`. That is PR 95: `.github/workflows/ci.yml` and `build/tests/test_pipeline_controls.py`, 0 paths under `deploy/` or `packaging/`. Open PRs 0; private true. **Main has moved since B2337's stamp (0fd92a55).** Stamp S2 must name the new main; the kit's REFUSE line takes that into account.
- X142's lane (READ ONLY, `shasum`): all 13 import sources are present and their pins are recorded in `IMPORTS`. There is no `vm-id.*`, `principals.json` or `logs/vm-id.rc`. The last STATUS line starts `STOPPED:`. The ledger holds 1 row, `deploy-stage` A$27.74. `realimport.py` ran the import's own checks over the real lane with its write off and printed `IMPORT: OK 13 files ... 12 by pin, 1 by structure`; the scratch lane held 0 files before and after.
- Zone group structure (`ev/zg_probe.txt`). Base has 24 rows and post 25 (the rule set is new, NoChange). The one differing row is the zone group: 6 leaves each, and only `properties.privateDnsZoneConfigs.0.etag` (`Delete` in both) differs, by its `before`.
- Function bodies hashed (sed range + shasum) are identical to dep2337: `run_with_tty_secret`, `do_login`, `identity_ok`, `flatten`, `sig`, `rows_of`; `judge` is identical by `cmp`. `gate_check` differs only in its OPEN text. Full diff: `ev/dep2337-to-dep2339.diff`.
- Panes (17:27:36). `tmux list-panes` through `grep -i -E 'oxpd|tuesday'` printed only `%0 tuesday` (the control): no OXPd pane. `pgrep -fl Caskroom/azure-cli` rc 1. `.tools` has 0 names matching `x143|b2339` (control `x142|b2337` gives 1).
- Prior-work greps: `azbridge-config`, `B2339`, `X143` each 0 in history.md and CLARIFICATIONS.md; control `OXPd` 117 and 287.
- Model: `models_latest.json` line 17 is `claude-opus-5-5`. Routing rows C3:93, C6:96, G1:108.
- Leak checks: the address occurs 0 times in realpost.txt, realimport.txt (which carries only the tool's masked form), the kit and the sidecar. Name scan of the kit (underscore-aware): 0 hits; control `x_by_kam_x` gives 1. Card ids in the kit: 0.

## D-DECISIONS
D1 resume with no deploy. D2 import X142's 13 pinned files rather than rebuild them. D3 owner mode for R8 and R9. D4 R8 Listener only. D5 the secret on its pin, then R9, then one restart (plus restart-2 only after a 403). D6 gate (now also requires X142 ended). D7 no Part B. D8 F1. D9 F2. D10 the m2 judge ported byte-identical but not called.

## Q-QUESTIONS FOR TUESDAY (defaults)
- **Q1:** owner mode, as B2337's S4 Q1 a. STOP if the sign-in is invalid.
- **Q2:** S9 HELD.
- **Q3:** the lab half is a later kit.
- **Q4:** import, not rebuild. The postjudge base is X142's pre-deploy `wi-base`.
- **Q5:** G1 on Opus, with the kit's G1 BRIEF (it folds in X142's deviations 1 and 2).
- **Q6:** names X143 / b2339, READY at Step 0 + 120 min.

## CHAIN INPUTS
The table is in the kit. Every input exists or comes from an earlier step. The owner sign-in is the one UNMEASURED input.

## UNMEASURED / NEVER RUN
- Every Azure entry, the real login and the owner sign-in.
- The real `az vm identity show` answer shape: DERIVED to carry `principalId`; `principals` refuses otherwise.
- Whether a fresh post what-if still shows the etag (0 or 1 `ETAG-REISSUED` is admitted).
- Boot and azbridge behaviour on the VM.

## OUTSIDE-THE-FENCES DISCLOSURE
- No az of any kind, no Azure call, no login, docker or download. `gh` was GET only.
- **Fence-adjacent:** my in-process scripts (`zg_probe.py`, `realpost.py`, `realimport.py`) read X142's `egress.json` and saved answers, which hold the lab address. Each script overwrote the address by structure before any judge or print. I never printed the address or wrote it to a file (leak checks 0).
- I printed sha256 values of X142's lane files in my own tool output, including `egress.json`'s. That hash is reversible by brute force, so I put it nowhere: `egress.json` is checked by structure.
- I wrote nothing in the project folder or X142's lane.
- One `rm` of two of my own scratch drafts was refused by the hook. I quarantined those files instead.
- One `cp` copied `clone.py` into `edits/` as a reference; it is not used.
