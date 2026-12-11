STARTABLE: T1 (kit B3114A, seat X491): 6 BACKLOG items (508, 510, 511, 512, 513 first half, 514) in 5 files, comment/README only. 0 path and 0 test-project overlap with X490 or PR 319, checked by program with planted controls that fired. Kit B3114A is ready for Tuesday's stamp.

# B3114 drafter report: lane T1 (text only), for Tuesday s569, Sat 2026-12-12 (clocks printed by `date`: start 02:27:42, end 02:36:21 AEDT)

## Outputs
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3114A_SEAT-X491_oxpd-t1-texts.md` (17681 B; Stamp slots and `READ-WHOLE-BY-TUESDAY: ____` left empty).
- Sidecar: `...B3114A_SEAT-X491_oxpd-t1-texts.md.measured` (24 claim lines; several are the tool's false picks of command forms, each one marked as such).
- `stamp_check.py`, both modes: LAUNCH rc 0 (24 of 24 claims measured; the read list is advisory). STAMP rc 0 with `STAMP_CHECK_REPO` set to the drafter's extract of the main 16066f1a tarball: read list 59798 B, cap 153600 B. NOTE: that extract is not a git checkout. Tuesday should re-run STAMP mode on a real checkout at the main it stamps.

## Main measured against
- During drafting: `16066f1a7907f116d255acfae6a6fecd4f98d05f` (GET 02:27:42). Every anchor, blob and census was taken at this sha.
- **Main moved at 02:35:52: PR 319 merged, and main is now `fc48e96ccb54ed68b75d74865a403fe4208135c8`** (that is PR 319's `merge_commit_sha`, printed by GET). By GET compare it is 1 commit ahead with 12 paths changed, all Universal Print, and none of them is one of this lane's 5 (control `CloudIppClient.cs` found). The 5 OWNED blobs are the same at fc48e96c (GET contents). The kit's REFUSE AT ONCE accepts a main whose new paths miss OWNED, so the kit stands. Its push run `ci 48814560579` was still in progress when drafting ended.

## Per item (each anchor re-read at 16066f1a from the tarball; the items B3108 had not re-read were read here)
| Item | Where | Status |
|---|---|---|
| 508 | `Oxpd1Security.cs:7-8` | KEPT. HP's contract was confirmed: `security.xsd:81` makes only `clientSecret` write-only, and `clientId` (:63-75) has no such line. |
| 510 | `Identity/README.md:31-32` | KEPT. The library's own maker reads the key (`README:42`, `WorkpathCardBlobCodec.cs:35`). |
| 511 | `ICardBlobCodec.cs:4-5` and `:15` | KEPT, both halves. Line 15 was read here (B3108 had not): the maker refuses null or empty mail (`WorkpathCardBlobCodec.cs:80-82`), and the store maps any throw to `CodecFailed` (`CsaStore.cs:311-313`). |
| 512 | `Identity/README.md:9, 39, 63-73` | KEPT. All three lines were read here (B3108 had not). The paragraph sat after the store's paragraph at PR 311's base 87793291 (GET), and it moves back there byte-equal. Its citations `CsaStore.cs:242/243/254` and `CsaReading.cs:159/167/185` were checked and are still true at main. |
| 513 first half | `OwnedAccessoryRegistrationTests.cs:11` | KEPT. The loopback lines `:91` and `:167` were read here (B3108 had not). |
| 513 second half | `Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs:16` | DROPPED. It is X490's path; it goes to T2. |
| 514 | `PhoneBadgePolicyTests.cs:5` vs `PhoneBadgePolicy.cs:17` | KEPT. The wording differs from the reader's (Q1). |

Kam: none of these needs him. Generation: all are OXPd 1.x or shared, none is OXPd2-only, and nothing was dropped for the 1.x focus.

## How the new texts were measured (no code written into the repo, nothing compiled)
- Each SPEC replacement was applied by a drafter program to scratch copies of main's bytes:
  - Each anchor's count was 1.
  - ASCII only, no CR.
  - New comment lines are at most 122 characters, which is the longest existing comment line in these files.
- Final blobs were taken by `git hash-object --no-filters`. These are the kit's BLOBS, and the seat must reproduce them.
- Comment-only check: every changed `.cs` line is `///`. The README differs only by SPEC 3's lines; the move is byte-equal (multiset check). Control: a code-line change fired 2.
- `words.py` over the 30 added lines: clean. Its control fired 13 of 13.

