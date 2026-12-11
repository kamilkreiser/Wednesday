# SCANNER-WIRE draft: second reader's findings (2026-12-11)

Text under read: `2026-12-11_coagent_SCANNER-WIRE_brief_DRAFT.md` (45 973 bytes, `wc -c`). Base: `git ls-remote origin main` read `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN, 2026-12-11): main has not moved. Every path:line below is at that SHA, read with `git show` / `git grep` only. The second reader wrote nothing but this file.

The coordinator's rulings R1 to R7 are each right at the code: none is reversed. R2's option text is wrong in one detail (Finding 7), and R1 needs an exact rule written into the brief because two tests contradict it as drafted (Finding 4). Both are fixed in the replace blocks.

## Findings, heaviest first

1. **STOP: Final (e) orders tests to fail at the base that cannot fail there.** `:168` says "(a), (c) second half, (f) at the base … must show the gap … and PASS at your head". At the base every share is T3 (`crates/coagent-policy/src/action.rs:627` sets `share_flagged: None`; `engine.rs:574-577` raises any `Content` target that is not `Some(false)` to T3). So a test that asserts T3 (the second half of (c), the main case of (f)) PASSES at the base. Only the T2 assertions can show the gap: (a), the first half of (c), the opposite case of (d), the opposite case of (f), and the clean half of (h). As written, a seat cannot show a gap for (c) second half or (f) and has to stop. REPLACE 8.

2. **STOP: PL-3 is told to make the comparison fail, but it cannot change any answer.** `:159`: "each comparison must FAIL, exit 1 … PL-3 `share_flagged` set for every tool … to `Some(false)`". The policy reads `share_flagged` in two places only: the `Content` target (`engine.rs:574-577`) and the share grant (`engine.rs:1449-1454`, `Kind::Share`). `Target::Content` is built in one place, the share arm (`action.rs:450`; `git grep 'Target::Content'` in `crates/coagent-policy/src`: 4 lines, `action.rs:450`, `engine.rs:574`, `:1449`, `:1581`). So PL-3 gives no difference outside shares, its comparison passes (exit 0), and the brief's "must FAIL" rule breaks. REPLACE 9 makes PL-3 a no-difference control (expect exit 0) and adds a real loosening, PL-4: `re` not scanned.

3. **STOP: section 2 sends the seat to `CLARIFICATIONS.md` for rulings that are not there.** `:55`: "The seat confirms each against `CLARIFICATIONS.md` … a mismatch … is `STOP Q2`." `/usr/bin/grep -c -i 'FR-'` on `CLARIFICATIONS.md` gives 0 (control `C-3` in the same file: 11). The FR-n rulings are the scanner lanes' owner rulings, cited in `docs/SCANNER.md` (FR-2 `:83`, FR-3 `:94`, FR-4 `:53`, FR-5 (b) `:18`, FR-7 `:261`) and in `crates/coagent-scanner/src/lib.rs:94-98`. C-33 and C-34 are in `CLARIFICATIONS.md:290-304`, verbatim: "Decision general-c2c-unlinked-windows-gate-1129: a — Keep gating them as today" and "Decision general-c2c-question-says-requested-by-peer-1130: a — Remove 'requested by peer key ...'". The draft quotes both correctly as `docs/DAEMON.md:917-931` cites them. A careful seat would find FR-n missing and write `STOP Q2`. REPLACE 4.

4. **Test (d) contradicts RULING R1 as ruled.** R1 (b) (`:190`): "every string value of the input object, each scanned on its own; `Some(false)` only if all are clean; a non-string, non-null value … → `None` … a call with no string at all is `None`". Test (d) (`:84`) orders T3 for "`text` absent" and "an unknown field". Under the ruling, `{"kind":"chat"}` has one clean string, so it is `Some(false)` and asked at T2. An unknown field holding a clean string is scanned, so the answer is also T2. The seat would build to the ruling and see (d) fail, or build to (d) and break the ruling. REPLACE 1 writes the exact rule (null skipped; a number, boolean, array or object → `None`; nested values not walked; keys not scanned, because the MCP server forwards only `kind`, `text`, `re` and `audience`, `crates/coagent-mcp/src/main.rs:420-426`). REPLACE 5 restates Item 2's bullet and REPLACE 6 rewrites (d) to match. A send with no `text` that is asked at T2 sends nothing, because the MCP server refuses it (`main.rs:414-415`, "coagent: send needs kind and text."). Whether to make it stricter anyway is the coordinator's call (see the reply).

5. **The opposite case of test (f) is flagged by another family.** `:86`: "opposite: the same characters on one line under 40 → T2". Two base64 lines, each at least 12 characters (`docs/SCANNER.md:50`), joined with nothing make one run of 24 or more characters with a letter and a digit, and `LongToken` flags that (`docs/SCANNER.md:48`: "a run of `[A-Za-z0-9_+=-]` of 24+ with a letter and a digit"). So that opposite case is T3, not T2. The red `sw_scans_json_form` also depends on the fixture: in the canonical JSON the line end is the two characters `\` and `n`, which split the run in two. Each piece is under 24 only if each line is 12 to 23 characters long. REPLACE 7 fixes the fixture and the opposite case.

6. **NO GO risk at the check: the FOR THE CHECK BRIEF list calls an equivalent mutant a merge stopper.** `:181` lists "the `Kind::Share` condition" among the branches whose surviving mutant stops a merge. Removing that condition (scanning every tool) changes no answer, for the same reason as Finding 2. Such a mutant always survives and would stop the merge for nothing. REPLACE 10.

7. **R2's option text misses a variable and asks for edits that are not append-only.** W-12 (`:35`) and R2 (`:191`) name `RR/WD/LA/DN/AW` (`build.rs:134-229`, `:277-329`). The base also has `COAGENT_RED_AN`: its list is at `build.rs:450-457` and its block at `:417-447`. R2 (a) says "the other blocks' exclusive checks extended by one name". The pattern at the base is one-way: each block checks only the variables before it (RR `:290-291`, WD `:316-318`, AN `:430-436`), and no earlier block names a later one. So the new block must name all eight earlier variables, AN included, and no existing line changes. That is what the coordinator's "append-only" means. The ruling stands. REPLACE 2 and 3 fix the text.

8. **"Full outgoing input" is false: the card shows at most 1 000 characters.** W-8 (`:31`) says the card and the activity line "print the full outgoing input", and the landing (`:187`) says the question "shows the outgoing text in full". The `input:` target goes through `visible` (`engine.rs:1582`), which cuts it to `MAX_CARD_FIELD` = 1000 characters and adds a marker (`crates/coagent-policy/src/text.rs:6`, `:38-60`). The cut has a consequence this lane creates: when a clean send is longer than the card shows, it is now asked at T2, and nobody but the scanner has read the part the card cuts off. Before the lane, that send carried the strict line. The docs and the landing should say so. REPLACE 11 and 14. (`docs/POLICY.md:274-275` also says "the exact outgoing content is shown". That file is protected here, so REPLACE 23 records it as a BACKLOG entry.)

9. **What the lane does NOT protect: the draft names three limits but not the plain one, and the landing claims more than the lane gives.** The draft is right that the bytes going out take IPC `send` → `Command::Send` (`crates/coagent-daemon/src/ipc.rs:362-370`, `engine.rs:1333-1338`) → `cmd_send` (`engine.rs:2064`), with no policy call. Three things are missing or overclaimed:
   - In APPROVE the scan blocks nothing. A flagged share the owner approves goes out unchanged, and so does a clean one. The scan changes only the tier and the reason line of the question.
   - Landing (i) says "Before your Claude sends anything", but a same-user program sends with no scan.
   - Landing (ii) says "you are still asked every time". Under `dontAsk` the answer is a refusal, not a question (`engine.rs:673-676`, `:1533-1541`).

   Item 5 orders DAEMON.md to carry only two of the limits. REPLACE 12 writes the four sentences the docs must carry, REPLACE 13 points Item 5 at them, and REPLACE 14 corrects the landing.

10. **R4: where the daemon's stderr goes is now known, and it is a file on disk.** The desktop app starts the daemon with `--gate` (`apps/desktop/src-tauri/src/service/daemon.rs:149`) and writes its stderr to `<service>/coagentd.log`, keeping the previous start's log as `coagentd.log.1` (`:89-92`). So a caught panic's message, which the default hook still prints (the daemon installs no hook: `git grep -c -i -E 'set_hook|take_hook|catch_unwind'` in `crates/coagent-daemon/src` gives 0, control `decide(` in `gate.rs`: 3), lands on disk. It may hold part of the scanned text. That is REASONED from the standard library's slice-error message, which quotes up to 256 bytes of the string; the second reader did not read that source. R4 (a) is still right: without the catch the same message is printed and the engine ends. The BACKLOG entry should name the file. REPLACE 1 (R4 line), 16 and 23.

11. **"Still asked" is true at the base, for reasons the brief should name. One NOT ESTABLISHED item is settled.**
    - A T2 action can be allowed without a question by a session approval, the resource memory or a grant (steps [9] to [11], `engine.rs:877-900`).
    - The daemon's `State` holds none of these. It is built from `StateConfig` only (`gate.rs:241-252`, `:412`); the daemon writes only `link` and `context_from` (`gate.rs:378-386`); `git grep -c -i grant` in `crates/coagent-daemon/src` gives 0 (control `witness` in `gate.rs`: 63); `DAEMON.md:924-926` says the state holds no approval.
    - So a clean share is asked (step [12]) or, under `dontAsk`, denied.
    - Once a later lane adds a grant, `AutoUnlessFlagged` (`engine.rs:1449-1454`) will auto-allow clean shares. This lane makes that branch reachable for the first time, and the docs should say so (REPLACE 12).
    - The draft's NOT ESTABLISHED "a T2 share ask renders with no other text change" is settled. `render_card` prints the tool, kind, tier, reasons, command, targets, notes and context, and no options (`gate.rs:564-598`, read whole), so the `AllowForSession` option a T2 card may now carry (`engine.rs:1545-1548`) never reaches the reason. REPLACE 16.

12. **The differential's allowed class misdescribes `dontAsk`.** `:158` speaks of the reason text "gone from … the `NoHumanSurface` text under `dontAsk`". That text never holds the sentence: it is "coagent: this {tool} call ({kind:?}, {tier:?}) needs the owner's approval …" (`engine.rs:237-241`). Under `dontAsk` only `(Share, T3)` becomes `(Share, T2)`. The draft also says the comparer calls "the scanner crate … directly" from a Python comparer, without saying how. REPLACE 18.

13. **The scan's time is not measured anywhere, and it runs on the engine's one command path.** `cmd_gate` is `&mut self` on the engine (`engine.rs:2317-2326`): while a share is scanned, every other IPC command waits. The hook gives up after 10 s (`crates/coagent-hook/src/main.rs:35`, `:128-129`). The scanned text is bounded by the 128 KiB request line, which the hook checks (`limits.rs:72`, hook `main.rs:110`). The scanner's own figures are debug-build numbers [CF: `docs/SCANNER.md:106-130`]. REPLACE 17 orders one release-build measurement of `share_verdict` on the worst shapes, quoted against the 10 s deadline.

14. **Collision with the sister lane CONVERSATION.** Its draft (`2026-12-11_coagent_CONVERSATION_brief_DRAFT.md:57-60`) also appends a block to `crates/coagent-daemon/build.rs` (`COAGENT_RED_CV`, "the new block names all of them"), rows to `scripts/red-controls-daemon.sh`, and rows at the end of the `docs/DAEMON.md` tests table. Each lane's new block is written against `d3f9f3f`, so neither names the other's variable. After both merges, `COAGENT_RED_SW` and `COAGENT_RED_CV` set together would not be refused. The appends also collide at the merge (both sides kept). REPLACE 20; this one is the coordinator's to rule.

15. **Test (c)'s clean fixture needs a rule.** A 64 KiB "clean" text has to be clean for the scanner: no upper-case `NAME=`, `docs/SCANNER.md:45`; no runs of 24 or more, `:48`. It also has to pass the policy's free-text check. That check reads the first 1 200 characters (`action.rs:217`, `:639`, `:556`) and denies above `MAX_FREE_WORK` = 8000 (`action.rs:228`, `:610`), so an ordinary text of short lower-case words passes. REPLACE 19.

16. **The header lacks two standing sentences of the model brief.** The GATE-BIND header (`2026-11-29_coagent_GATE-BIND_brief.md:3`) says "If main is another commit that passes both, cut from it and say which", and asks for each BACKLOG line to be found by its text with both line numbers quoted. The draft's header (`:3`) has neither; Item 5 cites `BACKLOG.md:1482`. The other standing rules were copied correctly: the worktree command, no upstream, own branch only, never main, no merge-in, STATUS every 20 minutes, the exact READY line, compaction re-read and stop bounds (checked against model `:159-170`, `:186-187`). The model's words rule ends with a sentence about the space a statement covers ("which commands run unasked"); the draft leaves it out, which matters for "still asked" (REPLACE 15). REPLACE 21.

17. **Item 4 has no red for "`None` on unscannable input".** It is one of the branches the check brief names as the lane's own. Test (d) would catch the mutant, but no red row shows that it does. REPLACE 22 adds `sw_nonstring_skipped`.

Re-checked TRUE at `d3f9f3f` (no block needed):
- `pre_tool_use` `gate.rs:347-401`, `let mut action = classify` `:373`, the single `decide` call `:387`, `verdict` `:388`, `render_card` `:564-598`, `#[cfg(test)] mod tests` `:600`.
- `share_flagged` `action.rs:153-154`, `:627`; share arm `action.rs:444-456`; `engine.rs:108-110`, `:576-577`, `:673-676`, `:1533-1541`; `bypass.rs:65-66`, `:103`, `:124`; `coagent_policy::Kind` exported at `lib.rs:37-39`.
- `scan` and `MAX_SCAN_BYTES` `lib.rs:29`, `:229-232`; `Verdict::share_flagged` `lib.rs:140-142`; the scanner manifest declares no dependency.
- The daemon manifest has no scanner dependency; `Cargo.lock:254-278` and `:358-359`; no profile sets `panic` (`Cargo.toml` count 0, only `[profile.dev]` `:70`).
- `DEFAULT_MAX_SEND_TEXT` `engine.rs:78`; the IPC `send` and `gate` paths (`ipc.rs:362-370`, `:396-398`, `engine.rs:1333-1338`, `:1379`, `:2064`); `DAEMON.md:912-935`, `:997-1005`.
- BACKLOG `:1472-1486`, `:1584`; POLICY.md `:25-27`, `:73-77`, `:274-275`, `:737`.
- The daemon names no `decide_with_owner_allow`, `decide_with_mode`, `OwnerAllow` or `share_flagged` (count 0, control as in Finding 10).
- `t08_docs` needs `docs/SCANNER.md` to still contain `share_flagged` (`t08_docs.rs:31-45`); `:26` of that file keeps it, so R5 (a) does not break it.
- The STATUS file does not exist (`grep -c` gives 0; control `STATUS_SCANNER`: 3).

## Replace blocks

### REPLACE 1 (turns the "to rule" section into the RULED section, R1 written as an exact rule, R2 and R4 corrected to the code)
<<<OLD
## FOR THE COORDINATOR TO RULE (the drafter's options and recommendation)
OLD>>>
<<<NEW
## RULED BY THE COORDINATOR (2026-12-11; each as the drafter recommended; these lines bind, and where the drafter's options kept below differ from them, these lines win)
- **R1 = (b).** Every string value of the `tool_input` object is scanned on its own, as the decoded `serde_json` string, never the canonical JSON. The exact rule: `tool_input` not an object → `None`; a value that is `null` is skipped (not scanned, not a text); a value that is a number, a boolean, an array or an object → `None` (nested values are not walked); no string value at all → `None`; otherwise `Some(true)` if any string is `Flagged` (`TooLarge` included), else `Some(false)`. Keys are not scanned: the MCP server forwards only `kind`, `text`, `re` and `audience` (`crates/coagent-mcp/src/main.rs:420-426`). Reason: `re` and `audience` leave the machine as free strings (W-6), and the JSON form misses line shapes (W-5).
- **R2 = (a).** Own variable `COAGENT_RED_SW`. `crates/coagent-daemon/build.rs` is OWNED, append-only: a new `SW_RED` list appended at the end of the file (after `AN_RED`, `build.rs:450-457`) and one new block inside `main` after the `COAGENT_RED_AN` block (`:417-447`), in that block's exact pattern, its exclusion check naming all eight earlier variables (`COAGENT_RED_DAEMON`, `COAGENT_RED_P1P`, `COAGENT_RED_RR`, `COAGENT_RED_WD`, `COAGENT_RED_LA`, `COAGENT_RED_DN`, `COAGENT_RED_AW`, `COAGENT_RED_AN`). No existing line of `build.rs` changes: each earlier block checks only the variables before it (`:290-291`, `:316-318`, `:430-436`), so the newest block's check is enough. Reason: coagent-mcp's build script refuses `COAGENT_RED_DAEMON` names it does not know (W-12).
- **R3 = (a).** No new card text: the policy's own line "shares content that was flagged or not scanned" is the only sign, and flagged and unscanned read the same. Reason: words the owner reads are his (O1), and nothing shows a finding or its count.
- **R4 = (a).** `std::panic::catch_unwind` around the scan inside `share_verdict` turns a panic into `None` (T3). One OPEN BACKLOG entry records that the default panic hook still writes the panic message to the daemon's stderr, which the desktop app keeps on disk as `<service>/coagentd.log` (`apps/desktop/src-tauri/src/service/daemon.rs:89-92`, `:149`). Reason: the gate stays up and the share stays strict; without the catch the same message is printed and the engine ends (W-7).
- **R5 = (a).** The lane may replace `docs/SCANNER.md:4-5` ("Nothing calls it yet …") with one sentence naming the daemon's call (`gate.rs` `pre_tool_use`) and the three values, and nothing else in that file; `cargo test -p coagent-scanner` (which runs `t08_docs`) is re-run. Reason: the sentence becomes false at this lane's merge.
- **R6.** `BACKLOG.md` appends are allowed for Item 5's entries: append only, the base file a byte prefix of the head file. Reason: the common rules make it append-only for every lane.
- **R7 = (a).** `__share` is treated exactly as `__send`, under R1's rule. Reason: the policy already classifies both as `Kind::Share` (`action.rs:444-456`); `__share`'s input shape is not defined anywhere, and under R1 any shape other than strings and nulls is `None`, the strict answer.
- **O1 to O3** stay at the defaults written under "OWNER items"; they are listed for the owner and not built.

### The drafter's options as drafted (kept as the record)
NEW>>>

### REPLACE 2 (R2's option text: the AN variable exists, and the pattern needs no edit to earlier blocks)
<<<OLD
(a) a new `COAGENT_RED_SW` list in `crates/coagent-daemon/build.rs`, with the same exclusive check as `RR`/`WD`/`LA`/`DN`/`AW` (`build.rs:277-329`), and `build.rs` added to OWNED (appending only: the list, its `main` block, and the other blocks' exclusive checks extended by one name).
OLD>>>
<<<NEW
(a) a new `COAGENT_RED_SW` list in `crates/coagent-daemon/build.rs`, its block in the pattern of the `COAGENT_RED_AN` block (`build.rs:417-447`), whose exclusion check names every earlier variable, so the new one names all eight (`DAEMON`, `P1P`, `RR`, `WD`, `LA`, `DN`, `AW`, `AN`); `build.rs` added to OWNED, appending only (the list and its `main` block; no earlier block is edited, because each checks only the variables before it).
NEW>>>

### REPLACE 3 (W-12 missed the AN list)
<<<OLD
Every later daemon lane took its own variable and its own list (`RR`, `WD`, `LA`, `DN`, `AW`: `build.rs:134-229`).
OLD>>>
<<<NEW
Every later daemon lane took its own variable and its own list (`RR`, `WD`, `LA`, `DN`, `AW`: `build.rs:134-229`; `AN`: list `:450-457`, block `:417-447`, read by the second reader).
NEW>>>

### REPLACE 4 (the FR-n rulings are not in CLARIFICATIONS; the old line would fire STOP Q2)
<<<OLD
The seat confirms each against `CLARIFICATIONS.md` in Item 0 and quotes the lines; a mismatch that changes an item is `STOP Q2`.
OLD>>>
<<<NEW
The seat confirms each in Item 0 and quotes the lines: C-33 and C-34 in `CLARIFICATIONS.md` (the second reader found them at `:290-304`); FR-2, FR-3, FR-5 and FR-7 are the scanner lanes' owner rulings as `docs/SCANNER.md` records them (`:83`, `:94`, `:18`, `:261`) and `crates/coagent-scanner/src/lib.rs:94-98`. They are NOT in `CLARIFICATIONS.md` (the second reader's `/usr/bin/grep -c -i 'FR-'` on that file: 0; control `C-3`: 11), and their absence there is expected, not a mismatch. A quoted line that differs so as to change an item is `STOP Q2`.
NEW>>>

### REPLACE 5 (Item 2's rule matches RULING R1 as ruled)
<<<OLD
- `share_flagged = Some(false)` only if there is at least one text and every one is `Verdict::Clean`; `Some(true)` if any is `Flagged` (`TooLarge` included); `None` when `tool_input` is not an object, has no scannable text, holds a value outside what R1 allows, or the scan failed (R4).
OLD>>>
<<<NEW
- `share_flagged` exactly as RULING R1 states it: `None` when `tool_input` is not an object, when any value is a number, a boolean, an array or an object, when no value is a string, or when the scan panicked (R4); `null` values are skipped; otherwise `Some(true)` if any string is `Flagged` (`TooLarge` included), else `Some(false)`.
NEW>>>

### REPLACE 6 (test (d) matches RULING R1; the old cases "text absent" and "unknown field" are T2 under it)
<<<OLD
- (d) unscanned: `text` a number, `text` absent, `tool_input` not an object, and (per R1) an unknown field → T3 (opposite: the same call with a clean string `text` → T2);
OLD>>>
<<<NEW
- (d) unscanned: `text` a number; `tool_input` not an object (a string, an array); `tool_input` `{}`; an extra field whose value is a number, an array or an object beside a clean string `text` → T3 each (opposite: the same call with only the clean string `text` → T2). Under RULING R1 as ruled, also assert: `text` absent with a clean `kind` string → T2 (the MCP server refuses such a send, `crates/coagent-mcp/src/main.rs:414-415`), and an extra field holding a flagged string beside a clean `text` → T3 (scanned like any string);
NEW>>>

### REPLACE 7 (test (f): its opposite case was flagged by LongToken; the fixture must be bounded for the JSON-form red to work)
<<<OLD
- (f) multi-line base64 in `text` (two adjacent base64 lines, decoded line end) → T3 (opposite: the same characters on one line under 40 → T2) [shapes: `docs/SCANNER.md:50`];
OLD>>>
<<<NEW
- (f) multi-line base64 in `text`: two adjacent lines of only base64 characters, each 12 to 23 characters long, together holding upper case, lower case and a digit, joined by a real line end → T3 (`Base64Lines`, `docs/SCANNER.md:50`; each line is under 24, so `LongToken`, `:48`, cannot flag it); opposite: the same two pieces joined by one space on one line → T2. Not "the same characters on one line": joined with nothing they make one run of 24 or more with a letter and a digit, which `LongToken` flags. Check both texts, and the canonical JSON form of the first, with `coagent_scanner::scan` directly before writing the test, and quote the three verdicts (expected: Flagged, Clean, Clean);
NEW>>>

### REPLACE 8 (Final (e): only T2 assertions can show the gap at the base)
<<<OLD
- (e) Each new test against its old self: (a), (c) second half, (f) at the base (a scratch tree at the base holding your `sw_*` tests) must show the gap (a clean share asked T3 at the base: quote it), and PASS at your head.
OLD>>>
<<<NEW
- (e) Each new test against its old self, in a scratch tree at the base holding your `sw_*` tests: the T2 assertions, namely (a), the first half of (c), the opposite case of (d), the opposite case of (f) and the clean half of (h), must FAIL at the base (a clean share asked T3 at the base: quote it) and PASS at your head. The T3 assertions pass at both heads, because the base asks every share at T3 (`action.rs:627`, `engine.rs:574-577`); what guards them is Item 4's reds, not this step.
NEW>>>

### REPLACE 9 (PL-3 cannot change an answer; it becomes a control, and a real loosening is added)
<<<OLD
PL-3 `share_flagged` set for every tool, not only shares, to `Some(false)` (must show no difference outside shares if the policy ignores it, so this plant tests the comparer's own reach: say which). The unplanted head's comparison must pass, exit 0.
OLD>>>
<<<NEW
PL-4 only `text` scanned (a flagged shape in `re` reads clean; the corpus must hold such calls). PL-3 is a CONTROL, not a loosening: `share_flagged` set to `Some(false)` for every tool that is not a share. Its comparison must PASS (exit 0), because the policy reads the field only for a `Content` target, which only the share arm builds (`action.rs:450`, `engine.rs:574-577`, and the share grant `:1449-1454`); a difference there is `STOP Q<n>`. The unplanted head's comparison must pass, exit 0.
NEW>>>

### REPLACE 10 (the check brief must not count an equivalent mutant as a merge stopper)
<<<OLD
(the `Kind::Share` condition, the "all clean" rule, `None` on unscannable input, `None` on a panic, the decoded-string scan, the field list of R1);
OLD>>>
<<<NEW
(the "all clean" rule, `None` on unscannable input, `None` on a panic, the decoded-string scan, the field list of R1). The `Kind::Share` condition is NOT among them: removing it changes no answer at `d3f9f3f` (the policy reads `share_flagged` only for the share arm's `Content` target, `action.rs:450`, `engine.rs:574-577`, `:1449-1454`), so its mutant is equivalent and its survival is a Note;
NEW>>>

### REPLACE 11 (W-8: the card shows at most 1 000 characters, not the full input)
<<<OLD
**The card and the activity line also print the full outgoing input, the secret included** (`engine.rs:1582`): that is existing behaviour of the policy crate (forbidden here), unchanged by this lane, kept in memory only (`activity.rs:4-5`).
OLD>>>
<<<NEW
**The card and the activity line also print the outgoing input, cut to its first 1 000 characters with a marker, a secret among them included** (`engine.rs:1582` passes it through `visible`, `crates/coagent-policy/src/text.rs:6`, `:38-60`): that is existing behaviour of the policy crate (forbidden here), unchanged by this lane, kept in memory only (`activity.rs:4-5`). One consequence is new with this lane: a clean send longer than the card shows is now asked at T2, and nobody but the scanner has read the part the card cuts off.
NEW>>>

### REPLACE 12 (the sentences the docs carry on what the lane does NOT protect, without claiming more)
<<<OLD
What the promise does NOT cover (say each in the words and at the landing): a hand `send` over IPC is not gated and not scanned (G47; `docs/DAEMON.md:997-1005`); the scanner flags shapes, not secrets (`docs/SCANNER.md:22-25`); the scan is of the call Claude Code showed the gate, not of the bytes `cmd_send` later receives (W-4).
OLD>>>
<<<NEW
**What this does not protect** (`docs/DAEMON.md` §8 carries these sentences, adjusted only to what the seat measured, and the landing says each):
1. The scan blocks nothing. It changes the tier and the reason line of the question only. A flagged share the owner approves goes out unchanged, and under `dontAsk` every share is refused, clean or not.
2. The scan reads the tool call Claude Code showed the gate, not the bytes the daemon sends. The bytes take IPC `send` → `cmd_send` (`ipc.rs:362-370`, `engine.rs:1333-1338`, `:2064`) with no policy call. That the MCP server forwards the same text it was shown is reasoned, not measured (W-4). A program running as the same user can send over IPC with no question and no scan (G47; `docs/DAEMON.md:997-1005`).
3. The scanner flags shapes, not secrets (`docs/SCANNER.md:22-25`). A secret it does not recognise passes as clean, and that share is asked at T2.
4. A clean share is still asked, not allowed, because the daemon's policy state holds no session approval, resource memory or grant (`gate.rs:241-252`). A later lane that adds a grant makes the policy's "auto unless flagged" share grant (`engine.rs:1449-1454`) reachable for clean shares.
NEW>>>

### REPLACE 13 (Item 5 points DAEMON.md at those sentences)
<<<OLD
and that the scanned text is the gate's copy (W-4) and a hand `send` is not scanned (pointing at `:997-1005`, which is not edited).
OLD>>>
<<<NEW
and the four sentences of "What this does not protect" under the promise (pointing at `:997-1005`, which is not edited).
NEW>>>

### REPLACE 14 (landing words: no "anything", no "every time", no "in full")
<<<OLD
- (i) "Before your Claude sends anything to the other side, CoAgent now checks the text for things that look like passwords, keys and tokens.
OLD>>>
<<<NEW
- (i) "Before your Claude sends a message to the other side with CoAgent's send tool, CoAgent now checks the text for things that look like passwords, keys and tokens.
NEW>>>

### REPLACE 15 (the model's words rule ends with the space of a statement; here that is "still asked")
<<<OLD
no "never", "every", "only" or "always" without a row that covers the whole space it speaks of ("measured on these shapes" otherwise).
OLD>>>
<<<NEW
no "never", "every", "only" or "always" without a row that covers the whole space it speaks of ("measured on these shapes" otherwise). For a statement that a share is still asked, the space includes the policy's steps [9] to [11] (session approval, resource memory, a grant: none in the daemon's state, `gate.rs:241-252`), `dontAsk` (a refusal, not a question) and the link-closed path (`engine.rs:827-847`).
NEW>>>

### REPLACE 16 (NOT ESTABLISHED: two items are now settled)
<<<OLD
where the daemon's stderr goes and whether a panic message there would be kept (W-7); that a T2 share ask at `TerminalPrompt` renders with no other text change (the card's options are not printed by `render_card`, `gate.rs:564-598` [DR]); 
OLD>>>
<<<NEW
whether a caught panic's message holds part of the scanned text (W-7; REASONED from the standard library's slice-error message, not read; the second reader READ that the desktop app keeps the daemon's stderr as `<service>/coagentd.log`, `apps/desktop/src-tauri/src/service/daemon.rs:89-92`, `:149`, and that `render_card` prints no card option, `gate.rs:564-598` read whole, so a T2 card's extra option never reaches the reason); 
NEW>>>

