# DRAFTER REPORT: Seat C 67th brief (KS-1831 PR 1, built from the C 66th's HANDOVER)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC67_ks1831_signature_check_build_from_handover_DRAFT.md
Size: 16019 bytes by wc -c (under 16384; 19 bytes over a decimal 16000; the first full draft was 18965 and was cut). At-sign count 0 (control: the hash-sign character counts 27 in the same file). Heading line "RULED BY KAM, NOT YET IN AN ARTEFACT" present exactly once as a whole line. Clock-shaped strings (two digits, colon, two digits): 0. Stamp and SELF-CHECK placeholders present (2). No write outside these two files; no git write, no install, no test run. Two scratch files (the two card shows) are in my session scratchpad only.

HANDOVER sha256: my shasum -a 256 printed 08430c63f577a0a4a40089af162f75073c6454be835a96d9c56263c345154bbc, 9361 bytes: MATCH with the coordinator's and with the wrap mail.

## Read whole
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-66th/HANDOVER.md (95 lines)
- /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_ks1831_signature_check.md (the form)
- /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_ANSWER_plan.md
- /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_ANSWER_blake2b_and_wrap.md
- /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC66_DRAFTER-REPORT.md
- /private/tmp/wed_newmail/batch_20261207T203437Z.txt (the wrap mail, 19 lines)
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/src/__tests__/ks1831-sign-counts-only-the-registered-wallet.test.ts (175 lines)
- /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-c66-a/Blockchain/Dev/services/originate/src/__tests__/helpers/cip30TestSignature.ts (91 lines)
- decision_queue.sh show output for secuura-ks1831-signature-check-what-counts-1208 and secuura-ks1831-wallet-registration-not-proven-1208 (15 and 14 lines, saved to my scratchpad, read with the Read tool)

