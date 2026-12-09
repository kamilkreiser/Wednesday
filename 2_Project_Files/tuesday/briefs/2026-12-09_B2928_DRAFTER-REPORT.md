# B2928 DRAFTER REPORT: kit B2928A, seat X406, lane L14 (OXPd 1.9 Action/Security client calls + operator verbs) (finishing drafter for Tuesday s516, Wed 2026-12-09, written ~18:19)

This finishes a drafter run that died with its parent session. The kit was already on disk (14061 B, unstamped). I read it whole and checked it against the commission (section B2928 plus Common), the form model X404 (B2920A) and its stamp prep B2921. I made two corrections in place. The original is kept beside the kit as `...client.md.pre-b2928-finish` (`cmp` equal before the edits).

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2928A_SEAT-X406_oxpd1-action-security-client.md`
- **Size:** 14205 B unstamped, 0 non-ASCII bytes, READ-WHOLE line last.
- **Against the 14 KB limit:** under it if 14 KB means 14336 B (the KiB reading B2921 section 11 uses: 12 KB = 12288 B). Over by 205 B if 14 KB means 14000 B. The original was already 14061 B, so it was over on that reading too.
- **Against the 12 KB target:** over by 1917 B.

## CHANGED IN THE KIT (2 edits, each OLD text counted exactly once before it was replaced)
1. **OWNED PATHS, STOP list.** Old: `contracts/**` and `A1T/ContractTests.cs` = X405's. New: `contracts/**`, `A1T/ContractTests.cs`, `A1T/StubDevice.cs` = X405's: cells drive the stub by `ForceBody`/`ForceStatus` only.
   - **Why:** X405's kit Rule 4 changes `StubDevice.cs:237,239` (11 -> 14 ports), and its OWNED list holds it. B2927 F4 asked that X406 list both files as STOP.
   - **Before the edit:** the kit named `ContractTests.cs` (1) but not `StubDevice.cs` (0), counted by program. Yet Step 2 and the READ LIST use the stub.
   - **After the edit:** each is named 1 time (control `contracts/**` 1).
   - **The stub works for X406 without an edit (MEASURED, stand-in tarball):**
     - `StubDevice.cs:298` maps every `POST /hp/device/webservices/OXPd/{service}`, so `ActionService` and `SecurityService` reach `Answer`.
     - `:339` records `SeenRequest` (path, Authorization, wsa:Action, body child) before any judgement.
     - `:358-374` return `ForceStatus` and `ForceBody` before the binding lookup or the Basic check (`:403-407`).
     - So the X406 cells need nothing from X405, and X405's 11 -> 14 change does not touch them.
2. **PLACES, `<src>`.** Old: "S6's folder". New: the explicit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a`, as X404 and X405 name it.
   - **Why:** the S6 slot holds sha256 values, not a folder, so "S6's folder" left `<src>` undefined.
   - **Tools (MEASURED `shasum -a 256` at 18:18):**
     - clone.py `6dc83945...8f62`
     - heavy.py `df9add82...9c28`
     - hosted3.py `969fe376...44ce`
     - words.py `1863886b...7ea`
   - These equal X404's stamped S6.

I tried a third edit (a note that Q7 a's READMEs follow X399/X401) and reverted it to save bytes. REFUSE AT ONCE already covers it.

## CHECKED AND FOUND SOUND (by program; script `/private/tmp/claude-501/s/364665198871/scratchpad/b2928f/overlap.py`)
- **Sections:** each of WHY, RULES, CENSUS, PLACES, REFUSE AT ONCE, THE WORK, SECURITY, "READ LIST, HEAVY, HOLDS", "Questions with defaults" and Stamp appears once (control heading 0).
  - Stamp slots S1-S7: 1 each (control S8: 0).
  - Last line: `READ-WHOLE-BY-TUESDAY: ____`, the only line of its kind.
- **The B2921 errors are avoided:**
  - Step 5 counts rules as S2's count + `git diff --name-status <BASE> | grep -c '^A'`.
  - Q8 (a) says main moving is the expected path.
  - Step 1 says "WITHOUT its `git grep -w FindLink/WaitEnd`".
  - Step 2 prints the CASE count with each InlineData row counted, and Step 7 uses `--total <S2's + Step 2's>`.
- **The commission's B2928 items are all present:**
  - the 8 client calls and 3 verbs, dry run unless `--execute`;
  - verbs in `SV/Oxpd1/`, confirmed against the nearest pattern (`Oxpd1OnboardAgentVerb.cs` and the enrol verb dispatched from it);
  - FR-1's per-device clientId record as Q1 with a default over `ISecretStore` only;
  - the contract read-back cells as Q6, owed to after L11;
  - REFUSE AT ONCE needs X403 on BASE (and X399 and X401 if Q7 = a), and says X404 and X405 are NOT needed;
  - no device run;
  - lane, branch, launch name and opus are as commissioned;
  - PRIOR WORK is present.
- **WHY citations spot-checked (MEASURED, `sed -n`/`grep` on the dead drafter's tarball of 898bfb32, jar extracted by B2927, `tr -d '\r'`); all hold:**
  - `A1/Oxpd1Client.cs:132-143`: `SendAsync` is called at `:143`, and `SendAsync` (`:183-184`) already takes `moreSecrets`, so Rule 2 is one parameter passed through.
  - `A1/Oxpd1Soap.cs:67` `Envelope`; `Placeholder` is at `:34`.
  - `A1/Oxpd1Read.cs:75` is `ServicePathPrefix`.
  - `A1/Oxpd1Scan.cs:679`.
  - `A1/Oxpd1Writer.cs:620`, the dry-run branch.
  - `OV:70-73` IsVerb, `:116-120` the chain, `:285` serial as the device key, `:13-24` "no route reaches them".
  - `Oxpd1CallbackCredentials.cs:68-86` (MaxDeviceKeyLength 64: a 57-character serial + `-action` = 64, so the LIMIT holds).
  - `SecretStoreCallbackHashStore.cs:16`.
  - `Oxpd1CredentialedOnboarding.cs:112`.
  - The jar shapes: `ActionSoap12Binding.wsdl:21-79` has 6 soapAction, `SecuritySoap12Binding.wsdl:21-52` has 4. `action.xsd:279,284,346,506` and `security.xsd:63,76,135,163,223` are the elements the kit names.

## MAIN AND DEPENDENCIES (GET 18:17, project GH_CONFIG_DIR)
- **Main moved since drafting:** it is now `4249bea3258e4b7977f6f332570aec6551f69f3a` (PR 277 = X399 landed, 1 ahead of 898bfb32). The compare touches only `SV/Oxpd1/PhoneLinkRoutes.cs`, `SV/README.md` and `ST/PhoneLinkCrossSiteCellTests.cs`, so none of the kit's cited lines moved. The stamp's S2 takes the new main.
- **X401:** open as PR 278 (`18b63508`, 1 ahead and 1 behind main).
- **X403:** `57e677c7` is not on main (1 ahead, 1 behind). `AG/Security/IOxpd1SecurityKeyStore.cs` at 4249bea3 returns 404.
- **Consequence:** the kit's REFUSE AT ONCE fires today. X406 cannot launch until X403 lands, and under Q7 (a) X401 must land too. This is by design.
- **Name and lane checks:**
  - `matching-refs/heads/b2928a`: 0 (control `heads/b2836` 4).
  - `x406` names in `<project>/1_Project_Definition/Briefs`: 0 (control `x404` 3).
  - `<project>/.tools/b2928a-x406` does not exist.
  - No pane is named `Datasec/OXPd2-X406`. Panes at 18:18: %0 Tuesday, %2060 the B2914A/T01 seat, %2057 the action route (X404), and host panes.

## OVERLAP BY PROGRAM (fnmatchcase both ways; X406's paths are parsed from the kit's own Rule 1-2 and OWNED PATHS tokens, with abbreviations expanded from its WHY line)
- **X406's paths:** 13 = 11 core + 2 READMEs that exist only if Q7 = a.
- **Where each lane's list comes from:**
  - The real lane files `<project>/.tools/<lane>/gate/owned_*.txt` for X399 (3), X401 (39), X403 (10) and X404 (13, including `M ST/AgentRouteCellTests.cs` per ANSWER-1, plus the kit's 3 globs).
  - The kit text for X400 (3) and X402 (3); neither has a lane folder.
  - X405's kit: 11 `A` (the B2927 `new11.txt` list) + 4 `M`, including `StubDevice.cs` and `ContractTests.cs`.
  - R443/R444: the 4 records files, all outside the repo.

| Lane | Core overlap | Q7 a README overlap | Planted control |
|---|---|---|---|
| X399 | 0 | 1: `SV/README.md`, X399 landed in PR 277, so sequential | 1 |
| X400 | 0 | 0 | 1 |
| X401 | 0 | 1: `A1/README.md`, PR 278; REFUSE needs X401 on BASE under Q7 a | 1 |
| X402 | 0 | 0 | 1 |
| X403 | 0 | 0 | 1 |
| X404 | 0 | 0 | 2 (file + glob) |
| X405 | 0 | 0 | 1 (a second plant, `StubDevice.cs` itself, also 1) |
| R443/R444 | 0 | 0 | 1 |

- **X404's `SV/Oxpd1/Action*.cs` glob:** it does not match X406's `SV/Oxpd1/Oxpd1ActionAgentVerb.cs`, which starts with `Oxpd1` (checked by fnmatchcase).
- **X405 and X406 are disjoint:** 0 shared paths.

## FOUND
- **F1 (corrected):** `StubDevice.cs` was missing from the STOP list, as described under CHANGED 1.
- **F2 (corrected):** `<src>` was undefined, as described under CHANGED 2.
- **F3 (for Tuesday, not a kit change):** the kit is over the 12 KB target and close to the hard limit (see the size lines at the top). If Tuesday wants room for the stamp's corrections, these could move to this report:
  - the WHY PRIOR-WORK branch counts, which Step 1 re-measures anyway;
  - the CENSUS line.
- **F4 (for the stamp):** S2 is main `4249bea3`, or later. X399 is now landed, which satisfies one of Q7 (a)'s two conditions.

## TESTED
- The overlap program above, with a planted control per lane.
- Section, slot and last-line counts by program.
- An ASCII scan.
- OLD text counted once for each edit; the writes used a temp file + `os.replace`.
- Tool sha256s.
- The GitHub GETs listed above.
- The tmux pane list.
- Citation spot-checks.

## NOT TESTED
- No build, test or `repo_rules.py` run.
- Not every WHY line was re-read. Spot-checked: 15 code and 9 jar citations; the rest are the dead drafter's MEASURED values, carried as written.
- X403's files were not re-read at `57e677c7`. The kit's names `IOxpd1SecurityKeyStore`, `Oxpd1SecurityCredentials.Issue/IssueResponseKey/Forget` and `PublicKeyPem()` are the dead drafter's (the copies are in `/private/tmp/claude-501/s/793263538473/scratchpad/b2928/x403/`, not re-checked).
- No hosted totals or rules count read for the new main; that is the stamp's S2 job.

## HOW
- I worked from the dead drafter's scratchpad `/private/tmp/claude-501/s/793263538473/scratchpad/b2928/`: the 898bfb32 tarball and its `overlap.py`. Its hand-typed lane lists were replaced by the real `owned_*.txt` files.
- From B2927's scratch I used the extracted jar and `new11.txt`.
- I ran `gh api` GETs only.
- I wrote only the kit (in place), its `.pre-b2928-finish` copy and this report. Nothing was launched, stamped, pushed, posted, mailed or messaged, and I wrote nothing under `!CODING`.

## LAUNCH LINE
Seat X406, kit B2928A, launch name `Datasec/OXPd2-X406`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2928a-x406`, branch `b2928a/x406-oxpd1-action-security-client`, level opus (claude-opus-5-5), gate G1. It launches after X403 lands and Tuesday stamps S1-S7; under Q7 (a), X401 must land first too. It runs no device step, so it is not bound to the T01 19:00-20:30 window, but it needs ONE OXPd heavy slot.

## OPEN QUESTIONS (defaults in the kit)
- Q1 FR-1 record: (a) `SV/Oxpd1/SecretStoreSecurityRecords.cs` over `ISecretStore`, with `IsDeviceClient` comparing with `FixedTimeEquals`.
- Q2: (a) `<serial>-action`.
- Q3: (a) `Oxpd1ActionRoute.Path` if X404 is on BASE, else the constant.
- Q4: `reserved` = 0.
- Q5: (a) the token is kept.
- Q6: (a) read-back cells are owed to after L11.
- Q7: (a) READMEs.
- Q8: (a) rebase.
- Q9: (a) TriggerAction as a client call only.
- **For Tuesday:** whether "14 KB" means 14336 B (the kit passes) or 14000 B (cut about 205 B, per F3).

DRAFTER B2928: DONE
