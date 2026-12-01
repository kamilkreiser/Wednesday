STARTABLE: YES (once stamped; slot 4 must carry Tuesday's reading of W2-DOCX, the Word half of the footer look, or the seat stops by design at Step 2 before any access to the demo)

# B2437 DRAFTER REPORT: kit SEAT-C116, the Composer demo deploy of main 58ccf134 tonight, then the rebuild of EXAMPLE A and B

Read-only drafter (Opus). I read the commission `2026-12-02_B2437_COMPOSER-DEMO-DEPLOY-TONIGHT_COMMISSION.md` and `DRAFTER_RULES.md` whole. Clocks are from `date`: the first instrument ran at 10:04:43 AEDT and the last before this report at 10:15:57 AEDT.
- Kit: `2026-12-02_B2437_SEAT-C116_composer-demo-deploy-58ccf134.md`, 156 lines. It has 12 lines with four underscores: 11 slots and the last line.
- Sidecar: `.measured`. `stamp_check.py <kit>` printed `109 claims, 109 measured, 0 not measured`, rc 0.
- Scratch: `fleet/state/s359/d2437/`.

## BLUF
- **The kit is the never-launched C115 kit (B2364), re-measured and re-issued as C116.** C115 had no `.pre-stamp` and `Briefs/` has 0 B2364 files. It would have stopped at its Step 2 on the two looks. Card 2 now covers them.
- **The mechanics are unchanged.** They are B1608's runbook (the last Composer demo deploy that ran: `DEPLOYED: B1608 demo @ b4681297...`) plus the rehearsal's 44-snippet replay.
- **What changed from C115:**
  - The names.
  - The two-card CONTENT-RELEASE CHECK, at Step 0 and again at D6.
  - A new Step 3(b): a pre-deploy re-count of 4 of 20 with the same 4 ids. A different count is a STOP for a new card.
  - A PRODUCTION GUARD section.
  - E4 now reads the footer looks.
  - The launch goes through `launch_when_cool.sh`.
- **Main has not moved.** It is `58ccf1343afd7550cbf320c4c02862276575c6bd` (10:04:43), the sha card 1 names. Nothing needs to ride under card 2's "deploy tonight".
- **Content hash (pinned in the kit):** demo `5db37614db639330a398957b852be76235fc1e411880ec87c2d80ab1420d2c1d`, draft `5679855b0b9c79482bc6180d8d2661b259b6c26c498224f29c26fb076a04f104`. Before the deploy they were `05070f1d...` and `62cf4932...` at b4681297.
- **Demo version:** b4681297 with release 05070f1d. This is RELAYED from C114's STATUS of 2026-11-30. No Composer Briefs file is dated after 11-30 (0; control: 19 on 11-30). I made no HTTP request to the demo; the reason is under "Outside the fences". The seat re-reads it at Step 3.
- **The 4 read-only engagements:**
  - `8eac291a-6050-49ca-85d4-52ea1ebd2e74` (EXAMPLE A)
  - `8754dc06-4245-42f5-814d-5fde84c55c04` (EXAMPLE B)
  - `becf5f6b-9407-4c4e-b77b-613bdede9a56` (Bellwarra review)
  - `62c8d3bc-04a0-4cca-a05e-206fe672af9f` (GUIDE v1.4 SHOTS)

  These are RELAYED from CARD-DATA (each id grep 1) and C114's raw capture (`rows on H 4 | on zeros 0 | on main 0`, `engagements total | 20`). The seat re-measures them in Step 3(b).
- **Runbook:** `DEPLOY.md` at 58ccf134, raw. It has 764 lines, sha256 `c5169c14...faa26`, and its step 3 (the backup) is at lines 47-56. The worked example is B1608's kit, STATUS and `evidence/scripts/` (22 scripts).
- **Deploy identity:** the project's own `AZURE_CONFIG_DIR` (`<Composer>/4_Credentials/.azure`, checked by name only). It must equal B1608's `identity_and_nsg_before.txt` line 2: tenant `d500ebad-...`, subscription `0c57ab37-...`.
- **Guard against production:** every call names `--subscription 0c57ab37...` and `-g HPSM-DEV-RG`, and touches only `hpsm-demo-vm` and `hpsm-demo-vmNSG`. The group holds 7 ids and `sales-portal` appears 0 times. A command log (`az_commands.txt`) must read `sales-portal` 0 times, with a planted control. The VM runs only the 9 `hpsm-demo-*` services, with `hpsm-poc` 0.

## Q-questions for Tuesday (each with a default)
- **Q-1 (slot 4, the one open item): W2-DOCX.** The footer cut also lands in the policy **Word** file:
  - The policy document spec's `footer` (`policy-document.ts:836`) is what `document-docx.ts:181` writes to `word/footer1.xml`.
  - Squash 3222c898's own message says: "The policy DOCX shares the footer text, so its first footer line is clipped the same way."
  - Card 2's Look 1 names "the policy PDF footer's first line" only, and its title says "two small PDF looks".

  Default: NOT RULED, so the kit STOPs at Step 2 before any az call. My reading: the same line of text from the same spec arguably rides with Look 1. That reading is yours to write, not mine.
- **Q-2: the HPSM-POC hold.** The VM is named `hpsm-demo-vm`, but B1608's `health_15min.txt` shows only Composer's 9 services. The launch line does not match the hold (grep 0; control on the hold file 1). Default: the hold does not reach this deploy. Confirm in slot 6.
- **Q-3: load.** load1 read 36.70 at drafting. `launch_when_cool.sh` waits until load is below 24 on 18 CPUs, and E1 needs load1 at or below 8 (B1608's form). Default: keep both. An E1 wait past 10 minutes is a STOP question.
- **Q-4: the card ids in kit text.** DRAFTER_RULES rule 7 conflicts with the commission's order to cite the ids. Resolution: the ids appear only in THE CONTENT-RELEASE CHECK, the seat makes no commit and writes no record, and FOR RECORDS is told to cite by date. Default: accept.
- Q-5 to Q-8 are C115's and unchanged: names with the run date; hard stop (B1608's deploy took ~35 min and the rehearsal walk ~55 min, so 2.5-3 h in all is PREDICTED); no rollback without the product owner after Part E; a missing reviewer or approver sign-in choice on the demo = STOP.

## D-decisions
D-1: pin S; a moved main = STOP, and reading it against "deploy tonight" is Tuesday's call, not the seat's. D-2: B1608's access. D-3: names. D-4: W2-DOCX is NOT RULED by default. D-5: one attempt. D-6: Part E only after GREEN and access closed. D-7: no old engagement is moved.

## Facts re-measured (instrument -> result)
- **gh** (project GH_CONFIG_DIR; account kamilDatasec):
  - `git/ref/heads/main` -> 58ccf134. Tree 37709d59, 1 parent, 3222c898.
  - `compare b4681297...58ccf134` -> ahead 6, behind 0, 6 of 6 commits with one parent, 64 files (45 modified, 19 added), +44465 -3189. By area: content/ 12, apps/web/src 2, migrations, compose, docker and scripts 0.
  - CodeQL `Analyze*` success on 6 of 6 squashes.
  - Alerts: 0 open, 20 fixed (the control). Open PRs: 0. `pulls/9999` -> 404. `pulls/135`: merged, head 694f74c0.
- **Cards** (`decision_queue.sh show <exact id>`; a bad id is rc 2, which is the control):
  - Card 1: a, ruled 2026-11-30T21:33:42.
  - Card 2: a, ruled 2026-12-02T10:03:27.004179. The commission says 10:02. The store reads 10:03:27, and the kit uses the store's time.
  - The W1 hint card: a, 2026-11-30T08:49:33.
- **Clone `.tools/b2334a/clone` at 58ccf134** (read verbs only):
  - `policy-document.ts` line 609 reads `EXCEPTION_FONT_SIZE = 7.2` and line 836 is the footer call.
  - Hint: the new text reads 0 then 1, and the old text 1 then 0.
  - Counts at 58ccf134: `footerFirstLine` 2, `EXCEPTION_FONT_SIZE` 3, `isCamelBoundary` 2, `renderedTextCredentialShapes` 1, all 0 at b4681297.
  - `authz.ts:119` gives the consultant the running-release read.
- **Prepared inputs:** C115's seven files are sha256-equal to its table. I renamed them with `sed` into `s359/d2437/proto/`; new shas are in the kit.
  - `make_demo_set.py` printed `DEMO-SET: OK 45 files ... lines changed 8; expiry 2027-12-02`, so all 45 rehearsal pins still hold today. Its 5 controls each gave rc 3.
  - 46 of 46 snippets compile in the driver's own `new Function` wrapper (a broken-body control fails).
  - `node --check`, `sh -n` and `ast` all pass.
  - `c116_agree.py` on C114's real capture with the markers renamed printed AGREE=YES (control NO). A cut capture was refused.
- **Rollback, the read-only half dry-run:** `c114_step2.sh` filled H=M, M=05070f1d. `sh -n` rc 0, 0 `@` left, and its SQL sits in READ ONLY ... ROLLBACK. The raw CONTENT_HASH at b4681297 is 05070f1d, the value Route A must read back.
- **Model rows:** C6 is line 96 and G1 is line 108. `models_latest.json` line 17 is `claude-opus-5-5`.
- **Port 18751:** lsof rc 1. Of the SEAT kits from 11-30 to 12-02, only the superseded C115 names it (control: 18741 is named by 2).
- **Panes:** Composer 0, Datasec 4. Composer processes: 0.
- **Name scan of the kit** (underscore-aware): 0 hits; the control `_by_Kam_` gives 1.

## Chain inputs
Step 0: the kit, the slots and 7 inputs (drafter scratch, BASE). Steps 1/2: GitHub and B1608's `words_*` (BASE). Step 3(a)/(b): C114's `c114_step1.sh`, `c114_agree.py` and `c114_step2.sh` (BASE). D1-D9: B1608's scripts (BASE) and the archive D6 builds. D7: the Step 0 copies. E1: E00 gives the tenant id, which feeds make_demo_set, then E01. E2/E3: E1's set, plus ids.json from 18/59. E4: E2/E3 exports. E5: BASE.

## UNMEASURED / NEVER RUN
- Everything on the VM or the demo, including the demo's current state, which is RELAYED from 11-30.
- The on-VM archive test, Routes A and B, and the reviewer and approver choices on the demo.
- Every snippet, the driver, E00 and E01 against the demo. Nothing was compiled in the project's own build.
- E5's values 2/4/22 are PREDICTED. The register's 7.2 pt is read by no tool.
- Gate verdict lines, tree blob counts and migration digests are RELAYED from C115's drafter (the range is unchanged).

## Outside the fences (disclosure)
1. **No HTTP to the demo, not even its health route.** The commission allowed one if the runbook names it. DRAFTER_RULES fence 4 forbids it, and the demo URL lives only in the project `.env`, which I did not read.
2. **One Bash call was refused by the no-rm hook before it ran** (an `rm -rf` of a scratch `__pycache__` that did not exist). Nothing was deleted.
3. **I printed the identity file's line 11 to my own terminal**, which showed the account email. It was not written to any file; the kit and the sidecar redact it as `<user>`.
4. **Scratch writes went only under `s359/d2437/`:** card prints, raw files, compare.json, proto/ and runs/. Outside scratch I wrote only the kit, its sidecar and this report. There was no az, ssh, docker, mail, Jira or project write.
