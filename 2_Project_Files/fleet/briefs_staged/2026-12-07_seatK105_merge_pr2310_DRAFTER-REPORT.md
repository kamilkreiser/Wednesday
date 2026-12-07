# DRAFTER REPORT: Seat K 105th brief (PR 2310)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatK105_merge_pr2310.md (38381 bytes, 255 lines; long only because the 199 decision ids are each listed on a line, as commissioned).

## Read WHOLE
K 103rd brief (the form); K 104th HANDOVER.md; gate 439 verdict.md (202 lines).
## Listed or grepped only
K 104th folder and tools/ (ls); merge_k104.py (grep -n 'if PIN ==', 16 hits, last is line 45); after_go_k104.py (grep for 'body-edit row' marker, not displayed); history.md (two grep -c); EXPIRING-GRANTS.md (two grep -n, then sed of lines 11 and 61); builder's record C 62nd (ls only). NOT opened: K 104th DECLARED.md, K 104th bodyfix brief, any tool's contents, the live PR, Linear, PR 2309's file list.

## Figures measured
- Ordinals: 'seat k 105th' 0; 'seat k 104th' 1. K 105th record folder: does not exist. Highest K folder: 2026-12-07_seatK-104th (also 2026-12-07_seatK-103rd exists).
- K 104th folder holds HANDOVER.md, DECLARED.md, evidence/, mail/, tools/. tools/: after_go_k104.py, ghx.sh, mail_send_k104.py, merge_k104.py, pr_k104.py (no ks_states tool there; it is evidence/ks_states_k104.py, so the brief points to that path).
- Last pin line: line 45 (pin 61f82b55836b..., K 104th's own row); lines 43 and 44 are pins 331f9b64 and 6412a4ce.
- Verdict: 202 lines, 21370 bytes, sha256 5be6f89673470e6a0dd30d3c6eb2aa50526f2bd2b18f52d127a794b519be3c24 (wc -l -c; shasum -a 256).
- Grants lines: 61 (TESTED work) and 11 (RENEWED), by grep -n today.
- Squash line: 87 bytes (printf '%s' | wc -c).
- Brief: 0 at-signs; 2 lines with an em-dash, both inside verbatim Kam quotes.

## Raw outputs
Ordinal greps: `0` then `1`.
PIN grep tail: `43:if PIN == "331f9b64..."`, `44:if PIN == "6412a4ce..."`, `45:if PIN == "61f82b55..."` (count 16).
decision_queue list: 199 ruled undelivered secuura ids (200 lines with the footer `199 decision(s) [ruled, undelivered, prefix=secuura]`). Full raw output saved at /private/tmp/claude-501/s/885430652197/scratchpad/dq.txt (41185 bytes, too long to paste; the brief lists every id). The card line: `[ruled] secuura-ks1690-oauth-refresh-needs-live-session-1207 ... => a @ 2026-12-07T20:14`.

## Unsure or contradicting
1. Time: the commission says ruled 20:12; the queue prints the answer at 20:14. I wrote 20:12 (commission) in the card line and noted 20:14 in PROVENANCE.
2. The verbatim Kam quote contains an em-dash; kept, against the no-em-dash rule, because it is verbatim (as K 103rd's brief does).
3. K 104th HANDOVER vs commission: it says after_go_k104 demands body-edit GO lines and pr_k104 can write a body; the commission said to copy K 103rd's shape, so STEPS 2 carries both traps (derive from after_go_k103 or remove the marked blocks; restore the refusal in pr). Not a contradiction, but the re-key is more than a label change. Its trap 1 (gate read CI while suites ran) is carried in THE ROW. Its F-02 warning is carried in CONTEXT RULES.
4. K 104th's handover says Code Security Gates had 6 of 135 red on 2308's head; gate 439 says 7 of 135 on 2310's head. Brief uses 7 (gate 439).
5. The commission says Dependency Audit red "on develop too or off this PR's paths"; the gate says develop cannot show it (workflow does not run on develop pushes). Brief says exactly that.
6. The base efe2a425 is PR 2308's squash per K 104th's HANDOVER (stated in the brief).
7. Stamp paragraph carries a drafter's first version after the coordinator slot. Self-check time and PR re-read line are left as [[COORDINATOR: ...]] slots.

Could not do: verify anything on GitHub or Linear (no live reads; PR figures are the coordinator's).
