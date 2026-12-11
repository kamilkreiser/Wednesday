# DRAFT COMMISSION B3079 (Tuesday s558, Fri 2026-12-11 evening): REDRAFT kit C (B3069A, seat X479, OXPd 1.9 card trigger handler) to HP's way, and draft the card-report CALLBACK lane. Write only in Tuesday's briefs folder.

## The ruling this serves (product owner, live board 2026-12-11 19:43:12 view=tuesday, card `datasec-oxpd-card-tap-callback-correction-1211`, choice a, label verbatim: "Build it HP's way"; option detail, the card's: "Action service plus one card-report callback on our server, as HP's demo does. Sunday's test checks it.")
Sunday's device test: the product owner's card `datasec-oxpd-sunday-test-time-1211` = b, "1pm Sunday, path open 12.45pm to 3pm".

## Inputs (read whole unless ranged)
- Kit C as it stands: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3069A_SEAT-X479_oxpd-flow1-card-trigger-handler.md` + its `.measured` sidecar, its round-2 receipt `.CHECK-RECEIPT.md` (FAIL K11 K13 K15b) and fix report `2026-12-11_B3071C_FIX-REPORT.md`.
- Analysis `2026-12-11_B3074_KIT-C-VS-HP-DEMO.md` (its Q4 recipe: D1-D4, D14 gaps; D3 = reserve ONCE after a decoded card; D5/D7/D8 for the wiring lane). Its HP schema citation actiondomain.xsd 1016-1024 was read by Tuesday s557; its demo-code claims are REPORTED by B3074, re-read them at source before freezing.
- Tuesday's rulings `2026-12-11_B3072_FLOW1-TUESDAY-RULINGS.md` lane C (Q2, Q7 and item 3: completion bound to the issued operation id, REQUIRED before any route) and round-2 receipt items K11/K13/K15b (Oxpd1CardDecoder holds max 64 readers and forgets only on Observe; Q8 there).
- Kit D (B3069B, X480, launching now, owns `src/Datasec.Suite.Adapters.Oxpd1/{Oxpd1Client.cs,README.md,Oxpd1Action.cs,Oxpd1Security.cs}`, `src/Datasec.Suite.Server/Oxpd1/{SecretStoreSecurityKeyStore,Oxpd1RegisterCardReaderVerb}.cs` and two test files): your kits must not touch those.
- The kit shape and tools: B3068A or B3069B kits (same folder) as the house pattern; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3070_FLOW1-KIT-CHECKERS_COMMISSION.md` for instruments, GH_CONFIG_DIR and project path.
- Main: re-read with `gh api -X GET repos/datasecau/OXPd_2/commits/main` (68180453 at commission; PR 309 may land).

## Do
1. Redraft kit C as `2026-12-11_B3079A_SEAT-X479_oxpd-flow1-card-trigger-handler.md` (new file; the old kit stays) so the handler follows HP's way: Action operations start the reader with the callback URI HP's schema requires; card data arrives at ONE card-report callback on our server; the handler correlates it to the pending read; reserve ONCE after a decoded card (D3); the completion is bound to the issued operation id (B3072 item 3) with a mismatch cell; the reader map bound fixed (K11/K15b: Observe called, or a stated Limit). Seam stays OFF every route unless the callback route is this kit's own and off by default; say which.
2. If the callback route cannot live in kit C without touching ServerHost.cs or route files another lane owns, draft it as a SECOND kit `2026-12-11_B3079B_SEAT-X481_oxpd-flow1-card-report-callback.md` with its own disjoint OWNED list and STOP list.
3. Each kit: closed SPEC, CELLS with predicted counts, CENSUS with controls, PLACES with OWNED + PARTITION (both sides, planted control), REFUSE AT ONCE, THE WORK, HOLDS, Questions with defaults, empty Stamp slots (S1-S8 + READ-WHOLE). Sidecar `.measured` with every measured line. No frozen code compiled.
4. Report `2026-12-11_B3079_DRAFTER-REPORT.md`: STARTABLE yes/no per kit, D-lines (decisions you made), FOR TUESDAY items (security ones marked), what is UNMEASURED, and what Sunday's 1pm device test must check for this path.

## Never
Write in the OXPd_2 project folder; clone into it; post to any board, mail or pane; touch a device, tenant or Azure. Read-only GitHub API. No secret printed.
Last line of the report exactly: `DRAFT B3079: DONE` | `DRAFT B3079: STOPPED <reason>`. Context at 70%: write what you have and stop with `STOPPED context`.
