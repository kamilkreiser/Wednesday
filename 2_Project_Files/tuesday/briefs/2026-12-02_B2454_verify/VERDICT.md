# B2454 G1 review: Composer seat C116 (B2437, demo deploy of main 58ccf134 and the rebuild of EXAMPLE A and B)

Reviewer: independent, read-only, Tuesday s361, 2026-12-02, started about 13:46 AEDT, written 13:53 AEDT (`date`).
Read: the commission; the kit (lines 1-157, two pages); ANSWER-1; the seat's STATUS (314 lines, whole); the evidence folder's raw captures.
No Azure, ssh, run-command, or HTTP to any host. No writes outside this folder. My scratch is in this folder: `strict_compare.py` and `strict_compare_out.txt`, `span_diff.py`, `manifest_compare.py`, `decode_h.py` and `H_*.txt`, `seat_compare_rerun.txt`, `scratch_az_ctrl.txt`.

## BLUF
The deploy and the rebuild did what the two cards said, and every G1 question reads YES from the raw captures:
- the release reads `5db37614` by four reads;
- the four read-only engagements are unchanged from before to after;
- every `az` line is inside `HPSM-DEV-RG`;
- temp access is closed;
- nothing changed except the release registration, the deploy, and the two new engagements.

**One Major process finding.** The kit said "Any other difference = STOP at that snippet", and ANSWER-1 item 4 repeated it. The seat instead met seven first-time DIFFs (19, 23, 32, 39, 45, 49 and 54) by adding rules to its own comparator, then kept going. It did this right before writes: 46 raises the exceptions, 51 is the reviewer approval, and 55 is the Release. It did not stop and ask.

I re-compared every snippet without the seat's rules. All of its judgements hold, (f) and (g) included: every remaining difference is a date, a time, a hash, a length, or a slice shifted by the 10-character name change. Ordered by content, the two exception registers match the rehearsal's exactly, 24 for 24. So no harm was done, but the stop rule was broken.

## Answers to THE G1 BRIEF (from the raw captures)

**1. Did anything but the two engagements and the deploy change? NO, as far as measured.**
- `vm-state_before.txt` against `vm-state_after.txt` (`diff`): only three lines differ. They are the clock line, one added row `5db37614db639330|draft|t`, and `7|7` -> `8|8` (the content release and its capability release).
- `vm_read_before/after`: only these changed:
  - the six built services (new images and containers);
  - the served bundle, with the W1 hint new 1 / old 0;
  - the image markers: `footerFirstLine` 0|4|4, `EXCEPTION_FONT_SIZE` 0|3|3, `isCamelBoundary` 0|2|2;
  - disk and load.
- db, mail and objects: same container ids and StartedAt values, and the deploy log shows them only as "Running/Waiting/Healthy". None was recreated.
- After Part E, E5 reads 22 engagements (20 + 2), still 8 content releases, and the two new ids on `5db37614`, both released.
- The old-hash output is byte-identical to D7 apart from the total (see 3).
- Not measured: a full state read after Part E (the kit did not ask for one). Other tables after Part E (audit, exceptions, answers) are therefore unread.

**2. Did the release read `5db37614` by four reads? YES.**
- `d7_readback_vm.json`, head `== 2026-12-02T01:57:41Z c116-readback` and its end marker:
  - tree release-demo `5db37614…`;
  - api container `/repo/content/release-demo/CONTENT_HASH` `5db37614…`;
  - the database row `SYNTHETIC DEMO 5db37614db639330 | 5db37614… | draft | true`;
  - `composer` against `composer-58ccf13.tar.gz` equal 993/993, and `composer.prev` against `composer-b468129.tar.gz` equal 974/974.
- `d7_agreement.txt`: T = C = D, AGREE=YES (control NO).
- The fourth read, `snippets/e01_running_release.out.json`: status 200, label "SYNTHETIC DEMO 5db37614db639330", synthetic true, running true.
- Before the deploy, Step 3 read T = C = D = `05070f1d…`, with 7 releases and none of them `5db37614`.
- Info: read D is the existence of the registry row with that label. Every row reads `draft`, so the "running" fact comes from E01 alone. This is C114's design, unchanged.

