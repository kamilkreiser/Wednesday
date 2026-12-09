From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X400 (kit B2903A): the device-callback handler accepts the operation's own Beta 11 vendor `+json` media type beside `application/json`. Tests first.** One commit, gate **G1**, level opus. **Frozen: A1. The drafter ran nothing: a failure traceable to this wording is a STOP question.**

## WHY (read at `6245848f` = PR 275 head, the stand-in for BASE; `AD` = `src/Datasec.Suite.Adapters.Oxpd2`, `AT` = `tests/Datasec.Suite.Adapters.Oxpd2.Tests`)
- Source: gate B2900 F1 (`tuesday/briefs/2026-12-09_B2900_verify/VERDICT-X394R.md:15`, Minor, follow-up).
- `AD/Callbacks/Oxpd2CallbackHandler.cs:113` finds the operation (`int op`), `:114-117` NotHandled; `:119` `if (!IsJson(request.ContentType))` then `:121` UnsupportedMediaType. `IsJson` `:259-287`: media type before `;`, trimmed (`:266-267`), equal to `application/json` OrdinalIgnoreCase (`:268`); parameters `:273-286`.
- `AD/Generated/Targets/Oxpd2InboundCatalogue.cs` lists each handled operation's request types, vendor first: `:12` postPromptResult, `:13` prePromptResult, `:15` signoutNotification, `:18` operationCallback, `:20` registration; public `RequestContentTypes` (`AD/Generated/Runtime/Oxpd2InboundOperation.cs:39`).
- Host `src/Datasec.Suite.Server/Oxpd2/CallbackEndpoint.cs`: `:28` passes `Request.ContentType`; `:36` answers `application/json`; `:49` 415.
- `AD/README.md:54` names the rule.
- Cells: `AT/CallbackCellTests.cs` (class `CallbackCellTests`), B03 `:92-110` (7 refused types, 3 accepted); rig `AT/Support.cs:435-449` (`Request`/`Handle` take `contentType`); bodies as P02 `:298-304`.

## RULES (CLOSED; else a STOP question)
1. **Table (Q-a a, Q-e a).** After `Ids` (`:28`, field-initialiser order): `private static readonly string[] VendorTypes = Array.ConvertAll(Ids, VendorTypeOf);` and `private static string VendorTypeOf(string id)`: the ONE entry of `Oxpd2InboundCatalogue.Operations`' operation with `OperationId == id` whose text is not `application/json` and ends `+json` (Ordinal); not exactly one operation or one entry: `throw new InvalidOperationException(...)` with no catalogue text.
2. **Operation known (Q-c).** `:119` becomes `if (!IsJson(op, request.ContentType))`. `op` is set at `:113`, before `:119`.
3. **Parameters (Q-b a).** `:273-286` unchanged, for either type: none, or one `charset=utf-8` (case ignored); a quoted value, a second parameter or another charset: UnsupportedMediaType.
4. **Anchor A1**, once in the handler: `media.Equals(VendorTypes[op], StringComparison.OrdinalIgnoreCase)`; `:268` becomes `if (!media.Equals("application/json", StringComparison.OrdinalIgnoreCase) && !<A1>)`. Type/subtype case-insensitive per RFC 9110 sec. 8.3.1.
5. **Answer (Q-d a).** `CallbackEndpoint.cs` untouched; the answer stays `application/json`, a listed response type in B11 (`contracts/oxpd2/hp/com.hp.ext.service.authentication/1/0/serviceTarget.openapi.json:67,158`; `.../usbAccessories/1/0/accessoriesAgentServiceTarget.openapi.json:67,221`; vendor answers `:57,148` and `:57,211`).
6. Doc comment `:258` and `AD/README.md:54`: "`application/json` or the operation's own vendor `+json` type as the generated inbound catalogue lists it". **CLARIFICATIONS.md: NOTHING.**

## CENSUS (new cells in `AT/CallbackCellTests.cs`, Facts with loops as B03; existing cells KEEP, B03 unedited)
**V01** each of the five, type read from the catalogue, alone and with `; charset=utf-8`: Answered (signout AnsweredEmpty); plus the literal prePrompt type `application/com.hp.ext.service.authentication.version.1.type.prePromptResultRequest+json` (catalogue `:13`). **V02** another operation's vendor type refused: prePrompt's on postPrompt, registration's on operationCallback, jobStatistics' (catalogue `:16`) on prePrompt: UnsupportedMediaType, 0 body reads, sink 0. **V03** unrelated `+json` refused: `application/problem+json`, `application/vnd.example+json`, prePrompt's type with `version.2` or `+jsonx`. **V04** case and space: prePrompt's type upper-cased, mixed-case, and with spaces around it: Answered. **V05** missing type unchanged (null, empty on registration: UnsupportedMediaType) and the table: for each of the five `Ids`, exactly one `+json` non-`application/json` entry in the catalogue. **V06** SECURITY shapes: `<vendor>,application/json` and `<vendor>, application/json` (a joined duplicate), `<vendor>; charset="utf-8"`, `<vendor>; charset=utf-8; x=1`, `<vendor>; charset=latin1`: UnsupportedMediaType, 0 reads. PREDICTED +6 cells (+6 hosted Total).

