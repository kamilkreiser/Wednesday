STARTABLE: yes — owed 269 (three points) and owed 270 (notes 1 and 2) are OPEN at main f5cb3f89 and need no device, tenant, Azure, custody ruling or word from Kam or HP; owed 270 note 3 (the fault-code scrub order) is left out by default (Q-B3); kit X248 is staged for the next free OXPd heavy slot, stamp_check rc 0 (131 of 131)

# B2593B DRAFTER REPORT (lane B, seat X248, sweep row OX6: the OXPd 1.x client and Agents)

Commission `tuesday/briefs/2026-12-04_B2593_OXPD-OX5-OX6-WAVE_COMMISSION.md` and `tuesday/DRAFTER_RULES.md`, each read whole. The sweep B2580 read whole, the B2581 commission read whole, kit X246 (B2592B) read whole as the shape, the B2581D and B2589B ANSWER files read, and the ledger rows dated 2026-12-04 read by `grep -n`. First `date` 22:12:19 AEDT. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s387/d2593B/`.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2593B_SEAT-X248_oxpd1-agents-frame-and-census.md`, **68413 bytes**; sidecar `.measured` beside it, 15529 bytes. `stamp_check.py <kit>`: **rc 0, 131 claims, 131 measured, 0 not measured.**
- **The seat's reading, about 212 KB in all** (counted by program: the kit 68 KB, `edits_x248.py` 14 KB, the expected diff 16 KB, the source ranges of READ WHOLE item 6 plus the project's CLAUDE.md, CLARIFICATIONS ranges and BACKLOG items about 98 KB, kit X216's named sections about 18 KB). That fits well inside one Opus window. The kit points by path and line and inlines no source.
- **Seat number:** X248 was free. `ls tuesday/briefs | grep -i -c X248` printed 0 and X247 printed 0 at 22:12; the positive control X245 printed 3.
- **What the lane does.** Eight landed files are modified and none is added. Every edit is frozen in `seat-tools/edits_x248.py`: a `tests` group of 6 edits in 3 files and a `product` group of 7 edits in 5 files.
  - **Owed 270, notes 1 and 2:** both request readers of the Agents library refuse text or CDATA beside the envelope's body or beside the body's element, with a fixed reason of their own. The two readers are the authentication agent and the checked accessories endpoint. The client README's sentence names which readers the check covers.
  - **Owed 269:** the accessories README's timestamp line now says length and characters, and the Callbacks Limits line names HP's form of the context id. K13 now counts the implementers of `IOxpd1HashComparer` by type through reflection, not files by a literal.
- **Test changes and proofs.** G05 gains 4 rows and C13 is a new theory of 4 rows: +8 cases, +1 cell. The kit predicts 6 failing cells in the red-first run and has 5 mutants. The gate is G1, by default (Q-B6).
- **HELD and not drafted:** nothing in this lane depends on the token-custody card. Owed 270 note 3 is left out by default rather than held (Q-B3, reason below).

## Each sweep item, re-measured at main `f5cb3f899304f749adeaa15e7904663bbd000013`
I read main with `gh api -X GET commits/main` at 22:12 and again at 22:28. The tarball of that commit is in `<d>/base`. The owed list was read from `<project>/BACKLOG.md` (884201 bytes, modified 20:37), not from the sweep. No pull request is open (read at 22:12 and 22:28). X246 pushed `b2592b/x246-up-library-minors` between 22:21 and 22:28; main has not moved.

**Owed 269 (`BACKLOG.md:2055`): OPEN, all three points.**
- `AG/Accessories/README.md:75` still reads "checks the timestamp for its length only".
- `AG/Callbacks/README.md:48-49` reads "hands any context id the body carries".
- K13 (`CallbackCredentialTests.cs:371`) still counts files with the literal `: IOxpd1HashComparer` (`:380-386`).
- The three lines above, printed at BASE by `awk`/`grep -n`, are the proof that nothing since closed them. A grep of `FrameHoldsText` over `src/Datasec.Suite.Adapters.Oxpd1.Agents` at BASE finds 0 files; the control, `Oxpd1Soap.cs`, finds 4.

**Owed 270 (`BACKLOG.md:2062`), note by note:**
- **Note 1 (the Agents request readers): OPEN.**
  - `Oxpd1AuthenticationAgent.cs:337` checks only the body's text with `IsXmlWhiteSpace`, so a white-space CDATA passes, and the envelope's own nodes are never read.
  - `Oxpd1CheckedAccessoriesEndpoint.cs:161` calls `HasText` (`:364`), which uses the same rule.
