STARTABLE: YES, after Q-1 (MOVE or STAY) and the other stamp slots are answered; defaults given

# B2771R DRAFTER REPORT (one MPS records kit, seat R438), drafted 2026-12-07 22:45 to 23:00 AEDT (`date`)

## BLUF
- Kit `2026-12-07_B2771R_SEAT-R438_mps-records-pr244-names-landing.md` (sidecar 32 of 32 measured, `stamp_check` rc 0). It makes up to three Jira writes (create the F2 ticket, comment on MPSCALC-442, move 442 only if slot MOVE-442 = MOVE) and ONE root records commit (history entry + JIRA.md section). No CLARIFICATIONS entry (C-220 already holds the ruling; highest heading C-221). The new key, comment id and census are read at run time and filled by the tool.
- Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s471/d2771/`: `b2771r.py` (selftest 15 of 15), `j2771.py` (selftest 20 of 20, in-memory board), `texts_b2771r.txt` (33 labels), `scan.py` (project scanner copy, sha d21a053d).
- **Key judgement for Tuesday (Q-1):** PR 244 does NOT meet two points of MPSCALC-442's acceptance check as worded: "the tier override values ... carry Scale Plus" (the override input stays Auto/Core/Growth/Scale, VERDICT answer 3, MPSCALC-258) and "inventory reads show its Scale and Scale Plus costs" (unitCost/margin absent, F2). Under C-79 that argues STAY. The commission says the ticket moves; the kit carries both texts (CM-P4-MOVE reads those two as not owed by 442) and the slot defaults to STAY.

## FACTS RE-MEASURED (instruments)
- `gh api -X GET` (MPS GH_CONFIG_DIR) 22:46: PR 244 merged true, merged_at 11:25:31Z (22:25:31 AEDT), merge commit `10e3ec3a...`, head `e5deae1f...`, base `7d2b54da`, 2 commits, 14 files, +343 -28; commit parent `7d2b54da`, tree `2382a8ee` = head's tree; squash checks 8 of 8 success, head 9 of 9; main = squash; alerts 0; open PRs 0.
- Raw GET at `10e3ec3a` + `grep -n`: InventoryEndpoints.cs:307 cost reads `t.Core.Value`, :325 MarginPercent, :321 cost by tier with four tiers; openapi.json:2130 "its Core tier price".
- Jira GET (`jr.py`/`j2771.py reads`): 442 Backlog, 0 comments, transitions incl. 41 Done; 442 issues, 274 Done; 99999 404; marker controls fire. Board search for F2 (phrase-quoted): unitCost 2 (405, 301, Done, unrelated), InventoryEndpoints 3 (442, 215, 175), "Scale Plus" 2, "Cost by tier" 1 (442), marginPercent 0, nonsense 0. Note `text ~ "ScalePlus"` reads 0 and the one-token search is tokenizer-dependent: controls only on the phrases above.
- Root repo: HEAD = main = `f8a3ba0e`, clean, no lock, no `records/b2771r`; `MPS #244`, `10e3ec3a`, `B2771R` read 0 in history.md and JIRA.md (control MPSCALC-442 fires).
- Dry run of `build` on the real root with planted key/id (scratch `dry/`): BUILD OK, history +7 lines, JIRA.md +8, 0 removed. Scanner `ALL CONTROLS FIRE`.

## D-DECISIONS (the drafter's)
- D1: R436's shape (tool + frozen texts + scanner copy, sha-pinned). Jira part adapted from the B2727B helpers (fence, duplicate guard, read-back, marker poll) in a new single file.
- D2: F2 is a NEW ticket (search stated above); F3 and F4 are lines in the history entry only (HI-2), as commissioned. Dependabot alert 14 and the two open BACKLOG items are one history line (HI-3), no BACKLOG row.
- D3: JIRA.md section appended (earlier Jira-writing passes did; R436 had no Jira so no JIRA.md). Commission says "one history entry": see Q-2.
- D4: texts say "the coordinator's reading" for clause readings; the product owner's words appear only as quoted in C-220 (no "chose/ruled" verbs).
- D5: the verdict's hosted-check wait (its first finding) is stated closed by the landing (8 of 8 success on the squash, measured).

## Q-QUESTIONS FOR TUESDAY (defaults)
- Q-1 MOVE or STAY on 442: default STAY (see BLUF). MOVE needs your reading that override (MPSCALC-258) and unitCost (new ticket) are not owed by 442.
- Q-2 JIRA.md section: default append. Q-3 no CLARIFICATIONS entry: default yes. Q-4 model: Opus (R432/R436 precedent); alternative Sonnet, C7 (`model-routing.md:97`). Model id from models_latest.json: claude-opus-5-5.
- Q-5 CM-P3 (clause-by-clause reading) and CM-P2 are the comment's substance: read them byte for byte at the stamp (row C7).

## UNMEASURED / NEVER RUN
- Every Jira write (POST create, comment, transition) and every git write: ran only against the in-memory `Fake`. Real POST body shapes copy B2727B's (issuetype id 10030, ADF paragraphs, transition 41), which landed 442 earlier today.
- `Real.send` and `board()` GET paths were exercised (reads, snap: 442 issues, 274 Done); the `search/jql` `comment` field total was read for all keys.
- The clause readings in CM-P3 are DERIVED from the verdict, the build STATUS and the kit B Q-2 default, not from a re-read of the diff. Browser specs (263) are the build's local run, not re-measured.
- Stale CI: no wait needed (squash checks already 8 of 8).

## OUTSIDE THE FENCES
I wrote the kit, its sidecar, this report and files under the scratch folder (tools, texts, drafts, `dry/`, `lanetest/`, raw GET copies of three code files at `10e3ec3a`, `jr.py`). Jira: GET only, through `jr.py` and `j2771.py reads/snap` reading `4_Credentials/.env` in-process (token never printed). GitHub GET only. I wrote nothing under `!CODING`, used no `decision_queue.sh`, read no WEDNESDAY/FRIDAY file.