## PLACES
**BASE** = S2's main, which must hold PR 275's squash. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2903a-x400`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy the five `.py` S6 names); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2903a/x400-inbound-vendor-json`, push only it. Launch name `Datasec/OXPd2-X400`. Never `cd`.
**OWNED PATHS:** `git diff --name-status --no-renames <BASE>` = exactly `M AD/Callbacks/Oxpd2CallbackHandler.cs`, `M AT/CallbackCellTests.cs`, `M AD/README.md`. **`Generated/**`, `contracts/**`, `CallbackEndpoint.cs` or any other edit: STOP.**

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not DONE; GET `pulls/275` not `merged: true`, or its `merge_commit_sha` not in BASE (`compare/<it>...<BASE>` `behind_by` not 0); a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2903a` by GET not 0 (control `heads/b2890a`: 1 at drafting); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x400` name in `<briefs>` (STATUS and kit copy aside).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2903A_X400_STATUS.md`: `PROGRESS B2903A-X400: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup** as `X395K` Step 1 (names x400; subject `OXPd 2 callbacks: accept the operation's own vendor JSON media type beside application/json`; body: cells). PRIOR WORK as `X395K` Step 1, recorded (S1). `git grep -n -w -e VendorTypes -e VendorTypeOf -- AD AT` empty (control `-w IsJson`: 1 file). Re-print WHY by `grep -n`. BASE heavy: restore, build, `AT` whole; Total (0: STOP).
2. **Tests first:** V01 and V04 red on BASE (UnsupportedMediaType), V02, V03, V05, V06 green; print each. Else STOP.
3. **Rules 1-6.** `0 Warning(s)`; `AT` whole Failed 0; Total change +6 (else STOP question).
4. **Mutants** (`<lane>/scratch/mutants_x400.json`, sha256 in STATUS first; suite `adapter`: project `AT/Datasec.Suite.Adapters.Oxpd2.Tests.csproj`, exe `AT/bin/Release/net10.0/Datasec.Suite.Adapters.Oxpd2.Tests`, prefix `AD/`, cells the `CallbackCellTests` labels; path the handler). OLD = A1 for all four:
   - mVendorOff -> `false`. Red V01 V04.
   - mVendorOneOp -> `media.Equals(VendorTypes[PrePrompt], StringComparison.OrdinalIgnoreCase)`. Red V01 V02.
   - mVendorCaseExact -> `media.Equals(VendorTypes[op], StringComparison.Ordinal)`. Red V04.
   - mVendorAnySuffix -> `media.EndsWith("+json", StringComparison.OrdinalIgnoreCase)`. Red V02 V03.
   ONE `run`, owner `'B2903A seat X400'`: 4 of 4 MATCH (`mutants_c3.py:140`), undone equal. Compile error or DIFFER: STOP question.
5. **Chain** as `X395K` Step 5 (`git add` the 3 by name); `repo_rules.py .` = S2's count + 0 (PREDICTED; no new file).
6. **CHECKS** as `X395K` Step 6 (plant `AD/Generated/Targets/Oxpd2InboundCatalogue.cs`: fires).
7. **Commit, push, hosted** as `X395K` Step 7 with `--total <S2's total + 6> --rules <Step 5's count>`. Red: STOP, never re-run.
8. **CONTEXT:** ~75% `<briefs>/2026-12-09_B2903A_X400_HANDOVER.md`, last line `HANDOVER B2903A-X400: next <step> | done <steps>`.
9. STATUS as `X395K` Step 9. **LAST LINE:** `READY B2903A-X400: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (stamp item 15; into STATUS with what the cells proved)
**Who sends:** any network caller reaching the callback route (`CallbackEndpoint.cs:15` HTTPS only); credential (`:100`) and operation (`:113`) come first, and no byte is read before the type passes (B03, `AT/CallbackCellTests.cs:101`). **Widening:** one more literal per operation, from the catalogue, compared whole; no suffix rule (V03), no other operation's type (V02); same parser after. **Three untested shapes, now cells (V06, V04):** duplicate Content-Type (the host's `Request.ContentType` joins two header lines with a comma: DERIVED, UNMEASURED; refused as one text); quoted parameter (`charset="utf-8"` refused, as today); upper-case vendor type (accepted, RFC 9110). LIMITS: what a real B11 device sends is UNMEASURED; a catalogue without one vendor `+json` entry throws at first use (Q-e).

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; whole: the handler, the two Generated files in WHY; `AT/CallbackCellTests.cs` 1-112, 294-330; `AT/Support.cs` 430-450; `X395K` Steps 1, 4-7, 9. ONE OXPd slot via `heavy.py`. No printer, Azure, deploy or human message; never delete (quarantine); no B-number or seat id in the repo; STATUS via temp file and `os.replace`. **No history.md entry.**

## Questions with defaults
Q-a: (a) the operation's own catalogue type, exact; (b) any `+json`. Q-b: (a) charset rule unchanged for both types; (b) also accept quoted `"utf-8"`. Q-c: (a) pass `op` (`:113` precedes `:119`). Q-d: (a) answer stays `application/json`; (b) mirror the vendor answer type (Server, not owned: a new lane). Q-e: (a) table from the catalogue, throw if not one; (b) five hand-written literals.

## Stamp
- (S1) STAMP: ____
- (S2) BASE, PR 275 merge sha, hosted total, rules count: ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
