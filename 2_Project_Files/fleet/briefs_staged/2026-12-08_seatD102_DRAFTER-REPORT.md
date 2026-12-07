# Drafter report: Seat D 102nd brief (Kintsugi k49 at a884cf7f3765)

## 1. Contradictions with the premises
- None breaks a decision. Two points to know: (a) D 101st's STATE says its derive found api-gateway (yaml) touched; the HANDOVER's derive item omits it. The brief keeps A to D and tells the seat to report api-gateway and not build it. (b) Free disk is no longer the 60,871 MB of the earlier brief: D 101st's clear-out left 138,157 MiB, so the 60,000 line is well met; the brief says so.
- The HANDOVER sha256 I computed equals d863c411...540efe (no difference).

## 2. Read
Whole: D 101st brief; D 98th ANSWER (GO form); D 101st HANDOVER, STATE, mail/03_status.txt; D 98th HANDOVER; D 101st drafter report.
By grep only: history.md (ordinal counts: "seat d 102nd" 0, heading form 0; "seat d 101st" heading at line 1). Directory listings of D 101st evidence/derive and tools (names only).
NOT read: D 101st evidence/derive/derive_summary.txt (named in the brief's read list for the seat, not read by me), the kit scripts and any runner refusal line, the box, any PR diff, the compose file, develop. Git objects not queried (no ancestry check of my own; the ancestry rc 0 is D 101st's).

## 3. Where facts came from
- Card text and option a detail: copied from the D 101st brief section "WHAT THE CARD RULED" (also matches D 101st HANDOVER FINAL).
- Clear-out numbers, running commit unchanged: D 101st HANDOVER FINAL; mail/03_status.txt sections 1 to 3.
- Pin, ancestry rc 0, 3 commits, 38 files, set {auth, kyc}, 0 .sql, tracker 59/058, env_file, KS-2400 text, originate/migrations/demo-service ids, census (k48 33 / 9d20cd1a23356329, k47 33 / 11c810d3378e4664, 54 stamps): D 101st HANDOVER "FOR THE FRESH k49 SEAT" and "ORIGINATE / MIGRATIONS"; STATE lines 7, 11; status 3 to 4.
- Kit, traps, REVISION figures (326,278 B, 1acb009b289f05de, 52, 56), rollback form, 3.0 GB cost, auth 1.8 GB: D 98th HANDOVER items 1 to 5, "IF I DIE". originate about 4.5 GB: carried from the D 101st brief (D 97th brief line 59), not re-read.
- GO form items (pin, set, order and sha16, shfp, KS-2400 verdict, untouched list, no prune, context lines A and B): D 98th ANSWER.
- Ordinal control: history.md heading for 101st at line 1.
- Identity, mail shape, NOT YOURS, stop language, grants ruling (`secuura-grants-reask-after-stop-1206` = b): D 101st brief.
- Hazards named in the doubts (blanket re-key of 43507b009dfc, H2): D 101st drafter report; D 101st brief.

## 4. Wording choices the sources did not settle
- Plan subject `QUESTION: plan, k49 at a884cf7f (Seat D 102nd)` and GO subject `GO KINTSUGI (Seat D 102nd)`: the latter follows the D 98th form with the ordinal swapped; the former is mine.
- Answer to item 9 (postgresql18-client on the box's base read-only): I did not know a method; the brief lets the seat propose one and forbids running a container without Wednesday's naming it.
- 70 percent: the brief says write the handover and say so, but keeps the older D 98th "never start a build above 70" and the 82 percent no-swap line from the GO as well; you asked for 70 and 85 only, so check you want the 82 line kept.
- Rollback form `docker tag dev-<svc>:pre-<box date>k49 ... ` is the D 98th form, generalised; for originate and migrations the rollback names are not in any source I read.
- The migration runner: left as "not run unless the kit always runs it" per D.
- The ordinal paragraph: control is line 1 (101st heading), since D 100th's line 83 shifted after D 101st's entry went on top.
- Cuts to fit: no restatement of the D 98th mechanics beyond a pointer; the D 97th brief's STOP list is carried by reference, not copied.
- PROVENANCE has one file per line; the history.md line is grep-read only.

## 5. Counts
See the final check run: brief 15,478 bytes before this note; report size by wc -c at the time of final message; at-sign count in the brief 0 (grep -c); control grep -c PROVENANCE = 1.
