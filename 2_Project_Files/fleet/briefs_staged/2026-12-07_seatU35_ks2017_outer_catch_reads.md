# BRIEF: Seat U 35th, Secuura/Blockchain-U. BUILD seat (Sonnet, small single-file build). KS-2017: in the issue-certification handler of `services/originate`, the outer catch reads the thrown value in three more places that can throw. Plan QUESTION, WAIT, red then green, ONE PR, ONE mail READY FOR GATE, STOP. No merge, no deploy, nothing posted on Linear.

Marks: [C] carried from the coordinator, read by her tonight.

## CONTEXT RULES
- Read your statusline gauge at boot and after each gate run. At 60 percent write HANDOVER.md. Send the plan QUESTION by 70 percent. Start nothing at 75 percent.
- Open NO memory note. Long outputs go to files in your record folder; read back counts, rc and needed lines only. Redirect `cmd > out 2>&1; rc=$?`, then read the file.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`; keys only inside python, never printed; no clock typed by hand; no at-sign in text you write; bound listings with head; a zero from a search needs a positive control.
- Work in your OWN full clone or worktree from ORIGIN's develop, never in the shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files`. Prove it full: `git rev-parse --is-shallow-repository` prints false and `git config --get remote.origin.promisor` prints nothing. List `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` at boot; touch no tree that is not yours. State `git branch --show-current` before the first commit.

## model: claude-sonnet-5-5
If your pane's model differs, say so in your first mail line.

## IDENTITY
Seat U 35th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-35th/`. Ordinal: the drafter counted in history.md (2026-12-07) 'seat u 34th' 3 and 'seat u 35th' 0. Re-run both with `/usr/bin/grep -i -c`; if 'seat u 35th' is no longer 0, take the next free ordinal and say so. Mail to Wednesday only: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 35th)`, body line 1 `Seat U 35th`, no at-sign. Save the boot preflight to a file; every warning goes verbatim into the plan mail.

## AUTHORITY
Kam, live board 2026-12-07: "thanks. Keep working through the secuura tickets" [C, `kam_rulings_today.sh`]. Grants in play, by the coordinator's reading of the grants register: build lanes on tickets with real work left, each behind its QA gate (renewed 2026-12-07, to the end of Sunday 2026-12-13); merge of gated work under the open-ended TESTED row of 2026-09-11. YOU DO NOT MERGE AND YOU DO NOT DEPLOY. No Kintsugi deploy without its own card. Demo, production, money, messages to people (Stuart, Peter) and irreversible steps are Kam's. Repo `git@github.com:Secuura/Distributed_Secuura.git`; `gh api user --jq .login` prints `kksecura` under the project gh config. Push only after the push-now step.

## THE TICKET [C]
KS-2017, read whole on Linear tonight by the coordinator (one GraphQL query, description 2486 chars, 2 comments): title "originate issue-certification handler: the outer catch computes String(error) unguarded, so an unreadable thrown value gets no response (gate 203 G203-N4, Note, pre-existing)". State In Progress, priority 4 (Low), no relations, one attachment: PR 2160. Read it whole. It is NOT yours to move, assign, close or comment on. A branch name or PR title with the key can walk it to a new state via the Linear integration: read its state after the PR opens and report any move, do not undo it.

Two comments, REPORTED, not verified:
- The comment dated 2026-12-07: PR 2160 merged as `bb8fd11b3d1f` and guards the building of the log message. The next three reads of the thrown value in the same handler are still unguarded (`error?.name`, `error?.code`, `error.stack`). An `Error` whose `message` getter throws then fails at the `stack` read; a revoked Proxy fails at the `name` read. QA gate 303 (note G303-2160-2) saw no answer for both values. Which read throws came from a copy of those lines run alone in Node 26.8.1; the service image uses Node 24.
- The comment dated 2026-11-10: PR 2160's tests showed 4 passing; "Not in this PR: a revoked Proxy as the thrown value".

## THE CODE [C]
Develop's tip `a884cf7f3765ab0c7f8b65b558c19591844a1e52` (coordinator, tonight). Re-run `git ls-remote origin refs/heads/develop` at boot and before the push. At that commit `Blockchain/Dev/services/originate/src/routes/certifications.ts` (98,317 bytes, 1,943 lines, coordinator's fetch through the GitHub contents API) lines 1004 to 1019 read exactly:
```
    } catch (error: any) {
      let msg: string;
      try {
        // KS-2017: String() coerces here, inside the try; a value it cannot read (no prototype, a throwing toString) lands in the fallback below.
        msg = String(error instanceof Error ? error.message : error);
      } catch {
        msg = 'unreadable thrown value';
      }
      // KS-203: log name + code + stack so the next concurrent-load failure is
      // diagnosable (the previous blanket 500 logged only the message).
      logger.error('Failed to issue certification', {
        error: msg,
        name: error?.name,
        code: error?.code,
        stack: error instanceof Error ? error.stack : undefined,
      });
```
Lines 1016, 1017 and 1018 are the three unguarded reads; line 1018 also runs `error instanceof Error` outside any try. The coordinator did NOT read the catch below line 1030.

