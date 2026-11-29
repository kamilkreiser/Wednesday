PR 2296: GO WITH NOTES (at head aefb51f85e5ed7aceb1c162d2273dcba01939ea6; delta, tier 1)

# QA GATE 424, delta, tier 1: PR 2296 third and last fix round (KS-2366 legacy certification anchor repair)

Gate: claude-opus-5-5, findings only. Started 2026-11-29T07:12:53Z, finished 2026-11-29T08:20Z (times from `date -u`).

**PR state**
- Start (07:12:59Z, gh as kksecura, raw JSON through urllib): OPEN, head aefb51f85e5ed7aceb1c162d2273dcba01939ea6, base develop 4764b2cfbc28768ef9c7b684e2af2e0f2f1438e5, 6 files, +1891 -0, 4 commits, body 30925 bytes, sha16 610a1b7083839a10, 238 lines.
- End (08:16:11Z): the same on every figure. The PR was not merged and its body was not edited after 07:09:59Z.
- The head has one parent, 32beca2156fc. Its tree is 1656360868b4, which equals the builder's figure. The commit touches 5 files, +123 -28; cells.ts is unchanged.
- `git diff --name-only 4764b2cf aefb51f8` lists exactly the six files. Under services, packages and migrations: 0 files.

**My setup**
- My clone: `_work/repo`, a `--no-local` clone of the builder's s-w81-base. Worktrees: `_work/head` (aefb51f8) and `_work/a` (32beca21 with the head's three test files copied in; the originals were moved to /private/tmp/g424/armA_orig).
- node_modules: `cp -c` from s-w81-fix. The package.json and lockfile blobs are equal at both heads and in the donor.
- Postgres 15.19, my own throwaway: socket /private/tmp/g424/sock, data /private/tmp/g424/pg, `listen_addresses=''`, TimeZone UTC. Schema: 11 init files plus 59 migrations, 115 tables, the same as gate 423.
- Fixtures: gate 421's fx.sql, gate 422's tsq.sql and gate 423's gen.sql, copied unedited (fx.sql sha16 9323d5eec4c26790 in both places).
- Every run output went to /private/tmp/g424/out first and was copied into this folder only at the end.
- No Docker was used at all. For every suite run, `docker` was either absent from PATH or a recording stub that never runs Docker.

## BLUF

- **GO WITH NOTES.** The finding gate 423 blocked on, G423-1, is closed.
  - Every forgery of the metadata copy I could build is refused WHOLE: rc 3, `checks=["before_metadata_blob_unexplained"]`, whole-database hash equal.
  - The same forgeries COMMIT at 32beca2156fc, so the tests can fail.
  - No genuine undo I built is refused.
- **Nothing I found is a Blocker under the severity rule.** All four findings below are Low or Note.
- **What a forged manifest can still write into `metadata.blockchain`:** exactly three things.
  1. Nothing: absent or JSON null.
  2. The row's effective BEFORE blob. Check (a) holds that blob to the stuck class: anchoringStatus submitted, no status, no txHash, no createAttempts.
  3. The blob the live row already holds in that copy (the second branch).

  It can never write a confirmed-shaped blob, a non-null status or a non-null txHash there.
- **The one thing that still reaches a reader is older than this round, and was already accepted.** A forger can decorate the stuck blob with keys such as `anchored`, `transactionHash`, `Status` or `anchoredAt`. That blob may now sit in the metadata copy too, if it is also the effective blob (G424-3). Gate 423 measured the same thing in certification_metadata and did not block on it.
- **The four findings:**
  - **G424-1 (Low, in the delta, wording).** "can no longer commit a blob of its own into the metadata copy" overstates the check. Corrected text is given in the finding.
  - **G424-2 (Low, in the delta, suite).** The suite does not pin the check's equality. Two mutants of mine survive. One of them would let a metadata copy carrying `status: "confirmed"` beside the stuck blob commit, and no cell would notice.
  - **G424-3 (Note, older):** the decorated stuck blob above.
  - **G424-4 (Note):** small items.
