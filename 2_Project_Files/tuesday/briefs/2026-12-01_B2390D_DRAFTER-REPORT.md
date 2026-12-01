STARTABLE: YES (after R370 ends READY; not before)

# DRAFTER REPORT B2390D (lane D, seat R371): the product owner's ruling on the lab key's two temporary copies

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2390D_SEAT-R371_oxpd2-records-lab-key-ruling.md` (196 lines, 0 non-ASCII bytes, 8 slot lines `____`, last line `READ-WHOLE-BY-TUESDAY: ____`). Sidecar: the same path plus `.measured`; `stamp_check.py <kit>` rc 0, 52 claims, 52 measured (re-run after the last edit). Drafted 2026-12-01 18:36 to about 18:46 AEDT (`date` printed 18:36:35 first, 18:44:00 at the tree read).

## BLUF
One C-entry (C-LKEY, 23 lines, his tap quoted in the form of C-149/C-150, the coordinator's reading beside it) and one history entry (five lines plus an empty one). NO owed item, new or evidence: the project's records hold none about the copies (case-blind `keychain|key scan|TMPDIR|x159|b2375`: BACKLOG 0, CLARIFICATIONS 0, history 0; the positive control `azbridge` reads 31, 20 and 7; all 24 BACKLOG and 12 CLARIFICATIONS lines for `keychain|azbridge|quarantine|lab key|lab private|temporary cop` are about the azbridge deployment or lock folders). `BACKLOG.md` is read and proven unchanged only. No GitHub call, no Jira, no code.

## BASE-dependent facts
None. The kit writes two project record files that are not in the repository. Measured at 18:44 by `gh api -X GET git/trees/43866d18...?recursive=1` (948 blobs, not truncated): 0 blobs at `CLARIFICATIONS.md`, `BACKLOG.md`, `history.md`, `1_Project_Definition`, `5_Project_History` or `.tools`; control `src/Datasec.Suite.Server/` 22. So X162 to X165 cannot collide (disjoint by that program, a trivial case); no landing after 21764321 is a STOP for these paths. The only coupling is R370, which writes the same two files: the kit starts only after R370's STATUS last line reads `READY B2388C: ` (P-0, REFUSE 4 and 5).

## Facts re-measured (instrument, control)
- Copies' facts, from the lab test's own STATUS (`.../Briefs/2026-12-01_B2375_X159_STATUS.md`, sha256 `0ed55118...`, 322 lines, a text file; opened only by `grep` and `sed -n` line ranges): `25888` lines 203, 284, 294, 295 (grep -c 4); the ANSWER-3 header line 286 (1); `Whether the key inside is encrypted` line 203 (1); `Nothing opened, printed, copied or deleted; the tool unchanged.` line 300 (1); `mkdir -m 700` line 290 (1); `-rw-------` lines 294, 295, 297 (3). Controls: `zzqxnonexist` 0, `ANSWER-3` 9 lines. Where the copies are: the lab test's quarantine folder under the project's `.tools/` (named at lines 5 and 290 of that STATUS, holding the lab test's seat id); the kit writes it as "the lab test's quarantine folder" and does not copy the name (Q3).
- Never opened, listed, stat-ed or hashed: the copies, anything under `3_Access_Keys/`, `.tools/b2375-x159/`. The one `ls -d` I ran on `.tools/` used globs `*2375*` and `*x159*` and printed only the lane folder name. I did not run `ls` inside it. Disclosed: that glob names the folder, it does not enter it.
- Run on the real files (read-only, scratch copy of the scanner `proj_b1785_copy.py`, cmp equal, sha256 5e766b28...): the three-file simulation in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390D/` (`build_d.py`, `measure_d.py`): R370's frozen texts applied at its prototype values (n 172 to 173) to scratch copies, then mine (C-174 at line 2306; CLARIFICATIONS 2304 to 2328 line feeds, 24 added; history 516 to 522, 6 added; headings 1..174 gap-free; the history insert removed by position gives the old bytes). `scan_record` over every filled line: 0 problems; its controls fired (S-NAME, S-CARD, S-URL, S-COORDPATH, S-ASCII, S-PLACEHOLDER; clean line none). P-T: 0 of every listed value and GUID; `B23`/`R37` 0 by word boundary and 1 each by substring (H-FULL's path), controls fired. PRIOR WORK six patterns: 0 in every live file and in the R370 simulation.
- Frozen table (chars, lines): C-LKEY 3678/23, H-HEAD 266/1, H-RULING 667/1, H-REC 336/1, H-NOTDONE 452/1, H-FULL 175/1; 5574 characters in all; re-parsed equal after the last edit.
- Every literal's sidecar line was produced by a program; where the literal belongs to R370's future output (its STATUS last line, manifest, `READY B2388C: ` parse) the line says UNMEASURED and the check was run only on a synthetic line (k=173, j=248), NOT on a real R370 output. P-0, the manifest-line match and the CK-style waits were NEVER RUN on real output. A failure there is a `STOPPED: NEEDS TUESDAY` question, not the seat's to amend.

## Frozen sentences, source line
- Question title, five option/account quotes: RELAYED from the commission lines 27 to 29 (not read from the store; fence 1). Tuesday compares them to `decision_queue.sh show` at the stamp (slot RULINGS-NEW).
- Copies' account (25888 bytes, locked owner-only, moved unopened): card text and X159 STATUS lines 284 to 300 above. "whether the key inside each is encrypted is unmeasured": line 203.
- "no owed item records it (0)": the BACKLOG count above. The mechanics form: C-149 and C-150 (CLARIFICATIONS lines 2098 to 2129), history entry form: line 3 entry.
- Landed cells pinning anything: none (no code).

## D-decisions
D1: kit says the C-number is READ from R370's last line, never frozen (prototype 174). D2: PRIOR WORK and the search case-blind; R370's entry says "Pull request 106, merged" with a capital P, so P-7 says case-blind (found by running it). D3: no new tool; the form is R370's HOLD R, HOLD R2 and proofs by position. D4: stamp slots 8.

## Q for Tuesday (each with a default)
Q2 STORE-TIME: the commission gives only `18:02:42`; paste the store's own string into the slot. Default `2026-12-01T18:02:42+11:00` (kit prototype). Q3: the exact folder name is left out of the record because it holds the seat id; alternative is the project-relative path. Default as written. Q4: the lab test's STATUS names a TMPDIR tool rule (its FOR TUESDAY point 2); no owed item holds it and the commission forbids a new one here. Default: none filed, said in C-LKEY and H-NOTDONE. Q5: the lab certificate's end (2026-12-30) left out. Q1: launch only after R370 READY.

## UNMEASURED
The decision store and board (not mine); R370's real STATUS, manifest and its C-173 and history lines (R370 had not run); the launch line (never run); the pane list: `OXPd2-R` 1 line (R370's), `R371` 0, `OXPd2` 5.

## Outside the fences
`gh api -X GET` for one tree under the project's own GH_CONFIG_DIR (`gh auth status` Logged in 1); the `ls -d` glob above; scratch scripts in the scratch folder only. Nothing else outside the two named outputs and the sidecar.
