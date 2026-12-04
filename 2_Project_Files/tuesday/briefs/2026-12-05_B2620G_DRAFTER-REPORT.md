STARTABLE: yes — the token-card hold is released (commission B2620); BASE 589f8a12 holds X236's squash a1c8eadc (the only change to this lane's files since the old BASE); the name is not admitted at main (0 hits); the lane shares no path with any other lane (8 pairs, 0 overlapping); stamp_check reads 159 of 159 measured; Tuesday stamps S1 to S8
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620G_SEAT-X265_oxpd2-secret-put-entra.md`. It is 69152 bytes and 244 lines, with its `.measured` sidecar (159 lines). Seat **X265**, branch `b2620g/x265-secret-put-entra`, pane `Datasec/OXPd2-X265`.
Reading total for the seat: about 152 KB. That is the kit (69 KB), the project CLAUDE.md, the product file, three Entra files whole, the two json files, about 28.5 KB of slices of eleven files, and about 10.7 KB of kit X216's sections. Each part was measured with `wc -c`, and the X216 part slightly overcounts by one FACT line.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620g/`. It holds:
- `base/`: BASE's tarball, 1379 entries, 0 key paths;
- `hosted/`: the logs of run 47405610484;
- `draft/`, `proto/`, `seat-tools/`;
- `partition.txt`, `mutants-olds.tsv`, `mutants-list.txt`, `checks.txt`, `checks-control.txt`;
- the programs `make_edits.py`, `disjoint_g.py`, `fill_measured.py`.
The drafter's first `date` printed `Sat  5 Dec 2026 08:02:35 AEDT`.
Model kits used: `2026-12-05_B2613B_SEAT-X259_...` (the code-lane shape, with frozen edits applied by a tool) and the held kit `2026-12-04_B2573_SEAT-X239_...` (the content). The old kit was not edited.

## BLUF
1. **This is a re-pin of X239, not a new design.** `secret-put` admits exactly one more name, `entra/client-secret`, through the credential's own constant. The change is ordinal and whole, and comes with 4 cells (9 cases) and 6 mutants. The scope and the cells are the old kit's.

