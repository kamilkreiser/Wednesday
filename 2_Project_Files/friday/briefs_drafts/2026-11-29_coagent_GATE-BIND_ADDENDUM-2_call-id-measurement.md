This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. It is for the seat GATE-BIND alone. It brings the measurement that Item 0 (8) of your brief said an addendum might bring. Read it whole. Your STATUS file stays `coagent/5_Project_History/STATUS_GATE_BIND.md`.

## THE OWNER'S GRANT (verbatim, live board 2026-11-29 22:49:40)
> Decision general-c2c-gate-callid-plugin-runs-1129: a — Yes, up to 3 short runs

The option's own detail: "The smallest model, on this Mac, this one measurement; the count used is reported to you." It covers this measurement and nothing else. For it alone, the brief's rule "No model run" is lifted; every other rule of the brief stands.

## WHEN
After your whole red script at the head has finished and its figures are in STATUS (do not interrupt it, do not run this beside it). If your Final is otherwise complete, write everything of the Final except the last line, then make this measurement, then the last line. The measurement is not a heavy run by the brief's rule; if any step of it passes five minutes, say so.

## THE QUESTION (one)
In a real Claude Code session that loads CoAgent's plugin (the product's own way: `--plugin-dir`, the plugin's own MCP server), does the server receive Claude Code's call number at `params._meta["claudecode/toolUseId"]`, equal to the `tool_use_id` the hook saw for the same call? Nothing the coordinator read answers this: the record you cite (W-3 of the brief) measured a server started from the command line.

## HOW (a method that ran tonight is your model; change only what your head needs, and say each change)
The rehearsal seat ran a gated host, an ungated stand-in guest and one real Claude Code session on loopback tonight. Its record is `coagent/5_Project_History/STATUS_T_REHEARSAL.md` (read its sections A and B and its process record whole before you start; read-only for you). Do as it did, with these differences:
- Programs: built from YOUR head (`gate-bind` as it stands when the red script ends), in a scratch target of your own under `coagent/tools/tmp/gb/<your 6 hex>/`. Root for the session: a NEW folder `/private/tmp/c2c-gbm` made by `preview/demo/setup.sh` itself (if it exists, use the same name with `-<6 hex>` and say so; never reuse or remove). Never write under `/private/tmp/c2c-tbuild*` or `/private/tmp/c2c-treh*` (the rehearsal's; they hold the programs the owner's sheet names).
- Loopback only: the relay on `127.0.0.1`. Before it starts and after everything stops, `lsof -nP -iTCP -sTCP:LISTEN` for your own processes, quoted. A listener of yours on any other address: stop that process and `STOP Q6`.
- The Claude Code session runs in a tmux server OF YOUR OWN (`tmux -L gbm …`), never the default server. Unset your own session's variables in that window first, as the rehearsal did, keeping `CLAUDE_CONFIG_DIR`.
- The model id is read at run time, never typed: `python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1]))["levels"]["haiku"]["model_id"])' /Volumes/Laptop-DEV/FRIDAY/0_Brain/dashboard/data/models_latest.json`. Quote it.
- **The run ledger:** before EACH start of `claude`, append one line to `coagent/tools/tmp/gb/<your 6 hex>/model_runs.txt`: the output of `date '+%F %T'`, the run's number, its purpose. Start run N only if the file holds N-1 lines. **Never a 4th line.**
- Every process you start is recorded (pid, command line, start time from `ps`) and stopped by its recorded pid after reading its command line again in the same command. A `coagentd`, relay or test process you did not start is never yours to stop (two other seats run tests now).
- Settings checksums before and after (`preview/demo/checksums.sh`); a non-empty diff is `STOP Q6` with the diff.
- Secrets: never open, print or quote an invitation line, a key file or the relay identity file.

**Run 1 (the measurement), at your head, normal build.** The stand-in guest sends one message by hand. In the Claude Code session you paste one prompt that asks for one `wait` (as the sheet's step 13 does for its first call, nothing more), and you answer the gate's question with `1. Yes` (never the second answer). Two readings, both quoted whole:
- (i) what the session shows: the message handed out, or a refusal (quote its words);
- (ii) the daemon's own view of the same call: the hook event's `tool_use_id` and the id the read named. Your head does not log ids (A4 forbids it) and you do not add logging to the branch: take them from a SCRATCH copy of your head with one added stderr line in the daemon's read arm (a planted copy, own target, never committed; its diff kept), OR from Claude Code's own transcript of that session for the hook side and the planted line for the server side. Say which, and show that the two ids are byte-equal or not.
**Run 2 (the opposite case), only if run 1 handed the message out:** the same session set-up with your red control `mcp_drops_call_id` built in (the server forwards no id): the read must be refused (`gate_missing`, quote what the session shows). This shows run 1's success came from the forwarded id and not from another path.
**Run 3:** a spare, for one repeat after a fault you understand and have fixed. Not for a third variant.

## WHAT EACH RESULT MEANS
- Run 1 handed out, ids equal, run 2 refused: the premise of A4 holds for the plugin's own server on this Claude Code version (quote `claude --version`). Write it in STATUS under a heading `THE PLUGIN PATH'S CALL ID, MEASURED`, and in the committed words (A7: `docs/DAEMON.md` and the `docs/M0-OUTCOMES.md` paragraph) say what was measured and no more: one version, one Mac, the count of runs, never an id's value. This is one more commit on `gate-bind` if your words were already committed; the red script is NOT run again for a docs-only commit (say that the bytes under `crates/` did not change after it, by `git diff --stat`).
- Run 1 refused, or the id absent, or the ids differ: change NOTHING in the code. `STOP Q6` with both readings. The design is then the coordinator's to re-rule. This can fire once.
- A run that did not reach the tool call at all (sign-in, a dialog, the model did something else): it still counts as a run; say what happened; the spare is for this.

## REPORT
In STATUS: the commit measured, the four programs' SHA-256, the model id, the lines of `model_runs.txt` whole, both readings per run, the listener reads, the process record with each stop, the checksum diff, and where the scratch copy's diff is kept. Last line as your brief rules it.
