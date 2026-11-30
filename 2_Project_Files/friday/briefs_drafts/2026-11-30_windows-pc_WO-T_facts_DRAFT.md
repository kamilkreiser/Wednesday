---
date: 2026-11-30
type: DRAFT facts for the two WO-T (prepare) drafts; for the coordinator, not sent
source: drafter seat for Friday. Git read verbs only, in `!CODING/Claude to Claude/coagent/2_Project_Files`. Nothing built, run, mailed or touched on any PC.
project: General / CoAgent, no client
---

# WO-T (prepare): facts, variant differences, open points

Drafts:
- `2026-11-30_windows-pc_WO-T_prepare_at-4aa9104_DRAFT.md` (commit `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`)
- `2026-11-30_windows-pc_WO-T_prepare_at-945087d_DRAFT.md` (commit `945087df630682d89bba4751ab79371842472471`)

## 1. Checks before reading

- `git ls-remote origin main` printed `945087df630682d89bba4751ab79371842472471 refs/heads/main` (2026-11-30).
- `git cat-file -t` on both full ids: `commit`, `commit`. `git merge-base --is-ancestor 4aa9104 945087d`: true. `git log --oneline 4aa9104..945087d`: 8 commits (GATE-BIND Part A, its fix round and doc commits; audit-email ruling `0609a3f` and ae5 tests; two merges/docs).

## 2. What was re-read at each commit (file:line @ commit)

| Fact used in the orders | @4aa9104 | @945087d |
|---|---|---|
| `#[test]` / `#[ignore` win_datadir.rs | 8 / 1 | 8 / 1 |
| win_guards.rs | 5 / 0 | 5 / 0 |
| win_guest.rs | 7 / 1 | 7 / 1 |
| win_rules.rs | 16 / 0 | 16 / 0 |
| coagent-mcp/src/main.rs | 3 / 0 (tests at :593, :644, :663, in `#[cfg(test)] mod tests` :587) | 3 / 0 (:623, :674, :693; mod :617) |
| coagent-mcp/tests/stdout_audit.rs | 2 / 0 (:53, :70) | 2 / 0 (:53, :70) |
| "coagent: no new peer messages." | main.rs:197 | main.rs:197 |
| "coagent: the CoAgent daemon is not running." | main.rs:327 | main.rs:327 |
| "coagent: the daemon refused ({code})." | main.rs:346 | main.rs:346 |
| `--gate` refused on Windows | engine.rs:98 text, main.rs:118 `gate_refusal(cfg!(windows), …)` | same lines |
| `--audit` refused on Windows | audit.rs:55 text, main.rs:136 `audit_refusal` | same lines |
| `PAIRING_TIMEOUT` 600 s | engine.rs:74 (reported :1660) | engine.rs:74 (reported :1664) |
| daemon `[[bin]]` | `coagentd` only (coagent-daemon/Cargo.toml:14-16) | same |
| plugin template files | plugin.json, .mcp.json.tmpl, README.md, hooks/hooks.json.tmpl; tree `04fca8ec…` | same tree `04fca8ec…` |
| `preview/demo/windows.md:24-27` (guest needs coagentd.exe only; why the cli build is dropped) | read | read, same text |

Counts were taken with `git show <sha>:<file> | grep -c '#\[test\]'` and `'#\[ignore'`, as note 28a did; they are counts in source, not test runs. The expected "N passed; M ignored" lines follow as: tests minus ignored. They match what the PC MEASURED in WO-11 at 3164374 for the four win files and stdout_audit (`windows/2026-11-23_WO-11_results.md:19-30`); `git diff --stat 3164374 945087d` over the four win files, `tests/win_support` and the template: empty. The mcp unit count 3 (was 2) is a source count, never run on Windows.

`git diff --stat 4aa9104 945087d` over `crates/coagent-daemon crates/coagent-mcp preview/plugin-template`: 11 files, 952 insertions, 103 deletions: daemon `build.rs` 8, `src/engine.rs` 63, `src/gate.rs` 73, `src/ipc.rs` 121, `tests/gb_call_bound.rs` 640 (new), `tests/la_every_decision.rs` 8, `tests/p1p_liveness.rs` 62, `tests/p1p_support/mod.rs` 8, `tests/p1p_taint_persists.rs` 24; mcp `build.rs` 8, `src/main.rs` 40. **No `win_*.rs` file and nothing in `preview/plugin-template` changed.** Outside those paths: coagent-audit (redact.rs, ae*_email tests, Cargo.toml `[[test]] ae5_email`, build.rs red names), docs, BACKLOG.md, two scripts. `Cargo.lock`/`Cargo.toml`/`.gitattributes`: unchanged between the two commits.