## FACTS RE-MEASURED AT BASE 589f8a12 (each printed by a program)
- **Main.** `commits/main` at 08:03:13 printed `589f8a12871e5c27be3de77cfe63af3d2067d8e4`, and again at 08:16:18. Open pull requests: 0 at 08:03; 1 at 08:16 (183, X260's branch `b2554c94`, whose 11 files hold none of this lane's paths).
- **Branches.** `matching-refs` for `b2620`, `b2620g`, `x265`, `b2573` and `x239` each printed 0. The control `b26` printed 9.
- **What moved since the old BASE `1f21ed82`.** `compare` printed ahead 18, 86 files. `commits?path=` over the ten files the lane changes or reads shows ONLY the Server README moved, by `a1c8eadc` (X236's squash, which main holds: behind 0).
  - The verb file's last commit is `86a7a2f1`.
  - The Entra files' last commits are `d9f89115` and `fc6910ab`.
  - `LibraryWiring.cs`'s last commit is `1f21ed82`; `HostRig.cs`'s is `b7757fef`.
- **Line pointers.** Every pointer the old kit gave in the verb file still holds: `:23`, `:29`, `:128`, `:134`, `:147`, `:164`, `:169`, `:173`, `:176`, `:348`, `:366`. The README lines moved: the bullet is now at `:476` to `:481` and the Settings sentence at `:385` to `:386`.
  - The answer rule of `EntraTokenClient` is now pointed at `:238` and `:260`. The old kit's `:230` "onward" was approximate.
- **Prior work.** `EntraClientSecretName` and `IsImportName` have 0 hits in src+tests. `entra/client-secret` appears in 0 files under `Server/Oxpd1` (control: `oxpd1/admin/` gives 1 row, at `:29`). No `*SecretPut*` test file exists (control: OnboardAgentVerb, 1).
- **BASE's hosted run** (run 47405610484, push, attempt 1, all 7 check-runs success):
  - total 4948 on both legs;
  - skipped 4 and 21;
  - rules 1122;
  - `Ran 159 tests`, `FLOOR=159`;
  - guards 48/49, and 46/47 for oxpd1.
  - **PREDICTED at the head:** total 4957, rules 1123.
- **Toolchain and machine.** dotnet 10.0.404; gitleaks 8.30.1; `heavy-slots` holds `2\n`; no lock folder at 08:09; load 3.37; 674 GiB free. No pane with "oxpd" in its name was live at 08:10 (3 panes in all).
- **Name clash.** None of the 26 type names declared in the Entra module clashes with an identifier in the verb file (control `LocalSecretStore`: 2).
- **Reach from the Server tests.** Server.Tests holds no `InternalsVisibleTo` of the Entra module. Its csproj references only the Server, and 4 test files already use the Entra namespace, so EV03 reaches the credential through public types only.

## WHAT CHANGED AGAINST THE OLD KIT
1. **The edits are frozen and applied by a tool.** `edits_x265.json` (9 rows) is applied by `apply_x265.py`; the drafter's run printed `EDITS: 9 of 9 applied`, with the AFTER sha256 listed in the kit. Three summaries the old kit left to the seat are now frozen: the class summary (re-wrapped), `SecretPutVerb`'s summary (which would have been false) and `SecretPutAsync`'s summary. Every changed doc and README line is 120 characters or fewer; one code line is 141, within the file's own style (22 lines are already over 120).
2. **`mutants_x265.json` is frozen and `--list` passes.** `--list` printed rc 0 and `LIST: 6 mutants, 1 suites, 6 cells`. Each OLD text appears once in the draft and 0 times at BASE.
   - **The old kit's expected set for `mAdminDropped` was too narrow** (OV07 only). OV08's rows `nofile`, `emptyfile`, `linefeed` and `space` also use the admin name, so they turn to `name`. The FULL set is OV07 and OV08: the gate B2611 class of lesson.
   - **`mNameNotTheReaders` is now `DefaultSecretName + "2"`** instead of a literal, so the `using` stays in use (no unused-using compile question).
3. **`checks_x265.py` is new.** It has seven checks (K1 to K7). Over a prototype with a STUB test file it printed `CHECKS: 7 of 7 PASS`, and its controls printed `CONTROLS: 8 of 8 FIRED`.
   - K3 also refuses verbatim openers. The prototype's escaped-quote JSON line passed K3, which addresses the 12-04 ledger row on the `"""` false positive.
   - K6 is the tenant/app GUID-head check. K7 checks that the test file never names the new members.
4. **The records step is DROPPED.** CLARIFICATIONS already holds the words: C-260 (line 3338: 14:29:49; line 3340: 14:35:44) and C-261 (line 3350: the 14:13:46 "An agent does it"), by `grep -n`. The lane writes no records file.
5. **`IsImportName` is `private`** (it was `internal` in the old kit). This is Q-G9.
6. **The authority now quotes the 2026-12-05 token ruling** (option c, Kam's note verbatim from the commission). Its Q is G3.

## ITEMS (re-measured state)
- **X239's scope (the `entra/client-secret` import): OPEN at main.** 0 hits; the condition at `V:134` still reads `!name.StartsWith(AdminSecretPrefix, ...)`.
- **Owed 310 ("X239 brings owed 310", sweep B2619): OPEN, NOT folded in.** This is Q-G5. Its points need `Oxpd1OnboardAgentVerbTests.cs` (OV08 rows) and `Oxpd1CredentialedOnboarding.cs`, both outside this lane's owned paths. Its `V:18` sentence is left untouched by D1f. BACKLOG item 310 reads `[ ]`.
- **Owed 225's registration note:** a FOR RECORDS line only; BACKLOG is not written.

## OWNS INTERSECTION (`disjoint_g.py`, `<d>/partition.txt`)
- **Result:** `pairs 8 overlapping 0`. The pairs are lanes A, B, C, D, E and F, X260's 11 paths, and the records pass's files. `CONTROL overlap fires: True` (4 sub-controls).
- **Shared behaviour:** `lane G rests on: 5` files of lane A's folder (SecretClientCredential, EntraClientCredential, EntraTokenClient, AppTokenSource, EntraOptions).
  - The kit makes a lane-A landing a rebase STOP only if it changes one of those five.
  - Lane F (X264) shares the Server test project but no path; whichever lands second re-derives its hosted numbers.
  - The queued OXV round (224) shares the Server README: never run it beside this lane.

## Q-QUESTIONS FOR TUESDAY (each default is already written into the kit)
- **Q-G1 (STOP-CLASS):** the new constant is `SecretClientCredential.DefaultSecretName`. Recommend: the default.
- **Q-G2 (STOP-CLASS):** widen `secret-put` itself, ordinal and whole, rather than adding a sibling verb. Recommend: the default.
- **Q-G3 (STOP-CLASS):** launch and land now under the 2026-12-05 ruling c. This is an import path only and changes nothing at run time with an empty store. X238 and the VM import stay held for Kam's sign-in hour. Recommend: the default.
- **Q-G4:** no records step; C-260 and C-261 already hold the words. Recommend: the default.
- **Q-G5:** owed 310 is not folded in. Recommend: the default; 310 goes to the OXV/Server round, which owns the verb tests file.
- **Q-G6:** the seat writes the test file to the frozen labels and assertions, and its own compile fixes go under DEVIATIONS. Recommend: the default, since it avoids a STOP round-trip on an uncompiled frozen file.
- **Q-G7:** ONE G1 gate on Opus 5.5, round 1 of 2. Recommend: the default.
- **Q-G8:** the names X265 / `b2620g-x265`; READY at Step 0 + 150, push by Step 0 + 125. Recommend: the default.
- **Q-G9:** `IsImportName` is private. Recommend: the default.

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | the kit, S1 to S8 | stamp |
| 1 | seat-tools (10 files, sha256 in kit), origin, S2 numbers | drafter scratch, GitHub, stamp |
| 2 | BASE files, mutants json | Step 1 clone, gate copy |
| 3 | edits json, `apply_x265.py`, THE NEW CELLS | seat-tools, kit |
| 4 to 6 | edited tree + T, keep-compile, redproof, keep | Steps 1 and 3 to 5 |
| 7 | staged tree, `checks_x265.py`, `words.py`, message file | Steps 6 and 1, a file written before 7 |
| 8 | commit, origin/main, `hosted3.py`, S2 numbers | Steps 7 and 1, stamp |

No step needs a later step's output.

## PORTS
None.

## UNMEASURED / NOT RUN
- **No C# was compiled.** The 9 frozen edits are uncompiled, and so is every mutant NEW. A compile error in a frozen line is a STOP question by the kit.
- **The seat's test file does not exist.** K3 and K7 on the real test file are NEVER RUN; the prototype used a 7-line stub.
- **Never run by this drafter:** `clone.py`, `heavy.py`, `hosted3.py`, `run_step.py`, and the `apply`, `undo` and `run` modes of `mutants_c3.py`.
- **Not known at BASE:**
  - the Server test executable's local total;
  - the Server suite's run time per mutant (it dominates the roughly 80-minute heavy estimate);
  - whether `MemorySecretStore` versions a second put (no cell depends on it; the seat reads it at Step 2).
- **General knowledge:** the character set of a real Microsoft client secret.

## NEEDS KAM
None for this lane. Still Kam's and unchanged: the X238 sign-in hour (sweep B2619 NEEDS KAM 5). This lane does not make the Microsoft button live.

## OUTSIDE THE FENCES (disclosure)
- **Read:**
  - the commissions B2620 and B2605, which point to B2581, all three read whole;
  - DRAFTER_RULES, read whole;
  - sweep B2619, read whole;
  - kit X239 and its report, read whole;
  - kit X259, read whole;
  - kit X260 (headings, THE FILES, THE OWNED PATHS) and X260's STATUS last line;
  - kit D (grep);
  - kit X216 (headings and line spans);
  - the B2259 heading;
  - the ledger lines 19 to 35;
  - the OXPd CLAUDE.md lines 7 and 82;
  - BACKLOG items 225 and 310 (awk);
  - CLARIFICATIONS (grep);
  - the `.tools` listing, `heavy-slots` (`od`), the `heavy.py` header, the `launch_when_cool.sh` grep, and the `stamp_check.py` header;
  - `tmux list-panes`.
- **GitHub:** GETs only, under OXPd's GH_CONFIG_DIR. These covered main, pulls, matching-refs, commits?path, compare, check-runs, the job logs, the tarball and pull 183's files.
- **Writes:** this report; the kit and its `.measured`; and scratch under `fleet/state/s401/d2620g/`, including a git repository there (`init`/`add`/`write-tree` only, no commit).
  - Three superseded draft outputs were moved into `<d>/_quarantine/`; nothing was deleted.
- **Not done:**
  - no write to any project folder, Jira, GitHub, mail or board;
  - no build, test, az, ssh, docker or host HTTP;
  - no `decision_queue.sh` call;
  - no `/tmp`.

LAST READ: Sat  5 Dec 2026 08:16:49 AEDT
