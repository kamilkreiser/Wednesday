STARTABLE: YES

# B2433 drafter report: seat R380 (NexusAI records: today's open review findings as RD tickets, and pull request 287 on RD-1004)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2433_SEAT-R380_nexusai-records-gate-findings.md` (200 lines, ASCII only), with its `.measured` sidecar (`stamp_check.py` rc 0: 55 claims, 55 measured). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2433/`. Clocks from `date`: the first was 09:36:15 AEDT and the last before this report was 09:48:45 AEDT.

## BLUF
- **Four creates and one comment, each behind its own slot:**
  - NEW-A: the four ws and minimatch advisories that pull request 287 fixed. Task, High.
  - NEW-M: the column mapping builder writes server answers raw. Bug, Low.
  - NEW-K: a kept link swapped during the run is certified purged. Bug, Medium.
  - NEW-X: the dev-only critical advisory in cross-spawn. Task, Low.
  - One comment on RD-1004.
  - Nothing is moved or linked, and nothing is edited.
- **RD-1004 is the ticket for the dated picomatch audit exception** and its three Minor findings. A comment there is the right record for two things:
  - the removal of the exception entry (the advisory was withdrawn, not fixed);
  - review LOW 1 and LOW 2 of pull request 287, which concern the same script and workflow.
- **RD-1004 is the wrong record for the four advisories.** No ticket names any of them (search total 0), so they get NEW-A, in the form of RD-913 and RD-881. This matches the build kit's Q-6 answer: "one ticket for the four advisories and comments on RD-1004".
- **The RD-1071 change and the RD-1072/1073 change are not on main.** The compare of main `d7105916` against each head reads `diverged`, ahead 2 behind 4.
  - The texts cite main `d7105916` for code that is on main.
  - They cite `24d12ce0` and `9fc6b39f` for the branches and say "not yet on main".
  - If either change lands before the seat runs, that create HOLDS and the seat asks.

