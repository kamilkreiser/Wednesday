STARTABLE: X153 YES (kit W1; the stamp answers Q1 to Q8; it may run beside X151, X152 and the panel lanes: 0 shared paths)

# B2358 drafter report (read-only kit drafter, Opus, lane W, for Tuesday s351)

Commission: `tuesday/briefs/2026-11-30_B2358-B2359_OXPD-W1-AND-PANEL-APP-PAGES_COMMISSION.md` (read whole). `DRAFTER_RULES.md` read whole. Plan B2356 and its drafter report read whole. Template: kit B2356 X152 (read whole; it carries kit B2259's form) and kit B2347 X148 (sections and its stamp, for the frozen-file form). Clocks by `date`: first `20:41:05 AEDT`; kit writing began `20:53:20`; sidecar finished `20:58:24`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2358/`. Lane P is not mine (B2359).

## BLUF
1. **Kit written:** `2026-11-30_B2358_SEAT-X153_oxpd2-w1-writer-record.md` (266 lines). Sidecar `.measured`: 81 claims; `stamp_check.py` printed `81 claims, 81 measured, 0 not measured`, rc 0.
2. **What the lane does:** the sign-in agent record gains an optional `NetworkCredential` (new class `Oxpd1NetworkCredential`) and the sign-out notification members. The top-level button gains `InitialPostQueryFormatString`. All are additive `init` properties whose defaults write BASE's bytes. The password goes into the sent envelope only: result text, record and fault code show `[removed:password]`.
3. **Frozen and RUN by me:**
   - the code is two patches. `git apply` on a fresh clone at `b09ab9ef` gave rc 0, and the re-apply control was refused. The patched tree builds with 0 warnings and 0 errors, and so does the Lab (its callers compile unchanged).
   - the 17 mutants are one rows file. `--list` passed, and all 17 applied, built and undid equal. A planted syntax-break control built rc 1.
   - 4 offline probe cells passed (`Total: 4, Failed: 0`). They validate the new bodies against HP's committed XSDs, each with a schema control that fired. The landed W01, W07 and B01 passed over the patched tree (`Total: 3, Failed: 0`).
4. **Disjoint:** `overlaps total: 0` against X151, N7a (X152), X154 to X156 and the shared files. Controls fired: N7a vs X151 29, a planted path 1, a slash-less prefix 13.
5. **No landed cell pins the old answers.** The census of 243 test files found 0 for `enableSignoutNotification`, `initialPostQueryFormatString` and `browserTarget`. One landed helper changes: `StubDevice.cs` gains 6 lines (two read accessors).

## Facts re-measured (instruments)
- `gh api -X GET commits/main` → `b09ab9eff67321b47e7fc241fb9dceaa790f4cb1`, parent `ee89ecfd` (20:41:05). Open pull requests: 0. `matching-refs/heads/b2358`: 0.
- `hosted3.py` at `b09ab9ef`, with `--total 3530 --rules 904 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --hardened-scan --guard-linux 32 --guard-windows 33`:
  - it printed `PASS`, rc 0;
  - the control `--rules 903` printed `FAIL 1`, rc 1.
  - `ci.yml:245` reads `FLOOR=121`.
- Tree: 904 blobs, `truncated=false`; `ls-files` 904. W1 owns 25 blobs (`owned_blobs.txt`).
- Cells, Adapters.Oxpd1.Tests at BASE: Fact 58, Theory 31, InlineData 207, column-1 0 (control fired).
- HP lines, from the COMMITTED contracts, not the NAS library:
  - uiconfiguration.xsd: 70 (IPQFS first, optional), 136 `$DEVICE_SERIAL_NUM$`, 271 `$AUTHUSER_OPAQUEAUTHNTOKEN$`, 409 (max 1024);
  - common.xsd: 532 and 690 (`networkCredentials` before the timeouts), 584 and 597 (retries 0 to 5, interval 1 to 300);
  - authentication.xsd: 102, 115, 127.
- The only callers of the library are Lab and the test project, by `git grep` over every csproj. The Server is not a caller, so the guard counts 32 and 33 should not move (PREDICTED).
- `gitleaks dir` over the patched files found no leaks (its planted control found 2). `words.py` over 135 added lines printed `WORDS: clean`.
- At 20:53 the live OXPd2 panes were `%897 X151` and `%894 X150`. `heavy-slots` held `2\n`, and no slot folder existed.

## D-decisions (defaults; each a Q at the stamp)
- D1: additive, with BASE's defaults.
- D2: credential characters `[A-Za-z0-9._~-]`; user name 1 to 128; password 16 to 128; `Password` internal.
- D3: `networkCredentials` sits between `binding` and `connectionTimeout`, and none goes on the prompt target.
- D4: retries 0 to 5 and interval 1 to 300, chosen by the caller.
- D5: IPQFS of 1 to 1024 printable ASCII characters.
- D6: two envelopes share one message id; `Request` shows the placeholder.
- D7: `SendWriteAsync(..., moreSecrets)` scrubs the password.
- D8: two stub accessors.
- D9: README lines.

## Q-questions for Tuesday (defaults in the kit)
- Q1: additive (yes).
- Q2: the character rule and the 16-character minimum.
- Q3: no credential on `userPromptTarget`.
- Q4: no hidden retry default.
- Q5: no format-string constant in the library.
- **Q6: the Lab flags or the onboarding binding are NOT in W1.** Without one of them no device gets the new record. That is a new owed lane on the device chain (it owns `src/Datasec.Suite.Lab/**` and its tests) and should be commissioned after W1.
- Q7: the stale Server README lines 218 to 220 go to N7a or a records line.
- Q8: names and window.

## Chain inputs
Every step's inputs exist at BASE, come from `<src>`, or come from an earlier step (the kit's CHAIN INPUTS table). The one outside input is `heavy.py` (S8).

## UNMEASURED
- How the M577 sends the Basic credential, POSTs the IPQFS, fills the macros, and calls the sign-out notification.
- The full Adapters.Oxpd1 executable Total at BASE (I ran filtered runs only).
- Which cells each mutant turns red (no mutant test run).
- The whole-solution results.
- Hosted totals 3566 and rules 906 (PREDICTED by arithmetic).

## Outside the fences, disclosed
- **I wrote only the kit, its `.measured` and this report in the briefs folder.** Everything else is under `d2358/`.
- **I created one empty folder by mistake, `fleet/state/s351/dB2358/`.** It is empty and not deleted (I do not delete). Tuesday may remove it.
- Two scratch clones were made over HTTPS with `gh auth git-credential` under the project's `GH_CONFIG_DIR`. No token was printed, and nothing under `4_Credentials` or `3_Access_Keys` was read.
- **I ran single-project builds and filtered tests in scratch:**
  - builds: `dotnet build` of `Datasec.Suite.Adapters.Oxpd1.Tests` (prototype, probe, 17 mutants, 1 control) and of `Datasec.Suite.Lab`. I used `DOTNET_CLI_HOME` in scratch, the shared NuGet cache, and `-p:NuGetAudit=false` (no download seen);
  - tests: two filtered runs of the test executable, 7 offline cells (4 probes, plus W01, W07 and B01). These start no `StubDevice`, so they bind no port (DERIVED by reading).
  - No wave lock, no whole-solution build or test, load about 4 to 5.
- The probe file was moved out of the clone to `d2358/probe/` and is not in any patch.
- I edited files only inside my scratch clones.
