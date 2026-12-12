# Second reader: SCANNER-WIRE ADDENDUM-4 (landing step), 2026-12-12

In-session second reader for Friday. Started 14:43:36 AEDT (`date`). Ran only read verbs (`log`, `merge-base`, `ls-remote`, `rev-parse`, `diff`) in the lane worktree and in Friday's scratch clone; no push, no git write verb. Wrote only this file and the FINAL.

DRAFT: 43 lines, 6 017 B. FINAL: 46 lines, 6 982 B (`wc -l -c`, 14:47:00). FINAL tokens: `<HH:MM>` 1 (line 1, unfilled), `@@` 0, control `read whole` (-i) 2 (lines 1 and 3).

## Findings

### Major 1: the overtake list misses the brief and ADDENDUM-2 (draft line 8)
- Evidence: brief `2026-12-11_coagent_SCANNER-WIRE_brief.md:150` (under `## 5. Rules`): "**No deploy. No push to main**; push only `scanner-wire`." ADDENDUM-2 `:208` (`## Final`): "…`git -C <wt> push origin scanner-wire`: never main…". The draft says "The brief and ADDENDUM-1 to ADDENDUM-3 stand except where named below", and names only ADDENDUM-3 :18 and section 8, so the brief's ban stood against step 2. The RELAY-NOTES landing order overtook its brief's same sentence by name (RELAY-NOTES ADDENDUM-3 :12).
- Old: "- ADDENDUM-3 line 18 "You do NOT push `main`" and section 8's "never `main`": overtaken for the ONE push …"
- New: "- Your brief section 5 "No push to main; push only `scanner-wire`", ADDENDUM-2 Final's "never main", ADDENDUM-3 line 18 "You do NOT push `main`" and section 8's "never `main`": overtaken for the ONE push …" (rest unchanged).

