DRAFTER NOTES for Friday: the QA-AUDIT-NOTES check pair (lane AUDIT-NOTES, head 190b740). 2026-12-12, drafted 02:00-02:45 AEDT. I ran nothing heavy: git read verbs, ls, stat, df, Python counts over files I extracted with git show. Every claim below is READ (file:line) or REASONED.

## What I read
- Whole: the model pair (QA-DAEMON-LEFTOVERS check brief and AFTER-BLIND) and its second reader's findings; the lane brief (266 lines); ADDENDA 1-4 and ADDENDUM-4's second-reader findings; the lane STATUS (681 lines).
- The lane brief's second-reader findings: findings section only (lines 1-73); the replace blocks are in the issued brief.
- Code at H: the whole diff of session.rs, redact.rs lines 1-438 and 565-1103, build.rs and red-script diffs, the red script frame and tail, the four edited existing tests' diffs, aun_chain.rs in part, docs/AUDIT.md 372-392 and 745-778.
- Facts READ: base = main = 82617ae, and main has NOT moved (ls-remote 02:17:07). B..H is 21 commits, one parent each. P contains B, plus 8 commits. D..B is 5 commits (apps and BACKLOG only).
- Paths shared by H and P: BACKLOG.md only. Both append after base line 2279, so expect a conflict there, resolved by program.
- P changes coagent-crypto and coagent-proto, and coagent-audit depends on both (crates/coagent-audit/Cargo.toml:21-23). Cargo.lock is untouched by both sides.
- Every mutant and plant anchor counted at H by Python over the exact old text: each count is 1. Positive controls `out.push_str(MASK);` and `self.keep_evidence(&ev, Some(author))?;` each count 2.

## What I did NOT establish
- Which mutants survive. My guesses (REASONED): X-2 and X-4 likely survive the tests, X-1 may, and X-6, X-7, X-9, X-10 are likely killed. These guesses are kept out of the brief.
- Whether any committed test holds the X-4 shape (`ps :--secret=/srv/hunter2pw: db`). The lane found that fault itself, STATUS :146.
- Whether aun_fork.rs pins Fork with its evidence on all four paths.
- Whether the G-2 commit (e34e9b6, 00:08:53) came before ADDENDUM-1 was delivered. A1 was committed 00:15:13, and the lane says it read A1 at "00:2x".
- The seal path's chain insert/remove at session.rs:2214-2217.
- Whether the in-tree harness rule (a scratch [[test]] stanza plus a file) builds offline as I expect. It is UNRUN; the brief allows one correction of the literal.
- Daemon socket length under Q/tools/tmp: not computed. The check computes it, and STOP Q1 applies over 103 bytes.

## Open items (also in the AFTER-BLIND; recommendation first)
1. O-1 Time: five hours, waits not counted. Mutants run named test files and go to the whole suite only for a survivor (the base suite alone took 15.5 min, STATUS :14).
2. O-2 Which session comparison grades: ADDENDUM-4's fixed-point procedure grades (N3). Lean to letting the head-only property grade too (N2): it is F1's own property and needs no normalisation.
3. O-3 Merge with P: yes. Build P+H in scratch and run the audit and audit-host suites there, because audit builds against the crypto and proto that P changes. The alternative is P READ only, as in the model.
4. O-4 R1's new drops: accept them as the coordinator's ruling (a Note against the coordinator), tell the owner, and add a BACKLOG line. Under FR-3 (b), U+2066-2069, the tags, U+E0100-E01EF and the Hangul fillers are now DROPPED outside masks, although the base KEPT them (base is_format_char, redact.rs:55-59 at B; STATUS :83 vs :246). The ruling said "keep dropping".
5. O-5 Session record resolution: record full Debug answers and a store digest. A difference that only this extra resolution shows counts as an attack (a Note unless shown to be a real fault).
6. O-6 G-1's weak pattern: a Note against the coordinator, no lane action. `matches!(r, Err(AuditError::Receive(_)))` accepts any Receive error.
7. (New, not in the AFTER-BLIND) The check brief's RULED section and the AFTER-BLIND's RULED section carry DRAFT marks. Strike them at issue and fill in `<hh:mm>` in both files.

## Likely NO GO reasons by my reasoning (kept out of the check brief)
- N2 via X-2: a name holding an ordinary word plus pass/pw elsewhere shows its value, e.g. `bypass_pw: x` or `compass_dbpass=x`. It survives the tests if no row holds such a name, and the differential catches it only if the corpus does. On the lane's head code this is NOT a fault (the containment test is there). It is a test gap: Minor at most, unless the check finds a head input that leaks.
- N2/N4 via X-4: the same reasoning for R5's skip marker.
- N3 in the session differential: possible if the check's stronger record (full answers, store digest) or its added refusal classes (bad signature, full seat, other session) show a kept-step difference. RULED 4 / O-2 decides the grade.
- N5: none expected. The words read carefully hedged ("measured on the shapes of aun_r7_*"). Check M0's "Of the gate's 18 listed misses, 2 remain" and the 9,372 / 9,421 figures.
- N6: workspace clippy -D warnings may fail outside coagent-audit for a pre-existing reason. The brief grades that as a Note if it also fails at B.
- I see no N1 risk: 21 paths, all OWNED or granted by G-2.

## Findings against the coordinator (detail in AFTER-BLIND section 6)
- The session rule was rewritten four times. A2 and A3 were not second-read, and A4 ruled the lane's already-passed DIAGNOSTIC. F1-kind was never named but was carried in by "as it stands".
- Lane brief PL-1 wording contradicts itself ("substring again for key ... masks less").
- FR-3 (b) misdescribes the base (O-4). G-1 pins less than its purpose (O-6). The lane brief did not grant the N2 pin (A1 admits it).
- Addendum file times equal their commit times, not their delivery times. The G-2 commit is dated 7 min before A1 was committed.
- The lane's scratch and target were on the 16 GiB Laptop-DEV drive, as the brief ordered. "coagent-roster passes unchanged" holds by construction, not by a run.

## Second-reader faults avoided (model pair)
- Build target vs test cell: (T1) reuses the blind-build target and never empties it.
- The red variable: (R2) exports COAGENT_AUDIT_RED for the test command and voids a run without the RED CONTROL BUILD line (build.rs:208 rerun-if-env-changed).
- Anchors: every mutant and plant anchor counted 1 by Python, including multi-line ones.
- The trial merge: (G) checks out h before merging.
- Test target names: gate_r2, gate_r3 and gate_r5 are targets whose paths are *_wrapper.rs. I first wrote the wrapper names and corrected them against the manifest.