**3. Do the four read-only engagements match the card before and after? YES.**
- I decoded the gzip payloads of `step3_readonly.json` and `d7_readonly.json` (`decode_h.py`; sha256 of each equals the one the capture prints).
- `diff`: only `content releases registered | 7 -> 8` and the added `5db37614` row.
- The four rows are identical: `8eac291a` released 1.0.0, `8754dc06` released 1.0.0, `becf5f6b` draft, `62c8d3bc` in_technical_review. Each is on `05070f1de8f964a6` and has highest_version 1.
- E5 (Deviation 14): E5's old-hash section prints no payload, only its sha256. I re-derived the seat's proof myself: D7's decoded text with only `engagements total | 20` -> `| 22` gives 2414 bytes, sha256 `29041e40b72abb21bc8513e79f1a11e71494d028e245d5bae74dcaab1e5887f0`. That equals E5's printed `M` sha256. Control: one state letter changed gives `ad0f6939…`, which differs.
- So no row of the four moved, by id, state, version, or label.

**4. Did any `az` call leave `HPSM-DEV-RG`? NO.**
- `az_commands.txt` holds 20 lines.
- `/usr/bin/grep -i -c sales-portal` gives 0. Control: a scratch copy with one planted `datasec-sales-portal-rg` line gives 1.
- Lines other than `az account show` that do not name `HPSM-DEV-RG`/`hpsm-dev-rg` (awk): 0. Control: the planted line is flagged, giving 1.
- Every line carries `--subscription 0c57ab37-…` (20 of 20).
- Names used: `hpsm-demo-vm` (9), `hpsm-demo-vmNSG` (8), the rule `default-allow-ssh` (a read, 1), and the seat's own rule `friday-laptop-ssh-temp-b2437-20261202` (create and delete).
- Verbs: account show 1, vm get-instance-view 1, nsg rule list/show/create/delete 5/1/1/1, resource list 2, vm list-ip-addresses 1, vm run-command 7.
- `azrun.sh` refuses sales-portal (rc 90) and a line without the group (rc 91) before it appends and runs.
- Resource ids: 7 before and 7 after, a list identical to B1608's.

**5. Is temp access closed? YES.**
- `key_removal.txt`: 2 lines -> 1, 0 matches for the temp key, 600 hpsm, and `cmp` IDENTICAL to `.pre-friday-b2437-20261202`.
- `nsg_after.txt`: rules `default-allow-ssh:1000 allow-http-https:1010`, and 0 rules named `*b2437*`.
- `az_commands` shows the delete at 02:13:40Z.
- `ssh_closed_proof.txt`: ssh with the temp key `Operation timed out`, exit 255. The laptop IP is not the standing /32 (`key_append.txt`), so a timeout is the expected proof.
- `vm_tmp_cleanup.txt`: 7 -> 0.
- D8 finished (02:14Z) before Part E started (load wait from 02:14:33Z, driver at 02:16:36Z).
- Driver: both pids stopped by pid (SIGKILL after SIGTERM was trapped), port 18751 free (lsof rc 1, curl rc 7), 0 Chromium.

## Item 2: the seat's own extensions after ANSWER-1

**Deviation 4: the two seat-written read-only snippets.**
- `diag/d01_tenant_picker_read.js`: reads the path, the `#pc-tenant` option count, the `select`s, the labels, and the session key NAMES (`token` is excluded; it returns only `hasToken`). It takes one screenshot. Its answer saves nothing.
- `diag/d02_32_tail_read.js`: opens two control pages of the seat's OWN engagement A (`pc.A`). It returns the length, the date strings, the name-hit count, and the text after 2600 characters.
- Judgement: both are read-only in effect, and neither opens another engagement.
- Its header says "Nothing pressed", but it calls `pc.dismiss`, which clicks a dialog's "Stay signed in" or "OK" when one is present. That is a session keep-alive, the same as every replay snippet does. Info.
- They still fall under refuse item 8, "anything in the app beyond the replay". The kit lists no read-only exception, so they needed a question to Tuesday first. They did not need judgement by the seat. See **m1**.

