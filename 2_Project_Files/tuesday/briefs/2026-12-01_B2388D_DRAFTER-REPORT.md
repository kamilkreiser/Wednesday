STARTABLE: YES

# B2388 lane D drafter report: the next OXPd app lanes (plan) and kits X164, X165

Drafter: read-only, Opus, for Tuesday s354. Clocks by `date`: first read `Tue  1 Dec 2026 18:06:54 AEDT`; last check `18:24:13 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2388D/`.

**Outputs:**
- Plan `tuesday/briefs/2026-12-01_B2388D_OXPD-NEXT-APP-LANES.md`.
- Kit `tuesday/briefs/2026-12-01_B2388D1_SEAT-X164_oxpd2-onboarding-binding.md` (216 lines, sha256 `a05e3834...` at 18:24) + `.measured` (74 claims, all measured; `stamp_check.py` exit 0).
- Kit `tuesday/briefs/2026-12-01_B2388D2_SEAT-X165_oxpd2-oxpd1-end-user-session.md` (212 lines, sha256 `b67ce8af...`) + `.measured` (67 claims, all measured; exit 0).
- This report.

## BLUF
- Main `21764321` (PR 106). Its push run PASSED (total 3767, rules 948, unit 121; RELAYED from Tuesday's `hosted3.out`, re-read). 0 open PRs.
- Seven lanes can start now with no device, tenant, Azure or product-owner word. They are disjoint from lanes A (X162) and B (X163), from each other and from the shared files. `disjoint.py` printed `overlaps total: 0` over 36 pairs, and its 3 controls fired.
- **Top two by WC-0 value, kitted:**
  - **X164**, the onboarding binding (owed 229/245): the device chain's first write.
  - **X165**, `EndUserSession` plus the W1 body-schema cell (owed 243(4)/245(4)): WC-0's device sign-out.
- **Both kits STARTABLE YES** on BASE `21764321` or any later main that leaves their owned paths alone. X165 must stay additive.

## Facts re-measured (instruments)
- `gh api -X GET commits/main` at 18:06:54 printed `21764321695af27d50539d0b32dceed20dce7e28`, committed 2026-12-01T07:03:23Z.
- `pulls?state=open` printed 0.
- `git/trees?recursive=1` printed `truncated` False, 1192 entries.
- `pulls?state=all` printed PRs 57 to 106 (`<d>/prs.txt`).
- The scratch clone (`--depth 1`) holds HEAD `21764321`, tree `43866d18...`, and `git ls-files | wc -l` prints 948.
- `facts.py`: every `file:line` in both kits, `MISSING 0`, and its planted string printed 0 (`<d>/facts.out`).
- Owned blobs:
  - X164: 16 (`df698316...`);
  - X165: 28 (`9a0eaf0c...`).
- Cell census, indented pattern (column-1 `[Fact` 0):
  - Onboarding.Tests: 18 / 6 / 29;
  - Adapters.Oxpd1.Tests: 68 / 36 / 246.
- New tokens: each is 0, with controls `IOxpd1OnboardingDevice` 7, `Oxpd1ContextCaller` 23 and `OB1` 10. The labels moved from `OB` to `QB` because `OB1` already exists.
- `heavy-slots` reads `2\n` (`od -c`).
- `<src>` six sha256 values (FACTS of both kits):
  - `6dc83945` clone;
  - `df9add82` heavy;
  - `969fe376` hosted3;
  - `08e43be7` mutants_c3;
  - `ee322803` run_step;
  - `6f932dc5` words.
- Seat ids:
  - `x16[45]` in the briefs names: 0 (control `x16[23]`: 2);
  - in today's kit texts: only the commission;
  - `.tools`: 0 (control 2);
  - tmux: 3 panes, 0 titles naming the seats. The pane read is weak: titles may not carry names.

## Frozen sentences and their source lines
- X164 quotes the following (`facts.out`):
  - `src/Datasec.Suite.Onboarding/README.md` lines `:7`, `:72` and `:76`;
  - owed items 229 and 245 (RELAYED from BACKLOG lines 1715 and 1835).
- X165 quotes the following:
  - `uiconfiguration.wsdl` lines `:486`, `:488` and `:491` (the apostrophe written in ASCII, said so);
  - `UIConfigurationSoap12Binding.wsdl:107`;
  - `uiconfiguration.xsd` lines `:948` and `:956`;
  - Server `README.md:224`;
  - kit X162 line 40 (D-N4, with an elision marked `...`).

## Landed cells pinning what the kits change (grep over ALL of `tests/`)
- **X164: none.**
  - `Onboarding` appears outside its own test project only in `Devices.Tests/ValueRuleTests.cs:161`, which is another type.
  - `SkeletonTests` checks the assembly name only.
- **X165: none, by design.**
  - It is a new one-row catalogue in a new file.
  - The count cells `ContextTests.cs:86` (6), `WriteTests.cs:44` (8), `ContractTests.cs:114` (7), `ScanTests.cs:126` (4) and `EchoTests.cs:23` (2), and the lab's `Oxpd1WriteTests.cs:651`, all stay true. That is why a seventh context row was rejected (Q-E1).

## Working directory
Every tool that takes a relative path runs with `<clone>` given as an absolute path: `git -C`, the test project path, and the runner's `--cwd` form named in its header. Never `cd`. Both kits state this.

## Chain inputs (each produced earlier or at BASE)
| Step | Inputs | From |
|---|---|---|
| 1 | `<src>` tools, BASE, the owned-blob list, BASE hosted numbers | the drafter's scratch; `hosted3.out` |
| 2 | the clone at BASE | step 1 |
| 3 | csproj lines (X164), the reading | steps 1, 2 |
| 4 | green code, the rows file | step 3 |
| 5-7 | green head | step 4 |

## What I ran / did NOT run
- **RAN:**
  - `gh api -X GET` (4 reads);
  - one scratch clone;
  - `grep`, `sed`, `awk`, `shasum`;
  - `facts.py`, `disjoint.py`, `fill_sidecar.py` and `patch_sidecar.py` (my sidecar fillers);
  - `stamp_check.py --init` and the check, on both kits;
  - `tmux list-panes`, read only.
- **NEVER RUN:** dotnet, any test, any mutant, `heavy.py`, `hosted3.py`, `words.py`, `mutants_c3.py`, each seat's Step-6 checks script, any device, tenant or Azure call.
- Expected tool lines (`MUTANTS: ...`, `LIST: ...`, `WORDS: clean (2 files)`) are copied in form from the tools' own print lines and from a real log (`.tools/b2377-x160/logs/mutants.out`). The kits' numbers are PREDICTED.
- **STOP-severity checks never run on real output:** both kits' Step-6 checks, and X164's lock-file diff script. Both kits mark them `NEVER RUN`, and a failure traceable to kit wording is `STOPPED: NEEDS TUESDAY`.

## D-decisions (Tuesday's defaults)
- **X164:**
  - a payload catalogue that builds the engine's own request;
  - the agent listing read from the masked `Answer` by a strict shape rule;
  - `MaxListed` 64;
  - an item missing from the catalogue answers `No` and nothing is sent;
  - two engine coverage cells (QB12, QB13), predicted GREEN at BASE;
  - one `ProjectReference` and one `FrameworkReference`.
- **X165:**
  - a new `Oxpd1Session.cs`, sent as guest with no setting read;
  - only HP's empty answer counts as `Yes`;
  - no undo;
  - `StubDevice.cs` takes additions only;
  - no project file changes;
  - the W1 schema cell validates the body the stub received.

## Questions for Tuesday (defaults in the kits)
- Q-B1, Q-B3, Q-B4 and Q-B5 (X164).
- Q-E1, Q-E2, Q-E3 and Q-V1 (X165).
- **Q-ORDER:** both kits may run beside X162 and X163 (paths disjoint). Default: yes. X165's additive rule protects X162 and X164.
- **Q-D6:** the Graph hygiene lane (rank 4) waits until X162 passes its gate, because of semantic coupling. Default: yes.

## UNMEASURED
- Every device answer.
- Whether the M577 honours `EndUserSession`.
- The PREDICTED totals: X164 gives 3801 and rules 952; X165 gives 3788 and rules 951. Guards stay 34/35. Each is derived from BASE plus the new cases or files, not run.
- If X162 lands first, BASE changes and the seats re-derive these numbers (the kits say so).

## Outside the fences
None.
- No write except the 6 output files and scratch.
- No `cd`.
- No read of the contents of `3_Access_Keys/` or `4_Credentials/`. `GH_CONFIG_DIR` was pointed at only.
- No Jira, board or mail.
- No deletion.
- Two `fill_sidecar.py` passes rewrote my own sidecars through `os.replace`.
- One background grep was stopped by `TaskStop`. It was a read only.
