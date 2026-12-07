# DRAFTER REPORT: Seat D 103rd brief (k49 run from D 102nd's kit)

## Gaps and contradictions (the kit does not run "in place" for a different seat without them settled)
1. GO licence gate: golic_d102.sh greps the licence for the literal `GO KINTSUGI (Seat D 102nd): pin a884cf7f...` plus `d48ab0b966fcd62b`. Wednesday's GO will say `(Seat D 103rd)`. Written verbatim, it fails the gate. Neither HANDOVER nor the plan mail says this. The brief says her GO is to carry the 102nd-form line on its own line; on failure, STOP and QUESTION, no gate edit. WEDNESDAY MUST DECIDE this when writing the GO.
2. Mail sender: tools/send_d102.py refuses any body whose line 1 is not `Seat D 102nd` or any subject not ending `(Seat D 102nd)`. D 103rd cannot use it. The brief lets it make a declared copy in its own REC (3 counted edits), outside the manifest-checked tools folder.
3. Box date: F2 says Phase 0 is tied to 20261207 (bphase2 STOPs otherwise). My `date -u` at the last read: Mon 7 Dec 21:57Z, so the roll to 20261208 is about 2 h away. After it, "run unchanged" is impossible: regeneration moves about 95 files, and kitpaths_d102.sh (manifest: none added or removed) would then FAIL. HANDOVER says only "regenerate with --boxdate 20261208"; F2 point 2 says mv -n the 95 files and diffs. Brief: say which applies, do not regenerate, ask. Wednesday should decide in advance.
4. HANDOVER says D 102nd stays up; your correction says it wraps. The HANDOVER's "known_hosts_kint_d102 and pydeps live in the pane's scratchpad" now rests on your measurement that the directory survives. kitpaths_d102.sh proves it and can fail.
5. Plan mail says a fresh seat "re-keys both by counted edits"; ruling 8 overrides it. Brief follows ruling 8.
6. Small: F3 `compose CONFIG render` was NOT READ by F3, later read by F2 pass 2 at 21:35:35Z (f9e93282b86d298c); the plan mail cites it correctly. F3's node-base missing-image control was weak (its own words). The REVISION draft holds 42 `__X__` that the seat must fill from measured values.
7. Broken tool per HANDOVER: phase2_d102.sh (orgadm/padm2 missing), unused by the B phases.
8. Ungated by hand: boxrun, upload, upfile, rsync (declared by D 102nd); the brief limits the seat to the wrappers.
9. Plan mail: "REC/mail/go_kintsugi.licence" gate order: bphase1 to 7 call the gate first, so a failed licence blocks even Phase 0 reads under bphase.

## Not read
Kit tools beyond golic_d102.sh, kitpaths_d102.sh, send_d102.py, boxrun lines, bswap and rekey usage lines; every box evidence file; REC98, REC101; the other F-files; the whole of the 147 tools (grep only for seat-name strings: 117 files carry the 102nd name, mostly in comments; I did not check each).

## D 102nd's claims in the brief
All figures from F2, F3 and the plan mail: disk 138,156 MB; REVISION 326,278 B and 1acb009b289f05de; priors 54 of 54; config sha f9e93282b86d298c; rollback ids; predictions (verify_build 4/29/3, shfp c2fd2fd88ea0cb3b); 25-path rsync; controls 109/109, 29/29, 11/11; the gate's refusal behaviour; develop tip 45e0ad4b. Wednesday verified only the range, gates and decisions.

## Measures
- Brief: 12,453 bytes (cap 14,000). At-sign count 0; positive control (a text holding one at-sign) printed 1.
- PROVENANCE lines: 11, all in the required form (regex count 11).
- Ordinal: 0 for `seat d 103rd`, 1 for the `seat d 101st` heading control; no seatD-103rd folder.
- HANDOVER.md at last read (21:57Z): sha256 c48e47861bb3afce687ed298302b027bec627f68e145ba97525bd65353f84d73, 6,578 bytes (it was 4,358 at first read; the added section is Wednesday's answer lines and the kitpaths command).
