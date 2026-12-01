STARTABLE: YES (after the Stamp; slot ORDER decides its place behind kit B2350, which is unstamped and has not run)

# B2435 lane C (seat R381): drafter report. MPS records: the V4 contract-half tickets (R4) and coordinator entries for R1 to R3

Kit: `2026-12-02_B2435C_SEAT-R381_mps-records-v4-api-tickets-and-readings.md` (307 lines, sha256 4dc82b5a...dd75 at 09:54:38 AEDT). Sidecar: `.measured` (90 claims, 90 measured; `stamp_check.py` rc 0). Clocks by `date`: first read 09:39:58, last 09:54:38 AEDT. Scratch: `fleet/state/s359/d2435C/`.

## BLUF
- **Five creates (slot CREATE), one for each V4 member group that has its engine half on main and no contract half or ticket:** NEW 1 fleet quantity (252), NEW 2 volume basis (254, rental and purchase lines), NEW 3 managed-service fee (255), NEW 4 section sell method (259), NEW 5 sites plus the PerSite value on the contract (257, MPS #155). Each one says its wire names wait on the product owner's names card. Each has a summary and six paragraphs, with a frozen sha256 for each.
- **Three coordinator entries** (R1, R2, R3) go in one commit on `records/b2435c`. Their numbers are taken by program from root main. Each reading is written as the coordinator's. The product owner's words quoted are D-06 a (without the K-09 parenthesis, which the scanner bans), D-12 a and C-116.
- **Records:** 3 BACKLOG rows (FILED-1 pointer, OWED-1, OWED-2), a JIRA.md section and a history entry. The kit has no comment, no move and no edit on any existing key.

## Facts re-measured (instrument; control)
- Code main is 10b7bbdc and open PRs are 0 (gh api GET). Tree: 823 entries, not truncated. 10 blobs equal by hash-object.
- Absences use `grep -r -o -i -F` over the main tarball (Api, openapi, API.md, web/src): fleetQuantity, volumeBasis, managedServiceCost/SellPerDeviceMonth and siteAllocation all read 0. The control over `src/MpsCalc.Engine` reads 15/42/7/7/10, and a planted line reads 1.
- PurchaseSectionDto (Dtos.cs:785-791) has 0 pricingMethod (the line record reads 1). QuantityRuleDto has 3 values; the engine has 4 (PerSite at :49).
- 32 pointers are each found once; with the last character changed, each reads 0.
- Jira has 433 issues, 268 Done and 165 not Done. MPSCALC-434 returns 404. Task type is 10030. Label `records-pass-1202` reads 0 (the control reads 7).
- 40 searches, all read to the end. The markers read 0, and the controls find 233 and 297 alone.
- Root main is ba5ae05d and the newest entry is C-194. The three files show ` M`. remote -v prints 0 lines. All four root files hold non-ASCII text (`file`).
- Scan: the COPY of `.tools/b2119/scan.py` (d21a053d) ran over 41 filled texts and found 0 hits; all 14 controls plus 4 extra controls fire.

## D-decisions (mine)
- D1: **Not filed:** tier override (MPSCALC-258's own text holds its Api half), projection (368) and quantity rule (358). UsageOnly is engine only, per R1.
- D2: PerSite on the contract goes into NEW 5 (it does nothing without sites).
- D3: Three entries rather than one. The R4 filing is recorded inside the R3 entry.
- D4: The ticket texts carry no entry number, so they do not depend on the records commit.

## Q for Tuesday (each with a default)
- Q-1 ORDER: run B2350 first. Default: `AFTER-B2350`, giving expected entries C-196 to C-198. B2350 hard-codes "C-195 once, C-196 0", so running it after this kit would break it.
- Q-2 CREATE: recommended `ALL`. The kit's own default is NONE.
- Q-3 The rental projection (R-30) has no Api member. Default: BACKLOG row only, no ticket.
- Q-4 Notes on 360, 237 and 258 pointing at the entries. Default: owed to a later pass (row OWED-1), because R4 says creates only.

## FOR TUESDAY: names card input (proposals, not ruled)
fleetQuantity (whole number, a bound; section = group of N); volumeBasis (two values, one device's / whole line's; casing open, since pricingMethod values are camelCase while quantityRule values are PascalCase); managedServiceCostPerDeviceMonth and managedServiceSellPerDeviceMonth (fee per device per month, internal); pricingMethod on the section (the line's two values); sites[] {site, devices} plus the PerSite rule value.

## UNMEASURED
- The ADF read-back flattening against real Jira. No create was made.
- The helpers are not written (the seat writes them).
- B2350's final numbers.
- The `launch_when_cool.sh` waiter was not run.

## Outside-the-fences disclosure
Only GETs: a tarball of main into scratch, Jira GETs through a copy of the s293 reader (the .env read by name in-process, the token never printed), and a tmux pane list. No write to any project, tracker or mail. No card was read and no decision_queue.sh was run.
