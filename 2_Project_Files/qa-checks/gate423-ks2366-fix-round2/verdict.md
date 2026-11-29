PR 2296: NO GO (at head 32beca2156fccbcb3ce544022d8fb38b3f51f910; delta, tier 1)

# QA GATE 423, delta, tier 1: PR 2296 second fix round (KS-2366 legacy certification anchor repair)

Gate: claude-opus-5-5, findings only. Started 2026-11-27T12:14:10Z, finished 2026-11-27T13:36Z (both from `date -u`).

**PR state:**
- Read at the start (gh as kksecura, 12:14:46Z): OPEN, head 32beca2156fccbcb3ce544022d8fb38b3f51f910, base develop 4764b2cfbc28768ef9c7b684e2af2e0f2f1438e5, 6 files, +1796 -0. Commits: 329fae8c, af5e35fb, 32beca21. GitHub's tree sha for 32beca21 (749e474a4948…) equals my clone's.
- Re-read at the end: 13:35:23Z, as kksecura: OPEN, head 32beca2156fccbcb3ce544022d8fb38b3f51f910, base develop 4764b2cfbc28768ef9c7b684e2af2e0f2f1438e5, 6 files, +1796 -0 (unmoved).
- PR body: read as raw JSON through urllib (`_work/out/pr2296.json`). 21067 bytes, sha16 12ec308ed0b70269, byte-equal to the builder's `evidence/pr2296_body_after.md`.
- The delta af5e35fb..32beca21 is one commit: 6 files, +319 -40. `git diff --name-only 4764b2cf 32beca21 -- Blockchain/Dev/services Blockchain/Dev/packages Blockchain/Dev/migrations` returns 0 files.

**My setup:**
- Clone: `git clone --no-local` of the builder's `s-w80-base` into `_work/repo` (the source was only read). Commits are content-addressed, and I checked the head's tree sha against GitHub's. Worktrees: `_work/head` (32beca21) and `_work/a` (af5e35fb).
- node_modules and `packages/shared/dist`: `cp -c` from `s-w80-fix`. I checked that the package.json and lockfile sha256 values are equal.
- Postgres 15.19, my own throwaway: data in `/private/tmp/g423/pg`, socket in `/private/tmp/g423/sock`, `listen_addresses=''`, TimeZone UTC. Schema built the suite's way: 11 init files plus 59 migrations, 115 tables.
- Fixtures:
  - gate 421's 63 rows (`fx.sql`) and gate 422's 31 (`tsq.sql`), copied unedited;
  - my own 12 genuine-shape rows (`gen.sql`).
- Tools: `_work/g423/`. Gate 422's attack scripts are copied into `_work/g423/c422/` and re-pointed by `sed`, changing only path, socket, port and user. Raw outputs: `_work/out/`.

## BLUF

- **NO GO, on one finding: G423-1, the residual Wednesday left open on purpose (RULING 3).**
  - **What it is.** A forged manifest can still make reverse COMMIT a confirmed-looking blob with a fake transaction into `metadata.blockchain`, beside a stuck `certification_metadata.blockchain`. That is a wrong restore from a forged manifest, the class of G422-1.
  - **Two things are new since Wednesday's ruling:**
    1. **One product reader serves the fake blob.** `GET /api/documents/:id` returns the whole `metadata` as `data`. I ran originate's real `getDocument` over a restored row: it returned `data.blockchain = {status: confirmed, txHash: ffff…}`, which the certification's holder, an admin, a verified recipient or the creating connector can read. Verify and every server-side decision still read the stuck copy and answer not anchored. G4R is true, and I re-derived it.
    2. **The reason the every-copy check was declined does not hold in the code.** No certification row the repair can write carries a `metadata.blockchain` at all:
       - `insertCertificationRow` has written `metadata = '{}'` in all 13 versions of `certificationRepo.ts` since its first commit;
       - the first writer of `metadata.blockchain` on a certification row is `writeCertificationAnchorConfirmedIf` at 4764b2cf, which writes both copies equal.
  - **The fix is cheap and inside the 6 files.** A check form exists that refused no genuine shape I could build (G423-1, Ask).
  - **The rule.** Under the severity rule as written ("any … manifest that makes reverse commit a wrong … restore … is a Blocker even on unusual input"), this is a Blocker. It is far smaller than G422-1: it changes no verify answer, forging it needs the box superuser, and the next apply heals it.
  - **If Wednesday or Kam keep RULING 3** (the residual accepted as declared), every other finding here is Low or Note and the verdict would be **GO WITH NOTES**. A second NO GO in this class goes to Kam: this one is in that class, by the letter of the rule.
