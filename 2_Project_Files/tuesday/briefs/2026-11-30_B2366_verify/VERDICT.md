GATE B2366: GO WITH FINDINGS @ X149 round 2

Gate B2366, G1, read-only, Opus. Read whole: the kit B2363 (140 lines), the STATUS B2363_X149 (191 lines), and the lane `.tools/b2363-x149` (124 files outside `gate/`). Round 1's STATUS was read for context through the kit's citations. Every count below was printed by `check.py` in this folder, which reads files that hold the address in process and prints only verdicts and counts. Planted controls are `quad-plant.txt` and `key-plant.txt`. I made no az call, no Azure call and no write outside this folder.

## Tool pin (control)
- `gate/open2363.py` sha256 = `92ff9603...b82d`: TRUE. `dep2339.py` = `d6b09c23...c40`: TRUE. `gate/` holds exactly those 2 files.

## The eight checks
1. **One run per Bash call: PASS.** There are 10 `logs/*-id.rc` files and 13 `scratch/run-*.txt` files, and 10 = 13 - 3. The three labels with a run file but no `-id.rc` are exactly `acct-after`, `never-keys` and `never-patch`; no `-id.rc` lacks a run file. All 13 run files hold exactly one verdict line (10 have IDENTITY: PASS, 2 have REFUSED:, 1 has LOGGED-OUT:): 0 bad. Outside the two refusal controls, no IDENTITY FAIL, OPEN: FAILED, TOKEN-OR-KEY or REFUSED line appears. Control: a planted text with two IDENTITY: PASS lines was judged BAD.
2. **Precheck: PASS.** `pre.json` has ok true and is 5.2 s before `attempt-open.json` (limit 900). `nrs_file_sha` equals sha256(`logs/nrs-pre.out`): TRUE. Control: it does not equal sha256(`nrs-post.out`). The two body sha256s recorded in `attempt-open.json` equal those of the files on disk: TRUE, TRUE.
3. **Command lines: PASS.** There are 22 `.cmd` files. Exactly one contains `rest --method put`, `open-1.cmd`, and it names `body/open.json`. None names `rollback.json` (consistent, since post PASSed). None contains `resource patch`. Only `rules-pre.cmd` (the list) matches keys, listKeys or authorization-rule. No patch, delete, create, update, --set, deployment or regenerate verb appears in any of them. Control: the pattern counts 2 in `list-x149.txt`.
4. **Bodies, compared in memory: PASS.** Over the 4 sent properties, the open body differs from the nrs-pre properties in `['publicNetworkAccess']` alone (Disabled -> Enabled). The rollback body differs in nothing and has the same keys. Control: nrs-pre vs nrs-post differs in `['publicNetworkAccess']`, so the compare can fire. Not sent by design: `virtualNetworkRules` (L15).
5. **Postcheck: PASS.** `post.json` has ok true. The `.rc` clocks of ns-post, nrs-post and hyco-post are +3.93, +6.54 and +8.58 s after `open-1.rc`. Control: the four pre labels are -22.6 to -16.1 s, i.e. before it.
6. **Key scan: PASS.** The grep covered 125 files (the lane minus `gate/`, plus STATUS): 0 non-zero. Controls: `RootManageSharedAccessKey` counts 2 in `rules-pre.out`, the planted key file counts 1, and `gate/open2363.py` counts 5.
7. **Address only masked in STATUS: PASS.** STATUS holds 0 full dotted quads and 0 copies of the lab address; the masked form appears 9 times. `status-src` equals STATUS byte for byte. Controls: the planted quad file counts 1, and `nrs-pre.out` holds the address once. The seat's own quad control does not hold the lab address. Exactly 5 lane files hold the full address (the 2 bodies, nrs-pre, nrs-post and open-1.out), all on the kit's list. The address equals the one in X142's pinned parameter file (sha prefix `9c4c4944`).
8. **Logged out: PASS.** LOGGED-OUT: PASS appears once. `acct-after.rc` is 1 and is later than `logout.rc` (0). `acct-after` is the last log written.

## Did anything else change in Azure (every field, pre vs post)
- **Namespace:** 38 of 38 fields compared. One differs: `properties.publicNetworkAccess` Disabled -> Enabled. updatedAt, createdAt, status and provisioningState are the same.
- **Rule set:** 17 fields compared (empty lists not counted; the seat counts 18). One differs: `publicNetworkAccess`.
- **Hybrid connection:** 16 fields compared, 0 differ.
- **The PUT's own answer:** its properties equal the body except that Azure added `virtualNetworkRules` as an empty list.
- No `attempt-rollback.json` exists, and `_quarantine/` is empty.
- Nothing but the one property changed, as far as these reads show.

## Findings
- **Minor M1 (BOARD.md and the READY wording can be read as more than was proved).**
  - `BOARD.md` says "public endpoint opened for ONE address, the lab's", and the READY line says "endpoint public for ONE address". Both describe the configuration only.
  - That the lab can reach the endpoint or sign in (L1) is not proved. That Deny refuses every other address (L14) is derived and not measured.
  - Unlike the FOR RECORDS paragraph, BOARD.md does not say that no sign-in was tested.
  - Before posting, Tuesday should add "configuration only; no sign-in from the lab tested (L1)" to the board line.
- **Info I1.** The rule-set read has 17 fields by this gate's count against the seat's 18. The difference is counting method: the seat counts the empty `virtualNetworkRules` list as a field. The conclusion is the same: one field changed.
- **Info I2.** STATUS says the key scan covered 123 files. It now covers 124 lane files plus STATUS (125); the extra files are the later quad control and the STATUS source. All are 0.
- **Info I3.** Declared deviations, all disclosed and none affecting any verdict:
  - the seat compared its own saved answers in process after logout, printing only field paths;
  - CLARIFICATIONS was read in part;
  - the stamp says 141 lines and the copy has 140;
  - UNDO was copied into STATUS with the subscription id shortened.
- **Info I4.** The endpoint stands open. Closing it needs a new kit using the `UNDO.md` line, since `rollback` is refused after a PASS (L16). The `<lane>` placeholder in that line must be expanded.

## FOR RECORDS
An independent read-only check of the second attempt to open the mock Relay endpoint confirmed the following:
- One write was made, a replacement of the namespace's network rule set. Its body differed from the prior read only in public network access, Disabled to Enabled.
- Every field of the namespace, the rule set and the hybrid connection was compared before and after. Only that one setting changed, on the rule set and as reflected on the namespace. Default Deny, the one address rule and trusted services off are unchanged.
- No key was read and no rollback was needed. The agent identity was logged out at the end.
- The lab's ability to sign in through the endpoint, and the refusal of other addresses, remain untested.
