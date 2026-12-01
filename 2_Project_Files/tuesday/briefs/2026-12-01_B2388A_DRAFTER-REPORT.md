STARTABLE: YES
(at the stamp, on one condition: Tuesday answers Q-G1, Q-G2, Q-G5, Q-G6 and Q-P1, the new questions of Part G and the renamed test seams. Q-N1 is already answered by commission B2388.)

# B2388 lane A drafter report: kit X162 refreshed onto main 21764321 (OXPd N7b, gate B2386 F1/F2/F5/F6 first)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388A_SEAT-X162_oxpd2-n7b-on-main-21764321.md` (372 lines).
- Sidecar `.measured`: `stamp_check: 189 claims, 189 measured, 0 not measured`; `stamp_check.py <kit>` rc 0. 45 of the 189 lines say "prose name or design word"; the others name an instrument.
- Unfilled stamp slots: 9 (S1 to S8 and the last line), as the form has them.
- Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388A/`.
- Clocks: first `date` 18:09:12 AEDT, writing began 18:16:48, sidecar 18:22:46.

## BLUF
- **The old kit is superseded.** The old kit is B2383B (X162 on `7c4dede5`). X161 landed as `21764321` and touched two files that kit needs: `ServerHost.cs` (+11 -1) and `PanelFakes.cs` (+1).
- **Every BASE-dependent fact was re-derived at `21764321`.** Only these moved: the map lines (+10, now `:121` and `:122`) and the `PanelFakes` lines below `:426`. Every pointer that D-N and D-F cite is unchanged (`facts.out`, MISSING 0). The lock files are byte-equal to `7c4dede5`'s.
- **Part G comes first**, gate B2386's findings:
  - F1: D-G1 guards the stop in `HostRig`'s failed-start path. Cell HT01 has rows `throws` and `late`, both RED at BASE.
  - F2: D-G2 guards the dispose in `ServerHost.Build`'s refusal `catch`. Cell HT02 is RED at BASE. This is one product hunk inside `:101`-`:107`.
  - F5: D-G5 makes a wait line print `thread none (wait)`. Cell K06 is RED at BASE.
  - F6: D-G6 adds one guarded `ProcCensus.ListOrNull`, used by all four `/proc` listings. Cell K07 covers it, with a mutant as its control.
- **Counts (DERIVED):**
  - 34 new cases, recounted by program over the kit's tables: 5 + 6 + 23. That is Fact +6, Theory +8, InlineData +28.
  - 19 mutants and 23 owned paths.
  - PREDICTED: Server executable 219 → 253; red-first 229 with 10 failed; hosted 3801, rules 956, guards 38/39.

## Defects found in the old kit and fixed here
1. **words.py trap.** The old kit froze `Gate { get; set; }` and `BoundedAsync(_ => gate(), ..., "gate")`. `words.py` (a copy with the same sha256) counted **gate 3** over those forms (MEASURED: `d2388A/words/old_frozen.txt`), which is a Step-6 STOP. This kit renames them `Pause`/`PauseBroker`/`PauseStarter`/`"pause"` (0 hits). This is D-P1 / Q-P1. X161 hit the same class and renamed its own local (its STATUS DEVIATIONS 7).
2. **Lock-count wording.** The old claim was "`datasec.suite.adapters.oxpd1` on 0 lines". As an unquoted substring that reads 1 and 2, because it matches `.agents`. The exact quoted name reads 0 and 0 (control logging 2 and 2). The kit now says "count the quoted name".
3. **REFUSE "a branch `b2383/*` exists"** would now fire on X161's landed branch `b2383/x161-...` (still on origin at `bfeb92f1`, MEASURED). The kit moves to prefix `b2388` and names that branch as not prior work.
4. **The mutants' "nothing outside" rule.** `mHostKeepsNotWired` will also redden landed P13/P20, and `mPagesNoTidy` may redden P26. The kit now requires the suite's `cells` list to name those landed labels, each with a reason, before the run.
5. **Seam name.** The old `extra` becomes `also`, matching the landed `HostRig.StartAsync` (`:86`) and `CompositionRig.Also`.

## Every BASE-dependent fact (re-measure at the stamp)
- **BASE:** main `21764321695af27d50539d0b32dceed20dce7e28`, tree `43866d18...`, parent `7c4dede5`. 948 blobs, 39 owned (`<d>/owned_blobs_21764321.txt`).
- **Origin at 18:09:19:** 0 open PRs; `heads/b2388` 0; `heads/b2383` 1 (x161); `heads/b2` 67; private and push both true.
- **BASE hosted** (RELAYED from Tuesday's `main_21764321/hosted3.out`, re-read): 3767 ×2 each leg, skipped 4/21, guards 34/35, rules 948, floor 121, 28 OK / 0 DIFF, PASS. Linux log: CELL-WATCH 0 (control: `Running tests from` 30).
- **Server executable 219:** RELAYED from X161 STATUS. X161's head `bfeb92f1` has tree `43866d18`, the same as BASE (MEASURED by GET).
- **Census:** 15 files, Fact 69, Theory 34, InlineData 150 (indented; column-1 0). Label prefixes A B H HC K P S W. No HT label.
- **Pointers the code moves (`facts.out`):**
  - `ServerHost.cs`: 79, 80, 92, 94, 99, 101-107 (105 dispose), 121, 122.
  - `HostRig.cs`: 86, 88, 138-160 (158 stop), 260/264.
  - `CellWatch.cs`: 92-108, 104, 111-140, 121, 249-272, 258, 332-342, 345-367, 353, 436-448, 439.
  - `PanelRoutes.cs`: 317-320, 323, 333, 355, 392, 483, 506-516.
  - `ScanRoutes.cs`: 48, 57, 65, 308, 333, 352, 379.
  - `PanelFakes.cs`: 410, 426, 447, 464-465.
  - `HostCellTests.cs:258`; `PanelCellTests.cs` 419, 628, 664, 676; README 7-10, 219, 224.
- **heavy.py, read at source:**
  - Refusals: `:56`, `:60`, exit 96 (`:302`, `:394`), 97 (`:314`, `:355`, `:376`), 98 (`:327`, `:337`, `:370`).
  - `:405` pops CI and `:406` applies the K=V words, so `CI=true` must be a K=V word.
  - `:409` sets `cwd` = the 4th argument.
  - mutants_c3 `:121` builds the project relative to its clone argument (`:126` exe joined); run_step `:42` `cwd=repo`.
  - The kit's working-directory form: absolute single-quoted `'<clone>'` everywhere, plus a Step-1 proof `heavy.py ... '<clone>' -- /bin/pwd -P`. `/usr/bin/pwd` does not exist here (MEASURED).

## Frozen sentences and their sources
- Plan B2356 `:16`, `:79`, `:93` and kit X152 r1 `:357`, by `grep -n`.
- Gate B2386 F1/F2/F5/F6 (quoted from VERDICT.md) and B2382 F1-F3 (RELAYED via the old kit).
- Commission B2388 lane A (quoted).
- FOR RECORDS: `words.py` clean (`d2388A/words/for_records.txt`). The text carries no person, card or seat name. Its "start stall NOT fixed" matches gate B2386 F3.

## Ran / NOT run
- **RAN:**
  - `gh api -X GET`: commits, pulls, matching-refs, repo flags, compare, tarball, recursive tree, and commit `bfeb92f1`.
  - `git diff --no-index` of the moved files.
  - `facts.py`, `fill_sidecar.py`, `stamp_check.py --init` and its check.
  - `shasum` of the six tools: equal to the X152/X160/X161 values.
  - The `words.py` copy over two scratch files, FOR RECORDS, and `--control` (13 of 13).
  - `tmux list-panes -a`: 3 panes on this server, 0 holding OXPd/X16x/R370.
  - `od -c heavy-slots`: `2\n`.
- **NEVER RUN:**
  - Any build, test, mutant, red-first or green prediction.
  - `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `run_step.py`, the cwd proof, and the Step-6 checks.
  - Every device answer.
  - The two .NET behaviours HT01/HT02 rest on (UNMEASURED): a factory log provider is built with the host (HC01 relies on the same), and host disposal rethrows a service's dispose exception. The red-first column is their test, and a green row there is a STOP.
- No lock, commit or push. No device, tenant, Azure, Jira or mail.

## Landed cells pinning the change (census over ALL of tests/)
- **Change:** H12 (`:258`), P13 (`:419`), P20 (`:628`), P22 (`:664`/`:676`).
- **Stay, by reading:**
  - H17 and H18 (`:428`; the failed start's TimeoutException is kept).
  - HC01 `starttimeout`/`storerefusal` (`:188`, `:176`).
  - W02-W05 and W11.
  - K01, K02 and K05 (sync lines untouched, `:143`/`:151`).
  - HC03 (`Read()` unchanged where /proc reads).
  - P04, P11, P17, P23 (`:689`/`:690`), P24-P30, A03.
- **Pin greps:** `| thread` 3 hits, `ProcCensus.` 11, `did not end within` 13 (6 in Server.Tests), `ServerHost.Build` 5, `NotWiredPanelScanStarter` 4. Lines are in `facts.out`.

## Chain inputs (each from an earlier step or at BASE)
| Step | Inputs | Source |
|---|---|---|
| 0 | kit, stamp | Tuesday |
| 1 | `<src>` tools, origin BASE, `owned_blobs_21764321.txt`, BASE hosted run | drafter scratch / GitHub |
| 2 | clone at BASE | Step 1 |
| 3 red-first | new test files only | written at Step 3 on the Step-1 clone |
| 3 code, lock restore | csproj lines | Step 3 |
| 4 | green tree; rows file (written before green) | Step 3 |
| 5 | green tree; BASE publish (a detached worktree, as X161) | Steps 3-4 |
| 6 | staged diff, commit message | Step 5 |
| 7 | commit | Step 6 |

## Partition
This lane owns `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**` alone. Lane B (a OneDrive panel test project plus two Agents doc lines), lane C (records) and lane D (plans and kits) touch none of those, according to the commission's own text. Tuesday checks lane D's kits at their stamp (S3).

## Q-questions (defaults in the kit)
- Q-G1 / Q-G2: rethrow the original exception rather than an aggregate. An aggregate would break the H18/HC01/W-cell assertions.
- Q-G5: the text `none (wait)`.
- Q-G6: guard all four listings, including `Threads()`.
- Q-P1: the renames.
- Q-F2, Q-N2, Q-N3, Q-N4 as before. Q9: names `b2388`, READY at Step 0 + 450.

## Outside-the-fences disclosure
- I wrote only the kit, its sidecar, this report, and scratch files under `d2388A/`.
- I read `<project>/.tools/b2383-x161/gate/` (its rows file, for the mutants form) and X161's STATUS, both read-only.
- I copied `words.py` into scratch to run it. I did not read `3_Access_Keys/` or `4_Credentials/` contents (only `GH_CONFIG_DIR` was used by `gh`). No `cd`, no deletions.
- A background `grep -rl ADDENDUM` over briefs was started early and left running. It was read-only and its output was not used.
