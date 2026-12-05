STARTABLE: YES — kit B2634A (seat R415): follow-on of R414. It writes BACKLOG (R414's 13 ticks, 10 notes and items 331 to 338, plus 339 = LIMIT-Q), one history entry and the Jira work (1 create, 5 comments). It never writes CLARIFICATIONS. The tool's two defects are fixed. Prototype: selftest 90/0. The whole sequence passed end to end under WRITE (dry Jira) and under NONE. stamp_check exits 0 (93/93, sidecar in scratch).

# B2634A drafter report (commission B2634 plus Tuesday's addendum on LIMIT-Q)

## Read these differences first
1. **Pull request 188 LANDED while I was drafting.** At 11:45:02 it was open. It merged at 11:51:37 AEDT as `06cfc211`, whose one parent is `bc60ff07`, and all 7 check-runs at the merge read success (read 11:57:24). Main is now `06cfc211` and there are no open PRs.
   - The kit records nothing of that landing (Q8). Owed item 336 is still written open, in R414's frozen text.
   - The tick of 336 and gate B2633's other findings belong to the next records pass.
   - Item 339 cites the job reader both at bc60ff07 and at 06cfc211 (lines 97 to 114). The tool checks that 188 merged as 06cfc211 on bc60ff07 alone.
2. **LIMIT-Q: the build's STATUS was wrong about R6, and I measured it before the addendum arrived.**
   - X268 wrote "R6 does not refuse it". It read only the byte half of R6.
   - R6's spelling rule (`repo_rules.py` :48-:50, `check_spellings` :324-:326, run at :418, and by CI at `ci.yml:260`) refuses a quoted value spread over lines.
   - My run of R6's own functions over a copy of X268's `forge2_run1.yml` printed `spelling findings [85, 87]`. The control printed `[]`.
   - This matches gate B2633's m1. Item 339's text follows the VERDICT (m1 and m2), as the addendum ordered. I read VERDICT lines 49-66 and 99-104 myself.
   - **PR 188's body still carries the m1 error ("The rules job's byte rule does not refuse it") unless you corrected it at landing. I did not check.**
3. R414's lane and the records are exactly as ANSWER-3 left them:
   - 50 entries; build.json `b310c4d5`, writes.json `2991e5f1` (CLAR only).
   - CLAR `057202db`, BACK `a45980a8`, HIST `ab381370`.
   - Re-read at 11:44:56 and again at 12:06:33.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2634A_SEAT-R415_oxpd2-records-followon-backlog-history-jira.md`
  - 86241 bytes, sha256 `6a925578…3d4d`.
  - Last line: `READ-WHOLE-BY-TUESDAY: ____`. There are 9 `____` slot lines.
- **Tool:** `<d>seat-tools/b2634a.py`, sha256 `1c157fbd87a1af2688c43d9d693bcea7b655356fca257690a555e5bd309d4367` (S20).
  - `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s408/d2634a/`.
- **Texts:** 48 in total.
  - 41 are COPIED from B2629A; the tool checks each byte-equal against Tuesday's stamped kit, sha `2f0f7ac3`.
  - 7 are NEW: BL-I9 (item 339) and the history lines H-HEAD, H-LAND, H-OWED, H-SPLIT, H-NOTDONE and H-FULL.
- **Fills:** fixed from R414's check.json (C-281 to C-288, N1 to N8 = 331 to 338, WRITE-DATE 2026-12-05), plus N9 = 339.
- **Order:** `jira`, then `write BACK`, then `write HIST`, then `manifest` (Q3).

## Defect fixes (commission points 3 and 4)
- **Fence:**
  - It refuses a body holding the value of `JIRA_API_TOKEN` or `JIRA_EMAIL`, matched as JSON and as plain text, case-blind. The STOP names the key, never the value.
  - `JIRA_PROJECT_KEY` (= OXPD2, the create's project.key) and `JIRA_BASE_URL` (the request URL, never in a body) are classified non-secret.
  - Any other `.env` key is a STOP. So is a missing or short secret, and a project key other than OXPD2.
- **State and pins:**
  - The expected hash of each records file is its after-hash if writes.json says this tool wrote it, and its pin otherwise.
  - Builds always start from `<lane>/before/`.
  - A rebuild compares against build.json and replaces nothing.
  - CLAR must read `057202db` at every command, and any CLAR entry in writes.json is a STOP.
- **R414 equality, proven at build:**
  - The run of eight rebuilds R414's `BACKLOG.probe.md` byte for byte.
  - This kit's probe equals R414's probe plus item 339, and nothing else.
  - The create body and the five comment bodies equal R414's build.json and `work/J-*.txt`.
- **Resume:**
  - A second `jira` after a partial run never creates twice and posts only the comments still missing.
  - `write BACK` may run once the create is recorded.
  - Each of these runs only on your ANSWER.

## What I ran
- **Selftest:** `SELFTEST: 90 cases, 0 FAIL`, in both prototypes. Among the cases:
  - 14 fence cases. These include:
    - a create holding the project key OXPD2: passes;
    - a comment holding the project key: passes;
    - the token in a create, and the token in a comment: each refused, naming `JIRA_API_TOKEN`;
    - the email upper-cased: refused, naming `JIRA_EMAIL`;
    - R414's old rule refuses the real create (the defect, shown);
    - the real create and the five real comments pass against the real `.env` secrets, in-process.
  - 15 order cases and 6 state cases.
  - Dry Jira runs: a full run, a resume, and a re-post that is refused.
- **Full sequence, proto (JIRA WRITE, dry transport)**, log `<d>proto/lane/logs/sequence.log`:
  - selftest, check, build, jira, check, build, write BACK, check, build, write HIST, check, build, manifest: each rc 0.
  - check never refused a file the tool itself had written.
  - Rerunning write BACK, write HIST and jira was refused each time (rc 3).
  - CLAR `cmp` rc 0.
  - The BACKLOG diff against the probe is exactly 1 line (item 335's key).
  - `MANIFEST 30e10cd6…`.
- **Full sequence, proto-none (JIRA NONE):** the same results. The final BACKLOG equals the NONE probe (`cmp` rc 0), the history entry carries the H-JIRA-N line, and `MANIFEST db42344c…`.
- **CHECK OK line, as the prototype printed it:**
  - `n 288 m 330 X 137; texts 48 (copied 41 EQUAL to B2629A); sources 41 equal; R414 CLAR only; C-281 to C-288 stand; P-G 5 equal; lines 93 hold; R6 line [85, 87] control []; P188 merged 06cfc211; …`
  - Jira totals are as R414 read them; the label holds 10 issues.
- **BUILD OK:** probe `e489dc72d8a3` (with Jira) and `937f407e2958` (NONE), each equal to R414's `8797c480fd5f` plus item 339. 93 record lines and 18 Jira paragraphs scanned, 0 problems (with the project's scanner b1785, S21). The diff hunk count is 33.
- **Other measurements:**
  - `.env` was read in-process: key names and true/false values only.
  - `gh api -X GET` reads.
  - The R6 probe in scratch.
  - `stamp_check --init`, then fill, then check: rc 0. The sidecar is `<d>stampcheck/kit.md.measured`, beside a byte-equal copy of the kit. It is not beside the kit itself, because the commission allows only two files.

## NOT run
- No real Jira POST and no write in the project.
- The seat's tmux and cp steps.
- The RECORDS HOLD path: its last line form is untested.
- How GitHub parses LIMIT-Q's shapes (UNMEASURED, as in the review).
- A minor point: two LINE_FACTS duplicate B2629A rows (edition :96 and :113), so the tool counts 93 unique of 95 rows. This is harmless; the kit quotes 93.

## Chain step inputs
The table is in the kit, under "Chain step inputs". Every input exists at BASE or is produced by an earlier step. The `.env` is read in-process at steps 1, 2 and 4a.

## Questions for you (defaults assumed in the kit): 10
| Q | Topic | Default |
|---|---|---|
| Q1 | Jira | WRITE |
| Q2 | History | ONE entry for R414 and the follow-on, with the H-SPLIT line |
| Q3 | Order | jira → BACK → HIST (item 335 and the history line need the key and ids) |
| Q4 | Item 339's text | per gate B2633 m1/m2 and my re-measure |
| Q5 | Jira for item 339 | none |
| Q6 | JIRA_EMAIL | treated as secret |
| Q7 | Dates | WRITE-DATE fixed at 2026-12-05; history heading from `date` |
| Q8 | PR 188's landing | not recorded here; 336 written open |
| Q9 | MPS B2632 Minors | excluded |
| Q10 | Partial Jira run | STOP, then resume only on your ANSWER |

## UNMEASURED
- GitHub's parser on LIMIT-Q.
- The real Jira create and comment answers: only the dry transport and fake transports were used.

## Outside the fences (disclosure)
- **Kit placement:** placed with `cp -n` from my assembled scratch file (it is 86 KB, as B2629A's was), then `cmp` rc 0.
- **Importing project code:** I imported R6's functions from my GET copy of `repo_rules.py` at bc60ff07 and ran them on a scratch copy of X268's probe. This is a measurement, not a tool probe, and nothing was written in the project.
- **Refused calls:** two Bash calls were refused by hooks before they ran (one held a `cd`, one a `====` separator) and were re-issued.
- **Quarantine:** an earlier prototype lane, made before 188's landing, was moved aside to `<d>proto.run1`. Nothing was deleted.
- **Scratch:** everything else is under `<d>` only.

LAST READ: Sat  5 Dec 2026 12:07:15 AEDT
