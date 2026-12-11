SECOND READER's findings on `2026-12-11_coagent_AUDIT-NOTES_brief_DRAFT.md` (lane AUDIT-NOTES, CoAgent, client General), for the coordinator. The reader did not write the draft. Base read: `git ls-remote origin main` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN 2026-12-11; same as the commission). Every `path:line` below is at that SHA, read with `git show`/`git grep`/`git log` only. [RAN] = read verb run by the reader; [REASONED] = argued from the code read, not run (no build or test was run). "would STOP" = the seat would hit a STOP the brief itself defines; "would NO GO" = the check would find a promise break (a byte the base masked shown at the head) or a broken protected file.

## Findings, in order of weight

**1. (would STOP Q3 at the first test run) FR-4 = IN collides with a protected gate assertion.** `crates/coagent-audit/tests/gate_r5.rs:977-979` calls `refused_same(..., "fork evidence", |v| v.receive(&w.ids[V], a2.event(1).unwrap(), t(12)))` with the store's put failing, and `refused_same` asserts `matches!(r, Err(AuditError::Store(_)))` at `gate_r5.rs:900`. F3 makes that answer `Receive(Fork)`, so the protected test `r5_ok_all_or_nothing_on_every_write_path` (`:925`) goes red. The ruling as given cannot be built without editing a gate file. Two ways: (a) keep F3 IN with one ruled gate edit (G-1, written into the RULED block below in the form the file already uses at `gate_r3.rs:568-573`, which is the same design-07 §1.7 correction made in addendum 3); (b) F3 OUT, record only. The replace blocks below take (a), because it keeps the coordinator's ruling and has a precedent; if the coordinator prefers (b), change point 4 of REPLACE 21 and drop REPLACE 13. Also: W-6 misses a fourth path of the same class: `receive_heads_seen`'s slot write `session.rs:2034` (`self.write(k, &r)?`) drops a non-empty `found` list on a failed write, although every refusal above it returns `found` through `refuse` (`:1995-2004`). REPLACE 13 adds it.

**2. (would NO GO) R2 as drafted unmasks secrets the base masks.** Today `sensitive` matches each part anywhere in the name (`redact.rs:393-397`), so `dbpass=hunter2pw`, `smtppass: hunter2pw`, `rootpw: hunter2pw`, `adminpw=hunter2pw`, `userpass: hunter2pw` are masked (`:473-474`; lower-case names are not env-style, `:399-407`). Under the draft's R2 the part `dbpass` (one lower-case run) neither IS `pass` nor STARTS with `pass`, and `rootpw` is not `pw`/`pwd`, so each value is shown [REASONED]. None of the `gate_attacks.rs:574-604` rows has that shape, so `gate_redaction_misses` stays green, and the differential's R2 class ("a `pass`/`pw` name", draft §7) would accept the difference. REPLACE 7 swaps the rule for "substring as today, minus a closed list of ordinary words as whole parts" (`compass`, `bypass`, `passenger`…), which keeps every base mask; REPLACE 12 adds the rows that must stay masked.

**3. (would NO GO) R1's wider strip set makes some masks fail.** Removing a character before matching joins its two neighbours, and several rules need a non-letter byte before a token. Example: `x\u{2066}AKIAIOSFODNN7EXAMPLE`. Today U+2066 stays in, so the token run starts after it and the `AKIA` prefix (20 characters, `redact.rs:194`) is masked (`:555-587`). With U+2066 removed, the text is `xAKIAIOSFODNN7EXAMPLE`: the prefix is skipped because a letter comes before it (`:575-576`), and the 21-character run is under `LONG_TOKEN_MIN` = 24 (`:207`), so the key is shown [REASONED]. The same happens to `x\u{2066}Bearer <token>` (`:350`), a 16-23 digit hex key after a letter (`:637`), and `x\u{2066}Authorization: …` (`:376`). The characters in today's set already behave this way (pre-existing, `:48`); only the NEW characters turn a mask into a leak. Fix (REPLACE 6): mask the union of the matches on the text stripped of today's set and on the text stripped of the wider set, both mapped back to the original. That is two linear passes, so every base mask is kept.

**4. (would NO GO, or pass a regression) The differential's classifier checks only the input's class, never the direction.** Draft §7: "Allowed differences, each attributed by a per-item classifier … R1 (input holds a character of the widened set…), R2 (a `pass`/`pw` name)". So findings 2 and 3 would be "attributed" and pass with 0 unattributed. REPLACE 16 adds a direction rule. A difference is MASK-MORE or KEEP-MORE. KEEP-MORE is allowed only for three things: R1 (an invisible character kept outside a mask), R2 (a name in the closed list) and R3 (a spaced `-p` on a mysql/mariadb line). Any other byte that the base masked and the head shows is a failure. It also adds a planted loosening that the direction rule must catch.

**5. (would STOP, three times) The red rule for T items cannot be met by T3, T5 or T7.** Draft §4 says: "a test you cannot show red by a planted scratch copy … is `STOP Q<n>`". But T7 adds an arm that no input reaches (`a3_props` never stores a Segment record: `BACKLOG.md:830`; `kind_max` wildcard `tests/a3_props.rs:76`), T5 is a rename, and T3 swaps a panic for a `break` in a release-only measurement. None of the three is a guard. REPLACE 14 limits the rule to T2, T4, T6, T8 and T9.

**6. (would STOP or NO GO) The gate-file edit rules contradict themselves, and the protected list has no carve-out.** OWNED (draft :74) says to mark edits "as the existing `RULING (Friday, …)` lines are". That writes a seat name into the repository, which draft §6 forbids ("Nothing written into the repository names a seat"). The `gate_r5.rs` precedent is at `:648`, not `:643`. `gate_r3.rs` (FR-6) and `gate_r5.rs` (G-1) are both in the protected sha256 list, with no rule for checking a ruled hunk. REPLACES 3 and 5 fix all of this: the edits are marked "the coordinator", keep their `was:` lines, and the check compares the head against the base plus exactly the ruled hunk.

