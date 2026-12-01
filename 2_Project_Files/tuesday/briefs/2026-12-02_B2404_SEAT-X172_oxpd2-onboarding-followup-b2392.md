From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is commission B2404: the follow-up of the onboarding binding's G1 gate (B2392, pull request 108, squash `27dc6b2d`), findings F1 to F3, as ONE test-only commit.** Every file, folder and branch of yours carries `X172`, `x172` or `b2404-x172`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting; **NEVER RUN** = a STOP-severity check nobody has run on a real output of this lane (a failure you can trace to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend). Drafted 2026-12-02 by a read-only drafter (Opus) for Tuesday s356 (commission B2404); the drafter's `date` before writing printed `Wed  2 Dec 2026 00:09:46 AEDT`. **A TEST-ONLY lane: one commit on a NEW branch `b2404/x172-onboarding-followup` cut from `main` (BASE, Stamp S2), replacing TWO landed test files whole (`tests/Datasec.Suite.Onboarding.Tests/OnboardingBindingTests.cs` and `OnboardingStubDevice.cs`). No `src/` file, no csproj, no lock file changes.** **BASE is PREDICTED:** `main` `e83e3bdd4432a111e75896474a7f0b6122b4bf05` (pull request 112 landed), read by `gh api -X GET commits/main` at 23:58:18 (MEASURED; open pull requests 0); Stamp S2 re-prints it.