- **Is the equal-to-AFTER branch needed? Yes.** At develop 4764b2cf a revoke save racing an apply leaves the real confirmed blob in metadata beside a stuck certification_metadata blob. The row stays in the class, so a second apply writes it again, and only that branch lets the genuine undo of that second apply through. The suite's existing cell R5b already reaches that state.
- **The builder's figures hold where I re-derived them:**

  | claim | my result |
  |---|---|
  | suite | 212 of 212, plus 20 repeats |
  | arm A | exactly 14 red, the 14 named |
  | E1 | 32/32/32 on both arms, every table back |
  | the four survivors | unchanged |
  | the declared pair | still equivalent |
  | the five W81 mutants and gate 423's two | killed by the cells named |
  | the three timing-only kills | killed by R10, R10b and R10c |
  | gate 421/422/423 families | HELD |
  | predicate block | byte-identical |
  | literal commands | unchanged in force |

- **"134 of 134" is a figure about the PR plus a working docker CLI, not about the PR alone.** With no Docker binary my run reads 132 passed, 1 failed, 1 skipped. The two non-passes are suites outside this PR that need `docker compose` to render compose files. The ks2366 suite is 212 of 212 inside both of my runs.

## Gate 423's findings at the new head

| # | status at aefb51f8 | evidence |
|---|---|---|
| G423-1 (Blocker) | **MET** | **The residual is refused whole** (`c424_head.txt`). Gate 423's forgery (a confirmed blob, tx f×64), alone and among the 19 other genuine rows; another fake tx (e×64) alone; and the REAL tx with another blockHeight: each rc 3, `["before_metadata_blob_unexplained"]`, db UNCHANGED.<br>**Controls:** the genuine manifest commits. On 32beca2156fc each of those forgeries COMMITS, rc 0 (`c424_A.txt`).<br>**Item 1b/1c:** 52 cases of my own, plus 4 more for the mutants (below). |
| G423-2 (Low) | **MET**, with G424-1 | Both named sentences are gone from the body (only quoted in the G423-2 bullet). Every old overclaim counts 0 in the six files, except the negative grep in HDR-MDCOPY. One new sentence overclaims (G424-1). Detail in item 4. |
| G423-3 (Low) | **MET** | W_STATUS_JSONNULL and W_CM_BLOB_JSONNULL are in the fixtures and read WRITE. Gate 423's two mutants were re-made from its own `mut_own.py` (text-identical to the builder's entries). Both are KILLED, with R4, R4:W_STATUS_JSONNULL and R4:W_CM_BLOB_JSONNULL among the red cells.<br>On E1 each mutant refuses the genuine 32-row manifest whole: `O:before_blob_no_nullif_cm` names all three row checks, `O:a_status_arrow` names (a) alone. This matches the builder's figures. |

## Item 1: the new check, attacked (`tools/cases_424.py` on gate 423's `runcase.py`/`forge2.py`, re-pointed; outputs `out/c424_*.txt`)

Each case runs on a fresh copy of gate 421's fixtures after a genuine apply. One manifest row (W_BASE: blob in certification_metadata only, metadata `{"keep":"m"}`) is forged, and the documented two-pass stream is sent with `-v ON_ERROR_STOP=1`. I hashed every public table before and after. Where the db changed, the REAL verify functions ran over the live row.

**(a) The residual.** Refused whole at the head and committed at 32beca2156fc (table above).

**(b) The check, case by case.** BEFORE `metadata.blockchain` beside the genuine stuck certification_metadata copy:
- **Refused, rc 3, the new check alone, db unchanged:**
  - a string, a number, an array, an array holding the stuck blob, true, false, `{}`;
  - the string `"null"`, a JSON string holding the blob's text;
  - the blob plus one key, minus one key, or with one value changed;
  - a duplicated `txHash` resolving to a fake one (here (a) also fires);
  - a second `blockchain` key resolving to a fake blob;
  - two different non-null blobs (a stuck blob with an extra key in metadata beside the genuine one).
- **Accepted, rc 0, restored; the three verify paths answer false:**
  - absent; JSON null;
  - equal to the blob, keys in reverse order;
  - equal to AFTER's copy;
  - a duplicated key resolving to the genuine value (jsonb is last-wins, so what is checked is what is written: the restored copy has `txHash: null`);
  - numbers spelled differently (G424-4).
