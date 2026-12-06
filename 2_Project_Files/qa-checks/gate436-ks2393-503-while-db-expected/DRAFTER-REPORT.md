# DRAFTER REPORT: QA gate 436 commission, KS-2393 (read 2026-12-06; GitHub reads at `Sun  6 Dec 2026 06:23:39 UTC` and `Sun  6 Dec 2026 06:23:53 UTC`)

`__PR__` IS STILL A PLACEHOLDER. No open PR from the branch existed at either read (list of pulls empty; `branches/<feature branch>` 404, so the branch is not on origin yet; develop = `bbd71d94a72b54a31612754c03d490e05cd3a727`, equal to the seat's base). The seat's `push_hook_output.txt` shows `pushdrv start 2026-12-06T06:23:13Z` and the hook still in leg 14 of 16 when I read it. Every pin in the commission is the seat's (its mail and record folder), not GitHub's, and the commission says so and tells the gate to re-read all of them and to BLOCK in STATUS if no PR exists. Replace `__PR__` (title line, Subject, Clone recipe, Q1, Q10, verdict format) once the number exists; also re-check the head (the seat may amend after the hook).

## C items (facts I measured wrong, overstated, unreadable, or new)

C1. The seat's mutant log disagrees with itself. `mutants.txt` M2 says "20 failed" but lists 19 cell names (ks2032 F3, F4, F5, G1, Q1, Q2, Q3, R1, R2, T1 = 10; ks2393 e1, l1 to l4, r1 to r4 = 9; total 19). Its mail and PR body say "firing the guard whenever a database is expected turns red 20 cells". Instrument: `cat mutants.txt` and a count of the names. The commission tells the gate to recount (maybe a cell counted twice, maybe a test-file-level failure). Low unless the gate finds a cell is missing from the list.

C2. The pre-push hook's leg 1 ("OpenAPI spec drift") printed `DEPS MISSING ... This is NOT spec drift` in the seat's partial log (its clone lacks the nested `packages/shared/node_modules` types copy). That is a leg that did not really run, besides the three SKIP legs (3, 4, 8, local stack not up) the seat expects. The seat's mail and PR body speak only of the stack-less legs and do not mention leg 1. Instrument: `/usr/bin/grep -n` over `push_hook_output.txt` (133 lines at my read; the hook was still running, so the final verdict line is unseen). The commission's Q10(c) asks the gate how the final line counts it.

C3. The PR body draft names a person ("Kam's card" twice) and the coordinator seat ("Wednesday's GO" in the test plan). Counted with `/usr/bin/grep -c -i -E 'kam|wednesday'` = 2 lines; the draft has no at-sign (count 0). Your standing format says no person named; the commission makes this a Low finding for the gate (Q10(d)). Decision left to you: have the seat strip it before the PR, or accept as Low. The KS-2393 comment draft also names the card owner; not a gate matter.

C4. The PR body draft keeps the repository template's banner "Do not merge until the pre-merge tests have been run and pass" with Schemathesis and Akto unticked (honestly "NOT run by the author") and three PII boxes unticked "not applicable". This is the same pattern as Seat C 59th's PR 2305 (your rule: a body must not hold itself). I did not read the repository template or its "Pre-merge acknowledged" check (no clone; not a GitHub read I could make before a PR exists), so I could not tell whether it is template-correct. Left to the gate (Q10(b)); flagged here as a likely Medium.

C5. The seat's claim "the OpenAPI already declares 503 on both routes (security.openapi.ts lines 810 and 859, and docs/openapi/secuura-api.yaml)": from its mail only. I did not read the repository. The gate re-reads it (Q11(d)).

C6. The brief said the Seat C fleet's trees are five (s-c57-fix, base, a, mut, t) and the seat obeyed; the seat's plan mail lists launcher notices F-02 (no SSH identity) and KS-907 (two other live sessions, boot git-sync read-only). The seat's clone config needed a hand-written `core.sshCommand`; its first write copied escape backslashes and failed, then was corrected (`DECLARED_config_lines.txt`, not opened by me beyond its name). Not a gate matter beyond "declare harness faults"; recorded so the coordinator sees it.

C7. The seat's Node is v26.8.1 and it says LTS status unchecked while `CLAUDE.md` names 24. I did not check either. The commission asks the gate to state its own Node and whether it matters.

C8. The seat's integration claim (187 of 187 before and after) leaves the new unit-only file out of the DB-backed suite; I could not verify. The seat also says a locale `C` cluster turned four cells red at the pin (its cluster fault). The gate's Q9 asks for en_US.UTF-8 only; I did not tell it to reproduce the `C` failure (cut for size).

C9. Whether a PostgreSQL is present on this machine: `ls /opt/homebrew/opt | grep -i postgres` printed `postgresql version 15`, and `ls /opt/homebrew/bin | grep -E 'initdb|pg_ctl'` printed both tools. So Q9 is expected to be runnable; I started nothing.

C10. Source files I did not read, because they sit in the repository and no PR or branch is readable yet: `index.ts`, `adminScope.ts`, `db.ts`, the test files, `.githooks/pre-push`, `scripts/preflight/preflight.sh`, the PR template. All code facts in the commission (lines 1416, 1418, 1716, 1718, 2027, 384, the retry cap of 30 seconds, `DB_RETRY_MAX_MS`, "the first successful probe turns the flag true") are the brief's, the seat's mail's, or the drafter report's, not mine. The seat's own worktree under the Blockchain `worktrees` folder is off limits to me for git reads and I did not cat from it.

C11. The `decision_queue.sh show` call for the ruling card was not run by me (the task's carried fact stands); the commission lets the gate run it and says NOT TESTED if it cannot. The ruling's wording ("Change to 503", ruled 2026-12-01) is the brief's and the seat's.

C12. Size: the commission is over the 12 to 18 KB target (see the byte count in my reply). I trimmed repeatedly; the remaining bulk is the eleven questions.

## Decisions left open
- D1. Whether the seat strips the person and coordinator names from its PR body before the PR is opened (C3).
- D2. Whether to wait for the hook's final verdict before commissioning (C2): the hook may fail or end INCOMPLETE; the commission is written so the gate reads `push_hook_output.txt` whole.
- D3. If the head moves (an amend after the hook), the pins in the Subject section are the seat's old head; the gate treats a moved head as STOP in STATUS, so you may prefer to rewrite the pin with the final head and the PR's own counts once the PR exists.
- D4. The shape model `gate435 .../verdict.md` may not exist yet; the commission says "if it exists".

## Sources I could not open or did not read
- No source failed to open. Not read by design: anything under `4_Credentials` or `3_Access_Keys`; the repository (no PR and no branch on origin); the PR template; Linear; the decision card; `DECLARED_config_lines.txt`, `census_flag_down.txt`, `red_at_pin.log`, `gates_before`, `gates_after` contents (named only).
- Read whole: both models' relevant parts (gate435 commission whole; gate434 questions headings only, by a grep that cut each line at 260 characters, so I read the question styles but not whole), the brief, its drafter report, `PR_body_draft.md`, `KS-2393_comment_draft.md`, both mail batches, `mutants.txt`, the head of `push_hook_output.txt` (the lines the grep matched, plus its last 5 lines).
