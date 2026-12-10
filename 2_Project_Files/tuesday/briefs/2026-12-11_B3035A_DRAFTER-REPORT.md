STARTABLE: YES after the stamp (heavy slot; Q2 and Q4 below carry the open risk)

# B3035A drafter report (OXPd_2 lane PH, seat X455)

- Fri 11 Dec 2026 09:16:35 AEDT: started; kit absent; reading.
- Fri 11 Dec 2026 09:22:41 AEDT: read the sweep, the rules, template B3030A with its sidecar and commission, the card (ruled a), and the 10 BACKLOG items. Main GET bb19c12c, 0 open PRs. Source taken from a GET tarball at bb19c12c (the PanelAssets.cs blob equals the contents-API sha). Design chosen; writing the kit.
- Fri 11 Dec 2026 09:26:18 AEDT: kit and sidecar written; stamp_check rc 0 in both modes.

## BLUF
Kit X455 (lane PH, HEAVY) builds the product owner's Cancel ruling first (item 466) and then 469, 463, 434, 496, 465, 471, 500 and 497 in one commit.
- **466, client side:** a sent number now also disables `ps-sec` (Cancel), and a new rule `.btn.ps-sec[disabled]` draws it grey.
- **466, server side:** the redeem's `OperationCanceledException` is caught when the request is aborted, in the same shape as `UniversalPrintRoutes.cs:97`.
- **Size:** 14 owned paths, all `M`, 0 `A`. 8 new cells. 5 mutants.
- **439 needs no change.** It is met at source (`SRM:324-327` and cells XS01-XS05), so it is FOR RECORDS only. 434's F5 (the request-path log) is likewise answered at `SRM:877-879`.

## Outputs
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3035A_SEAT-X455_oxpd-phone-sign-in-cancel-and-follow-ups.md`: **21909 B** (`wc -c`). Stamp S1-S7 are `____`, and the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 6412 B, 49 claims, 49 measured.
  - `stamp_check.py <kit>` gives rc 0 in launch mode.
  - With `STAMP_CHECK_REPO` set to my GET tarball tree at bb19c12c it also gives rc 0 and passes on (a) RANGES. The kit plus the files read whole come to 34075 B.
- **Seat read list** (python byte count of the kit's awk ranges at bb19c12c): 76899 B of ranges, plus CLAUDE.md 12166 B, plus the kit 21909 B, for **110974 B** in all.
  - That is over the 60 KB that commission B3030 used. B3035 sets no read cap, and stamp_check's cap is 153600 B. See Q5.

## Owned paths (all M)
`src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn.cs,PhoneLink.cs}`, `src/Datasec.Suite.Server/README.md`, `tests/Datasec.Suite.Panel.Tests/{ShellFrameTests.cs,PlaybookStyleTests.cs}`, `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, `tests/Datasec.Suite.Server.Tests/{PanelPhoneMatchCellTests.cs,PanelPhoneSignInCellTests.cs,PhoneLinkCellTests.cs,PhoneLinkRouteCellTests.cs}`.
- All 14 are inside the sweep's PH owned set.
- The sweep's PH set also lists `PhoneLinkRoutes.cs`, `PanelPhoneSignIn`-adjacent Hub files and `Hub/**`. The kit does NOT take `PhoneLinkRoutes.cs`, `Hub/README.md`, `Hub/PhoneLinkPage.cs` or `PhoneLinkCrossSiteCellTests.cs`. They stay unchanged and are named in the kit's STOP list.
- The STOP list of the other lanes (PA, A2, F, R) is copied from the sweep's table. Overlap: 0.