- **Keys under other names.** `Blockchain` and ` blockchain` are refused by `metadata_differs_outside_blockchain`, because everything outside the key `blockchain` is pinned to AFTER, and so to the live row. The same key put in the live row as well commits, and is left as the live row holds it.
- **`metadata` itself.** A string, an array or a number: `row_field_invalid`. JSON null where the row's metadata is `{"keep":"m"}`: `metadata_differs_outside_blockchain`. An original NULL against `{}` is gate 422's known, older acceptance.
- **Two different non-null blobs are refused by design.** The builder's sentence that no repairable row has that shape is gate 423's survey finding. I re-read it and did not re-do it. I checked one fact of it: all 13 versions of `certificationRepo.ts` up to 4764b2cf carry the `metadata = '{}'` insert.

**(c) The second branch.** BEFORE and AFTER can be chosen together, but the second branch gives a forger no new write:
- `metadata_differs_outside_blockchain` pins BEFORE's metadata outside `blockchain` to AFTER's. With the second branch true, BEFORE's metadata therefore equals AFTER's by value. The UPDATE writes only where the live row equals AFTER. So the metadata the reverse writes equals what the live row holds, by value.
- **A forged AFTER that the live row does not hold** (`c_after_forged_not_live_md_eq_after`): that row is drift and is left untouched; the other 19 are restored; rc 3.
- **A forged AFTER first written to the live row** (`c_after_forged_IS_live_*`): the metadata copy stays as the live row has it.
- **The race end state as AFTER** (metadata confirmed, certification_metadata stuck): refused by (b), because the two AFTER copies must be equal.
- **The second branch with a forged stuck certification_metadata copy:** it commits. The end state is the race-artefact shape: the REAL confirmed blob in metadata (txHash 6e52…, equal to the anchor row's), and a stuck certification_metadata copy. Verify answers not anchored. originate's real `getDocument` serves `data.blockchain` = the real blob. This is the conservative direction Wednesday accepted, and it is what gate 423's Ask said the branch allows.
- **The race state itself** is checked by the builder's RACE:setup and RACE:reverse, and by R5b: K01's stuck blob is put back while metadata keeps the confirmed one, then apply3 runs and the reverse follows. The mutants `W81:after_branch_dropped` and my `G424:after_branch_reads_before_cm` each turn RACE:reverse AND R5b red. The builder's claim is TRUE.

**(d) NULL.** The expression is NULL only when the effective blob is NULL:
- the first branch is a COALESCE that is non-null whenever the blob is;
- check (a) refuses every such manifest, with the same `m.valid` filter.

I ran `W81:null_passes` on four NULL-blob manifests of my own: absent in both copies; null in both; null in certification_metadata with metadata absent, alone; metadata SQL NULL with certification_metadata absent. Each is still rc 3, refused by (a) and (b), db unchanged. The builder's claim "can never make a manifest commit" is TRUE.

## My judgement on the second branch (items 1c and 2), for Wednesday and Kam

The equal-to-AFTER branch is safe, and it is needed.

**Safe.** It can only accept a BEFORE whose metadata already equals what the live row holds, so the reverse never writes a metadata blob the row does not already hold through it. Its worst use is the conservative one Wednesday accepted: turning a confirmed record back to stuck in certification_metadata while leaving its real confirmed blob in metadata.

**Needed.** It is needed by a genuine path in current code:
- `routes/certifications.ts` 1274-1295: revoke does `getCertification`, then `saveCertification`;
- `certificationRepo.ts` 265 and 272-276: `insertCertificationRow`'s `ON CONFLICT` rewrites `certification_metadata` and `status` and never touches `metadata`.

A revoke that read the row before an apply and saves after it leaves the real confirmed blob in metadata beside the stale stuck blob. The repair's class has no status filter, so the row stays in the class and a second apply writes it again. That apply's genuine undo has BEFORE's metadata copy equal to AFTER's and different from the stuck effective blob, so the second branch is the only branch that admits it. The suite's pre-existing drift scenario (R5 then R5b) builds the same state.

So the branch is not an unneeded acceptance. (This race is read from the code and forced in SQL by the builder's RACE cell. Neither of us ran it through the product.)

## New findings

### G424-1 (Low; IN THE DELTA): "a blob of its own" overclaims what the check refuses
- **Found.** Four places:
  - the PR body BLUF (line 5): "so a forged manifest can no longer commit a blob of its own into the metadata copy";
  - the cheat fragment's limit sentence: "A forged manifest can no longer put a blob of its own in a record's metadata copy";
  - the flow fragment's two sentences: "a blob of its own in the metadata copy is refused".
- **Why it is not true.** The check accepts a metadata copy equal to the effective blob, and the forger also writes the effective blob. So a stuck-class blob of the forger's own making still commits into metadata. Two cases:
  - certification_metadata holds the same blob (`c_both_copies_forged_stuck_extra`: `anchored: true`, `transactionHash: f×64`, `Status: confirmed`, `blockHeight`, `network` added to both copies; rc 0, COMMITTED);
  - certification_metadata's copy is JSON null, as in W_CM_BLOB_JSONNULL (`w2_md_stuck_extra_keys`: rc 0, COMMITTED).
- **Tested.** In both cases the real `chainBlobOfRow`, cm and `rowHasRealTx` paths answer false. Control: the residual itself is refused.
- **What the sentence can truthfully say:** "a forged manifest can no longer put into the metadata copy a blob that is neither BEFORE's effective blob (which check (a) holds to the stuck class) nor the copy the live row already holds".
- **Why it does not block:** it is wording. The behaviour it describes is the accepted stuck direction (G424-3), and no verify answer changes.

### G424-2 (Low; IN THE DELTA, suite only): the check's equality is not pinned against a superset or subset of the blob
- **Found.** Two of my 16 mutants on the new code survive the whole suite (`out/mut_targeted.json`):
  - `G424:eq_to_contains`: the first branch's `= m.before_blob` becomes `@> m.before_blob`;
  - `G424:eq_to_contained_by`: it becomes `<@`.
- **Tested, with the mutant copies through my case runner** (`out/c424_G424_eq_to_contains.txt`, `out/c424_G424_eq_to_contained_by.txt`):
  - with `@>`, three forgeries commit, rc 0: the stuck blob plus `"status": "confirmed"`, the stuck blob plus `Status`/`network`, and the blob plus a key;
  - with `<@`, two commit: the blob minus a key, and `{}`.
  - Every one of them is refused at the head (control).
- **The gap.** RM:object (`{"x": 1}`) is the suite's only object refusal, and it is disjoint from the blob.
- **Ask, for a later round:** an RM cell whose copy is the BEFORE blob plus `"status": "confirmed"`, and one whose copy is the blob minus a key.
- **Why it does not block:** the code at the head is right on every one of these. Only a later edit could weaken it unseen.

### G424-3 (Note; OLDER than the delta: check (a) of round 2): a forged stuck-class blob may carry decorative keys
- **What it is.** Check (a) reads `anchoringStatus`, `status`, `txHash` and `createAttempts` only. So a forged BEFORE blob may also carry `anchored: true`, `transactionHash`, `Status`, `anchoredAt`, `blockHeight` or `network`, and the reverse writes it. The new check allows that same blob in the metadata copy as well.
- **Tested.** After `c_md_eq_after_cm_forged_stuck_extra`, originate's real `getDocument` serves the top-level `blockchain` = `{"Status":"confirmed","txHash":null,"anchored":true,"transactionHash":"ffff…",…}`.
- **Readers, at develop 4764b2cf.** I found none that changes an answer:
  - `git grep` finds no product or frontend reader of `blockchain.transactionHash`, `.Status` or `.tx_hash`;
  - the one reader of `blockchain.anchored`, the issuer UI's `DocumentDetail.tsx` 188, reads a route field that is already true for ANY stored blob (`routes/documents.ts` 1281-1291: `anchored: !!document.blockchain && status !== 'anchor_failed'`, then the blob spread over it). A genuine stuck certification already shows as anchored there.
- **Status.** Gate 423 measured this in certification_metadata (its `a_combo_*` cases) and did not block. It is the "turn a confirmed row back into a stuck one" direction Wednesday ruled accepted.
- **By the letter of the severity rule** a forged manifest does restore a blob the row never held, so I name it plainly for Wednesday. I rate it a Note: no verify answer or server decision changes, it needs the box superuser, it is not new in this round, and the next apply heals it.

### G424-4 (Note): smaller observations
- **Numbers by value.** jsonb `=` compares numbers by value, and the reverse writes the manifest's own spelling: a forged `424242.0` was restored as `424242.0`, where the live row had `424242`. JavaScript, and every reader I found, parses both to the same number. The builder's "intended" holds: no equality lets in a blob that verify or any reader treats differently. Key order and duplicate keys are normalised by jsonb before both the check and the write.
- **The 13-versions sentence.** The body says "all 13 versions of `certificationRepo.ts`, from `insertCertificationRow`'s first commit". The function exists in only the newest 5 of the 13 versions, but all 13 carry the `metadata = '{}'` insert (my count: 1 per version). The fact stands; the phrase is loose.
- **The builder's body groups.** Old line 19's last sentence is listed as "false after the fix". It was the sentence that was false before the fix, and after it is superseded. Nothing that should have stayed was removed (item 4).
- **Equivalent survivors of mine:**
  - `G424:after_branch_vs_after_cm`: (b) pins AFTER's two copies equal;
  - `G424:valid_filter_dropped`: an invalid row is already refused by `row_field_invalid`, and no cell's exact list changes.

## Item 2: no genuine undo refused (`out/e1_head.txt`)
- **Gate 421 + gate 422 (E1):** dry write 32, apply 32, reverse COMMITTED 32, every public table back to its pre-apply hash; the repeat is ALREADY_REVERSED, rc 0.
- **Gate 421 + gate 423's 12 genuine shapes (gen.sql):** 32/32/32, back. Gate 421 alone: 20/20/20, back.
- **The builder's own E1 claim is confirmed** on both arms.
- **The race:** see item 1c and the judgement above.

## Item 3: the two fixtures
The fixture rows are the gate 421 shapes, adapted to the suite's helpers (`fixtures.sql` +11 lines). Each gate 423 mutant is killed with its named cells red: R4, R4:W_STATUS_JSONNULL and R4:W_CM_BLOB_JSONNULL, plus D2 and the other genuine-reverse cells, because the whole manifest is refused.

## Item 4: the reworded sentences and the body
- **The body at the previous head.** I used gate 423's own raw-JSON read of the PR (`gate423…/_work/out/pr2296.json`, head 32beca2156fc): 21067 bytes, sha16 12ec308ed0b70269, 207 lines. It is byte-equal to the builder's `evidence/pr2296_body_boot.md`. I diffed it against the live body myself (`out/body_diff.txt`, 142 lines).
- **Lines removed:**
  - Group "false after the fix": lines 20, 22, 23, 24, 184 and 204 are correctly grouped; each described the residual as open or unsurveyed. Line 19's sentence is fine to remove (G424-4). Line 144 (round 2's "G4R is green on both heads") is false at the new head.
  - Group "superseded": lines 5, 116-120, 124-125, 138-143, 145-151, 165, 173 and 183 are each round 2's figure, replaced by this round's.
  - Lines 190-192 (the hook verdict) are byte-identical in the new body, not removed.
  - Group "folded": lines 126-137 are kept in substance. Round 2's 63 cells are listed, and its F1/F2/F14/F17 change is restated.
- **Nothing removed should have stayed.**
- **Lines added: each is true** except G424-1. I checked each against my own runs:
  - the term's text and lines 553-559;
  - the accepted and refused lists, and which branch admits which (my cases);
  - NULL fails;
  - the 16 new cells and the 5 changed lists (my arm A: F1, F2, G3, RN:before_absent and RN:before_null red on A by the missing name);
  - F14 and F17 unchanged;
  - "14 of 212 red" (my arm A: exactly these 14);
  - E1 (mine);
  - gate 423's two mutants and the W81 five (mine);
  - the three timing-only kills (mine: R10, R10b and R10c alone);
  - the survey sentences (gate 423's own, quoted correctly, with line 145 the right line);
  - the hook verdict, verbatim from the builder's `push/real/push.out`.
- **The script header, both fragments and the suite's comments.** The old overclaims count 0 in all six files ("Only the copy verify reads" appears only in HDR-MDCOPY's negative grep). The header's new sentence (73-74) is exact. The fragments' accept-list sentences are exact; their "blob of its own" sentences are G424-1.
- **The PRECONDITION and the commands are unchanged in force.**
  - The script diff in the header is lines 73-74 only.
  - The three documented lines are byte-identical between the two heads, in the header and in the body.
  - Run literally under zsh, bash 3.2 and /bin/sh with only the gate-421 substitution (`out/literal.txt`):
    - dry write 20;
    - apply COMMITTED 20;
    - a second apply is refused by noclobber;
    - reverse 20, the whole db back to pre-apply;
    - files 0600;
    - from a wrong directory: dry rc 1, reverse rc 3 with 0 SUMMARY lines and the db unchanged.

  This is identical to gate 423.

## Item 5: mutants (`tools/mut424.py`, `tools/mutdefs.py`; `out/mut_targeted.json`; each probed first, the real file's sha asserted after each; load1 2.9 to 4.9)
- **33 run: 25 KILLED, 8 SURVIVED.**
- **The builder's four survivors**, re-made from its own list (lines 14-158 of its `mutants_w81.py`, verbatim):
  - C1:refuse_flag_where and C1:refuse_rollback: SURVIVED. C1:refuse_both is KILLED (F1 to F23).
  - X:no_cr_trim and X:leap_no_400: SURVIVED, unchanged and harmless as before.
- **The declared pair, with the third check.** I ran each mutant through my own forgeries that only the new check refuses (the residual alone and among the 19, the string copy, two blobs). Each mutant still gives rc 3, db unchanged, and so do the four NULL-blob cases. Each defence still suffices alone: equivalent, TRUE.
- **The builder's other ones I re-ran, all KILLED by the cells it names:**
  - the five W81 mutants and gate 423's two (above);
  - C1:pass1_if and X:refused_needs_two;
  - the three timing-only kills: apply_unchanged_guard by R10 alone, G5:apply_external_id_term by R10b alone, G5:apply_tenant_term by R10c alone, at load1 3.2 to 3.4. Each was killed at the first run, so no quiet-machine re-run was needed: CONFIRMED.
- **Mine, 16:**
  - **12 killed:**
    - first_branch_dropped: R4, R4:W_*, D2;
    - or_to_and: R4;
    - coalesce_default_empty_obj: R4;
    - nullif_literal_obj: RM:accept_jsonnull;
    - after_branch_is_not_distinct: F1, F2 and G3, by the lists;
    - name_typo: the lists;
    - term_after_live: F1 and F2 (order);
    - first_branch_reads_cm: G4R, RES and RM;
    - abstain_on_null_blob: the five lists only, which is Wednesday's no-abstain ruling pinned;
    - after_branch_reads_before_cm: RACE:reverse and R5b;
    - first_branch_vs_cm_copy_only: R4:W_CM_BLOB_JSONNULL;
    - term_on_raw_metadata: R4 (W_MD_NULL).
  - **4 survived:**
    - eq_to_contains and eq_to_contained_by (G424-2);
    - after_branch_vs_after_cm and valid_filter_dropped (equivalent, G424-4).
- **Not re-run:** 106 of the builder's 125 (see NOT TESTED).

## Item 6: unchanged guarantees and evidence
- **The predicate block:** both copies at 32beca21 and both at aefb51f8 are byte-identical (4 copies, 7509 bytes each with my extraction; script lines 171-267 and 314-410 at both heads). The script has 0 tabs and 0 non-ASCII bytes; it goes from 633 to 640 lines.
- **No product file is in the PR** (diff by path above).
- **Gate 421/422/423's families.** I re-ran them from copies of gate 423's copies of gate 422's scripts, re-pointed by `sed` (path, socket, port and user only). Outputs are in `out/c422/`.

  | family | result |
  |---|---|
  | stream attacks (both files) | **HELD**: every rc and db_UNCHANGED/CHANGED identical to gate 423; only the psql line numbers moved (+7 lines) |
  | trunc sweep | **HELD**: 839 cuts, 0 changed, 0 rc 0; control: the full stream changed it |
  | injection | **HELD**: identical to gate 423. The hostile transform is refused; `inject_h`'s base64 stream commits, 0 canaries, and the restore equals the manifest; the RAW control executed `\!` (a canary) and the UPDATE; hostile db and user names round-trip, the hash back. |
  | argv | **HELD**: no marker, key, uuid, base64 or applied_at on argv or env during the lock wait; control `-v manifest=G422PSQLCTL` seen |
  | count guard and dry (`unchanged.sh`) | **HELD**: identical to gate 423 |

- **The suite at the head:** 212 of 212, rc 0, 31 s, 0 docker calls.
- **20 repeats:** 20 of 20 rc 0, 212 of 212 each, load1 2.6 to 6.8 (`out/repeat20.txt`).
- **Arm A** (32beca2156fc's script, the head's test files, no seam): 198 passed, **14 failed**:
  - HDR-MDCOPY: textual;
  - F1, F2, G3, RN:before_absent, RN:before_null: behavioural for the check's name; on A they still refuse, and only the exact list lacks the third name;
  - G4R, RES:othertx, RES:among_genuine, RM:string, RM:number, RM:array, RM:boolean, RM:object: behavioural; A commits each.

  Green on A, as they should be: RM:accept ×4, RACE ×2, R4:W_* ×2, R1. No cell that should be red on A is green there.
- **run-shell-suites.sh WHOLE, with no docker wrapper of the builder's:**
  - Run 1, no docker binary on PATH (07:53-08:03Z): `shell suites: 132 passed, 1 failed, 1 skipped (of 134)`.
    - `production_refuses_published_template_values` FAILS: its `docker compose … config` render returns rc 127.
    - `restore_local_secrets` SKIPs: "docker compose is not on PATH".
  - Run 2, my recording stub (a docker that answers like an absent daemon; 08:03-08:13Z): the same 132/1/1. The stub logged exactly 4 calls: 3 `compose … config --format json` from `production_refuses_published_template_values` and 1 `compose version` from `restore_local_secrets`. No other suite invoked a docker binary.
  - The ks2366 suite is 212 of 212 inside both runs.
  - **So:** the only suites that need a docker binary at all are those two. Neither is in the PR. They need only the CLI's local compose render, not a daemon or a container. "134 of 134" is the figure with a working docker CLI (the builder's wrapper passed exactly those calls through). Without one, every suite this PR could affect still passes.