**Deviation 13 (and 5): the comparison rules.** I re-compared every one of the 43 A and B answers against `Briefs/2026-11-30_B2334A_evidence/snippets/*.out.json` with my own `strict_compare.py`. It normalises only what the kit names: uuids, ISO timestamps, the base URL, the two example names, the evidence folder name, and the expiry. None of the seat's rules (a) to (i) are in it. For every residual leaf, `span_diff.py` printed the differing character spans. Results:
- Of the 43 snippets, **16** leave no residual at all (18, 20, 22, 25, 26, 28, 30, 31, 38, 42, 43, 46, 48, 50, 52, 59). 28 and 42 are `ok` false in both, with the same first error line.
- Every other residual span falls in one of these classes:
  - a 12-to-64-hex manifest or candidate hash;
  - "Nov 30"/"Dec 2", "Monday, November 30"/"Wednesday, December 2", "11/30/2026"/"12/2/2026", or a clock time;
  - the session-dialog clock;
  - a `len` lower by 10 to 12;
  - a fixed-length slice whose last 10 characters shift by the removed "REHEARSAL " prefix;
  - export `bytes` and `sha16`;
  - the badge in 45;
  - the first register row in 49.
- (f) **Environment badge** ("Local build · synthetic identities" against "Demo · synthetic identities", snippet 45). **Right.** The rehearsal ran on the local stack, and the demo's `/site.json` reads `demo` (D3/D7). Could it hide a difference? Only one: the rule maps both strings to the same token, so a demo that wrongly showed "Local build" would pass. D7's `/site.json` read rules that out. Negligible.
- (g) **Register rows ordered by uuid** (snippet 49: first row "Remote Firmware Upgrade (RFU)" against "Firmware Downgrade"). **Right.** I compared the two on-request `manifest.json` exports, which hold the full exception set, against the rehearsal's (`manifest_compare.py`). Every list was sorted, and uuids, ISO times and 64-hex were normalised. Result: **0 differences** for A (24 exceptions) and 0 for B. Control: one `item_key` altered gives 1 difference.
  - `pins.content_release_hash` is `5db37614…` in both, and `device_capability` is `cabbc60b…`. Only `input_hash` differs, because the name and date are in the inputs.
  - Could it hide a difference? Yes, within snippet 49 alone. The rule drops everything after the register header, so a changed risk, expiry or item in a row would go unseen there. In this run the manifest comparison, 46 (24 x 201), 50 and 51 (24 x 201, 0 residual) close that gap.
- Date forms, (d) (e) (h). **Right**: these are the "times" the kit already excludes. Could they hide a difference? A wrong due date or expiry in prose, yes. But 18 (the create, with the due dates) has 0 residual under my strict compare, and the expiry is a fixed table substitution. So nothing is hidden.
- (c) `len` treated as a size (32, and also 35 and 41). **Acceptable.**
  - 35's text is whole (975 characters) and compared, so its len rule hides nothing.
  - In 32 and 41 the text past the slice was never captured by the rehearsal either.
  - The gaps (−11 and −12 in 32, −11 in 41) match the name (−10), "Dec 2" (−1) and "12/2/2026" (−1). For 32, the seat's d02 accounts for them exactly.
- (a) (b) (i) slice windows: right. Each is the direct result of the kit's own name substitution, and the overlaps are identical (my span diffs show only a 10-character tail insert).

## Findings