## BLUF
1. **F1 (the gate's Minor 1): six refusals had no cell.** The agent listing's shape rule (`src/Datasec.Suite.Onboarding/Oxpd1OnboardingDevice.cs:110` and `:131` at BASE) refuses an attribute on the result, non-white-space text in it, an `id` nested below the record, and an `id` holding a child element; the CA and button listings refuse more than `MaxListed` (64) entries (`:53`, `:62`). Reverting any one of the six left every landed cell green (gate B2392 F1, RELAYED). **Six new cells QB14 to QB19**, each a `[Theory]` of ONE refused row and ONE control row that differs from it only in the refused part and must be answered, each red-proved by its own frozen mutant.
2. **F2 (Minor 2): the stub never listed an agent record in the shape the writer registers.** The stub now keeps the record the register carried and lists it back whole (HP's schema gives the listing's records and the register's record ONE type, `authentication.xsd:157` and `:260`, MEASURED); a seeded record still holds its id only. **New cell QB20** registers the agent through the writer with its whole record and reads it back as answered; its mutant (a rule that accepts only an id-only record) turns it red. QB07 and QB11 now read back that whole record too (DERIVED).
3. **F3 (Minor 3): the stub answered the CA store as base64 DER; HP's description says PEM.** The stub now answers base64 of PEM text by default, as HP's committed description says ("each certificate in PEM format", `certificatemanagement.wsdl:64` and `:89`, MEASURED), and DER under `ExportAsDer` (the landed adapter stub's switch name, `StubDevice.cs:129`). QB01 gains a row `cader` and checks the stub's own answer for the form it sent. **Census** (FACTS 5): the cells that read a non-empty CA store through the stub are QB01 `ca`, QB07 and QB11; each now reads PEM.
4. **Size (DERIVED, counted by program):** 2 files replaced, 14 new test cases (13 `[InlineData]` rows + 1 `[Fact]`), 8 frozen mutants. **No caller is wired and no device is touched: every answer is the loopback stub's.** Predicted hosted head: `total: 3924` both legs (BASE 3910 + 14), everything else equal to BASE.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2404-x172/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2404/x172-onboarding-followup` cut at Step 1. Lane folder `<project>/.tools/b2404-x172` (`<lane>`; absent at drafting: a listing of `<project>/.tools/` held 0 names with `x172` or `b2404`, MEASURED). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404/seat-tools/` (READ and COPY only). **Port block: none of its own** (the stub binds `127.0.0.1:0`, `OnboardingStubDevice.cs:112` at BASE, RELAYED from gate B2392).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2404/x172-onboarding-followup`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of a frozen file by hand (only `x172_lane.py` writes them; only `mutants_c3.py` edits `Oxpd1OnboardingDevice.cs` or the frozen stub for a mutant and undoes it); change any `src/**` file in a commit; change a csproj, a `packages.lock.json`, `OnboardingFakes.cs`, `OnboardTests.cs`, `UndoTests.cs`, `SkeletonTests.cs` or the README; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Adapters.Oxpd1/**` or `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**` (seat X170), `src/Datasec.Suite.Server/**` or `tests/Datasec.Suite.Server.Tests/**` (seat X171), `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; **add a caller of `Oxpd1OnboardingDevice`, give it any host but `127.0.0.1`, or wire it to the lab, the Server or any device** (the product owner's ruling recorded in `CLARIFICATIONS.md` at lines 1068 to 1090: the first caller wired to a real device needs his word; this lane wires none); connect to any printer, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name and value in the cells is SYNTHETIC.**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`) and the commission's "Seat runs on Opus". **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`; the mechanism is gate B2392's F1 to F3; no product path to a device). **Round count: this lane is new (PRIOR WORK); round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`: its last six entries whole, and lines 1068 to 1090. 4. The headers of THE TOOLS (`sed -n 1,40p`), and `x172_lane.py`, `mutants_c3.py` and `mutants_x172.json` WHOLE. 5. In `<clone>` at BASE: `src/Datasec.Suite.Onboarding/Oxpd1OnboardingDevice.cs` WHOLE; `src/Datasec.Suite.Onboarding/Oxpd1Onboarder.cs` lines 170 to 220 (the read backs); `tests/Datasec.Suite.Onboarding.Tests/OnboardingStubDevice.cs` and `OnboardingBindingTests.cs` WHOLE; `OnboardingFakes.cs` lines 110 to 152; `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs` lines 80 to 100, 640 to 860 and 925 to 970; `Oxpd1Soap.cs` lines 140 to 200 and 285 to 405; `Oxpd1Client.cs` lines 225 to 345; `tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs` lines 120 to 130 and 415 to 430. 6. Each frozen file's diff against BASE (`diff -u`), BEFORE Step 3. 7. Gate B2392's verdict (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2392_verify/VERDICT.md`, its F1 to F3 and FOR RECORDS.
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane** is the coordinator's: commission B2404 (RELAYED): "F1 (Minor): the agent shape rule's four refusal branches and the CA and button bounds have no cell: a cell per branch and per bound, each red-proved by its mutant."; "F2 (Minor): the stub never lists an agent record in the shape the writer registers: make the stub list that shape (from HP's description the review cites, never invented) and a cell that reads back what the writer registered."; "F3 (Minor): the stub answers the CA store as base64 DER, not base64 PEM as HP's description says: the stub follows the description the review cites (quote its lines in the kit); cells that were green on DER are re-read". "This lane wires NO caller and touches no device: a stub and cells only. Any step that would reach the printer or add a caller is a STOP."
- **HP's description of the CA store's read** (the committed service description, MEASURED `grep -n -F` at BASE): `contracts/oxpd1/hp/http__www.hp.com_schemas_imaging_OXPd_service_certificatemanagement_2010_04_14/certificatemanagement.wsdl:64` "Returns the list of CA certificates in the device's certificate store (each certificate in PEM format)." and `:89` "The (wrapped) list of certificates in the devices certificate store (each certificate in PEM format)."; the adapter quotes the same at `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs:83` and decodes a PEM entry from `:834`.
- **HP's schema of the agent records** (MEASURED `grep -n -F`): `contracts/oxpd1/hp/http__www.hp.com_schemas_imaging_OXPd_service_authentication_2013_03_01/authentication.xsd:157` (the listing's `AuthenticationAgentRecord`, type `authentication:AuthenticationAgentRecord`) and `:260` (the register's `authenticationAgentRecord`, the SAME type). The writer's register body is `Oxpd1Writer.cs:930` to `:968` (MEASURED: the record starts at `:930`, `enableSignoutNotification` at `:964`).
- **The product owner's ruling on home-screen apps** (`CLARIFICATIONS.md:1088`, MEASURED `grep -n`): "We ask again before any home-screen app is added." Gate B2392's F5 reads it as: the first caller that wires the binding to a real device needs his word. **This lane adds no caller.**
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **Every choice inside this lane (D1 to D6, Q1 to Q6) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q2): one cell per refusal, not more rows in QB02.** Each of F1's six refusals is its own `[Theory]` (QB14 to QB19) with a refused row and a control row, so each mutant's red names ONE cell (the mutant tool labels by cell, not by row).
- **D2: the control row differs from the refused row in the refused part only** (a namespace declaration for an attribute, white space for text, the `id` a direct child for a nested one, text only for an `id` with a child, exactly 64 for 65 entries), so a cell cannot be green because its arrangement is unreadable for another reason.
- **D3 (Q3): the stub keeps a registered agent record and lists it back whole** (the button records already do, `OnboardingStubDevice.cs:266` at BASE); a seeded record stays id-only (QB01 `agent`, QB09 unchanged).
- **D4 (Q4): PEM by default, DER by switch.** `ExportAsDer` is the landed adapter stub's name and default. The stub records the text of every envelope it answered (`Answers`), so QB01 asserts the wire form, not only the keys.
- **D5: the CDATA half of the text refusal gets no cell** (OUTSIDE (i)): the client's mask joins a CDATA section into plain text before the binding reads it (`Oxpd1Soap.cs:387`, `:402`; `Oxpd1Client.cs:265`), so no stub answer can hand the binding a CDATA node. Named for Tuesday.
- **D6: the files are frozen whole** (two `M` rows of `x172_lane.py`: each BASE blob id is checked before the write), so no seat judgement enters a cell; the mutants are frozen in `mutants_x172.json`.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 2 rows, both `M`, both under `tests/Datasec.Suite.Onboarding.Tests/`, their bytes equal to their MANIFEST sha256: **`python3 -I '<lane>/gate/x172_lane.py' x172 check '<clone>' <BASE>` prints `CHECK x172: PASS (2 files)`** (MEASURED on the drafter's rig, THE TOOLS). No file is added, deleted or renamed. At least these shapes break the property: any `src/**` path, any lock file, any csproj, a third test file. Any other shape: prove it meets the property or STOP.
| Path | Status | blob at BASE | sha256 of the frozen file |
|---|---|---|---|
| `tests/Datasec.Suite.Onboarding.Tests/OnboardingBindingTests.cs` | M | `674be6caf73e86c5d7d0600a70ac00a6b740a698` | `3d1a6358233ddc6c9e02e1eda48e5ad096fa7cdd8d66c83877e9788713cce100` |
| `tests/Datasec.Suite.Onboarding.Tests/OnboardingStubDevice.cs` | M | `b8e3986ab01cafaa6fbeb070b384dcbe17bc2929` | `75e2697beb34dd195155318ff9b64c6dc086b8e09531b272f16d5d3f2673a36f` |

**Touched and restored, never committed:** `src/Datasec.Suite.Onboarding/Oxpd1OnboardingDevice.cs` (blob at BASE `c9d1332309f862cf55567501094df51d93277fbf`, sha256 `c03df661623abc1b351773d2948165c1406592935b9f9057a67abec248ba60cd`) and the frozen stub, by `mutants_c3.py` only, each edit undone with `equal True`.
**The partition from both sides** (MEASURED by a program over the recursive tree of `e83e3bdd`, `truncated False`, 969 blobs; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404/tools/partition.py`, output `partition_out.txt` beside it):
- **Seat X170** owns `src/Datasec.Suite.Adapters.Oxpd1/` and `tests/Datasec.Suite.Adapters.Oxpd1.Tests/` (commission B2402, RELAYED; 31 blobs at BASE): overlap with the owned paths 0, with the mutant-touched path 0, with any blob of this lane's two folders 0; control: a planted `src/Datasec.Suite.Adapters.Oxpd1/Planted.cs` counts 1.
- **Seat X171** owns `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/` (commission B2403, RELAYED; 47 blobs): overlap 0, 0, 0; control: a planted `src/Datasec.Suite.Server/Planted.cs` counts 1.
- **This lane, seen from them:** its folders `src/Datasec.Suite.Onboarding/` and `tests/Datasec.Suite.Onboarding.Tests/` (20 blobs at BASE); it CHANGES only the two test files above. The program printed `overlaps total: 0`.
- **The cells READ X170's code** (the client, the writer, the mask) without changing it: if X170 lands first, see SHARED FILES AND MAIN.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, any README, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any `src/**` file, any lock file, any csproj.
- **BASE is `main` as Stamp S2 names it.** At Step 1, the blobs of the two owned files at BASE must equal the OWNED PATHS table's, and of `Oxpd1OnboardingDevice.cs` the value above, or STOP (`STOPPED: NEEDS TUESDAY <path> moved`).
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Onboarding/**` or `tests/Datasec.Suite.Onboarding.Tests/**` is a STOP. A change in `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs`, `Oxpd1Client.cs` or `Oxpd1Soap.cs` (X170's, read by the cells: the register body, the PEM decoding, the mask) is named in STATUS, then Steps 3 to 5 run again on the rebased tree; a red there is a STOP. Any other landing (X171's Server paths): name it and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: `check` against the new BASE, `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `e83e3bdd`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step (`:49` linux, `dotnet test -c Release --no-build` under a `timeout` bound with diagnostics; `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The hosted numbers of `main` `e83e3bdd`** (RELAYED: Tuesday's `hosted3.py`, `fleet/state/s355/main_e83e3bdd/hosted3.out`, re-read by the drafter, last line `HOSTED e83e3bdd4432a111e75896474a7f0b6122b4bf05: PASS`): `total: 3910` on both legs, `succeeded: 3906` (linux) and `3889` (windows), `skipped: 4` and `skipped: 21`, `GUARD: clean (40 files)` and `(41 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (969 files)`. **Your head's numbers (PREDICTED):** total 3924 both legs, succeeded 3920 and 3903, every other number equal to S2's.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 23:58 to 00:08): `commits/main` = `e83e3bdd4432a111e75896474a7f0b6122b4bf05`; open pull requests 0; the recursive tree holds 969 blobs; `matching-refs/heads/b2404` 0 rows; no `.tools/*x172*` folder; pull request 108 merged as `27dc6b2d0b5f5354ed45bc12350c4fe86417f926` (head `271e5a68`), its 9 files under the lane's two folders; `compare/27dc6b2d...e83e3bdd`: ahead 6, 43 files, 0 of them under an Onboarding folder (MEASURED `grep -c -i`). Repository `.private` and `.permissions.push` both `true`.
2. **The refusals at BASE** (MEASURED `<d>/tools/facts.py` into `<d>/facts.out`, `MISSING 0`; `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404`): `Oxpd1OnboardingDevice.cs:14` `MaxListed = 64`; `:53` the CA bound; `:62` the button bound; `:110` the attribute and text refusals; `:131` the `id` rule (count, parent, child element); `:143` `OnlyWhiteSpaceText`. The stub at BASE: `OnboardingStubDevice.cs:241` (DER export), `:254` (id-only agent listing). The engine's read backs: `Oxpd1Onboarder.cs:178` (`VerifyAsync`) and `:198` (`VerifyUndoAsync`).
3. **The mask** (MEASURED, same program): the client masks every answered result (`Oxpd1Client.cs:265`, `:332`); the mask appends every text node, CDATA included, to one run (`Oxpd1Soap.cs:387`) and writes it back as ONE plain `XText` (`:402`). The deny-list's first class holds the stem `credential` (`src/Datasec.Suite.Logging/DenyListData.cs:13`), so the registered record's `networkCredentials` element is masked whole in the answer the binding reads (DERIVED). The answer bound is 1 MiB (`Oxpd1ClientOptions.cs:105`); QB18's 65 PEM entries are about 50 KB (DERIVED: about 750 base64 characters an entry).
4. **The cell census** (MEASURED, indented pattern, column-1 count 0 each): `tests/Datasec.Suite.Onboarding.Tests/` at BASE: 6 `.cs` files, `[Fact` 25, `[Theory` 12, `[InlineData` 56; at the head (the frozen files in place): 6 files, `[Fact` 26, `[Theory` 18, `[InlineData` 69. `OnboardingBindingTests.cs` alone: 7, 6, 27 at BASE; 8, 12, 40 at the head. **New cases: 13 rows + 1 fact = 14** (QB01 `cader`; QB14 to QB19 two rows each; QB20). The Onboarding.Tests executable printed `Total: 81` on the landed tree (seat X164's STATUS, `s4-green-onb-exe`, RELAYED; no Onboarding path changed since, FACTS 1), so the head's is PREDICTED `Total: 95`.
5. **The F3 census** (MEASURED `<d>/tools/census_ca.py` over BASE's `OnboardingBindingTests.cs`, the only file that names the stub: `grep -r -l -i -F OnboardingStubDevice` over `src`, `tests`, `build`, `.github` lists 2 files, the stub and that test file): the stub cells that can send the CA store's read are QB01 (seeded, `ListAsync`), QB02 (row `ca500`: a forced 500, no list), QB06 (catalogue holds a CA; asserts 0 requests), QB07, QB08, QB09 and QB11 (the engine). **By reading (DERIVED):** a NON-EMPTY store is read in QB01 `ca` (2 entries), QB07 (the onboarding's read back, 1 entry) and QB11 (the read back and its own listing loop, 1 entry); QB07's undo read back, QB08 and QB09 read an empty store. So QB01 `ca`, QB07 and QB11 were green on DER and read PEM at the head; QB01 `cader` keeps DER covered.
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5.
7. **The machine at drafting** (MEASURED 00:09): `LC_ALL=C uptime` load averages `2.07 2.31 2.38`; `heavy-slots` holds `2` and a line feed (`od -c`); 753 GiB free (`df -g`).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Pull request 108 (seat X164, kit B2388D1), squash `27dc6b2d` | the binding, the stub, QB01 to QB13 | READ; the two test files change only by the frozen files |
| Gate B2392 F1 to F3, FOR RECORDS | the gaps | closed by this lane |
| Kit X169 (B2398) | the form, the lane tool and four tools | `p24_lane.py` reshaped as `x172_lane.py`; four tools byte for byte |
| Kit X164's `mutants_c3.py` (from `fleet/state/s351/d2356/seat-tools/`) | the mutant runner | byte for byte; rows frozen here |

**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2404` must list no `b2404/x172` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'QB14_' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F 'QB13_' HEAD -- tests` prints 1 for `OnboardingBindingTests.cs`).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE
**None.** No `src/` byte changes in the commit.

## THE CHANGED FILES (FROZEN in `<src>/files/x172/tests/Datasec.Suite.Onboarding.Tests/`)
Each is BASE's blob with edits only (MEASURED `diff -u` at drafting): the stub `+57 -15` lines, the tests `+172 -4` lines (lines starting `+`/`-` without a second sign); on the rig `git diff --stat` printed `2 files changed, 250 insertions(+), 19 deletions(-)`. Read both diffs WHOLE (READ WHOLE item 6).
**The stub (`OnboardingStubDevice.cs`):** the class summary says the CA store is listed as base64 of PEM text as HP's description says, or DER under `ExportAsDer`, and that a registered record is listed back whole; `_agents` holds `(string Id, XElement Record)` pairs as `_buttons` does; `SeedAgent` holds the id only; `RegisterAuthenticationAgent` keeps a copy of the whole `authenticationAgentRecord`; `UnregisterAuthenticationAgent` removes by id; the agent listing echoes a registered record's children (a seeded one: its `id`); new members `AgentResultExtras` (attributes or text added to the agent result before its records), `ExportAsDer`, `Answers` (the text of every envelope answered) and `HeldAgentRecord(id)` (a copy of the record last registered under that id, or null).
**The cells (`OnboardingBindingTests.cs`):** QB01 gains row `cader`, and for a CA row asserts the stub's ONE answer holds `PemBase64Prefix` exactly when the row is `ca` and the first certificate's DER base64 exactly when it is `cader`; `ReadOf` maps `cader`; new QB14 to QB20 and two helpers (`ListAgentsAsync`, `AssertListing`).

| Cell | Rows | Arrangement (every answer the stub's) | Must assert |
|---|---|---|---|
| QB14 | `attribute`, `declaration` | a seeded agent; the result carries `syntheticflag="1"`, or only a namespace declaration | `attribute`: unreadable, no key; `declaration`: answered, keys = the agent |
| QB15 | `text`, `whitespace` | a seeded agent; the result holds the text `synthetic`, or white space only | `text`: unreadable; `whitespace`: answered |
| QB16 | `nested`, `direct` | one record whose `id` sits inside `syntheticPart`, or is a child of the record beside it | `nested`: unreadable; `direct`: answered |
| QB17 | `idchild`, `idtext` | one record whose `id` holds a child element, or text only | `idchild`: unreadable; `idtext`: answered |
| QB18 | 64, 65 | that many distinct CA certificates in the store (PEM on the wire) | 64: answered, keys in the stub's order; 65: unreadable |
| QB19 | 64, 65 | that many button records with ids of HP's UUID form | 64: answered in order; 65: unreadable |
| QB20 | `[Fact]` | the agent with a network credential registered through the binding, then the agent listing | the add `Yes`; the stub holds the record with `authenticationAgent` and `userPromptTarget`; the listing answered with the agent; the stub saw the register then the read; its last answer holds `userPromptTarget` |

**That is the drafter's reading: no build was run (NOT RUN).** The compile and the green runs are YOUR Steps 1 and 3; a compile error is `STOPPED: NEEDS TUESDAY <the compiler's line>` (never edit a frozen file). `words.py` over the two frozen files and the message printed `WORDS: clean (3 files)` (MEASURED).

## THE MUTANTS (FROZEN in `<src>/mutants_x172.json`, run by `mutants_c3.py` unchanged; each ONE edit, applied, built, the executable run WHOLE, undone)
| Name | Suite (file) | The edit (OLD -> NEW) | Expected red (at least) |
|---|---|---|---|
| `mAgentAnyAttribute` | `onb` (`Oxpd1OnboardingDevice.cs`) | the attribute test reads a fresh empty element, so never fires | `OnboardingBindingTests.QB14` |
| `mAgentAnyText` | `onb` | the text test reads a fresh empty element | `OnboardingBindingTests.QB15` |
| `mAgentNestedId` | `onb` | `ids[0].Parent != record || ` removed | `OnboardingBindingTests.QB16` |
| `mAgentIdWithChild` | `onb` | ` || ids[0].HasElements` removed | `OnboardingBindingTests.QB17` |
| `mCaNoBound` | `onb` | ` && store.Sha256.Count <= MaxListed` removed | `OnboardingBindingTests.QB18` |
| `mButtonNoBound` | `onb` | ` && records.Ids.Count <= MaxListed` removed | `OnboardingBindingTests.QB19` |
| `mAgentIdOnlyRecord` | `onb` | a record with more than one child element is refused | `OnboardingBindingTests.QB20` |
| `mStubAlwaysDer` | `onbt` (`OnboardingStubDevice.cs`) | the stub always answers DER | `OnboardingBindingTests.QB01` |

A mutant MATCHES when every expected cell is red and no red cell lies outside the suite's listed cells (the tool's rule). **`mAgentIdOnlyRecord` may also turn QB07, QB11 and QB16 red** (their read backs and control row carry a whole record: DERIVED); that is inside the rule. `--list` printed `LIST: 8 mutants, 2 suites, 88 cells` (MEASURED; 44 cells listed under each of the two suites, which share one test project). **The run's last line must read `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`** (PREDICTED). A row that does not MATCH is `STOPPED: NEEDS TUESDAY <row> <its MUTANT line>`; you change no row and no cell.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) each refusal of the agent shape rule and each listing bound has a cell that turns red when that refusal alone is reverted, and a control row that proves the cell's arrangement is otherwise readable;
- (P2) the stub lists an agent record as the writer registered it, and the binding reads that record as answered;
- (P3) the stub answers the CA store as HP's description says (PEM), and the binding's cells cover both PEM and DER;
- (P4) no product byte, no other test file, no lock and no file outside THE OWNED PATHS changes; no caller is added; no device is touched.

**At least these shapes;** any other you meet: name it in STATUS with its mutant or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) the CDATA half of `:110`: unreachable through the client, because the mask turns CDATA into plain text (FACTS 3). A white-space-only CDATA section on the wire therefore reads as white space and is accepted (DERIVED): a product question for Tuesday, not this lane's;
- (ii) how a real device lists agent records and its CA store: UNMEASURED until a device run with the product owner's word;
- (iii) gate B2392's F4 (the Lab write cell's 1-second bound), F5 (the first caller needs his word) and F6 (lock files): not this lane's;
- (iv) the stub's answer text holds a registered network password in the clear (it is the stub's own record of what was sent; the binding reads the masked answer): DERIVED, no cell;
- (v) the read back on a stopped undo (owed item 229): engine code, not this lane's.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Green on BASE and at the head (Steps 1, 3):** the Onboarding.Tests executable whole `Failed: 0` (`Total: 81` at BASE, `Total: 95` at the head, PREDICTED); the whole solution `failed: 0`. A red QB cell at the head is a STOP; any other red is RECORDED and judged under Q5.
- **Forced red (Step 4):** THE MUTANTS; a DIFFER is a STOP.
- **No cell is vacuous:** every new `[Theory]` carries a control row that must be answered; QB20 asserts the held record's parts; QB01 asserts the wire form.
- **Selectors: NONE.** Print every run's `Total:` line; a total of 0 is a STOP.

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404/seat-tools/`. Four programs were copied by the drafter from kit X169's tools and `mutants_c3.py` from `fleet/state/s351/d2356/seat-tools/` (`cp -n`; the same sha256 as those, MEASURED `shasum -a 256`); `x172_lane.py` is kit X169's `p24_lane.py` with its docstring usage lines and MANIFEST changed (MEASURED `diff`: hunks `2c2`, `5,8c5,8`, `10c10`, `31,32c31,33` only); `files/x172/`, `mutants_x172.json` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
30efac369af6c28f104e7cb7235ea66deb94c02ba3bd61e67b6342b3f263f7f7  x172_lane.py
0ce94bc1a77eac1b427fc8efbcce7c02a13d666dcdb8caacd88eb9f3b4c22d3e  mutants_x172.json
1516438ca0d623b05afaa52b4d7d52f7fdca26d40194b0a73a4e9221cbc97308  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`x172_lane.py --self` must print last `SELF: 2 of 2 equal`** (MEASURED). **Each tool's real-input path, as the drafter RAN it** (MEASURED, on a scratch git repository `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404/rig` holding BASE's blobs of the two owned files and `Oxpd1OnboardingDevice.cs`, committed once; logs `lane_runs.txt` and `mutant_runs.txt` beside it):
- `x172_lane.py x172 apply ... --dry-run` printed `DRY-RUN x172: 0 would be added, 2 would be replaced`; the apply printed `APPLIED x172: 0 added, 2 replaced, 2 in the manifest`; `check` printed `CHECK x172: PASS (2 files)`.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK x172: FAIL 2`; a second `apply` printed `APPLY x172: REFUSED 3`; `check-range` of BASE against BASE printed `CHECK x172: FAIL 2`.
- `mutants_c3.py mutants_x172.json --list` printed `LIST: 8 mutants, 2 suites, 88 cells`. After the lane's apply, `apply` and `undo` of EACH of the 8 rows RAN on real input: each printed `MUTANT <name> applied: ...` (its OLD text found once) and `MUTANT <name> undone: ... equal True`; a repeated `apply` of `mCaNoBound` was refused (rc 1: its keep folder exists); `check` after the 8 undos printed `CHECK x172: PASS (2 files)`. **The tool's `run` (build and executable per row) is NOT RUN by this drafter**; it ran in kit X164's lane (`MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`, RELAYED from gate B2392).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit X169's lane (RELAYED).
- **The working-directory form:** every tool takes ABSOLUTE paths; the only relative paths are the ones `heavy.py` and `mutants_c3.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, which for EVERY job of this lane is `<clone>`.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-02_B2404_X172_STATUS.md`.
   - FIRST line `PROGRESS B2404-X172: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-02_B2404_X172_oxpd2-onboarding-followup-b2392.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 210 minutes; the branch push by Step 0 + 180, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step, **its clock printed by `date` in the same command that writes it.** STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup:**
   - `<lane>/{logs,scratch,keep,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `x172_lane.py --self`: `SELF: 2 of 2 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`. `mutants_c3.py '<lane>/gate/mutants_x172.json' --list`: last line `LIST: 8 mutants, 2 suites, 88 cells`, or STOP.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The blobs of the two owned files and of `Oxpd1OnboardingDevice.cs` at BASE must equal the values above, or STOP.**
   - `switch -c b2404/x172-onboarding-followup`.
   - **BASE's hosted run:** S2 names it (Tuesday's run of `e83e3bdd` PASSED); run your own `hosted3.py` only if S2's BASE differs.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the Onboarding.Tests executable whole (`<clone>/tests/Datasec.Suite.Onboarding.Tests/bin/Release/net10.0/Datasec.Suite.Onboarding.Tests -noColor`; print its `Total:` and `Failed:`; PREDICTED `Total: 81`).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK x172: PASS (2 files)`; the Onboarding.Tests `Total:` equal to BASE's + 14 with `Failed: 0`; `failed: 0`; `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`; `RULES: clean (<S2's rules> files)`; `HOSTED <sha40>: PASS` with total S2's + 14.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 to 7). Write `<lane>/scratch/reading.md`: each FACTS-2 and FACTS-3 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); THE AUTHORITY's HP lines re-printed; the `ci.yml` lines. **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN AT THE HEAD.**
   - `x172_lane.py x172 apply '<clone>' --dry-run`: last line `DRY-RUN x172: 0 would be added, 2 would be replaced`.
   - `x172_lane.py x172 apply '<clone>'`: last line `APPLIED x172: 0 added, 2 replaced, 2 in the manifest`.
   - `git diff --stat` prints `2 files changed, 250 insertions(+), 19 deletions(-)`; `git status --porcelain` lists exactly the two `M` rows.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The Onboarding.Tests executable whole: `Failed: 0`, `Total:` equal to Step 1's + 14. The whole solution `failed: 0` with `TIMEOUT=1800`.
4. **THE MUTANTS:**
   - One `run` call (`mutants_c3.py '<lane>/gate/mutants_x172.json' '<clone>' '<lane>/keep' run '<lane>' 'B2404 seat X172'`), a background call. Its last line must read `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal`. Copy each `MUTANT <name> |` line into STATUS, and for each the `[FAIL]` lines of its expected cell from `<lane>/logs/mt-<name>.log`.
   - Then `x172_lane.py x172 check '<clone>' <BASE>`: `CHECK x172: PASS (2 files)`; `git diff --stat` unchanged from Step 3; `git -C '<clone>' diff --stat -- src` prints nothing; the build and the Onboarding.Tests executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit B2388B Step 5's form):
   - `git add` of exactly the two MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 2 `M` rows.
   - The locked restore with `CI=true`, every lock file equal to its blob at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines; they must equal S2's counts (DERIVED: no `src` byte changes).
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules> files)`.
6. **CHECKS before the commit:**
   - (1) `x172_lane.py x172 check '<clone>' <BASE>`: `CHECK x172: PASS (2 files)` (re-fire one control: `x172 check-range '<clone>' <BASE> <BASE>` must print `CHECK x172: FAIL 2`).
   - (2) `/usr/bin/grep -c -F 'public async Task QB20_' '<clone>/tests/Datasec.Suite.Onboarding.Tests/OnboardingBindingTests.cs'` prints 1 (control: the same count over BASE's blob by `git show <BASE>:<path>` prints 0); `Task.Delay`, `Thread.Sleep` and `catch` counts over the added lines of `git diff <BASE>` print 0 (control: the same count over a scratch copy of the added lines with one planted line `Task.Delay(1)` prints 1; the drafter's counts over its added lines: 0, 0, 0, MEASURED).
   - (3) no host in the added lines but `127.0.0.1` and `*.example.test` (the drafter's count over its added lines: 0 `http` hosts of any kind, MEASURED), and `Oxpd1OnboardingDevice(` occurs in the added lines only inside `tests/` (no caller in `src`).
   - (4) `words.py` over the two changed files and the commit message: `WORDS: clean (3 files)`.
   - (5) B-number (`B2[0-9]{3}`) and seat id (`X1[0-9]{2}`) counts 0 over the added lines and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2404_` and `_X172_` FIRE (the drafter's run: 0, 0, control 2).
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit B2388B Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; its subject is 186 characters, MEASURED `len`). Its text, whole:
     ```
OXPd onboarding cells: each refusal of the agent listing's shape rule and the CA and button bounds get a cell; the stub lists a registered agent record whole and its CA store as PEM text

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE new row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2404/x172-onboarding-followup` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with `--total <S2's + 14>` and every other S2 number unchanged, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-02_B2404_X172_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2404-X172: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | GREEN AT THE HEAD | THE CHANGED FILES (every new cell by `grep -n`) | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2404-X172: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2404-X172: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (five programs, `x172_lane.py`, `files/x172/`, `mutants_x172.json`, `message.txt`, `heavy.py`); the origin; S2's numbers and blobs | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the gate verdict | Step 1's clone; the briefs folder |
| 3 | the clone restored and built; `x172_lane.py` | Step 1 |
| 4 | the green tree; `mutants_c3.py`, `mutants_x172.json`, `<lane>/keep` (empty) | Steps 3, 1 |
| 5 | the green tree, every mutant undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Onboarding binding cells: each refusal of the agent listing's shape rule (an attribute or text in the result, an id nested below its record, an id holding an element) and the 64-entry bound of the CA and button listings now has a cell, each with a control row, each turned red by reverting that refusal alone. The loopback stub now lists an agent record as the writer registered it and its CA store as base64 of PEM text, as HP's description says (DER under a switch); a cell reads back the registered record. No product code changed and no device was touched.
- **Still open, not this lane's:** the CDATA half of the text refusal cannot be reached through the client, whose mask turns CDATA into plain text (a white-space CDATA section reads as white space); how a real device lists agent records and its CA store; the caller that wires the binding to a device (it needs the product owner's word); the read back on a stopped undo (owed item 229).

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (2 test files) and the 8 `MUTANT` lines with their logs, and `x172_lane.py check`'s line. Ask:
  - whether each new cell's refused row differs from its control row in the refused part only, and whether each mutant reverts exactly one refusal;
  - whether the stub's agent echo is the writer's register body as HP's schema types it (not invented), and its PEM form HP's description;
  - whether QB01's wire-form assertion can pass with a stub that sends DER (row `mStubAlwaysDer`);
  - whether any `src` byte, lock, csproj or other test file changed, and whether anything adds a caller.

  Plus the hosted run on both legs. CodeQL: the pull request's own run (test files only).
- **Landing order:** no shared path with X170 or X171; lands alone, in any order after BASE (an X170 landing in the three adapter files named in SHARED FILES AND MAIN re-runs Steps 3 to 5 first).
- **OUTSIDE (i)** is a product question for a later lane if wanted (the binding's CDATA clause, or the mask's flattening).

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/x172_lane.py`, `<src>/mutants_c3.py`, `<src>/mutants_x172.json` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's blobs differ from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X172` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2404/x172*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY`, line 244), with its names changed to `<lane>` and `'B2404 seat X172'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>`;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 150 in all (about 29 jobs, DERIVED: Step 1 3, Step 3 3, Step 4 16 + 2, Step 5 5);
- one simple command per shell call;
- a long run (the whole solution, the mutant run, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic.** **No history.md entry, even at wrap: STATUS only.** **Every WORKING clock from `date` in the same command.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion or a mutant row is never changed by you.** **No invented fact:** every statement about HP's device, .NET or xunit carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant, no caller.**

## HOLDS
- No path outside the property. No file added, deleted or renamed. No landed test file but the two changed. No product statement changed in the commit.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`. No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No new test `Timeout`, retry, sleep, platform condition or environment switch. No reflection.
- A mutant edit is never committed. `mutants_c3.py` and its rows never sit inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No selector: every run that counts for READY is the executable whole or the whole solution.** No git identity override.
- No real or real-looking address, id, name or token.
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: the seat's model and gate.** Default: Opus (project `CLAUDE.md:7`; the commission), ONE G2 gate, round 1 of 2. Alternative: no gate (G3); cost: nobody reads the mutant logs against the findings.
- **Q2: one cell per refusal (D1).** Default: QB14 to QB19, each a refused row and a control row. Alternative: six more rows in QB02 (the gate's own HOW); cost: the eight mutants would all name QB02, so a red could not say which refusal it proves.
- **Q3: the stub's agent echo (D3).** Default: a registered record is listed back whole; a seeded one id-only. Alternative: always the whole record (seeded ones too); cost: QB01 and QB09 would need a record built in the test, more frozen lines and no gain.
- **Q4: PEM by default (D4).** Default: PEM, DER by `ExportAsDer`, as the landed adapter stub. Alternative: a theory row per form in every CA cell; cost: QB07 and QB11 doubled.
- **Q5: a red of ANOTHER cell in a whole run (Steps 1, 3, 5).** Default: kit B2388A's ANSWER-1 rule (RELAYED): a `Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line is RECORDED (verbatim, run label, load, clock), not a STOP; any other red, and ANY red in `Datasec.Suite.Onboarding.Tests`, is a STOP; on the hosted run every red is a STOP. Alternative: every red is a STOP.
- **Q6: names and window.** Default: `X172`, `b2404-x172`, `b2404/x172-onboarding-followup`, pane `Datasec/OXPd2-X172`; READY at Step 0 + 210, push by Step 0 + 180. It may run beside X170 and X171 (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether the binding's CDATA clause, or the mask that makes it unreachable, should change (OUTSIDE (i)).
2. Whether to land this before or after X170 and X171 (no shared path; either order, with the re-run rule of SHARED FILES AND MAIN).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 00:16 AEDT 2026-12-02 by Tuesday s356. Read whole with the Read tool (297 lines, one call) and the drafter's final report; the eight tool sha256 prefixes of THE TOOLS re-printed equal (6dc83945, 969fe376, ee322803, 6f932dc5, 08e43be7, 30efac36, 0ce94bc1, 1516438c); the FACTS-2 pointers of Oxpd1OnboardingDevice.cs re-printed at e83e3bdd by gh api raw (:14 MaxListed = 64, :53 CA bound, :62 button bound, :110 attribute and text refusal, :131 id rule, :143 OnlyWhiteSpaceText). Named limit accepted: the frozen C# was never compiled; a compile error is STOPPED: NEEDS TUESDAY (the kit's own rule), never an edit.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `e83e3bdd`: 3910, 969, 4, 21, 121, 121, 40, 41); the blob ids of the two owned files and `Oxpd1OnboardingDevice.cs`; open pull requests; `matching-refs/heads/b2404`; the FACTS-2 pointers re-printed at BASE): main e83e3bdd4432a111e75896474a7f0b6122b4bf05 (gh api -X GET at the stamp). Its hosted numbers, Tuesday's own run (fleet/state/s355/main_e83e3bdd/hosted3.out, HOSTED PASS): --total 3910 --rules 969 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 40 --guard-windows 41 --hardened-scan. Blobs at BASE: OnboardingBindingTests.cs 674be6caf73e86c5d7d0600a70ac00a6b740a698, OnboardingStubDevice.cs b8e3986ab01cafaa6fbeb070b384dcbe17bc2929, Oxpd1OnboardingDevice.cs c9d1332309f862cf55567501094df51d93277fbf (each equal to the OWNED PATHS table). Open pull requests 0; matching-refs heads/b2404 0.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one: X170 and X171 by name; `<lane>` absent; `heavy-slots`): live OXPd2 panes: Datasec/OXPd2-R373 only (a records seat writing CLARIFICATIONS.md, BACKLOG.md and history.md in the project folder, no code path, no build: ALLOWED beside). X170 (Datasec/OXPd2-X170) and X171 (Datasec/OXPd2-X171) are allowed beside when they launch (kits drafting at the stamp). <lane> absent (ls of .tools/*x172* found none). heavy-slots holds 2 and a line feed (od -c).
- (S4) Q-ANSWERS (Q1 to Q6): Q1 Opus, one G2 gate, round 1 of 2; Q2 one cell per refusal (QB14 to QB19); Q3 a registered record listed back whole, a seeded one id-only; Q4 PEM by default, DER by ExportAsDer; Q5 the kit's default (B2388A ANSWER-1 rule: a Server.Tests 120 s stall with CELL-WATCH 'step start' is recorded; any other red and any red in Onboarding.Tests is a STOP; every hosted red is a STOP); Q6 names and window as written. Each is Tuesday's call as coordinator.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): launch now; load1 2.64 at the stamp (uptime); live seats beside: Datasec/OXPd2-R373 and Datasec/NexusAI-N206 (a different project and lock); no waiter queued.
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level; both variables inside the quotes): no port block of its own (the stub binds 127.0.0.1:0). Level opus, model claude-opus-5-5 (project CLAUDE.md:7); BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 210; push by Step 0 + 180; hard stop Step 0 + 240): latest start 01:00 AEDT 2026-12-02; READY by Step 0 + 210 minutes, push by Step 0 + 180, hard stop Step 0 + 240 minutes.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit X169's S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (runner v3, copied by Tuesday with cp -n from fleet/state/s355/d2398/seat-tools/heavy.py into <src>/heavy.py and re-hashed there).

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X172 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2404_SEAT-X172_oxpd2-onboarding-followup-b2392.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X172` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-02_B2404_X172_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s356 at 00:16 (Read tool, one call, 297 lines).
