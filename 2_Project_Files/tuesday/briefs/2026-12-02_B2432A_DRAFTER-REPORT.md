STARTABLE: YES

# B2432A drafter report: seat X183, OXPd lane OL1 (the release artefact), kit `2026-12-02_B2432A_SEAT-X183_oxpd2-oxpd1-edition-release-check.md`

Read-only drafter (Opus) for Tuesday s359, commission B2432 lane A. Clocks by `date`: first `Wed  2 Dec 2026 09:33:47 AEDT`, last before this report `09:46:12 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2432a/` (`clone/` at fdba40d7, `tree_fdba.txt`, `pr122.files`, `pr123.files`, `disjoint.py`, `disjoint_out.txt`, `oxpd2-73.txt`, `oxpd2-24.txt`, `oxpd2-25.txt`, `jq.py` (a `cp -n` of the sweep's), `meas.out`, `fill.py`, `stamp_check.out`).

## BLUF
- **STARTABLE: YES, for everything up to and not including the release-mode publish.** That step is a STOP by design (kit THE WORK step 9; the card `datasec-oxpd-dev-ca-fingerprint-1202` (owed 2) is OPEN): release mode exits 2 on 0 fingerprints (`build/release_guard.py:291`), so the kit writes no `--release` line, no packaging or upload step and no deny-list value.
- **What the seat builds (one commit, 9 paths, 2 A / 7 M):** an MSBuild switch `-p:SuiteEdition=oxpd1` (conditional adapter reference, `Oxpd2/**` out of the compile, `#if !SUITE_EDITION_OXPD1` in `ServerHost.cs`, its own lock file `packages.oxpd1.lock.json`); guard rule **G4** behind `--edition oxpd1` (adapter file by name, adapter name in content, `/oxpd2/` text; red first); CI publishes and guards the edition at the END of the linux and windows jobs; owed 129 fixed; R2 reads every `packages*.lock.json`; an upload-needs-release-guard pipeline cell (OXPD2-24's open rule, green today); the Server README editions section and owed 224's sentence. 12 new Python cells (FLOOR 121 to 133), 0 new .NET cells, 8 mutants, ONE G1 gate, Opus.
- **Re-measured and dropped (each a Q with its default):** OXPD2-25 (both shapes refused at BASE, `repo_rules.py:111`, `:113`; records only), owed 27, owed 84 part (2) (needs a file in `tests/Datasec.Suite.Server.Tests/` = X182's folder: not taken, so no STOP is raised), owed 11 and 23's remainder.

## FACTS RE-MEASURED (instrument; control)
- main `fdba40d7811ac911dcfb7a8e3bc0e65a2b1a5896`, 1 parent, PR 121; open PRs 122 (4 Graph files) and 123 (5 Agents files) (`gh api -X GET`, 09:34). Push run 46732453576: linux attempt 3 green (attempts 1, 2 red), others attempt 1 (GET of each attempt's jobs). Linux attempt 3 took 5 min 7 s, publish 15 s, against a 15-minute bound.
- OXPD2-73 Backlog, "Depends on: none. Waits on: none." (Jira GET). OXPD2-24 Backlog; OXPD2-25 Backlog with a 2026-11-23 comment reading its two shapes closed by PR 19.
- Owed 2, 14, 27, 129, 224 open `[ ]` (`grep -c -E` over BACKLOG.md: 5 of 5). Deny-list: 0 fingerprints (a program; 6 comment lines).
- The switch's tokens (`SuiteEdition`, `SUITE_EDITION_OXPD1`, `NuGetLockFilePath`, `--edition`, `GUARD: G4`, ...) each 0 in the tree; `#if ` 0 (control `G3  A file the guard` 1).
- Server OXPd 2 lines are only in the csproj, the lock (`:31`), `ServerHost.cs` and `Oxpd2/*.cs`; `ServerHost.cs:58`, `:59` are OXPd 2 types without the text `oxpd2` (the kit guards them).
- Server lock `net10.0` 19 entries, one `datasec.suite.adapters.oxpd2` (`Project`); the adapter holds 0 packages: the edition lock is PREDICTED as the default minus one key.
- build/tests census 4+7+43+54+13 = 121 = `FLOOR=121`. `test_pipeline_controls.py:149` reads `ci.yml:81`'s line byte for byte: the kit forbids changing it. Any `ci.yml` edit must set `REVIEWED_WORKFLOW` (`:29`).
- `hosted3.py` checks `GUARD: clean (%d files)` once per leg (`:73`, `:74`): it cannot see the edition's guard line, so Step 8 reads that line from the saved logs.
- `actions/setup-dotnet`: pin = `v6.0.0`; `v6.1.0` = `0f4a354d...`, released 2026-11-03 (GET).
- Toolchain `<project>/.tools/dotnet/dotnet --version` 10.0.404; `heavy-slots` `2\n`; `matching-refs/heads/b2432` 0 (control `heads/b2` 85); repo private true, push true; `ls briefs | grep -c -i X183` 0 at commissioning, `.tools` 0 (control x181 1).
- **Partition** (`disjoint.py` over the 974-path tree + the two PR file lists): OL1 18 paths at BASE + 2 new; X178 32, X181 20, X182 25, PR122 4, PR123 5; every overlap with OL1 0; total 0. Controls fired (planted Server.Tests file is X182's, not OL1's; planted shared path counts 1).

## D-decisions (all Tuesday's as coordinator; none the product owner's)
D1 switch in the csproj; D2 `#if` blocks in `ServerHost.cs` and the generated lock; D3 G4 behind `--edition oxpd1`; D4 owed 129 fix; D5 four CI steps + FLOOR + `REVIEWED_WORKFLOW`; D6 R2 lock-file names; D7 upload rule cell; D8 README.

## Q-questions for Tuesday (each with a default)
- **Q-A0:** no release-mode step in this lane (default). The card stays the blocker for the release lane only.
- **Q-A1:** a compile-time switch with its own lock file (default). The alternatives are a second host project, or a run-time flag (which fails Done-when).
- **Q-A2 owed 129 (the fix-or-Limits choice, owed by the commission):** FIX (default). Cost: about 4 lines, cell E11 and mutant `mNoEscapedTab`. Limits alternative cost: the form stays unseen at exactly the moment the list first holds a fingerprint.
- **Q-A3 owed 27:** out (default). The pin bump would add a second variable to the same hosted run.
- **Q-A4 owed 84 (2):** out (default). It needs X182's folder.
- **Q-A5 owed 11/23:** out (default).
- **Q-A6:** E10 upload rule in (default).
- **Q-A7 OXPD2-25:** records only (default).
- **Q-A8:** both legs (default).
- **Q-A9:** container image unchanged (default).
- **Q5:** Opus, G1 (`model-routing.md:93` C3, `:108` G1).
- **Q6:** the names.

## UNMEASURED / NEVER RUN
- No build, compile, publish, test, unittest or mutant was run. Not run in particular: the MSBuild conditional `DefineConstants`/`NuGetLockFilePath`, the locked restore of the edition, and whether `dotnet publish -p:SuiteEdition=oxpd1` after the default publish in the same workspace is clean.
- The publish contents: which files hold `/oxpd2/` or the adapter name is unmeasured, so the edition guard counts 38 / 39 are PREDICTED. Step 1 measures them and the kit lets its arithmetic govern.
- Whether `dotnet publish` prints a second `0 Warning(s)` line on the hosted legs. Today the count is 1 with one publish per leg, so it is PREDICTED unchanged. A count that is not 1 is a STOP.
- `mutants_c3.py --list` → `LIST: 8 mutants, 3 suites, 16 cells` is DERIVED from its `:97`.
- Whether the edition host RUNS: no cell starts it (named OUTSIDE THE FRAME vi).
- Kit claims: `stamp_check.py` 126 of 126 measured, rc 0. The STOP-severity CHECKS 1 to 8 are NEVER RUN on a real output; the kit says so.

## CHAIN INPUTS (every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S8 | stamp |
| 1 | six tools at `s358/d2422A/seat-tools` (sha256 printed in kit); origin; S2 | drafter's scratch; GitHub; stamp |
| 2 | BASE files | Step 1 |
| 3 | D1; restored BASE | kit; Step 1 |
| 4 | edition lock; cells; decisions | Step 3; kit |
| 5 | compiled tree; `mutants_x183.json` | Step 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; `words.py`; message file | Steps 6, 1 |
| 8 | commit; origin/main; `hosted3.py`; Step 1 guard arithmetic | Steps 7, 1 |

## OUTSIDE-THE-FENCES DISCLOSURE
- **Reads only:** `gh api -X GET` under OXPd's `GH_CONFIG_DIR`, including one GET of the public `actions/setup-dotnet` tags and latest release. Three Jira issue GETs by the sweep's `jq.py` copy (the project `.env` read in-process, no token printed). `BACKLOG.md` by `grep`/`sed`.
- **The scratch clone** was made with `git clone` from the s358 drafter's LOCAL clone (`fleet/state/s358/d2422A/clone`), not from the origin. Its HEAD was verified equal to the origin's main by GET.
- No recursive search under a project folder. No read of `3_Access_Keys/`, `4_Credentials/` (beyond `.gh-config` and `.env` in-process), `Source_Documents/` or any key folder. No `decision_queue.sh` call: the card id comes from the commission.
- **Files written:** the kit, its `.measured` sidecar and this report. The sidecar was written by `stamp_check.py --init`, then filled by `<d>/fill.py` via `os.replace`. Everything else went to scratch.
- No lock, slot, build, push, mail or tracker write.
