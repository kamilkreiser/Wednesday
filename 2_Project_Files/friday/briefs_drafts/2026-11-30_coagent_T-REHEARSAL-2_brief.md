This brief was drafted by an in-session drafter and ruled by the coordinator; her rulings on its open points are the last section, `## RULED BY THE COORDINATOR ON THE OPEN POINTS`, and bind you. Nothing below was run except the drafter's read verbs, marked [RAN]; every judgement about the code is marked [DR], the drafter's reading, not run.

This brief is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. You are a NEW seat, T-REHEARSAL-2, with no memory of earlier seats; you run on Opus. You RE-REHEARSE, on this Mac, on loopback, the owner's session sheet that was rehearsed on 2026-11-29 at `4aa9104`, at TODAY's main `945087df630682d89bba4751ab79371842472471`, and write down what really happens. You change NOTHING in the repository: no branch, no commit, no push, no worktree under `coagent/worktrees/`. Your STATUS file is `coagent/5_Project_History/STATUS_T_REHEARSAL_2.md` (in `/Volumes/Laptop-DEV/!CODING/Claude to Claude/`); all replies and questions go there. Its last line always begins with exactly one of `IN PROGRESS`, `STOP Q<n>`, `READY T-REHEARSAL-2`. What wakes the coordinator is that last line (a background wait reads it); a question written anywhere else is not seen. You have no mailbox.

**How to read every figure below.** Nothing in this brief was run by the coordinator or its drafter except the read verbs marked [RAN] (2026-11-30). Every expected text in the sheet you start from was seen on 2026-11-29 at `4aa9104`, with other programs than the ones you will build: the rehearsal exists to replace each with what you see at `945087d`. Where what you see differs from the sheet, the SHEET is wrong, and you correct the sheet; you never explain a difference away.