## The findings
| finding | existing ticket (search) | new ticket or comment | severity |
|---|---|---|---|
| RD-1071 review F1, builder raw writes (line 19) | none. `buildColumnMappingUI` 0, `expected-columns` 0, `/api/setup/schema` 0, the expected.* fields 0. In RD-1014, the builder's name and each of its seven lines count 0 (control `first-run-setup` 9) | NEW-M | Low -> Low |
| RD-1071 review F3, the cell stub (line 23) | none (`rd1071` 0; `userColumns` 1, which is RD-1071 itself at line 3251 only) | NEW-M, Detail | Low |
| RD-1072/1073 review F1, kept link swapped during the run (line 38) | none. `_settleKeptLinks`/`_snapshotKeptLinks` 0, `keptLink` 0, `HOOKSWAP` 0. `"kept link"` gives 4 hits; RD-1073 among them covers removal between runs only | NEW-K | medium -> Medium |
| RD-1072/1073 review F3, the clear has no cell (line 56) | none (`CANARYGONE` 0) | NEW-K, Detail | low |
| RD-1072/1073 review F4, a detail lost when two carries share a name (line 65) | none | NEW-K, Detail | info |
| PR 287 review LOW 1, main() list (line 58) | RD-1004 (`audit-prod.js` 1, `dated exception` 1) | comment on RD-1004 | LOW |
| PR 287 review LOW 2, stale workflow step (line 63) | RD-1004. `npm-audit.yml` gives 11 hits, none naming the step | comment on RD-1004 | LOW |
| PR 287 review INFO 3 and 4 | n/a | NEW-A, Detail, as notes | INFO |
| PR 287 review INFO 5, cross-spawn (line 69) | none (`cross-spawn` 0, `GHSA-ghv9-86vm-4v8m` 0) | NEW-X | INFO -> Low (as RD-742) |
| the four advisories (PR 287's FOR-RECORDS) | none (the four ids OR-ed: 0; `minimatch` hits only RD-913 and RD-741, older) | NEW-A | 2 high, 2 moderate -> High (as RD-913, RD-881) |
| the RD-1004 entry removed | RD-1004 | comment on RD-1004 | n/a |

Every JQL had the form `project = RD AND ( ... )`. The controls fired:
- `DSSUMVALS-283-02DEC` 1
- `AUDITEXCEPT-221-18NOV` 1
- `_settleRefusedNames` 2, which shows an underscore symbol can be found
- `showValidationDetails` 2
- `DSFIRSTRED-285-02DEC` 1
- `key = RD-99999999` 0

The five markers, and their prefixes, each count 0. The highest key is RD-1074.

Left out of every text:
- The RD-1071 review's F2 and F5 are notes. Its F4 is covered by NEW-A.
- The RD-1072/1073 review's F2 belongs to RD-845 and lane N213.
- The RD-1072/1073 review's C-3 is covered by Q-4.

## Facts re-measured (instruments)
- **GitHub** (`gh api -X GET` under the NexusAI `GH_CONFIG_DIR`, logged in):
  - main is `d7105916`. Pull request 287 merged at `2026-12-01T22:18:51Z`; its parents are `26ade811` and `beea079d`; it has 1 commit and 3 files.
  - There are no open pull requests. The branch refs `b2419a/nl3-rd1071-summary-counts` and `b2419b/nl2-erasure-1072-1073` exist.
- **Raw files at their shas** (each hashed): every `file:line` in the texts was printed by `awk NR==n` (`evidence.out`). Between main and the RD-1071 head, `first-run-setup.js` differs on 5 lines only.
- **Audit job logs:**
  - At `26ade811` (job 142948797294, run 46732898962): 4 FAIL lines, 1 NOTE, and `production audit FAILED: 4 blocking finding(s)`.
  - At `d7105916` (job 143040105835, run 46758385363): FAIL for minimatch 0, ws 0 and cross-spawn 0. There is 1 FAIL for tar, the advisory GHSA-25mm-r35j-6hgm. That one is N214's and is named in NEW-A as outside the ticket.
- **Advisories** (`advisories/<id>`): the published times, ranges and fixes in `adv.tsv`. picomatch `withdrawn_at` is 2026-11-18T15:38:56Z.
- **Lock** (python):
  - 622 keys at both commits with the same key set, and exactly three entries differ.
  - cross-spawn is 7.0.6, dev, at line 2974. It is required as `^7.0.3` by execa 5.1.1, which is itself dev, under jest-changed-files.
- **Review quotes:** 13 quotes, 0 missing (`quotes.out`), checked against the verdicts with backticks removed.
- **Scanner:** the copy of `.tools/b2131/scan1947.py` (prefix `3707dc37c4795fbf`) scanned 19 texts in 20 scans with 0 hits. Nine controls each gave 1 hit.
- **Kit checks:** the TEXTS block holds 19 labels, 0 duplicates and 0 bracket mismatches. This was checked over the kit as written.

## Chain inputs
| step | inputs | from |
|---|---|---|
| 0 | kit, scanner file | BASE |
| 1 | compares, main, PR 287, job logs, advisories, raw files, verdicts | GitHub and Tuesday's briefs at BASE |
| 2 | the JQL rows (`terms.txt`, `markers.txt`) | kit BLUF (3) |
| 3 | texts, scanner copy | Step 0 |
| 4 | payloads; NEW-A's key for D-BLUF | Step 3; Step 4's first create |
| 5 | created keys, comment id | Step 4 |

## D-decisions
- **D1:** Findings that share a function are folded into one ticket: F1+F3 go into NEW-M, and F1+F3+F4 go into NEW-K. Each lives in that ticket's Detail section, because the fix and the cell for the main finding close them too.
- **D2:** Texts use the project's BLUF form (headings BLUF, Recommendation, Detail) for creates and the comment alike.
- **D3:** No link and no move.
- **D4:** The order of writes is NEW-A first, so the RD-1004 comment carries its key through the one fill-in, `<<NEWREF-ADV>>`, or its held form.

## Q-questions for Tuesday (each with a default)
- **Q-1 Model.** Sonnet (`claude-sonnet-5-5`, models_latest line 23; routing row C7, line 97). The texts are frozen here and the seat only posts. Row C7's Opus column says "drafts if the comment explains a security finding", which concerns drafting. Default: Sonnet.
- **Q-2 NEW-A.** Priority High follows RD-913 and RD-881, even though the fix has already landed. The ticket stays To Do because the kit allows no transition. Default: High, no move in this pass; a later records pass may move it.
- **Q-3 Folding the review's own-change findings.** The RD-1071 review's F3 and the RD-1072/1073 review's F3 and F4 concern changes that have not landed. They go into NEW-M and NEW-K, not into comments on RD-1071 or RD-1073; the landing records of those changes will carry their review limits. Default: fold.
- **Q-4 Candidate C-3 of the RD-1072/1073 review.** This is the "permanent failure, no operator exit" liveness note. It is left to that change's landing records. Default: yes.
- **Q-5 Launch timing.** NEW-M and NEW-K say "not yet on main". If either change lands first, that create HOLDS and the seat asks. Default: launch before landing them, or accept the stop and a re-word.

## UNMEASURED
- A browser.
- Whether a non-administrator can set the column names or expected-column fields.
- A run of the builder with markup: the review did not run one either, and the texts say so.
- Inode reuse.
- Whether any Windows dev tool spawns a batch file through cross-spawn.
- RD-1004's comment ADF as rendered: only the shape of `post2411.py` was read, not run.

## Outside-the-fences disclosure
No fence was crossed:
- **Writes:** only GET, with no Jira or GitHub write. I used no `cd` and deleted nothing. I wrote only the kit, its sidecar, this report and files in the scratch folder.
- **Credentials:** `4_Credentials/.env` was read only in-process by `jq.py` (no value printed); `.gh-config` was used as `GH_CONFIG_DIR`.
- **Searches:** I ran no recursive search under a project folder.
- **Other seats' files (read-only):** I listed `.tools/b2420d/raw/` and `.tools/b2411/` and read `payload_create_F1.json` keys. I also read Tuesday's B2424 and B2426 kits, by grep only.
