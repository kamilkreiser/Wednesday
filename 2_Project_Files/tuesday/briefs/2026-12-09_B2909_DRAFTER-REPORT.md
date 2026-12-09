# B2909 DRAFTER REPORT: kit B2909A, seat X401, OXPd 1.x contracts re-pin to HP SDK 1.9.0 (drafter for Tuesday s513, Wed 2026-12-09, written 16:01)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2909A_SEAT-X401_oxpd1-contracts-repin-1-9.md` (69 lines, 12369 B at 16:01, ASCII only; over the 6-10 KB target by about 2 KB, because Rule 3's README text is given verbatim). Stamp slots S1-S7 and `READ-WHOLE-BY-TUESDAY` are left empty for Tuesday.
Scratch: `/private/tmp/claude-501/s/840439208448/scratchpad/b2909/` (jar, wsdls, comparison rows, probe repo, tools).

## FOUND
- F1 MAIN: `23369c110b648b4bf2f86bbfc705066863edc576` by GET at 15:51:48 (same as the commission). 0 open PRs at that time. X398's STATUS says `READY B2891A-X398: 4fdae5bd...` (15:54); it has not landed.
- F2 MEASURED, the same as PLAN-READ: for the 35 list paths, raw sha256 equal 0 of 35; after `tr -d '\r'` on main's blob, `cmp` equal 35 of 35; changed lines 0 each. Main's files are CR LF (27449 CRs, one per line), 1.9's have 0 CR; BOMs are the same (7 files in both). The jar sha256 is `c900d787...2966`; each of the 35 files equals its SHA-256-Digest entry in the jar manifest (35 of 35). The new `inputs.sha256` sha256 is `2a4d97ff84bf011a5d8b2a3d6069eb62ae8f287c94b60731859f623e97f81359`.
- F3 THE CONTROL DIFFERS FROM PLAN-READ: main authentication.xsd against 1.9 scan.xsd, CR-stripped, `diff | grep -c '^[<>]'` = **7761**, not 7713. `diff -B` (and `-i`) give 7713, so B2908 counted some other way. It does not change the finding. The kit pins 7761 together with its command.
- F4 CENSUS: no test, script, build step or CI step depends on CRLF bytes. `ContractTests` recomputes every hash from the list, and C01's pin of 35 is unchanged. Every other reader parses the files as XML (XML end-of-line normalisation). EchoTests does one `Contains` on an attribute that sits on one line. No old hash appears outside `contracts/oxpd1` (control 35). There is no root `.gitattributes`; `contracts/oxpd1/.gitattributes` holds `* -text`. The CI publishes read nothing from contracts. **No test file needs to change**, so the kit owns 39 `M` paths and no file under `tests/`. Expected change: tests +0, rules +0.
- F5 Tests-first stand-in: after the files are copied and before the list is updated, the predicted RED is exactly `ContractTests.C01` and `C02` (C02 copies the stale list and asserts 2 failures). DERIVED from the code, not run.
- F6 git probe (a scratch repo built from main's `contracts/oxpd1`): 36 M. Plain `--numstat` gives 27449/27449 over 35 files; `--ignore-cr-at-eol --numstat` prints nothing; a planted word gives 6/6; `check-attr text` is unset; the staged blob has 0 CR.
- F7 R5: 0 of the 35 new hashes match any of the 334 `.wsdl`/`.xsd` files under `<project>/1_Project_Definition/Source_Documents` (old hashes: also 0). The other 34,889 files there (190 of them jar/zip) were not hashed. This is Q3.
- F8 The 1.9 jar holds the Test callback pair (Q1) and the 1.9-only folders (Q2). Both stay out by default.
- F9 NOT OWNED, FOR RECORDS: `src/Datasec.Suite.Server/README.md:232` cites HP's 1.8.4.1 SDK documentation XML. That is another file, and the sentence is true as written; X398/X399 own the file.

## OVERLAP BY PROGRAM (`scratchpad/b2909/tools/overlap.py`; X401 = the 39 owned paths)
- Real: X398 0, X399 0, X400 0, R443 0, X402 0.
- Planted `src/Datasec.Suite.Server/README.md`: X398 1, X399 1 (the check fires).
- Planted `tests/Datasec.Suite.Server.Tests/SignInFakes.cs`: X402 1 (the check fires against B2910's proposed tests area).
- Lists used: X398 = its kit's OWNED and STOP list plus its `gate/owned_x398.txt`; X399 and X400 = their kits' OWNED and STOP lists; R443 = records files; X402 = B2910's proposal from the commission, with its tests taken broadly as `tests/Datasec.Suite.Server.Tests/**` and `tests/Datasec.Suite.Panel.Tests/**`. R443 v2 item 9 already declares X401's partition, so the two agree.

## PREDICTED
Hosted, from main 23369c11's own run (X398 STATUS Step 7, RELAYED): Total 5955, rules 1172. This kit adds +0 to each: `--total 5955 --rules 1172`. If X398 lands first: 5981 / 1174 (its +26 tests and 2 files); if X398 and X399 both land, add X399's numbers as well. These are PREDICTED, and Step 5's printed count wins.

## TESTED
The jar was extracted from the zip by `unzip -p` into scratch (sha256 checked). I ran the 35-file comparison against main's blobs, the manifest digests, the control and the plant, the hash-prefix census with its control, and the git probe. I also simulated Rules 3-4 on main's READMEs: the counts are `SDK 1.8.4.1` 0/0/0, `apart from line endings` 1/1/1 and `1.8.4.1` 2/1/1, with each OLD text unique, which matches Rule 5. The overlap was checked with its plants.

## NOT TESTED
I ran no build or test (no dotnet), no `repo_rules.py`, no `words.py` and no gitleaks. Not done: hashes against the non-XML Source_Documents files; the jar signature and signer chain (a LIMIT in SECURITY); the 1.9 OXPdLib library itself (outside this lane).

## HOW
Code was read with git read verbs only (`show`, `grep`, `ls-tree`, `log`, `archive`), with `--no-optional-locks`, in the X398 seat clone at `<project>/.tools/b2891a-x398/clone`, which holds 23369c11 (the project checkout is stale, PLAN-READ F0). Main and refs were read by `gh api` with the commission's `GH_CONFIG_DIR`. I did not open any file under 4_Credentials or 3_Access_Keys myself. I read the records (BACKLOG 104/140/172, C-85, C-192, history.md) from disk, read-only. Nothing was written under `!CODING` or `DEV-Working`. I did not launch, message, push or stamp anything.

## LAUNCH LINE
Seat X401, kit B2909A, launch name `Datasec/OXPd2-X401`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2909a-x401`, branch `b2909a/x401-oxpd1-repin-1-9`, level opus (claude-opus-5-5), gate G1. Launch after Tuesday stamps S1-S7.

## OPEN QUESTIONS (defaults in the kit)
Q1 Test callback pair: default (a), not added. Q2 1.9-only folders: default (a), not added. Q3 R5 hash half against the real Source_Documents: default (a), run once read-only. Q4 main moves because X398 or X399 lands: default (a), rebase and re-run Steps 4-5. For Tuesday: the README wording in Rules 3-4 is the drafter's proposal. Should B2908's 7713 be corrected to 7761 in PLAN-READ or R443's records (R443 v2 item 8b copies it as RELAYED)?

DRAFTER B2909: DONE