- **Note 2 (the client README sentence): OPEN.** `CL/README.md:189-191` still reads "Every reader of an answer also refuses, as `MalformedAnswer`, ...".
- **Note 3 (the scrub order): OPEN, and not in this kit (Q-B3).** `Oxpd1Scan.cs:545` replaces the secret before the ids at `:552`. `Oxpd1Context.cs:359` replaces the id.
- **Prior work in the Briefs folder:** a search for files holding `Oxpd1AgentCatalogue.FrameHoldsText`, minus B2593B files, found 0 (22:28). The control, the bare literal `FrameHoldsText`, found 3.

**Custody check.** The custody card concerns users' Microsoft tokens (I read the sweep's scratch copy `s378/d2580/card_token_custody.txt`, which holds the card id once). This lane changes no token, password or secret path, and adds no store, log or relay:
- The readers only refuse more requests, with a fixed reason that holds no request value.
- K13 is a test.
- The READMEs are text.

**Why note 3 is left out.** It would reorder the replacement of a scan's destination secret and the call's ids in a fault code that gets logged. The item's own text owes it "to the next change of the scrub", and this lane changes no scrub. So by default it is NOT drafted and stays open for a lane and gate of its own (Q-B3). It is not custody-dependent, and a correct fix would not log more, but it is on the client's secret-masking path.

## D-decisions (all frozen in the kit; each is Tuesday's choice, none is Kam's)
- **D1:** both request readers get the frame check. `Oxpd1AgentCatalogue.FrameHoldsText` is a copy of the client's `Oxpd1Soap.FrameHoldsText` (`:144-145`); the Agents project does not reference the client. It is called right after each reader's existing one-element refusal, with its own reason: `the envelope or its body holds text beside its elements`. The existing reason and its `body-text` row are unchanged.
- **D2:** four shapes for each reader: `body-cdata-space`, `envelope-text` and `envelope-cdata-space` are refused; `envelope-space` is taken. Each is built by an ordinal `Replace` of `</s:Body></s:Envelope>`, the ending of the landed helpers (`AuthenticationAgentTests.cs:548`, `FakeCardReader.cs:118`). C13 asserts that the replace happened.
- **D3:** the client README sentence names the readers it covers, as the source shows:
  - the seven body reads that call `FrameHoldsText`;
  - `CallbackMessage`, which returns null (`Oxpd1Echo.cs:215` through `ReadTextAnswer`);
  - the discovery tree's GET, which is checked as well-formed XML only (`Oxpd1Client.cs:73`).
- **D4:** the two README edits for 269. The context id's form comes from `IsNonce`: `:80`, 32 at `:55`, 128 at `:58`, used at `:484`.
- **D5:** the K13 type census. `mSecondComparer` is the proof: a second implementer spelled `Callbacks.IOxpd1HashComparer` is green under BASE's K13 and red under the new one (DERIVED).

## Q-questions for Tuesday (default first; S4 must answer Q-B1 to Q-B3 in words)
- **Q-B1 (STOP-class): use the same frame rule for requests (D1). Default: YES.**
  - Alternative: record it as design, since the item says "if the same rule is wanted".
  - Risk named in the kit: a device that sends such a request would now be refused. That is UNMEASURED, and the server wires this reader (`AgentRoute.cs:25`).
- **Q-B2 (STOP-class): K13 by reflection over the compiled types. Default: YES.**
  - Alternative: a token regex over the source files.
- **Q-B3 (STOP-class): leave the scrub-order note out of this lane. Default: YES.**
  - Alternative: add it here.
- **Q-B4:** four shapes per reader. Default: YES. Alternative: the CDATA row only.
- **Q-B5:** the three README edits. Default: YES. Alternative: drop the duplicate clause instead.
- **Q-B6:** one G1 gate. Default: YES, because the sign-in agent's request reader sits behind a wired route (`model-routing.md:108`). Alternative: G2.
- **Q-B7:** Opus, round 1 of 2 (`<project>/CLAUDE.md:7`).
- **Q-B8:** names `X248`, `b2593b-x248`, branch `b2593b/x248-oxpd1-agents-frame-and-census`, pane `Datasec/OXPd2-X248`; READY at Step 0 + 180, push by Step 0 + 165.

## Facts re-measured with instruments (each one is in the sidecar or under `<d>/runs/`)
**Hashes and edits**
- The BASE and AFTER sha256 of the eight files: `<d>/hashes.txt`.
- `proto` printed 13 `OLD-count 1` lines, rc 0.
- The simulated `apply` of both groups on `<d>/sim` came out equal to `proto`, 8 of 8.
- A second `apply` of each group refused with rc 1 and wrote nothing (8 of 8 still equal).
- The prior-work control over `<d>/pw/proto-check` refused with rc 1 at T3 (`AccessoriesCallbackTests.cs`). T1's and T2's OLD lines stay in an applied file; the kit says so.

**Expected diff:** 219 lines, 81 added (6 of them blank) and 13 removed.

