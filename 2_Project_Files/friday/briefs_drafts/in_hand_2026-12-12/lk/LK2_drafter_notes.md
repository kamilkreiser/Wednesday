Drafter's notes for Friday: the QA-LINK-UI-2 pair (2026-12-12, read 02:47 to 03:20 AEDT). Built, ran and timed nothing; git read verbs only.

**Files** (save under `<bd>` as `2026-12-12_coagent_QA-LINK-UI-2_check_brief.md` and `…_QA-LINK-UI-2_AFTER-BLIND.md`: both files cite those names): `LK2_check_brief_candidate.md` (123 lines), `LK2_after_blind_candidate.md` (124 lines). Both RULED sections are DRAFT, with `<hh:mm>` left for you; the brief's line 3 also holds `<hh:mm>`.

**What I read:** the first pair whole (brief, AFTER-BLIND, its ADDENDUM-1, the second reader's findings); the DAEMON-LEFTOVERS check brief whole, its second reader's findings :1-66, its AFTER-BLIND by headings only; `<v1>` whole; the lane brief whole; ADDENDA 1 to 4 whole; `<ls>` :280-515 (ADDENDUM-2 to the end); `git diff H0 H` for `link.js`, `lk_support/**`, `lk_page.rs`, `as_ipc…`, `as_short_code_is_inert.rs`, `BACKLOG.md`; `as_join_blob_not_logged.rs` at `H` whole; `index.html:70-112`; `link.rs` (the PC constants, `join_words`); `client.rs:224`; `<e1>/m/x2b, x3b, x11, x9b.diff` and the head of `pc/race_0s_timed.json`; `coagent_app_check.sh` by grep.

**Facts** (READ): `ls-remote` at 02:47:39: link-ui = `179f738…`, main = `82617ae…` (= `M`, NOT moved), pair-harden = `fc59c31…`. `merge-base M H` = `M`. `H0..H`: 4 commits, one parent each, 22:35 to 00:32. `git diff H0 H`: 8 paths, +1040/−85, all in `<a3>`'s Scope list. Blob-equal at `H0` and `H`: `index.html`, `app.js`, `wz_words.rs`, `link.rs`, `client.rs`, `commands.rs`, `lib.rs`. Only change `c816a20..H`: the routes test's head assert in `as_short_code_is_inert.rs`. Shared path with `P`: `BACKLOG.md` only (both append at the end, so a conflict is likely). `P` changes `coagent-crypto` and `coagent-proto`, which the app reaches through `coagent-daemon` (`src-tauri/Cargo.toml:28`; daemon `Cargo.toml:23-24`), and so does the root `coagentd` the real-daemon tests start. Every mutant anchor in the AFTER-BLIND was counted by program at `H`: 1 each. The one anchor that counts 2 (`if has_attr(tag, "disabled") {`, :191 and :217) is not used.

**NOT established:** every expected red (UNRUN); that T-1, S-1 and R-11d survive; that D-1 is equivalent in the harness; whether a Mac `cmd_status` can fail at the code's 0 s; whether any test bans backticks in `ui/` (only a capped search, no hit); whether the lane's tests pass on `P`'s crypto; whether a build with `HOME` moved works (the first check moved `HOME` only for test runs, never for a build).

**Time:** 90 minutes of work, waits not counted (brief RULED 1). The first check ran 20:13 to 22:12 against a 3-hour cap, with about 78 minutes of slot and load waits inside that time [its STATUS:415]. This round re-checks 8 files and 1,040 lines (the first check had 22 files and 3,092 lines). The suite and licence runs are your script's, not the check's. It needs 5 app builds (h, xr, xu, xt, plus mg if main moves), against a fresh copy and target for every mutant last time.

**Open items, one recommendation each:**
1. Item 7 (`verify-start` stays reachable): its absence is ruled, and the AFTER-BLIND says so. Recommend: keep it as "no finding".
2. The order's own race. A status read that fails at 0 s, just as the PC finishes, still gives the failure line and "Make a new code" (`link.js:114`, as `<a3>` item 4 ordered). Recommend: Minor against the coordinator, not against the lane (AFTER RULED 4). Decide in the merge-in addendum whether a failed read at 0 s should keep reading for one more interval.
3. Grade for the seat's own survivors on the secret's tests while the product is clean, such as a template-literal route (T-1). Recommend: Major, not NO GO, plus a finding against the coordinator (AFTER RULED 3). Re-applied first-check mutants stay NO GO (AFTER RULED 1).
4. Copies. One shared copy and target for `ui/**` edits and one for test-file edits, swapped with `cp` and checked with `cmp` (brief RULED 4). The first check gave every product mutant its own target. Recommend: allow sharing. The tests read those files at run time, and the copy rule makes a stale file void.
5. `HOME` moved for every run, builds included. The model kept the real `HOME` for (T1) so its figures could be compared with `<r2>`. Recommend: move it. No comparison with `<r2>` is needed now, and your script is the suite of record. A build that fails only because `HOME` moved is `STOP Q4`.
6. (G) after `P` lands: run the four real-daemon tests plus `lk_page` in the merged tree. Recommend: yes. It is the only place the app's pairing tests meet `P`'s key exchange before your merge-in. A red there is not a NO GO (brief RULED 5).
7. R-11d (the empty-output loosening the lane disclosed, as `<a3>` item 5 asked). Recommend: a Note if it survives.
8. F-1 to F-4 (the failed-read rules). The lane's own proof shows `lk_page_mac_failed_reads` GREEN with `H0`'s `link.js` [S:370]. Recommend: F-2 or F-3 surviving is N3, and F-1 or F-4 surviving is Minor (AFTER RULED 2).
9. The S-1 form (`disabled/` on `code-entry`). Recommend: Minor if it survives, and add it to the next round's controls. Do not grade it as X-9a's NO GO: the product does not carry it.

**Likely NO GO reasons by my reasoning (kept out of the brief; none run):**
- R-11c: it expects `:447`, the first time (iii)'s own control is shown red alone. If my label edit reaches another "(iii)" call first, the result is (b) "closed", not a NO GO. Low risk.
- R-race-1: the first check's scenario clicks `code-new` at the end. At `H` that click must do nothing. If `code-new` were ever unhidden, the click would send `cmd_end`: N3. By reading, it stays hidden.
- R-2b: the press child's `free_port()` can race under load, so a red may need the run-again-alone rule. A survivor is unlikely: the lane's `p1` was red.
- Otherwise, by my reading the four NO GO items are closed. Expect GO WITH NOTES, with T-1 likely a Major and S-1, F-1/F-4 and the order's race as Minors or Notes.

**Findings against the coordinator (mine, seeded in the AFTER-BLIND section 8):**
- `<a3>` item 4 keeps a narrow race through its failed-read rule.
- `<a3>` item 2's "strings set aside" leaves template interiors unseen.
- `<a3>` item 6 named only `DISABLED`.
- `<a3>`'s item numbers skip 8 and 9, and the lane renumbered item 10 as 8.
- (B)'s needles also match words inside strings, so a future sentence holding "history" or "location" would trip them.
- After 0 s, the owner sees a screen with no sentence on it.
- Against the first pair: its N5 wording was ambiguous ([V:180]); this pair rules each class by name instead.
