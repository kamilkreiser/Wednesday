From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is commission B2412, lane B: the follow-up of the card path's G1 gate (B2399, pull request 113, squash `c1c65984`), findings F2 and F3 (b) and (c) only, as ONE test-only commit.** Every file, folder and branch of yours carries `X174`, `x174` or `b2412b-x174`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting; **NEVER RUN** = a STOP-severity check nobody has run on a real output of this lane (a failure you can trace to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend). Drafted 2026-12-02 by a read-only drafter (Opus) for Tuesday s357 (commission B2412, lane B); the drafter's `date` before writing printed `Wed  2 Dec 2026 04:23:44 AEDT`. **A TEST-ONLY lane: one commit on a NEW branch `b2412b/x174-card-path-followup` cut from `main` (BASE, Stamp S2), replacing TWO landed test files whole (`tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/CardDecodeTests.cs` and `FakeCardReader.cs`). No `src/` file, no README, no csproj, no lock file changes.** **BASE is PREDICTED:** `main` `ccaa11e278bd0f64c3bcbdf6a255edee5a446430` (pull request 117 landed on `a8a07d6a`, Server paths only), read by `gh api -X GET commits/main` at 04:20:08 (MEASURED; open pull requests 0); Stamp S2 re-prints it.

## BLUF
1. **F2 (the gate's LOW-MEDIUM): no cell sent an `OwnedAccessoryEvent` through `Oxpd1CardReportHandler`.** Deleting the one product line `decoder.Observe(ownedAccessoryEvent);` (`src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CardReportHandler.cs:46` at BASE, MEASURED `grep -n -F`) left every landed cell green (gate B2399 F2, RELAYED). **New cell CD13**, the shape of the gate's HOW: through `CardRig`, the first half of tap A at ordinal 1, then an `OwnedAccessoryEvent` callback `ContextRevoked` with the issued credential, then the rest at ordinal 2: sink empty, `Decoder.Readers` 0. A control row `ContextResent` differs in the event code only and must give the card. Red-proved by deleting that line (`mHandlerNoObserve`).
2. **F3 (b): ordinal vs ordinal-ignore-case contexts.** **New cell CD14**: the rest of tap A at ordinal 2 under a server context id that differs from the open one in letter case only is not decoded and leaves the reader as it was (row `case`); the control row `exact` sends the rest under the open id only. Red-proved by `StringComparison.Ordinal` -> `OrdinalIgnoreCase` at `Oxpd1CardDecoder.cs:81` (`mContextIgnoreCase`).
3. **F3 (c): the handler hands every read of one event, in order.** **New cell CD15**: through `CardRig`, tap A's first half at ordinal 1, the whole tap B at ordinal 3 (held), then tap A's rest at ordinal 2: that ONE event finishes two reads, and the sink must take tap A's card, then tap B's. Red-proved by the two edits the gate names: the handler hands only the first read (`mHandlerFirstOnly`), or the reads reversed (`mHandlerReversed`), each at handler `:37`.
4. **F1 (MEDIUM, the decoder's scope) is NOT this lane's** and this kit changes no README: the scope (per decoder instance; nothing but `ContextCreated`/`ContextRevoked` for the exact key frees a held reader) is the host slice's to choose and to state, and the project already records it as owed item 258, "a requirement on the host slice" (records pass B2401's STATUS, RELAYED). D4, Q4.
5. **Size (DERIVED, counted by program):** 2 files replaced, 5 new test cases (4 `[InlineData]` rows + 1 `[Fact]`), 4 frozen mutants. **No caller is wired, no device is touched: every callback is the in-memory rig's.** Predicted: the Agents.Tests executable `Total: 182` (BASE 177 + 5); hosted head total = S2's total + 5 on both legs, everything else equal to S2.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2412b-x174/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2412b/x174-card-path-followup` cut at Step 1. Lane folder `<project>/.tools/b2412b-x174` (`<lane>`; absent at drafting: a listing of `<project>/.tools/` held 0 names with `x174`, control `x172` 1, MEASURED). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412B/seat-tools/` (READ and COPY only). **Port block: none of its own** (every cell hands the endpoint a stream in memory; `CardDecodeTests.cs` summary, MEASURED by reading at BASE).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2412b/x174-card-path-followup`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of a frozen file by hand (only `x174_lane.py` writes them; only `mutants_c3.py` edits `Oxpd1CardReportHandler.cs` or `Oxpd1CardDecoder.cs` for a mutant and undoes it); change any `src/**` file in a commit (the README included); change a csproj, a `packages.lock.json`, `CardFakes.cs` or `AccessoriesCallbackTests.cs`; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Teams/**` or `tests/Datasec.Suite.Teams.Tests/**` (seat X173), `src/Datasec.Suite.Mailflow/**` or `tests/Datasec.Suite.Mailflow.Tests/**` (seat X175), `src/Datasec.Suite.Server/**` or `tests/Datasec.Suite.Server.Tests/**` (pull request 117, landed), `src/Datasec.Suite.Adapters.Oxpd1/**` or `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**`, `src/Datasec.Suite.Cards/**`, `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; **add a caller of `Oxpd1CardDecoder` or `Oxpd1CardReportHandler` outside `tests/`, wire the card path to a host route, the Server, the lab or any device**; connect to any printer, reader, device, tenant or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every key, id, serial number, context id, password and report in the cells is SYNTHETIC.**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`) and the commission's "Seat runs on Opus". **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`; the mechanism is gate B2399's F2 and F3; the same row puts Opus 5.5 first "if the follow-up's mechanism sits on a G1 surface", and the card path is a sign-in surface). **Round count: this lane is new (PRIOR WORK); round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`: its last six entries whole. 4. The headers of THE TOOLS (`sed -n 1,40p`), and `x174_lane.py`, `mutants_c3.py` and `mutants_x174.json` WHOLE. 5. In `<clone>` at BASE: `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CardDecoder.cs` and `Oxpd1CardReportHandler.cs` WHOLE; `Accessories/README.md` lines 48 to 89; `Oxpd1CheckedAccessoriesEndpoint.cs` lines 160 to 300; `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/CardDecodeTests.cs`, `FakeCardReader.cs` and `CardFakes.cs` WHOLE; `AccessoriesCallbackTests.cs` lines 40 to 60, 135 to 150 and 215 to 230 (every caller of `FakeCardReader.OwnedEvent`); `src/Datasec.Suite.Cards/CardReadAssembler.cs` lines 160 to 240 and 394 to 470 (`Accept`, `Deliver`, `Drain`) and `KeyboardRoutine.cs` WHOLE. 6. Each frozen file's diff against BASE (`diff -u`), BEFORE Step 3. 7. Gate B2399's verdict (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2399_verify/VERDICT.md`, its F1 to F3 and FOR RECORDS.
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane** is the coordinator's: commission B2412 (RELAYED): "B / X174: card path, review B2399 (... PR 113, squash c1c65984). F2 (LOW-MEDIUM): one cell sending an `OwnedAccessoryEvent` (`ContextRevoked`) through `Oxpd1CardReportHandler` by `CardRig`, exactly the shape the review's HOW gives, red-proved by deleting `decoder.Observe(ownedAccessoryEvent);` (handler line 46 at the reviewed head; re-read the line at BASE). F3 (b) and (c) only: a cell each (ordinal vs ordinal-ignore-case contexts; the handler hands every read of an event in order), each red-proved by its mutant. F1 (MEDIUM, the decoder's scope) is owed to the HOST slice and is NOT this lane".
- **The gate's HOW for F2** (`2026-12-01_B2399_verify/VERDICT.md`, RELAYED): "one cell in the next slice (or a small follow-up): through `CardRig`, HALF ord 1, then an `OwnedAccessoryEvent` `ContextRevoked` callback with the issued credential, then REST ord 2: sink empty, `Decoder.Readers` 0."
- **The gate's F3 (b) and (c)** (RELAYED): "(b) `StringComparison.Ordinal` -> `OrdinalIgnoreCase` at `:81` (contexts differing only in case treated as one); (c) the handler handing only the first read, or the reads reversed, at handler `:37-40` (CD11 yields one read per event)".
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **Every choice inside this lane (D1 to D5, Q1 to Q6) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1: CD13 is a `[Theory]` of the gate's row (`ContextRevoked`) and ONE control row (`ContextResent`)** that differs in the event code only and must give the card, so the revoked row cannot be green because the rig never opened the reader. Both rows also assert the reader was held (`Readers` 1) and the sink empty after the first half.
- **D2 (Q2): `FakeCardReader.OwnedEvent` gains two optional parameters, `vendor` and `product`, after its three, defaulting to the file's own reader** (the form `HidEvent` already has). The landed owned event names reader 2049:4660, which the cards library does not decode, so a revoke of THAT reader cannot forget a reader that decodes tap A (3111:15354). Every landed caller passes `code`, `server` and `context` only (MEASURED `grep -c -i 'FakeCardReader.OwnedEvent('` over `AccessoriesCallbackTests.cs`: 10 calls, the only file that calls it; read by line: none passes a third argument by position), so each keeps its bytes on the wire (DERIVED).
- **D3: CD15 makes one event finish two reads by the library's hold**, never by a second card in one event: the keyboard routine drops every step after the one that holds Enter (`KeyboardRoutine.cs:64-68`, MEASURED by reading), so one event gives at most one read of its own; a held later event is delivered in the same `Accept` by `Drain` (`CardReadAssembler.cs:446`, MEASURED `grep -n`), the shape CD02 `reversed` already proves at the decoder.
- **D4 (Q4): no README line.** F1's statement of scope belongs to the host slice (owed item 258); this commit changes no `src/` byte, which keeps it test-only and G2.
- **D5: the files are frozen whole** (two `M` rows of `x174_lane.py`: each BASE blob id is checked before the write), so no seat judgement enters a cell; the mutants are frozen in `mutants_x174.json`.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 2 rows, both `M`, both under `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`, their bytes equal to their MANIFEST sha256: **`python3 -I '<lane>/gate/x174_lane.py' x174 check '<clone>' <BASE>` prints `CHECK x174: PASS (2 files)`** (MEASURED on the drafter's rig, THE TOOLS). No file is added, deleted or renamed. At least these shapes break the property: any `src/**` path (the README included), any lock file, any csproj, a third test file. Any other shape: prove it meets the property or STOP.
| Path | Status | blob at BASE | sha256 of the frozen file |
|---|---|---|---|
| `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/CardDecodeTests.cs` | M | `39fb7a62ebbcb2fcb18e255b02528e801cce3463` | `596e97d092904dce0fea2a4f4969b02ec6bbb258ca76b4576a826f1cee328648` |
| `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/FakeCardReader.cs` | M | `b8f4fcb89a62de630f4cbc8ec5c705cf17e49f18` | `d7c72317bf0cb9b35b497b2145ff12f871e1b63ece6249ba959f70ff7e7eafd8` |

**Touched and restored, never committed:** `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CardReportHandler.cs` (blob at BASE `71a2b7b5aa51241c7c6d24f5e5d49130934551d6`, sha256 `cbe2be2425623528547f63fffbf6c359c1d028e8ed4702fb3563be22c7382d67`) and `Oxpd1CardDecoder.cs` (blob `6e2db99fcf99051154775dda495171d70bd928bd`, sha256 `eb65de8db42e51d17ccd3d3072416685bc2defe3832672d3df5600de568b4da0`), by `mutants_c3.py` only, each edit undone with `equal True`.
**The partition from both sides** (MEASURED by a program over the recursive tree of `ccaa11e2`, `truncated False`, 972 blobs; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412B/tools/partition.py`, output `partition_out.txt` beside it; every folder is matched WITH its trailing slash, so `src/Datasec.Suite.Adapters.Oxpd1/` never matches `src/Datasec.Suite.Adapters.Oxpd1.Agents/`, a control the program prints):
- **Seat X173 (lane A)** owns `src/Datasec.Suite.Teams/` and `tests/Datasec.Suite.Teams.Tests/` (from `pulls/112/files`, MEASURED; 22 blobs): overlap with the owned paths 0, with the mutant-touched paths 0; control: a planted `src/Datasec.Suite.Teams/Planted.cs` counts 1. **Allowed beside.**
- **Seat X175 (lane C)** owns `src/Datasec.Suite.Mailflow/` and `tests/Datasec.Suite.Mailflow.Tests/` (from `pulls/111/files`; 19 blobs): overlap 0, 0; control 1. **Allowed beside.**
- **Not owned by any lane:** `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/` (pull request 117, landed as `ccaa11e2`; 49 blobs), `src/Datasec.Suite.Adapters.Oxpd1/` and its tests (32 blobs), the shared set: overlap 0, 0; controls 1 each.
- **This lane, seen from them:** its folders `src/Datasec.Suite.Adapters.Oxpd1.Agents/` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/` (from `pulls/113/files`; 25 blobs); it CHANGES only the two test files above. The program printed `overlaps total: 0`.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, any README, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any `src/**` file, any lock file, any csproj.
- **BASE is `main` as Stamp S2 names it.** At Step 1, the blobs of the two owned files and of the two mutant-touched files at BASE must equal the values above, or STOP (`STOPPED: NEEDS TUESDAY <path> moved`). `main` moved from `a8a07d6a` to `ccaa11e2` during drafting by pull request 117 only (`compare/a8a07d6a...ccaa11e2`: ahead 1, 9 files, every one under a Server folder, MEASURED); the four blobs are equal at both (MEASURED over both trees).
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Adapters.Oxpd1.Agents/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/**` or `src/Datasec.Suite.Cards/**` is a STOP. Any other landing (lanes A and C, a Server follow-up): name it in STATUS and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: `check` against the new BASE, `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `a8a07d6a`, unchanged by pull request 117, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step (`:49` linux, `dotnet test -c Release --no-build` under a `timeout` bound with diagnostics; `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The hosted numbers of `main` `a8a07d6a`** (RELAYED: Tuesday's `hosted3.py` re-run, `fleet/state/s357/main_a8a07d6a_r2/hosted3.out`, read by the drafter; its last line reads FAIL only because every job was attempt 2): `total: 3932` on both legs, `succeeded: 3928` (linux) and `3911` (windows), `skipped: 4` and `skipped: 21`, `GUARD: clean (40 files)` and `(41 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (970 files)`. **The hosted numbers of `ccaa11e2` were still running at drafting** (Tuesday's `fleet/state/s357/main_ccaa11e2/hosted3.out`): S2 names them. **Your head's numbers (PREDICTED):** total S2's + 5 on both legs, succeeded S2's + 5 on each, every other number equal to S2's.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 04:15 to 04:22): `commits/main` = `ccaa11e278bd0f64c3bcbdf6a255edee5a446430` (one parent, `a8a07d6a`); open pull requests 0; the recursive tree holds 972 blobs; `matching-refs/heads/b2412` 0 rows; no `.tools/*x174*` folder; pull request 113 merged as `c1c65984848990c01ab3af398681314816b911ce` (head `404719b1`), its 10 files; `compare/c1c65984...ccaa11e2`: ahead 5, 24 files, 0 of them under an Agents folder (MEASURED `grep -c -i`; control: 10 under a Server folder). Repository `.private` and `.permissions.push` both `true`.
2. **The product lines at BASE** (MEASURED `grep -n -F` over the tarball of `a8a07d6a`, the blobs equal at `ccaa11e2`): `Oxpd1CardReportHandler.cs:46` `decoder.Observe(ownedAccessoryEvent);`; `:37` `foreach (Oxpd1CardRead read in reads)`; `Oxpd1CardDecoder.cs:81` the context comparison with `StringComparison.Ordinal`; `:133` `readers.Remove(` in `Observe`; `CardReadAssembler.cs:446` `Drain`; `KeyboardRoutine.cs:64` the comment that drops every step after Enter.
3. **The owned-event reader** (MEASURED by reading): `FakeCardReader.OwnedEvent` at BASE writes `VendorId` "2049" and `ProductId` "4660" always (`FakeCardReader.cs:88` and `:89`); CD06 shows that reader decodes nothing (`ReaderNotEnabled`). The endpoint reads an owned event's device key from the credential, never from the body (`Oxpd1CheckedAccessoriesEndpoint.cs:266`, `ReadOwnedAccessory(device, element)`), as it does for a report event, so CD13's revoke names the reader the first half opened (DERIVED).
4. **The cell census** (MEASURED, indented pattern, column-1 count 0 each, over `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/` without `bin`/`obj`): at BASE 8 `.cs` files, `[Fact` 24, `[Theory` 25, `[InlineData` 153, cases 177; at the head (the frozen files in place) 8 files, `[Fact` 25, `[Theory` 27, `[InlineData` 157, cases 182. The landed Agents.Tests executable printed `Total: 177` at PR 113's head (seat X166's STATUS `s3-agents-exe1`, RELAYED; no Agents path changed since, FACTS 1), equal to the census: so the head's is PREDICTED `Total: 182`. **New cases: 4 rows + 1 fact = 5** (CD13 two rows, CD14 two rows, CD15).
5. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5.
6. **The machine at drafting** (MEASURED 04:21): `LC_ALL=C uptime` load averages `4.42 2.78 3.84`; `heavy-slots` holds `2` and a line feed (`od -c`); 747 GiB free (`df -g`).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Pull request 113 (seat X166, kit B2390A), squash `c1c65984` | the decoder, the handler, CD01 to CD12, `CardRig`, 11 mutants | READ; two test files change only by the frozen files |
| Gate B2399 F2, F3 (b) and (c), FOR RECORDS | the gaps | closed by this lane (F1, F3 (a) (d) (e), F4, F5: not this lane's) |
| Records pass B2401 (owed items 255 and 258) | F2 recorded as owed item 255; F1 as owed item 258, on the host slice | READ; this lane closes the revoke-path cell of item 255 |
| Kit X172 (B2404, landed as pull request 115) with its ANSWER-1, and kit X169 (B2398) | the form, the lane tool and four tools | `x172_lane.py` reshaped as `x174_lane.py`; four tools and `mutants_c3.py` byte for byte |
| Seat X166's `mutants_x166.json` (`<project>/.tools/b2390-x166/gate/`) | the suite block of this test project (cells CD01 to CD12 only) | its form kept; cells extended to CD15 |

**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2412` must list no `b2412b/x174` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'CD13_' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F 'CD12_' HEAD -- tests` prints 1 for `CardDecodeTests.cs`).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE
**None.** No `src/` byte changes in the commit.

## THE CHANGED FILES (FROZEN in `<src>/files/x174/tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`)
Each is BASE's blob with edits only (MEASURED `diff -u` at drafting): `CardDecodeTests.cs` `+90 -1` lines, `FakeCardReader.cs` `+5 -4` lines (lines starting `+`/`-` without a second sign); on the rig `git diff --stat` printed `2 files changed, 107 insertions(+), 5 deletions(-)`. Read both diffs WHOLE (READ WHOLE item 6). Every name below by `grep -n` over the frozen file (MEASURED).
**`FakeCardReader.cs`:** `OwnedEvent` (`:84`) takes `string vendor = VendorId, string product = ProductId` after `context`, and writes them where it wrote the constants; its summary says so. Nothing else changes.
**`CardDecodeTests.cs`:** the class summary names CD01 to CD15; a constant `S1Upper` (`:23`, the open context id in capitals); CD13 (`:315`), CD14 (`:351`), CD15 (`:373`); two helpers `HidCallback` (`:425`) and `OwnedCallback` (`:429`) that build a callback of `FakeCardReader`'s form for reader 3111:15354 under S1, as the landed `TapCallback` does.

| Cell | Rows | Arrangement (every callback through `CardRig`, or the decoder alone) | Must assert |
|---|---|---|---|
| CD13 | `ContextRevoked`, `ContextResent` | rig: tap A's first 7 reports at ordinal 1; an owned event of the row's code for reader 3111:15354; tap A's rest at ordinal 2; every callback with the issued credential | all three replies 202; after the first half the sink empty and `Readers` 1; revoked: `Readers` 0 and the sink empty; resent: `Readers` 1 and ONE card of tap A |
| CD14 | `case`, `exact` | decoder: tap A's first half at ordinal 1 under S1; row `case` then sends the rest at ordinal 2 under `S1Upper`; both rows then send the rest at ordinal 2 under S1 | `case`: the `S1Upper` rest gives nothing and `Readers` stays 1; both: the S1 rest gives ONE card of tap A |
| CD15 | `[Fact]` | rig: tap A's first half at ordinal 1; the whole tap B at ordinal 3; tap A's rest at ordinal 2 | the sink empty before the last event; three replies 202; the sink holds exactly two cards, tap A's then tap B's (`Assert.Collection`) |

**That is the drafter's reading: NOT COMPILED by the drafter (no build was run: a drafter holds no lock).** The compile of the frozen files and of each mutant's NEW text is YOUR Step 3a, before the first green run at the head; a compile error is `STOPPED: NEEDS TUESDAY <the compiler's line>` (never edit a frozen file or a row). The constructs are the landed file's own forms (`CardRig.SendAsync`, `Hid(..., server:)`, `[Theory]` with string rows, `Assert.Single`, `Assert.Empty`) plus `Assert.Collection` with two block lambdas (xunit v3, UNMEASURED in this project). `words.py` over the two frozen files and the message printed `WORDS: clean (3 files)` (MEASURED).

## THE MUTANTS (FROZEN in `<src>/mutants_x174.json`, run by `mutants_c3.py` unchanged; each ONE edit, applied, built, the executable run WHOLE, undone)
| Name | File | The edit (OLD -> NEW) | Expected red (at least) |
|---|---|---|---|
| `mHandlerNoObserve` | `Oxpd1CardReportHandler.cs` | the line `decoder.Observe(ownedAccessoryEvent);` deleted | `CardDecodeTests.CD13` |
| `mContextIgnoreCase` | `Oxpd1CardDecoder.cs` | `StringComparison.Ordinal)` -> `StringComparison.OrdinalIgnoreCase)` in the context comparison | `CardDecodeTests.CD14` |
| `mHandlerFirstOnly` | `Oxpd1CardReportHandler.cs` | `in reads)` -> `in reads.Take(1))` | `CardDecodeTests.CD15` |
| `mHandlerReversed` | `Oxpd1CardReportHandler.cs` | `in reads)` -> `in reads.Reverse())` | `CardDecodeTests.CD15` |

One suite, `Datasec.Suite.Adapters.Oxpd1.Agents.Tests` (prefix `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/`), its cells CD01 to CD15 only, as seat X166's suite listed CD01 to CD12. A mutant MATCHES when every expected cell is red and no red cell lies outside the suite's listed cells (the tool's rule): **a red in another class of this test project is a DIFFER.** No row is expected to redden a landed cell (DERIVED: CD09 and CD10 call `decoder.Observe` directly; CD08's contexts differ in more than letter case; CD11 and CD12 give one read per event). `--list` printed `LIST: 4 mutants, 1 suites, 15 cells` (MEASURED). **The run's last line must read `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`** (PREDICTED). A row that does not MATCH is `STOPPED: NEEDS TUESDAY <row> <its MUTANT line>`; you change no row and no cell.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) an owned accessory event that reaches the endpoint with the device's credential reaches the decoder through the handler, and a revoke forgets the reader end to end;
- (P2) server context ids are compared by ordinal: ids that differ in letter case only are two contexts;
- (P3) the handler hands every read one event finished to the sink, in the decoder's order;
- (P4) no product byte, no other test file, no lock and no file outside THE OWNED PATHS changes; no caller is added; no device is touched.

**At least these shapes;** any other you meet: name it in STATUS with its mutant or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) gate B2399's F1, the decoder's scope (per decoder instance; idle states never freed): owed item 258, the host slice's;
- (ii) its F3 (a) (`state is null &&` at `:88`), (d) (the constructor's guards and `Observe`'s undefined-code throw) and (e) (the `selection` passed at `:93`): not this lane's;
- (iii) its F4 (a sink that throws part-way through one event's reads drops the rest) and F5 (the card string on public properties): the host sink slice's;
- (iv) `ContextCreated` through the handler: the handler passes every code to the same `Observe` call, so CD13's revoked row proves the path for it; CD09 proves the decoder's answer to each code (DERIVED);
- (v) how a real device sends an owned accessory event, numbers its ordinals, or cases its server context ids: UNMEASURED until a device run with the product owner's word.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Green on BASE and at the head (Steps 1, 3):** the Agents.Tests executable whole `Failed: 0` (`Total: 177` at BASE, `Total: 182` at the head, PREDICTED); the whole solution `failed: 0`. A red CD cell at the head is a STOP; any other red is judged under Q5.
- **Forced red (Step 4):** THE MUTANTS; a DIFFER is a STOP.
- **No cell is vacuous:** CD13 and CD14 each carry a control row that must give the card; CD13 asserts the reader was held before the owned event; CD15 asserts the sink empty before its last event.
- **Selectors: NONE.** Print every run's `Total:` line; a total of 0 is a STOP.

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412B/seat-tools/`. Four programs (`clone.py`, `hosted3.py`, `run_step.py`, `words.py`) and `mutants_c3.py` were copied by the drafter from kit X172's tools (`cp -n`; `cmp` equal, MEASURED); `x174_lane.py` is kit X172's `x172_lane.py` with its docstring usage lines and MANIFEST changed (MEASURED `diff`: hunks `2c2`, `5,8c5,8`, `10c10`, `31,33c31,33` only, the same hunks as X172's own reshaping); `files/x174/`, `mutants_x174.json` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
6b59bb08a07b1c7ad1da90a32ceb78da07a39f1fc357b744ca243d0e715129bc  x174_lane.py
f222c65d2d44e46979a276a0f9966835cc21b7bf7496c548396c6cf9fabd70e3  mutants_x174.json
473a646a2515e012094e424f2b5bac5faff5d9301097e9e7639e25f4ef55dd93  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`x174_lane.py --self` must print last `SELF: 2 of 2 equal`** (MEASURED). **Each tool's real-input path, as the drafter RAN it** (MEASURED, on a scratch git repository `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412B/rig` holding BASE's blobs of the two owned files and the two mutant-touched files, committed once; logs `lane_runs.txt` and `mutant_runs.txt` beside it):
- `x174_lane.py x174 apply ... --dry-run` printed `DRY-RUN x174: 0 would be added, 2 would be replaced`; the apply printed `APPLIED x174: 0 added, 2 replaced, 2 in the manifest`; `check` printed `CHECK x174: PASS (2 files)`.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK x174: FAIL 2`; a second `apply` printed `APPLY x174: REFUSED 3`; `check-range` of BASE against BASE printed `CHECK x174: FAIL 2`.
- `mutants_c3.py mutants_x174.json --list` printed `LIST: 4 mutants, 1 suites, 15 cells`. After the lane's apply, `apply` and `undo` of EACH of the 4 rows RAN on real input: each printed `MUTANT <name> applied: ...` (its OLD text found once) and `MUTANT <name> undone: ... equal True`; a repeated `apply` of `mHandlerReversed` was refused (rc 1: its keep folder exists); `check` after the 4 undos printed `CHECK x174: PASS (2 files)`. **The tool's `run` (build and executable per row) is NOT RUN by this drafter**; it ran in seat X166's lane on this test project (`MUTANTS: 11 of 11 MATCH, 11 of 11 undone equal`, RELAYED from its STATUS).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit X172's lane (RELAYED).
- **The working-directory form:** every tool takes ABSOLUTE paths; the only relative paths are the ones `heavy.py` and `mutants_c3.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, which for EVERY job of this lane is `<clone>`.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-02_B2412B_X174_STATUS.md`.
   - FIRST line `PROGRESS B2412B-X174: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-02_B2412B_X174_oxpd2-card-path-followup-b2399.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 180 minutes; the branch push by Step 0 + 150, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step, **its clock printed by `date` in the same command that writes it.** STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup:**
   - `<lane>/{logs,scratch,keep,keep-compile,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `x174_lane.py --self`: `SELF: 2 of 2 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`. `mutants_c3.py '<lane>/gate/mutants_x174.json' --list`: last line `LIST: 4 mutants, 1 suites, 15 cells`, or STOP.
   - The toolchain (FACTS 5). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The blobs of the two owned files and of the two mutant-touched files at BASE must equal the values above, or STOP.**
   - `switch -c b2412b/x174-card-path-followup`.
   - **BASE's hosted run:** S2 names it; run your own `hosted3.py` only if S2's BASE differs or S2 says Tuesday's run of it did not PASS.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the Agents.Tests executable whole (`<clone>/tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/bin/Release/net10.0/Datasec.Suite.Adapters.Oxpd1.Agents.Tests -noColor`; print its `Total:` and `Failed:`; PREDICTED `Total: 177`).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK x174: PASS (2 files)`; the Agents.Tests `Total:` equal to BASE's + 5 with `Failed: 0`; `failed: 0`; `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`; `RULES: clean (<S2's rules> files)`; `HOSTED <sha40>: PASS` with total S2's + 5.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 to 7). Write `<lane>/scratch/reading.md`: each FACTS-2 and FACTS-3 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); the `ci.yml` lines. **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN AT THE HEAD.**
   - `x174_lane.py x174 apply '<clone>' --dry-run`: last line `DRY-RUN x174: 0 would be added, 2 would be replaced`.
   - `x174_lane.py x174 apply '<clone>'`: last line `APPLIED x174: 0 added, 2 replaced, 2 in the manifest`.
   - `git diff --stat` prints `2 files changed, 107 insertions(+), 5 deletions(-)`; `git status --porcelain` lists exactly the two `M` rows.
   - **3a. COMPILE ONCE, before the first green run** (the frozen files, then each mutant's NEW text, ONE at a time): the HEAVY build of the solution (`0 Warning(s)`, `0 Error(s)`). Then for each of the 4 rows in order: `mutants_c3.py '<lane>/gate/mutants_x174.json' '<clone>' '<lane>/keep-compile' apply <name>`; ONE heavy job `mc-<name>` running `dotnet build tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests.csproj -c Release --no-restore -p:NuGetAudit=false` (the run's own build line) in `<clone>`; `... '<lane>/keep-compile' undo <name>` (must print `equal True`, also after a failed build). **`keep-compile` is a separate folder on purpose: `mutants_c3.py` refuses an `apply` whose keep folder already holds the row, so Step 4 needs `<lane>/keep` empty.** A compile error (of a frozen file or of any row) is `STOPPED: NEEDS TUESDAY <row or file> <the compiler's first error line>`, never your fix. After the four: `x174_lane.py x174 check '<clone>' <BASE>` prints `CHECK x174: PASS (2 files)` and the solution build once more (`0 Warning(s)`, `0 Error(s)`).
   - The Agents.Tests executable whole: `Failed: 0`, `Total:` equal to Step 1's + 5. The whole solution `failed: 0` with `TIMEOUT=1800`.
4. **THE MUTANTS:**
   - One `run` call (`mutants_c3.py '<lane>/gate/mutants_x174.json' '<clone>' '<lane>/keep' run '<lane>' 'B2412 seat X174'`), a background call. Its last line must read `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`. Copy each `MUTANT <name> |` line into STATUS, and for each the `[FAIL]` lines of its expected cell from `<lane>/logs/mt-<name>.log`.
   - Then `x174_lane.py x174 check '<clone>' <BASE>`: `CHECK x174: PASS (2 files)`; `git diff --stat` unchanged from Step 3; `git -C '<clone>' diff --stat -- src` prints nothing; the build and the Agents.Tests executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit X172 Step 5's form):
   - `git add` of exactly the two MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 2 `M` rows.
   - The locked restore with `CI=true`, every lock file equal to its blob at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines; they must equal S2's counts (DERIVED: no `src` byte changes).
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules> files)`.
6. **CHECKS before the commit:**
   - (1) `x174_lane.py x174 check '<clone>' <BASE>`: `CHECK x174: PASS (2 files)` (re-fire one control: `x174 check-range '<clone>' <BASE> <BASE>` must print `CHECK x174: FAIL 2`).
   - (2) `/usr/bin/grep -c -F 'public async Task CD13_' '<clone>/tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/CardDecodeTests.cs'` prints 1 (control: the same count over BASE's blob by `git show <BASE>:<path>` prints 0); `Task.Delay`, `Thread.Sleep` and `catch` counts over the added lines of `git diff <BASE>` print 0 (control: the same count over a scratch copy of the added lines with one planted line `Task.Delay(1)` prints 1; the drafter's counts over its added lines: 0, 0, 0, control 1, MEASURED).
   - (3) no host in the added lines (the drafter's count of `http` over its added lines: 0, MEASURED), and `Oxpd1CardReportHandler(` and `Oxpd1CardDecoder(` occur in the added lines only inside `tests/` (no caller in `src`).
   - (4) `words.py` over the two changed files and the commit message: `WORDS: clean (3 files)`.
   - (5) B-number (`B2[0-9]{3}`) and seat id (`X1[0-9]{2}`) counts 0 over the added lines and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2412_` and `_X174_` FIRE (the drafter's run: 0, 0, control 2).
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit X172 Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; its subject is 212 characters, MEASURED `len`). Its text, whole:
     ```
OXPd card path cells: an owned accessory event through the card handler reaches the decoder; server context ids that differ in letter case only are two contexts; the handler hands every read of one event in order

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE new row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2412b/x174-card-path-followup` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with `--total <S2's + 5>` and every other S2 number unchanged, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-02_B2412B_X174_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2412B-X174: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | GREEN AT THE HEAD (with COMPILE ONCE) | THE CHANGED FILES (every new cell by `grep -n`) | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | PRE-EXISTING REDS | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2412B-X174: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2412B-X174: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (five programs, `x174_lane.py`, `files/x174/`, `mutants_x174.json`, `message.txt`, `heavy.py`); the origin; S2's numbers and blobs | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the gate verdict | Step 1's clone; the briefs folder |
| 3 | the clone restored and built; `x174_lane.py`; `mutants_c3.py` and its rows; `<lane>/keep-compile` (empty) | Step 1 |
| 4 | the green tree; `mutants_c3.py`, `mutants_x174.json`, `<lane>/keep` (empty) | Steps 3, 1 |
| 5 | the green tree, every mutant undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Card path cells: an owned accessory event sent to the checked endpoint with the device's credential now reaches the decoder through the card handler, and a revoke forgets the reader end to end (a resent event does not); server context ids that differ in letter case only are proved two contexts; and one event that finishes two reads hands both to the sink in the decoder's order. Each cell turned red by its own single edit of the handler or the decoder. The test reader's owned event now takes a reader's vendor and product id. No product code changed and no device was touched.
- **Still open, not this lane's:** the decoder's scope (per decoder instance) and eviction of idle readers (owed item 258, the host slice); a sink that throws part-way through an event; the card string on public properties; the other single edits gate B2399 named in F3 (a), (d) and (e); how a real device sends owned accessory events.

## FOR TUESDAY
- **THE GATE BRIEF** (G2 on Opus 5.5, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (2 test files) and the 4 `MUTANT` lines with their logs, the COMPILE ONCE lines, and `x174_lane.py check`'s line. Ask:
  - whether CD13 is the shape of gate B2399's HOW (half, revoke callback with the issued credential, rest; sink empty, `Readers` 0), and whether its control row differs in the event code only;
  - whether CD14's `case` row can be green with an `OrdinalIgnoreCase` comparison (row `mContextIgnoreCase`);
  - whether CD15's last event really finishes two reads in ONE call of the handler (not two), so `mHandlerFirstOnly` and `mHandlerReversed` each redden it;
  - whether the new `FakeCardReader.OwnedEvent` parameters change any landed caller's bytes;
  - whether any `src` byte, lock, csproj or other test file changed, and whether anything adds a caller.

  Plus the hosted run on both legs. CodeQL: the pull request's own run (test files only).
- **Landing order:** no shared path with lanes A (X173) or C (X175); lands alone, in any order after BASE.
- **F1 README line (Q4):** default none here; the line belongs to the host slice with its choice of scope.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/x174_lane.py`, `<src>/mutants_c3.py`, `<src>/mutants_x174.json` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's blobs differ from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X174` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2412b/x174*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY`, line 244), with its names changed to `<lane>` and `'B2412 seat X174'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>`;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 150 in all (about 27 jobs, DERIVED: Step 1 3, Step 3 3 + 4 + 1, Step 4 8 + 2, Step 5 5, plus the whole-solution runs);
- one simple command per shell call;
- a long run (the whole solution, the mutant run, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every key, id and serial in a cell is synthetic.** **No history.md entry, even at wrap: STATUS only.** **Every WORKING clock from `date` in the same command.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion or a mutant row is never changed by you.** **No invented fact:** every statement about HP's device, .NET or xunit carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no reader, no tenant, no caller.**

## HOLDS
- No path outside the property. No file added, deleted or renamed. No landed test file but the two changed. No product statement changed in the commit (the README included).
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
- **Q1: the seat's model and gate.** Default: Opus (project `CLAUDE.md:7`; the commission), ONE G2 gate on Opus 5.5 (the card path is a sign-in surface), round 1 of 2. Alternative: G1; cost: a heavier gate for a test-only change whose mechanism gate B2399 already read.
- **Q2: the owned event's reader (D2).** Default: `FakeCardReader.OwnedEvent` gains `vendor` and `product` (optional, defaults unchanged). Alternative: build the owned callback inside `CardDecodeTests.cs` alone (a second copy of HP's element order); cost: two builders of one element that can drift apart.
- **Q3: CD13's control row (D1).** Default: `ContextResent` as the control. Alternative: the gate's row alone, as a `[Fact]`; cost: a green revoked row could not show the rig opened and kept the reader for a code that does not forget it.
- **Q4: F1's README line (D4).** Default: none in this lane (owed item 258, the host slice). Alternative: one Limits line in `Accessories/README.md` in the gate's words ("the bound is per decoder instance ... nothing frees a held reader" but a `ContextCreated`/`ContextRevoked` for that exact key); cost: a `src/` byte in a test-only lane, a re-cut of this kit (a third MANIFEST row), and a line the host slice will rewrite with its choice.
- **Q5: a red of ANOTHER cell in a LOCAL whole run (Steps 1, 3, 5).** Default (DRAFTER_RULES, both live classes by signature): RECORDED under `PRE-EXISTING REDS` (the cell, the row, the message line verbatim, the run label, load1, a clock by `date` in the same command), never a STOP and never re-run: **(247)** a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; **(204)** a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch. **A 204-class red is now NEWS** (pull request 116 landed the clock seam that should end it, commission B2412, RELAYED): record it, say so in FOR TUESDAY, and go on. ANY red in `Datasec.Suite.Adapters.Oxpd1.Agents.Tests`, and any other red, is a STOP. On the HOSTED run every red is a STOP.
- **Q6: names and window.** Default: `X174`, `b2412b-x174`, `b2412b/x174-card-path-followup`, pane `Datasec/OXPd2-X174`; READY at Step 0 + 180, push by Step 0 + 150. It may run beside X173 and X175 (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether the README states the decoder's scope now or in the host slice (Q4).
2. Whether lane C (X175, no code) rides inside this kit as a separate commit: this kit does NOT carry it (the folders differ; commission B2412 leaves that to the stamp).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 04:30 AEDT 2026-12-02 by Tuesday s357. Kit read whole by the Read tool (one call, 291 lines). Re-printed at BASE ccaa11e2 by gh api -X GET contents (raw): Oxpd1CardReportHandler.cs 35-47 (`foreach (Oxpd1CardRead read in reads)` at 37, `decoder.Observe(ownedAccessoryEvent);` at 46); Oxpd1CardDecoder.cs 79-82 (the context compared with StringComparison.Ordinal at 81) and 131-134 (`readers.Remove(` at 133); FakeCardReader.cs 82-92 (OwnedEvent(code, server, context) writing VendorId and ProductId constants at 88-89); every FakeCardReader.OwnedEvent call in AccessoriesCallbackTests.cs (10 calls, lines 52, 53, 55, 145, 222-226, 337; at most TWO positional arguments, so trailing optional vendor/product leave them unchanged); KeyboardRoutine.cs 62-68 (steps after Enter dropped); CardReadAssembler.cs 446 `Drain`; Oxpd1CheckedAccessoriesEndpoint.cs 266 `ReadOwnedAccessory(string device, XElement element)`. Every behaviour sentence of BLUF 1-3, D2, D3 and FACTS 2-3 matches. stamp_check.py rc 0 (99 claims, 99 measured). Tool sha256 re-printed equal for x174_lane.py, mutants_c3.py, mutants_x174.json, message.txt. The drafter's disclosed fence breach (report lines 113-117: a recursive grep and a top-level ls touching Source_Documents; no content printed, kept or hashed) is recorded in Tuesday's ledger; nothing of it enters this kit.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards); the blob ids of the two owned files and the two mutant-touched files; open pull requests; `matching-refs/heads/b2412`; the FACTS-2 pointers re-printed at BASE): main ccaa11e278bd0f64c3bcbdf6a255edee5a446430 (gh api -X GET commits/main at the X173 stamp, open pull requests 0, matching-refs/heads/b2412 0). Hosted numbers (fleet/state/s357/main_ccaa11e2/hosted3.out, `HOSTED ccaa11e2...: PASS`, hosted rc=0, attempt 1): --total 3956 (both legs) --rules 972 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 40 --guard-windows 41; the head's PREDICTED total is 3961 both legs (3956 + 5). Blobs at BASE (all equal the kit's): CardDecodeTests.cs 39fb7a62ebbcb2fcb18e255b02528e801cce3463, FakeCardReader.cs b8f4fcb89a62de630f4cbc8ec5c705cf17e49f18, Oxpd1CardReportHandler.cs 71a2b7b5aa51241c7c6d24f5e5d49130934551d6, Oxpd1CardDecoder.cs 6e2db99fcf99051154775dda495171d70bd928bd. FACTS-2 pointers as in S1. No hosted3 run of your own on BASE is needed. If seat X173 or X175 lands first, main moves by Teams or Mailflow paths only: not a STOP (SHARED FILES AND MAIN).
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one: X173 and X175 by name; `<lane>` absent; `heavy-slots`): OXPd panes (tmux list-panes -a with @cockpit_name): %1027 Datasec/OXPd2-X173 (lane A) and %1024 Datasec/OXPd2-X175 (lane C), both MAY run beside this seat (disjoint folders; both their stamped kits name X174 as allowed beside). <lane> .tools/b2412b-x174 absent (ls). heavy-slots holds `2` and a line feed (od -c). The three seats share the two heavy slots.
- (S4) Q-ANSWERS (Q1 to Q6): Q1 default (Opus seat; ONE G2 gate on Opus 5.5, round 1 of 2). Q2 default (OwnedEvent gains optional vendor and product). Q3 default (ContextResent control row). Q4 default (no README line; the decoder's scope is owed item 258, the host slice). Q5 default as written (247 and 204 classes recorded; a 204-class red is NEWS; any Agents.Tests red or other red a STOP; any hosted red a STOP). Q6 default (may run beside X173 and X175).
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): Launch now through launch_when_cool.sh (load1 11.05 at the stamp with X173 and X175 building; the waiter gates the launch); live beside: X173, X175. Window until 09:00 AEDT 2026-12-02.
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level; both variables inside the quotes): No port block of its own. model: claude-opus-5-5 -- project CLAUDE.md:7 Opus row -- P1 OXPd -- gauge 7d:15% (X173's launch usage_gate). BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes of the launch line.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 180; push by Step 0 + 150; hard stop Step 0 + 210): Absolute latest start 09:00 AEDT 2026-12-02. READY = Step 0 + 180 minutes; push by Step 0 + 150; hard stop Step 0 + 210.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit X172's S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (runner v3, copied by Tuesday with cp -n from fleet/state/s356/d2404/seat-tools/heavy.py into <src>/heavy.py and re-hashed there).

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X174 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2412B_SEAT-X174_oxpd2-card-path-followup-b2399.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X174` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-02_B2412B_X174_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s357 04:30 AEDT 2026-12-02
