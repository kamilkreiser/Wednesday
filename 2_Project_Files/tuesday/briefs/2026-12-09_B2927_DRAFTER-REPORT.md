# B2927 DRAFTER REPORT: kit B2927A, seat X405, lane L11 (OXPd 1.9 Action/Security contract files) (drafter for Tuesday s516, Wed 2026-12-09, written 18:10)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2927A_SEAT-X405_oxpd1-19-new-contracts.md` (13057 B unstamped, ASCII only, Stamp S1-S7 blank, READ-WHOLE line last). Over the 12 KB target by 769 B, under the 14 KB limit. If a cut is wanted, the CENSUS bullets can move to this report.

**Main read at drafting:** `898bfb32fb0c1826d6925f38e12840791fc4ccec` (GET 18:02:07 and again at 18:08:00, unmoved). Open PR: 277 (X399). Not landed: X401 `18b63508` (hosted run 48244453724 success, gate GO WITH FINDINGS) and X403 `57e677c7`.
**What the kit assumes:** X401 is LANDED on BASE. This is a REFUSE AT ONCE line, checked by program: the list's sha256 is `2a4d97ff...` and BASE's `hp/` has no CR. X399, X403 and X404 may or may not be landed. None is needed, and Step 1 prints which are on BASE. I wrote the kit against X401's head `18b63508` as the BASE stand-in. Its tarball by GET is the source of every line number.

