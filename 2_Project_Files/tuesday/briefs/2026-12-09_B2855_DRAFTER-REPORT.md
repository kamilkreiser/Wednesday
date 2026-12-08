STARTABLE: A (B2855A, X380, P5) YES; B (B2855B, X381, P6) YES; C (B2855C, X382, P7) YES; D (B2855D, X383, R) YES. All four can start after Tuesday's Stamp. None needs a word from Kam. Kit D files one item AS a product question, with a `NEEDS KAM:` line (N4, the Unicode-authority issuer). Drafter B2855, Wed 2026-12-09, about 01:13 to 01:35 AEDT.

## BLUF
Four kits from SWEEP-0110, lanes P5, P6, P7 and R. `stamp_check.py` exits 0 on all four (26, 19, 23 and 33 claims measured).
- **Main moved since the sweep.** PR 255 landed as `6c27f4ea` at 14:11:35Z. Main by GET is `6c27f4ea28d0411f552fae1ad0cb5fedfd42a2b3`, read at 01:15 and again at 01:31. Open PRs: 253 and 256 only.
- **Hosted numbers at that main.** I ran `hosted3.py 6c27f4ea... --total 5909 --rules 1172 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. It printed `HOSTED 6c27f4ea...: PASS` on push run 48078520732, with `total: 5909` four times and `RULES: clean (1172 files)`. Output is in the scratchpad at `hosted6c27.out`.
- **Line pointers.** Every cited line was re-read at `6c27f4ea` from a GET tarball, by `grep -n` or `awk NR==`.
- **R-a's .cs line is free.** PR 255 has landed, and kit D says so.

## Per kit
| Kit | Path (bytes) | Owned | Gate | Model | Hosted total |
|---|---|---|---|---|---|
| A X380 P5 | `2026-12-09_B2855A_SEAT-X380_oxpd2-p5-entra-summary-and-issuer-cell.md` (11457) | M `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs` | **G1** (part two pins a sign-in check); part one alone would be G2 | Opus, row C3 `:93` | S2 + 1 |
| B X381 P6 | `..._B2855B_SEAT-X381_oxpd2-p6-teams-address-ends-host-c1.md` (11797) | M `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs` | G2 tests | Opus by `OXPd_2/CLAUDE.md:7` (row C2 `:92` says Sonnet; the project file wins, and the kit says so) | S2 + 6 |
| C X382 P7 | `..._B2855C_SEAT-X382_oxpd2-p7-scrub-touching-and-basic-rows.md` (11640) | M `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScrubOrderTests.cs` | **G1** secret scrubbing | Opus, row C3 | S2 + 2 |
| D X383 R | `..._B2855D_SEAT-X383_oxpd2-r-records-sweep-0110.md` (13453) | `BACKLOG.md` (root, outside git) + M `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs`, M `src/Datasec.Suite.Server/README.md` | G2 docs/records | Opus by CLAUDE.md:7 (the table has no records row) | S2 + 0 |

- **Model id:** `claude-opus-5-5`, from `models_latest.json:37`.
- **Rules count:** no kit adds a tracked file, so it stays 1172.
- **Read lists** were summed by program over the files at `6c27f4ea`, kit included:
  - A: 47 KB
  - B: 42 KB
  - C: 36 KB
  - D: 140 KB. That covers the sweep, six verdicts whole and 21 tick-candidate items. It is under 250 KB, and kit D has the seat stop ticking at about 60% context.
- **Sizes are over the 6-10 KB band.** A, B and C are 11.5-11.8 KB after three trimming passes. D is 13.5 KB: it is a records kit with two parts, and frozen texts for seven items plus a tick list. All four kits stand alone: the 247/204 signatures are written inline, not cited.
- **Seat numbers:** X380-X383, in commission order. A grep of the briefs file names for `X37[6-9]|X38[0-9]` found only B2854's X376-X379. A content grep for `X38[0-3]` over the briefs newer than B2836's report hit only the commission. `ls .tools | grep -c b2855` printed 0.
- **READY lines:** `READY B2855<L>-X38<n>: <sha40>`. A bash `case` test printed MATCH against the `status_watch.sh:56` pattern `"READY B"[0-9]*`. HANDOVER and STOPPED lines also matched, and a planted `READY XB2855` did not match, so the control fired.
- **Stamp slots:** each kit has 8 runs of four underscores (S1-S7 plus READ-WHOLE). The last line is `READ-WHOLE-BY-TUESDAY: ____`.

## Premises re-measured at 6c27f4ea
- **P5**
  - The `EntraTests.cs:18` sentence stands; E25 is at `:645`; `IdTokenReader.cs:81` holds the compare (count 1); `EntraSignIn.cs:117` stands.
  - **The sweep's NOT MEASURED item for part two is answered.** It can be driven without a socket. `IdTokenReader` is `internal static`. The csproj's `InternalsVisibleTo` names the test assembly (`:8`). `IdTokens.Make`/`Good` build unsigned tokens in memory. So E26 calls `IdTokenReader.Read` directly.
  - The premise that `AbsoluteUri` keeps the Unicode host is RELAYED from the X360 gate's probe. E26's first assertion is its control, with a STOP question if it fails.
  - `E26_` is free: `git grep --no-index -P '\bE26_'` gave rc 1, and the `\bE25_` control gave `:645`.
- **P6**
  - M14 is at `:321`, M15 at `:336`, AddressWith at `:342` and AssertAddressRule at `:357`. In `TeamsMessages.cs`, `:223` holds `&& IsPrintableAscii(cleaned)` and `:241` holds the char test.
  - `M16_`/`M17_` are free; the M15 control gave `:336`.
  - `u0090` appears on 0 lines of the test file (control `u0085`: 1). So the mutant mC1Gap is killed only by M17's loop (DERIVED).
- **P7**
  - `Oxpd1Soap.cs:458` holds the strict `runs[i].Start < end`, so touching occurrences give TWO placeholders (DERIVED). That agrees with the PR 104 review. The seat's first run is the measurement.
  - By python: `base64("admin:inner-secret-0002")` is 32 characters ending `MDI=`. That gives an overlap of 4 for the basic-overlap row.
  - `"touching"`/`BasicOfInner` are free; the control `"self-overlap"` hit 2 lines.
- **R**
  - BACKLOG.md is 1152624 bytes with 0 non-ASCII bytes. Its sha256 starts `76f95d67`; mtime is 8 Dec 11:57. The last item is 423 (`:3319`) and the heading is at `:3327`. `^42[4-9]\. ` matched 0 lines; the control `^423\. ` matched 1.
  - **The sweep did not re-read R-g's Onboarding README K6 line; I did.** `src/Datasec.Suite.Onboarding/README.md:118` says "`Unknown`, or a throw: ... the device may hold either key". By reading, that is the same clause that is untrue for the NotWritten ends (DERIVED). Kit D files it as a point of N6, or the seat drops it with proof.
  - **New find: R-a has a README twin.** `src/Datasec.Suite.Server/README.md:696-698` makes the same one-line-but-one-exception claim. No open branch owns it, and no test reads either text (`git grep -c` over `tests/`: 0 and 0). Kit D fixes both (Q1 default a).
  - All of R-i's cited lines still hold at `6c27f4ea`: `:470-471` (not :471 alone), `SharePointFiles.cs:210`, the Lab README (`only a mode changed by hand` 0, control `by hand` 2), `DeviceCodeSignIn.cs:336`, `EndUserSessionTests.cs:196-199` and `PanelSignOutDeviceTests.cs:46-48, 235-236`. So do `Oxpd1OnboardAgentVerb.cs:167/:184` and `PanelPhoneSignInCellTests.cs:23`.
  - PR numbers by GET: X360 = 248, X366 = the 242 round, X367 = 252, X369 = 250, X372 = 254, X373 = 255, X374 = 253 (open).

## Census (the "every test reaching the mutated line" lesson)
Test projects that reach each mutated product project, found by a program over every csproj's ProjectReference graph at `6c27f4ea` (59 projects):
- **Entra:** Entra tests, Server tests.
- **Teams:** Teams tests, Server tests.
- **Adapters.Oxpd1:** Adapters, Lab, Onboarding and Server tests.

Each kit runs its mutants through `mutants_c3.py` on its own suite, with MATCH required. For every other suite in the list, it does `apply`, then a heavy build and a whole run, then `undo`. Failed must be 0; a lone 247/204 class gets one re-run; anything else is a STOP question.

## Partition (by program)
`scratchpad/d2855/partition2855.py` checks X380-X383 against B2854's X376-X379, PR 253's files and PR 256's files. B2854's paths come from its kits' alias lines (`PT`, `VB`, `VT`, `CT`); the PR files come by GET. Result: `PARTITION: 0 shared paths`, rc 0. Control: planting the Server README into X378 printed `X378 vs X383: shared paths 1`, rc 1, so it FIRED.

B2854B's kit itself says the `Oxpd1OnboardAgentVerb.cs` summary "belongs to the records lane", which agrees. C shares its test project with PR 253 (`ClientTests.cs`): a heavy neighbour, not a conflict.

## D-decisions
- **D1 Seat ids for R.** I used X383 as the commission orders, not the `SEAT-R4xx` form of earlier records kits.
- **D2 Part II on a branch.** Kit D's doc fix goes on a branch (`b2855d/x383-...`), pushed for Tuesday to land. The BACKLOG part writes the root file directly. So the kit's READY line carries a sha, and the line before it carries the records summary.
- **D3 Tick scope in kit D.**
  - Tick candidates: 409 (PR 254 landed), 404, 418, 376 and 310 (all parts required).
  - Evidence lines only: 302, 251, 266.
  - Then the commit-subject list, stopping at about 60% context.
  - 417 and PR 256's items are touched only if they have landed at the seat's GET.
- **D4 P6 host rows are measure-only.** I could not tell whether the rule or the platform's address parse refuses DEL or NEL in a host. So `mHostUnchecked` is recorded, never a STOP. The end-row mutant needs at least one end row red.
- **D5 No kit-tools folder.** Each kit copies the pinned tools READ-ONLY from `fleet/state/s487/d2830/kit-tools-a/`. Their sha256 matched B2836's at drafting (`6dc83945`, `df9add82`, `969fe376`, `08e43be7`, `1863886b`).

## Questions for Tuesday (defaults; none needs Kam)
- **A** Q1 part two in: (a) yes. Q2 E26 on E25's second row too: (a) no. Q3 compile error = STOP: (a).
- **B** Q1 start-of-address rows: (a) no. Q2 a character after the `&action=default` cut: (a) no. Q3: (a).
- **C** Q1 an O02 Basic row: (a) no. Q2 the touching values are Inner then Elsewhere: (a). Q3: (a).
- **D** Q1 include the README twin: (a) yes. Q2 the K6 README half as a point of N6: (a). Q3 the commit-subject ticks, stopping at ~60%: (a).
- N4's product question (refuse at construction, or compare on `IdnHost`) is filed AS a question with a `NEEDS KAM:` line. That needs nothing from Tuesday now.

## Step inputs (MEASURED LITERALS rule 4)
- Step 1 makes the lane, the tool copies (from `<src>`, which exists), the owned list and the commit message (from kit text), and the clone at S2. Step 2's cells use BASE files plus Rules text.
- The mutant JSON is written by the seat in Step 3, before its run. Census runs use Step 3's JSON.
- hosted3 takes Step 4's rules count.
- D Step 2's probe needs the before-copy it makes itself. D Step 3 needs Step 1's clone.
- No step needs a later step's file.

## NEVER RUN / UNMEASURED
- **Nothing was built, compiled or tested in OXPd** (no lock was held), so none of the NEW texts were compiled:
  - E26
  - M16/M17 and AddressAt
  - the O01 rows and the BasicOfInner field
  - mutants mIssuerOnIdnHost, mC1Gap, mEndUnchecked, mHostUnchecked, mTouchJoined and mLaterEndDropped
  - D's `///` lines

  Each kit tells the seat to compile once and STOP on an error.
- **Unmeasured predictions:**
  - whether `AbsoluteUri` keeps the Unicode host on this machine (RELAYED; E26's control)
  - which M16 rows each mutant reds
  - whether the address parse accepts a trailing DEL or NEL
  - the touching row's actual output (DERIVED)
- **Kit D's 13 commit-subject items** (401-419) were not read at line level by me; the seat checks each one.
- **Not read:** Jira, panes, the card store, and gitleaks' view of the synthetic base64.

## Outside the fences
None. I wrote:
- in `tuesday/briefs/`: the four kits, four `.measured` sidecars and this report
- in the session scratchpad: `m6c27/`, `tree6c27/` (a GET tarball with `certificates`, `*.key`, `*.pem` and `*.pfx` excluded at extraction), `t6c27.tgz`, `hosted6c27/`, `hosted6c27.out`, `rules6c27.log` and `d2855/`

No `cd` was run in the OXPd project or the briefs folder. One `cd /dev/null` slipped into a subshell in my scratch reads and ran with no effect. No credential file was opened: GH_CONFIG_DIR was passed as a variable only. Every git call was a read verb (`git grep --no-index` on the scratch tree), and every gh call was `-X GET`. B2854's kits were read only, for their owned paths.