## Test projects and predicted whole-run total
- Directly edited: `Datasec.Suite.Adapters.Oxpd1.Tests` (OAR) and `Datasec.Suite.SignIn.Tests` (PBT).
- Rebuilt because a src comment changes:
  - `Adapters.Oxpd1` is referenced by Lab, Onboarding and Server, so the build reaches `Adapters.Oxpd1.Tests`, `Lab.Tests`, `Onboarding.Tests` and **`Server.Tests`** (X490's; rebuilt only, never edited or run alone).
  - `Identity` is referenced only by `Identity.Tests`.
- Census: 60 csproj in the tarball.
- Cells added: 0. Predicted whole-run delta: +0.
- Hosted values (I re-ran hosted3.py read-only, without `--wait`, into my scratchpad):

| Run | total | RULES | Other counts |
|---|---|---|---|
| main 16066f1a push run 48794206242 | 6591, both legs | clean (1308) | skipped 4/21, unit/floor 168, guard 50/51: every count OK |
| PR 319 head e3cc1f80 run 48809382015 | 6614 | 1315 | — |

- **PREDICTED at main fc48e96c: total 6614, rules 1315.** These are UNMEASURED on that main's own push run, which was still in progress; Tuesday reads them at the stamp (S2).
- hosted3.py printed `FAIL` on both runs, but only on check-run-shape rows ("a check run beside the four: Upload Results" and "a job name twice"); every count row was OK. The kit's Step 7 records that shape as not a STOP. Tuesday may prefer to rule on it instead.
- Per-project local totals S0a, S0i and S0s: UNMEASURED by me. The seat prints them at BASE (Step 1) and asserts they are unchanged.

## Partition
- Program `partition.py` (scratchpad) compared OWNED (5 paths, sha256 0abe88fb...) against X490's `owned_x487.txt` (13 lines, sha256 eafc074a..., equal to its kit) and PR 319's 12 files from GET.
- Result: 0 path hits and 0 test-project hits.
- The planted `ServerHost.cs`, `CloudIppClient.cs` and `Server.Tests/PLANTED.cs` each fired 1.
- X490's live branch `b3105a/x487-...` (GET compare: 13 files) touches none of the 5.
- Sibling C1 (B3115) shares the test project `SignIn.Tests` with T1 (different files). Only the totals move, and the Main-moved rule covers that.

## FOR TUESDAY
- **Q3 is a judgement call.** By the letter of the commission, 508's src comment triggers a rebuild of X490's `Server.Tests`. I kept 508, because UP-A's stamp (B3110A) kept the same transitive shape, and "shared test project" there meant edited or run. If you read it the other way, drop 508 to T2; the other 5 items stand alone.
- The kit is 17.7 KB, over the 6-15 KB lesson. Most of the excess is the verbatim OLD/NEW text blocks, which the seat needs in order to reproduce the blobs.
- FOR RECORDS (not built, not in BACKLOG as far as I know, UNMEASURED): other test summaries also call an address SYNTHETIC where the test may use a loopback stub, e.g. `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs:14` and `TopLevelButtonTests.cs:10`. I did not check whether each one is loopback.

## Not done or not measured
- Nothing compiled or run locally. Local per-project totals: UNMEASURED.
- The commit subject was not run through `words.py`; the seat does that in Step 6.
- The hosted values for main fc48e96c: UNMEASURED (run in progress).
- Writes outside my outputs: scratch files only, all under `/private/tmp/claude-501/s/874197235935/scratchpad/` (tarball, extract, tools, final copies, hosted logs). No write under `!CODING`, no git write verb, no Jira, no message.

DRAFT B3114: DONE
