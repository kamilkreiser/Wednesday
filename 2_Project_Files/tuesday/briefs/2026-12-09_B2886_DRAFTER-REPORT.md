# B2886 drafter report: kit A (X397, the OXPd 2 generator reads Beta 11's one-arm anyOf wrapper)

Drafter for Tuesday, 2026-12-09, about 11:36 to 11:52 AEDT (`date` 11:46:51, 11:47:53, 11:50:24). Code read only by `gh api` (tarball of main f810c296 into the session scratchpad); B11 read only. Nothing compiled, nothing run in the project, no git write verb, nothing launched, nobody messaged. The only files written are the kit and this report. Scratch (models and replica): `/private/tmp/claude-501/s/884049724130/scratchpad/b2886/py/` (`raw.py` census, `rep3.py` replica; `rep.py`/`rep2.py` its earlier steps).

## BLUF
- **The throw is one of three problems, not one.** The generator meets Beta 11's wrapper `{"anyOf":[X], "description":...}` in 6 places it reads (under `application/json`). 1 throws: the scanJob target body (X394's STOP). **3 would NOT throw but would SILENTLY change the API.** These are client bodies `oneOf [allOf-ref, {"anyOf":[{}]}]` (application initiateLaunch, application exec, solutionManager configurationManager import). Today's `Meaningful` counts the wrapper as a real arm, so the `oneOf` falls to `AnyRef` and the body would be typed JsonElement instead of the model. The last 2 (installRemote, installSolution) are a genuine `oneOf` of two models (Q1).
- **The kit (10238 bytes, 0 non-ASCII) adds three closed rules.** R1: Resolve reads a WRAPPER as its arm, passing the key on. R2: Meaningful of a WRAPPER is Meaningful of its arm. R3: a one-arm `anyOf` with ANY other key is refused with a NotSupportedException. A WRAPPER is defined by a whitelist: keys exactly `anyOf` (one element) and optionally `description`. The census found exactly that key set on all 33 wrappers.
- **The replica's results.** With R1 to R3, Beta 11 generates with 0 throws, and the 3 bodies are typed as their models again, as in Beta 10. Beta 10's type-level signature is byte-equal before and after (sha256 `aec94fcb...` both). This is trivially expected, because Beta 10 holds 0 wrappers.
- **The commission's premise "every other combinator stays NotSupported" is not what BASE does (MEASURED by reading).** At BASE, a multi-arm `anyOf` and a multi-Meaningful `oneOf` become `AnyRef(false)` without a throw. Only a target body that is not a model throws (`GU:522-525`). The kit keeps that behaviour unchanged (R4, R5) rather than invent a new throw. Q1 offers the throw as option (b).
- **X394 Rule 3 numbers do not move (DERIVED).** `Report` counts operations and component schemas from the documents, not from resolution. X394's re-stamp still has to re-derive its S2, hosted total and its predicted review lines (section X394 below).