### REPLACE 17 (the scan's time on the engine path must be measured once)
<<<OLD
`bash scripts/red-controls-scanner.sh` once at the head, to show the scanner crate's own reds untouched.
OLD>>>
<<<NEW
`bash scripts/red-controls-scanner.sh` once at the head, to show the scanner crate's own reds untouched. One timing row (release build, scratch harness): `share_verdict` on a `tool_input` holding a `text` of `MAX_SCAN_BYTES` bytes of each of the scanner's slowest shapes (`docs/SCANNER.md:106-130`), plus a hostile `re` filling the rest of the 128 KiB request line. Quote the largest time against `HOOK_DEADLINE_SECS` = 10 s (`crates/coagent-hook/src/main.rs:35`). The scan runs inside `cmd_gate` on the engine (`engine.rs:2317-2326`), so every other IPC command waits for it; over 1 s is `STOP Q<n>`.
NEW>>>

### REPLACE 18 (differential: under dontAsk only the tier word moves; how the comparer reaches the scanner)
<<<OLD
computed by the comparer from the corpus input with the scanner crate called directly): its reason's tier word `T3` → `T2`, and the reason text `shares content that was flagged or not scanned` gone from it (the `why:` clause, or the `NoHumanSurface` text under `dontAsk`);
OLD>>>
<<<NEW
computed by the comparer from the corpus input: the comparer applies RULING R1's rule in its own code and gets each string's verdict from a helper binary in your scratch folder that depends on `coagent-scanner` by path): its reason's tier word `T3` → `T2`, and the `why:` clause's text `shares content that was flagged or not scanned` gone from it; under `dontAsk` the `NoHumanSurface` text never holds that sentence (`engine.rs:237-241`), so there only `(Share, T3)` → `(Share, T2)` may differ;
NEW>>>

