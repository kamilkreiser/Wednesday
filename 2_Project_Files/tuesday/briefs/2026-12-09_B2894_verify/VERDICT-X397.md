# VERDICT B2894: G1 gate, round 1, seat X397 (kit B2886A), head 17d249c144b9991326cbae68dacd15d12956c62d

Gate run Wed 2026-12-09, about 12:21 to 12:24 AEDT. Read only: GitHub GET (`gh api -X GET`, OXPd_2 GH_CONFIG_DIR), read-only git verbs in the seat's clone (`show`, `diff`, `log`, `ls-tree`, `for-each-ref`, `rev-parse`, `config --get`), the lane's logs and scratch. Nothing built, run, fetched, checked out, committed, pushed or messaged. Scratch copies of job logs only in my session scratchpad. The verify folder was empty before this file (`ls -A | wc -l` = 0).

## FOUND
- **F1 (Minor, kit defect + code follows the kit literally; disclosed as STATUS D10).** `contracts/oxpd2/generator/Oxpd2Unit.cs:274-282` (HEAD) puts the R1/R3 branch BEFORE the `$ref` (:284) and `allOf` branches. So a one-arm `anyOf` beside `$ref` or `allOf` now THROWS (R3), where BASE (`f810c296` GU:274 `$ref`, :281 `allOf`) resolved the `$ref`/`allOf` and ignored the `anyOf`. The kit's R3 row read literally ("any other key") supports the code. But the drafter report's state table (`2026-12-09_B2886_DRAFTER-REPORT.md:46`) says "`$ref`/`allOf` beside `anyOf` ... as BASE (those branches win first)", and the kit's R3 BASE column ("AnyRef(false)") is only true when neither `$ref` nor `allOf` is present. Kit and drafter disagree, and the seat took the stricter reading without a STOP question (the kit says "anything else a STOP question"). Impact: 0 such nodes in Beta 10 (B10 regeneration byte-identical, below) or in the Beta 11 census (33 wrappers, all keys `anyOf`+`description`). The direction is loud (a throw), not silent. No cell pins either reading. Instrument: `git show 17d249c1:.../Oxpd2Unit.cs`, `git show f810c296:...` + `sed -n`.
- **F2 (Minor, R2 reaches R4; disclosed D10).** R2 lives in `Meaningful` (HEAD :472-477). So the 2-arm `anyOf` test at HEAD :305 (`GetArrayLength() == 2 && !Meaningful(anyOf[1])`) changes when arm 1 is a WRAPPER of a non-meaningful node: BASE gave AnyRef, now arm 0. Kit R4 says "anyOf of 2+ arms: as BASE"; kit R2 says Meaningful(WRAPPER) = Meaningful(arm) everywhere. The two rows conflict at this corner. Census: the 2-arm `anyOf` arms 1 are `{}` (1014 B10 / 1040 B11), and 0 of the 33 wrappers sit there. B10 output unchanged. No cell pins it.
- **F3 (Info, new crash path, 0 occurrences).** `IsWrapper` (HEAD :491-507) does not check that the single arm is an object. `Meaningful` of a WRAPPER whose arm is a non-object (e.g. `{"anyOf":[true]}`) now calls `TryGetProperty` on a non-object and throws InvalidOperationException, where BASE returned true. `Resolve` of such an arm throws InvalidDataException "a schema that is not an object" (loud). The census arms are description-only (25) or `allOf` (8): 0 hits.
- **F4 (Info, kit wording).** The kit's G05 literal `{"anyOf":[{"description":"d"}]}` has no wrapper `description`, which contradicts the kit's own "Every WRAPPER has a description". The seat used `Wrap(...)` with `"description":"w"` (STATUS D6). Under R1/R2 the two forms read the same, and G05 was red at BASE and under mR2Off.
- **F5 (Info, pre-existing pattern).** The `GeneratorShapeTests.cs:110-118` helper leaves 14 temp folders per run under the OS temp folder (`Repo.NewTempFolder`, never deleted), the same as `InputsTests.cs:259-281`. The `inputs.sha256` zero hashes match that pattern (`Oxpd2Generator.cs:103` reads the list; the cells pass, so the hashes are not checked there).
- **F6 (Info).** The branch commit's author and committer are the clone's configured `@datasec.com.au` address (kit Step 8: configured identity). Main's history shows GitHub squash commits under the account's noreply address, so a squash merge does not carry this address onto main. This is git metadata, not repository text.

No Blocker, no Major.