**7. The `Cargo.toml` line numbers are wrong.** The `[[test]]` stanzas are at `crates/coagent-audit/Cargo.toml:36-137`, not `:34-87`. The email lanes' stanzas are at `:123-137`, not `:78-87`. `:139` is `[lints]` (`workspace = true`, `:140`). FR-1 says "appended", and a cold seat could append after `[lints]`. REPLACES 1, 2 and 4 name the insertion point.

**8. R7 still leaks when the window has no whitespace in the right place.** Example: minified JSON, or `a1a1…` (65,522 bytes) then `,ghp_16C7e42F2…`. The window has no ASCII whitespace, so "keep today's cut" applies and `ghp_16C7e42F2` reaches the preview, as at `BACKLOG.md:1851` [REASONED]. A comma, quote or bracket before the token does not help either. REPLACE 11 cuts at the last whitespace or ASCII separator byte. If there is none, the preview of an over-window input is `MASK`. It also adds that row and keeps PL-3.

**9. R6's shapes miss common forms, and (b) can turn quadratic.** (b) A `.netrc` is usually several lines (`machine h` / `login u` / `password x`), and "a line whose earlier text holds the word `machine`" misses that form. Also, scanning back to the line start for every `password` word is quadratic on a 64 KiB line of repeated `password` words. (d) `htpasswd -nb user pw` and `-nbB` (the usual form for generating entries) have only two non-flag tokens, so "the third" misses them. Upper-case `-B` is bcrypt, not batch, so the flag test must be case-sensitive. (c) MySQL's `IDENTIFIED WITH <plugin> BY '<x>'` and `PASSWORD('<x>')` are missed (`SET PASSWORD = '<x>'` is already masked by `assignments`). (a) `buildah`/`skopeo`/`nerdctl login -p` are not in the list (FR-13 lets the seat add words). REPLACE 9 fixes (b) and (d) and widens (c) by one clause. REPLACE 10 adds a per-line cache and a timing test with the pinned bound. This changes rule shapes, not the word lists FR-13 ruled, so the coordinator should confirm it.

**10. The test for `BACKLOG.md:1487` covers five samples, but the miss was found on a 240-case grid.** The entry says "126 of the check's 240 wrapped cases". The draft's R4 asserts five rows (R-table, from `:1489`). REPLACE 8 adds a generated grid (every wrapper byte × every flag form, plus the excluded bytes as "kept" controls). That is the test that would have caught the miss. Two related points: R4 still misses `"--password" "x"` and the JSON argv form `["--password","x"]`, because `spaced` needs a blank directly after the flag name (`redact.rs:497`). REPLACE 12 lists both as stated misses; FR-R4b below asks whether to build them. Also, `value_range` swallows a closing `)`, `]` or backtick into the mask (`:426-432`), so the "after" cells must give exact outputs.

**11. Red rows: the draft's evidence form would break the row.** Rows are double-quoted bash strings (`scripts/red-controls-audit.sh:22-275`), read with `IFS='|'` (`:280`). The draft says evidence "names the sample" (`secret shown: <sample>`), and the R4 sample contains backticks. Backticks inside double quotes are command substitution, which leaves the evidence shorter, possibly empty, and that matches any failure (`grep -qF`, `:285`). The evidence must also appear within 12 lines after `panicked at` (`:285`), and `--exact` needs the full test path (`:282`). REPLACE 15 fixes this, using labels as the AE rows do (`:255-274`).

**12. The new rules have no linear-time guard.** `gate_redaction_time_scales_linearly` times only two units (`gate_attacks.rs:624-641`, `cookie:` and `a_key:"x" `). The bound the earlier lanes pinned is "4x input, under 8x time" (`gate_attacks.rs:640`, `ae_email.rs:647`, `ae2_email.rs:634`, `ae3_email.rs:816`, `ae4_email.rs:613`). REPLACE 10 adds a lane test with a hostile unit per new rule.

**13. The standing rules section is paraphrased rather than copied, and PARALLEL SEATS is missing.** Draft §6 says "Copied", but the text is a summary. Compared with the model (`2026-11-29_coagent_GATE-BIND_brief.md:158-171`, `:222-224`), it drops these clauses:
- the "never/every/only/always only with a row" clause (`:168`);
- "no session id, `tool_use_id` or `_meta` value; test ids generated" (`:170`);
- "a third red-script run is `STOP Q<n>`" (`:171`);
- "the comparer is yours … corrected ONCE with a must-fire control" (`:177`);
- "a process you did not start is never yours to stop" (`:224`);
- the whole PARALLEL SEATS section.

The commission names that section. REPLACES 18, 19 and 20 add them.

**14. FR-3's kept set cannot be used to split a secret past the masks. Confirmed [REASONED], with one gap in the list.** Matching runs on text stripped of every kept character: U+200C-200F are in today's set (`redact.rs:57`), and U+FE00-FE0F and U+034F are in R1's wider set. So a joiner inside a key never breaks a match. When the mask is mapped back, the joiner falls between masked bytes and is masked with them (PL-2 checks this). A kept character outside a mask is next to a mask or ordinary text, never inside a secret's span. The gap: FR-3 (b) names neither keep nor drop for U+E0100-E01EF, which R1 strips for matching. Together with U+FE00-FE0F, those are the 256 selectors used to hide whole bytes ("emoji smuggling"). REPLACE 21 point 3 drops them outside a mask, and the coordinator should confirm. A side effect to state: dropping the tag characters U+E0020-E007F turns subdivision flag emoji (for example Scotland) into a plain black flag.