## Read in part (cut, grep or line range)
- documents.ts at 2345bb97 in s-c66-a: lines 1340-1476 whole, plus grep hits (61, 298, 1343, 1375, 1397, 1438, 1440, 1446, 1453, 3678, 3731, 3736).
- documentRepo.ts 114-130 and grep hits (116, 129, 1217-1226); signingMessageOf and getRegisteredWalletAddress: 0 hits (they are to be written; expected).
- packages/shared/src/cardano/wallet.ts 265-275 and grep (271 non-exported function, 352 verifyMessageSignature, 370 call); cardano/index.ts grep (line 10 export *); shared src/index.ts grep (line 134 export * from './cardano').
- originate package.json grep (13 generate, 20 blake2 ^4.1.1); originate package-lock.json counts (noble/hashes 0, control node_modules/blake2 1); root package-lock.json 7595-7596 (noble/hashes 1.8.0); Blockchain/Dev/.npmrc whole by cat (ignore-scripts=true, engine-strict=true); originate Dockerfile grep (14, 30, 83 npm ci --ignore-scripts); utils/crypto.ts grep (9 import blake2, 19 use).
- ks1831-sign-refuses-a-revoked-document.test.ts grep (44 app.listen(0, callback) with no host; mock_signature_x at 96, 105, 111, 116).
- signatories.ts grep (98, the users-row read precedent with ::uuid).
- The C 66th record folder: listing of top, tools/, evidence/, logs/, node24/; gates.py and one.py grep (gates.py 9 DEV = s-c66-a path, 12 GATES_NODE_BIN; one.py 4 ORIG = s-c66-a path).
- ANSWER_plan.txt, ANSWER_blake2b.txt and evidence/brief_c66.txt in the record folder: diffed against the staged copies; the record copies carry only mail headers in addition (first 6 diff lines read).
- The 8 Dec daily note: grep hits; line 104 read (cut at 600 characters): PR 2312 merged, merge commit 45e0ad4bbd5d92b739b74ff514c898815a56052b, parent 2345bb97, by the coordinator's GitHub read.
- PR 2312's file list: git diff-tree 2345bb97..45e0ad4b in /Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees/s-k108-base with lazy fetch off (the only local clone holding 45e0ad4b by my loop over worktrees/s-*). 12 files: 10 under services/tenant-provisioning, 2 KS-1890 fragments. None in originate, shared or any lock.
- history.md: counts 'seat c 66th' 1 (line 21, the 65th's forward mention), 'seat c 67th' 0, 'seat c 68th' 0, 'seat c 65th' 2.
- EXPIRING-GRANTS.md line 11: the card id, expiry, build-lane and deploy phrases each found by grep -o on that line.
- s-c66-a git reads: HEAD 2345bb97c72f4a10594021034e4cb33ca23a7972, is-shallow false, promisor unset (rc 1), status two untracked paths, no tracked change. Note: git status may refresh the index stat cache of that clone; no content changed.

## NOT read
- KS-1831 on the live board; develop's tip tree beyond PR 2312's file list; the 66th's logs (any of them), plan_mail.txt.sent, q_blake2b.txt.sent, PREDICTIONS_before_first_run.md; gates.py and one.py beyond the grep; the who-may card's show output (not run by me: the brief tells the seat to show it); auth cip8.ts and the CSL library; the CI config; the issuer front end.

## Wrong or differing from this commission against the sources
1. CELL COUNT. The HANDOVER and the commission say the test file has 16 cells. By my read it has 14 test cases: 6 `it` and 2 `it.each` with 2 and 6 rows (8 rows). The HANDOVER's 16 likely counts the four refusals inside the one 'another message / raw hash / other key / no key' cell separately. The brief gives both numbers and tells the seat to count. The file also has NO known-answer cell and NO library-load cell (search for 'noble' 0 hits; 'known' hits are all 'unknown' types), so condition 3 is unbuilt work, not done work.
2. THE 66TH'S TOOLS HARD-CODE ITS CLONE. gates.py line 9 and one.py line 4 point at worktrees/s-c66-a. The HANDOVER tells the next seat to run "tools/gates.py with GATES_NODE_BIN=..." without saying this; copied as-is they would run in s-c66-a, which the clone rule forbids. The brief tells the seat to repoint its copies.
3. "NOT YET IN AN ARTEFACT". The card's show output carries `delivered_artefact: .../2026-12-08_seatC66_ks1831_signature_check.md` with a delivered timestamp, so by the store the ruling IS in an artefact. The heading is kept exactly as the commission requires (the send gate); the coordinator may want to know the store already records delivery.
4. RULING TIME. The C 66th brief stamps the ruling "06:56:20"; the store's ruled_ts reads 06:56:47 (seconds and fraction in the source). Not carried into the new brief (no clock typed); named here only.
5. The C 66th's history.md entry: 'seat c 66th' counts 1, the 65th's forward mention at line 21 (the C 66th brief said line 13: the file has grown). By that count the 66th wrote no history entry of its own; its wrap mail does not mention one.
6. THRESHOLDS. The form's "75 percent: mail ONE line and wrap" is replaced by the commission's "HANDOVER.md by 70; never past 85" and the 55 percent split. I wrote the commission's numbers only; the 75 line is not in the brief. Say if both should stand.

## Could not establish
- Whether the HANDOVER's design matches the code at develop's tip: I read at 2345bb97, not at 45e0ad4b. PR 2312's file list touches none of this lane's files, so the lines should hold, but the tip tree was not read.
- Whether the 66th's node 24 binary still runs: the bin folder is present by ls; I did not run it.
- That the option-a detail in the card equals the HANDOVER's quotation beyond my eye: compared by reading both; they are identical word for word (card show line 7 vs HANDOVER lines 22-24, the latter wrapped across lines). The BLUF sentence is also present verbatim in the card's bluf field.

## Other: where-you-work decision and reasoning
The C 66th brief's clone rule (its CONTEXT RULES last bullet): "Work in your OWN full clone from ORIGIN's develop ... touch no tree that is not yours (s-c65-a is the 65th's)". Building inside s-c66-a would be working in another seat's tree, and on a base (2345bb97) that is no longer develop's tip. ANSWER_plan Q8 placed the commit in s-c66-a only for the 66th itself. So the commission's default stands and the rules require it: a fresh full clone s-c67-a at the tip the seat reads, the two files copied in with sha256 before and after, s-c66-a left untouched (read and copy only). Copying is a read of s-c66-a, which the rule allows.
- Decision tool: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh, `show <card id>` confirmed by running it read-only (rc 0 on both cards). Registration card: status open, default "the signature check is built as you ruled, registration is not changed, and a ticket records the gap", matching the brief's line that the default lets the build go on.
- The brief points at the C 66th brief for the BEFORE-AND-AFTER TABLE, the STOP list and the push and READY forms instead of restating them, to stay under the cap.
- The quotation under the ruled heading is marked as the C 66th's, relayed; the seat is told to re-read the card itself.
