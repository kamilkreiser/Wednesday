# B3094: corrections applied to kit B3084A (seat X484) and re-measured for the stamp

Applier/re-measurer B3094, Fri 2026-12-11, `date` 21:55:17 to 21:59:22 AEDT. Kit `2026-12-11_B3084A_SEAT-X484_oxpd-flow1-accessory-registration.md`: at the start, sha256 `0eb112383054b336...` (the receipt's KIT-SHA256-START, asserted in the program), 73 lines, 32439 B. Backups made with `cp -n`, both `cmp` equal: `.pre-b3094` (kit) and `.measured.pre-b3094` (sidecar). Scratch `W` = `/private/tmp/claude-501/s/957473529696/scratchpad/b3094/`. Programs and their sha256 prefixes: `tools/apply.py` d3d4fe61b56f85a3, `tools/sidecar.py` 1da31869afba0207, `tools/partition.py` 4abd44c2e2ff6e05. Each OLD fragment is asserted to occur exactly once on its line, the result goes to a temp file, then `os.replace`. Result: **74 lines, 34494 B, sha256 prefix `3b28543b70708bf4`, non-ASCII 0**. All 9 slot lines (S1-S8, READ-WHOLE) are byte-identical and still end `____`; the program asserts this and `grep -n -i ____` confirms it. They are now lines 65-72 and 74. Line numbers below are for the corrected kit: one line was inserted at new 4, so every old line from 4 on is +1. Nothing was written under `!CODING`.

## 1. Applied (correction -> old kit line -> new kit line)
- C1: inserted as new line 4, a bullet under the WHY header. The header (line 3) is kept as history. The bullet is the receipt's Stamp wording verbatim, with one mechanical change: the receipt's internal "(see 2, 3, 8)" became "(checker B3093's corrections 2, 3, 8, applied below)", because the bare numbers point at nothing inside the kit.
- C2: old 10 / new 11. `:100,103,132` -> `:100,103,134`.
- C3: old 11 / new 12. The whole DEPENDS ON sentence was replaced by the receipt's Stamp text, verbatim.
- C4: old 12 / new 13. The receipt's text, with the `**PRIOR WORK**` label kept in front (`**PRIOR WORK**: At the re-base check (21:43:56): ...`). The tail "Nothing removed; the accessories library is KEPT." is kept.
- C5: old 36 / new 37, three edits:
  - The receipt's sentence was put verbatim at the head of the STOP list.
  - The X480 tag "(kit B3069B; LANDED before this kit starts, its files read-only fences)" -> "(kit B3069B; LANDED, PR 312, its files read-only fences)".
  - "cleared ONLY by X480 being LANDED (REFUSE AT ONCE)" -> "cleared (X480 LANDED at BASE)".
- C6: old 36 / new 37. The X485 and X483 fences were inserted verbatim after the X482 fence.
- C7: old 40 / new 41. "(print it)" -> "(print it; expected :136 `Func<string, string>? withoutIds = null, IReadOnlyList<string>? moreSecrets = null)`)". The blob half of C7 is in S2 (section 4).
- C8: old 55 / new 56. `76-145` -> `76-147`.
- C9, as ruled in ROUND-2 (old 61 / new 62):
  - Q1 "Default (a) NOT applied (a secret enters a request body and a device's memory): S4 answers it." -> "RULED (a) by Tuesday (R1)."
  - Q2 "Default (a) NOT applied: S4 answers it." -> "RULED (a) by Tuesday (R2)."
  - "on the lab printer" -> "on any printer".
- C10, as ruled in ROUND-2 (C3, C4). The Limits text is ROUND-2's (i) and (ii) verbatim. It was added in four places:
  - SPEC 2 `AHS`, old 16 / new 17: "Limits: the doc comment at the top of this new file names them: (i) ...; (ii) ...".
  - SPEC 5 `RV`, old 19 / new 20: the same sentence.
  - Step 9 STATUS, old 52 / new 53: ", LIMITS: (i) ...; (ii) ...".
  - Step 7 commit body, old 50 / new 51: ", and the two Limits: (i) ...; (ii) ...); this body is the PR body;".
  - Reading: the kit has no separate PR-body step. Tuesday lands by squash, so I put the Limits in the commit body that Step 7 already defines. If Tuesday meant line 38 "OUT, FOR RECORDS" by "STATUS FOR RECORDS", that line is unchanged.
- OWNED (new 36) is unchanged. No cell, mutant or count was changed, so there is no new behaviour.

## 2. Re-measure (B3091's method)
- Tarball of main 4d170877 fetched with `gh api -X GET .../tarball/4d170877...` and extracted at `W/work/tar/datasecau-OXPd_2-4d170877da41d66be265dd9cec59d6dc1908be72` (1262 files). Blobs by `git hash-object`: `O/Oxpd1Client.cs` 45135ce51b, `SO/SecretStoreCallbackHashStore.cs` c86a7b908f, `AG/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs` d99d6aa328. `O/Oxpd1Client.cs` has 405 lines; `awk NR==134..136` ends `Func<string, string>? withoutIds = null, IReadOnlyList<string>? moreSecrets = null)`; `:100` SoapUrl and `:103` Addressing hold.
- Claims (`stamp_check.claims()`, tool sha256 e96747ed7f451195): 50 on the `.pre-b3094` kit, all matching the old sidecar; 47 on the corrected kit. They were mapped by literal + shifted line (old 1-3 same, old 4 on +1).
  - 47 mapped, 0 new.
  - 3 old ids were dropped because they are no longer claims: old line 36's `src/`, `tests/` and "nothing under `src/`, `tests/`" (e3198db2, 3e97915f, 8d9d2e3c). Their text is unchanged; the inserted fences moved the assertion word out of their window.
  - No old id was copied: every line carries the id stamp_check computes on the corrected kit.
- 19 sidecar texts were refreshed, each measured by B3094 at 4d170877 (21:58):
  - `GetOwnedAccessoryRecords` count 5 and lines 91-92.
  - ContractTests :150/:153/:164 and class line 11.
  - `Oxpd1Applied` :49.
  - ActionRoute `HandleAsync` :41.
  - xsd :844, :434, :441.
  - `serialNumber minOccurs=0` at 448, 524, 819 and **896**. The drafter listed 3; 896 is the UnregisterAccessory element.
  - soap12:operation 18.
  - census `accessory-hashes` 0 (control 7).
  - EnrolPanelKey class :22, EK01_ :58.
  - SYNTHETIC 5.
  - callback prefix :18.
  - wsdl :283/:289.
  - kit-tools-a `ls`.
  - The program refuses to carry any text that still holds `49ed8c93`. The three HP demonstration lines (zip, INS, SAA) are carried; they do not depend on main.
- New sidecar: 47 lines, 7232 B, sha256 prefix `2f9343aa41617081`, non-ASCII 0.
- **stamp_check, stamp mode, `STAMP_CHECK_REPO=W/work/tar/datasecau-OXPd_2-4d170877da41d66be265dd9cec59d6dc1908be72`, 21:58:55, rc 0:**
  `stamp_check: 47 claims, 47 measured, 0 not measured (sidecar /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3084A_SEAT-X484_oxpd-flow1-accessory-registration.md.measured)`
  `stamp_check: READ-LIST total 380364 B (~95091 tokens) = the kit 34494 B + 18 files 345870 B; cap 153600 B` -- "over the cap, PASSES on (a) RANGES: ... 51449 B <= 153600 B".
  Control: the corrected kit with the OLD sidecar, in scratch, gives rc 1, "47 claims, 3 measured, 44 not measured" (fired).

## 3. S8 text (re-measured by program; for Tuesday to put into S8)
"PARTITION re-measured by B3094 at main 4d170877 (21:56-21:58), by program (`W/tools/partition.py`: whole-segment match, `**` = folder prefix, `*` within a segment, braces expanded, X480's extensionless stems match stem.ext). The 8 OWNED paths were checked against 114 fences:
- the kit's STOP list and READ ONLY on line 37: 31 raw globs, every one asserted verbatim on line 37, 49 after expansion, including every root file;
- the 17 files of landed PRs 310, 311 and 312 (`compare 49ed8c93...4d170877`, ahead 3);
- live X479: branch `b3079a/x479-oxpd-flow1-card-trigger-handler` e00d1891 (`compare 4d170877...`, diverged ahead 1 behind 1, 9 files) and kit B3079A's 9 OWNED paths;
- live X481: kit B3079B's 5 OWNED paths, with ROUND-2 K6a's `AgentRouteCellTests.cs`; no pushed branch;
- live X482: branch `b3080a/x482-oxpd-native-app-scaffold` 15c19fa1 (diverged ahead 1 behind 1, 16 files, all under `apps/`) and kit B3080A's `apps/README.md` and `apps/ios/DatasecBadge/**`;
- live X485: kit B3088A's 5 OWNED paths; no pushed branch;
- X483 (drafted, no lane): `apps/android/DatasecBadge/**` and `apps/README.md`.

Result: **0 hits**.

Planted controls all fire:
- `src/Datasec.Suite.Server/ServerHost.cs`: 2 (STOP list, X481);
- `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md`: 3 (STOP list, X479 branch, X479 kit);
- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs`: 2 (X480 fence, landed);
- `src/Datasec.Suite.SignIn/README.md`: 2 (X485);
- `apps/ios/DatasecBadge/Package.swift`: 4 (`apps/**` twice, X482 branch, X482 kit);
- `src/Datasec.Suite.Identity/Planted.cs`: 1;
- `.gitignore`: 1.

Near misses stay quiet, 0 each: `ServerHostX.cs`, `Adapters.Oxpd1.AgentsX/a.cs`, `Oxpd1ClientX.cs`, `SignIn/READMEx.md`, `Oxpd1/CardReportRouteX.cs`, `AgentRouteCellTestsX.cs`.

Other side: the X480 folder fences in the other kits (`src/Datasec.Suite.Adapters.Oxpd1/**`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/**`) cover `OAR` and `OET`. They are cleared because X480 is LANDED in PR 312. Kit B3080A's "nothing under `src/`, `tests/`" is X482's own fence. No live lane changes a path that this kit cites as READ ONLY, except `ServerHost.cs`, where X481 will edit the file and kit line 10's `ServerHost.cs:102` may drift: a pointer, not an overlap."

## 4. Slot-bound items (Tuesday's S1/S2/S4, not written by me)
- S2 (C7): the `O/Oxpd1Client.cs` blob is 45135ce51b, not the drafter's cf0e5f1447. The other two blobs are c86a7b908f and d99d6aa328, all at 4d170877. Hosted values, from the receipt (not re-measured): T 6493; skipped 4/21; unit and floor 168; guard 50/51; rules 1262; Step 7 `--total 6531`, `--rules 1270`.
- S4: R1-R4 and ROUND-2 are now in the kit's text (kit:62 RULED (R1)/(R2), "any printer", the Limits in SPEC 2, SPEC 5, Step 7 and STATUS). The receipt's slots draft holds the S4 text with 6 CONFLICT lines. ROUND-2 settles all six: C1, C2, C5 applied; C3, C4 applied as the doc-comment Limits; C6 advisory. S4 can drop the CONFLICT lines and record "B3094 applied corrections 1-10".
- S1: corrections 1-8 (re-base) and 9-10 (ROUND-2) are applied; the sidecar is refreshed (47/47).

## 5. Kit text still untrue or stale at 4d170877 that I did not fix (Tuesday's S1)
1. **kit:37 X481 fence lacks X481's fifth path.** ROUND-2 K6a gave X481 `T/Server.Tests/AgentRouteCellTests.cs` (`grep -o -i -c AgentRouteCellTests` kit = 0). It does not overlap OWNED (S8), but the STOP list is incomplete.
2. **kit:13 PRIOR WORK names one live pushed branch, but there are now two.** At 21:56:48 and 21:59:22, `matching-refs/heads/b3080a` = `b3080a/x482-oxpd-native-app-scaffold` 15c19fa1 (16 `apps/` files, no owned path). Also, X479's STATUS says it rebased locally to 638ec6f1; the remote is still e00d1891. Main is 4d170877 (re-read 21:59:17) and open PRs are 0.
3. **kit:37 "Other side" lists only six kits.** It does not name B3088A or B3088B. The receipt found that both name X484's paths only as X484's, so there is no claim. Its "Drafter's program ... side 1 0 hits; planted ... 3 hits" is the drafter's measurement at 49ed8c93; S8 above replaces it.
4. **kit:3 and kit:31-32 say "at 49ed8c93".** They are history, and new kit:4 states the BASE. The census numbers are the same at 4d170877 (receipt FOUND 5).
5. **Wording risk, not a falsehood:** ROUND-2's Limit (ii) says "cannot be read at BASE". That kit word now goes into two code doc comments and the commit/PR body (kit:17, 20, 51). Step 6's `words.py` and the reader may not take "BASE" well. Tuesday may want "on this main", or may want to leave it.
6. Still true at 4d170877 (checked):
   - `ServerHost.cs:102` (the host hash store);
   - `Oxpd1OnboardAgentVerb.cs:285` (`device.Serial`) and `:70` `IsVerb`;
   - census 0 (control 7);
   - X480's `moreSecrets` at :134-136;
   - no `b3084`/`b3084a` refs; X481 and X485 have no pushed branch; X483 has no lane.

APPLY B3094: DONE
