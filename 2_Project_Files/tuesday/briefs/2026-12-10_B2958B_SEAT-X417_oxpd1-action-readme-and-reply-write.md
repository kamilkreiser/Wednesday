From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X417 (kit B2958B, lanes OX3 + OX4 of SWEEP-B2957): PR 279's three gate findings. README made true, a cell pins the two echoes (454, OXPD2-108); a cell pins verify-before-parse (456, OXPD2-110); a payload the reply writer refuses answers the 500 Receiver fault (455, OXPD2-109).** One commit, gate **G1** (signed route). No legal reply changes. Drafter ran no build: a failure traceable to this wording is a STOP question.

## WHY (MEASURED by drafter B2958, 07:25-07:35 2026-12-10, raw GET at BASE `d2abf624`; `A` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/`, `EP` = `A/Oxpd1ActionEndpoint.cs`, `OP` = `A/Oxpd1ActionOperations.cs`, `RD` = `A/README.md`, `AGT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests`, `ET` = `AGT/Action/ActionEndpointTests.cs`, `PW` = `AGT/Action/ActionPayloadWriteTests.cs` (new), `AF` = `AGT/Action/ActionFakes.cs` (READ ONLY))
- Who decided: PR 279's gate (2026-12-09) F1-F3 = BACKLOG 454-456 (RELAYED); the rest TUESDAY'S.
- **454:** `RD:35` "- No text this module makes holds a value of the request, an id, a header or an exception's text."; `EP:181` `string id = trigger.TriggerName + "." + Guid.NewGuid().ToString("N");`, `EP:182` with `messageId` as RelatesTo; `EP:210` (completed) likewise. `ET:549` N20's handler throws (`ET:551`): it never reaches the id. Fix shape: README says "no value of the request except the trigger name inside the answer's id and the MessageID as RelatesTo"; N20 renamed, or a cell pins the two echoes.
- **456:** `EP:90` `if (signature.On)`, `EP:92` `TryVerify(...)`, `EP:94` `return Refused();`, then `EP:103` `XElement? root = Oxpd1AuthenticationAgentEndpoint.Parse(envelope)?.Root;`; a non-envelope: `EP:106` Sender fault, 400 (`EP:437`). N13 (`ET:427`) sends a WELL-FORMED body (`ET:432`): a swap keeps it green. `AF:70` `Verifies`, `AF:80` `Calls`; `ET:435` `CallAsync` takes bytes (DERIVED: a malformed body can be sent).
- **455:** `OP:17-18` documents "a payload element in the action domain's namespace, without attributes outside it"; `OP:29` checks only the namespace; `EP:166-174` the handler's `try`; `EP:182` writes the reply after it. Writer settings `Oxpd1AuthenticationAgent.cs:500` leave `CheckCharacters` true (U+0001 text throws, DERIVED). `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:80-85` answers an escaped exception 400, no body. `Oxpd1ActionTypes.cs:103` is `internal`: `Operation` is the one public builder. No handler at BASE: latent.

## RULES (CLOSED; else a STOP question)
1. **README (`RD:35`)**: the sentence becomes `- No text this module makes holds a value of the request, except the trigger name inside the answer's id (the trigger name, a dot and a new GUID) and the request's MessageID as RelatesTo; no header value and no exception's text.`. Nothing else in `RD` but Rule 4's line.
2. **Cells in `ET`** (N20 keeps its name; the class summary `ET:11` says N01 to N24): **N23** good ActionTriggered (handler answers 1 operation): `actionOperationId` starts with the trigger name and a dot, RelatesTo = `ActionSynthetic.MessageId`; good ActionCompleted: RelatesTo = it; `ActionSynthetic.Marker` planted in context and payload type is in NEITHER reply. **N24** seam on, `Verifies = false`, client bound to the device and headers as N13 (`ET:430`, `ET:433`), body = the bytes `not xml <` (malformed): status 401, body equal to `Oxpd1ActionEndpoint.Refused().Body`, `seam.Calls` exactly `["verify"]`, the fallback saw nothing.
3. **Reply write (455; Q1 a)**: in `EP`, the triggered reply's `Envelope(...)` call (`EP:182`) moves inside a `try` whose catch of `ArgumentException`, `InvalidOperationException` or `XmlException` (the writer's; any other passes, as BASE) answers `Fault(addressing, messageId, "Receiver", "the agent could not answer", operation, label)`, the same text as `EP:173`. Nothing else in `EP`.
4. **`OP` (Q1 a)**: summary `OP:16-19` says what is checked (name, payload namespace) and that a payload the writer refuses gets the Receiver fault; no code line changes. `RD` gains one line saying the same.
5. **`PW`** (class `ActionPayloadWriteTests`): **P01** a handler (`RecordingActionHandler`, `Operations = [Operation("HidCloseAction", new XElement(D + "HidCloseActionPayload", "\u0001"))]`): 500, Receiver text "the agent could not answer", no signature, handler asked once, nothing thrown.

