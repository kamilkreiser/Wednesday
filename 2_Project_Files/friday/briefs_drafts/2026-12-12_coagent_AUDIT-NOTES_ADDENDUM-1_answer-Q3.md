ADDENDUM-1 to the AUDIT-NOTES brief: the coordinator's answer to STOP Q3. From Friday, 2026-12-12. NOT second-read. A fault you find in it is a `STOP Q3 AGAIN` with the fault named.

What Friday read before answering: your STATUS section "STOP Q3" (lines 213 to 222); `crates/coagent-audit/tests/fix_notes_pinned.rs` lines 1 to 12 and 296 to 330 at main `82617aeec08413eade5180d3596ca2eebd44e22b` (the header "N1 and N2 are NOT fixed in this round. Each test here pins the CURRENT behaviour", and the assertion `assert_eq!(chain, Some((None, None)), "N2 pin: no empty chain is left (fixed?)")`); the brief's G-1 grant (its lines 229 and 261) as the model. Your run at head (`left: None`) is your claim; the independent check makes it again.

## The answer: (a). One ruled hunk, G-2, in `crates/coagent-audit/tests/fix_notes_pinned.rs`.

The brief ordered F1, which removes the fault this pin holds, and did not grant the pin: that is a finding against the coordinator, and you were right to stop. (b) would land a failing suite; (c) would take out a fix the brief orders.

1. **G-2 GRANTED, this hunk and no other byte of the file.** The one `assert_eq!` on `chain` (lines 316 to 320 at main) becomes, in the form G-1 uses:
   - one line `// RULING (the coordinator, 2026-12-12; AUDIT-NOTES F1): the empty chain this pinned is no longer left after a refused first event.` (by role, never a seat's or a person's name);
   - the old statement kept as `// was:` lines, verbatim;
   - the same `assert_eq!` on `chain` with the expected value `None` and the message `"N2: no empty chain is left after a refused first event (AUDIT-NOTES F1)"`.
   Unchanged: the test's name, the file's header, the `eprintln!`, and every assertion after it (store, status, export unchanged; after resume `None`). If any of those needs a change to pass at your head, that is `STOP Q3 AGAIN`, not an edit.
2. **Show it both ways.** At your head with G-2: this test passes, and you quote its printed line. At the base (main, F1 absent) with G-2's hunk alone applied in a scratch copy: this assertion fails, and you quote the `left` / `right` line. Under your red row `empty_chain_left`: this assertion is among the lines that go red; quote it. If the row does not turn it red, say so plainly in STATUS (not a STOP).
3. **The protected list.** `fix_notes_pinned.rs` leaves your blob-equal list for this hunk only; write that in your READY record, with `git diff -U0` of the file against main showing the one hunk.
4. **Words.** One BACKLOG line (append only): the N2 pin was turned by ruling G-2 because F1 removes the pinned fault; the file's header still says "NOT fixed in this round" of the M3 round and was left as delivered. The date in the RULING line is 2026-12-12; lines already committed keep the dates they carry.
5. **Order.** Make G-2 before the red script WHOLE (as you planned: no byte under `crates/` changes after it starts). Everything else of the brief stands.

The check brief for this lane will be told of G-2 in its AFTER-BLIND file.
