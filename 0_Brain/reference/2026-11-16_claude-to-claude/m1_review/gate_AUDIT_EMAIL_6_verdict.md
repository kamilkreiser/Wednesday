VERDICT: NO GO — head 014c931a24638a9fbc3851259d6a17c932fa3c2c

# QA-AUDIT-EMAIL-6: the independent check of `audit-email-6`

Brief: `2026-11-30_coagent_QA-AUDIT-EMAIL-6_check_brief.md` (Friday's `briefs_drafts`). Checked head `014c931a24638a9fbc3851259d6a17c932fa3c2c` against base `945087df630682d89bba4751ab79371842472471` only. My STATUS: `coagent/5_Project_History/STATUS_QA_AUDIT_EMAIL_6.md`. Evidence: `gate_audit_email_6_tests/` beside this file. Work folders: `coagent/tools/tmp/qae6/fd2100/` (sources, logs) and `coagent/tools/target/qae6-fd2100/` (own clone `gho`, builds).

## BLUF
1. **NO GO: two committed sentences are untrue read alone** (kind (d)): the comment at `ae5_email.rs:81` (S-6) and one clause of the commit message (S-16). The fix is words only: one comment, one appended M0 line.
2. **S-16: the product is unchanged and masks more than the sentence says.** **S-6 goes the other way:** the comment says "masked", and the product (also unchanged) keeps a link's own user name readable there, as already ruled and documented.
3. **Everything else passes.** Words only, in the six owned files; protected files byte-equal; 37 tests listed alike; 33 passed, 0 failed, 4 ignored; red script 200 RED, 0 NOT-RED, 345 green, exit 0. The other 14 sentences are true; all 17 listed pointers resolve once.
4. **One judgement to look at:** S-12 and S-15 ("reads as part of its domain") are TRUE by the redactor's domain test, but a reader who takes it as "made of domain characters" would be wrong (Note N-1; clearer words offered).

## Section 0 (RAN 11:54-11:55)
`ls-remote` and `fetch` of the two refs into a new bare repository: head `014c931a…`, main `945087df…`; one commit, parent = base, subject as briefed; numstat the six paths as briefed; `redact.rs` `0cd9fc4c07e2f4f5…` at both; `ae2_email.rs` `7e6259ef…` -> `7f27470b…`; head tree `e8b56eea…`; `crates/coagent-audit/src` `784ccf7e…`; the seat's STATUS 236 lines, ending as briefed. No STOP Q1.

## Proofs (each from my own clone; control result in the last column)
| P | Result (RAN) | Control |
|---|---|---|
| P1 scope | PASS. Six changed paths, all owned; modifications only, no mode change | range `4aa9104..945087d`: 19 paths outside, `redact.rs` among them: reported |
| P2 comment-only `.rs` | PASS. 2 / 10 / 6 `-`/`+` lines, all whole comment lines; each file byte-equal without comment lines; old-side hunks `ae2 :227`, `ae3 :352-353, :549`, `ae5 :13-14, :81`, inside the lifted lines | per file, one code byte changed, and one comment marker removed: 6 of 6 reported |
| P3 test list | PASS. `--list` byte-equal, 37 tests, sha256 `77f886ab340b3b51a194eff4ef8900d352360014054d8fd08201f5c534cc4214` | one name edited: reported |
| P4 protected | PASS. The seven entries equal at base and head and equal to the lane brief's values; the 23-file program 23 of 23 equal, and 23 of 23 equal to its listed values | missing path refused, rc 128, 0 bytes: reported |
| P5 documents | PASS. BACKLOG: head without `:1864-1866` equals base byte for byte, hunk directly after base `:1863`, `3 0`. M0: base is a byte prefix of head, `4 0` | one flipped byte in the base part of each: reported |
| P6 reflow | PASS. Both paragraphs and the whole file equal with whitespace runs made one space; widest line 148 -> 119 and 150 -> 122; none over 122 | one changed byte inside a word: reported |
| P7 words | **FAIL: S-6, S-16** (table below) | pointer with one byte changed found 0 times (every pointer); wrong-reading oracles report (224, 4,798 and 513 violations) |
| P8 names, domains | PASS. 87 words given on the command line only; 1,497 hits on lines equal to base lines (listed, not graded); 9 hits on added lines and message, all generic folder words (the project's own name, "doc", "docs", "tests", and "Claude" in the attribution line). Non-reserved `@` domains: `b.examplehttps` (glued-link sample), `2.0.0.beta1` (version pin), `file.rs` (existing words, re-broken), `anthropic.com` (attribution) | planted line, planted UTF-16LE binary, planted address: all reported (planted copies built in memory, so no word reached a file) |
| P9 tests, red | PASS. Five targets as cargo names them, base and head alike: 33 passed, 0 failed, 4 ignored. Whole red script once at the head, 12:02:49-12:39:31 (36 min 42 s), heavy count 1 before start, exit 0: `rows: 198 cfg rows + 2 source-mutant rows`; 200 RED, 0 NOT-RED counted by program, the script's own row and test names in its order; `GREEN: 345 tests ok` (18 ignored); `RED CONTROLS OK`; `red_full.log` sha256 `e27014b5bc289a86a4b85fb9ab5407061c58a96a0df8c5f4f8200e5dce165409` | in copies of the logs, one planted test failure (32 passed, 1 failed) and one row turned NOT-RED (199 / 1): both reported. (My first row pattern read 189 rows, missing the 11 whose item column holds a space; corrected before this count.) |

## P7: the sentences
Probe: `git archive` of `014c931` plus my `examples/qae6_probe.rs`, calling `patterns::emails`, `preview` and `redact`; `redact.rs` sha256 `0cd9fc4c…cc1d` logged before the build. 166 rows with expectations written before the run, 166 as expected (`probe_rows.tsv`; "rNNN" below). Sweeps that read sentences as predicates (`sweep.out`): 4,290 glued-link inputs, 24,960 outside a link's user-info part, 480 inside one. Line numbers are at the head. Pointer ids are in `pointers.out`.

| S | file:line, first words | What makes it true or false | Pointers (found once, on the meant line) | Verdict |
|---|---|---|---|---|
| 1 | `ae2_email.rs:227` "the user `git` before a `:` and a token…" | `redact.rs:965-999`. r001-r008 kept; sweep 938 judged, 0 against. `(git@host.example:repo.git)`, `…repo.git,` `;` `.` and 0x0B are masked (r009-r013): the code's token runs past those bytes, so it does not end `.git` and the sentence claims nothing (N-2) | C-29 heading 1 | TRUE |
| 2 | `ae3_email.rs:352` "`AE3-2d` holds the `git` mailbox forms…" | both samples of the list are `git` mailboxes and kept (r023, r024; test green) | tag `AE3-2d` 1 | TRUE |
| 3 | `ae3_email.rs:352-356` "`AE3-2o` holds forms that are masked…" | all 20 samples masked with their stated outputs byte for byte (r147-r166), classified by me before reading the seat's claim: over-masking #1-6, #8-10 (#1 `git@example.org:fix the build` has the shape of a bare-file-name target and sat under the same "over-masking" comment at `4aa9104`; #3 is the port form); copy targets of other users #7, #11-14, #16, #18; slash-led subject #15; glued link #17; `.git` of another user #19, #20. C-29 read whole: #17 is an address before `:` and a path, and the code comment, M0 `:431-436` and AE5-1 give it to C-29 | tag `AE3-2o` 1 | TRUE |
| 4 | `ae3_email.rs:551-552` "`~` alone after the colon keeps…" | `.git@…:~`, `user:git@…:~` kept (the rule's user is `git`: r026, r027); other users masked (r030-r033); user-info excluded by the words (r034); `alice@laptop:~` kept as not an address (r036); sweep 724, 0 against | C-29 1 | TRUE |
| 5 | `ae5_email.rs:13-14` "…neighbouring red controls do not reach (a narrower…" | CHECK-RULING 3, cited, not re-made: (i) `redact.rs` byte-equal (P4); (ii) read `gate_AUDIT_EMAIL_5_verdict.md:344`, "The source fault M-1 reaches AE5-1's evidence", with its matrix `:281-283`. Both `ae5` red rows red on their own evidence in my run. The older first half of the sentence is not the lane's (N-7) | none | TRUE |
| 6 | `ae5_email.rs:81` "The owner's ruling: an address before `:/` or `:~`…" | **False:** `ssh://alice@host.example.com:~` kept (r043); also `ssh://…:/srv/x`, `scp://…:/srv/x`, `https://alice@example.org:/x`, `sftp://…:/x`, `http://localhost=alice@example.org:/x` (r044-r048); another user kept before `:/` or `:~` in 192 of 192 inside a link's user-info part. The lane's sentences S-4, S-8, S-11, S-12, S-13, S-15 carry "outside a link's user-info part"; this one does not. Outside it the sentence holds (sweep 3,816, 0 against) | none | **UNTRUE** (fix 1) |
| 7 | `M0:456` "these sentences of earlier sections no longer describe…" | each of the four old statements is now false for another user: scp targets masked (r131-r134), glued links masked (r115) | 6 of 6: two section names, four phrases (`:321`, `:326`, `:332`, `:339`, `:342`, `:362`); "the 2026-11-27 section" one heading | TRUE |
| 8 | `M0:456` "Since the 2026-11-30 section, outside a link's…" | sweep: kept implies `git` and (`~`, `/` or `.git`) 1,198 of 1,198; other users before `:` masked 19,927 of 19,927; other users glued 2,488 of 2,488 (incl. digit, `+`, `.h2`, hyphen forms). `alice@192.0.2.1:/srv/x` is kept (r064): a numeric host is not an address to the rule (domain test `:1056`; BACKLOG lists it among the misses), as are the non-ASCII and quoted forms (r065-r067). Closest call of the TRUEs (N-3) | "the 2026-11-30 section" one heading | TRUE |
| 9 | `M0:457` "the four correction lines dated 2026-11-30 that follow…" | exactly four such lines between that heading and the next (`:414, :418, :423, :426`); at `0609a3f` they followed the 2026-11-29 correction directly. Five later ones stand under the next heading (N-6) | section title `:411`, line-start words `:409`, GATE-BIND paragraph `:412`, the count of four | TRUE |
| 10 | `M0:457` "In the first of them, "the line above"…" | `:414` says "the line above" once and quotes words found once in `:409` | `:409`, `:414` | TRUE |
| 11 | `M0:458` "…"a remote whose user is exactly `git`" is read with…" | the rule stands before it in the section (`:431-433`); example `[REDACTED]:fix the build` byte-equal (r082); r083-r092; sweep as S-8; `git@laptop:repo` kept as not an address | quoted words `:439` | TRUE |
| 12 | `M0:459` "…lists "an address glued to a following link"…" | other users: 2,488 of 2,488 masked. `git`: every one of 300 forms where the rule's domain takes in the whole scheme word is kept, every one of 633 others is masked; `1https`, `http2`, `svn+ssh` masked (r094-r096): in none does the whole scheme word read as part of the rule's domain, so the sentence says nothing kept about them. Example byte-equal (r093) | sentence start `:433` (and the quoted words inside it, `:435`); BACKLOG entry title `:1852`; "the same words" at `:1859` (also quoted by `:1866`) | TRUE (N-1) |
| 13 | `BACKLOG:1864` "the line above that says "an scp target is masked…" | other users' path targets masked (r131-r133); `alice@laptop:/srv/x` kept (r135, r136); `git` with no `/`, `~`, `.git` end masked (r139-r141; sweep 3,835, 0 against); example byte-equal (r139). "The line above that says" picks `:1860`, not the line directly above | `:1860`, one line above that says it | TRUE |
| 14 | `BACKLOG:1865` "the 2026-11-30 line that names…" | `:1861` finds `:1920` and `:1922` by first words; they are not the last of 1,960 lines; one correction line (`:1921`) between; entries from `:1923` | three: `:1861`, `:1920`, `:1922` | TRUE |
| 15 | `BACKLOG:1866` "the 2026-11-30 line that says "an address glued…" | as S-12 (same condition, same measurements); the "because" is true, shorter than M0's account; `docs/AUDIT.md` `:730` and `:927` and `ae5_email.rs:86` carry the short form | `:1859`; AUDIT.md twice; `ae5 :86` | TRUE (N-1, N-4) |
| 16 | commit message "…an address of the user `git` glued to a following link, which stays readable" | **False:** `git@b.example1https://x.example/p` gives `[REDACTED]1https://x.example/p` (r094); `…http2://` and `…svn+ssh://` masked (r095, r096); 633 glued `git` forms masked in the sweep. Unqualified, so wider than M0 `:459` | none | **UNTRUE** (fix 2) |

**Pointer count by program:** 31, of which the drafter's list is 17 (S-7 six, S-9 two, S-10 one, S-11 one, S-12 two, S-13 one, S-14 three, S-15 one); the other 14 are date-named sections, tags, counts and second references. All 31 found as meant, 0 not once or on a wrong line; every quote control found 0. My first run showed four misses that were my own wrong scope or line numbers (`pointers_run1.out`); corrected and re-run.

## Findings against the lane: the CLOSED fix list
`one.py` runs one input through my probe (head code) and prints the preview and the email spans; a copy is in the evidence folder.

**F-1. Minor by effect; NO GO kind (d). `crates/coagent-audit/tests/ae5_email.rs:81`.**
- Reproduction: `python3 -B -I "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae6/fd2100/h/one.py" 'ssh://alice@host.example.com:~'` -> the preview is the input, no email span.
- Fix in words: replace the one comment line with these two (100 columns at most; checked against 3,072 inputs, 0 against):
  ```
  // The owner's ruling: outside a link's user-info part, an address of a user other than `git`
  // before `:/` or `:~` is masked; the user `git` is kept
  ```

**F-2. Minor by effect; NO GO kind (d). Message of commit `014c931` (history is not rewritten, CHECK-RULING 4).**
- Reproduction: `python3 -B -I "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qae6/fd2100/h/one.py" 'git@b.example1https://x.example/p'` -> `[REDACTED]1https://x.example/p`.
- Fix in words: append one line to `docs/M0-OUTCOMES.md` after `:459` (M0 then `5 0` against `945087d`; checked as a predicate on 9,000 inputs, 0 against; examples byte-equal):
  > Correction (<date>, the coordinator's ruling): the message of commit `014c931` says "an address of the user `git` glued to a following link, which stays readable"; that is wider than the rule. Outside a link's user-info part such an address stays readable when the host and the link's scheme word, read as one name, make a domain the rule accepts (only ASCII letters, digits, `.` and `-`, so no `+`; two or more labels separated by `.`, none empty; no `.` or `-` at the end; and a last label of ASCII letters only, at least 2, or starting `xn--`): `git@b.examplehttps://x.example/p` gives `git@b.examplehttps://x.example/p`. When only a shorter front part of that name is such a domain, the address is masked: `git@b.example1https://x.example/p` gives `[REDACTED]1https://x.example/p`, `git@b.examplehttp2://x.example/p` gives `[REDACTED]2://x.example/p`, `git@b.examplesvn+ssh://x.example/p` gives `[REDACTED]+ssh://x.example/p`.
- And in the fix commit's own message: "An address of the user git glued to a following link stays readable only in part of the cases: it is readable when host and scheme word together make a domain the rule accepts (b.examplehttps), and masked when only a shorter front part does (b.example1https, b.examplehttp2, b.examplesvn+ssh)."

Re-check bound: these two sentences, the commit message of the fix, and P1/P2/P5 on the fix range.

## Notes (none is a NO GO reason; none is part of the fix list)
- **N-1 (Minor), S-12 / S-15, "reads as part of its domain".** True when "reads as" means the rule's own parse (longest front part that passes the domain test, `redact.rs:936-945`). Of 813 glued `git` forms whose scheme word has only domain characters, 513 are masked (`git@b.examplehttp2://…`), so "made of domain characters" is the wrong reading, and M0 `:459` does not spell the test out. Optional clearer words, which F-2's line already carries.
- **N-2 (Note), "token" (S-1, S-8, S-11).** Only the doc comment of `emails` says that `)`, `,`, `;` and 0x0B do not end it.
- **N-3 (Note), "address" (S-8; the same convention in every rule sentence).** Numeric, non-ASCII and quoted-local forms are kept before `:` for any user. Optional words, as BACKLOG `:1864` has them: "that the rule reads as an address".
- **N-4 (Note), S-15.** The `redact.rs` doc comment (`:720-722`) also lists the glued form without naming the user; the sentence does not claim to list every place. For a later lane (protected file).
- **N-5 (Note), S-7.** The 2026-11-27 sentence's other figures (575, 269, 80 by `.git`) are overtaken for other users too; only "80 glued" is named. Nothing says the list is complete.
- **N-6 (Note), S-9.** In the file's heading structure the four lines sit under the GATE-BIND heading, after its paragraph; "four" and "the first of them" still pick them.
- **N-7 (Note), S-5.** "Each test's first sample is a guard…" is older text; I did not re-measure it.
- **N-8 (Note, pre-existing behaviour, errs to masking).** `git@host.example.:org/repo` (host written with a trailing dot) gives `[REDACTED].:org/repo` (r017, r038), as does a digit or `_` between host and `:` (r018, r019): the address the rule reads is then not directly before the `:`. A later lane may want a line on it.
- **N-9 (Note).** Other rules may mask what this one keeps: `curl -u git@host.example:org/repo` gives `curl -u [REDACTED]` (r016).
- The seat's measured claims that I re-made agree: list sha256, 33/0/4, the protected values, 23 of 23, the reflow widths, the 20 samples' kinds, and the red figures at the head.

## Findings against the coordinator's rulings (apart; none made the product wrong)
- **S-6 comes from lane-brief item 8:** one dictated word ("The ruling" -> "The owner's ruling") put an older sentence on trial. The seat recorded the flaw and kept to the dictated words (its STATUS `:141`, "Words as the brief dictates; recorded, not changed"). Not counted against the lane's work.
- **ADDENDUM-1 section 2 dictated the wide meaning** ("an address of the user `git` glued to a following link is kept, because…", no condition). The seat narrowed it in M0 and BACKLOG; the commit message kept the unqualified form (S-16).
- **The sentence told to the owner at 10:58** ("stays readable") is wider than measured: the drafter's finding 1 is confirmed. The measured form is below.
- CHECK-RULING 3's two conditions hold. CHECK-RULINGS 2 and 4 were applied as written; S-12 and S-15 turn on the meaning of "reads as" (N-1): if the coordinator rules it means "made of domain characters", they too are kind (d), and F-2's wording supplies the replacement.

## For the owner, in plain words
Nothing in what the audit log blanks or shows has changed: the redactor's code is byte-for-byte the same, the same 37 tests are listed and none fails, and all 200 deliberately broken versions were still caught by their tests. The notes now correctly say that the old statements about copy targets keeping their user name no longer hold; an address of the user `git` stuck straight onto a link stays readable in some forms (`git@b.examplehttps://…`) and is blanked in others (`git@b.examplehttp2://…`, `…svn+ssh://…`, `…b.example1https://…`), because it depends on whether the host and the link's first word together still look like a domain name ending in letters. Two sentences still say more than the program does (one test comment leaves out that a link's own user name stays readable, one change description leaves out that some `git` forms are blanked), so they need a small words-only correction before merging.

## What was NOT checked
| item | why |
|---|---|
| `scripts/check.sh`; the full workspace suite | not in the closed list |
| the base red run | the brief asks the head only |
| Windows | this Mac only |
| a differential | none owed: no code line changed (P2, P4) |
| mutants; S-5's bracket and evidence matrix | no mutant list; cited under CHECK-RULING 3 |
| the older measurements quoted in M0 / BACKLOG | not sentences of this lane |
| the seat's `h/`, `probe_src/`, `logs/` | not opened |
| the merged head | main was not judged; lanes are held |

No model run, no deploy, no push, no merge, no write to the repository, nothing removed.