## TASK
One small change in `services/originate/src/routes/certifications.ts`. Every read of the thrown value in the issue handler's OUTER catch must be safe for any thrown value: an `Error` whose `message` or `stack` getter throws, a revoked Proxy, an object with no prototype, a throwing `toString`, `null`, `undefined`. The request ALWAYS gets its response. The log line keeps `name`, `code` and `stack` when they are readable (the KS-203 purpose) and a fixed fallback when not. No other behaviour changes: the same status codes and bodies for every value that got an answer before.

1. CENSUS FIRST, by program, not by eye: at your own base commit, list EVERY read of the thrown value from the `catch (error: any)` line to the end of that catch block (property reads, `instanceof`, spreads, template strings, helper calls that take it). Save the list and its method. Guard each one, not only the three named. Report the count in the plan.
2. Tests go in the test file PR 2160 added. New cells for at least the throwing-`stack` Error and the revoked Proxy, and the other values above if cheap. Each new cell RED on the base product and GREEN with the change. Save the outputs.
3. Whole originate suite BEFORE and AFTER, with counts and the failing SET each time. Lint and typecheck over the service and its tests, commands named in the plan. Build `packages/shared` before the first test.
4. MEASURE, do not assume: which Node ran the tests, and whether `instanceof` on a revoked Proxy throws there. Measure under Node 24 too if you can (the service image uses 24); say which you could not.

## STEPS
1. Boot: preflight saved; ordinal; identity; ls-remote develop equals the pin (moved: say so in the plan; if the file changed since the pin, STOP and mail); own clone proven full; worktree list.
2. PLAN mail (QUESTION, topic `plan confirmation`), then WAIT for the ANSWER; re-check the inbox about every 3 minutes. The plan carries: the census, the exact edit, the branch name (default: no ticket key in it), the cells with the RED set written before the first run, the lint and typecheck commands, launcher warnings, the statusline figure.
3. Build: tests first and RED for the stated reason, then the change, then GREEN. ONE commit, message `Refs KS-2017: ...`.
4. Ask `push now? (Seat U 35th)` and WAIT. Then push through the hook, no bypass; quote its verdict verbatim and the legs run. A hook REFUSAL is mailed, never retried. Before writing that it landed, `git ls-remote origin <branch>` in the same action. PR into develop, title starting `Refs KS-2017:`, body with a Test Evidence block (touched / ran / NOT run), no closing word. If the repo's fragment check asks for a fragment pair, write it and run `scripts/docs-fragments.mjs check`.
5. THE ONE MAIL, `[Secuura/Blockchain-U -> Wednesday] READY FOR GATE: KS-2017 outer catch reads (Seat U 35th)`: PR number; the head's full 40-hex hash read from origin in the same action; the diff stat; the red-proof table (cell, base, head, assertion tripped); suite counts before and after; the Node version that ran the tests; whether `instanceof` on a revoked Proxy throws there (measured); what was NOT measured.
6. A ticket comment is NOT yours: draft ONE (BLUF first), mail its path, bytes and sha256, post only on a licence naming that sha256 (form taken from the U 30th brief of tonight). Then WAIT; wrap on Wednesday's word.

## ORDER
Boot; census; plan QUESTION; WAIT; red; green; gates; push now?; WAIT; push, PR; READY FOR GATE; WAIT; wrap.

## OUT OF SCOPE
Merging; the QA gate; any deploy; closing, moving, assigning, prioritising or commenting on KS-2017 (without a licence); any change of status or body for a value that already got an answer; any other handler or file; any other ticket; any message to a person; anything about any Datasec project.

RULED BY KAM, NOT YET IN AN ARTEFACT
No ruled card lands in this build, by the coordinator's knowledge. The coordinator carries every undelivered card herself.

NOT READ BY THE DRAFTER: the ticket, any GitHub state, any code line, the test file of PR 2160.

PROVENANCE:
- Ticket KS-2017 header and its two comments (reported, not verified) | the coordinator's Linear GraphQL read, whole, 2486-char description, 2 comments, tonight | read 2026-12-07
- Develop's tip a884cf7f3765 (full hash above) | the coordinator's `gh api repos/Secuura/Distributed_Secuura/commits/develop` | read 2026-12-07
- Lines 1004 to 1019 and the 98,317-byte, 1,943-line size of certifications.ts | the coordinator's fetch through the GitHub contents API at that commit | read 2026-12-07
- Kam's words "thanks. Keep working through the secuura tickets" | bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/kam_rulings_today.sh (live-board row) | read 2026-12-07
- Grants in play | the coordinator's reading of /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-07
- Build form (seat U, steps, plan-confirmation, push-now, comment-draft) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seat_ks2400_postgres_client_base_image.md and /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-06_seatU28_ks2393_503_on_outage.md, both BUILD seats of lane Blockchain-U | read 2026-12-07
- Ordinal counts, 'seat u 34th' 3, 'seat u 35th' 0 | /usr/bin/grep -i -c over /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07
- Merge flow, Test Evidence block | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md, Merge flow section | read 2026-12-07
- Section order | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatS166_L_lanes_rule_reads.md | read 2026-12-07

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 22:25
