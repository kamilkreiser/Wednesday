STARTABLE: YES

# Drafter B3035C report: lane A2 (Agents follow-ups), seat X457

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035C_SEAT-X457_oxpd-agents-follow-ups.md` (15313 B), sidecar `.measured` (2063 B, 13 of 13 claims measured). The command `STAMP_CHECK_REPO=<tarball of bb19c12c> stamp_check.py <kit>` gave rc 0. Its read list was over the cap but passed on RANGES (27479 B whole).

## BLUF
- **456** is built in the kit. `Oxpd1ActionEndpoint` gets an internal `Parser` property (default: the same strict `Oxpd1AuthenticationAgentEndpoint.Parse`), and line 112 calls it. The test rig takes an optional parser. The new cell N25 (2 rows) logs "parse" into the signature seam's own `Calls` list, so the order verify, bind, parse, sign is pinned, and a refused signature never reaches the parse. The mutant mHoist (the parse moved above the signature block) reds both rows. That is the mutant the gate measured as invisible.
- **483**: two README lines after `Security/README.md:43` name the Envelope's and the Body's own attribute values.
- **196**: the README part only. `Callbacks/README.md:7-9` said four later slices were still to come. All four exist at bb19c12c (paths in the kit's WHY), so the lines become five lines that name them, and the device run stays owed. 196's other points (the lookup cost, the context-id binding, the device run) stay open; the records lane decides on them.
- **270 is OUT** (D1). Its one open note needs a device capture, by its own Evidence line of 2026-12-05. Its README sentence (`src/Datasec.Suite.Adapters.Oxpd1/README.md:193-194`) is already accurate.
- **Owned paths** (5, all M, 0 A):
  - `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`
  - `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionFakes.cs`
  - `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs`
  - `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md`
  - `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md`
- These paths are disjoint from the PH, PA, F and R paths in the sweep. Those lanes' paths are written into the kit as a STOP list.

## Facts re-measured (instrument; control)
- main = `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`, read by `gh api -X GET repos/datasecau/OXPd_2/commits/main` at 09:16:32 AEDT (by `date`). Open PRs: 0.
- Source came from the tarball of that sha through `gh api -X GET .../tarball/<sha>`, extracted into my scratchpad with `*/certificates/*`, `*.key` and `*.pem` excluded. The tree came from `git/trees/<sha>?recursive=1`: 1479 entries, truncated false. I never read the stale local clone.
- BASE blobs, by `git hash-object` of the raw GET, which equal the tree entries: AE `87b03a3183`, AF `ff6bb81104`, AT `1217797204`, SR `5cb522a89d`, CR `bc87063c7a`.
- 456:
  - The parse is at `AE:112`, the static `Oxpd1AuthenticationAgentEndpoint.Parse`. `Parse` is `internal static` (`Oxpd1AuthenticationAgent.cs:424`).
  - The Agents csproj's `InternalsVisibleTo` names only `Datasec.Suite.Adapters.Oxpd1.Agents.Tests`.
  - `/usr/bin/grep -rn -i 'new Oxpd1ActionEndpoint('` over src and tests found 2 hits: `ActionFakes.cs:127` and `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:39`. The Server's call keeps the default.
- Census for the mutants:
  - A seam's `Calls` is asserted at `AT` 439, 458 and 646, `ActionSeamFaultTests` 32, 47, 62, 76, 90 and 106, and `ActionPayloadWriteTests` 63 and 79.
  - The literal `"parse"` is in 0 files of `tests/` (control `"verify"`: 4 files).
  - `typeof(Oxpd1ActionEndpoint)` is in 0 lines (control `GetProperties(`: 21 lines).
- 483: `SR:40-43` count `xmlns` 1 and `Envelope` 0 (`/usr/bin/grep -c -i`). The code is `SN:69` `Holds(root) || Holds(bodies[0])` (count 1).
- 196: the four landed pieces, each found by grep at bb19c12c:
  - `SecretStoreCallbackHashStore.cs` (class line 16)
  - `ServerHost.cs:107` `new Oxpd1CheckedAgentEndpoint(`
  - `Oxpd1CredentialedOnboarding.cs` (summary lines 36-40: the credential is carried by the agent record as its network credential)
  - `Oxpd1CheckedAccessoriesEndpoint.cs:123` `credentials.TryVerify`
- Frozen texts (my prototype: the five files patched in scratch by a program with an assertion on every anchor line):
  - `words.py --control` printed `CONTROL FIRED: 13 of 13`.
  - `words.py` on the message file (488 B) and on every added line (46 lines) printed `WORDS: clean (2 files)`, rc 0.
  - The seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` found 0 in the message and 0 in the added lines. Its control, `_X457_`, found 1.
  - Non-ASCII in the added lines: 0.
  - README added lines run 26 to 118 characters. The longest C# added line is 166 characters; `ActionFakes.cs` already holds a 210-character line.
- Message file sha256: `79711fc4149bc84106e0f814232ef382f0b068b7d7aac0a021348403414236d4` (M1, a blank line, M2-M7, LF, final newline).
- Toolchain: `<project>/.tools/dotnet/dotnet --version` printed 10.0.404. `heavy-slots` = 2. `heavy-light-projects` is absent, so every dotnet job takes a heavy slot.
- `<src>` sha256 (shasum -a 256):

  | File | sha256 |
  |---|---|
  | clone.py | 6dc83945… |
  | heavy.py | df9add82… |
  | hosted3.py | 969fe376… |
  | words.py | 1863886b… |

  These are the same values as stamp S6 of B3030A.
- Fresh-lane checks:
  - `<project>/.tools/b3035c-x457` is absent.
  - `matching-refs/heads/b3035c` = 0 (control b3030a = 1).
  - Briefs names with x457 = 0 (control x453 = 2).

## Chain inputs (each made by an earlier step or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp | Tuesday |
| 1 | `<src>` tools, origin, the message text (M lines) | BASE / kit |
| 2 | clone at S2, Rules 1-5 texts | Step 1 / kit |
| 3 | built clone, N25, mutant texts | Step 2 / kit |
| 4 | the 5 staged files, owned list | Steps 1-3 |
| 5 | message file, added lines | Steps 1, 4 |
| 6 | commit, S2 hosted values | Step 5 / Stamp S2 |

## D-decisions
- **D1: 270 is out.** Its first note (the frame check for the request readers) waits on a real device capture, by BACKLOG Evidence of 2026-12-05. Its second and third notes are done or recorded as design. The README sentence the sweep named ("270's sentence only") reads correctly at `src/Datasec.Suite.Adapters.Oxpd1/README.md:193-194`: "The request readers of the Agents library are not held to this rule." Dropping 270 leaves that README to lane I. Something worth recording for 270: the request readers check text only inside the Body (`HasText(bodies[0])`), not beside it in the Envelope. That is wider than the "white-space CDATA" in the note.
- **D2: the parse seam is an `init` property, not a constructor argument.** The public constructor and the Server's call stay unchanged. Only the test assembly can set it.
- **D3:** N25 logs into the seam's existing `Calls` list, so the order of verify, bind, parse and sign is one assertion. N13 and N24 are left as they are.
- **D4: 196 gets README words only.** The item stays open.
- **D5: no local whole-solution run.** The lane is light per the sweep, and the hosted run is the whole run. The two known local red classes are still named in Q1.

## Q-questions for Tuesday (each with a default)
- Q1: is 270 out of this kit? Default **(a) yes**, as D1 says. Option (b): a README sentence naming what the three request readers take, plus a cell per reader. That widens the kit to `src/Datasec.Suite.Adapters.Oxpd1/README.md` and two more test files.
- Q2: the 196 README part. Default **(a) keep it**. Option (b): drop C1-C5 and leave 196 wholly to records.
- Q3: the kit's own Q2. If T8 (`parser ?? Oxpd1AuthenticationAgentEndpoint.Parse`, a `??` with a method group) fails to compile, default **(a) STOP q**. I expect it to compile by the C# null-coalescing conversion rule, but this is UNMEASURED.
- Q4: the kit is 15.3 KB, above the template's 13.4 KB. Default **(a) accept**.

## UNMEASURED
- No build or test was run by me: no lock, and the commission is read-only.
- Not compiled: T1-T9 and N25.
- Not measured: the Agents.Tests total, and the predicted +2 tests and reds (red-first N25(True); mHoist both rows; mDirect N25(True)).
- The flag form of the xUnit v3 MTP class filter was not checked.
- S2's hosted values are Tuesday's to read.

## Launch line (for Tuesday; model row `fleet/specs/model-routing.md:93`, C3 security-surface build, Opus; `claude-opus-5-5` from models_latest.json)
`WED_USAGE_STOP=100 bash .../fleet/cockpit/cockpit.sh add Datasec/OXPd2-X457 "BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035C_SEAT-X457_oxpd-agents-follow-ups.md'"`

## Outside-the-fences disclosure
- I wrote only the kit, its `.measured` and this report. Scratch work went to my session scratchpad: the tarball of bb19c12c, raw files and the prototype patches.
- I made no project write, no git write verb in any project repo, no Jira call, no `decision_queue.sh` call, no `cd`, and no message.
- I read the project's `CLAUDE.md`, BACKLOG items 456/483/270/196 (awk by item), CLARIFICATIONS C-376/C-386 to C-388 (sed ranges), `.tools/` listing and `heavy-slots`, and Briefs names.
- One background grep over Tuesday's own briefs folder for an earlier kit's filter form timed out and was left running. It is read-only.

DRAFTER B3035C: DONE