**15. What the three neighbouring crates call, and what F1, F2 and F3 change for them [RAN].**
- **coagent-roster:** nothing. `crates/coagent-roster/Cargo.toml` has no `coagent-audit` (0 hits; control `coagent-proto` 1). The two hits in `tests/api_stability.rs:3`, `:94` are comments.
- **coagent-daemon** `src/audit.rs`: `checkpoint::CheckpointPolicy`, `redact::{PatternRedactor, Redactor}`, `redact::preview` (doc `:13`), `time::AuditTime`, `AuditError` (`:29-32`), `session::StoreLimits` (`:552`). It reaches the member only through the host, with `Input::Record` (`:827`) and seal calls. No `Input::Receive`, `Roster`, `ReceiveHead` or `HeadsSeen` exists in the daemon or `apps` (`git grep 'Input::[A-Z]'`: 3 hits, all `Record`). So F1, F2 and F3 cannot reach it. Its error mapping `act_on_err` (`:221-360`) needs no change.
- **coagent-audit-host:** uses `AuditError`, `store::{Store, MemStore, Part, StoreKey, StoreError}`, `session::{SessionAudit, StoreLimits}`, `redact::{Redactor, PatternRedactor}`, `received::{Accepted, ReceiveError::Replay}` (test `stop_anywhere.rs:223`, a re-delivered event, not `join_author`), `checkpoint`, `chain`, `bundle`, `segment`, `anchor`, `budget`, `equivocation`, `tiers`, `time`.

New answers through the host, `mutate` (`host.rs:1237-1290`):
- A failed conflict or evidence write that poisons the store (only `WriteError::After`, `dir.rs:329-334`) is answered `Reopened { cause: Roster(Fork) | Receive(Fork), landed }` (`host.rs:1253-1288`), where today it is `cause: Store`.
- A non-poisoning failure (`dir.rs:315-316`, `:326-328`) is answered `HostError::Audit(Roster(Fork) | Receive(Fork))` (`host.rs:1290`), where today it is `HostError::Audit(Store)`.

Who matches on `Store` in any crate:
- The host tests `fix2.rs:195`, `:215`, `:254`, `:299`, `guards.rs:266`, `restart_table.rs:146` use Release, seal and commit inputs, not fork paths.
- The daemon tests `an_after.rs:178-237` and `aw_answers.rs:210-269` build the error by hand.
- `fix_r5m2_roster_check_first.rs:745-749` has the bucket "fork whose conflict-slot write failed" for `(Store, Fork)`. Under F2 the answer equals the roster crate's own, so it is counted as "fork refused" instead. That bucket is not in the reach list (`:874-888`), so nothing fails, but it goes dead.
- `gate_r5.rs:900` via `:977` breaks (finding 1).

F1: nothing outside the crate reads an empty chain. The guard rows of `commit_before_write` use a second event (`a5_all_or_nothing.rs:171-173`), so removing a chain created in the call does not hide that red. `gate_r5.rs:909-919` accepts both forms.

**Consequence to state (F2/F3):** after the change, a failed evidence write is answered `Fork` and nothing is stored. The caller is no longer told that the write failed (today's `Store` answer was its cue to retry), so the evidence reaches the fixed part only when the same conflict comes again. `AuditError` is public, so an answer carrying both is out of this lane. REPLACE 13 makes the seat state this in `docs/AUDIT.md`.

**16. FR-9 D3's history argument holds [RAN].** `git merge-base --is-ancestor 0155456` is rc 0 for `1135e11` (AuditDir, `dir.rs:294`, the only on-disk `impl Store for` of this crate's trait at main) and for `83e4d55`. The daemon's `FileStore` (`crates/coagent-daemon/src/store.rs:689`) implements the daemon's OWN `trait Store` (`:560`, and `:244` at `d054821`), not the audit trait. Every commit adding an `impl … Store for` before the clause (main and the locally held remote refs, no fetch): `b9df559` MemStore; `3358c01`, `0f2a3cc`, `8a10794`, `b81ce50`, `6c0a1a4`, `e354118` test stores only. `session.rs` changed after the clause only in `8462a36` (audit-seal, an ancestor of `1135e11`). `budget.rs` and `session.rs` have no commit after `1135e11` (control: `redact.rs` has 6 in the same range). So the clause and the caps have not changed since the first disk store existed. D3 (a) stands, and the history above goes into the doc line.

**17. R5 masks sensitive-named paths.** `SSH_KEY_PATH=/home/x/.ssh/id_rsa` and `GOOGLE_APPLICATION_CREDENTIALS=/etc/gcp.json` are kept today (`redact.rs:449`) and would be masked after R5 (errs safe; a new over-mask). REPLACE 12 states it as a row.

**18. Minor.** R3 reads `-p` from the lower-cased copy (`redact.rs:496`), so `mysql -P3306` (the port) stays masked. Optional: match `-p` case-sensitively in `flags` (FR-R3b below; the default leaves it). The marks paragraph uses [CF] and [REASONED] without defining them (REPLACE 17). The draft's other cited lines hold. Checked: `redact.rs` 19-22, 41-64, 93-99, 140-141, 145-161, 212, 218, 393-397, 449, 491, 512-546, 592-655; `session.rs` 1146-1200, 1500-1524, 1720-1734, 1757, 1761, 1860, 1868, 1993; `build.rs` 9-190; red script 21-22, 275, 302-305; `gate_r3.rs` 113, 181-185, 404-407; `gate_r5.rs` 638-647; `a3_props.rs` 69-76; `fix_qam1_seat.rs` 708; `docs/AUDIT.md` 375-377, 648-650, 655-659, 687-731, 848, 926; the `BACKLOG.md` entries at 350, 365, 375, 385, 400, 431, 436, 446, 471, 475, 479, 490, 510, 515, 593, 598, 635, 640, 1477, 1487, 1523, 1846, 1852, 1866-1867. No branch `audit-notes` on origin (11 `audit-*` branches); the tree SHAs of the header hold.