Since WO-11's base (3164374 → 4aa9104): `Cargo.lock` +6 (workspace member `coagent-scanner`), daemon Cargo.toml +2 (path deps coagent-audit, coagent-audit-host): path dependencies only, so no new registry crate download is expected on the PC (REASONED from the diff; not run). `.gitattributes` unchanged since 3164374 (so step 2's `i/lf w/lf`, measured by WO-11, is reasoned to hold).

## 3. What is measured, what is reasoned (the orders' expected texts)

- Step 3 test lines: source counts at each commit + WO-11 measured at 3164374 (files unchanged). The mcp "3 passed" is a count only (stated in the order as "never run on Windows at this commit").
- Steps 5, 9b, 10 (status `"gate":"off"`/`"session":null`, `invite not readable` exit 3, idle-exit lines): MEASURED by WO-11 at 3164374 (`WO-11_results.md:80-81, 164-173`); at both commits REASONED only (daemon source changed by 2661 lines 3164374→4aa9104 and again to 945087d; the join and status paths were not in the 4aa9104→945087d hunks read). UNVERIFIED at both commits; left as expected texts with STOP-on-differ, as note 28a rules.
- Steps 6-7 and step 10's re-run (the by-hand MCP lines):
  - @4aa9104: the three strings READ at the lines above; the answers MEASURED by WO-11 at 3164374 (`WO-11_results.md:84-98, 175-181`; letter-case run found the pipe). 3164374→4aa9104 added only argument-type checks to main.rs (wait_timeout, send_optional_fields_ok, non-object arguments), which the seven lines pass (timeout_s 1, string kind/text). REASONED same answers; kept as expected text with STOP-on-differ.
  - @945087d: **UNVERIFIED.** main.rs now forwards `params._meta["claudecode/toolUseId"]` as `call_id` (main.rs diff, `call_id_of`, `with_call`); the by-hand lines carry no `_meta`, so no call_id is sent; ipc.rs says "without `--gate` `call_id` is accepted and ignored", and `take_ticket` in M1 returns `Ok(None)` (engine.rs comment in diff). So the same answers are EXPECTED BY REASONING only. Per the brief, the 945087d order carries NO expected text: "report what you see", STOP only on hard signs (no end in 30 s, exit not 0, stderr not empty, no id 1 line).
- Step 8e: WO-11 saw exit 0 and "Validation passed with warnings" with claude 2.1.330 (`WO-11_results.md:34, 132, 163`); the PC's claude version today is unknown. Written as "WO-11 saw …; an error: STOP".
- fake-line: 350 × A = 363 characters, as 28a row 9b and WO-11; 28a notes a real line on the Mac is now 359 characters. Length only matters as "a long, unreadable line"; not re-measured.

## 4. Differences between the two variants, line by line

| Line / step | at-4aa9104 | at-945087d |
|---|---|---|
| Title line | commit `4aa9104…` | commit `945087d…` |
| Step 1 | "main at 4aa9104" | "main at 945087d" |
| Step 2 | HEAD `4aa910411365…` | HEAD `945087df6306…` |
| Step 3 tests-daemon note | "same as WO-11's" | adds "the daemon's own source and coagent-mcp's changed since, the test counts did not" |
| Step 6 expected | WO-11's six answers, differ = STOP | no expected text; report WHOLE; STOP only on four hard signs |
| Step 7 | expected same as step 6, differ = STOP | no expected; report WHOLE; same STOP signs |
| Step 10 re-run | ids 3-5 "daemon is not running", differ = STOP | no expected; report WHOLE; same STOP signs |
| Reply subject | "… WO-T (prepare, 4aa9104) results" | "… WO-T (prepare, 945087d) results" |

Every other line is byte-identical (the second file was made as a copy of the first, then edited at exactly these places).

## 5. Sender guard, checked by reading (tool not run)