- **G422-1 itself is MET.**
  - Gate 422's three forgeries, re-made against the head: each refused WHOLE, rc 3, `checks=["before_blob_not_stuck_class","after_blob_not_the_confirmed_shape"]`, every table unchanged.
  - On af5e35fb each COMMITS. There the real rule reads anchored=true for R_SIM_TRUE and R_TS_PLUS1100, and U_STATUS_CONFIRMED loses its blockchain key.
  - **88 forgeries of my own,** term by term and in combination, with every value given as absent, JSON null, a string, a number, an array, an empty object, a duplicated key and a key in another case: **88 of 88 behave as the checks are written**.
    - A NULL fails every term; Wednesday's RULING 1 condition holds.
    - Of the forgeries that commit, NONE makes any of the three real rule functions (`chainBlobOfRow`→honest, the cm path, `rowHasRealTx`) answer anchored, except through the metadata copy (G423-1).
- **No genuine undo is refused.** I ran 12 genuine shapes of my own, gate 421's and gate 422's fixtures (E1: dry 32, apply 32, reverse 32, every table back to its pre-apply hash), plus drift and repeat; each behaves as at af5e35fb.
- **The reworded text is true:**
  - G422-2, G422-3, G422-4, G422-6, G422-7 and W6 are each true in the header, the body and both fragments;
  - every old overclaim is gone from the six files, except where a cell asserts its absence and one quotation in the body;
  - the three documented commands run literally under zsh, bash 3.2 and /bin/sh;
  - the wrong-directory reverse now gives rc 3, no SUMMARY, nothing changed.
- **G422-5 MET.** Each of gate 422's ten observable survivors was re-made from its own edit list and is killed by the cell the builder names. `no_cr_trim` and `leap_no_400` still survive and are still harmless.
- **The unchanged guarantees hold:**
  - the predicate block is byte-identical (4 copies, sha16 991420f88fdb5a69);
  - no product file is in the PR;
  - gate 422's stream attacks, trunc sweep (825 cuts, 0 changed), injection, argv and count-guard tables all HELD;
  - the F1, F2, F14 and F17 expectation changes only ADD the two new check names.
- **Evidence:**
  - the suite: 196 of 196, plus 20 repeats of 196 of 196 (0 docker calls);
  - arm A: 45 of 196 red, all this round's cells;
  - mutants: 52 run, 42 killed, 10 survived (item 4); 2 of mine show a suite gap (G423-3);
  - run-shell-suites WHOLE: 134 of 134 once my docker stub is accounted for (132 passed, and the 2 suites the stub broke passed when re-run without it; detail in item 6);
  - docs-fragments OK; portability OK with a planted control.

## Gate 422's findings at the new head

| # | status at 32beca21 | evidence |
|---|---|---|
| G422-1 (Blocker) | **MET** for the finding as written. The residual Wednesday left open is G423-1. | **The three forgeries** (`_work/out/f1a.txt`):<br>- each refused whole, rc 3, every table unchanged, both new checks named;<br>- on af5e35fb each COMMITS (1, 21 and 1 rows);<br>- verify via `h423.ts` on af5e35fb: R_SIM_TRUE and R_TS_PLUS1100 anchored=true; at the head: false.<br>**88 own forgeries** (`_work/out/c1b.txt`): all as designed (item 1b). |
| G422-2 (Low) | **MET** | Header lines 2, 4 and 5 and body line 100 say what holds; measured (item 3). |
| G422-3 (Low) | **MET** | `-v ON_ERROR_STOP=1` is on all three lines in the header and the body. The literal reverse from a wrong directory gives **rc=3**, no SUMMARY line, every table unchanged. |
| G422-4 (Low) | **MET** (the sentence) | On gate 422's own Q rows:<br>- a newline reader sees 1 SUMMARY line in the dry, apply and reverse outputs, the real one;<br>- `splitlines()` sees 5 / 15 / 1, and its LAST line is the real one too. |
| G422-5 (Low) | **MET** | 10 of 10 killed by their named cells (item 4). |
| G422-6 (Note) | **MET** | The new "why" matches `mockProvider.ts` 54-80 (returns status confirmed, block, slot), `cardano/index.ts` 253-257 (comment: bare 64-hex), 270-273 (returns only `{ txHash, fee }`) and `anchorSubmission.ts` 855 (writes `submitted`). The PRECONDITION sentence itself is unchanged in force (diff: only the "Why" lines changed). |
| G422-7 (Note) | **MET** | Header, cheat and flow say names only. W6's sentence measured:<br>- a row that gained an external id refuses whole (`live_row_outside_class`);<br>- a content edit or an updated_at touch is drift (rc 3, 19 restored).<br>The same results on both heads (`_work/out/drift.txt`). |