## FOR THE COORDINATOR TO RULE (new, from this reading)
- **G-1 (finding 1).** Edit `gate_r5.rs:977-979` as written in REPLACE 21 point 4 (recommended), or rule F3 OUT.
- **FR-3 gap (finding 14).** U+E0100-E01EF dropped outside a mask (recommended).
- **R2 shape (finding 2).** Substring minus a closed list of ordinary words (recommended) instead of the draft's part rule.
- **R6 shapes (finding 9).** Multi-line netrc, `htpasswd -n`, case-sensitive `b`, `IDENTIFIED … BY` (recommended IN, as REPLACE 9).
- **FR-R4b (finding 10).** Mask the quoted value after a quoted sensitive flag (`"--password" "x"`, `["--password","x"]`). Recommend IN as a seventh R4 sub-rule, but the default in the blocks is "stated, not changed", so the lane does not wait.
- **FR-R3b (finding 18).** Case-sensitive `-p`. Recommend leaving it as is (default).

## Replace blocks

### REPLACE 1 (W-2 cites the wrong stanza lines)
<<<OLD
each test target is a `[[test]]` stanza (`:34-87`; the five email lanes each appended one, `:78-87`).
OLD>>>
<<<NEW
each test target is a `[[test]]` stanza (`:36-137`; the five email lanes each added one under a comment line, `:123-137`; `[lints]` follows at `:139`).
NEW>>>

### REPLACE 2 (FR-1 cites the wrong lines)
<<<OLD
as each email lane did (`Cargo.toml:78-87`)
OLD>>>
<<<NEW
as each email lane did (`Cargo.toml:123-137`)
NEW>>>

### REPLACE 3 (gate-file marking: no seat name, the right precedent line, the exact hunks)
<<<OLD
Gate-file edits ONLY as FR-5, FR-6, FR-8 rule, one by one, each line marked as the existing `RULING (Friday, …)` lines are (`tests/gate_r5.rs:643`, `tests/gate_r3.rs:113`).
OLD>>>
<<<NEW
Gate-file edits: exactly two hunks, as the RULED block says (FR-6 in `tests/gate_r3.rs:404-407`; G-1 in `tests/gate_r5.rs:977-979`), each in the file's own ruled-edit form (`gate_r3.rs:113-114`, `:181-185`; `gate_r5.rs:648`): a first line `// RULING (the coordinator, <date +%F>; <source>)`, then one `// was: <old line>` per replaced line, then the new lines. The existing lines say "Friday"; yours never name a seat. No other byte of any gate file changes.
NEW>>>

### REPLACE 4 (FORBIDDEN: the Cargo exception as ruled, with its place)
<<<OLD
every Cargo file (`Cargo.toml` root, `Cargo.lock`, `crates/coagent-audit/Cargo.toml` unless FR-1 rules otherwise);
OLD>>>
<<<NEW
every Cargo file (`Cargo.toml` root, `Cargo.lock`, and `crates/coagent-audit/Cargo.toml` except, by FR-1, `[[test]]` stanzas inserted after `name = "ae5_email"` (`:137`) and before the blank line above `[lints]` (`:138-139`): one comment line above the group, then per file `[[test]]` and `name = "aun_<x>"`, no `path`, no other key; nothing else in that file);
NEW>>>

### REPLACE 5 (protected list: the two ruled gate hunks and the Cargo stanzas are checked as such)
<<<OLD
Also: every other existing file under `tests/` blob-equal except as a ruling names it; `crates/coagent-audit/Cargo.toml` 67facec9…8125b (unless FR-1);
OLD>>>
<<<NEW
Also: every other existing file under `tests/` blob-equal except `tests/a3_props.rs` (T7's one arm) and `tests/fix_qam1_seat.rs` (T5's rename); `gate_r3.rs` and `gate_r5.rs` are protected EXCEPT their one ruled hunk each: the check runs `git diff <base> HEAD -- <file>` and requires exactly that hunk (the RULING line, the `was:` lines, the new lines) and nothing else, and quotes both sha256 values; `crates/coagent-audit/Cargo.toml` 67facec9…8125b at base, and at the head the base file with only the FR-1 lines inserted (by program: head minus the inserted lines equals base);
NEW>>>

