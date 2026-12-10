STARTABLE: YES for X437 and X438 after the stamp. Each kit holds only the items that survived a full-text read: 6 of Lane B's 11 sweep items and 4 of Lane H's 21. The rest are dropped below with reasons, and Lane H's remainder is listed for an H2 kit.

# B2994 DRAFTER REPORT: OXPd_2 Lane B (X437) and Lane H part 1 (X438) kits from sweep B2988

Drafter B2994 (claude-opus-5-5), Thu 2026-12-10. Reads measured 20:33:13 to 20:47:00 AEDT (`date` at the first and last reads). The only writes are the two kits, their `.measured` sidecars and this report (plus my own scratch under the session scratchpad). Read whole: the commission, DRAFTER_RULES.md, template kit B2989A with its sidecar, report B2989, sweep B2988, commission B2995 (for X439's partition), and the 32 BACKLOG items' full text (extracted to scratch by item number). Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## BLUF
- **X437 (Lane B)** covers 433, 437, 438, 462, 463 and 464: 4 code changes, comment and README text, 6 cells and 5 mutants. It has 10 owned paths, and one of them is `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs`, taken for 464 (see D1). No reply to a legal request changes, and each item's reply effect is stated in the kit. ActionRoute.cs is not needed.
- **X438 (Lane H part 1)** covers 169 (upload half), 202 (the upload session POSTs of OneDrive, SharePoint and Teams, plus SharePoint's fields PATCH), 193 and 132: 9 owned paths, 11 cells and 3 mutants, all against fakes.
- The two kits own disjoint paths. They are also disjoint from X436, X435, R451, X439 and X440, as each kit states.

## Facts re-measured
- Main: `git ls-remote origin refs/heads/main` (from the project checkout) = 3a52f970d0bbe6315aac50847598fd912cd51de0. Commit GET: one parent 748838db. Compare 748838db...3a52f970: ahead 1, 42 files, the same list as the 42 files of PR 289 (`diff` of the sorted lists: SAME). Open PRs: 0 by GET.
- No local clone holds 3a52f970 (`cat-file -t` failed in the project checkout, the x428 clone and the x434 clone). All files were read at 748838db in the read-only x428 clone. Each owned path's blob at 748838db equals its blob in the 3a52f970 tree by GitHub GET (19 of 19 EQ), and none is among PR 289's files (`grep -c -x` 0 each).
- BASE tree 3a52f970: 1216 blobs (tree GET). Push run 48515457908 at 3a52f970, all 4 jobs success, logs by GET with `--allow-escape-sequences`: `RULES: clean (1216 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`; linux `total: 6229` (x2), `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`; windows `total: 6229` (x2), `skipped: 21`, `GUARD: clean (49 files)`. So T = 6229: X437 PREDICTED 6236, X438 PREDICTED 6240 (each + T of a moved main if X434/X436 land first).
- `matching-refs/heads/b2994`, `b2994a`, `b2994b`: 0 each (control `heads/b2836` 4). Neither lane folder exists. 0 `x437`/`x438` names in the project's Briefs folder (the `ls` printed only x430-x436 names). X436's STATUS exists: X436 is launched.
- dotnet `<project>/.tools/dotnet/dotnet --version` = 10.0.404. `<project>/.tools/heavy-slots` = 2. `<src>` sha256 first 16: clone 6dc8394528ea9f94, heavy df9add82469efad0, hosted3 969fe376db2f8823, words 1863886bb7e2a421 (equal to B2989A's S6).
- Model: `models_latest.json` levels.opus = claude-opus-5-5. OXPd `CLAUDE.md` line 7: "every agent on this project runs on the newest Opus". `model-routing.md` `grep -c -i oxpd` = 0. Launch with `BRIEF_SEAT_LEVEL=opus`. Landing rule: squash, `<project>/CLAUDE.md:82`.

## Lane B (X437): items in and out
IN: 433, 437, 438, 462 (comment and README only, the value stays 330), 463 (code; no deterministic cell without a seam, Q2), 464 (fixed in `EntraSignIn.CompleteAsync`, so both routes are covered by one change).
Reply effect: only 437 changes a reply, and only for a second callback carrying the same state after both callbacks passed the find. A phone's browser sends one.
DROPPED:
- 466: NEEDS KAM. Cancel during the redeem is a legal tap, and either fix shape changes its reply (Cancel disabled, or a `CancelAsync` aware of a redeem in flight). Option 1 is in `src/Datasec.Suite.Panel/PanelAssets.cs`, which PR 289 just changed. The item also says a cell needs a held token answer that the rig's fake lacks.
- 426: ALREADY MET at BASE. C21 (6 wrong-key shapes, `2 * StartsPerCaller + 1` posts each) and C22 cover F1, and the class summary at `CT:23` now reads "C01 to C04, C06 to C17, C20 to C26". It is a records tick (Q-F).
- 229, 250, 259: their paths are in `src/Datasec.Suite.Onboarding/` and its tests, which are Lane C's folders, not Lane B's. 250's point (5) needs the product owner's word. 229's stopped-undo read-back and cancellation cells are startable in a Lane C kit.

## Lane H (X438): items in, out, and the H2 list
IN (ranked for the Christmas app parity of the scan targets that the Server already calls, `ScanRoutes.cs:245`, `:267`, `:275`): 169 upload half, 202 (three modules and the fields write), 193, 132.
ALREADY MET: 178 (`UT` rows `.` and `..` for the drive and folder ids; the team id rule is now an exact GUID with 11 refused rows at `TeamsTests.cs:68-78`).
DROPPED, needs a tenant: 275 (the window), 277 (the find's visibility), 215, 189, 213 (first tenant run points).
DROPPED, needs Kam: 212 (DEV-24 approval).
DROPPED, another lane's path: 295 (Server/Panel, Lane D), 171 and 302 (host wiring), 180 and 184 (panel and host lanes).
**H2 (later kit), startable against fakes:**
- 203 and 205 and 191 (`src/Datasec.Suite.AdminApi/UniversalPrint/`, outside the commissioned dirs: align the assertion bound or name it in the README)
- 169's download half (sizeless download refusal; it collides with F12 row `over`, Q1)
- the OneDrive download time-out cell (needs an async fake and a FileRig option)
- 257/264 rows for DEL and C1 at an end and in the host
- 202's identity store PATCH (`src/Datasec.Suite.Identity/CsaStore.cs:137`, outside the dirs)
- 132's "no next-link length bound" (a design point)

## Chain inputs (each produced earlier or present at BASE)
| Step | Input | From |
|---|---|---|
| 0 | the Stamp, `<src>` tools, BASE blobs | Tuesday's stamp; present |
| 1 | lane folders, the clone, the owned list, the message | Step 1 itself |
| 2 | the cells | Step 2, on the Step 1 clone |
| 3 | the rules and mutants | Step 3, after the Step 2 reds |
| 4 | the staged 10/9 paths | Step 3 |
| 6 | the commit and T | Step 4; S2 |

## Read lists (bytes by program over `git show 748838db:<path>`, awk ranges)
- **X437:** CLAUDE.md 12166 B whole + ranges 45745 B = **57911 B**. Counted whole by stamp_check, the 10 ranged files are 357946 B, so exemption (a) needs every file of 15360 B or more marked RANGED; each is written `<alias> a-b`.
- **X438:** CLAUDE.md 12166 + GraphResend.cs 1179 whole + ranges 37721 = **51066 B**.
- Kits: X437 10240 B, X438 9888 B. Both sidecars are filled, and `stamp_check.py <kit>` exits 0 on both (launch mode: repo paths unresolved until `STAMP_CHECK_REPO` is set).

## D-decisions (mine)
- D1: 464 is fixed by `Cancel(state)` before the InvalidArgument throw in `EntraSignIn.CompleteAsync`, not by a callback check in `PhoneLink.cs`. One change covers both routes (phone match and panel callback), and no reply changes. So X437 owns `EntraSignIn.cs` and `EntraTests.cs`, and X438 owns no Identity.Entra path (B2995's partition text says X438 owns Identity.Entra: harmless, since X439 is text only).
- D2: 437 keeps the 3-argument `TryHold` as a wrapper, so `PhoneLinkCellTests.cs` is untouched. The race cell PL11 calls `PhoneLinkRoutes.CallbackAsync` twice directly, so it compiles at BASE and is red there.
- D3: 462's value stays 330, because changing the agent route's idle time changes live behaviour. The README's 330-second lines are mapped to the code that sets them: lines 282 and 895 describe the panel's broker sign-in, which passes `PanelSessions.IdleTimeout` (3 min) at `PS:797` and `PanelSignIn.cs:391`. That is a wider correction than the item text names.
- D4: X438's 202 cells are pinning cells, green at BASE. They are proved able to fail by the mutant mResendAll in `GraphClient.cs`, which is applied and undone and never owned.
- D5: The kits use T from S2, not a typed number. T = 6229 at 3a52f970 is above, for the stamp.

## Q-questions for Tuesday (each with a default)
- Q-A (X437 Q1) The losing callback's answer: default (a) 400 empty with no cookie and no cancel, as PL09's sequential second callback.
- Q-B (X437 Q2) 463's cell: default (a) none (no seam), recorded as code met and race unpinned.
- Q-C (X438 Q1) 169 refuses a sizeless stored answer on the live scan-to-My-Drive path: default (a) yes, as SharePoint and Teams already do in the same scan routes. (b) would hold it for a tenant read.
- Q-D (X438 Q2) A rig that cannot answer 429/503 without a fake change: default (a) STOP question (fakes are not owned).
- Q-E Partition for X439 (B2995): carry into its stamp that X439 writes none of `src/Datasec.Suite.Server/README.md`, `src/Datasec.Suite.{OneDrive,SharePoint,Teams}/README.md`. Its lane item 374 (Mailflow README) is owed only to the change that first calls the reconcile, which neither kit makes.
- Q-F Records (R451 or later): 426 met at BASE (C21, C22, summary); 178 met at BASE; 466 needs a card for Kam (Cancel during the redeem: disable Cancel with the numbers, or a redeem-aware Cancel).
- Q-G Heavy: X436, X437 and X438 are all heavy. With 2 slots, heavy.py queues the third. Default: launch X437 first (the sweep ranks B before H), X438 beside it.
- Gates: both G1 (X437 is the sign-in path; X438 the scan targets).

## UNMEASURED
- Local totals and timings (no build). The C# cell and mutant text has never compiled.
- C27's premise that leaving out `--Suite:HostName=` gives a null HostName: DERIVED.
- PL11's `DefaultHttpContext` route call: whether `PanelRoutes.RenderAsync` runs on it unaided.
- mResendAll's run time under the layer's throttle wait.
- Whether Graph ever answers an upload with no size (169).
- The lab M577's 180 s (RELAYED from item 462).

## Outside the fences
None crossed.
- Git in the project: `ls-remote`, `cat-file -t`, `show`, `ls-tree`, `rev-parse`, `grep`, all with `--no-optional-locks`, in the project checkout and the read-only x428 clone.
- `gh api -X GET` only, under OXPd_2's own `GH_CONFIG_DIR` (pulls, PR files, commits, compare, git trees, matching-refs, runs, jobs, job logs).
- One `dotnet --version`. No `.env`, `3_Access_Keys`, decision queue, scoreboard or ledger read.
- Three hook refusals ran nothing: an unquoted `======`, an unquoted `set -- $spec`, and an `rm -f` of my own old sidecar. The old sidecars were then moved to scratch with `mv`, not deleted.
- One `ls-remote` against a bare GitHub URL failed ("Repository not found") and was rerun through the project checkout's own remote.

DRAFTER B2994: DONE