## Facts re-measured (main GET `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`, 2026-12-10T21:53:55Z, read 09:16:40; open PRs 0)
- **Card** (`decision_queue.sh show datasec-oxpd-cancel-during-redeem-1210`, kept in scratch and filtered on the id, 1 hit): status ruled, choice 'a', ruled_ts 2026-12-11T09:07:42. Its default text reads "disables Cancel together with the number buttons, adds a test for it, and catches the cancelled check on the server". The kit does exactly that.
- **BASE script**, computed from the PA literals at lines 19-41: 802 B, 22 LF, sha256 `3ae92cd6...`. This equals SFT:17/197/198, which is the control.
  - The new script (T1 and T2 in place of PA:33): **861 B, 23 LF, sha256 `e59514d13bfc406f4bdb3d721773473da8a2a529480fe2b3ca025b56de2d7764`**. This was computed by program, not built.
- **Census of the script literal.** `indexOf(' ps-num ')` appears in 2 files, PA and PST (control: `ps-pick` in the same 2). `PanelAssets.Script` is read in PST (P14, P15 and the comments), PageRuleTests:63-64 (ES5; `className` does not trip the `\bclass\b` rule), SFT F09 and PanelCellTests:613 (served text). Only F09, P14 and P15 pin bytes or the clause.
- **Style.** PB02 contrast reads only `PanelStyle.Playbook`, and no test reads contrast on PhoneSignIn. P10's `OwnSelector` matches `.btn.ps-sec[disabled]`. Neither `[disabled]` nor a stylesheet length pin appears in `tests/` (`grep` rc 1, no hit; control: `[disabled]` 2 hits in PS).
- **Server.** `EntraTokenClient.cs:91-95` rethrows the caller's cancellation. MatchAsync at PPS:703-709 catches `EntraException` only.
- **Rig precedents** (test-only seams for 465): the broker is replaced via `ServerHost.Build`'s replace callback (`PanelMailComposeCellTests.cs:276`), and sessions are filled to 64 (`PanelCellTests.cs:647`). `PhoneRig.StartAsync` is at PCT:1290 and uses that callback (PCT:1326-1334).
- **Cell names are free.** P17, P18, M15-M18, K15, K16 and PL13 are unused (controls P16, M14, K14 and PL12 each give 1).
- **BASE blobs** (`git hash-object` on the tarball): the 14 in the kit. PanelAssets `42776b6529af691c` equals the contents-API sha (control). PS `52bfb2737f` and PBT `2b59ac020e` equal the blobs in B3030A's sidecar.
- **Frozen texts** were extracted from the kit by program.
  - `words.py kit_msg.txt kit_T.txt` (the S6 tools copy) gives `WORDS: clean (2 files)`, rc 0. `--control` gives `CONTROL FIRED: 13 of 13`.
  - Seat-id regex: message 0, T/H 0; control `_X455_` gives 1. Non-ASCII: 0.
  - Message: 543 B, sha256 `de41623beddf28d020c3d501cc4bd0b41f78063c4e3b4b51daf4be194f4d5b33`. Lines: M1 67 chars, M2-M8 at most 71.
  - Every T/H line is at most 120 chars except T6, which is 122 (PS lines run longer, e.g. PS:317; kit Q3).
- **469 regexes**, checked with the python `re` equivalent; not run in .NET:
  - `class="a disabled b"`: BASE reads it as disabled, the H2+IsDisabled form does not.
  - `formaction="/b"` is refused. `class="formaction=x"` and plain markup are not.
- **Kit text checks:** person names 0 (underscore-aware, control `_by_Kam_` fires) and card ids 0 (control fires).
- **REFUSE-AT-ONCE inputs at drafting:**
  - `<lane>` b3035a-x455 is absent.
  - `matching-refs/heads/b3035a` gives 0 (control b2836 gives 4).
  - Briefs names with x455 give 0 (control x453 gives 2).
  - dotnet is 10.0.404.

## D-decisions
- **D1, 466 client.** The clause disables `ps-sec` together with `ps-num` (T1-T2). Only the match page holds a `ps-pick` form, so other pages' `ps-sec` buttons are untouched.
  - Grey: border `#94A3B8`, fill `#F1F5F9`, text `#475569` (text-to-fill ratio about 6.9, PREDICTED; no cell grades it).
  - "If the check fails, the page comes back with Cancel enabled" holds by construction, because every answer is a fresh page.