### REPLACE 6 (R1: union of the two strippings, so no base mask is lost; second reader's finding 3)
<<<OLD
MUST STAY: every output with no invisible character byte-equal to the base (the differential's main class);
OLD>>>
<<<NEW
UNION RULE: the ranges masked are the union of `find` on the text stripped of TODAY's set (`redact.rs:57-58`) and `find` on the text stripped of the widened set, each mapped back to the original's offsets. Why: removing a character joins its neighbours, and rules that need a non-letter byte before a token then miss it. Example: `x\u{2066}AKIAIOSFODNN7EXAMPLE` is masked at the base (the run starts after U+2066, `:574-577`). With U+2066 removed, `xAKIA…` skips the prefix (`:575`) and is under `LONG_TOKEN_MIN` (`:207`). Two passes, still linear. MUST STAY: every output with no invisible character byte-equal to the base (the differential's main class); for EVERY input, no byte the base masked is shown at the head (R-table rows `x\u{2066}AKIAIOSFODNN7EXAMPLE`, `x\u{2066}Bearer hunter2pwhunter2pw`, `g\u{2066}9f86d081884c7d65` masked);
NEW>>>

### REPLACE 7 (R2: keep every base mask; exclude a closed list of ordinary words instead of narrowing the match)
<<<OLD
Do: `pass` counts only as a whole part or at the start of a part followed by `w`, `phrase`, `code` (a part = a run split at `_`, `-`, `.`, a quote, a lower-to-upper case change, or a digit boundary; the seat proposes the exact split and quotes it); `pw` only as a whole part or `pwd`. Every other entry stays a substring (so `apikey`, `authtoken`, `mysecret` stay masked).
OLD>>>
<<<NEW
Do: `pass` and `pw` stay substrings as today, EXCEPT inside a part that is exactly one of a closed list of ordinary words: `compass`, `encompass`, `bypass`, `surpass`, `trespass`, `overpass`, `underpass`, `passenger`, `passengers`, `passage`, `passages`, `passive`, `upward`, `upwards`. A part is a run split at `_`, `-`, `.`, a quote, a lower-to-upper case change or a digit boundary; the seat quotes the exact split. A part on the list does not count; every other part is matched as today. Why: narrowing the match itself to whole parts (the earlier form of this item) shows `dbpass=…`, `smtppass: …`, `rootpw: …`, `adminpw=…`, which the base masks (`redact.rs:393-397`, `:473-474`). Every other entry stays a substring (so `apikey`, `authtoken`, `mysecret` stay masked). The seat may add a word to the list only with a STATUS row showing every R-table "still masked" row still masked (as FR-13).
NEW>>>

### REPLACE 8 (R4: the grid test that would have caught BACKLOG `:1487`, and the excluded-byte controls)
<<<OLD
**R4. A flag may start after any byte that is not an ASCII letter or digit, `-`, `_`, `.` or `/`** (the scanner's fixed rule, `BACKLOG.md:1490`). Code: `redact.rs:491`. MUST STAY: R-table R4 "kept" rows. Red: `flag_after_space_only`.
OLD>>>
<<<NEW
**R4. A flag may start after any byte that is not an ASCII letter or digit, `-`, `_`, `.` or `/`** (the scanner's fixed rule, `BACKLOG.md:1490`). Code: `redact.rs:491`. MUST STAY: R-table R4 "kept" rows. GRID TEST (`tests/aun_flag_wrappers.rs`; the entry's figure "126 of the check's 240 wrapped cases" came from a grid, so five samples do not pin it): every wrapper byte of ``"'`([{<=,;:!|&*`` and one non-ASCII character (U+201C) before each flag form (`--password hunter2pw`, `-token hunter2pw`, `--user u:hunter2pw`, `-u u:hunter2pw`, and on a `mysql` line `-phunter2pw`, on an `sshpass` line `-p hunter2pw`): the secret absent from `preview` and `redact`, count printed (at the base the seat quotes how many leak). Controls in the same test: each excluded byte (`a`, `7`, `-`, `_`, `.`, `/`) before the same forms gives the base's output byte for byte. The "after" cells are exact outputs, since `value_range` takes a closing `)`, `]` or backtick into the mask (`redact.rs:426-432`). Red: `flag_after_space_only` (on the grid test).
NEW>>>

### REPLACE 9 (R6: the multi-line netrc form, the htpasswd `-n` form and case, and `IDENTIFIED … BY`)
<<<OLD
(b) the value after the bare word `password` on a line whose earlier text holds the word `machine` (netrc); (c) a single- or double-quoted value directly after the word `PASSWORD` or the words `IDENTIFIED BY` (case-insensitive, spaces between); (d) on a line holding the word `htpasswd` and a flag containing `b`, the third non-flag token after the command.
OLD>>>
<<<NEW
(b) the token after the bare word `password` when the same line holds the word `machine` or `default` (netrc), or when the line, after blanks, starts with `password` and the nearest earlier non-blank line starts, after blanks, with `machine`, `default`, `login` or `account` (the multi-line netrc form: `machine h` / `login u` / `password x`); (c) a single- or double-quoted value directly after the word `PASSWORD` (optionally after `(`), or the first quoted value after the word `BY` that follows the word `IDENTIFIED` on the same line (covers `IDENTIFIED WITH <plugin> BY '<x>'`) (case-insensitive, spaces between); (d) on a line holding the word `htpasswd` and a flag cluster containing a LOWER-CASE `b` (upper-case `B` is bcrypt, not batch): the last non-flag token when the clusters hold `n` and there are two (`htpasswd -nb user x`, `-nbB`), otherwise the third non-flag token (`htpasswd -b file user x`).
NEW>>>

### REPLACE 10 (R6 and every new rule: a per-line cache and a timing test with the pinned bound)
<<<OLD
Linear (one pass, the line index `nl` as `:224-226`).
OLD>>>
<<<NEW
Linear: one pass with the line index `nl` (`:224-226`), and each line examined at most once per rule (a per-line cache as `line_has_p_cmd`, `:488`, `:514-527`; never a scan back to the line start per trigger word, which is quadratic on a 64 KiB line of repeated `password` words). TIMING TEST (`tests/aun_redact_time.rs`, `#[ignore]`, release, run at base and head, both quoted): for each unit `password `, `machine x password y `, `PASSWORD '' `, `IDENTIFIED BY '' `, `htpasswd -nb a b `, `docker login -p x `, `(--password x) `, `a\u{2066}`, `a\u{200D}`, and one line of 64 KiB plus 4 KiB with no whitespace (R7), redact at 64, 128 and 256 KiB and assert `b / a < 8.0` (the bound the earlier lanes pinned: `gate_attacks.rs:640`, `ae_email.rs:647`).
NEW>>>

### REPLACE 11 (R7: cut at a separator, and blank the preview when the window has none)
<<<OLD
Do: when `raw` is longer than the window, cut back to just after the last ASCII whitespace inside the window (if none, keep today's cut); correct the constant's comment to say what is true.
OLD>>>
<<<NEW
Do: when `raw` is longer than the window, cut back to just after the last byte inside the window that is ASCII whitespace or one of ``"'`,;()[]{}<>``. If there is none, the preview is `MASK` alone (an input over the window with no separator in its first 64 KiB is one run; today's cut leaks its tail, `BACKLOG.md:1851`). Correct the constant's comment to say what is true. R-table adds the row: 65,522 bytes of `a1a1…`, then `,ghp_16C7e42F2…` (no whitespace): today the tail is shown, after no byte of it is.
NEW>>>

### REPLACE 12 (R-table: rows that must stay masked, new over-masks and stated misses)
<<<OLD
| R-OUT | git SHA, sha256 sum, UUID (`gate_r2.rs:671-673`); 12-digit hex `key 9f86d081884c` (`:717`); homoglyph `p\u{0430}ssword=` (`:711`) | as today | as today (stated, not changed) |
OLD>>>
<<<NEW
| R1 | `x\u{2066}AKIAIOSFODNN7EXAMPLE`, `x\u{2066}Bearer hunter2pwhunter2pw`, `g\u{2066}9f86d081884c7d65` | masked | still masked (UNION RULE) |
| R2 | `dbpass=hunter2pw`, `smtppass: hunter2pw`, `rootpw: hunter2pw`, `adminpw=hunter2pw`, `userpass: hunter2pw` | masked | still masked |
| R4 | `"--password" "hunter2pw"`, `["--password","hunter2pw"]` | kept | kept (stated miss; FR-R4b) |
| R5 | `SSH_KEY_PATH=/home/x/.ssh/id_rsa`, `GOOGLE_APPLICATION_CREDENTIALS=/etc/gcp.json` | kept | value masked (a stated new over-mask) |
| R6 | `machine host\n  login bob\n  password hunter2pw`, `htpasswd -nbB bob hunter2pw`, `CREATE USER x IDENTIFIED WITH caching_sha2_password BY 'hunter2pw'` | kept | masked |
| R6 | `htpasswd -B -c .htpasswd bob` | kept | kept |
| R7 | 65,522 bytes of `a1a1…`, then `,ghp_16C7e42F2…` | tail of the token in the preview | no byte of it in the preview |
| R-OUT | git SHA, sha256 sum, UUID (`gate_r2.rs:671-673`); 12-digit hex `key 9f86d081884c` (`:717`); homoglyph `p\u{0430}ssword=` (`:711`) | as today | as today (stated, not changed) |
NEW>>>

### REPLACE 13 (F3: the protected gate pin, the fourth path, and the consequence stated)
<<<OLD
**F3 (only if FR-4 = IN). The same on the evidence paths.** `store_evidence` `:1147-1200`; callers `:1761`, `:1868`, `:1993`. Do: a failed evidence write returns the evidence (`Fork` for `receive`/`receive_head`; the found list for `receive_heads_seen`), `self.evidence` unchanged. Red: `evidence_store_error_answered`.
OLD>>>
<<<NEW
**F3 (FR-4 = IN, with the gate edit G-1). The same on the evidence paths.** `store_evidence` `:1147-1200`; callers `:1761`, `:1868`, `:1993`; and `receive_heads_seen`'s slot write `:2034` (`self.write(k, &r)?`), which today drops a non-empty `found` list although every refusal above it returns it through `refuse` (`:1995-2004`). Do: a failed evidence write returns the evidence (`Fork` for `receive`/`receive_head`; the found list for `receive_heads_seen`), `self.evidence` unchanged. At `:2034`, a failed slot write with `found` non-empty answers `refuse(e, found)`, with `hs_slots` unchanged; with `found` empty the answer stays `Store`. The protected `gate_r5.rs:977-979` pins `Store` for this exact input (`refused_same`, `:900`); it is edited ONLY as G-1 in the RULED block, and no other existing assertion is touched (any other that fails: `STOP Q3`). Docs: `docs/AUDIT.md` states the consequence in one sentence. A failed evidence or conflict write is answered `Fork` and nothing is stored, so the caller no longer learns that the write failed, and the evidence reaches the fixed part when the same conflict comes again (the public `AuditError` cannot carry both answers in this lane). Red: `evidence_store_error_answered` (it also turns G-1's edited lines red: quote both).
NEW>>>

### REPLACE 14 (the red rule for T items applies to the guards only)
<<<OLD
The T items are tests of existing behaviour: a test you cannot show red by a planted scratch copy (`coagent/tools/tmp/aun/<6 hex>/`, its first panic line in STATUS, the copy and its `diff` kept) is `STOP Q<n>`.
OLD>>>
<<<NEW
T2, T4, T6, T8 and T9 are tests of existing behaviour: a test you cannot show red by a planted scratch copy (`coagent/tools/tmp/aun/<6 hex>/`, its first panic line in STATUS, the copy and its `diff` kept) is `STOP Q<n>`. T3 (a panic made a `break` in a release-only measurement), T5 (a rename) and T7 (an arm no input reaches: `a3_props` stores no Segment record, `BACKLOG.md:830`) are not guards; no red is owed for them, and STATUS says so.
NEW>>>

### REPLACE 15 (red-row evidence: labels, not samples; how the script matches)
<<<OLD
Each row's evidence names the sample and the kind ("secret shown: <sample>", "ordinary text changed: <sample>"), so an over-mask of the same sample does not satisfy a miss row (the email checks' N2-1/L3-6 lesson).
OLD>>>
<<<NEW
Each row's evidence is a LABEL with the item and the kind (`AUN-R4: secret shown: backtick flag`, `AUN-R2: ordinary text changed: compass`), as the AE rows do (`scripts/red-controls-audit.sh:255-274`), so an over-mask of the same sample does not satisfy a miss row (the email checks' N2-1/L3-6 lesson). Never the raw sample. Rows are double-quoted bash strings split on `|` (`:22-275`, `:280`), so a backtick or `$` in the evidence is expanded by bash and an empty or short evidence matches any failure; no `|`, backtick, `$` or unescaped `"` in any field. The test's panic message must carry the label within the 12 lines after `panicked at` (`:285`, `grep -A12`), so a table test leads its message with the failing rows' labels. The test field is the full path that `--exact` matches (`:282`): the bare function name for a top-level test in an `aun_*` file.
NEW>>>

### REPLACE 16 (the differential checks direction, not only class)
<<<OLD
R7 (input over the window). **0 unattributed.**
OLD>>>
<<<NEW
R7 (input over the window). **0 unattributed.** DIRECTION RULE: each difference is classed MASK-MORE (a byte shown at the base is masked at the head) or KEEP-MORE (a byte masked at the base is shown at the head). KEEP-MORE is allowed only for three things: R1 (an invisible character kept outside a mask, FR-3), R2 (a value whose name's part is on R2's closed list) and R3 (a spaced `-p` value on a `mysql`/`mariadb` line). Every other KEEP-MORE byte is a failure, even when the input is in an item's class. PL-4 (planted: R1 without the UNION RULE, matching only on the widened strip) must FAIL through this rule on `x\u{2066}AKIAIOSFODNN7EXAMPLE`.
NEW>>>

### REPLACE 17 (define the two tags the draft uses)
<<<OLD
"<source> says" = a plan, STATUS or verdict line the drafter did not re-check at main.
OLD>>>
<<<NEW
"<source> says" = a plan, STATUS or verdict line the drafter did not re-check at main. [CF] = a figure copied from a named earlier brief or STATUS, not re-run. [REASONED] = argued from code and history read at `d3f9f3f`, not run.
NEW>>>

### REPLACE 18 (stop bound: a third red-script run is a stop, as in the model)
<<<OLD
the red script whole at most twice (Final, and once more only if a byte under `crates/` changes after it starts).
OLD>>>
<<<NEW
the red script whole at most twice (Final, and once more only if a byte under `crates/` changes after it starts; a third is `STOP Q<n>`).
NEW>>>

### REPLACE 19 (the model's standing clauses the paraphrase dropped)
<<<OLD
Nothing written into the repository names a seat, machine, person, drive or path outside the repository.
OLD>>>
<<<NEW
Nothing written into the repository names a seat, machine, person, drive or path outside the repository. Also from GATE-BIND §5 and §6, each still binding here: words written into the repository say what was measured and no more, with no "never", "every", "only" or "always" unless a row covers the whole space it speaks of ("measured on these shapes" otherwise); committed words never carry a Claude Code session id, `tool_use_id` or `_meta` value, and test ids are generated at run time; the comparer and classifiers of §7 are yours, written from this brief, never ported from the code, and a rule found wrong after a run may be corrected ONCE (Python only, on outputs already made) together with a must-fire control for that rule; a second fault in the same rule is `STOP Q<n>`.
NEW>>>

### REPLACE 20 (PARALLEL SEATS, which the model has and the draft lacks)
<<<OLD
## 7. Invariants and the differential (the check re-runs each)
OLD>>>
<<<NEW
## PARALLEL SEATS (other seats of this project build now; none of their ground is yours)
- ROSTER-NOTES: `crates/coagent-roster/**` (FORBIDDEN to you); no public signature changes there this round. T2 reads that crate's public constants at your cut. If `origin/main`'s `crates/coagent-roster` tree differs from your cut's when the coordinator sends the merge-in addendum, T2 is re-measured there, not by you now.
- SCANNER-WIRE: the daemon's `gate.rs`; it holds the root `Cargo.lock`. You never write `Cargo.lock` (FR-1's stanzas do not change it: `git diff <base> HEAD -- Cargo.lock` empty, with the control of §7).
- Others build outside these crates. Shared: the heavy-run counter, and `BACKLOG.md` and `docs/M0-OUTCOMES.md` on different branches (append only; the coordinator's merge-in addendum settles them after your check). You write nothing in `CLARIFICATIONS.md`. The seats share no mailbox; each reads only its own brief, by its file name, and its own STATUS file. A `coagentd`, relay or test process you did not start is never yours to stop.

## 7. Invariants and the differential (the check re-runs each)
NEW>>>

### REPLACE 21 (the coordinator's rulings, written in)
<<<OLD
## OWNER items (out of this lane; each with the safe default the lane builds behind)
OLD>>>
<<<NEW
## RULED BY THE COORDINATOR (2026-12-11; on the drafter's thirteen points and the second reader's findings; nothing below is a measurement of the coordinator's)
1. **FR-1 (a).** `[[test]]` stanzas may be added to `crates/coagent-audit/Cargo.toml` and nothing else in it, at the place section 2's FORBIDDEN list names.
2. **FR-2 (a).** Private functions only; no public item added (the §7 `pub` check lists 0 additions). Prefix `aun_`, scratch `aun`.
3. **FR-3 (b), as written.** Kept outside a mask: U+200C-200F, U+FE00-FE0F, U+034F. Dropped: the rest of the stripped set, including U+E0100-E01EF (the draft's list named neither). Matching always runs on the text with all of them removed (R1, UNION RULE).
4. **FR-4 (a): IN as item F3, with G-1.** G-1 is the one edit in `tests/gate_r5.rs`: its lines `:977-979` (`refused_same(&w, &mut v, &f, "fork evidence", |v| {` / `v.receive(&w.ids[V], a2.event(1).unwrap(), t(12))` / `});`) become, in the form of section 2: a RULING line naming design 07 §1.7 step 3; three `// was:` lines; then the same call made with `f.put` set true and reset, its answer asserted `matches!(r, Err(AuditError::Receive(_)))` (the pattern `:981` already uses), and `snap(&w, &v)` before and after asserted equal, with the label `fork evidence:` in both messages. Nothing else in the file changes. If `snap`'s value does not compare with `==`, `STOP Q<n>`; do not add a helper to the gate file.
5. **FR-5 (b): closed as accepted.** One BACKLOG line under `:510`; `gate_r5.rs:638-647` untouched; T9 carries the true figure.
6. **FR-6 (a): the one edit at `gate_r3.rs:404-407`.** The three lines `let seq = pa` / `.record(&w.ids[p], input("x.y", &big_s, &big_f), t(k))` / `.unwrap();` become `let Ok(seq) = pa.record(&w.ids[p], input("x.y", &big_s, &big_f), t(k)) else { break; };`, in the form of section 2 (RULING line naming the BACKLOG entry "One release-only gate measurement no longer runs to its end", three `// was:` lines). The test stays `#[ignore]`; the seat runs it once in release at the head and quotes its last line.
7. **FR-7 (a): the rename and the one arm.** T5: rename the pin with `docs/AUDIT.md:848` and one BACKLOG line (the one allowed exception to "no test function removed", shown as one removed and one added name in the `--list` difference). T7: allowed, at the crate's `budget::SEGMENT_SLOT_MAX` (`budget.rs:62`, 16,384).
8. **FR-8.** No gate file is edited for the new tests; T9 is new files only.
9. **FR-9.** D1 (b): F1 only, which closes the refused-early-event half; the rest stays recorded. D2 (c): accepted as designed, plus one BACKLOG line pointing the daemon and roster lanes at option (b). D3 (a): closed by the history argument. The second reader checked it (`git merge-base --is-ancestor 0155456` rc 0 for `1135e11` and `83e4d55`). The only on-disk `impl Store for` of the audit trait is `AuditDir` (`coagent-audit-host/src/dir.rs:294`); the daemon's `FileStore` implements the daemon's own trait (`crates/coagent-daemon/src/store.rs:560`). Every earlier `impl` is `MemStore` or a test store. Neither `session.rs` nor `budget.rs` has changed since `1135e11`. Add the `docs/AUDIT.md` "Restart" sentence of option (a) and the BACKLOG line. D4 (a): "no", as built; close it with a records line. D5 (c): left open, with one line naming it a `Store`-trait item for a later round.
10. **FR-10 (a).** The email notes are OUT.
11. **FR-11 (a).** The one appended line under `BACKLOG.md:385`.
12. **FR-12 (a).** A base run of the red script is not owed; Item 0 (3) counts rows by program.
13. **FR-13, as written.** The word lists stand; the seat may add a word only with a STATUS row showing every R-table "kept" row still kept. The rule shapes of R2 and R6 are as section 3 now writes them.
**OWNER items O-1 to O-3:** listed for the owner at their defaults; nothing is built for them.

## OWNER items (out of this lane; each with the safe default the lane builds behind)
NEW>>>

## NOT READ / NOT ESTABLISHED
- NOT READ:
  - `redact.rs:680-1069` (the email rule and its doc comment) beyond the R1 interaction.
  - `session.rs` outside `:700-712`, `:1010-1040`, `:1135-1205`, `:1495-1530`, `:1715-1910`, `:1960-2042`.
  - `received.rs`, `chain.rs`, `bundle.rs`, `store.rs`.
  - Every test file except: `gate_r5.rs:860-1000`, `:636-648`; `gate_r3.rs:110-114`, `:179-186`, `:400-408`, `:540-575`; `gate_attacks.rs:566-680`; `gate_r2.rs:666-775`; `redaction.rs:120-155`; `a3_props.rs:66-78`; `fix_qam1_seat.rs:706-709`; `a5_all_or_nothing.rs:151-185`; `fix_r5m2_roster_check_first.rs:370-470`, `:690-905`, `:980-1010`; `gate_r5_wrapper.rs:1-8`; the host tests `fix2.rs:170-300`, `guards.rs:240-270`, `restart_table.rs:120-150`, `stop_anywhere.rs:180-250`; and `grep` hits elsewhere.
  - `host.rs` outside `:540-566`, `:1210-1290`, `:1665-1700`; `dir.rs` outside `:255-370`; the daemon's `audit.rs` outside `:220-300` and `grep` hits.
  - Notes 07, 10, 25, 26, 33.
  - `CLARIFICATIONS.md`; the STATUS files and check verdicts the draft cites.
  - The GATE-BIND model outside `:158-236`.
  - The draft's section 0 email-notes paragraph was read but not checked against the verdicts.
- NOT ESTABLISHED:
  - Findings 2, 3, 8 and 9 are [REASONED] from code read, not run (the reader runs no build). The seat's Item 0 (5) run is where they are measured.
  - Whether any generated property in the `ae*` or `redaction.rs` files pins output that R1's kept characters change.
  - Whether `snap` in `gate_r5.rs` compares with `==` (G-1 says STOP if not).
  - Whether the host's own property tests (`property.rs`, StopWhen) compare answers on a stopped conflict write.
  - How mysql/mariadb read a spaced `-p` in every version (the drafter's R3 premise; the reader's knowledge agrees, not checked against a manual).
  - Whether the remote-tracking refs held locally are current (no fetch is allowed). D3's check covers main's ancestry and those refs only.
- Shell note: the reader saved one read-only copy of `redact.rs` at the base (`git show` output) in its session scratchpad to read it whole; nothing else was written outside this file.
