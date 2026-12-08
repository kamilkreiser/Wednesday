STARTABLE: YES (all four kits, at Tuesday's stamp) — A yes, B yes, C yes, D yes. Conditions: S2 names OXPd main `36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f` (or later) with ITS hosted total and rules count, read from push run 48042218740 once it completes (still in progress at 21:41); MPS S2 = `7b6240b55df91e3ddfe546cb501908b416e7dfde`.

# B2821 DRAFTER REPORT (report-only drafter, Tuesday s486, 2026-12-08, written from 21:36 AEDT)

The original drafter wrote the four kits and their sidecars (19:57-20:00) and died before this report. This drafter wrote ONLY this report and the three `.measured` sidecars named under D1. **No kit text was changed.**

## BLUF
- **Defect found and fixed: three of the four sidecars were never measured.** B, C and D held only `TODO` lines (13, 16, 19 claims). `stamp_check.py` gave rc 1 (REFUSED) on each. I measured every claim and wrote the lines (D1). Now all four give rc 0. Kit A's sidecar was complete already (20 of 20, rc 0).
- **OXPd main moved TWICE after the kits were written.** First to `082de15a` (PR 243, X356's two added Server files). Then, while this report was being written, to `36cfa7e3` (PR 244 landed, X365, X358's six files). Since the kits' base `f0daf636`, none of the 12 OXPd files the kits cite has changed (compare by GET; the control path `PhoneSignInPage.cs` reads as changed). So every `file:line` pointer at f0daf636 still holds at main.
- **The hosted numbers the kits quote are stale. S2 must replace them.** The kits quote f0daf636's push run: 5823 total, 1167 rules. Main `082de15a` reads 5851 total and 1169 rules, and `hosted3.py` gives PASS with the kits' own skip and guard flags (4/21, 48/49). Main `36cfa7e3` (run 48042218740) was still running at 21:41, so its numbers are not measured here. Each kit already says "unless S2 names them", so S2 is the place to put them.
- **Partition: 0 shared paths** across the four kits, X357, X358, PR 244 (live file list, which equals X358's set), held PR 242 (live file list, unchanged since drafting) and the newer X362 fix-round set. The planted controls fired (see below).
- **READY lines match `status_watch.sh`.** At line 56 the watcher's case pattern `"READY B"[0-9]*` matches `READY B2821A-X359: <sha40>` … `READY B2821D-M194: <sha40>` and the HANDOVER lines when tested in bash. The control `READY BX:` does not match.

## Facts re-measured (instrument, then result)
| fact | instrument | result |
|---|---|---|
| OXPd main | `gh api -X GET repos/datasecau/OXPd_2/commits/main` at 21:36, again at 21:41 | `082de15a…`, then `36cfa7e3cb2cbde91e35959dae5dc8c9e288d62f` |
| PR 244 | `gh pr view 244 --json state,files` | OPEN at 21:36 with 6 files equal to `owned_x358.txt` (program: `X358==PR244: True`); MERGED at 21:41 |
| f0daf636 → 36cfa7e3 | compare by GET | 2 commits: +2 Server files (PR 243), 6 M (PR 244); none of the 12 cited OXPd files changed (`grep -c -x` 0 each; control 1) |
| hosted at 082de15a | `hosted3.py 082de15a… --total 5851 --rules 1169 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (GET only) | `HOSTED …: PASS`. Control: the same command with the kits' 5823/1167 gave `FAIL 5` |
| hosted at 36cfa7e3 | runs by head_sha | 48042218740 (ci) and 48042218142 in_progress: NOT MEASURED |
| MPS main | `gh api -X GET repos/datasecau/MPS-Commercial-Calculator/commits/main` 21:37 | `7b6240b5…` unchanged; open PRs 0; `heads/b2821d` 0, `heads/b2784b` 1 |
| OXPd refs | matching-refs GET | `b2821a/b/c` 0 each; control `b2814` 1 |
| lanes | `test -e <project>/.tools/b2821{a-x359,b-x360,c-x361}`, MPS `.tools/b2821d-m194` | absent (rc 1) each; control `.tools` rc 0 |
| seat ids | `ls tuesday/briefs` with `SEAT-M[0-9]+`, `SEAT-X3..` | M194 is the highest M (M193 before it); X359-X361 used only by these kits (X362-X365 are other kits) |
| model | `model-routing.md:92` C2, `:109` G2; `models_latest.json` `claude-opus-5-5` count 2; OXPd `CLAUDE.md:7` newest Opus, `:82` squash; MPS `CLAUDE.md:50` branch only | as the kits cite |

## Per kit

### A. `2026-12-08_B2821A_SEAT-X359_oxpd2-o3-restored-session-subject-cell.md`, 10072 bytes. STARTABLE: yes
- **FOUND:** sidecar complete (20/20). Every cited path exists at 082de15a's tree (the only MISS is the build output `bin/Release/...`, which is expected). The cited files are unchanged through 36cfa7e3. The `RestoreResult`/`Restart()` pointers are at base and unchanged. BACKLOG item 407 is at `<project>/BACKLOG.md:3207` (local file, `awk NR==3207`).
- **Read list:** 35061 bytes listed (by GET at 082de15a, ranges applied), the same as the kit. Whole-file sum 91242. Below 250 KB.
- **Owned:** `tests/Datasec.Suite.Sessions.Tests/SessionSubjectsTests.cs` (M).
- **Partition:** 0 shared. Its test project (Sessions.Tests) is shared with no other set.
- **Gate:** G2 on Opus. It is tests only, but the reads sit on the session surface (the kit's reason, and I agree with it).
- **Questions:** Q1 (pin the restored idle clock) default (a) yes. Q2 (mutant cells = restart census of 12) default (a) yes. Neither needs Kam.
- **TESTED:** stamp_check rc 0; paths; read bytes; partition; READY match; hosted flags at 082de15a. **NOT tested:** no build, no cell, no mutant compile. The census of 12 restart cells was not recounted by me. The cell's predicted values (2 sessions, 29/31 min) are PREDICTED, as the kit marks them.
- **HOW:** see the table and the partition section.

### B. `2026-12-08_B2821B_SEAT-X360_oxpd2-o4-entra-authority-text-idna-row.md`, 10226 bytes. STARTABLE: yes (after D1)
- **FOUND:** sidecar was 13/13 TODO (rc 1). It is now measured (rc 0). `EntraOptions.cs:45` holds `authorityHost.IdnHost.ToLowerInvariant()` exactly once. The mutant NEW text `authorityHost.Host.ToLowerInvariant()` is absent at base, as it must be. `E25_` and `idntrailingdot` are absent; control `E24_` 1. The probe output (`kit-tools-b/idn_probe_out.txt`, .NET 10.0.15 osx-arm64) agrees with the kit: the full-width and ideographic-dot forms give IdnHost `login.microsoftonline.com` (listed), the trailing `。` gives `login.microsoftonline.us.` (not listed), and the Cyrillic control gives `xn--lgin-55d…` (not listed). BACKLOG 401/402 are at `:3165`/`:3172`.
- **Read list:** 29693 bytes listed, the same as the kit; whole-file 89063. Below 250 KB.
- **Owned:** `src/Datasec.Suite.Identity.Entra/DeviceCode/DeviceCodeOptions.cs`, `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs` (M, M).
- **Partition:** 0 shared, and no shared test project.
- **Gate:** G2 on Opus. A doc line plus tests, on a sign-in surface.
- **Questions:** Q1 the rows pin ACCEPTED, default (a). **Alternative (b), refusing such hosts, would be a product change and needs Kam. The default does not.** Q2 the trailing-dot row joins E19, default (a).
- **TESTED:** as A, plus the probe file read and the greps above. **NOT tested:** Linux and Windows IDNA behaviour (the hosted legs measure it); no compile of the `cref` doc line or the rows.

### C. `2026-12-08_B2821C_SEAT-X361_oxpd2-o6-closed-port-cell.md`, 10214 bytes. STARTABLE: yes (after D1)
- **FOUND:** sidecar was 16/16 TODO (rc 1). It is now measured (rc 0). `ClosedPort()` is at `:603`-`:610` (its body is a port-0 listener that is stopped and whose port is returned). DA15 asserts `TransportFailed` at `:335`. `TlsFailed` is thrown only in the `SecureConnectionError` catch at `DeviceTokenClient.cs:297`-`:299` (1 occurrence). The Windows excerpt holds `Expected: TransportFailed` and `Actual:   TlsFailed` (lines 9-10). `DA19_` is absent; control `DA18_` 1. BACKLOG 419 is at `:3291`. The probe output agrees with the WHY paragraph.
- **Read list:** 27249 bytes listed, the same as the kit; whole-file 95692. Below 250 KB.
- **Owned:** `tests/Datasec.Suite.Adapters.Oxpd2.Tests/DeviceAuthCellTests.cs` (M).
- **Partition:** 0 shared, and no shared test project.
- **Gate:** G2 (tests only).
- **Questions:** Q1 fix = the fixed list (a), with (b) retry as the alternative. Q2 DA15 stays `TransportFailed` only (a). Neither needs Kam.
- **TESTED:** as A, plus the line reads. **NOT tested:** the hosted job log was not re-fetched (the kit's Step 1a does that). The 20000-31999 band lying below the runners' ephemeral ranges is DERIVED and was never measured on the runners. DA19 was not compiled.

### D. `2026-12-08_B2821D_SEAT-M194_mpscalc-m1-governed-start-cells.md`, 10239 bytes. STARTABLE: yes (after D1)
- **FOUND:** sidecar was 19/19 TODO (rc 1). It is now measured (rc 0). Four of the 19 claims are stamp_check extraction artefacts (prohibition fragments and a table bar); they are recorded as such. FACT 2's pointers hold at `7b6240b5`: `SourceLifecycle.cs:361` (Parse then EngineRead), `:362`-`:364` (throw), `:253` `Open`. `ReferencePathKey = "MpsCalc:ReferenceStorePath"` (`:82`). **Note for the stamp:** the runtime message CONTINUES after "Nothing was registered." with " Re-import it (mpscalc-import), or switch the version store off (… empty)." FACT 2 quotes only the prefix, so the cells must test *contains* (the kit says "holds"), never *equals*. Other pointers that hold: `SourceDocumentChecks.cs:471` `!= TierModel.ThreeTier`, `ReferenceData.cs:28` (ArgumentException at :30-31 with "must share one tier model"), `SourceVersion.cs:69` (WhenWritingDefault), the `enum TierModel { ThreeTier, TwoTier }` at :31-37 (so `FourTier` is unknown and `2` is undefined), `ReferenceStore.cs:18`, `ci.yml:43`. The helpers are at the cited lines: `Host()` :32, `StoreSnapshot()` :14, `StartRefusal` :36, `TwoTierStores.Of` :130. PRIOR WORK: `MPSCALC_442_G` 0 files, control `_A` 1.
- **Read list:** 28281 bytes listed, the same as the kit; whole-file 155798. Below 250 KB.
- **Owned:** `tests/MpsCalc.Api.Tests/TwoTierStoreGovernedStartTests.cs` (A). It is absent at main, as it should be.
- **Partition:** 0 shared. MPS is a separate repository, keyed by repo prefix; the cross-repo control is shown below.
- **Gate:** default G2, because it is tests only and the refusal itself was gated at MPS #243. The alternative is G1 (the sweep's label).
- **Questions:** Q-1 gate G2 / G1. Q-2 keep the `number` row. Q-3 Sonnet C2 / Opus. None needs Kam. **The "operator words" half stays OUT and is Kam's** (a new user sentence).
- **TESTED:** stamp_check, line reads on the drafter's tarball of 7b6240b5 (MPS main is unchanged), path existence by tree GET, read bytes by GET, refs. **NOT tested:** the `tierModel` count of 2 in the serialized JSON is DERIVED, not run (the seat counts it by program). The `number`-row behaviour (JsonStringEnumConverter accepting integer 2) is PREDICTED. MU1-MU3 were not compiled. No build or test was run.
- **Minor, not fixed:** the kit cites `SourceDocumentChecks.cs`, `SourceVersion.cs`, `SourceLifecycleTests*.cs` by bare name. Each basename is unique in the tree (1 match each, by program), so the seat can resolve them.

## Partition (by program, with firing control)
Tool: `/private/tmp/claude-501/s/687261667738/scratchpad/part.py`. It is the drafter's `partition2821.py` with live sets: PR 244 and PR 242 files fetched by `gh pr view --json files` at 21:36, X357 from `s483/d2817/kit-tools-b/owned_x357.txt` (7 rows, which agree with its kit's "7 rows (6 M, 1 A)"), X358, and the four kits' `owned_*.txt`. X356 landed as PR 243 (its 2 files are on main), so it is no longer a live set. X362's 11-row set (`s484/d2822/kit-tools-a/owned_x362.txt`) was checked separately: 0 hits for the 4 OXPd kit paths, control `PhoneSignInPage.cs` 1.
- Run: `PARTITION: 0 shared paths`, and no shared test project.
- Control 1: planting `oxpd:src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs` into X360 gave `PARTITION: 3 shared paths` (X358, PR244, PR242 each hit). **FIRED.**
- Control 2: planting `mps:tests/MpsCalc.Api.Tests/TwoTierStoreGovernedStartTests.cs` into X357 gave 1 shared path plus a shared test project. **FIRED**, which also shows the repo prefix is part of the key.
- The original drafter's `partition2821.out` (0) and its three control outputs (1, 1, 2) in `d2821/` agree.

## D-decisions
- **D1 (sidecars written, kits untouched).** Old text of `...B2821B...md.measured`, `...B2821C...md.measured` and `...B2821D...md.measured`: every line was `<id> | TODO  (line N, kind: literal)` (13, 16 and 19 lines). New text: one `<id> | <what was run> -> <what it printed>` line per id, ids unchanged. Before-copies are in `/private/tmp/claude-501/s/687261667738/scratchpad/{B,C,D}.measured.before`. Each was written to a `.tmp` file, then `os.replace`d.
- **D2.** I measured line pointers at f0daf636 in the drafter's scratch clone (`d2821/clone-oxpd`, read verbs only). They carry to main because a compare by GET shows none of the cited files changed. I did not re-grep them at 36cfa7e3 by contents GET.

## Q-questions for Tuesday (defaults)
- **Q-T1** S2 for A-C: default = the main at stamp time (now `36cfa7e3`) with run 48042218740's total and rules, read by `hosted3.py` once complete. The total must be ABOVE 5851, because PR 244 added cells.
- **Q-T2** The REFUSE controls `heads/b2814` 1 (A-C) and `heads/b2784b` 1 (D) depend on branches that will be deleted when PR 242 lands. Default: Tuesday re-checks both at the stamp, and swaps the control in S2's line if a branch is gone.
- **Q-T3** Kit D gate: G2 by default.

## UNMEASURED
Hosted numbers at 36cfa7e3. Any compile or test in either project. Runner ephemeral ranges (C). Linux/Windows IDNA behaviour (B). The serialized `tierModel` count (D). Line pointers re-read at 36cfa7e3 (inferred unchanged from the compare).

## Outside-the-fences disclosure
Read verbs only on project repos (`git --no-optional-locks` show/grep in the drafter's scratch clone, `gh api -X GET`, `gh pr view`). I did not `cd`. `GH_CONFIG_DIR` was passed as a variable only, and no credentials folder was opened. `hosted3.py` wrote job logs to the scratchpad only. `words.py --control` was run from `d2821/kit-tools-{b,c}`. I read the local `OXPd_2/BACKLOG.md` and both `CLAUDE.md` files. I wrote this report and three sidecars, and nothing else outside the scratchpad.