**M1 (Major): the STOP rule was broken seven times, three of them right before writes.**
- FOUND: `compare_log.txt` lines 2, 9, 36, 81, 99, 108 and 117 show a first DIFF on 19, 23, 32, 39, 45, 49 and 54. Each time the seat added a normaliser rule and printed SAME 12 seconds to 1 minute 46 seconds later, then sent the next snippet:
  - 46 after 45 (24 exception raises);
  - 50 and 51 after 49 (24 reviewer approvals);
  - 55 after 54 (Release 1.0.0, which "cannot change").
- Kit E2: "Any other difference = STOP at that snippet: send nothing more and ask". ANSWER-1 item 4 restates "the STOP rule for any other difference".
- (f) and (g) fall outside the kit's by-nature list (identifiers, times, manifest hashes, byte sizes). (c) is arguable.
- The seat disclosed the rules (Deviations 5 and 13) and handed (f) and (g) to Tuesday, but only after the writes.
- TESTED: every A and B answer was re-compared strictly (above), plus both manifests compared regardless of order. NOT tested: anything the rehearsal did not capture (text past each slice).
- HOW:
  - `python3 -I -B strict_compare.py <name>` and `span_diff.py`. Positive control: 34's attempt-1 answer reads `ok` False against True, and the strict compare flags it.
  - `manifest_compare.py` with its planted control: 1 difference.
  - Negative control: 18 gives 0 residual.
- Outcome: no hidden difference was found. The rule was still broken, before irreversible steps.

**m1 (Minor): steps the kit did not allow.**
- (a) E00's first answer read 0 options, and the kit said "Not so = STOP". The seat sent its own diagnostic d01, then resent E00 unchanged.
- (b) d02 was sent to the app between 32 and 34.
- Both are read-only and both touch only the seat's own data. Refuse item 8 calls for a question first.
- FOUND in Deviations 3 and 4 and in `diag/`. TESTED: I read both scripts and both answers. HOW: `cat` of the `.js` and `.out.json` files. The 0-option answer is `snippets/e00_read_tenant_and_approvers.out.json` (61 bytes); the resend answer reads matches 1.

**m2 (Minor): the comparator's planted control is blind on 5 snippets and crashes on 2.**
- STATUS Deviation 5 says "A planted control fails (DIFF) on every file it was run on". `compare_log.txt` records no control runs.
- My re-run of `compare_rehearsal.py --control` gives:
  - **SAME** on 32, 35, 41, 58 and 63. The control raises the first `": <n>` value, which in those files is `len` or `bytes`, and the comparator's own rules then erase it.
  - An AttributeError crash on 28 and 42.
- TESTED: all 43 snippets, in `seat_compare_rerun.txt`. HOW: `python3 -I -B '<evidence>/scripts/compare_rehearsal.py' <name> --control`. Positive: 36 of 43 control runs print DIFF. Negative: the 5 that print SAME.
- Effect: for those 7 snippets the seat's comparison had no working control. My strict compare covers them.

**m3 (Minor): the wrap-time guard check is missing.**
- The kit (PRODUCTION GUARD 3) asks for the checks "at D9 and at the wrap".
- `cost_and_guard.txt` ran at D9 over 19 lines. E5's run-command at 02:39:01Z added line 20, and no wrap check over 20 lines exists (grep of the evidence and STATUS for `az lines` finds only the D9 line).
- My own check over the 20 lines passes, with controls (G1 answer 4).

**m4 (Minor): PRIOR WORK gaps, all disclosed.**
- C114's kit file was not read.
- C-152 and C-155 were read as headings only.
- The C115 kit was read whole for lines 1 to 40 and at a 600-character width after that.
- STANDING LINES 1 lists all three.