## 1. Inputs (all read-only for you)
- **The sheet you re-rehearse:** `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/28_T-session-sheet_REHEARSED_2026-11-29.md` (273 lines by `wc -l` [RAN]; read it WHOLE first): its part 0 (limits L1 to L15), part 3 (the owner's 25 steps), part 4, and its tag table.
- **What the first rehearsal did:** `28b_STATUS_T_REHEARSAL_2026-11-29.md` beside it (171 lines [RAN]; read WHOLE): its set-up commands, the stand-in method, its controls for steps 17 to 20, its process record and its lapses (two pids not read from `ps`, one `cd`: do not repeat them). Its evidence folder `coagent/5_Project_History/2026-11-T-rehearsal/` exists ([RAN] `ls`); read it if you need a 2026-11-29 capture, never write in it.
- **The draft sheet** `27_T-session-sheet_DRAFT.md` beside it (366 lines [RAN]): read its part 2.1 (preparation), 2.3 (preconditions P1 to P10) and 5 (the rehearsal plan, stand-in set-up and per-step table). Every `4b1a942` or `4aa9104` in them is `945087d` for you.
- **The PC side, for names only:** `28a_WO-T_command_list_DRAFT_2026-11-29.md` beside it (61 lines [RAN]). The PC is being prepared in parallel from `945087d` by a helper there; nothing of it is yours.
- **What changed (re-run each yourself, in your clone):** `git ls-remote origin main` read `945087df630682d89bba4751ab79371842472471` [RAN]; `git log --oneline 4aa9104..945087d` lists 8 commits [RAN]; `git diff --stat 4aa9104 945087d` lists 25 paths, 1656 insertions, 234 deletions [RAN], none under `crates/coagent-hook`, `crates/coagent-policy`, `crates/coagent-cli`, `preview/`, `crates/coagent-daemon/src/{main,watch,audit}.rs`, the four `win_*.rs` tests or `crates/coagent-mcp/tests` (a `--stat` restricted to those printed nothing [RAN]). Two changes, in plain words: (i) **the gate now ties a read (`inbox_read`, `wait`) to one call**: a witness is recorded only for a `PreToolUse` carrying a `tool_use_id` (`crates/coagent-daemon/src/gate.rs:143`, `:392`), the plugin's MCP server forwards Claude Code's `params._meta["claudecode/toolUseId"]` as `call_id` (`crates/coagent-mcp/src/main.rs:355-366`, `:499`), and a read whose `call_id` is not byte-equal to the witness's is refused `gate_missing` (`gate.rs:455-478`; `engine.rs:2009`); (ii) **the audit log blanks more addresses** (owner ruling C-29): an address before a `:` and a `/`- or `~`-led target or a `.git` token is now blanked unless the user is `git`, and an address glued to a following link is blanked (`crates/coagent-audit/src/redact.rs:717-724`, `:968-998`). Section 8 says, step by step, where these can change what the owner sees.
- **The gate lane's open limit**, to be said to the owner: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_GATE_BIND_R2_verdict.md`, section "For the owner, in plain words", item 4 (verbatim): "Still open, as before: a program running as you that learns a call's id can still read with it, and the plugin path was measured on one Claude Code version only." `docs/DAEMON.md:857-876` at `945087d` names that version: Claude Code 2.1.332 [RAN grep].
- **Two things the gate lane's runs met on 2026-11-30 that the sheet does not mention** (`coagent/5_Project_History/STATUS_GATE_BIND.md`, [RAN] grep): (a) `:260`: in both of its runs the model called `ToolSearch` before `wait`, and Claude Code asked a question whose reason read `coagent asks: ToolSearch (Other, T2); targets: input: {"max_results":5,"query":"select:mcp__plugin_coagent_link__wait"}; …` (the first rehearsal saw none); (b) `:304`: one session did not end on two Ctrl-C ("the prompt stayed") and needed `/exit`. Look for both and write what you see.
- **Never** cut from, build in or read the working tree of the LOCAL branch `main` of the project checkout: clone as the draft's part 2.1 item 1 says, into your scratch, and check out the commit `git ls-remote origin main` gives you, detached. If it is no longer `945087d`: `STOP Q6` with what it reads (another lane is open from `945087d`; see section 5).

## 2. The coordinator's rulings for this rehearsal
1. **Base:** `945087df630682d89bba4751ab79371842472471`, the version the owner will test (his ruling, section 3). Every `4aa9104` in the corrected sheet becomes `945087d`; every `file:line` you keep is re-read at `945087d` or marked "not re-read".
2. **No restart in the sheet** (unchanged): the limit L12 stays.
3. **Reading the audit log:** steps 18 and 20 stay as rehearsed on 2026-11-29 (the raw `grep -a`), with the same positive and negative controls (28b lines 70-75). If either does not show the two lines cleanly: mark it "dropped: the log's stored form is not readable this way" and say what the files hold (`ls -la`, sizes, `file`); do not invent another reader.
4. **Model runs: GRANTED by the owner, quoted in section 3.** Up to 3, counted.
5. **The PC's Claude:** headless, as on 23 November. Nothing of the PC is yours (section 5).
6. **The Yes rule** ("Yes to every question naming coagent, link or ToolSearch; No otherwise") stays; you write the REAL text of every question into the sheet, and their number. If a `ToolSearch` question comes, the sheet says how many questions came and that the number can differ by one between runs (only if you saw it, or name the gate lane's record as the source and say it was not seen in this rehearsal).
7. **Sign-in:** as on 2026-11-29: record whether `CLAUDE_CONFIG_DIR` is set and its last path component; L15 stays.
8. **The stick:** the folder stand-in, as on 2026-11-29. The volume name stays "read on the day".
9. **L4** keeps its owner wording and gains, from what you read and see, one sentence on the call binding (section 8).
10. **L10** is rewritten from what step 18 shows at `945087d`; it names owner ruling C-29 and claims for the owner only the plain address the sheet uses (the other forms are read, not seen, and say so).
11. **A new limit L16** carries the gate verdict's item 4 (section 1) in the owner's words, with what you read for it at `945087d` and the `claude --version` you ran.
12. **The owner's folders:** `/private/tmp/c2c-t` stays his root in every block; `BIN=/private/tmp/c2c-tbuild2/target/debug` in every block (your build, section 4.A); the corrected part 2.1 item 5 names `setup.sh /private/tmp/c2c-t /private/tmp/c2c-tbuild2/target/debug`.
13. **The home-network relay** is covered by the owner's earlier ruling for each Windows test session; YOUR rehearsal never listens off loopback (section 4).

## 3. The owner's grant for model runs (verbatim, live board 2026-11-30 11:00:23)
> Decision general-c2c-t-session-rehearsal-runs-1130: a — Test today's version; yes, up to 3 short runs to rehearse it

What it covers (the coordinator's record of it): the smallest current model only; the rehearsal of this sheet at today's version only; on this Mac; the count used is reported to him. NOT covered: any other model, any run for another purpose, anything on the PC, a fourth run, a rehearsal of a later version (a new ask).
- **A run** = one start of `claude` (interactive or `-p`). Before EACH start, append one line to `/private/tmp/c2c-tbuild2/model_runs.txt`: the output of `date '+%F %T'`, the run's number, the model id, its purpose. Start run N only if the file holds N-1 lines. A run that fails still counts. Copy the file into the evidence folder at the end.
- **The model id** is read at run time, never typed: `python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["levels"]["haiku"]["model_id"])' /Volumes/Laptop-DEV/FRIDAY/0_Brain/dashboard/data/models_latest.json` (printed `claude-haiku-5-5` for the drafter at 2026-11-30 [RAN]; read it again), written as the one line of `/private/tmp/c2c-treh2/model.txt`, passed with `--model`. Quote the id in STATUS.
- **Planned use:** ONE run carries the whole Mac side that needs Claude Code: steps 10, 11, 13, 14, 15 and 22, in one session, as on 2026-11-29 (28b line 107: one run). Runs 2 and 3 are kept for a repeat after a correction you understand and have made (in the sheet or your own set-up, never in the product). **When `model_runs.txt` holds 3 lines: no further start;** write what is still unrehearsed and stop with `STOP Q3`. Never a 4th line.
- **Everything that needs no model is rehearsed BEFORE run 1** (section 4.B, order), so the run is spent only on what needs Claude Code.

## 4. What you do (CLOSED list, in this order; anything else is a `STOP Q<n>`)
**A. Prepare (the draft's part 2.1 items 1 to 4).** Scratch roots `/private/tmp/c2c-tbuild2` (clone, target, your helpers, `model_runs.txt`) and `/private/tmp/c2c-treh2` (the rehearsal root, made by `setup.sh` itself, never by `mkdir` first). Neither existed at 2026-11-30 [RAN `ls /private/tmp`]; if either exists when you start: do not reuse and do not remove it; use the same name with a suffix `-<6 hex>` everywhere and say so (the corrected sheet then names YOUR build folder in every block). `/private/tmp/c2c-tbuild` and `/private/tmp/c2c-treh` (the first rehearsal's, built at `4aa9104`) and `/private/tmp/c2c-gbm*` (the gate lane's) are not yours: never read into a block, write, move or remove anything in them. Build as item 2 says (section 6's heavy-run rule first); record the commit, `claude --version`, and the SHA-256 and size of the four programs. Socket path `/private/tmp/c2c-treh2/h/ipc/daemon.sock` is 40 bytes (at most 103: draft P10).
**B. Rehearse every owner step (28's part 3, the draft's part 5 for the set-up and per-step table), in this order:**
1. **Without a model:** steps 1, 2, 3; the stand-in guest (step 4); step 5 and its branches as 28b line 46 ran them; step 7 (stand-in join); step 8 (at once and after 5 s); step 9; the stand-in's C2T-1 send (as 28b line 53). Then ONE control that is not an owner step: a hand `inbox_read` on the GATED host with no arguments, expected refused `gate_missing` with `unread` unchanged before and after (a read, never a send: L5). Its answer goes in STATUS only.
2. **Run 1:** steps 10, 11, 13, 14, 15 (with the stand-in's C2T-4 reply after C2T-3 arrives, as 28b line 56), then 22.
3. **Without a model again:** steps 17, 18, 19, 20 with 28b's controls, 21 (stand-in), 23, 24, 25.
With these additions:
- Before the relay starts and after step 25: `lsof -nP -iTCP -sTCP:LISTEN` filtered to your own processes, quoted. **A listener of yours on any address other than `127.0.0.1` or `::1`: stop that process at once and `STOP Q2`.** Port 7443 in use by something that is not yours: use another free port everywhere, say so, and keep 7443 in the owner's sheet.
- The interactive Claude Code session runs in a tmux server OF YOUR OWN (`tmux -L treh2 …`), never in the default server (the coordinator's cockpit lives there: never list, send to or kill anything in it). Unset your own session variables first, as 28b line 51 lists them, and say which you unset. You answer its questions by the Yes rule. A question that names none of `coagent`, `link`, `ToolSearch`: answer No, quote it whole, go on if the session allows, and list it under DIFFERENT. Capture EVERY question and the final screen to a file under `screens/` BEFORE you answer or leave it.
- **If the gate refuses the read in the real session** (step 13 or 15: Claude Code shows a refusal such as `coagent: the daemon refused (gate_missing).` [DR, `coagent-mcp/src/main.rs:346`], or `h.log` shows `gate: a Wait call arrived without a witnessed tool call; nothing released` [DR, `engine.rs:2016`]), that is the most important possible finding. Capture the screen and the whole `h.log` at once; do NOT retry, do NOT reword the prompt, do NOT start another run, do NOT read the inbox by hand; end the session (`/exit`), stop your processes (the rule below), and write `STOP Q5` with exactly what the screen and the log showed, `claude --version`, and the count in `model_runs.txt`.
- Step 22: press Ctrl-C twice and capture the screen; if the prompt stays (the gate lane's record, section 1 (b)), type `/exit` and Enter, capture again, and write in the sheet what you saw.
- Every process you start, you record WHILE IT RUNS (pid, command line, start time from `ps -o pid,lstart,command`; the Claude Code session and the stand-in guest included: the first rehearsal missed both), and at the end you stop each one by its recorded pid, after reading its command line again from `ps` in the same command; then `pgrep -lf coagentd`, `pgrep -lf 'coagent relay'`, `pgrep -lf 'claude --model'` quoted. A process that is NOT in your record (other lanes run their own): never touch it; say it was there.
- Settings checksums before and after (`preview/demo/checksums.sh` from YOUR clone), the diff quoted WHOLE; a non-empty diff is `STOP Q4` with the diff.
- For each "expected 0" count (28b lines 70-77): the positive control FIRST (a string you know is in that very file), then the count, with `/usr/bin/grep` (28b line 68: the tool shell's `grep` is a wrapper). If no string of that kind exists in the file, say so and report the count as "unproven". Add to `h.log`'s counts: `gate: a ` … `without a witnessed tool call` (expected 0) against the positive control `gate: ask`.
- Steps 12, 16 and 21 (the PC) are not rehearsed: "PC: not rehearsed on the Mac". Steps 4 and 7: "rehearsed with a Mac stand-in". Step 6: not rehearsed (a folder).
**C. Write, in the evidence folder `coagent/5_Project_History/2026-11-T-rehearsal-2/` (new; if it exists, `STOP Q1`):**
- `29_T-session-sheet_REHEARSED_2026-11-30.md`: 28's parts 0, 3 and 4 WHOLE, with: every "You should see" replaced by what THIS rehearsal showed, each copied from a capture file named in STATUS; every block exactly as it ran except `R=`, the address and the stick folder (which stay the owner's, and you say which three things differed); `BIN=/private/tmp/c2c-tbuild2/target/debug` in every block; every step still starting with `MAC:` or `PC:`; the limits table re-read at `945087d` with each line's "Read or seen" redone (L4, L10, L16 per section 2); and at the end a tag table against the 2026-11-29 sheet: MATCH, DIFFERENT (old text, new text) or NOT REHEARSED (why).
- `STATUS`-side table (in your STATUS file): one row per owner step: the block as run, the output WHOLE, the 2026-11-29 sheet's text, the tag, the capture file.
- Copies of `r.log`, `h.log`, `g.log`, the activity view's screen as text, both checksum files, `model_runs.txt`, and `screens/`. Not copied: `relay.id`, `identity.key` files, the stick folder's line files.
- No WO-T command list (the PC order at `945087d` is the coordinator's and already out). If a name in 28a no longer matches what a PC step of the sheet says, list it under FOUND-SHEET in STATUS.
**D. Stop everything you started (B's rule), then the Final (section 7).**

## 5. NOT yours (say so in STATUS)
The PC and its helper; any mail; any listener off loopback; the owner's real session and his root `/private/tmp/c2c-t` (does not exist [RAN]; you never make it); the first rehearsal's folders and evidence; any change under `coagent/2_Project_Files` or any worktree (another lane, GATE-BIND-B, works in `coagent/worktrees/gate-bind-b` cut from `945087d`, and may change the gate's question text when it lands: never read from, write to or stop anything there); `BACKLOG.md` (a product defect you find goes in STATUS under FOUND, with the step that showed it: the coordinator files it); `coagent/1_Project_Definition/CLARIFICATIONS.md`; anything under `/Volumes/Laptop-DEV/FRIDAY/` (read-only: the coordinator copies your sheet and STATUS into its reference folder as `29_…` and `29b_STATUS_T_REHEARSAL_2_2026-11-30.md`); a hand-typed `send` on the GATED host (L5: hand sends only on the ungated stand-in guest).

## 6. Rules
- **The project's safety rules bind you** (`coagent/CLAUDE.md`, read WHOLE): nothing at user scope (`--plugin-dir` only); settings checksummed before and after; `--model` from the file, never typed; short prompts (the sheet's own); a timeout on every non-interactive command; model runs counted (section 3); never delete; nothing beyond loopback.
- **Rule 3's first sentence ("Stay inside `coagent/`") is lifted for `/private/tmp/c2c-tbuild2` and `/private/tmp/c2c-treh2` alone** (or their suffixed names, 4.A), and for nothing else: the sheet the owner will paste names `/private/tmp/c2c-t` and the build folder under `/private/tmp`, and the daemon's socket path must stay at most 103 bytes (draft P10; `docs/DAEMON.md` §2), which a root under `coagent/` (its path holds `!CODING` and spaces) does not give. Everything else you write stays inside `coagent/`. Rule 3's second sentence holds in those folders too: a file you must set aside is moved into `/private/tmp/c2c-tbuild2/_quarantine_2026-11-30/`, never removed, and you say so.
- **STOP rule.** Anything not settled here, a step you cannot run as written and cannot correct from what you see, a difference you cannot explain from the code: the question in STATUS, last line `STOP Q<n>`. Do not guess. `STOP Q1` to `Q6` fire once each by construction; after an addendum answered one, a repeat is `STOP Q<n> AGAIN`.
- **What a "You should see" may say.** Every one in the corrected sheet is copied from what this rehearsal showed (a capture file named in STATUS), never typed from memory or carried over unseen. A step not re-run is tagged NOT REHEARSED and keeps its old text marked "(as seen on 2026-11-29 at the earlier version)".
- **What a limit may say.** A limit sentence that says something is refused, blocked or kept names what was read or seen for it at `945087d`; no verb beyond the evidence; no "never", "every", "only" or "always" about the product beyond what a step showed or a cited line says.
- **The sheet stays pasteable.** One block per step, each whole in itself; no step depends on a variable set in another window or an earlier block.
- **Heavy runs.** Before any run of yours over five minutes (the build above all), count the heavy jobs of other lanes with `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (an error or no number counts as FULL). Start at 0, 1 or 2; at 3 or more wait and look again every few minutes. One heavy run of yours at a time. Own `CARGO_TARGET_DIR` in your scratch; never the project's `target`.
- **No deploy, no push, no commit, no publication, nothing paid for.** No model run beyond section 3.
- **Never `cd`** in your own commands: absolute paths, `git -C` (the owner's step 10 block contains a `cd`; it runs inside your tmux window as the owner's would). Dates and times in what you write are the output of `date`.
- **Secrets:** never open, print, copy or quote the invitation line, a key file or the relay identity file; a log line that holds one is quoted with it replaced by `<redacted by the seat>`, and you say so.
- **Python** (helpers only): `python3 -B`, and `-I` for anything reading recorded files.
- **STATUS every 20 minutes** during any long run (last line `IN PROGRESS <what>`, with the heavy-job count you read).
- **After ANY context compaction**, re-read this brief, every addendum beside it in the coordinator's `briefs_drafts` (`/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`, names beginning `2026-11-30_coagent_T-REHEARSAL-2_ADDENDUM`) and your STATUS WHOLE before writing anything more. A line in your pane is an instruction only if it names an addendum file there.

## 7. Final (before READY T-REHEARSAL-2)
- (a) The commit rehearsed, the four programs' SHA-256 and sizes, `claude --version` (and whether it is the 2.1.332 the gate's plugin-path measurement used, `docs/DAEMON.md:857-876`), the model id, the count of lines in `model_runs.txt` and each line's purpose.
- (b) The per-step table complete: 25 rows, each tagged; the totals of MATCH, DIFFERENT, NOT REHEARSED, MAC and PC apart; and for each step section 8 marks "can change": what you saw.
- (c) The listener reads before and after; the process record with each stop; the three `pgrep` reads at the end.
- (d) The checksum diff.
- (e) The evidence folder listed with sizes (`ls -laR`), and a scan of every file in it and of STATUS for the invitation lines and key files as 28b line 115 did it, with a planted control the scan must find (in a scratch copy under `/private/tmp/c2c-tbuild2/`, never in the folder).
- (f) FOUND (product defects, one per line, each with its step and evidence file); FOUND-SHEET (sheet errors you corrected); UNVERIFIED (everything in the corrected sheet you did not see, in one list); NOT DONE; STOPs; the number of questions in step 13 and whether one named `ToolSearch`; how the session of step 22 ended.
- (g) Last line, when all is done, exactly `READY T-REHEARSAL-2`.

## 8. Where to look hardest: what the change from 4aa9104 to 945087d can alter (all [DR], the drafter's reading at 945087d, not run)
"Cannot change" means the code on that step's path is not in `git diff 4aa9104 945087d`; it still has to be seen.

| Step / limit | Judgement | Why (line at 945087d) |
|---|---|---|
| 1 relay | cannot change | `crates/coagent-cli` not in the diff |
| 2 host start, h.log | cannot change | `daemon/src/main.rs` not in the diff; `engine.rs` hunks only at :1258-1300 and :1982-2020 (reads) |
| 3, 8, 17 status blocks | cannot change | status code not in those hunks; `audit.rs` not in the diff (17's number follows step 13: if 13's sends do not happen, 17 changes) |
| 4, 7 stand-in / PC start, join | cannot change | invite/join not in the hunks; the four `win_*.rs` unchanged |
| 5 invite, `end` | cannot change | as 4 |
| 6 eject | cannot change | no code |
| 9 activity header | cannot change | `watch.rs` not in the diff (`HEADER` at `watch.rs:50`) |
| 10 Claude start | cannot change (code); unknown (Claude Code's own screens) | `preview/` and the plugin template not in the diff; the trust and Chrome questions are Claude Code's |
| 11 `/mcp` | cannot change | `coagent-mcp` diff touches only `tools/call` for `inbox_read`/`wait` (`main.rs:353-372`, `:390`, `:400`, `:499`) |
| 12 PC agent | cannot change | the PC is ungated: `call_id` "accepted and ignored" without `--gate` (`ipc.rs:18`); not rehearsed |
| **13 wait, two sends** | **can change** | the read releases only if `coagent-mcp` forwards an id byte-equal to the hook event's `tool_use_id` (`mcp main.rs:355-366`; `gate.rs:392`, `:455-478`; `engine.rs:2009`); measured on 2.1.332 only (`DAEMON.md:857-876`). The question texts: the hook and policy are not in the diff, and the verdict's (3) found 1,266 hook answers equal to the base's. The count of questions can differ by a `ToolSearch` question (model behaviour, not this diff; section 1 (a)) |
| **14 activity view** | **can change** (numbering only) | `watch.rs` unchanged and 1,230 activity lines equal (verdict (3)); an extra `ToolSearch` decision would add an entry |
| **15 second wait** | **can change** | as 13; and "two calls for the same tool share one slot" (`DAEMON.md:866-868`) |
| 16 PC end | cannot change | as 12 |
| 18, 20 previews | cannot change for the sheet's text | `owner-test@example.org` ends the text, with no `:` after it; the changed lines are the colon test (`redact.rs:968-998`) and the glued-link doc (`:720-724`) |
| 19 seal | cannot change | `audit.rs`, `coagent-audit-host` not in the diff |
| 21, 23, 24, 25 stops | cannot change | stop paths not in the hunks |
| **22 leave Claude** | **unknown** | Claude Code's behaviour; section 1 (b) |
| L1, L2 | cannot change | `main.rs:118`, `:136`; texts `engine.rs:98`, `audit.rs:55` (same lines as at 4aa9104) |
| L3 | cannot change | `audit.rs:11-16` (line 15 re-read) |
| **L4** | **can change** (needs a sentence) | `DAEMON.md:816` unchanged ("linked or not"), but reads are now bound to the call, not the session (`DAEMON.md:1102`) |
| L5 | cannot change | `engine.rs:1255` `Command::Send` unchanged; doc moved to `DAEMON.md:878-886` |
| L6 | cannot change | the IPC list (now `ipc.rs:34-48`, `COMMANDS`, 13 names) still has `audit_seal` and no read or verify command |
| L7 | cannot change | `docs/POLICY.md:29`; `watch.rs:50` |
| L8 | cannot change | doc moved to `DAEMON.md:1009-1012` |
| L9 | cannot change (wording); its citation moved | `DAEMON.md:887` |
| **L10** | **can change** | `redact.rs:717-724`, `:968-998` (C-29); 28's "Addresses glued to a web link: not tried" is now read as masked |
| L11, L12, L13 | cannot change | not in the diff (`M0-OUTCOMES.md:250-251`, `:319` same lines) |
| **L14, L15** | **unknown** | Claude Code's version and sign-in folder, not the repository |
| L16 (new) | new | verdict item 4; `gate.rs:26-28` comment; `DAEMON.md:857-876` |

## FINDINGS AGAINST THE COORDINATOR
1. **Where the outputs go.** The instructions have the seat write `29_…` (and `29b_…`) in the coordinator's reference folder. The model brief makes `/Volumes/Laptop-DEV/FRIDAY/` read-only for the seat (its section 5) and the project's rule 3 keeps it inside `coagent/`; the 2026-11-29 seat wrote into its evidence folder and `28`/`28b` are copies (28 is 27,952 bytes, the same as the evidence folder's `T-session-sheet_REHEARSED.md`, 28b line 145). This draft follows the model: the seat writes under the `29_` name in its evidence folder; the coordinator copies (POINT-RULING 1).
2. **`model_runs.txt` in scratch** (the instructions) versus the evidence folder (the model, section 3). Drafted as the instructions say, with a copy at the end.
3. **The model brief built and rehearsed under `/private/tmp` without saying it lifted rule 3, and its quarantine folder `/private/tmp/c2c-treh-quarantine/` is not rule 3's `_quarantine_<date>/` form.** Both corrected here.
4. **28 is stale where it counts questions:** part 0 ("four questions in the rehearsal"), step 13 ("three questions", "No question named `ToolSearch`"), part 4 item 3 ("four questions"). The gate lane's runs met a `ToolSearch` question (STATUS_GATE_BIND.md:260). The number is model behaviour; the sheet should not promise a fixed number unless it says it can differ.
5. **28's L4 ("The gate is not tied to the linked session") is now incomplete**, and the instructions' plain words "ties a read to the one call the owner approved" are wider than the code: a witness is recorded when the gate decides `allow` or `ask`, before the owner answers (`gate.rs:390-392`), and the verdict's item 4 says a same-user program that learns the id can still read with it. The sheet must not say "only the call you approved can read".
6. **28's L10 is stale:** its "Addresses glued to a web link: not tried" is now a coded case (`redact.rs:720-724`), and the copy-target and prompt forms changed under C-29. Only the plain address is seen in the session.
7. **The plugin path is measured on Claude Code 2.1.332 only** (`DAEMON.md:857-876`). The first rehearsal ran 2.1.332 (28b line 15). If `claude --version` on the day or in this rehearsal is newer, the session is the first run on it, and a refusal is possible (fail closed). The draft P5/P6 checks do not catch a version change.
8. **Another lane (GATE-BIND-B) is open from `945087d`** and is meant to change the gate's question wording (its brief, first lines). If it lands before the session, the question texts this rehearsal writes are stale; main moving is `STOP Q6`.
9. The model brief's "Up to 10 runs" and "STOP Q3 at 6 lines" no longer apply; replaced by the new grant's 3.

## POINTERS THE DRAFTER DID NOT OPEN
- `coagent/5_Project_History/STATUS_GATE_BIND.md` beyond the grep lines 173, 216, 257-309; its two runs' screen captures.
- The GATE-BIND addenda 1 to 6 and the GATE-BIND-B brief beyond its first 12 lines; the QA-GATE-BIND first check.
- The diffs of `BACKLOG.md`, `docs/AUDIT.md`, `docs/M0-OUTCOMES.md`, `crates/coagent-audit/tests/*`, `crates/coagent-daemon/tests/{gb_call_bound,p1p_*,la_every_decision}.rs`, the two red-control scripts.
- `CLARIFICATIONS.md` C-29 itself.
- `preview/demo/setup.sh` and `checksums.sh` at `945087d` (unchanged by `--stat`, not read).
- The WO-T prepare order at `945087d` (the coordinator's, sent).
- The coordinator's own notes on the two gate-lane observations (the drafter found them in STATUS_GATE_BIND.md instead).
- `claude --version` on this Mac today (not run).

## CHANGES FROM THE MODEL
| Model line / section | Old | New | Why |
|---|---|---|---|
| header line 1 | "from Friday", seat T-REHEARSAL, STATUS `STATUS_T_REHEARSAL.md`, `READY T-REHEARSAL` | "the coordinator", T-REHEARSAL-2, `STATUS_T_REHEARSAL_2.md`, `READY T-REHEARSAL-2` (the model's form, no colon; the instructions' `READY: …` not used) | new seat; names rule; keep the model's last-line form |
| figures (line 3) | expected texts are a reading at `4b1a942` | they were seen at `4aa9104` | the sheet is now a rehearsed one |
| §1 inputs | draft 27 as the sheet | 28 as the sheet; 28b, 27 (2.1, 2.3, 5), 28a names; the 4aa9104..945087d change; the verdict's item 4; the two gate-lane observations | new base and lessons |
| §1 base moved | 4b1a942 → 4aa9104, L10 out of date | 4aa9104 → 945087d, 8 commits, two changes; main moved again: `STOP Q6` | new commit |
| §2 rulings 1-13 | 13 rulings on the draft's open points | the same numbers adapted: base 945087d; 3 runs; Yes rule with ToolSearch count; L4 sentence; L10 from step 18; new L16; `BIN` = `c2c-tbuild2` | instructions |
| §3 grant | 2026-11-29, up to 10, file in evidence folder, STOP Q3 at 6 lines | 2026-11-30 11:00:23 verbatim, up to 3, file in scratch with the model id, one run planned, STOP Q3 at 3 | new grant |
| §4.A | `c2c-tbuild`, `c2c-treh` | `c2c-tbuild2`, `c2c-treh2`; the old folders and the gate lane's not touched | instructions |
| §4.B | one list | ordered: no-model steps first, one control hand read (not a send) on the gated host, then run 1, then the rest; capture before answering; gate refusal = `STOP Q5`, no retry; step 22 `/exit`; pids recorded while running; `/usr/bin/grep`; new count for the refusal log line | lessons; first rehearsal's lapses (28b line 125) |
| §4.C | evidence `2026-11-T-rehearsal/`, `T-session-sheet_REHEARSED.md`, WO-T list | `2026-11-T-rehearsal-2/`, `29_T-session-sheet_REHEARSED_2026-11-30.md`, tag table against 28, no WO-T list | instructions; the PC order is already out |
| §5 | POLICY-C worktree | GATE-BIND-B worktree; the owner's root; the first rehearsal's folders | today's lanes |
| §6 | no rule-3 statement; quarantine `/private/tmp/c2c-treh-quarantine/` | rule 3 lifted for two named folders, with why; `_quarantine_2026-11-30/`; the project rules named; "You should see", limit-verb and pasteable rules; compaction rule names the addendum file pattern | instructions, findings 3 |
| §7 | (a)-(g) | (a) adds the 2.1.332 comparison; (b) adds section 8's "can change" steps; (c) three `pgrep`; (f) adds FOUND-SHEET, the ToolSearch count, step 22's end | lessons |
| new §8 | — | the per-step and per-limit table, [DR] | instructions |
| new sections | — | FINDINGS, POINTERS, CHANGES, OPEN POINTS | instructions |

## RULED BY THE COORDINATOR ON THE OPEN POINTS (each is hers, none was run by her)
1. **You write `29_T-session-sheet_REHEARSED_2026-11-30.md` and your record in your evidence folder** `coagent/5_Project_History/2026-11-T-rehearsal-2/`; the coordinator copies them. Nothing of yours is written under `/Volumes/Laptop-DEV/FRIDAY/`.
2. **The no-model control read on the gated host stays** (4.B item 1): one command, its answer in STATUS only.
3. **If no `ToolSearch` question comes in your run**, the sheet still says one may come, names the gate lane's record as the source and says "not seen in this rehearsal".
4. **A refusal of the read (STOP Q5) ends the rehearsal's model part**: no second run on your own; the coordinator reads your capture and decides.
5. **The other gate lane (GATE-BIND-B) is NOT merged before the owner's session**: the coordinator holds that merge. So main stays `945087d` for your whole rehearsal unless something else lands; if `git ls-remote origin main` reads another commit when you start, `STOP Q6` as written.
6. **The Claude Code version:** record `claude --version`; if it is not 2.1.332, say so at the head of your STATUS and go on to run 1; a refusal is then `STOP Q5` and is itself the finding.
7. **The drafter's nine findings against the coordinator are confirmed by her on reading.** Finding 5 binds your wording: the sheet never says that only the call the owner approved can read; it says what `docs/DAEMON.md` at `945087d` says and what you saw.
8. **Other seats build on this machine now** (a policy check, a gate build seat, an audit seat): the heavy-run rule of section 6 is real; a process that is not in your own record is never yours.
