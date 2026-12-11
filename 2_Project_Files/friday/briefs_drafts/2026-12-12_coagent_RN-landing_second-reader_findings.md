SEND WITH THESE CHANGES (23)

RELAY-NOTES ADDENDUM-3 landing order, second read, 2026-12-12 05:58–06:11 AEDT. Final: `/private/tmp/claude-501/s/781215656901/scratchpad/rn/RN_landing_order_FINAL.md` (232 lines, 46 468 B, 46 `[SR]` marks, `SENT-TIME` in 1 place: line 1, the only place the candidate gave a time of issue). No open mark remains except `SENT-TIME` (grep for the candidate's mark text and `<HH:MM>`: 0 in the FINAL, 12 in the candidate). Working files: `/private/tmp/claude-501/s/781215656901/scratchpad/rn/sr/`. Read verbs only in the project repository (`ls-remote`, `rev-parse`, `cat-file`, `merge-base`, `diff`, `show`, `log`, `ls-tree`). I wrote git objects only into my own bare repository `sr/t.git`, which reads the project's objects through an alternates file. Nothing was built and no cargo ran.

## Reads, with times
- `ls-remote` at 05:58:08–11 gave main = link-ui = `00afbf1ecdbfdbcc724b1d90017677d34e330bb3` and relay-notes = `ec3e8ac026e0ddb733ca7cf1b93286ec5f3956d6`. The same at 06:10:55.
- `merge-base H N` = `d3f9f3f…`. `rev-list D..H` = 5, each with one parent. `D..N` = 25.
- `cat-file -t 00afbf1` from `<wt>` gives `commit`. `<wt>`'s common dir is `<repo>/.git`, so the seat reaches `N` **without a fetch**.
- `<wt>` HEAD = `H`, on branch `relay-notes`.
- The repository has no hooks and no `merge.conflictStyle`, rerere or merge config. There is no user gitconfig. The system gitconfig sets only credential and defaultBranch.
- `.gitattributes` is `* text=auto eol=lf`.
- At 06:03:27:
  - `B` and `CS` are absent. No name containing `rnm` is in `/private/tmp` or `coagent/tools/tmp` (control: `qr2n` found in each).
  - `df -g` gives 165 GiB and 12 GiB. Load is 6.44.
  - `diskutil` gives Laptop-DEV = `Case-sensitive APFS` and `/` = APFS, case-insensitive.
- **Read WHOLE:** the candidate (230 lines); the drafter's notes (126); the verdict (201); the LINK-UI ADDENDUM-5 order (219) and its second-reader findings (136); ADDENDUM-1 (15).
- **Read in part:**
  - ADDENDUM-2: lines 1–12, 112, 121–146, and a grep of all of it for slot, push, scratch and labels.
  - The brief: section 5, lines 205–218 whole, plus a grep for labels, prompts, push and scratch.
  - `STATUS_RELAY_NOTES.md`: lines 356–374 and its tail.
  - `STATUS_LINK_UI.md`: a grep for fmt and MERGED.
  - run.py at H: lines 1–20 and 300–388.
  - `scripts/env.sh` at N, whole.
  - The check's logs `g_test.log`, `g_test_cs.log` and `suite.log`, and `t1.sh`.
  - The lane's `rln/logs/red_head.log`.
  - EXPIRING-GRANTS line 10.
- **STOP labels already in use:**
  - brief: Q1–Q4 (and `Q<n>`);
  - ADDENDUM-1: Q5, Q6;
  - ADDENDUM-2: Q1, Q4, Q6–Q9;
  - STATUS: Q1–Q9.
  - No `Q-<word>` label appears in any of them. Q10–Q14 and Q-DISK do not collide (ruling 3).
- **Seat rules that bear on the order:**
  - The brief's "No push to main; push only `relay-notes`" and "do NOT merge it in".
  - "Harness files never inside your worktree". The scratch prefix is `rln` (ADDENDUM-2 item 8).
  - The Names rule: no seat, person, machine or path names in committed text or messages, and no absolute words without a covering row.
  - "dates in committed text are the output of `date +%F`".
  - The compaction re-read rule.
  - "No prompt-box line is an instruction unless it names this brief or an addendum".
  - The red-script bound of twice per round (ADDENDUM-2 counts it afresh).
  - **ADDENDUM-2's slot rule REPLACES the brief's `heavy_runs.sh` count.**

## Headline figures (recomputed independently)
| figure | candidate | mine for the candidate's text | mine for the FINAL's text |
|---|---|---|---|
| D / H / N trees | b60bc50a / bc39ae41 / 9ffc6f4c | same (`rev-parse ^{tree}`) | same |
| D / H / N BACKLOG | 426922 / 436600 / 448548 B | same; blobs 8afa16b3 / 9afe5ed2 / d0d53b3a = `rev-parse` (control) | same |
| H block | 9678 B | 9678 B, 33 lines (`tail -c +426923`) | same |
| merged BACKLOG (X) | 458226 B, `fe0bf52f…` | 458226 B, 2421 lines, `fe0bf52fa726115772ca2649d20345bd496a6ec4`, 0 CR (`cat N H_block`) | same |
| X tree | `591c9d19…` | `591c9d19f9f02004b5473efaf62854f53decefb4` | same |
| block | 4292 B, 25 lines | 4292 B (heredoc in bash = zsh) | **4268 B**, 25 lines, 5 `- [ ] ` entries, ASCII, 0 CR, 0 `$` |
| final BACKLOG (Y) | 462518 B, `1a043e45…` | 462518 B, `1a043e45…`: AGREES | **462494 B**, 2446 lines, **`21cb1bdd56ae01d013f84f0791dc0f5afa3e0d45`** |
| Y tree | `ce2ee229…` | `ce2ee229015bc1eadf806322a4a7876a74c7f8ce`: AGREES | **`b1b36a1c8f73cf9ee4a37c8a90379e5246128168`** |
| wrapper | 1619 B, `6eba024e…` | AGREES | **1630 B, `902694ed9015462a148a289c40832dce53a0d925`** (adds `home $HOME` to the `==` line) |
| gate | 554 B, `ac04a598…` | AGREES | unchanged (byte-equal) |

**How I computed them. This is a third method; the drafter used Python and an index.**
1. In `sr/t.git` I ran `git merge-tree --write-tree --name-only H N`. Result: rc 1, tree `04caf516…`, the single path `BACKLOG.md`, and `CONFLICT (content): Merge conflict in BACKLOG.md`.
2. I built the resolved blob with `tail -c` and `cat` and wrote it with `hash-object -w` into `t.git` only.
3. X = `mktree` of the merge-tree root listing with the BACKLOG entry replaced.
4. Y = the same with the final blob.
5. Controls:
   - `mktree` of N's root listing gives `9ffc6f4c…`.
   - The candidate's own block through the same builder gives `ce2ee229…`, so I reproduce the drafter's head.
6. Further checks on Y:
   - Y ≠ X in `BACKLOG.md` alone.
   - `diff-tree N Y` equals `D..H` (9 paths) and `diff-tree H Y` equals `D..N` (51 paths).
   - Y has 1607 entries: 1604 blobs and 3 links.
   - `crates/coagent-relay` = `254e78d0…` and `crates/coagent-cli` = `d38a1254…`, the same as at H.
   - The `Cargo.lock` sha256 is `cd92a00c…` at D, H and N.

**The heredocs.** `sr/hd.py` takes every `~~~` pair from the file by program. The fences are at lines 70/98, 112/146 and 147/159 in the FINAL. For each pair it:
- checks that the first line is `cat >|>> … <<'DELIM'` and the last line is the delimiter;
- checks that no body line equals the delimiter;
- rewrites the target to a scratch path (the `>>` case is seeded with my X file);
- runs the command in `bash` (3.2.57) and in `zsh -f`.

Both shells wrote identical bytes, with the figures above. `bash -n` passes on both scripts. I ran this again after my last edit: the outputs are byte-stable.

## The changes (numbered; HIGH / MEDIUM / LOW; source)
1. **HIGH (ruling 10; candidate 4c).** "A line that is not a run of yours still going: … stop it by its pid" told the seat to kill processes that are **not** its own. The FINAL says:
   - every line that `pgrep -fl '/private/tmp/rnm-ec3e8a[c]'` prints is the seat's own, because `B` did not exist before 2b;
   - its pid is recorded by quoting it in STATUS;
   - the seat stops only those pids, never by name and never a pid `pgrep` did not print;
   - this is a Note.
2. **HIGH (attack d, ruling 7; candidate T5).** If fmt itself failed and printed no `Diff in` line, "every `Diff in` line naming another path" held vacuously. The `B/n` fmt would then fail the same way, "the same set" (both empty) would follow, and **R1 would pass for fmt on a failed run**. Also, "a different set: STOP" contradicted ruling 7 ("never a STOP").
   - FINAL T4: a `Diff in` line on one of the lane's 8 code paths (listed by name from `D..H`) gives STOP.
   - FINAL T5: needs **at least one** `Diff in` line, every one on a path the lane does not own. It is a Note with the lines quoted. The `B/n` comparison is dropped.
   - FINAL T7: an fmt failure that T4 and T5 do not cover gives STOP.
3. **MEDIUM (ruling 6; 3c and 2d).**
   - The candidate's Y message held the seat's name `RELAY-NOTES`. My scan found the hit, and the control fired. The new message is `BACKLOG: open entries from the second independent check (GO WITH NOTES at ec3e8ac) and three owner-facing items` (scan: 0 hits).
   - Git's default merge message `Merge commit '…' into relay-notes` names the branch, which is the seat's own name (scan: 1 hit). 2d now commits with `-m 'Merge main (00afbf1) into the lane; BACKLOG.md resolved as main file first, then the bytes the lane appended'` (0 hits) and quotes `log -1 --format=%B`.
   - How I checked: `sr/` Python over each message with needles given on the command line: owner name parts, login, `hostname -s`, ComputerName, volume names, the three coordinator names, seat and lane names, path roots, `@`, and the mail and client words. The control file hits 4.
4. **MEDIUM (ADDENDUM-2 lines 4 and 139; candidate lines 3 and 4c).** The candidate made `heavy_runs.sh` a gate ("start at 0, 1 or 2; at 3 or more wait"). ADDENDUM-2 **replaced** that count with the slot rule, and the order itself says ADDENDUM-2 stands. Line 3 asked for "the heavy-job count".
   - The FINAL applies the slot rule through the gate.
   - STATUS carries the gate's load reads, and each `GATE WAIT` is written to STATUS (ADDENDUM-2: "write each wait").
   - §1 states this.
5. **MEDIUM (ruling 12; candidate T6).** The candidate re-ran only reds "that could be timing or a free port". The FINAL:
   - defines a red (a `FAILED` test, a `test result: FAILED` line, or an R3 row not beginning `[RED `);
   - says no red here is explained by the merge, because the two crates' trees equal H's and main changes nothing they build;
   - gives every red ONE whole re-run, read in place of the first;
   - makes a red again a STOP with no push.
6. **MEDIUM (attack d; R2).** "each `ok` (not SKIPPED)" fails a literal reading. In `g_test_cs.log` the `ok` of `a_leftover_of_another…` and `a_start_through_a_link…` stands on its own line (lines 18 and 25), after the kind line. A literal check would STOP falsely under T8. The FINAL says so and counts SKIPPED instead: R1 4 and R2 1 (the non-UTF-8 test), from `g_test.log`, `suite.log` and `g_test_cs.log`.
7. **MEDIUM (binding: anything under test is built from the final tree).** The candidate tied only R1's `Compiling` lines to `B/y`. The FINAL adds:
   - every `Running` line of R1 (24) and R2 (1) names `(/private/tmp/rnm-ec3e8ac/ty/`; the check's logs show 24/24 and 1/1 under its target;
   - a full `== mode … home … start` line for each run;
   - `command -v cargo` under `coagent/tools/cargo/bin/` (a symlink to rustup, present);
   - R3's `Cargo.lock` lines with the `c/` path that `shasum` prints.
   - T2 covers each of these.
8. **MEDIUM (ruling 4; entry 1).** The changes:
   - "in the same copy and the same target" is the lane's CLAIM (STATUS :372). The check measured only the copy and the source ([V:24], [V:98]), so the target clause is cut.
   - "another kind of file system" becomes "a case-insensitive folder" ([V:24], "on CI").
   - The row's arguments now include the filter, `the_public_matcher` (run.py at H, :310).
   - `:24` is added to the citation.
9. **MEDIUM (ruling 4 and brief section 5's absolute-words rule; entry 5).** The changes:
   - "skip unless `TMPDIR` is on a case-sensitive file system" spoke for every file system, but FAT, exFAT and network disks were not seen [V:184]. It now reads "skip when `TMPDIR` is on a case-insensitive file system".
   - "(on a case-insensitive file system the two spellings cannot be two files)" is reasoning not in the verdict. It becomes "by design, as the check records it" [V:7].
   - `:66` is added to the citation.
10. LOW (ruling 4; entries 3 and 4). "the coordinator's finding on its own fix order" becomes "the second check's finding on the coordinator's fix order". These are the check's findings, under its heading "Findings against the coordinator" [V:147].
    - Kept after checking: "left as the fix order said" (ADDENDUM-2 :112 says to leave README :40-42).
    - Kept after checking: the module-doc words of entry 3 (identity_file.rs :22-23 at H, verbatim).
    - Kept after checking: the README line numbers 40-42, 48 and 96-97 at H.
11. **MEDIUM (ruling 3; outcome table).** The changes:
    - A failing 2a read fell under both "STOP Q10" and the section head's "a git command of this step … STOP Q11". The head is now split: 2a goes to Q10, and 2b–2e go to Q11.
    - Step 3 had no catch-all, and 3b's put-back was unchecked. The FINAL adds both.
    - Q13 now also names 4a and 4b, and the labels sentence names where Q1–Q9 come from.
12. **MEDIUM (ruling 13; §7).** The candidate stated the clean-clone check's result ("ended `check.sh exit 1` …") and carried an open mark. The FINAL is neutral: "The coordinator's own clean-clone check of `ec3e8ac` is the coordinator's: it is not a step of this order, and you do nothing with it."
13. **MEDIUM (§1 overtakes).** Added: ADDENDUM-2 item 9 (no merge-in), its Final (push `relay-notes` only, and READY), item 8 (the `rln` prefix) and its slot rule's `STOP Q9`. Also added: the run.py-whole bound, counted afresh (R3 plus at most one re-run; a third run is Q13).
14. LOW (ruling 11). "remove nothing" is added to Q-DISK, to T1 and to the STOP rule. The CS cap is stated in §1 (51 200 KiB).
15. LOW. The marker count 3 changes from [DR] to [SR-G]. My merge-tree's conflicted file has markers at 2268, 2302 and 2424, and the conflict set is `BACKLOG.md` alone.
    - The merge message tag is gone (change 3). Main's `14a0cd6` showed git's default form.
    - Added: the resolution never reads the conflicted file. A diff3 base section, if a seat's config had one, would not change the 3-marker grep or the blob-built resolution.
16. LOW (ruling 1). `<HH:MM>` becomes `SENT-TIME` (1 place).
17. LOW. "row 10" becomes "line 10" of EXPIRING-GRANTS (the grant sits on file line 10).
18. LOW (ruling 8). The wrapper's `==` line now prints `home $HOME`, so every log shows HOME. This is why the wrapper's bytes and blob changed.
19. LOW. R3's expected `Cargo.lock` lines now carry the `/private/tmp/rnm-ec3e8ac/c/Cargo.lock` path that `shasum` prints.
20. LOW (ruling 9). A driver's exit or halt is never a result. After a halt the seat goes on by 4d; for example, T5's fmt Note continues by hand.
21. LOW (binding: git verbs). §1 lists the order's git verbs and says no fetch is needed.
22. LOW. The gate may be run in the background if a wait could outlast the tool's limit.
23. LOW. 2a and 4b record the second reader's reads and times.

## Outcome table walk (FINAL text; "->" = the one sentence that applies)
- **2a.** There are seven reads. Each has an "as named" result (-> 2b) and a named failure (-> Q10 or Q-DISK). Anything else -> section head Q10. A read that errors -> head Q10; it is no longer also Q11.
- **2b.** U = {BACKLOG.md} -> 2c. U holding any other path, alone or with BACKLOG -> Q11. No conflict and git commits -> 2e. `mkdir` or merge erroring otherwise -> head Q11.
- **2c.** Sizes and count as named -> 2d. Either not so -> Q11.
- **2d.** Proofs -> stage and commit. Any unlike -> Q11. The `%B` line unlike -> Q11. Commit erroring -> head Q11.
- **2e.** As named -> step 3. Otherwise -> Q11.
- **3a.** A hook refusal -> Q12. A copy slip -> 3b.
- **3b.** First unlike -> put back and redo. Second unlike, or a put-back not `fe0bf52f…` -> Q12. Other failures -> step-3 catch-all Q12.
- **3c.** Commit error -> catch-all Q12.
- **3d.** As named -> 4. Otherwise -> Q12.
- **4a.** Proofs -> 4b. First unlike -> rewrite. Second unlike -> Q13.
- **4b.** As named -> 4c. Unlike, including a CS that is not case-sensitive -> Q13. No run uses that CS.
- **4c.** The gate waits; there is no outcome until GATE OPEN. Then the floors (T1).
- **4d.** T1–T9 are ordered; the first that applies decides.
  - T4 and T5 split by "a lane path present" versus "≥1 Diff in, all non-lane". fmt≠0 with neither -> T7. T6 cannot fire on a re-run.
  - Within one run: exit lines all 0 but a figure off -> T8. A missing exit or end line -> T9. All pass -> next run. R3 passes -> T0 -> 5.
  - There is no double and no gap. A red in R1 that also has clippy≠0 -> T3 first, by order.
- **5.** As named -> 6. Otherwise -> Q14.
- **6.0–6.4.** Each step has one sentence for as-named and one for otherwise (Q14). 6.3 holds the read and the push in one step, with a moved main -> Q14 and no push. Unnamed failures -> Q14. 6.5 is written only after 6.4.
- **Guarded proofs before any push:**
  - X tree = `591c9d19…` (2e);
  - Y ≠ X in BACKLOG.md alone (3d);
  - every run, re-runs included, green (T0; 6's head sentence);
  - `ls-remote` main = N directly before the main push (6.3);
  - `relay-notes` is pushed first (6.2), then `main` by fast-forward (no force, no `+`, no rebase, no squash).
  - The residual path: 6.2 succeeds and 6.3 finds main moved. The lane branch is then at Y and main is untouched. That is acceptable.

## Exclusions (ruling 5), each checked
- **Flush-site write timeout [V:164, V:187]:** OPEN at H, `BACKLOG.md:2285` "- [ ] The relay's write timeout at the flush site has no test".
- **Unwiped TLS key [V:165]:** OPEN at N and at H, `:530` "- [ ] The relay's TLS key is not wiped from memory on drop" and `:794` "- [ ] `coagent_relay::TlsIdentity` and `IdentityBlob` do not wipe their key bytes on drop". Part Z is OPEN at H, `:2295`.
- **Check folders on the project drive [V:152]:** a finding against the coordinator.
- **Note 1 (lane figures LOOSE) [V:140-143]** and **the merge-readiness Note [V:122-129]:** neither is a BACKLOG entry nor a finding against the coordinator. Neither is a product gap either: every LOOSE figure was confirmed by a fresh run, and the merge Note is this order. They are kept excluded. See "Against the rulings".
- **Entry 5 is not a duplicate.** H's lane block has the opposite case closed (`[x]` "have not been run on a case-insensitive file system … RUN"). Nothing at H records that two tests skip there.

## Against the coordinator's rulings
- **Ruling 5:** Note 1 and the merge-readiness Note fail the letter of the rule (not an open entry, not a coordinator finding) but meet its stated purpose (no product gap left unrecorded). I kept them excluded. If Friday wants the letter, Note 1 becomes a sixth entry and every Y figure changes.
- **Ruling 6:** following it departs from LINK-UI's precedent (`14a0cd6` kept git's default `… into link-ui`). The block still says "RELAY-NOTES" as the lane's name, as the lane's own entries at H do (10+ lines). The check's Names scan of the lane passed with them [V:131-134]. If Friday reads the lane name as a seat name inside the block too, all five entries change.
- **Ruling 7:** "as LINK-UI" and "never a STOP" disagree. LINK-UI's T6 STOPped on a different `Diff in` set. I followed "never a STOP" and dropped the `B/n` comparison.
- **Ruling 10:** "recorded pid" is met by quoting `pgrep`'s pids in STATUS. The wrapper does not print its pid. Ownership rests on `B` being new at 2b.
- **Ruling 12:** "a red the merge does not explain" covers every red here, because the crates under test are byte-equal to H's. So every red gets the one re-run.
- **Brief rule "dates … are the output of `date +%F`":** "Discovered: 2026-12-12" is the discovery date [V:3], a fact. It is not today's date. It stays correct if the seat runs after midnight.
- **Naming:** if Friday saves this findings file beside the addendum under an `…RELAY-NOTES_ADDENDUM-3…` name, the seat's compaction rule ("every addendum beside it") may make it read the file. LINK-UI's precedent did the same.

## What I could NOT establish
- The seat's real merge. merge-tree runs the same ort merge of the same blobs with the same git (2.54.0, Apple Git-157), but the merge itself and the worktree's cleanliness (`status`) are not run.
- That the seat's own hooks or harness accept the 4.3 KB heredoc, and `commit -m` during a merge. The repository has no hooks.
- Every UNRUN literal: the wrapper with cargo, the gate under real load, `pgrep`, `du`, the drive file, and the CS-side probe. I ran only the case-insensitive side of the probe (it prints as expected) and the wrapper's lines up to `env.sh`.
- `rev-list --count N..Y` = 7 at the real X and Y (reasoned: 5 + 2).
- Whether root `cargo fmt --all` reports main's crates. LINK-UI's `fmt --all` from the app manifest on the same N tree exited 0 (`STATUS_LINK_UI.md:726`), which supports it.
- That `git archive | tar` writes the blobs byte for byte (eol=lf, 0 CR; reasoned; 4b's count and blob check it).
- Branch protection on `main`, and how long the load gate will wait (load was 6.4–8.9 during my read).