**Scans of the added lines and the draft message**
- `words.py`: `WORDS: clean (2 files)`; its control printed `CONTROL FIRED: 13 of 13`.
- B-number and seat-id regex: 0, with the `_B2593_` and `_X248_` controls firing 1 each.
- `oxpd2`: 0, control 1. Bytes outside ASCII: 0, control 1.
- Forbidden calls: 0 each, control `Task.Delay` 1.
- `rawcheck`: `RAW-OPENERS TOTAL 0`; its control printed opener 2 and verbatim-close 0.
- The draft subject is 294 characters.

**Labels and mutants**
- Labels: 53 at BASE and 54 AFTER. `[InlineData(` 157 → 165. Indented `[Theory` 27 → 28. Column-1 test attributes 0.
- Mutants: `mkmut.py` OLD counts are 1 AFTER for all five rows; 0 at BASE for four, and 1 for `mSecondComparer`, whose file this lane does not change. `--list` printed `LIST: 5 mutants, 1 suites, 54 cells`.

**Partition** (`<d>/partition.txt`; a program over each sibling kit's `## THE OWNED PATHS` backticked paths, prefix-compared both ways)
- 0 hits against X245 (17 paths), X246 (12), X239 (4) and lane A's X247 kit (read at 22:30, after it appeared).
- The planted control fired.

**Machine and repository**
- dotnet `10.0.404` (the drive-local path); gitleaks `8.30.1`.
- `heavy-slots` reads `2\n`.
- `.private true`, `.permissions.push true`.
- 7 of 7 check-runs at BASE are success.
- Load at 22:21 was `6.33 8.18 7.36`; 685 GiB free.

## Chain inputs (every step's inputs come from an earlier step or exist at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S8 | Tuesday's stamp |
| 1 | `<src>` + heavy.py, origin, S2 | drafter scratch; Tuesday S8; GitHub; stamp |
| 2 | files at BASE, edits, expected diff | Step 1 clone; `<src>` copied at Step 1 |
| 3 | restored/built BASE, edits | Steps 1, 2 |
| 4 | tree after both groups, mutants json, empty keep-compile | Steps 3, 1 |
| 5 | compiled tree, rows undone, keep made empty | Step 4 |
| 6 | green tree, expected diff | Steps 5, 1 |
| 7 | staged tree, words.py, message file | Steps 6, 1 |
| 8 | commit, origin/main, hosted3.py, S2 | Steps 7, 1; stamp |

## STOP-severity checks: what the drafter ran on its own prototype, and what is NEVER RUN
**Ran on the prototype, PASS with a firing control:** Step 7 checks (2), (4), (5), (6), (7) and (8), and `words.py`.

**NEVER RUN (marked so in the kit), each needing a git tree or a build:**
- check (1) the name-status property;
- check (3) `diff --stat` over the forbidden paths;
- every compile, test and mutant run;
- the hosted run.

Nothing of this lane's C# was compiled by me.

## UNMEASURED
- The Agents executable's BASE `Total`.
- Whether `XDocument.Load` with `LoadOptions.None` keeps a CDATA and drops white-space-only text exactly as FACT 4 states (GENERAL KNOWLEDGE; the seat's red-first run is the measurement).
- Whether `mFrameBodyOnly` (an unused parameter) and `mSecondComparer` (a class nothing makes) build cleanly under `TreatWarningsAsErrors` (GENERAL KNOWLEDGE; Step 4's compile pass decides).
- How any device frames a request.
- The hosted numbers at BASE are RELAYED from kit X246's FACT 9 (same BASE); I re-read the check-run conclusions only.
- `heavy.py`'s header was not read by me; the slot rule is relayed from the sweep.

## Outside the fences (disclosure)
- **One read-only tool mode, disclosed in the kit:** I ran `mutants_c3.py <src>/mutants_x248.json --list` once.
- **Three 404 bodies, moved and not deleted:** at 22:13 I wrongly asked GitHub's contents API for the root records files (`BACKLOG.md`, `CLARIFICATIONS.md`, `CLAUDE.md` are not in the repository). The three 404 bodies of 127 bytes went to `<d>/src/` and I moved them to `<d>/_quarantine/`. The no-rm hook refused a delete.
- **Two superseded sidecars, moved and not deleted:** sidecar drafts v1 and v2 were also moved to `<d>/_quarantine/`.
- **A read of another drafter's scratch:** I read the sweep's scratch copy of the custody card (`s378/d2580/card_token_custody.txt`) rather than running `decision_queue.sh show`.
- **No stray writes:** nothing was written outside `<d>/` except this report, the kit and its sidecar. Nothing went to `/tmp`, any project folder, Jira, GitHub, mail or the board. No `cd` was used. I did not touch lane A's files.

LAST READ: Fri  4 Dec 2026 22:30:21 AEDT