**Info:**
- **I1, the timing (commission item 3; Info only).** Slot 5 set only latest times (no swap after 22:00, no E2 after 23:00). The seat swapped at 12:55:55 AEDT and released by 13:38 AEDT. That was within the slots but is not "tonight" in the cards' words. Tuesday has already disclosed this to the product owner.
- **I2, the secret scan and its controls (commission item 4).**
  - `secret_scan_final3.txt` (02:43:48Z, 218 files: STATUS, every non-PNG evidence file, and the 12 office and PDF exports through their text) reports these hits:

    | pattern | hits |
    |---|---|
    | password values | 0 |
    | eyJ | 0 |
    | Bearer | 0 |
    | sig= | 0 |
    | email | 0 |
    | demo host | 0 |
    | VM IP | 0 |
    | laptop IP | 0 |
    | temp pubkey | 0 |
    | BEGIN | 1 |

  - The one BEGIN hit is the product's split test literal in `step1/compare.json`. The planted controls fired in 218 of 218 files.
  - The STATUS was written once more after that scan (13:44:03). I ran `c114_scan.py` on the final STATUS. It reports eyJ 1, Bearer 1, BEGIN 1 and sig= 1, and every one is the scan line's own pattern names (line 313) or "BEGIN READ ONLY" (line 146). There are no values; controls 2 against 1.
  - `scan_b2437.py` reads the project `.env` inside Python to learn the demo host and never prints it. The kit says the `.env` is "sourced in the launching shell only". This is a small departure, made to meet the scan's own host-pattern requirement.
  - The scanner's sha256 `64ebaea2…` equals the kit's pin.
- **I3, the evidence was rewritten after capture.** `step1/compare.json` had commit emails and signatures redacted, saved answers had the host replaced with `<demo>`, the deploy log had the release label redacted, and `az_commands.txt` had the laptop IP replaced with `<laptop-ip>`. The pre-redaction copies sit in the seat's scratchpad `_quarantine/`, outside the evidence. The raw "as captured" bytes are therefore not all in `Briefs/`. Disclosed (Deviations 8 and 9).
- **I4, order.** The D6 archive was built and copied to the VM (`/opt/hpsm/composer-58ccf13.tar.gz`, a write) at 01:53Z, before the D4 backup at 01:54Z. The kit says "BACKUP FIRST". The swap itself came after the backup and after the way-back test. Harmless.
- **I5, the STATUS file.** Its first line still reads `DEPLOY B2437: PENDING`. The Deviations skip number 11. "42 of 42 for A" does not reconcile with 38 A replay names plus the extra sends. There is one `cd` (Deviation 1). Two E1 sends of demo 57 (`.e1` at 13:18:28 and plain at 13:18:42) are not explained. All cosmetic.

**What the kit asked for, checked present:**
- the backup with its restore proof (572 TOC entries; `b2437_restoretest` counts equal; DROP proven);
- the way back written before the swap, with its test (sha `a572bfcc…`, 974 members, `05070f1d…` in the `./` path);
- the deploy log (RC=0, `migrations applied: none; already applied: 27`, registered, PREFLIGHT GREEN);
- the 15-minute health (restarts 0, 0 answers at 400 or above);
- the D7 marker rows;
- E4 (`check_c116.txt` 16 of 16 ok, the control fires).
- The footers: I re-read them with `pdftotext -raw`. "Datasec Policy Designer | Quandarra-Print-Baseline-2026" appears 17 times in A's stored PDF and "| Yarrowind-Print-Baseline-2026" 12 times in B's on-request PDF. Both are whole.
- The demo set against the rehearsal's snippets (`diff`): it differs only in the declared substitutions (18, 46, 57, 58, 59, 63).
- ANSWER-1 carried out in its order:
  - 57 at the 33 position (13:32:48) and at the 37 position (13:33:07), both with helpers listed;
  - the 34 attempt-1 check (first click unresolved, 0 off-site lines);
  - the 34 retry: SAME.
- Missing: the wrap guard check (m3) and C114's kit read (m4).

**Not tested by me:** anything on the VM or the demo live (fenced). The register's 7.2 pt. Routes A and B. The scan's four seat-specific patterns: their values are in the seat's scratchpad and in `4_Credentials`, which I may not read.

GATE B2454: GO WITH FINDINGS @ 58ccf13