### REPLACE 19 (test (c): the clean 64 KiB fixture must be clean for the scanner and pass the policy's free-text bound)
<<<OLD
(the event must stay under the hook's 128 KiB request bound, `limits.rs:72`; say the event size);
OLD>>>
<<<NEW
(the event must stay under the 128 KiB request line, `limits.rs:72`, which the hook checks at `crates/coagent-hook/src/main.rs:110`; say the event size). Build the clean text from short lower-case words and spaces (no upper-case `NAME=`, `docs/SCANNER.md:45`; no run of 24 or more, `:48`), and show `coagent_scanner::scan` returns `Clean` for it before the test uses it. The policy's free-text check reads only its first 1 200 characters (`action.rs:217`, `:639`) and denies above `MAX_FREE_WORK` (`:228`, `:610`): if the base answer is a deny, `STOP Q<n>`;
NEW>>>

### REPLACE 20 (the sister lane CONVERSATION appends to the same three places)
<<<OLD
- **CONVERSATION** (G52): this lane touches no `ipc.rs`, `engine.rs`, `store.rs`.
OLD>>>
<<<NEW
- **CONVERSATION** (G52): this lane touches no `ipc.rs`, `engine.rs`, `store.rs`. Both lanes append to `crates/coagent-daemon/build.rs` (CONVERSATION's draft: a `COAGENT_RED_CV` block), to `scripts/red-controls-daemon.sh` and to the end of the `docs/DAEMON.md` tests table. Keep each of your appends one contiguous block so that a merge keeps both sides. Neither block names the other's variable; the coordinator's merge-in addendum for the lane merged second adds it.
NEW>>>

### REPLACE 21 (two standing sentences of the model's header)
<<<OLD
(every pointer below rests on those paths being as at `d3f9f3f`).
OLD>>>
<<<NEW
(every pointer below rests on those paths being as at `d3f9f3f`). If main is another commit that passes both, cut from it and say which. Every `BACKLOG.md` line number below is at `d3f9f3f` (2267 lines, `wc -l`, read by the second reader): find each line again by its text at your base and quote both numbers.
NEW>>>

### REPLACE 22 (a red for "None on unscannable input")
<<<OLD
- `sw_panic_as_clean`: a caught panic becomes `Some(false)`. Red on (i).
OLD>>>
<<<NEW
- `sw_panic_as_clean`: a caught panic becomes `Some(false)`. Red on (i).
- `sw_nonstring_skipped`: a number, boolean, array or object value is skipped instead of giving `None`. Red on (d) (`text` a number beside a clean `kind`). Opposite that stays green: (d)'s clean string case.
NEW>>>

### REPLACE 23 (Item 5's BACKLOG entries: name the log file, and record the POLICY.md sentence that is false)
<<<OLD
one OPEN entry for W-4 and one for W-7 (if R4 = (a)).
OLD>>>
<<<NEW
one OPEN entry for W-4; one for W-7 (R4 = (a), ruled), naming the file a panic message reaches when the desktop app runs the daemon (`<service>/coagentd.log`); and one OPEN entry that `docs/POLICY.md:274-275` says "the exact outgoing content is shown" while the card shows at most its first 1 000 characters (`engine.rs:1582`, `text.rs:6`).
NEW>>>

### REPLACE 24 (landing (ii) and the known limit on the card)
<<<OLD
instead of the strict kind; you are still asked every time."
OLD>>>
<<<NEW
instead of the strict kind; you are still asked, as before (in a mode that answers nobody, it is refused, as before)."
NEW>>>

### REPLACE 25 (landing known limits: the card is cut, and the scan blocks nothing)
<<<OLD
the question shows the outgoing text in full, as before (W-8).
OLD>>>
<<<NEW
the question shows the first 1 000 characters of the outgoing input, as before, so in a long clean send only the scanner has read the rest (W-8); the check blocks nothing by itself: what you approve goes out.
NEW>>>

## NOT READ / NOT ESTABLISHED
- NOT READ: the draft's sources beyond the lines cited above, in particular:
  - `families.rs`;
  - the scanner tests other than `t08_docs.rs`;
  - `docs/SCANNER.md` beyond `:1-60`, `:92-100`, `:150-160`, `:256-290`;
  - `docs/DAEMON.md` beyond `:905-940` and `:990-1010` (the tests table at `:1158` was not opened);
  - `cmd_send`'s body (how it checks `re`, `audience` and the 16 KiB bound);
  - `engine.rs` beyond the cited ranges;
  - the policy's `session_scope` beyond `:1466-1470` and `approval_allows`/`memory_allows`;
  - `la_wrap.rs` beyond `:735-760`, `:1285-1305`, `:1635-1655`;
  - `p1p_support/mod.rs` beyond `:28-29`;
  - notes 21, 25, 26 and 33, and the STATUS and verdict files the draft cites (its [CF] lines are not re-checked);
  - the WIN-SECURITY draft beyond `grep` hits;
  - the CONVERSATION draft beyond `:8-65` by `grep`;
  - the model brief beyond `:1-8`, `:155-172`, `:186-192`;
  - the standard library's source for the slice-error message.
- NOT ESTABLISHED:
  - whether a panic message holds part of the text (REASONED only);
  - whether `la_wrap.rs`'s send lines reach the real gate (left to Item 0 (2));
  - the scan's time in a release build (REPLACE 17 orders it);
  - that Claude Code hands the MCP server the input the hook saw (W-4, as the draft says);
  - whether `cmd_send` refuses a free-text `re`;
  - whether the desktop app's log rotation keeps more than `coagentd.log.1`.
- Every OLD text above was counted in the draft before this file was finished: each occurs exactly once (program run by the second reader; result in the reply).
