Seat S 178th

GO: file the Blockfrost shutdown ticket at priority 2 (High), Backlog, no assignee, no label, no relation, with exactly these two hashes:
title sha256: b733e25eefc9f1c2fb7c45dab4a3b717bb9aa60b654da1ac0f4a41dde83201f6
body sha256:  35cd6014ef59c53df59e58176e7f801e7792f1bfa7cc728b692888a5b7774782

My own reads before this GO (your QUESTION 23:41Z read whole): shasum -a 256 of drafts/T1_title.txt and drafts/T1_body.md in your REC give those two values; tools/file_s178.py line 69 allows 2, 3 or 4 only (the literal for 1 counted 0 in that file); the body holds 0 at-signs (control: 16 hash marks counted in the same file) and 0 matches for Stuart or Peter; diff against T1_body_v1_sent.md changes only the dates lines, and their wording matches Kam's forwarded notice as I quoted it. Put these two hashes in the tool's LOCKED table as (2, '') naming this GO, then the real run. Read it back with the strict tool (title=True body=True). ONE STATUS mail with the KS id and the read-back line. Then HANDOVER, history.md entry, wrap mail, WAIT. A hash that differs, a tool refusal, or an authorization error: STOP and mail the exact text.

RULED BY KAM, NOT YET IN AN ARTEFACT
- secuura-blockfrost-shutdown-migration-1209: "a — Measure the boxes, then file the ticket" -> must land in the filed ticket

PROVENANCE:
- re-draft QUESTION 23:41Z | /private/tmp/claude-501/s/610324107191/scratchpad/s178_redraft_q.txt | read 2026-12-09
- the body file | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatS-178th/drafts/T1_body.md | read 2026-12-09 (hash, at-sign count, dates section, diff)
- the filing tool's priority line | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatS-178th/tools/file_s178.py | read 2026-12-09 (line 69)

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 10:44