## TESTED (question, answer, instrument)
- **Scope (commission item 4).** Compare `main...17d249c1` by GET: ahead 1, behind 1, merge base f810c296. Files: `contracts/oxpd2/generator/Oxpd2Unit.cs` modified +34 -0, `tests/Datasec.Suite.Contracts.Tests/GeneratorShapeTests.cs` added +122 -0. PR 271 (merged, merge sha 586ff295 = main by GET) files: `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, `src/Datasec.Suite.Panel/Hub/README.md`, `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`. **Disjoint.** Open PRs: 0. `matching-refs/heads/b2886a` holds this branch at 17d249c1. HEAD^ = f810c296 (one commit).
- **(1) R1-R5 exactly.**
  - R1 is at HEAD :274-282: the branch fires on an object with `anyOf` an array of length 1; for a WRAPPER it returns `Resolve(doc, arms[0], name, key)`, so the KEY is passed.
  - R3 is the same branch: a non-WRAPPER throws `NotSupportedException("an anyOf of one arm beside other schema keywords: " + name)`, with the message text exact.
  - R2 is at HEAD :474-477.
  - `IsWrapper` (:490-507) is `private static`. It is a whitelist: the node is an object, `anyOf` is an array of exactly 1, and every key is `anyOf` or `description`. So `title`/`x-*` go to R3 (Q2 a).
  - R4 is unchanged: the 2-arm rule at :305 and the `oneOf` rule (bar F2). R5 is unchanged: the target throw at HEAD :558 is the same text as BASE :524.
  - No public member and no other generator file.
  - Nothing more is accepted than the kit names, bar F1 (stricter) and F2/F3 (corners with 0 occurrences). A one-arm `anyOf` with any other key throws, as G07 pins: `type`+`properties` beside it, exact message naming Box.
- **(2) Beta 10 byte-identical.** Two instruments.
  - (a) `RegenerationTests.The_committed_generated_files_equal_a_fresh_generation` (`RegenerationTests.cs:50-56`; it compares bytes and the file set with the committed `Generated/`) is inside the whole run. That run is green locally (chain-whole: total 5957, failed 0) and hosted (linux and windows `failed: 0`; `Datasec.Suite.Contracts.Tests.dll ... passed` in both job logs).
  - (b) The lane writer (`scratch/regen`, Compile Include of the clone's generator, UTF-8 no BOM) wrote `WROTE 85` at BASE and after. I re-checked independently: `diff -r scratch/b10-base scratch/b10-after` printed IDENTICAL, 85 files each, and my own sorted-sha list hash is equal for both (8c0f2088..., a different list format from the seat's b12a16ab..., same verdict).
- **(3) Mutants: 6 of 6 killed by a real assertion or the code-under-test's own exception.** `logs/mt-*.log`; every `mb-*.log` shows `0 Warning(s) 0 Error(s)`; contracts Total 160 in each. The mutant texts in `scratch/mutants_x397.json` (sha256 136384ac... = STATUS) match the kit's definitions.
  - mR1Off: G01 fails with `System.NotSupportedException: an inbound JSON body that is not an object: POST_`, thrown by `Generate` at test :26. That is the BASE R5 throw from the generator, the expected reason, not a load error. G02, G03 and G04 fail on `Assert.Equal() Failure: Collections differ` (:37, :46, :56). G07 fails on `Assert.Throws() Failure: No exception was thrown` (:80).
  - mKeyNull: G04 fails on `Assert.Equal` collections differ (:56).
  - mR3Off: G07 fails on `Assert.Throws` no exception (:80). Its text `!IsWrapper(s) && arms.GetArrayLength() != 1` is always false inside the length-1 branch.
  - mR2Off: G05 fails on `Assert.Equal` (:65).
  - mR2Hollow: G08 fails on `Assert.Equal` (:90).
  - mTwoArmFirst: G06 fails on `Assert.Throws` no exception (:72).
  - No time-out, load or compile kill. `mutants.out`: `6 of 6 MATCH, 6 of 6 undone equal`.
- **(4) Wrong-reason pass.**
  - Every "=" cell (G01-G05, G08) does `Assert.Equal` of the two WHOLE `Generate` lists (path + text) plus an ordinal premise on the plain output: `typeof(` in the catalogue; `Thing body`; `Oxpd2Response<Thing>`; `public sealed class Box :`; `Thing body`; `global::System.Text.Json.JsonElement body`. So two AnyRef outputs cannot pass G01-G05, and G08's premise pins the expected JsonElement.
  - G06 and G07 assert the exact exception message, not just a throw.
  - No count assertions. The premises are substrings, but each sits beside a whole-list equality, which carries the weight.
  - BASE reds (`s2-ct.log`): G01-G05 and G07 red, G06 and G08 green, as the kit says.
- **(5) Existing cells.** The diff touches no existing test file (`git diff --stat f810c296 17d249c1 -- tests`: the one added file). CT went 152 to 160 (`base-ct-whole.log`, `s3-ct-whole.log`, both Failed 0, Skipped 0, Not Run 0). The whole suite went 5949 to 5957. Skipped stays 4 locally and on linux, 21 on windows (= kit). 0 CELL-WATCH lines in the hosted linux/windows logs. RegenerationTests, ClientTests and InputsTests sit inside the green Contracts.Tests dll on both hosts.
- **(6) Hosted by GET.** Run 48202253356 (`ci`, branch push, head_sha 17d249c1, attempt 1, success). Jobs: windows, secret-scan, rules and linux, all success. The job logs (`--allow-escape-sequences`) show the checkout fetched `+17d249c144b9...`.
  - linux: `total: 5957` x2, `succeeded: 5953`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`.
  - windows: `total: 5957` x2, `succeeded: 5936`, `skipped: 21`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`.
  - rules: `Ran 162 tests`, `OK`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1173 files)`.
  - secret-scan: the plant gives `leaks found: 1`; `git .` and `dir .` give `no leaks found`.
  - All equal the expected values.
- **(7) Repository text.** 156 added lines (diff f810c296..17d249c1).
  - Non-ASCII: 0 (`LC_ALL=C grep -c '[^ -~]'`; a planted `\xc3\xbc` control counts 1).
  - B-numbers, seat ids, names and secret-like words: 0 hits, by case-insensitive `B[0-9]{3,4}|X3[0-9]{2}|seat|tuesday|wednesday|kam|kreiser|ghp_|password|secret|token|apikey` over the added lines and the commit message. A control string `B2886 x397 Kam` matched 1.
  - The commit message (subject plus one body line) holds none.
  - Seat gitleaks staged clean, with its plant firing (`logs/gitleaks-*.log`, per STATUS); hosted secret-scan clean.
- **(8) PRIOR WORK true.**
  - Open PRs by GET: 0.
  - In the clone, 278 origin refs. 6 branches hold commits not on f810c296 under `contracts/oxpd2/generator/`: the 5 the STATUS names (b1829, b1834, b1841, b1863, b1993) plus this seat's own branch. By GET, PRs 6, 7, 14, 15 and 38 are those heads, all `merged: true` (2026-11-21 to 11-23). The STATUS says 277 refs because it counted before its own push.
- **(9) After a squash onto 586ff295.** Main's own push run 48202831493 (head 586ff295, success) by GET: linux `total: 5950` x2, `failed: 0`; windows `total: 5950` x2; `RULES: clean (1172 files)`. PR 271's test file adds exactly one `[Fact]` (patch: one `+ [Fact]`, none removed). The files are disjoint.
  - So a squash reaches **5958** (5950 + 8) and RULES 1173. This is DERIVED from two hosted measurements, and equals the PREDICTED 5958.
  - Interaction: none found. X396 changes Panel/Hub source and its test only, not the generator, `contracts/`, `Generated/` or Contracts.Tests. This branch leaves `Generated/` byte-equal, so no client surface the Hub could see moves.
- **Kit Stamp judged.**
  - S1's line claims hold at f810c296 (`git show` + `sed -n`): GU 1017 lines; :293 the `anyOf` branch; :295 the 2-arm test; :300 `return new AnyRef(false)`; :303 the `oneOf` branch; :462 `Meaningful` with the 8 words including `anyOf` (so a WRAPPER is Meaningful at BASE); :522-525 the target throw with the exact G06 message.
  - mTwoArmFirst's target is the `anyOf` branch's final return (mutant JSON confirms).
  - S2's 5949/1172 is consistent with main 586ff295's measured 5950/1172 (+1 from PR 271).
  - S4's Q answers are applied (Q2 a by whitelist; Q1 a: STATUS B11 dry run shows installRemote and installSolution JsonElement).
  - Kit defects: F1 (the R3 row against the drafter's table) and F4.

## NOT TESTED
- No build, test or mutant re-run by me. All runtime evidence is the seat's logs plus hosted job logs by GET.
- I did not re-run the B11 dry run. The STATUS claims (`WROTE 85`, the scanJob entry, 3 models / 2 JsonElement) were read from `logs/b11-after.log` (`WROTE 85`) and `logs/b11-base.log` (the BASE throw at GU:524), not re-derived.
- CodeQL: no check run on a branch push (the seat says the same). It is owed on the PR.
- I did not verify the seat's `words.py`/owned-paths plant logs beyond the STATUS text.
- Kam's or Tuesday's resolution of F1 (which reading of R3 is wanted) is not mine to make.

## HOW
Commission read whole; kit (67 lines), drafter report and STATUS read whole; diff read whole (`git show 17d249c1`); BASE and HEAD GU extracted with `git show` and line-checked with `sed -n`/`grep -n`; mutant logs grepped for `[FAIL]`/assertion lines; B10 outputs compared with `diff -r` and an independent hash; GitHub: compare, pulls 271/6/7/14/15/38, pulls open, matching-refs, runs by head_sha, jobs and job logs, all GET.

GATE B2894-X397: GO WITH FINDINGS
