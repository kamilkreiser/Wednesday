# DRAFTER REPORT: Seat K 110th, merge of PR 2312 (KS-1890)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatK110_merge_pr2312_DRAFT.md (20587 bytes by wc -c; the sent K 109th brief is 19858, so this is about 700 over).

## What I took from where (all opened in this job)
- Structure, section order, PROVENANCE form, gate-passing lines: the K 109th brief (whole). Off-tip steps: the K 106th brief (whole) and K 106th's HANDOVER.md (whole). Mail shapes: K 109th's plan ANSWER, GO and wrap word (whole).
- Gate facts, notes, CI, NOT TESTED: gate 442 verdict.md (whole, 168 lines).
- Shape B, receipt, merge-after-his-word plan, ServerAliveInterval: daily 2026-12-07.md lines 191, 214, 212 (only those lines read, in python, because grep with {0,250} failed on a regex limit; the first greps cut by `cut` were not relied on).
- Title and head branch: the gate commission, line 22 (not in Wednesday's list, so it is expected, not verified).
- K 109th HANDOVER.md (whole), merge_k109.py (grep only): last `if PIN ==` line 55, KS-1690 line 60. Squash line (87 bytes, sha256 df7ec8c7fb23) from my own printf.
- history.md counts: 'seat k 110th' 0, 'seat k 109th' 1 (heading at line 1). worktrees/s-k108-base listed only.
- Authority line numbers 61 and 11 of EXPIRING-GRANTS.md: I saw them in grep -n output (rows start at those lines) but did not re-read the row text beyond what grep printed. The Kam quote and card wording are carried from your task, and the 2026-12-08 live-board word is NOT verified by me.

## Shape B
Sentence used (brief, section WHAT THIS PR DOES): "six of the tenant-provisioning service's routes answer a platform administrator only; GET /api/tenants also admits the provisioning connector (scope `organizations:register`) through the shared helpers only, and gives it tenant `id` and `slug` only." Source: daily 2026-12-07.md line 191, entry "SHAPE B, MY DECISION" ("shape B, six routes platform-only, GET /api/tenants also admits the provisioning connector through the shared helpers only and gives it id and slug only"). Line 214 confirms it is Wednesday's decision, told to Kam at bf-e973a2cbdb8c, merge after his first board message of 8 Dec if it does not overrule it. Note: line 191 says "six routes", the gate says 7 /api routes with the connector admitted on the list only (six others refused): consistent, but the wording differs. Line 191's receipt is bf-db18acfc2670 (a different, earlier receipt); I used the one you gave.

## Gate notes and where each went
- G442-2312-1 (Medium, missing exact-case cell): board seat, one added cell. Not a merge condition.
- G442-2312-2 (Medium, 500 on object-role token vs body's "403" claim): board seat (shared-template ticket + qualified body sentence); body NOT edited.
- G442-2312-3 (Low, wildcard scopes wording): board seat.
- G442-2312-4 (Low, pre-existing JSON-parse order) and N1 to N5: board seat.
- Nothing goes into the squash beyond title and squash line. NOT TESTED list stays open (listed in brief).
- Routing source: daily line 214 names these as follow-ups for the 167th S seat / drafts for your licence. The verdict itself only says "smallest change"; it does not call for a body append. If you want a body append (as for PR 2314) it is a new step and a new section; I added none.

## Departures from the forms
1. No body-append step (STEPS 3 of K 109th dropped); no PR-2312 "do not touch" section; K 109th's `merged` reads a PR 2312 note file, so I told the seat to drop that read (the file name is from K 109th's HANDOVER, the read itself I did not verify in the code).
2. New STEPS 3 (off-tip proof), including a check (b) of the shared code the PR depends on (requirePlatformRole, isProvisioningCapable, packages/shared, gateway platform.ts, tenant-provisioning). This is my addition: the K 106th form covers paths only, but the PR relies on shared code it does not edit, so disjoint paths prove less. Remove it if you think it is too much.
3. Title expectation, branch name and shape-B section added. GATE NOTES section added (K 109th carried them in the body-append). Over the size by about 700 bytes.
4. RULED BY KAM line: "none lands in this brief", plus one parenthesis saying shape B is not a ruling; I found no Kam ruling on KS-1890 in the gate or the daily lines I read (the daily mentions "two readings of mine he may overrule", one is shape B).
5. "Develop moved ... three times", I removed; the brief says "since the gate".

## Carried unverified from the forms (listed per rule 4)
- Tool names and file names of K 109th's/K 106th's kit (boot_k109.py, measure_tree, ready, verify_merged, after_go row1 file names, go_form_k109.txt) are from the HANDOVERs and a directory listing; their contents and the "drop these assertions" list for off-tip are K 106th's brief text, not re-checked against the K 109th tools (K 109th's tools are on-tip forms; the K 106th tools were derived from K 105th).
- mail_send tool and its kinds; the any-word closing-word list; the clone reuse note (s-k108-base); the hook note about `POST /api/seen`; F-02 expected; K 109th/K 106th traps (not measured by me).
- ServerAliveInterval=30: from your task and daily line 212 ("for the next build brief"); a merge seat pushes nothing, so it is a one-line precaution.

## Open doubts, look hardest here
- The merges since the base (2311, 2313, 2314) and their paths: not read by anyone today; only 2314 was compared (none shared). The brief makes the seat do it, and a hit on the shared-code check (b) is a QUESTION.
- The gate did not run the PR's 86 test cells on the merged tree; the brief does not ask the seat to run any test (K seats do not). If you want the cells or tsc run on the expected tree, that is a new request.
- Title and body closing words: unread; the seat scans at boot. The title expectation `Refs KS-1890: ...` is from the commission, not from your GET.
- Whether KS-1890 should stay open at the merge: the brief says read only and moves nothing; the gate has no close rule.
- Squash line pin (b710068941da) and its 87 bytes: my printf only.
- mergeable_state "unstable" is stated as known red-checks, per your instruction; the seat reports what it sees.
- Clocks: I typed none; the times quoted are from your task (2026-12-07T19:55:48Z, board 2026-12-08 06:55:24), the gate (12:27:31, 12:38:26) and EXPIRING-GRANTS (2026-09-11 16:56). SELF-CHECK has the literal <STAMP>.
