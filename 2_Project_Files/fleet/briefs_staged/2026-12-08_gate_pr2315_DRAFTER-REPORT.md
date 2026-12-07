# DRAFTER REPORT, gate commission for PR 2315 (KS-1831 PR 1, signature check)

## Contradictions and gaps between the sources
1. Owner's option a says "Made-up test signatures are refused outside test systems". The coordinator's C66 plan answer Q6 chose "no mock path at all", and the PR refuses the mock prefix on EVERY system. The body quotes both lines. The coordinator licensed this; it is not the owner's ruling. The commission lists it as a scope decision and G3 measures who it breaks.
2. The push-now answer asked for four headings "In the PR body AND under their own headings in the READY". The body has three as headings. The fourth (the CSL correction, and that base figures are the C 67th's) sits under "Notes on the evidence". Put to the gate in G7.
3. The PR body never mentions the hook. By grep -i -c on mail/pr_body.md: "hook" 0, "leg" 0, "preflight" 0, "13/16" 0 (control: "Dependency" 3). The skipped legs 3, 4, 8 are only in the READY mail and HANDOVER. G7, Low by the commission's scale.
4. Check runs at the head (my GET): Dependency Audit FAILURE; image build and one Code Security Gates row in progress. The READY does not mention them. G4 asks whether the red matches develop's head and whether noble is in its cause.
5. The C 66th brief names `documents.api.spec.ts` as one file. Two exist at the head clone: `tests/e2e/tests/` and `tests/e2e-v2/tests/tier1-api/`. Named in G3.
6. The GitHub body equals the seat's mail/pr_body.md by program. The 8047 characters vs 8050 bytes gap is multi-byte characters. No closing keyword by my regex. Head, base, files and counts on GitHub match the READY and the C 67th HANDOVER (10 files, +535 -18).
7. The C 67th HANDOVER says a nonce can stay unspent after the new refusals. Carried into G1(c).

## Not read
The diff and the 10 files' content, the Dockerfile, `.githooks/pre-push` and preflight.sh (existence checked only), any log beyond the summaries named, the probe and table code, the Dependency Audit log, the C 67th and C 68th briefs (names only), the C 66th brief beyond a grep, Linear.

## Facts in the commission that are seats' claims, not my reads
Everything under CLAIMS TO TEST, C1 to C14: refusal order, message shape, walletKeyBinding rules, the one-line shared change, lock diffs, 18 cells and red 15 of 18, five mutants, the 288/136/72/4 table, 68/60/36 splits, CSL 700/1900/400, the suite counts on node 24, the hook verdict, the NOT run list. The 68/60/36/72/4 figures I read in the seat's table_breakdowns.txt and table.md but did not reproduce. My own reads: the GitHub pins, files, body equality and check runs (scratchpad gate2315_gh_*.json, read at `Mon  7 Dec 2026 21:38:26 UTC`), path existence and the grep counts above.

## How the last tier 1 gates were launched (daily note 2026-12-08; 2026-12-07 has no hit for gate 443 or 444)
- Gate 443 (PR 2313), line 47: "LAUNCH: cockpit.sh add QA/gate443 with wed_build_seat.sh, rc 0, pane %408. model: claude-opus-5-5 (models_latest.json, checked 2026-12-07T13:48:26Z) -- row G1 (tier 1, a security surface) -- usage gate 41% -- load1 1.93 by uptime two calls before the launch."
- Gate 444 (PR 2314), line 78: "Lane 2_Project_Files/qa-checks/gate444-ks1831-sign-refuses-a-revoked-document with COMMISSION.md and an empty _work; committed before the launch. cockpit add rc 0: pane %420; usage gate 45%, load1 1.77 ... model: claude-opus-5-5 (models_latest.json) -- row G1 (tier 1, the sign route is a security surface)."
- Form: destination QA/gate<N> via `cockpit.sh add` with wed_build_seat.sh. Lane qa-checks/gate<N>-<ticket>-<slug>/ holds COMMISSION.md and an empty _work, committed before launch. Model claude-opus-5-5 from models_latest.json, routing row G1.
- Next number: 445. Highest lane in qa-checks/ is gate444. Pattern "gate ?44[5-9]|gate ?45[0-9]" (grep -i -c) has 0 hits in both notes; control "gate ?444" has 7 in the 2026-12-08 note.

## Size
Commission by wc -c: 25998 bytes (cap 26000). It has no at-sign (grep -c 0; control: 24 pipe characters). PROVENANCE has 22 lines, all in the required form. There is no SELF-CHECK line. GATE-NAME-TBD and MODEL-TBD are left as placeholders. I typed no clock time; the only time is the pasted date -u line.