## CENSUS (all 36 B11 inputs; Beta 10 = the 37 at f810c296)
Raw shape counts (`raw.py`, MEASURED by program over the files). Arms are listed with descriptions ignored:
| Shape | Beta 10 | Beta 11 | Where (B11 example) |
|---|---|---|---|
| one-arm `anyOf` (POSITIVE CONTROL: per file 2/1/4/1/4/2/18/1 = X394's STATUS) | 0 | **33** | scanJob httpDestinationServiceTarget `/paths/~1/post/requestBody/content/application~1json/schema` |
| ... its wrapper keys | - | `anyOf`+`description` 33 of 33 | - |
| ... its arm: description only / `allOf` | - | 25 / 8 | - |
| ... under `application/json` (the only media type the generator reads, `GU:506`, `:639`) | - | 6 | 1 target body, 5 `oneOf/1` arms |
| ... under other media types (never read: DERIVED) | - | 27 | text/html, `*/*`, x-pem-file, vendor `+json` |
| 2-arm `anyOf [ref, {}]` (4xx/5xx answers; never resolved, N11 reads them directly) | 1014 | 1040 | application 400 answers |
| `oneOf` 2 arms in a request body | 4 | 7 | application initiateLaunch |
| `allOf` 1 arm (ref) | 2854 | 3266 | everywhere; `GU:283` handles it |
| `allOf` 2 or 3 arms (ref + properties, ref + `{}`) | 17 | 61 | application applicationAgent; `Collect` flattens them |
| `allOf` 1 arm, inline `properties` | 0 | 2 | solutionManager typedObject (non-JSON media type: not read) |

Generator-path replica (`rep3.py`: Resolve, Collect, Operation, the ClientMethod parameters and answer, the query and path shape refusals, duplicate method names; type level, no emission). DERIVED:
| Run | Throws | Silent AnyRef from a combinator | Client bodies model / JsonElement | Target bodies model |
|---|---|---|---|---|
| Beta 10, BASE | 0 | 0 (2 `oneOf` with 1 Meaningful arm -> arm) | 58 / 0 | 10 of 12 |
| Beta 10, R1-R3 | 0 | 0; signature sha equal | 58 / 0 | 10 of 12 |
| Beta 11, BASE | **1** (`POST_`; plus 5 silent `oneOf` -> AnyRef) | 5 | 58 / 5 | stops at the throw |
| Beta 11, R1 only | 0 | 5 | 58 / 5 | 10 of 12 |
| Beta 11, R1-R3 | **0** | **2** (installRemote, installSolution) | **61 / 2** | **10 of 12** |
Other refusal paths over Beta 11 with R1 to R3: 0 Unsupported keywords (`nullable`, `not`, ...), 0 types not handled, 0 non-string enums, 0 `allOf` naming a non-object, 0 query or path shape refusals, 0 duplicate method names. `"unrecognized"` (the reserved target enum member) occurs in 0 B11 files (control: `"enum"` in 125 files). 2xx answers typed: 206 of 206 client operations in all Beta 11 runs. Hand-written callers of the 5 affected client methods: 0 (grep over src and tests outside Generated; control: 3 Generated files name `InstallRemote`).

## STATE TABLE (the kit's RULES)
WRAPPER = JSON object; keys exactly `anyOf` (array of 1) plus optional `description`.
| Row | Input | BASE | After | Pinned by | Mutant |
|---|---|---|---|---|---|
| R1 | Resolve(WRAPPER) | AnyRef(false) | Resolve(arm, name, KEY) | G01 G02 G03 G04 | mR1Off, mKeyNull |
| R2 | Meaningful(WRAPPER) | true | Meaningful(arm) | G05, G08 | mR2Off, mR2Hollow |
| R3 | Resolve(one-arm anyOf + any other key) | AnyRef(false) | NotSupportedException `an anyOf of one arm beside other schema keywords: <name>` | G07 | mR3Off (and mR1Off) |
| R4 | anyOf 2+ arms; oneOf 2+ Meaningful | AnyRef or arm 0 (`GU:295`) | unchanged | G06 (target), G08 (client) | mTwoArmFirst |
| R5 | target body not a model | throw `GU:524` | unchanged | G06 | mTwoArmFirst |
| - | non-object node, `$ref`/`allOf` beside `anyOf` (those branches win first, `GU:274`, `:281`) | as BASE | as BASE | - | - |

Mutant red sets (PREDICTED; each derived by walking every G cell under the mutant, and from Beta 10 having 0 wrappers and 0 resolved multi-arm `anyOf`, so no existing Contracts cell can change; the suite lists only G01 to G08, so an existing cell going red is a DIFFER):
| Mutant | G01 | G02 | G03 | G04 | G05 | G06 | G07 | G08 |
|---|---|---|---|---|---|---|---|---|
| mR1Off | R | R | R | R | g | g | R | g |
| mKeyNull (inline arm becomes `Box2` via `Unique`, `GU:187`) | g | g | g | R | g | g | g | g |
| mR3Off | g | g | g | g | g | g | R | g |
| mR2Off | g | g | g | g | R | g | g | g |
| mR2Hollow | g | g | g | g | g | g | g | R |
| mTwoArmFirst | g | g | g | g | g | R | g | g |
At BASE (tests first): G01 to G05 and G07 RED, G06 and G08 green (pins).

## D-DECISIONS
- D1 **R2 is required, not optional.** Without it, Beta 11 generates but 3 client bodies silently lose their model type. That is the "recognise the safe case" trap in reverse: the unsafe change is silent. G05 pins it.
- D2 **R1 passes the KEY.** This makes a component-level wrapper exactly its arm (G04). The existing `allOf`-1 and `anyOf`-2 rules pass `null`. B11 has 0 component-level wrappers, so for B11 the choice changes nothing; mKeyNull proves the cell sees the difference.
- D3 **WRAPPER is a whitelist** (`anyOf` + `description`), as measured on all 33. R3 refuses a one-arm `anyOf` that has any other key. The siblings of `anyOf` are dropped today, so reading such a node as its arm could silently lose a `type` or `properties`. Q2 widens the whitelist only by ruling.
- D4 **R4/R5 unchanged.** The kit does not turn today's `AnyRef` fallback into a throw, because that would be a new behaviour (checklist item 11). The 2 Beta 11 client bodies that are a genuine `oneOf` of two models stay JsonElement and become a named LIMIT for X394's review (Q1 a).
- D5 **Synthetic roots, not HP files, in the cells.** The cells write tiny specs to a temp root (the pattern of `InputsTests.cs:259-281`) and compare `Generate` lists. This keeps the kit off `contracts/oxpd2/hp/**` and `Generated/` (X394's paths). Each cell carries a premise control, so two `AnyRef` outputs never compare equal by accident (the a-check-that-cannot-fail lesson).
- D6 **B10 byte-equality is proved twice.** First, RegenerationTests stays green (it compares the committed Generated/ with a fresh generation). Second, a lane writer (X394's Rule 2 writer, never committed) produces a Beta 10 output sha at BASE and after, and the two must be equal.
- D7 **Step 4 B11 dry run, in lane scratch only.** It measures, for X394, what is only DERIVED here: rc 0, `WROTE <n>`, the scanJob catalogue entry, and the 5 `oneOf` body types. The BASE writer's `POST_` throw is the control.
- D8 **Size.** The kit is 10238 bytes, so the launch line lives here, not in the kit (as B2882 D9). Hosted `--total` = S2 total + 8 (8 Facts).
- D9 The commission allowed `contracts/oxpd2/generator/**`; the kit narrows OWNED to the 2 files the rules need (`GU` M, `CT/GeneratorShapeTests.cs` A).

## QUESTIONS (defaults)
- Q1 R4 for the 2 Beta 11 client bodies that are `oneOf` of two models: **(a) unchanged, JsonElement, LIMIT** / (b) throw, which blocks X394 until a `oneOf` kit.
- Q2 Widen WRAPPER to `title`/`x-*` keys: **(a) no** (0 in B11) / (b) yes.
- Q3 A mutant compile error: **(a) STOP question**.
- For Tuesday (no default): the commission said "every other combinator shape stays NotSupported". BASE does not throw there (see BLUF). If Tuesday wants (b) everywhere, it is Q1 (b) widened to every multi-arm `anyOf`/`oneOf`; Beta 10 would stay byte-equal (0 such resolved), and Beta 11 would throw at installRemote.

## MARKS
| Line | Mark | How |
|---|---|---|
| main f810c296 at 11:47:53; open PRs 0; matching-refs heads/b2886 0, b2886a 0, control b2836 4, b2883b 1 | MEASURED | `gh api` |
| Lane `.tools/b2886a-x397` absent; `x397` names in Briefs 0 (control `x394`: 2) | MEASURED | `ls`, `grep -i -c` |
| `GU:293`, `:303`, `:462`, `:521-525` texts | MEASURED | `sed -n` on the tarball |
| No existing `G0n_`/GeneratorShapeTests in Contracts.Tests | MEASURED | grep (hits only in other test projects) |
| 33 / 0 one-arm anyOf, per file; wrapper key set; 6 under application/json | MEASURED | `raw.py` and a walk over the files |
| N11 over B11: 1040 places, 16 models, 0 shape breaks | DERIVED | replica of `ClientTests.cs:291-338` |
| Throws, silent AnyRefs, body/answer types per run | DERIVED | `rep3.py` |
| Contracts Total 152 at BASE | RELAYED | X394 STATUS |
| Mutant reds; G cell BASE verdicts; B11 `WROTE <n>` | PREDICTED | reasoning above |
| `<src>` sha256: clone 6dc83945, heavy df9add82, hosted3 969fe376, mutants_c3 08e43be7, words 1863886b (= X396 S6) | MEASURED | `shasum -a 256` |

## SIDECAR LINES (`stamp_check.py` on the final kit: 10 claims, all MISS; proposed `.measured` lines)
```
7f42ad6a | read kit line 1 -> the word "reads" is prose about the generator, not a literal a seat matches (pointer)
fa48fb72 | raw.py over B11 -> 6 of 33 wrappers under application/json; GU:506 and :639 read only "application/json" (sed -n)
8d3fb749 | GU:639 sed -n -> content.TryGetProperty("application/json", ...) for 2xx answers; the cell builds its own spec (pointer)
744e9bea | ls -d '<project>/.tools/b2886a-x397' (11:47:53) -> No such file or directory (the lane must not exist)
10fb64df | sed -n 293p/303p/462p/521-525p GU at f810c296 -> the anyOf, oneOf, Meaningful and target-throw lines as WHY quotes
3002a468 | X394 STATUS Step 1 -> restore --locked-mode rc 0, build 0 Warning(s), Contracts.Tests total 152 failed 0
12ab9745 | the writer's own print, written by the seat per X394 Rule 2; nothing in the repo to match (X394 ran it: rc -6 at BASE on B11, no WROTE line)
d2f6eb48 | X394 STATUS Step 1 -> commit message file sha recorded; the rule is the kit's (no -c user.*), nothing to match
bb1e9825 | as d2f6eb48
cc033ccf | prior landing (X391 STATUS:80) -> git log --format='%h %ae | %ce' -1 printed '<sha7> <masked>@datasec.com.au | <masked>@datasec.com.au'
```

## X394 RE-RUN NOTES (what its re-stamp must re-derive)
- **S2 BASE / hosted `--total` / `--rules`.** They move to the main that holds X397's landing. The new total is X397's hosted total, which is 5949 + 8 if nothing else lands; if X396 lands too, its +1 is added. X394 Step 9's formula `S2 total + (Step 7 - Step 1)` stands.
- **"MEASURED at main e1fca7a8" and the S1 frozen-text corrections (checklist 16).** Re-read them against the new main: `contracts/oxpd2/generator/Oxpd2Unit.cs` changed, and `tests/Datasec.Suite.Contracts.Tests/GeneratorShapeTests.cs` is new. Neither is an X394 owned path, but its READ LIST `Oxpd2Generator.cs 1-60` stays valid (that file is unchanged).
- **Rule 3 counts: unchanged (DERIVED).** `Report` (`Oxpd2Generator.cs:52-62`) counts operations and component schemas from the documents. So 206 ops, 16 clients and the 16 changed rows stand. InputsTests references are unchanged too.
- **Step 5: Contracts.Tests whole Total = BASE + 0.** The 8 G cells are already in BASE at the re-run, so the BASE run includes them.
- **Q1 pins (PREDICTED values).** `ClientTests.cs:337` 1014 -> 1040 and `:338` stays 16 (N11 replica over B11, 0 shape breaks). `:396` 201 -> 206. The other named literals as X394's run prints.
- **`RegenerationTests.cs:180-181` (12 inbound ops, 10 typed): unchanged.** With R1, the scanJob body is typed again, as in Beta 10 (DERIVED).
- **Step 6 review gains two lines.** (e) The 3 client bodies initiateLaunch, exec and configurationManager import are typed as models (R2). (f) installRemote and installSolution take a JsonElement body (Q1 a LIMIT; in Beta 10 they were models, so a hand-written caller, of which there are 0 at f810c296, would not compile).
- **Step 6(b) "10 entries each gain one vendor type": unchanged**, because the content-type list is read from the document. Rule 2's "a generator exception: STOP" stays as written. X397's Step 4 B11 dry run gives X394 a MEASURED `WROTE <n>` to compare.
- **X394's clone still holds Rule 1 uncommitted at f810c296.** The re-run kit needs a fresh lane or an explicit rebase step. Its REFUSE AT ONCE "`<lane>` exists" would fire on the old lane `.tools/b2882b-x394`. So: a new kit letter (for example B2882C) with a new lane, or a stamp correction.

## LAUNCH LINE (not in the kit, size)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X397 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2886A_SEAT-X397_oxpd2-generator-b11-shapes.md'"`

## UNMEASURED
- Nothing was compiled or run. Not measured: the G cells' BASE verdicts, the mutant reds, the exact C# exception text R3 prints, and that the replica's type-level equality means byte equality of the C# emission. The emitter was not replicated; the RegenerationTests run and the Step 1/3 sha comparison measure it.
- The replica models Resolve, Collect, Operation and ClientMethod's types. It does not model emission-time refusals other than the reserved enum member (checked by grep).
- Whether X396 or X395 lands first (S2).

DRAFTER B2886: DONE