`windows_wo_send.sh:19-38`: body over 200 bytes; no `<<`; no Windows folder on both a line starting "DO NOT TOUCH" and the line starting "WHERE.". Both drafts: well over 200 bytes; placeholders are `{{BUNDLE_NAME}}`, `{{BUNDLE_BYTES}}`, `{{BUNDLE_SHA256}}`, `{{MODEL_ID}}` (no `<<`; the one `<` is WO-11's own `<PROFILE>`); WHERE names `C:\c2c\mT`, `C:\c2c\tT`, `C:\c2c\logs\woT-`, `C:\c2c\woT`, `C:\wdcTq…`, `C:\wdcT…`; DO NOT TOUCH names only the earlier orders' folders. The guard lower-cases, so `woT`/`wo11`, `wdcT`/`wdc11` are distinct. Also checked by a small read-only program using the guard's own regex (result in the drafter's reply). The log folder is kept off the DO NOT TOUCH line by words, not by path.

## OPEN POINTS

1. **Which commit.** The sheet was rehearsed at 4aa9104; main is now 945087d (GATE-BIND changed the daemon's read path and coagent-mcp). The PC is ungated, so the change should be inert there (reasoned, §3), but the Mac's gated side at 945087d was NOT rehearsed: the Mac's gate now requires the call id from Claude Code (`gb_call_bound.rs`). Choosing 945087d means the owner's sheet (steps 13-15, four questions) is unrehearsed on the Mac at that commit. Choose before sending; the two programs (Mac and PC) should be built from the same commit.
2. **`{{MODEL_ID}}` timing.** 28a row 9d wants the id written into run-agent.cmd. If WO-T (prepare) is sent before the day, the id is fixed at send time, not "on the day". Either send prepare on the day, or the day order tells the helper to rewrite that one line (rename the old file, never delete).
3. **Placeholders are not guarded.** The sender refuses `<<` but not `{{`: an unfilled `{{BUNDLE_SHA256}}` would go out. Before sending: `grep -c '{{'` on the filled body must print 0.
4. **945087d STOP form.** I made steps 6/7/10 "report WHOLE, STOP only on hard signs" rather than a full stop after step 6 (a full stop would let the rehearsal daemon idle out before steps 7, 9b, 10 and force a second order). If you want a full stop after step 6, the daemon's `--idle-exit-secs` and step order must change.
5. **Subject form.** The brief asks `[Windows agent -> Friday] WO-T`; every reply that ran (WO-7, WO-11, WO-13, WO-14) used `[Windows agent - Friday]`. If the PC seat or any inbox filter matches on the old form, align it.
6. **Authority for session T itself.** The drafts cite the standing word and cards 1120 (ungated) and 1123 = c (skip prompts). The home-network relay card (1120, "Yes, for each Windows test session") belongs to the day order, not this one. Confirm no fresh card is wanted for WO-T.
7. **Steps 5/9b/10 expected texts** are WO-11 measurements carried to a daemon changed by thousands of lines (UNVERIFIED at both commits, §3). Kept as expected-with-STOP per 28a; a STOP there is a finding, not necessarily a fault.
8. **run-agent.cmd changes the W3 window's folder** (`cd /d C:\c2c\woT\ws-g`) and prints `PC agent finished` even if claude failed; the exit code is only in `woT-agent.log`. The sheet says the helper reads the log; fine if the day order says so.

## Findings against the coordinator's inputs

- Brief: "`claude --help` quotes dropped" (28a row 4) applied. 28a row 3c "optional to keep": dropped; `preview/demo/windows.md:24-27` re-read at both commits and supports it (28a had not re-read it).
- 28a §1 says `git diff --stat 3164374 4aa9104` on the four win files is empty: confirmed further to 945087d, including `tests/win_support`.
- 28a §1 line numbers all re-read and correct at 4aa9104; at 945087d only `expires_in_s` moved (:1660 → :1664).
- The brief names "`win_*.rs` … of the four files": `crates/coagent-daemon/tests/win_support/` is a fifth `win_` path (a folder, used by the tests); unchanged.
- WO-11's header named the owner; the drafts say "the owner" throughout, per the brief.
- The CoAgent rule 3 (never delete; quarantine) is carried as "delete nothing and move nothing; report": the helper is given no quarantine move, since a move on the PC is the coordinator's call.

## What I did NOT read or do

- Did not run any build, test, sender (including `WO_DRY=1`), or mail; nothing on the PC.
- Did not read `gate.rs`'s diff or `gb_call_bound.rs` in full; did not read the 3164374→4aa9104 daemon diff (2661 lines); `store.rs`, docs and the ADDENDUM/PART-2/C2 step-a/b WO-7 files not read.
- Did not read the PC's results of WO-12, WO-13 or WO-14 (only WO-11's results file, for measured texts).
- Did not check the coordinator's models file (`{{MODEL_ID}}` left for her) or make a bundle.