## FOUND
- **F1 (STOP-class against the commission's "byte copies, no code").** `tests/Datasec.Suite.Adapters.Oxpd1.Tests/StubDevice.cs:237` throws unless the committed `*Soap12Binding.wsdl` files hold exactly 11 ports. `StartAsync` calls it at `:287`, and C07 calls it too.
  - The three new bindings (Action, ActionAgent, Security) add one port each, giving 14.
  - Byte copies plus the C01 count alone would turn red every `OT` cell that starts the stub: 77 `StubDevice.StartAsync` calls in 12 files, plus C07.
  - The kit therefore owns `M StubDevice.cs`: two lines, 11 -> 14 and "eleven" -> "fourteen" (Rule 4).
  - `contracts/oxpd1/README.md:28-31` already says the port count moves with the list.
  - The Lab and Onboarding tests have their own stubs, which read no contract file (MEASURED, 0 hits).
- **F2 (Tuesday's call, Q1).** The commission and B2912 count "13 files" for the four folders. That 13 includes `domain_action`'s 3 dummy files (`actiondomaindummy.wsdl`, `actiondomaindummy.xsd`, `ActionDomainDummySoap12Binding.wsdl`).
  - The repo's convention is to keep no dummy file: 12 dummies of the four listed folders that have them are left out of today's 35 (MEASURED).
  - No non-dummy file imports a dummy (0).
  - Default (a): 11 files. That gives a 46-line list (sha256 `4ebad7d7...664b`), C01 46 and 14 ports.
  - (b) gives 14 files, a 49-line list (`b80bd9e4...1ede`), C01 49, 15 ports and a `DummyService` route in the stub.
  - The faults folder's own 3 dummies are out in both answers, as the commission's "faults.xsd" says.
- **F3 (README is three edits, not one line).**
  - `CR:5` says "35 files" and `CR:21` says "now hold 11 ports in all". Both turn false once the files land.
  - The kit rewrites `:5` (35 -> 46), cuts `:21`'s port clause, and inserts one five-line bullet after `:22`.
  - The exact text is in the kit. Its widest line is 117 columns; BASE's maximum is 119.
- **F4 (L14 / X406 sequencing).** L14's cells may want the stub to answer Action or Security calls, which means editing `StubDevice.cs` or `ContractTests.cs`.
  - Both files are now X405's.
  - X406's kit should list both as STOP, or base on X405 landed.
  - Its commissioned paths are disjoint by program (below).
- **F5 (no surprises elsewhere, MEASURED).**
  - The 14 candidates have 0 CR, 0 BOM and 0 non-ASCII bytes, and each ends in LF.
  - The jar manifest digest matches 14 of 14 (a planted byte breaks the match).
  - The 12 new soapActions collide with none of BASE's 106.
  - The 2004 addressing namespace is used 0 times in the 6 new wsdl files.
  - No new basename matches one of the 35, ignoring case (control 35).
  - gitleaks 8.30.1 (CI's pinned version) finds 0 in the 14 files (planted control 1).
  - R5 hash half: 0 of the 14 equal any of 35210 Source_Documents files (planted control 2).
  - T01/T02: none of the new non-Get names passes `IsReadName`.
- **F6 (level).** The kit says opus, by the commission's default. Sonnet is arguable: the change is mechanical (11 copies, one list, three one-token test or README edits, one fixed README block), every number is pinned, and every deviation is a STOP. Opus is safer for reading the Step 3 red set. Tuesday decides.

## PRIOR WORK (from source)
- **History.** `<project>/5_Project_History/history.md:3`, the 17:46 entry, records a FIRMWARE-COMPATIBILITY row for the M577's 1.9 Action and Security services (C-371, C-376). It records no contract work.
- **Clarifications.** C-371 (christmas-plan b, 15:56:42), C-375 (card tap the 1.9 way only), C-376 (prove both, switch after Fri 18). None of them names contract files.
- **Backlog.** Owed item 140 (`BACKLOG.md:1070`, design docs on 1.9) is open. X401's STATUS says it can cite X401, and this kit says it can cite X405.
- **Repository.** No `2025_01_29` or `faults` path is under `contracts/oxpd1` at the stand-in (0; control: 35 hp files).
- **Branches.** 10 branches by GET are unlanded (284 branches; 273 merged PR heads). Only X401's touches an owned path, and the kit bases on it. The other 9 touch 0 of `contracts/oxpd1`, `ContractTests.cs` and `StubDevice.cs` (compare against 898bfb32).
- **Name checks.** `matching-refs/heads/b2927a` 0 (control `b2836` 4). `x405` in `<briefs>` 0. The lane `.tools/b2927a-x405` does not exist.

## OVERLAP BY PROGRAM (`/private/tmp/claude-501/s/793263538473/scratchpad/b2927/overlap.py`, fnmatch both ways; X405 = 5 folder globs + 4 files)
- **Lane paths:**

  | Lane | Overlap |
  |---|---|
  | X399 | 0 |
  | X400 | 0 |
  | X402 | 0 |
  | X403 (`AG/Security/**`, `AGT/Security/**`) | 0 |
  | X404 (incl. `ServerHost.cs`, `AgentRouteCellTests.cs`, `Oxpd1ActionRouteCellTests.cs`) | 0 |
  | R443/R444 (records files outside the repo) | 0 |
  | X406 (L14, commissioned paths) | 0 |
  | X401 | 2 (`inputs.sha256`, `contracts/oxpd1/README.md`) |

  The X401 overlap is expected: L11 depends on X401 landed. That is a REFUSE AT ONCE line.
- **Planted controls, one per lane:** each fired. X399 1, X400 1, X401 3, X402 1, X403 1, X404 1, X406 1.

## PREDICTED (not run)
- Hosted test cases +0 (C01 is a Fact; no cell added under Q4 (a)).
- RULES files +11.
- Step 3's red set: C01 and C07, plus every `StartAsync` cell, all with the "over eleven ports" message. C02 stays green once the list is extended.
- `git diff --numstat` over `hp/`: 3311 added, 0 deleted. This is the MEASURED `wc -l` sum of the 11.

## TESTED
Everything marked MEASURED in the kit, in my scratchpad:
- the jar extracted from the zip (zip and jar sha256 equal WHY's);
- the manifest digests;
- the CR, BOM and non-ASCII counts;
- the import targets;
- the port, action and namespace counts by a Python ElementTree read of BASE's 11 binding files and the new ones;
- the new list built and hashed (old 35 lines kept in order, C-sorted, 0 CR);
- the exact-once counts of every OLD text;
- the README insert's widths;
- the census greps over the stand-in tarball;
- gitleaks on the 14 files;
- the R5 hash walk.

## NOT TESTED
- No build or test run.
- No `repo_rules.py` run.
- No check of the jar signature (relayed from VERDICT-X401 F1).
- No XmlSchemaSet compile of the new XSDs (Q4).
- The local checkout under `!CODING` was not used: no git verb was run there.

## HOW
- **GitHub reads.** `gh api` with the commission's GH_CONFIG_DIR: `commits/main`, pulls, `matching-refs`, branches, closed pulls, `compare/898bfb32...<head>` for the 10 unlanded heads, `contents?ref=` for 4 files at 898bfb32 and 18b63508, the tarball of 18b63508, and `actions/runs?head_sha=`.
- **The jar.** Read from the zip with `unzip -p`, and `unzip -q` into the scratchpad.
- **Tools.** `shasum`, `tr`, `xxd`, `wc`, `/usr/bin/grep -o -c` with controls, `LC_ALL=C sort -c`, Python `-I` (zipfile manifest, ElementTree, fnmatch, os.walk), and gitleaks 8.30.1.
- **Records.** history.md, CLARIFICATIONS.md and BACKLOG.md were read from disk, read-only.
- **Writes.** Nothing was written outside my scratchpad and these two files. I did not launch, message, mail, push or stamp anything.
- **Panes at 18:10.** %0 Tuesday, %2060 "OXPd_2 build seat brief B2914A", %2057 "OXPd_2 action route build brief", plus host panes. None is named `Datasec/OXPd2-X405`.

## LAUNCH LINE
Seat X405, kit B2927A, launch name `Datasec/OXPd2-X405`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2927a-x405`, branch `b2927a/x405-oxpd1-19-new-contracts`, level opus (claude-opus-5-5; F6), gate G1. Launch after X401 lands and Tuesday stamps S1-S7.

## OPEN QUESTIONS (defaults in the kit)
- **Q1** dummy files of `domain_action`: (a) not added (11 files).
- **Q2** R5 hash half against Source_Documents: (a) run once, read-only.
- **Q3** main moves: (a) rebase and use the moved main's numbers.
- **Q4** a C08 schema-compile cell: (a) none.

DRAFTER B2927: DONE