- **D2, 466 server.** Catch and return, with no binder change, because the response cannot reach anyone. A redeem the printer aborts still spends the code. The ruling makes that path reachable only by a lost connection, not by a Cancel tap.
- **D3, 463.** No product change, because PR 292 met the code. K15 pins `Pick`'s Waiting answer. The single read itself cannot be pinned without a product seam, and the kit records it as a code fact FOR RECORDS.
- **D4, 434.** The F2 fix is a `PhoneLink.Look` that returns the state and the choices in one link lock. The end stays `EndOf`, because `End()` is a no-op on a link that is not live. F5 is answered at source.
- **D5, 496.** The bound counts entries whose link holds a sign-in state, i.e. it is spent and still in the table. This is option (a) of the item's fix shape, chosen over "cancel at Expired", which would change what the printer page shows.
- **D6, 471.** Only 3 of the 5 lines are still over 120. The Panel README line 69 and the Hub README line 44 were wrapped by a later change (Hub README 40-48 are all at most 119).

## Inputs table (rule 4)
| Step | Needs | From |
|---|---|---|
| 1 | `<src>` tools, BASE, kit's M text | S6, S2, the kit |
| 2 | frozen T/H texts | the kit |
| 3 | cells, then `HoldCode` and the broker seam (Rule 7) | written in Step 3 before the cells that use them |
| 3 | K16 | `Look` (Rule 5), written in Step 3 after the product lines |
| 4 | mutants | Step 3 green tree |
| 5 | whole run | Step 4 tree |
| 7 | hosted totals | S2 (T+8) |

## Q-questions for Tuesday (defaults)
- **Q1** Scope: nine items in one heavy commit. (a) **Default:** accept, as the sweep's PH order. (b) Split 466 (+469) from the rest into two kits.
- **Q2** M16's observable. At BASE, an aborted redeem is assumed to leave a captured log line naming the cancellation (Kestrel or hosting). That is UNMEASURED. (a) **Default:** the kit STOPs if red-first does not show it. (b) Drop M16 and leave 466's server half pinned by code read only.
- **Q3** T6 is 122 chars. (a) **Default:** keep it.
- **Q4** 496 counts past Entra's own 10 minutes, up to the 22-minute sweep. (a) **Default:** accept (it fails safe, toward Full).
- **Q5** The seat read list is 110974 B, over B3030's 60 KB. (a) **Default:** accept; the heavy kit names 14 files. (b) Trim the PMT/PST ranges.
- **Q6** Owed after PH lands (from the sweep): `decision_queue.sh --delivered` on the card is Tuesday's, not the seat's. Lane R writes the CLARIFICATIONS entry.

## UNMEASURED / PREDICTED
- Nothing was built or compiled.
- The following are all PREDICTED: every red-first and mutant red, the totals (+0, +2, +6, so T+8), the .NET behaviour of H2/H5, RequestAborted firing on a client cancel over the rig's socket, and M16-M18's exact asserts.
- Hosted T and S2's counts are Tuesday's to fill.
- The browser rendering of the grey Cancel (M577) is UNMEASURED.

## Outside the fences
None crossed.
- **GitHub:** only `gh api -X GET` (branches/main, open pulls, a tarball, one contents call at 46522dcb for 471's old line, and two matching-refs calls) under OXPd_2's GH_CONFIG_DIR.
- **Source:** read from the tarball, extracted in my scratchpad (`/private/tmp/claude-501/s/203893933550/scratchpad/src`). No project clone was touched.
- **Card:** read once, by `show` on the exact id.
- **Local runs:** one `dotnet --version`, no build or test, no `cd`, and no `4_Credentials` or `3_Access_Keys` file opened.
- **Hook refusals:** a hook refused two commands (a `=====` separator, and an unquoted `set -- $x`). Neither ran, and both were redone without the pattern.

DRAFTER B3035A: DONE