## CELLS AND PREDICTION
At BASE N23, N24 GREEN, P01 RED (print it). Mutants (applied, run, undone; `git diff --quiet`): **mSwap** `EP:103`-`107` (parse, check) above `EP:90`'s block: N24 red (400 Sender); **mUncaught** remove Rule 3's try: P01 red; **mEcho** `EP:182` relatesTo `null`: N23 red. Each reds its cell, else STOP. N03, N18 (legal payloads) green: the wire guard. PREDICTED: hosted 6150 + 3 = **6153**; RULES 1208 + 1 = **1209**.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2958b-x417`; `<clone>` `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy its four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2958b/x417-oxpd1-action-readme-and-reply-write`, push only it. Launch name `Datasec/OXPd2-X417`. Never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404).
**OWNED PATHS** (`<lane>/gate/owned_x417.txt`; `git diff --name-status --no-renames <BASE>`) exactly `M RD`, `M EP`, `M OP`, `M ET`, `A PW`. **Any other path (`ActionRoute.cs`, `AF`, `contracts/**`, BACKLOG.md, Jira): STOP.** A design that changes the reply of a legal payload: STOP.
**PARTITION** (foreseeable breach = a STOP): beside X413, X414 (no repo path), X415 (Server panel phone files: `Oxpd1/PanelPhoneSignIn.cs`, `ServerHost.cs`, tests, README), R446 (`1_Project_Definition/**`, BACKLOG.md, Jira), X416 (two new read-back test files). 0 shared files (drafter's scan). Shared with X416: the `AGT` project and the ONE heavy slot (`heavy.py` waits; X415 may hold it; never force).

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2958b` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x417` name in `<briefs>`; a pane S3 does not allow; `PW` at BASE; BASE's `EP` blob not `52d96d12e5`, `RD` not `968578f0c9`, `OP` not `61b235673e` or `ET` not `748139fc11` unless S2 names the move.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B2958B_X417_STATUS.md`: `PROGRESS B2958B-X417: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in it; temp file + `os.replace`).
1. **Setup** as `X395K` Step 1 (names x417; subject `OXPd 1.x Action route: a reply the writer refuses is the Receiver fault; cells pin verify before parse and the two echoes`) without its FindLink/WaitEnd check. PRIOR WORK by GET (open PR or unlanded branch on an owned path: STOP); re-print WHY by `grep -n`. BASE (HEAVY, `CI=true -p:NuGetAudit=false`, restore `--locked-mode`): restore, build, `AGT` whole, whole-solution Total.
2. **Tests first** (Rules 2, 5 only): build 0 warnings; `AGT` red = exactly P01, else STOP.
3. **Rules 1, 3, 4.** Build 0 warnings; `AGT` whole Failed 0, Total = Step 1's + 3. Mutants as CELLS; compile each mutant's text once (a compile error: STOP question).
4. **Chain** as `X395K` Step 5 (`git add` the 5 by name); OWNED PATHS; lock files equal BASE; whole solution `failed: 0`, Total = Step 1's + 3; `repo_rules.py .` = S2's count + 1.
5. **CHECKS** as `X395K` Step 6 (plant `ActionRoute.cs`: fires; quarantine); `words.py` on message and README added lines; non-ASCII ADDED 0 (`\u0001` is an ASCII escape).
6. **Commit, push, hosted** as `X395K` Step 7, `--total 6153 --rules 1209`. Main moved (X416/X415 landing: EXPECTED): rebase, Step 1's BASE heavy again, Steps 3-4 again, `--total`/`--rules` = moved main's (ci job logs by GET) + 3 / + 1. Owned-path conflict or hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-10_B2958B_X417_HANDOVER.md`, last line `HANDOVER B2958B-X417: next <step> | done <steps>`.
8. STATUS as `X395K` Step 9 (PRIOR WORK, red-first print, mutant table, 247, 204, NOT RUN; FOR RECORDS: 454, 455, 456 met at `<sha40>`, OXPD2-108 to 110 can move on a records pass; `ActionRoute.cs:80-85` still answers any other escaped exception 400). **LAST LINE:** `READY B2958B-X417: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `EP` 60-240, 400-455; `OP`, `RD`, `AF`; `ET` 1-60, 380-593; `X395K` Steps 1, 5-7, 9. `heavy.py` slot. 247 (a Server.Tests cell at its 120 s bound, a CELL-WATCH `step start` line) and 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single()` empty or `TimedOut`/`Answered`): RECORDED in a LOCAL whole run, never a STOP; a hosted red stays a STOP. No printer, Azure, deploy or human message; quarantine; no B-number or seat id in the repo; configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `%h %ae | %ce`). **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 455: (a) Rules 3-4 (catch the write; every path closed, no legal reply changes); (b) also enforce `OP:17-18` in `Operation` (+1 cell P02, `--total` 6154; changes what it accepts). Q2 454: (a) N20 keeps its name, N23 pins the echoes; (b) rename N20.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
