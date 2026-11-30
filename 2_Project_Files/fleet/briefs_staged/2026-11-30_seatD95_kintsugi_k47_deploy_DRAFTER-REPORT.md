# DRAFTER REPORT: Seat D 95th, Kintsugi round k47 (drafted 2026-11-30 about 20:50, Sonnet; no box, no server, no Linear, no GitHub, no mail; local files and the decision store's read verbs only)

Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD95_kintsugi_k47_deploy.md` (STAMP section last, "not yet read by Wednesday"; SELF-CHECK line in the exact form).
Clone `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-d94-base`: `remote.origin.promisor` = true (PARTIAL clone), `is-shallow-repository` = false, HEAD `013afdf5ed42a813cd3fb13ab30b1df1a4d58faf`. I ran no git history reads in it; files only, and I opened none of its tree (D 94th's evidence folder carried everything I needed).

## PROPOSED SHIP LIST (default) AND WHAT IS EXCLUDED
| service | keys | squash | gate status | default | why |
|---|---|---|---|---|---|
| **referral** | KS-2176 (PR 2205: ts-node/nodemon to tsx in five packages, dead jest/ts-jest out) | `581296f039b4` | gate 326 tier 2, **GO WITH NOTES at head `06fbdf9906d0`** (verdict.md line 1, read); merge 2026-11-12 03:42:25Z (history.md 3591, read); verification record for the merge NOT located | **SHIP** | merged, gated, no hold found, not payment by subject; first rebuild since base `ee1e1b832115`. Risk named in the brief: the image's start command must not name a removed binary (STOP check on the BUILT image). KS-2176 is already Done (history.md 303), so this ships but closes nothing. |
| originate | KS-1688 (PR 2298 gate 428 GO WITH NOTES after gate 427 NO GO; PR 2300 gates 430 and 432 GO WITH NOTES), KS-1695 (PR 2297 gate 426 GO WITH NOTES) | `c3c630d31525`, `013afdf5ed42`, `90b085d96dd1` | gate numbers from daily notes and a card; **verdict files for 426, 427, 428, 430, 432 NOT opened by me** | **EXCLUDED** | Wednesday's three read-only recounts before any KS-1688 deploy (below); the KS-1695 gap-2 card says the key count is "owed in the deploy round's brief, before any deploy, and the number comes to Kam". |
| anchoring | KS-1663 | `db427bf4c0e1` (PR 2194) | gate 318 tier 2 GO WITH NOTES at `fef6e751bf7a` (line 1, read): "every changed product line is a comment" | **EXCLUDED** | comment-only; held by Wednesday in k37 H6; D 88th's never-touch list; restart of the wallet-holding service (KS-535) for no behaviour change. |
| tenant-provisioning | KS-1152 | `69c4cdc10040` (PR 2073) | gate 257 r2 GO WITH NOTES at `2684a29d8f57`, F1 for Kam (read) | **EXCLUDED** | openapi-only; held in k37 H6; behaviour half already in api-gateway since k36 (history.md 1857). |
| auth | KS-1970, KS-2272, KS-2287, KS-2300, KS-2316 (+ follow-up) | 6 image-changing | gate folders exist (389, 390/391, 392, 412, 414); verdict lines not read | **HELD** | Kam's cards: mail-delivery-1123 = b (read), mail-sender-choice-1130 OPEN, users-no-organisation-1130 OPEN. |
| security | KS-1152 (test file) | `69c4cdc10040` | n/a | not built | `__tests__` path is not a build input (k46 S2). |
| 23 shared-only services | 28 keys | SHARED only | per-key verdicts NOT collected | **not rebuilt; seat measures** | standing option (i) (see C3). |

**The honest headline for Wednesday:** under every standing hold, the default k47 round ships ONE small service and closes no ticket. The tickets that would move under the Done rule are auth's (Kam's cards) and originate's (recounts first). That is why Q1 leans to the recount-first variant.

## THE THREE RECOUNTS (found, with sources)
STATE-wednesday-archive.md line 102 (verbatim): "Before any KS-1688 deploy: the three read-only recounts to Kam (owner-less docs; keys without a connector id per box; verified recipients with a write role/scope per box)". (Lines 24, 49, 76 say it shorter; live STATE-wednesday.md line 24 repeats it; line 421 and 19 more copies carry the squash-level form "recounts owner-less documents AND counts keys minted without a connector id".) Source for recount 2: card `secuura-ks1695-gap2-shared-connector-identity-1129` = a, delivered_artefact "THE MEASURE HALF IS NOT DONE ... owed in the deploy round's brief, before any deploy, and the number comes to Kam." Source for recount 3: PR 2300 / card `secuura-ks1688-recipient-may-version-1130` = b. "Per box" includes demo (not this seat's): Kintsugi only.
**Proposal:** originate EXCLUDED by default (STAMP Q1 default). My lean is the alternative (b): recounts as ITEM 0, numbers in STATUS A, a STOP, and the originate build only after a GO quoting the recounts delivered. Reason: originate is the only own-folder change that closes a High access gap, and the recounts are cheap read-only reads (D 94th's `stream_d94.sh ro_u` pattern). The brief's section 10 carries the three counts' shape; table and column names are NOT ESTABLISHED, the seat reads them from code and shows the SQL in STATUS A before running it. One thing no source settles: whether Kam must ANSWER the numbers or only RECEIVE them (Q1 sub-question).

## C-LIST: CORRECTIONS TO THE COMMISSION
- **C1. "anchoring (KS-1663)" is a COMMENT-ONLY change.** PR 2194 changes custody-join comments in `anchorOverwriteGuard.ts` and a test (history.md 2051; gate 318 line 1). m5 marks it IMAGE only by the path rule (a comment moves compiled output). Wednesday already held it in k37 (H6), and D 88th lists anchoring as "Never touch". Not a KS-535 wallet-rule violation to leave; a restart of the wallet-holding service is the risk.
- **C2. "tenant-provisioning (KS-1152)" is OPENAPI-ONLY** per k37 H6 and was held for that reason; its behaviour half runs in api-gateway since k36.
- **C3. The commission's default for the 23 shared-only services conflicts with a standing ruling.** "Option (i): a service whose only change is a shared-package file holds" is Wednesday's ruling (k37 H6, D79-W9 "continue", carried in k45 and k46 H8 and in "RULED BY WEDNESDAY, STILL OPERATIVE"). The brief makes the commissioned measure the default, but rebuilds NONE without a GO naming services (lifting option (i) per service). Also a many-service build is limited by disk: the last free reading was 70,614 MB (D 88th, carried; D 94th did not read disk), gate 60,000 MB, no prune without a new Kam card.
- **C4. "KS-535 wallet rule"** : KS-535's own text was not re-read; the brief carries the pipe-only `ks535_ro` form that the last rounds ran (hashes and lengths, never values) and the grant row's "demo wallet mnemonic never shared with Kintsugi". nft-certificate (one of the 23) carries the anchoring wallet's mnemonic: the brief bars naming it without its own quoted lift.
- **C5. "Closing KS-2176 etc.":** KS-2176 is already Done (S 133rd, history.md 303); deploying referral closes nothing. The commission's goal "resolve as many as possible" is only partly a deploy matter.
- **C6. The gate for PR 2298 was NO GO first (gate 427), GO WITH NOTES at gate 428;** the squash is `c3c630d31525`. Gate numbers in the table come from daily notes and card text; the verdict files were not opened.
- **C7. Ordinal:** `seat d 95th` = 0 (control `seat d 94th` = 1, so D 94th's entry HAS landed at line 1 of history.md); no `seatD-95th` folder. Confirmed 95th unused.
- **C8. D 94th's certification counts are NOT a k46 carry:** D 89th's repair (history.md 233: 10 certifications submitted to confirmed on Kintsugi) and D 93rd's registry backfill (8 rows) changed rows since k46's census; the brief tells the seat to compare counts to themselves before and after.
- **C9. REVISION naming:** the preserved file is named `REVISION.pre-<SHORT of the NEW pin>-k47` = the k46 file (k46 convention), which looks inverted; carried unchanged and dry-proved by the seat.
- **C10. Box-date trap:** the box is UTC; its midnight is 11:00 AEDT. A round started tonight and running into the morning crosses the tag date.

## Q-LIST FOR WEDNESDAY (the STAMP, defaults in the brief)
1. originate: EXCLUDED (default) or recounts first with a STOP (lean)? And does Kam ANSWER or only RECEIVE the numbers?
2. anchoring: keep the k37 hold (default)?
3. tenant-provisioning: keep the k37 hold (default)?
4. 23 shared-only: measure and report, rebuild none without a GO naming them (default), or leave unmeasured? (nft-certificate barred without its own lift.)
5. referral alone as the default set (default)?
6. auth HELD, never named (default).
7. Pin `013afdf5ed42` unless the GO names another.
8. Keys whose gate verdict cannot be found (PR 2297's file; KS-2176's merge record): NOT ESTABLISHED, not shipped (default).
9. Rsync of held services' source files: limited to the set's paths plus shared reads (default) or the k46 full diff?
10. Phase 2: LC-A and LC-B only (default).
11. Demo untouched, production untouched.
12. D 94th findings 1 to 4: read and report only.

## NOT MEASURED
Everything on the box (free disk, ids, StartedAts, REVISION, tags, census, certification counts); develop's tip after D 94th's read; build cost for referral; referral's start command and `ts-node` use in its image; contentfp roots for a package-file-only change; recount schema; the gate verdict files for 426, 427, 428, 430, 432 and the line-1 verdicts for gates 389 to 414; per-key verdicts for the 28 shared-only keys; Linear states; KS-535's text; whether the k37 holds were ever lifted after k37; routing row C6 (carried). The payment check is by squash subject only, not by diff.

## DIFF-STYLE SUMMARY VERSUS THE k46 TEMPLATE
Kept: provenance discipline, standing lines, authority (re-quoted WHOLE from the register, line 28 and line 17, pasted by script and asserted), BOX ACCESS PIN, NO PRUNE, holds, Phase 0, REVISION, KS-535, verify matrix shape, Phase 2, wrap. Changed: set from originate-alone to a GO-named set (default referral), four-places re-key; section 2 rebuilt as a ship table with gate, hold and payment columns; H2 to H5 added (originate recounts, anchoring KS-535, tenant-provisioning, payment); H10 added (D 94th findings); disk figures re-based and marked unmeasured; referral start-command STOP; shared-only measurement (STATUS A, Q7); Q13 recounts block; STAMP moved to the END as numbered questions with defaults; k46's STAMP S1 to S9 carried as operative rulings.
