STARTABLE: YES (main da93e8ed as expected; PR 280 and PR 281 touch 0 of X405's 15 paths; the 5 cited blobs and the 35-blob hp/ set are identical at 3ab03792 and da93e8ed; corrections below are wording and numbers only: S2, C3, S3 and W2-W4 must be re-filled before the stamp)

# B2953 REPORT: X405 stamp prep (B2935) refreshed against OXPd main da93e8ed. Datasec / OXPd_2 only

Drafter B2953, Thu 2026-12-10, measured 06:05:39-06:09:22 AEDT (`date` printed in each GET batch; the clock beside each item is that batch's). Read whole: commission B2953, prep B2935 (107 lines, 23665 B), kit B2927A (70 lines, 13057 B), the stamp checklist lesson (44 lines, 9219 B). Also read: the OWNED/PLACES/Rules parts of kits B2928A (X406), B2930A (X407), B2936A (X409), B2951A (X413), B2952A (X414). Scratch: `/private/tmp/claude-501/s/188012634586/scratchpad/b2953/`. Marks: MEASURED (instrument named), DERIVED, RELAYED, UNMEASURED.

## 1. Main, open PRs, main's ci run (MEASURED, `gh api -X GET`)
| What | Value | When |
|---|---|---|
| main (`commits/main`) | `da93e8ed1006a14add7dde3c42b2ad1ced307a2c` = expected. One parent `6ba8db43e96231775b73963e37ae6174083d7eac` (PR 280's merge), whose one parent is `3ab03792...` (B2935's BASE). Subject "Panel: a signed-in panel session left untouched ends after three minutes (#281)", committed 2026-12-09T10:26:09Z | 06:05:39, again 06:05:46 |
| PR 280 (X403 + X407 fix round) | merged 10:08:26Z, merge `6ba8db43`, head `d39bb649` (2 commits: `57e677c7` X403, `d39bb649` X407 "refuse a Body holding xmlns outside a declaration; linear normaliser patterns"), base `3ab03792`, 10 files | 06:05:39, 06:06:57 |
| PR 281 (X402 panel timeout) | merged 10:26:10Z, merge `da93e8ed`, head `667deaac`, base `6ba8db43`, 3 files | 06:05:39 |
| `compare/3ab03792...da93e8ed` | ahead 2, behind 0, 13 files = PR 280's 10 + PR 281's 3 | 06:06:12 |
| Open PRs | 0 (`pulls?state=open`) | 06:05:39 |
| main's push ci run | `48281085463` (`ci`, push, completed success; also `48281085135` "Push on main", dynamic, success) | 06:05:46 |
| Job logs (`actions/jobs/<id>/logs`, `--allow-escape-sequences` to a file, `grep -o`) | linux `total: 6150` x2, `failed: 0`, `skipped: 4`; windows `total: 6150` x2, `failed: 0`, `skipped: 21`; rules `RULES: clean (1197 files)` | 06:06:01 |
| Check runs on da93e8ed | 7 of 7 completed success (Analyze actions/python/csharp, windows, rules, secret-scan, linux) | 06:05:46 |
| For the arithmetic: 6ba8db43 ci run `48278030428` | linux `total: 6145`, `failed: 0`, `skipped: 4`; `RULES: clean (1196 files)` | 06:08:54 |

Arithmetic (DERIVED from the rows above and B2935's 6077 / 1186): PR 280 +68 cases, +10 files (its 10 `added`); PR 281 +5 cases, +1 file (its 1 `added`). 6077 + 73 = 6150; 1186 + 11 = 1197. The RULES count equals the tree's blob count at both commits (3ab03792: 1186 blobs, da93e8ed: 1197 blobs, section 2's trees), the same counting B2935 relied on.

## 2. Kit-cited blobs and the hp/ set (MEASURED, `git/trees/<sha>?recursive=1` GET, `truncated: false` at all three, 06:06:23)
| Path | 3ab03792 | 6ba8db43 | da93e8ed |
|---|---|---|---|
| `contracts/oxpd1/inputs.sha256` | 99972dd50f | 99972dd50f | 99972dd50f |
| `contracts/oxpd1/README.md` (CR) | 2d583356c4 | 2d583356c4 | 2d583356c4 |
| `contracts/oxpd1/.gitattributes` | fa1385d99a | fa1385d99a | fa1385d99a |
| `OT/ContractTests.cs` | abd065ceb9 | abd065ceb9 | abd065ceb9 |
| `OT/StubDevice.cs` (SD) | c0722ffb65 | c0722ffb65 | c0722ffb65 |
| `contracts/oxpd1/hp/` blob set | 35 blobs | 35 blobs | 35 blobs, sorted list byte-equal (`cmp`) to 3ab03792's |

Positive control: `src/Datasec.Suite.Server/Panel/PanelSessions.cs` (PR 281 modified it) differs, `543a1110ea` -> `117c15520f`, so the instrument sees a change. Paths matching `2025_01_29|faults` at da93e8ed: 0 (control `2010_04_14` 20), so the kit's REFUSE "a 2025_01_29 or faults path already at BASE" does not fire. Raw files fetched at da93e8ed for section 5 hash (`git hash-object`, no `-w`) to the same blob ids (CR 2d583356c4, ContractTests abd065ceb9, SD c0722ffb65).
DERIVED from equal blobs: every MEASURED line of the kit and of B2935 sections 1 (blob line), 3 (REFUSE inputs: BASE list sha256 `2a4d97ff...1359`, 0 CR in hp/; Rule 2's hash `4ebad7d7...664b`, 46 lines, 3311; ports 11 -> 14, 106 + 12 soapActions, 0 collisions, one addressing namespace; the cited lines `ContractTests.cs:66,70,194-196`, `SD:225,237,239,246-280,287`, `CR:5,21,22,28-31`; README simulation) holds at da93e8ed. Not re-measured: the citations in files outside these five (`Oxpd1Read.cs:117-118`, `SignInFakes.cs:300`, `repo_rules.py:111`, `ci.yml:138`), but neither PR touched them (section 3's 13 file names), so they hold too (DERIVED).

## 3. Overlap by program (MEASURED, `overlap.py`, python `-I`: glob-to-regex both ways, `**` any depth, `*` no slash; repo paths prefixed `<repo>/`, project paths `<project>/`, 06:07:27)
X405's 15 paths as B2935 built them (11 `A` under `contracts/oxpd1/hp/http__www.hp.com_schemas_imaging_OXPd_...` + 4 `M`).
| Lane | Source of its list | n | Overlap | Planted SD | Near misses |
|---|---|---|---|---|---|
| PR 280 (X403 + X407, landed) | `pulls/280/files` GET | 10 | 0 | 1 | 0 |
| PR 281 (X402, landed) | `pulls/281/files` GET | 3 | 0 | 1 | 0 |
| X406 kit B2928A (not landed: no `b2928a` ref, no STATUS) | Rule 1's 9 `A` + `M A1/Oxpd1Client.cs` + `M OV` + Q7 (a)'s `A1/README.md`, `SV/README.md` | 13 | 0 | 1 | 0 |
| X407 kit B2930A (LANDED inside PR 280: STATUS `READY B2930A-X407: d39bb649...` = PR 280's head) | `AG/**`, `AGT/**` | 2 globs | 0 | 1 | 0 |
| X409 kit B2936A (STATUS READY, docs outside the repo) | `<D>/02_architecture.{md,docx,pdf}`, `<D>/03_plan-of-attack-and-build.{md,docx,pdf}`, six `.pre-1209*` copies, `<lane>/**`, `<B>/2026-12-09_B2936A_X409_*` | 14 | 0 | 1 | 0 |
| X413 kit B2951A (running: STATUS "step 3 wait for START 09:00") | `.tools/b2951a-x413/**`, `<B>/2026-12-10_B2951A_X413_*` | 2 | 0 | 1 | 0 |
| X414 kit B2952A (no STATUS; no repo path, Azure only) | `.tools/b2952a-x414/**`, `<briefs>/2026-12-10_B2952A_X414_*` | 2 | 0 | 1 | 0 |

Controls: the planted `tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs` matched 1 in every list; near misses `.../StubDevice.cs.bak` and `tests/Datasec.Suite.Lab.Tests/StubDevice.cs` 0; X405 against itself 15 of 15; glob control (`AG/**` matches `AG/Security/X.cs`) True. Every zero above is 0 with its positive control fired.
Census of the 13 landed files (MEASURED, raw GET at da93e8ed, `/usr/bin/grep -c -E 'contracts/oxpd1|Repo\.Contracts|inputs\.sha256|Soap12Binding|GetFiles\(|StubDevice|AddressingNamespace'`): 12 files 0, `AGT/Security/SecurityCoreTests.cs` 1, at `:169`, `Directory.GetFiles(folder, "*.cs")` where `folder` (`:163`) is `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security`: a source scan, not a contract read. The `security.xsd` mentions in `AG/Security/*` are `///` comments and README text. So "nothing reads these files at run time" still holds after PR 280 and PR 281. Neither PR touched `OT/` (PR 280's tests are under `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/`), so the 77 `StubDevice.StartAsync` calls in 12 `OT` files are unchanged (DERIVED).
Note for X406 (not an overlap): X406's cells drive `A1T/StubDevice.cs` by `ForceBody`/`ForceStatus`; whichever of X405 and X406 lands second runs over the other's stub state. No owned path is shared, and X405 changes only the port count check, which the new contract files satisfy. Q3 (a) / X406's Q8 (a) cover the rebase.

PRIOR WORK census re-run (MEASURED, 06:07:56-06:08:09): 286 branches, 278 merged PRs; branches whose head is not a merged PR head, other than main: 7 (B2935 had 8; `b2919a/x403` is now PR 280's merged head). `compare/da93e8ed...<head>` for each: b2056/l3 13 files, b2259/x125 21, b2280/x131 21, b2356/x152 13, b2702a/x299 5, b2702a/x300 5, b2820/x358 6: hits on `^(contracts/oxpd1/|OT/(ContractTests|StubDevice)\.cs$)` 0 in each (control: 2 planted owned paths match 2, the Lab `StubDevice.cs` 0). `matching-refs/heads/b2927a` 0 (control `heads/b2836` 4). `x405` names in `<project>/1_Project_Definition/Briefs` 0 (control `x404` 3).

## 4. Frozen texts against the moved main (checklist item 16 / rule 9)
Grep (MEASURED, `/usr/bin/grep -n -o -i -E 'not landed|unlanded|landed|in build|in flight|branch|pending|open|owed|may land|stand-in|moving|X40[0-9]|X399|PR 2[0-9][0-9]|L14|898bfb32|18b63508|3ab03792|9aaa44ed|4249bea3|57e677c7|6077|5992|1186|1175|1197|eleven'`): kit B2927A 54 hits on 17 lines; prep B2935 314 hits (it is PART OF THE KIT per its own S1, so its texts are frozen too once stamped). Control: `contracts/oxpd1` 10 in the kit. `in build` and `in flight`: 0 in the kit (B2935's only hits are its own grep pattern, line 50). `pending`: kit line 41 only, the STATUS literal `PROGRESS B2927A-X405: PENDING`, not a state claim.
Each hit that da93e8ed falsifies, with the corrected wording:
| # | Where | Frozen text | Status at da93e8ed | Corrected wording |
|---|---|---|---|---|
| R1 | Kit line 42 (Step 1) + B2935 W3 | "Print which of X399 (PR 277), X403, X404 are on BASE"; W3 "Expected at 3ab03792: ... X403 no" | FALSE: X403 is on BASE (PR 280) | Keep the print. "Expected at da93e8ed: X399 yes (PR 277), X401 yes (PR 278), X404 yes (PR 279), X403 yes with X407's fix (PR 280, head d39bb649), X402 yes (PR 281). A print that differs is RECORDED, not a STOP." |
| R2 | Kit line 42 + B2935 W2 | "0 of the 9 others" / W2 "B2935 at 3ab03792: 0 of 8" | STALE: now 7 | "an unlanded branch touching `contracts/oxpd1`, `ContractTests.cs` or `SD`: STOP (B2953 at da93e8ed: 0 of 7; X401's, X404's, X403's and X402's branches are merged PR heads, LANDED (recorded) under X395K Step 1's rule)." |
| R3 | Kit line 48 (Step 7) + B2935 W4 | "Main moving (X399, X403, X404 may land) is EXPECTED"; W4 "Main moving (X403 via X407, or another lane) is EXPECTED" and "X403's 10 paths overlap X405's 0" | FALSE: all of X399, X403 (+X407), X404 landed, and X402 too | "X399, X401, X402, X403 (with X407's fix) and X404 have landed and are on BASE. Main moving (X406 or another lane) is EXPECTED: Q3 (a) as written. X406's 13 paths overlap X405's 0 (B2953 section 3)." |
| R4 | B2935 S2 | main `3ab03792...`, ci run 48259222365, `total: 6077`, `RULES: clean (1186 files)`, "not X403", "Predicted ... 6077 (+0), rules 1197 (+11)" | FALSE: main and all numbers moved | See STAMP TEXT S2 below. |
| R5 | B2935 C3 | "`repo_rules.py .` = S2's 1186 + 11 = 1197. Hosted ... `--total 6077 --rules 1197`" | FALSE | "`repo_rules.py .` = S2's 1197 + 11 = 1208. Hosted at the push: `--total 6150 --rules 1208` (Q4 a: +0 cases). If main moves, Step 7's words govern." Note: the OLD predicted 1197 equals the NEW base count, so a seat reading the stale C3 would see a "match" at Step 5 when its count is wrong by 11: the stale number cannot be left anywhere the seat reads. |
| R6 | B2935 S1 "LANDED SINCE DRAFTING" | "PR 278 (X401) at 9aaa44ed and PR 279 (X404) at 3ab03792" | INCOMPLETE | "PR 278 (X401) at 9aaa44ed, PR 279 (X404) at 3ab03792, PR 280 (X403 + X407) at 6ba8db43, PR 281 (X402) at da93e8ed; none touched an owned path other than X401's two, which BASE holds (B2953 section 3)." Also S1's C3 summary "(`repo_rules.py .` = 1186 + 11 = 1197; hosted `--total 6077 --rules 1197` ...)" -> "1197 + 11 = 1208; hosted `--total 6150 --rules 1208`". |
| R7 | B2935 S3 | "%2060 T01 (B2914A, STOPPED 19:05:41, on HOLD) ... If X407 is launched first, its pane is allowed" | FALSE: panes changed; X407 landed | See STAMP TEXT S3 below (panes are Tuesday's to re-print at the stamp). |
| R8 | B2935 W7 / kit line 35 | "Disjoint by program ... from X399, X400, X402, X403, X404, R443/R444 and L14's" | TRUE, still | No change; add "B2953 re-ran it at da93e8ed against PR 280, PR 281, X406, X409, X413, X414: 0". |
| R9 | Kit lines 50, 59 + B2935 W5, W6 | read-back cells "X404's and L14's" / OWED | Unchanged by PR 280/281 (X406 = L14 not landed) | W5/W6 as B2935 wrote them, plus B2935's open question 8 if Tuesday has not ruled it (UNMEASURED here whether it was ruled). |
| R10 | Kit line 3 (WHY) + B2935 W1 | "X401 not landed"; W1 "same blobs at 18b63508, 9aaa44ed and 3ab03792" | W1 TRUE but short | W1 + "and at 6ba8db43 and da93e8ed (B2953 section 2)". |
| R11 | B2935 W8 | "re-run at 3ab03792 by B2935: unchanged, plus PR 279's 13 files read 0 contract files" | TRUE but short | + "and PR 280's 10 and PR 281's 3 read 0 (B2953 section 3)". |
| R12 | Kit line 3 + 14/44 "eleven" | `SD:239` `over eleven ports` | TRUE (SD blob unchanged) | No change. |

## 5. Read-list byte sum (MEASURED: repo paths by raw GET at da93e8ed + `wc -c`, local paths `wc -c`, 06:08:31)
The kit's READ LIST (line 56) plus the READ WHOLE the stamp adds (kit, B2935):
| Path | Instruction | Whole B | As instructed B |
|---|---|---|---|
| `<project>/CLAUDE.md` | whole | 12166 | 12166 |
| kit B2927A (unstamped; the stamp adds its slots) | whole | 13057 | 13057 |
| prep B2935 (S1: "sections 2-5 ... read them whole") | whole (sections 2-5 at least) | 23665 | 23665 |
| `CR` = `contracts/oxpd1/README.md` | whole | 5322 | 5322 |
| `OT/ContractTests.cs` | 1-95, 150-210 | 9726 | 6700 |
| `SD` | 215-290 | 28540 | 3935 |
| `OT/TestServiceTests.cs` | 25-45 | 13871 | 1344 |
| `X395K` (`<briefs>/2026-12-09_B2887A_SEAT-X395_...v2.md`) | Steps 1, 5-7, 9 (lines 34, 43-45, 47) | 19046 | 2507 |
| **Total** | | **125393** | **68696** |

Plus this report, if the stamp makes it part of the kit: its own size (`wc -c` after writing) is under 20 KB, so at most ~145 KB whole-file and ~89 KB as instructed. **Not over 150 KB** either way (DERIVED from the rows). If Tuesday folds the corrections into S-slots rather than citing this report, the as-instructed sum stays at 68696 B + the stamp's slot text.

## 6. Predicted counts re-derived (DERIVED from section 1 and the kit's own A paths)
- RULES at the push: da93e8ed's 1197 + Rule 1's 11 `A` = **1208** (was 1197 in B2935 C3/S2).
- Hosted total at the push: da93e8ed's **6150** + 0 (Q4 a: no new case) = **6150** (was 6077). With Q4 (b): 6151.
- Rule 2 list hash `4ebad7d7...664b`, 46 lines, numstat added 3311, C01 35 -> 46, ports 11 -> 14: unchanged (the base list, CR, ContractTests and SD blobs are equal at da93e8ed, section 2).
- Step 1's local Totals (`OT` whole, whole solution, AGT whole for Step 4): UNMEASURED here (no dotnet); AGT whole now includes PR 280's `SecurityCoreTests` (+68 hosted cases came from PR 280), so Step 4's AGT run is larger than at 3ab03792; Step 4 compares against Step 1's own measured Totals, so no frozen number changes.

## STAMP TEXT (proposed; Tuesday decides)
- (S1) Use B2935's S1 with: "Stamp preps B2935 sections 2-5 AND B2953 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2953_X405-PREP-REFRESH_REPORT.md`) sections 2-6 are PART OF THIS KIT; where they differ, B2953 WINS (it is measured at da93e8ed, B2935 at 3ab03792)." Replace LANDED SINCE DRAFTING by R6's text. Replace its C3 summary by "C3 (`repo_rules.py .` = 1197 + 11 = 1208; hosted `--total 6150 --rules 1208` unless main moves, then Step 7's words)". Add to CORRECTIONS: "R1-R3 (B2953 section 4: Step 1's expected print now has X403 and X402 on BASE; PRIOR WORK 0 of 7; Step 7's main-moving list is X406 or another lane)".
- (S2) BASE (main sha40; hosted Total; rules count): main `da93e8ed1006a14add7dde3c42b2ad1ced307a2c` by GET at `<date>` (PR 281; parent 6ba8db43 = PR 280; ci run 48281085463: linux and windows `total: 6150`, `failed: 0`, skipped 4 / 21; `RULES: clean (1197 files)`; check runs 7 of 7 success; measured by B2953 from its job logs at 06:06:01 AEDT 2026-12-10). Holds X399 (PR 277), X401 (PR 278), X404 (PR 279), X403 + X407 (PR 280), X402 (PR 281). Predicted at the push: total 6150 (+0), rules 1208 (+11). Main moving while you run is expected: Step 7 and Q3 (a).
- (S3) PANES AND SLOT: re-print at the stamp with `date`. B2953 saw at 06:09:03 AEDT: `%0` Tuesday; `%2087` "OXPd_2 passkey test window build" (X413, waiting for its 09:00 START per its STATUS); `%1519`, `%1520`, `%2088`, `%2089` KamilsMacStudio shells; `pgrep -fl launch_when_cool` and `pgrep -fl heavy.py` printed nothing (rc 1). Proposed: "ONE OXPd heavy slot via heavy.py. Refuse only a pane already named `Datasec/OXPd2-X405`. X413's pane is allowed (no repo path; 0 overlap, B2953 section 3). If X406 is launched first, its pane is allowed (0 overlap)." Drop B2935's T01 and X407 sentences.
- (S4)-(S7): no change from B2935 (no landing touches them). Note S7's timings assume one BASE heavy; the AGT whole run in Step 4 is now larger by PR 280's cells (UNMEASURED duration).

## UNMEASURED
- Local dotnet Totals at da93e8ed (Step 1's numbers) and how long AGT whole now takes: no dotnet run (fence).
- Whether Tuesday ruled B2935's open question 8 (read-back cell owner): no decision store read.
- `<src>` tool sha256 (S6), the zip sha256, `.tools/b2927a-x405` absence, dotnet version: not re-run (none is changed by a GitHub landing; B2935's 19:19:20 values stand until the stamp's re-check).
- Citations outside the five blobs (`Oxpd1Read.cs:117-118`, `SignInFakes.cs:300`, `repo_rules.py:111`, `ci.yml:138`) not re-printed; DERIVED unchanged because neither PR's 13 files includes them.
- Whether X409's READY docs (which describe main 3ab03792) need X405 named: outside this lane.

## Outside the fences
None crossed. What I ran: `gh api -X GET` only (with the OXPd_2 `GH_CONFIG_DIR`, repo `repos/datasecau/OXPd_2/...` named): `commits/main`, `commits/6ba8db43`, `pulls?state=open`, `pulls?state=closed` (and `--paginate` merged list), `pulls/280`, `pulls/281`, `pulls/{280,281}/files`, `pulls/280/commits`, `compare/3ab03792...da93e8ed`, `compare/da93e8ed...<head>` x7, `actions/runs?head_sha=...` x2, `actions/runs/48278030428/jobs`, `actions/runs/48281085463`, `commits/da93e8ed/check-runs`, `actions/jobs/<id>/logs` x5 (with `--allow-escape-sequences`, output to scratch files), `git/trees/<sha>?recursive=1` x3, `git/matching-refs/heads/{b2927a,b2836,b29}`, `branches --paginate`, raw `contents/<path>?ref=da93e8ed` for 17 files. Local: `wc -c`, `sed -n`, `/usr/bin/grep`, `awk`, `cmp`, `shasum`, `ls`, `tail` on briefs and scratch; `git hash-object` (no `-w`) on scratch copies; `python3 -I` (`overlap.py` and sums) in scratch; `tmux list-panes -a`, `pgrep -fl`. No git write verb, no dotnet, no launch, no stamp, no card, no post, no mail; nothing under `4_Credentials` or `3_Access_Keys` opened (`GH_CONFIG_DIR` set as an env value only). Writes: scratch files and this one report.

DRAFTER B2953: DONE