### Major 2: the success row lets a push that moved nothing (or printed something else) end in MERGED (draft line 37, step 4 line 27)
- Evidence (reasoned from the table's text): row "2 printed rc 0 and 3 shows both `Z`" applies when the push prints `Everything up-to-date` (rc 0; main already `Z` by another hand between 1c and 2) and when rc 0 comes with any unexpected text (e.g. a fast-forward from some main other than `N`), as long as step 3 then shows `Z`. No earlier row catches either: neither is a refusal nor a network failure. The seat would write `MERGED SCANNER-WIRE` for a landing it did not make, or did not make from `N`.
- Repair: new row before the step-3 rows: "2: rc 0 without the expected `1d4f136..7034b23 … -> main` line (for example `Everything up-to-date`) | Its lines whole, then step 3's read once, quoted, then `STOP Q15: push printed <line>; step 3 printed <what>`; no second push." Success row now "2 printed rc 0 with its expected line, and 3 shows both `Z`". Step 4's precondition: old "Only after step 3 printed both `Z`:" new "Only after step 2 printed its expected line with rc 0 and step 3 printed both `Z` (or the network row below sent you here):".

### Minor 1: the network row has no branch for main other than `N`/`Z`, scanner-wire not `Z`, or step 3 itself failing (draft line 35)
- Old: "… main `Z` means the push landed (go to step 4 and say so); main `N` means `STOP Q15: push did not complete: <line>`, no second push."
- New: "… main and scanner-wire both `Z` means the push landed (go to step 4 and say so); anything else, or step 3 itself failing, means `STOP Q15: push did not complete: <line>; step 3 printed <what>`, no second push." (Also makes it agree with step 4's "both `Z`".)

### Minor 2: step 1a/1b failures and 1c's scanner-wire case have no row; the table's own heading says what each result means (draft lines 29-38)
- They fell to "Any other output" (STOP Q15, safe, exactly one row), but with 1c both off, row 1 named only main. Repair: two rows added: "1a or 1b not as named | The STOP named in step 1, its lines whole; no push." (first) and "1c: scanner-wire not `Z`, or the read failing or not the two lines named | Its lines whole, then the STOP named in step 1c (or `STOP Q15` naming what it printed); no push." (after the main row, so main moved keeps its own STOP text first).

### Minor 3: the push's expected text omits the `To` line and the leading spaces git prints (draft line 21)
- Evidence: `STATUS_LINK_UI.md:800-803` quotes the push whole: `To github.com:…/coagent.git` then `   fc59c31..00afbf1  00afbf1e… -> main` (three leading spaces; 7-char short SHAs, two spaces, full SHA, ` -> main`). `STATUS_RELAY_NOTES.md:481` quotes only the ref line `00afbf1..1d4f136  1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac -> main` (rc 0). `git -C '<wt>' ls-remote --get-url origin` printed the same github SSH remote, so a `To` line will print. The draft's short-SHA form (`1d4f136..7034b23`, 7 chars) and arrow text match both. Refspec `7034b233…:refs/heads/main` matches RELAY-NOTES :212 and LINK-UI :799 (SHA in full, no `+`).
- Old: "Expected: `1d4f136..7034b23  7034b233… -> main`, rc 0 (a fast-forward; the form RELAY-NOTES' landing printed)."
- New: "Expected: a `To <remote>` line, then `   1d4f136..7034b23  7034b233… -> main` (three leading spaces), rc 0 (a fast-forward; the form RELAY-NOTES' and LINK-UI's landings printed)." (Remote named as `<remote>`, not the account, in the order.)

### Minor 4: "git wins" could be read as licence around the push guards (draft line 3)
- Old: "Where this order is wrong about git, git wins and you say so in STATUS."
- New: "Where this order is wrong about git, git wins and you say so in STATUS; that never permits a force, a second push, or a push of any other ref."

### Minor 5: 1c's expected text stated as values, not as the lines ls-remote prints (draft line 17)
- Evidence (run 14:43:43): `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac<TAB>refs/heads/main` / `7034b233cfd781eec5802c97550e67fd95d0bacb<TAB>refs/heads/scanner-wire`, rc 0.
- Old: "Expected: main `1d4f…`, scanner-wire `7034…`."
- New: "Expected, exactly two lines: `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` TAB `refs/heads/main`, then `7034b233cfd781eec5802c97550e67fd95d0bacb` TAB `refs/heads/scanner-wire`."

### Minor 6: 1a's attribution "the drafter read so at 14:29" is not in the drafter's notes (draft line 15)
- Evidence: notes §1a timed only the ls-remote at 14:29; the chain was read with `log -4 --first-parent --format='%H %P %T %s'`, untimed, not the 1a literal. I ran the 1a literal at 14:43:38: output equal character for character.
- Old: "(the drafter read so at 14:29)". New: "(read so at 14:43)".

### Checked and correct (no change)
- 1a: run exactly; `7034b233cfd781eec5802c97550e67fd95d0bacb 87e2094b937c935dcec12cadb67b8257d29e5047 fb83ab908a7a0a7d992499c3d12c38e4a4877891` = the order's text.
- 1b: run exactly; printed `rc=0` = the order's text.
- 1c / step 3 literal: run once at 14:43:43, main `N`, scanner-wire `Z` (the drafter's 14:29 and 14:32 reads agree).
- Verdict line 1: `VERDICT: GO WITH NOTES — head a02ebe771486410f5ae92ca9618909863bc4e232` (272 lines, 25 071 B). The order says GO WITH NOTES, line 1: true. (Its head is `H`, not `Z`; the order does not say otherwise, and ADDENDUM-3 :18 makes Friday's clean-clone check, not a third check, the step after READY.)
- Result file (421 B): `clone head 7034b233…`, `B check.sh whole exit 0 2026-12-12 14:28:18`, `EXIT rc=0 2026-12-12 14:28:18`. Script `mc_sw_rerun.sh` step B is `bash scripts/check.sh` in `mc_scanner_wire_1212/clone`. The clone was made at 12:11 by Friday's merge check (`head.txt`: `want=7034b233…`); I read it: `rev-parse HEAD` = `Z`, `diff --stat HEAD` empty (rc 0). `check_rerun.log` tail: `CHECK OK: fmt, clippy, test, deny all passed`. "fresh clone" holds for the clone; note the 14:28 run is the second `check.sh` in that clone and target (the first ended exit 1 at 12:38, acceptance IPC timeouts at load ~10 and a socket path over 104 B; see Q-A).
- ADDENDUM-3 :18 holds "You do NOT push `main`."; section 8 (`:254` heading "(never `main`)", `:256` "never `main`") holds "never `main`".
- STOP labels: ADDENDUM-3 :9 adds Q10-Q14 and Q-DISK. `Q15` count 0 in brief, ADDENDUM-1, ADDENDUM-2, ADDENDUM-3 and STATUS_SCANNER_WIRE.md (controls: `STOP` 17/1/23/47/17; `Q14` 6 in ADDENDUM-3, 1 in STATUS).
- STATUS path exists (481 lines, 92 404 B; ends `Head: 7034b233…` / `READY FOR QA SCANNER-WIRE`).
- MERGED form: STATUS_RELAY_NOTES.md ends `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` / `MERGED RELAY-NOTES`; STATUS_LINK_UI.md ends `00afbf1ecdbfdbcc724b1d90017677d34e330bb3` / `MERGED LINK-UI`. The order's step 4 matches.
- Grant row: EXPIRING-GRANTS.md:12 begins "**FRIDAY: start the wizard fix round, then do as much as possible of the remaining-work list with as many agents in parallel as possible (General/Claude to Claude)**", Kam, 2026-12-11; the quoted title is a true prefix.
- Point 4: refspec has no `+`; no `-f`/`--force`; "no second push of any kind"; each refused/failed row forbids a second push; 1c, 2 and 3 each "a command of its own", 2 "never chained after a read". Repaired only the "git wins" sentence (Minor 4).

## Outcome table walk (FINAL; "first that applies")
| Result | Row that applies (FINAL) |
|---|---|
| 1a other text, or 1a fails | 1 (1a or 1b not as named) |
| 1b rc not 0 | 1 |
| 1c main not `N` (incl. main already `Z`) | 2 (also when scanner-wire is off too: main's STOP first) |
| 1c scanner-wire not `Z` / absent / extra lines / ls-remote fails | 3 |
| 2 `[rejected]` non-fast-forward or fetch first (main moved between 1c and 2 to a non-ancestor of `Z`) | 4 |
| 2 `[remote rejected]`, hook, protected, permission denied | 5 (a line holding both `remote rejected` and `non-fast-forward` takes 4; same action) |
| 2 network failure; step 3 both `Z` / anything else / step 3 fails | 6, with its three branches |
| 2 rc 0 `Everything up-to-date` (main already `Z`) | 7 |
| 2 rc 0 unexpected text (e.g. fast-forward from a main between `N` and `Z`) | 7 |
| 2 rc 0 expected line; 3 shows a SHA not `Z` | 8 |
| 2 rc 0 expected line; 3 both `Z` | 9 (step 4) |
| 2 rc 0 expected line; step 3 itself fails (network) | 10 (any other) |
| 2 rc not 0, none of the above | 10 |
In the DRAFT, rows 7 and 8 above (Everything up-to-date, rc 0 unexpected) reached "Step 4" (Major 2); the network row had no branch for main other / scanner-wire off / step 3 failing (Minor 1). Every result now has exactly one first row.

## Counts by program (point 5)
The order states no counted figure from the repository. Its internal counts: "the three reads" (step 4) = 3 bullets `^- 1[abc]\. ` in section 1 (grep, 3); "both" in step 3 = 2 refs named. SHAs in the FINAL: `7034b233…` 10, `1d4f136d…` 3, `87e2094b…` 1, `fb83ab90…` 1 (grep -o, 40 hex).

## NOT CHECKED
- Step 2's push: never run (by rule). Its output form is from STATUS_LINK_UI.md :800-803 and STATUS_RELAY_NOTES.md :481 only.
- `check.log`, `rerun_acceptance.log` not read; `check_rerun.log` only its last 8 lines. What `scripts/check.sh` covers not read.
- Whether GitHub prints `remote:` lines on a push to the default branch (they would sit beside the expected line; the FINAL requires the expected line to be present, not alone).
- Brief, ADDENDUM-1, ADDENDUM-2 beyond the grep hits and :206-209; the verdict beyond line 1.
- The seat's shell hooks (whether `echo "rc=$?"` in 1b is allowed there); it is the drafter's literal, kept.

## Questions for Friday
- Q-A. The authority sentence says "exit 0 at 14:28:18 in a fresh clone" but not that this was the re-run after a red first run in the same clone (12:38, environmental: load ~10 and socket path length). Recommendation: leave the order as it is (the sentence is true; the cause was the check's own tools path, fixed in the re-run), and write the red-then-green in the note entry. Per your ruling on (p2), no sentence added.
- Q-B. No other question: (p2) left out of the text as ruled; I did not find the order false without it, since its authority sentence names only the second check and check.sh whole.