- **The three SKIPPED hook legs** (3 spec-auth conformance, 4 path resolvability, 8 served-spec consistency) exercise a running API against its OpenAPI spec. The commit changes a SQL script, its suite and fixtures, and two doc fragments: no service, route or spec. They could not have exercised anything this commit changes. The verdict line is quoted correctly ("PREFLIGHT INCOMPLETE — 13/16 legs ran, 3 SKIPPED. Nothing failed."); it is not a pass, and the body says so.
- **docs-fragments:** `OK`, the same 2 ADVISORY lines as round 2.

## NOT TESTED
- Any box (Kintsugi, demo, production); the box container's sh and psql; docker exec; ssh.
- The revoke/expiry race in product code. I read the code for it; it was not run.
- The originate service over HTTP. `getDocument` was run as a function.
- Platform S's repository and external API clients: whether any reads `blockchain.transactionHash` or `Status` (G424-3).
- 106 of the builder's 125 mutants (I re-ran 19 of them: the four survivors, C1:refuse_both, the five W81, gate 423's two, the three timing-only, C1:pass1_if, X:refused_needs_two).
- Fixture-file mutants (a fixture changed while a script mutant runs). The two fixtures' kills were checked by name instead.
- The portability check on a copy; GNU coreutils base64; the four platform suites; originate jest, tsc and vitest (no product file in the PR).

## Process disclosures
- **Files.** I wrote only in this folder (`_work/` holds my clone and worktrees) and under /private/tmp/g424. The builders' trees and REC, and gates 421 to 423's folders, were read only. `_work/a` holds the head's three test files in place of 32beca21's (originals in /private/tmp/g424/armA_orig).
- **Nothing outward.** No Docker command was run. Nothing was pushed, commented, written to Linear or GitHub, merged or deployed. There was no box, ssh or server contact. gh was read-only as kksecura, with the token read inside python.
- **Slips:**
  - My first injection runs failed on a missing output folder (kept as `inject_run1_missingdir.txt` and `inject_h_run1_missingdir.txt`) and were re-run.
  - My first `getDocument` call passed the id and tenant as one zsh word and returned undefined; it was re-run with two words.
  - One number-spelling case's pattern missed on its first run.
- **Canaries.** The RAW controls' canaries were moved to /private/tmp/g424/moved (no `rm`).
- **Postgres.** Stopped at the end by `pg_ctl stop` on /private/tmp/g424/pg (rc read in STATUS); selected by data directory only.