## Item 1c: my judgement on the residual (for Wednesday and Kam)

**What it is.** Check (a) reads BEFORE's EFFECTIVE blob (certification_metadata's copy, else metadata's), so a forged BEFORE can carry any blob in `metadata.blockchain` beside a stuck `certification_metadata.blockchain`, and reverse writes it.
- I built it two ways, each with `before_metadata.blockchain` = a confirmed blob with a fake 64-f transaction on W_BASE: alone, and inside the genuine 20-row manifest. Both: rc 0, COMMITTED.
- After the restore, the real functions (`h423.ts`, originate's own code over tsx) answer:
  - `chainBlobOfRow`→`presentBlockchainHonestly`→`isAnchoredHonestly`: **false**;
  - the cm-only path that verify lines 1083/1291/1388 use: **false**;
  - `rowHasRealTx`: **false**;
  - the metadata copy taken alone: **true**.

  G4R's claim is TRUE.

**The survey: every reader of `metadata.blockchain` in product code at develop 4764b2cf.** A read-only sub-agent did the sweep. I re-read every line cited below myself, and ran the leak.

| reader | precedence | effect of the residual |
|---|---|---|
| verify: `routes/verification.ts` 222-226 `chainBlobOfRow` (selection 322-323, `rowHasRealTx` 229-233, heal 1081/1627, V2 256/431/520) | `certMeta.blockchain \|\| meta.blockchain` | none: the stuck object is truthy |
| verify: `verification.ts` 1083, 1291, 1388; `verificationV2.ts` 168 | certification_metadata only | none |
| certification routes: `certificationRepo.ts` 96 `fromDbRow` (every `certification.blockchain` use in `certifications.ts`, including `blockchainAnchored` at 1398, and `certificationAnchorSync.ts`) | `\|\|`, cm first | none |
| `documentRepo.ts` 198 `fromDbRow` `blockchain` (every `DocumentRecord.blockchain` consumer, `anchorStateSync`) | `\|\|`, cm first | none |
| **`documentRepo.ts` 189-195 `data: {…, ...meta}` → `routes/documents.ts` 1277 `GET /api/documents/:id` returns `data: document.data`** | raw copy of metadata | **LEAK.** `getDocument` falls back to a primary-key lookup (documentRepo 249-256), so a certification's UUID resolves. I ran the real `getDocument` on the restored row (`_work/g423/getdoc.ts`): `data.blockchain` = the fake `{status: confirmed, txHash: ffff…, blockHeight: 4242424}`, while the top-level `blockchain` is the stuck one. Readable by the owner (the holder), an admin, a verified recipient or the creating connector (documents.ts 1224-1240). The issuer UI reads `raw.blockchain`, not `data` (agent's reading). An API client would see "confirmed" with a fake tx. |
| SQL readers: `certificationRepo.ts` 446-460, `documentRepo.ts` 634-1004 | `COALESCE(NULLIF(cm),NULLIF(md))` | none. The documentRepo ones are keyed `WHERE external_id = ${id}` (246, 649, 763, 806, 863, 906, 942, 996), so they never match a certification row. |
| anchoring, api-gateway, billing, auth, security, vc-issuer, m365, governance, mcp-server, packages/shared, GDPR export (`gdprService.ts` 1107 selects named columns) | n/a | no reader of the `documents` metadata blob (agent's sweep; positive control: originate/routes hit) |

**A later job.** I ran the head's dry run on the restored database: the row reads WRITE again, because its effective blob is stuck. Apply then overwrote `metadata.blockchain` with the real blob, equal to the cm copy. So the next apply heals it.

**Can a legacy row have differing copies? From the code: NO, for every row the repair can write.**
- `certificationRepo.ts` 223-275, `insertCertificationRow` (shared by `saveCertification` and `reserveCertificationRow`):
  - it inserts `metadata = ${JSON.stringify({})}` (265);
  - its ON CONFLICT replaces `certification_metadata` and never touches `metadata` (272-275).
- All 13 versions of that file, from 8dc90f693 (2026-02-16, its first commit) to 4764b2cf, carry that `'{}'` insert.
- The first statement writing `metadata.blockchain` on a certification row appears at 4764b2cf (`writeCertificationAnchorConfirmedIf`, 434-461). It writes both copies identical. Positive control: my grep counts 1 at 4764b2cf and 0 in the 12 earlier versions.
- Every `documentRepo` writer is keyed by `external_id` (above). GDPR erasure sets both columns to `{"anonymized":true}`.

So a legacy (pre-KS-2366) certification row has NO `metadata.blockchain`.

The one way current code can make the copies differ is a race, read from the code and not run. A revoke or expiry save (`certifications.ts` 1274→1295, `getCertification` then `saveCertification`, whose ON CONFLICT rewrites the whole certification_metadata) can land around a confirm and put the stale stuck blob back in certification_metadata. That leaves a REAL confirmed blob in metadata.
- For a legacy row, the only confirm is this repair's own apply.
- That race would make the first reverse see drift on that row: left alone, rc 3.
- A second apply's manifest would then carry BEFORE `metadata.blockchain` = the real confirmed blob, equal to that apply's AFTER `metadata.blockchain`.

**My judgement.**
- **Severity.** Under the severity rule as written, the residual is a **Blocker**: a forged manifest makes reverse commit a wrong restore, a fake "confirmed" transaction, into a column one product API serves.
- **Reach.** Its reach is far smaller than G422-1's:
  - it changes no verify answer and no server-side decision;
  - it is visible only to the certification's parties through `GET /api/documents/:id`;
  - it needs the box superuser, who could UPDATE the row directly;
  - the next apply heals it.

  If it were weighed by effect alone, I would rate it Medium.
- **Is the every-copy check the lesser risk after all? Yes.** The risk Wednesday declined it for (refusing a genuine undo of a legacy row whose copies differ) does not exist in the code for any row the repair can write. A naive "copies equal" term would refuse only the race artefact above, and the form below tolerates even that. Closing it costs one term inside the 6 files, plus cells.

## Item 1d: the struck anchor-row check (c)

**Wednesday's striking of (c) was right, and the code confirms her reason.**
- `anchoring/src/index.ts` 1584-1601 is `dbPersistAnchor`'s `INSERT … ON CONFLICT (document_id, network) DO UPDATE SET status, transaction_hash, block_number, …`. Any later anchor POST for the same document id rewrites the anchor row's status and transaction. `anchorOverwriteGuard.ts` 378-385 says these columns are unconditional for any authenticated caller.
- So between apply and reverse a legitimate event can change exactly what (c) would compare, and (c) would refuse a genuine undo.
- (c) also adds nothing against the forgery class: reverse only writes where the live row equals AFTER, and (b) already pins AFTER to the confirmed shape. (c) would test the live anchor table, not the forged BEFORE.

## New findings

### G423-1 (Blocker by the rule; Medium by effect; Wednesday's RULING 3 accepted it as declared): a forged manifest commits a fake confirmed blob into `metadata.blockchain`, and `GET /api/documents/:id` serves it
- **FOUND:** `ks2366-legacy-certification-anchor-repair.sql`:
  - 499-500 (`before_blob` = the effective blob only);
  - 536-544 (check (a) reads `before_blob`);
  - 563-571 (the UPDATE writes `m.before_metadata` whole).

  Plus `services/originate/src/repositories/documentRepo.ts` 189-195 and `routes/documents.ts` 1277 (develop 4764b2cf, unchanged in the PR).
- **TESTED:**
  - `_work/out/c1b.txt` rows `res_md_confirmed_cm_stuck` and `res_md_confirmed_cm_stuck_othertx`: rc 0, COMMITTED, the metadata copy alone reads anchored=true, the three verify paths read false.
  - `_work/out/att/residual_keep.out`: the same forgery among 19 genuine rows, rc 0, 20 reversed.
  - Then `getdoc.ts` printed `GETDOC data.blockchain={"status":"confirmed","txHash":"ffff…","blockHeight":4242424,…}` and `GETDOC blockchain={…"anchoringStatus":"submitted"}`.
  - Control: the same reverse with a genuine manifest restores `metadata` to `{"keep": "m"}` (E1, whole-database hash equal).
  - Arm A: the residual commits there too (it is not new in this round; it is what (a) leaves).
- **Also worth saying:** with (a) and (b), a forged manifest can still turn ANY apply-shaped confirmed certification into a stuck one. That includes a row confirmed by the live KS-2366 path, because `writeCertificationAnchorConfirmedIf` writes both copies equal, so its rows satisfy (b). That row would then read not anchored. Wednesday ruled this the accepted, conservative direction. I note it so the reader knows "apply-shaped" is not limited to rows this script wrote.
- **Ask:** add to `chk`, per valid row, a term such as:

  `COALESCE(NULLIF(before_metadata->'blockchain','null'), before_blob) = before_blob OR before_metadata->'blockchain' = after_metadata->'blockchain'`

  That is: BEFORE's metadata copy is absent, JSON null, equal to the effective blob, or equal to AFTER's metadata copy. Add a cell that fails without it.
  - It refuses the residual (a fake blob differs from the real AFTER).
  - It accepts every genuine shape I built: metadata-only, both copies equal, metadata SQL NULL, cm JSON null beside a metadata blob, and the race artefact above.
  - If the forger copies AFTER's real blob into BEFORE's metadata, the restore leaves the row's REAL confirmed blob there: no fake transaction.

### G423-2 (Low): the PR body's two sentences about the residual are narrower than the code
- Body line 19: "the worst a forged manifest can do is turn an apply-shaped confirmed row back into a stuck one". Body line 20 itself names a worse outcome, and G423-1 shows one reader serving it.
- Body line 23: "it could refuse a genuine undo of a legacy row whose two copies differ". The code shows no such legacy row (item 1c).
- Body line 24 honestly says the readers were not surveyed. The cheat fragment's limit sentence ("verify reads the latter … so it still answers not anchored") is true as far as it goes.
- **Ask:** after G423-1 is ruled, reword to what the survey shows.

### G423-3 (Low): two of my mutants on the new code make reverse refuse a GENUINE undo, and the suite does not notice
- **FOUND:** the suite's fixtures hold no genuine WRITE row whose blob carries `status: null`, nor one whose certification_metadata copy is JSON `null` beside a metadata blob. Gate 421's `W_STATUS_JSONNULL` and `W_CM_BLOB_JSONNULL` are such rows. They are WRITE, and E1 reverses them.
- **TESTED** (`_work/out/mut423.json`, `_work/out/judge423.txt`):

| my mutant (one edit) | builder suite | gate judge: E1 genuine manifest (gate 421 + 422 rows) |
|---|---|---|
| O:before_blob_no_nullif_cm (`COALESCE(e.x->'before_cm'->'blockchain', …)`, no NULLIF) | survived | head: rc 0, 32 reversed → mutant: **rc 3, refused WHOLE** (`before_blob_not_stuck_class`, `after_blob_not_the_confirmed_shape`) |
| O:a_status_arrow (`->'status' IS NULL` instead of `->>`) | survived | head: rc 0 → mutant: **rc 3, refused WHOLE** (`before_blob_not_stuck_class`) |

- **Impact:** none at the head. These are exactly the "no genuine undo refused" guarantee Wednesday weighed (c) and the every-copy term against, and a later edit could break them unseen.
- **Ask:** two genuine WRITE fixtures in those shapes, reversed in R4.

### G423-4 (Note): smaller observations
- **Other survivors of mine are weaker but harmless or equivalent** (judge runs in `judge423.txt`):
  - O:a_createattempts_value commits a BEFORE with `createAttempts: null` (refused at the head);
  - O:a_anchoringstatus_ci commits `"SUBMITTED"`;
  - O:b_status_ci commits an AFTER of `"Confirmed"`.

  None makes any verify path read true. O:a_valid_dropped is equivalent: invalid rows are already refused by `row_field_invalid`.
- **Case-variant and duplicate keys behave consistently.** `Status`, `TxHash` and `CreateAttempts` pass (a), and no reader reads them (JS keys are case-sensitive). A duplicated key resolves last-wins in jsonb and in `JSON.parse` alike, so what is checked is what is written.
- **`status: null` and `txHash: null` in BEFORE pass (a).** This is consistent with the class's own definition (`->>… IS NULL`) and with genuine fixture shapes (gate 421 stores `txHash: null`).
- **The cheat fragment's tail clause is shorter than the others.** It says "nothing but blank lines follows the second pass, up to a \. line" and omits "psql then runs whatever follows". The header, the body and the flow fragment say it.
- **A tail line holding only a TAB fails closed** (COPY "extra data", rc 3, nothing changed). The header's "blank lines" is the sufficient case, not a promise about tabs. Unchanged from gate 422.
- **My own reader slip proves the G422-4 sentence's point.** My first E1 harness took the first `write=` token from the whole dry output and got 9, from a stored fake SUMMARY inside a quoted field. Reading the last `^KS2366_REPAIR_SUMMARY` line gave 32.
- **Hostile-key injection forgery.** Gate 422's hostile transform now gets REFUSED, because it adds keys to the JSON-null cm blob of W_CM_BLOB_JSONNULL, which changes that row's effective blob. A variant that leaves that row alone (`forge_h.py`) commits, restores the hostile keys byte for byte, and creates 0 canaries.

## Item 1(b): the two new checks, term by term (`_work/g423/cases_1b.py`, `runcase.py`; output `_work/out/c1b.txt`)
- **Setup.** Each case runs on a fresh copy of an applied database. The genuine apply output is edited (box.db set to the copy's name), then sent as the documented stream with `-v ON_ERROR_STOP=1`. I hashed every public table before and after.
- **Committed cases.** For each committed case, the real rule functions ran over the live row.
- **(a), BEFORE's effective blob:**
  - **Refused (rc 3, `["before_blob_not_stuck_class"]` alone, unchanged):**
    - `anchoringStatus`: absent, null, string, number, array, `{}`, "confirmed", "SUBMITTED", "submitted␠", the key in another case, and a duplicate ending in "confirmed";
    - `status` and `txHash`: "confirmed", 64×f, "", 1, [], {}, false;
    - `createAttempts`: [], null, 0, "x", {}.
  - **Accepted (rc 0, the verify paths false):** status null; txHash null; the `Status`/`TxHash`/`CreateAttempts` keys; a duplicate ending in "submitted"; `anchored: true` with height, network and anchoredAt but no txHash; `Status`/`TxHash`/`transactionHash`/`tx_hash` together.
- **The whole blob:**
  - the cm blob as a string, number, array, `{}`, false or true; absent in both copies; cm null with metadata absent; cm "" with a metadata stuck blob: all refused (both checks);
  - cm null or absent with a metadata stuck blob: accepted, verify false (consistent with JS `||`).
- **(b), with the forged AFTER first written to the live row:**
  - **Refused (`["after_blob_not_the_confirmed_shape"]` alone):**
    - the copies differ (metadata absent, another tx, JSON null);
    - status absent, null, "submitted", "Confirmed", 1, [], {}, or under the key `Status`;
    - txHash 63 hex, 65 hex, a `g`, null, 1, [], {}, 64 hex + "\n", a leading space, a "0x" prefix, or absent;
    - anchorId another value, absent, or absent on both sides;
    - both AFTER copies absent, null, a string, a number, [] or {};
    - a duplicate `status` resolving to "submitted".
  - **Accepted:** mixed-case and upper-case hex (as the apply's own row check), and anchorId 5 against "5" (text compare). Verify false on each.
- **RULING 1's condition holds:** a NULL (absent, JSON null, or non-object) fails every term of both checks. No object term is needed.

## Item 2: no genuine undo refused
- **My 12 genuine shapes** (`gen.sql`, each a clone of W_BASE: blob in cm only, metadata only, both equal, both equal with threadToken, metadata SQL NULL, metadata-only with cm JSON null, anchor tx upper case, anchor tx mixed case, extra keys inside the blob, threadToken present, status JSON null, txHash key absent):
  - all WRITE (dry write 32 with gate 421's 20);
  - apply 32;
  - reverse COMMITTED 32;
  - **every table back to its pre-apply hash**;
  - repeat: ALREADY_REVERSED, rc 0.
- **E1 (gate 421's + gate 422's rows):** dry write 32, apply 32, reverse 32, back to pre-apply: YES. The builder's E1 claim is confirmed.
- **Drift and repeat** (`drift.txt`), identical lines on 32beca21 and af5e35fb:
  - an updated_at touch: COMMITTED_WITH_DRIFT 19/1, rc 3, W_BASE left confirmed;
  - a repeat after drift: already 19, drift 1, rc 3;
  - a content edit: drift;
  - a row that became lineage: refused whole, `live_row_outside_class`.

## Item 3: the wording, the literal commands and the tail
- **Literal commands** (`literal.txt`). The PR body text equals the header text for all three. I ran them under zsh, bash 3.2.57 and /bin/sh from Blockchain/Dev, with umask 022 and only the docker substitution:
  - dry: rc 0, write 20;
  - apply: COMMITTED 20;
  - second apply: refused by noclobber;
  - reverse: 20, whole database back to pre-apply;
  - all files 0600.
- **From a wrong directory:**
  - dry: rc 1 (the redirect);
  - reverse: **rc=3**, output `invalid command \.`, 0 SUMMARY lines, database unchanged.
- **The OES_dry/OES_apply equivalence claim** (`oes.py`). With and without the flag, from the right and the wrong directory: identical rc and SUMMARY. The script's first executable line is `\set ON_ERROR_STOP on` (line 125). Equivalent, and killed only by HDR-OES: claim TRUE.
- **Tails** (`tail.txt`, c422 `stream_attacks*.txt`):

| tail after pass 2 | result |
|---|---|
| spaces and blank lines | commit, rc 0 |
| a comment, `COMMIT;`, `\q` | REFUSED, rc 3, nothing changed |
| `\.` + UPDATE | COMMITTED, then the UPDATE ran, rc 0 |
| `\.` + `\!` | canary created, rc 0 |
| `\.` + a third pass | COMMITTED, then rc 3 "function … already exists" |

  Every line of the header's six-line explanation and of the body is true as worded.
- **The G422-4 sentence** is true (table above). The `^KS2366_REPAIR_SUMMARY` reader sees 1 line in each output.
- **Overclaims** (`overclaims.py`): "names this box", "nothing follows", "input followed pass 2", "stores a bare 64-hex", "the mock writes block", "exactly like a real one", "a row changed since is drift" and "mock provider's exact shape" each count 0 in the head script, fixtures, cells.ts and both fragments. Their only hits in the six files are negative assertions in cells HDR-TAIL, HDR-WHY and HDR-BOX (test.sh 120-123). Each counted 1 or more on af5e35fb.

## Item 4: mutants (`_work/g423/mut423.py`; `_work/out/mut423.json`; probe first; real file sha asserted after each)
- **Gate 422's ten**, re-made from its own `MINE` list (text-identical to the builder's `X:` entries), each killed with its named cell among the red:
  - tail_ignores_comments → L4:s_h;
  - diff_md_subset → F18;
  - diff_cm_subset → F19;
  - class_ctype_key → F20;
  - end_any_order → F21;
  - box_db_ci → F22;
  - ts_frac_unbounded → R1:N_TS_7FRAC + R1:N_TS_FRAC10;
  - leap_no_100 → R1:N_TS_FEB29_1900 + 2100 (the dry run aborts);
  - network_no_space_escape → Q4;
  - reverse_of_unquoted_user → Q5.
- **The two that need nothing:** no_cr_trim and leap_no_400 survive. They are still harmless: stricter, and no realistic date.
- **The builder's, 25 sampled** (all 14 new, plus 11 of the 85): all as claimed.
  - A_* by RA:*, B_* by RB:*, B_tx_lower_only by R4, OES_reverse by L6 + HDR-OES, OES_dry and OES_apply by HDR-OES only;
  - C1:refuse_both, diff_md, class_live_ctype, box_db, stream_end, reverse_cas_guard, G:reverse_cas_no_updated_at, apply_count_guard and p_row_tx64 killed by their named cells;
  - the declared pair (refuse_flag_where, refuse_rollback) survives, as declared.
- **Mine, 15** (one edit each on this round's new code):
  - **9 killed:** before_blob_md_first (R5b, G4R), before_blob_cm_only (R4), a_txhash_arrow (R4), a_null_passes (F1), b_null_passes (F1), b_tx_unanchored (RB:tx64), b_anchorid_vs_after_md (RN:before_*), b_copies_md_absent_ok (RN:after_md_absent), oes_reverse_off (HDR-OES, L6).
  - **6 survived:**
    - two observable, each making reverse refuse a GENUINE undo: before_blob_no_nullif_cm and a_status_arrow (G423-3);
    - three weaker but harmless: a_createattempts_value, a_anchoringstatus_ci, b_status_ci (G423-4);
    - one equivalent: a_valid_dropped.
- **Totals: 52 run, 42 killed, 10 survived.** The 10 are the builder's declared pair, no_cr_trim, leap_no_400, and my 6.

## Item 5: unchanged guarantees
- **The predicate block:** both copies at af5e35fb (155-251, 298-394) and both at the head (171-267, 314-410) are byte-identical (sha16 991420f88fdb5a69, 7508 bytes each).
- **The script diff:** hunks only in the header (44-119) and the reverse section (499-500, 536-552).
- **The script's bytes:** 0 tabs, 0 non-ASCII. No product file in the PR.
- **Gate 422's families, re-run from copies of its scripts** (`_work/out/c422_*.txt`):

| family | result |
|---|---|
| stream attacks (35) | **HELD**. The same rc and unchanged-database results as gate 422. The changes: `pass2 = previous script` now commits a genuine manifest (the previous script is af5e35fb, which reads files), and empty stdin is rc 0 with nothing changed. |
| trunc sweep | **HELD**: 825 cuts, 0 changed, 0 rc 0; control: the full stream changed it |
| injection | **HELD** with `forge_h.py` (G423-4): 0 canaries, restored equal; the RAW control ran `\!` and the UPDATE; hostile db and user names round-trip, hash back |
| argv | **HELD**: no marker, key, uuid, base64 or applied_at on argv or env during the lock wait; control `-v manifest=G422PSQLCTL` seen |
| count guard and dry (`unchanged.sh`) | **HELD**: 19/21/0 ROLLED_BACK; `20 `, x, 1e1, -20, 19 and 20 digits, unset and a mode injection refused; every table unchanged; apply writes exactly the WRITE set, only `documents`; R6 20/20, R7 20/20; re-run 0; `0020` accepted as 20 (as before) |

- **The F1, F2, F14 and F17 changes** (test.sh diff 124-140): each old list is kept in order, with `before_blob_not_stuck_class` and `after_blob_not_the_confirmed_shape` inserted before `live_row_outside_class`. Only the new names are added.

## Item 6: evidence
- **Suite at the head** (stub docker first on PATH): 196 of 196, rc 0, 39 s.
- **20 repeats under /bin/bash 3.2:** 20 of 20 rc 0, 196 of 196 each, load1 10.1 to 22.6 recorded beside each (`repeat20.txt`). 0 docker calls; the stub's positive control recorded `docker ps`, rc 97.
- **Arm A** (the head's three test files in my af5e35fb worktree, no seam): **45 of 196 red, 151 green**, the same set the builder lists.
  - Behavioural: G1, G2, G3 and their 2 verify cells; RA ×5; RB ×5; RN ×20; L6.
  - Textual: HDR-OES, HDR-TAIL, HDR-READ, HDR-WHY, HDR-BOX, and F1, F2, F14 and F17 (on A they still refuse; only the exact check list differs).
  - Green on A, as they should be: G4R (the residual is the same on both), F18-F23, L4:s_h, L7, Q4-Q6, the nine R1 rows. None that should be red is green.
- **run-shell-suites.sh WHOLE** (12:18 to 13:29Z, stub docker first on PATH): `shell suites: 132 passed, 1 failed, 1 skipped (of 134)`.
  - Both non-passes are my stub's doing. `production_refuses_published_template_values` got rc 97 from `docker compose … config` (the stub logged 4 calls, all `docker compose config`/`version`, a local file render with no daemon and no box). `restore_local_secrets` SKIPped because `docker compose version` failed.
  - Re-run without the stub: 42 passed, 0 failed, and 421 passed, 0 failed, rc 0 each. So 134 of 134, the builder's claim.
  - This suite inside it: 196 of 196. The ks2366 suite itself made 0 docker calls in all 22 stubbed runs.
- **docs-fragments:** `OK` (flow 117 legacy + 323 new, cheat 112 + 323; the same 2 ADVISORY lines).
- **Portability on a copy outside `__tests__`:** OK rc 0; a planted `readarray` gives rc 1; the real `__tests__` gives rc 2, "vacuous".

## NOT TESTED
- Any box: Kintsugi, demo, production. The box container's own `sh` and psql, `docker exec` itself, and a real ssh hop.
- The originate service over HTTP. `GET /api/documents/:id` was exercised through its real repository function (`getDocument`), not the route with its auth.
- Platform S's repository and the issuer and holder frontends. The frontend reading is the sub-agent's, not re-read by me.
- The revoke/expiry race of item 1c: read from the code, not run.
- The builder's other 93 mutants.
- The four platform suites; originate jest, tsc and shared vitest (no product file in the PR).
- GNU coreutils base64 (not installed).

## Process disclosures
- **Files.** I wrote only inside this gate folder and under `/private/tmp/g423`. The builder's trees and REC, and gate 421's and gate 422's folders, were read only. My `_work/a` worktree holds the head's three test files in place of af5e35fb's (originals moved to `_work/out/armA_orig/`).
- **Survey sub-agent.** One read-only sub-agent did the metadata-reader sweep. I verified every line its rows cite before using them.
- **Nothing outward.** Nothing pushed, commented, written to Linear or GitHub, merged or deployed. No box, ssh or docker contact. gh was read-only as kksecura, and its token was read inside python.
- **Shell rules.** No `cd`, no `rm` (canaries moved to `/private/tmp/g423/moved/`), no word starting with `=`, every time from `date`.
- **Slips.**
  - The first injection run failed on a missing output folder (kept as `c422_inject_run1_missingdir.txt`) and was re-run.
  - One E1 harness took the wrong `write=` token (G423-4) and was re-run.
  - One tail case had a printf format starting with `--` and was re-run with `%b`.
- **Postgres.** my cluster (`/private/tmp/g423/pg`, socket only) was stopped by `pg_ctl stop`, rc 0, at 13:35:25Z; afterwards 0 processes reference `/private/tmp/g423`. The data directory is kept. I selected by data directory; no other postgres was touched.
