PR 2297: GO WITH NOTES (at head 5e6310bd2b4b952f5bf14ea917630713270be96e; delta, tier 1)

# QA GATE 426, delta, tier 1: PR 2297, KS-1695 gap 2, after the one text-only fix round

Gate: claude-opus-5-5. Findings only. Started 2026-11-29T13:01:36Z; PR re-read at 13:07:37Z (times from `date -u`).

**PR state**
- **Start** (13:01:49Z; gh as kksecura; raw JSON through urllib):
  - open, not draft, not merged;
  - head 5e6310bd2b4b952f5bf14ea917630713270be96e; base develop 5e6f287b591a34129e34bfd7ec503e9af00f9b92, equal to develop's ref read in the same run;
  - 2 commits, 7 files, +552 -4, mergeable true;
  - body: 21193 characters, 21208 bytes, 170 lines, sha256 ba0cfa87f8c20c6aaaadd72500c4863289fe892f1e81555df366a74e92f78ca8;
  - updated 12:57:15Z.
  - Every figure equals Wednesday's 13:00:58Z read.
- **End** (13:07:37Z): every figure is the same, and the body is byte-identical (`cmp`). The head, base and body did not move.
- **Title, unchanged:** "Refs KS-1695: a document with no recorded owner opens only to its creating connector or a platform administrator (gap 2)". See G426-1.

**My setup**
- `_work/repo` is a `--no-local` clone of gate 425's `_work/repo`.
- I fetched the new head by sha from the fix seat's `s-c50-fix`. That was a read of their tree; the fetch wrote only into my clone.
- The object id is 5e6310bd2b4b…, which equals GitHub's head. It is content-addressed, so it is the same commit. `fsck --connectivity-only` printed nothing.
- Worktrees: `_work/new` (5e6310bd) and `_work/gated` (6c4e93b4).
- No database, no suite run, no install, no `npm`, no Docker. Only `node` ran the fragment checker, which uses node builtins only.
- Outputs went to /private/tmp/g426/out first and are copied to `_work/out`.

## BLUF

- **GO WITH NOTES.** The delta is text only, and the code is byte-equal to the code gate 425 judged. Every new sentence about who can still read rests on a gate 425 line or raw cell, and I re-derived each one from gate 425's own outputs.
  - **G425-2 is MET.** No phrase saying the list hides owner-less rows survives in the body or in either fragment. Positive control: the same search hits on 2 lines of the old body (45 and 144) and 1 line of the old cheat fragment (4).
  - **G425-1 is NAMED AS OPEN BY RULING**, plainly, in all four places the brief named:
    - KS-1688 is named for `/version`;
    - no ticket key is invented for `/transfer-custody`.
  - **Gate 425's line-147 expectation holds.**
- **Point 1 holds** (diff, blob ids, one parent and author fields are under Point 1 below). Gate 425's findings on the code and tests stand unchanged. I did not re-run them.
- **Notes. None blocks:**
  - **G426-1 (Low):** the PR title and both fragment headlines still say "opens only to" with no route named.
  - Five Notes, G426-2 to G426-6:
    - a third, unused list arm;
    - the whole-suite line leaves out its role and its failures;
    - "recorded on KS-1688" is not verified;
    - one lowercase "stuart" inside a card id;
    - the key-count duty is not spelled out.

## Point 1: the code is the code gate 425 judged

- `git diff --stat 6c4e93b4b957 5e6310bd2b4b`:
  - exactly the two fragment files: cheat 2 lines changed (+2 -2) and flow 3 (+3 -3), 5 insertions and 5 deletions in all;
  - `--name-status`: two `M` lines.
- `git diff --stat 5e6f287b591a 5e6310bd2b4b`: the same seven paths, +552 -4.
- **Blob ids at the gated head and at the new head:**

  | file | blob |
  |---|---|
  | `routes/documents.ts` | 9de4d7e353a0, EQUAL |
  | `ks1695-certification-reads…test.ts` | 489835ef8a28, EQUAL |
  | `ks1695-ownerless…integration.test.ts` | 788ca2d9f303, EQUAL |
  | `ks1695-ownerless…test.ts` | 76204e3f23c5, EQUAL |
  | `ks2275-…test.ts` | 9e8af798b5a3, EQUAL |
  | cheat fragment (control) | c4a522a49e7a → c3af67694229, DIFFER |
  | flow fragment (control) | 585838871874 → c1ea9cff7313, DIFFER |

  Both trees have 6317 entries.
- **The commit:**
  - one parent, 6c4e93b4b95776216ac9a9c15eac04bdf2699253;
  - tree dc667f80dcde;
  - author and committer are both `kksecura <kamil.kreiser@secuura.ai>`, 2026-11-29T23:51:42+11:00. That is the same name and address as the gated commit, so the S3 ruling holds.
- **Gate 425's findings on the code and tests stand unchanged and were not re-run:**
  - its cell table and attack cells;
  - the jest, tsc, eslint and vitest figures;
  - the mutants (G425-3 survivors included);
  - G425-4 and G425-6.

## Point 2: every changed sentence (body as raw JSON, both fragments)

- **What I compared:**
  - The old body is gate 425's own saved copy, `_work/out/body_start.md`: sha16 16ca5b337aee2755, 159 lines. That copy equals its `pr_start.json` and `pr_end.json`.
  - The seat's `evidence/` copies equal those figures: step0 and prebodyedit are 16ca5b…, and afterbody and after_readback are ba0cfa87….
  - My own live read is ba0cfa87…, so the seat's copies are true copies.
  - The diff is in `_work/out/body_diff.txt`: 8 hunks, with old lines 6-8, 45, 51-52, 64, 75, 82, 138, 144 and 146-147 replaced or extended.
- **The four write-route and list sentences rest on raw cells.** I read them in gate 425's `out/atk_{atk,atkA}_{super,app}.jsonl`, written by its `tools/g425-attack.integration.test.ts`, which I read at the cells concerned.
- **Ticks:** ✔ means true as written.

| new body line / fragment | sentence (short) | judgement and what it rests on |
|---|---|---|
| body 6-8 | both build points "decided on 2026-11-29, each as option a", with the two card ids and labels | ✔ by `show`: certification-rows card ruled `a` at 2026-11-29T22:47:49+11:00, labelled "Keep it strict"; shared-identity card ruled `a` at 22:47:46+11:00, labelled "Build it as written and measure before deploy". Neither date crosses midnight in UTC. See G426-6 for the duty option a's detail carries. |
| body 45 | "Nothing changes … for any rule on who may write …" plus "Two things are not as first written … list still shows … two write routes still hand …" | ✔ It rests on the G425-1 and G425-2 lines and the cells below. |
| body 46 | "measured at head 6c4e93b4b957 on real SQL, as superuser and as the application role; the answers are the same on develop" | ✔ The `w:` cells it describes are identical on all four runs (head and arm A, super and app): version-by-B 201, child-read-by-B 200, transfer by the person 201 then GET 200, connector transfer 201. The `w:` cells that DO differ by arm (a person reading a child, the replay-then-read) are not among the claims. "Neither route asks whether the caller may read the source" is gate 425's reading of the code, and I confirmed it: neither handler (`documents.ts` 2649-2822, 2174-2560 at the new head) contains an owner, cloak or creator check; its 403 is role or scope only and its 404 is existence only. |
| body 47 | version: "another connector … 201; its own GET of the child answered 200, with the child's description and content hash equal to the parent's. Its 201 also echoes the parent's title" | ✔ `w:version-by-B` 201 with `title_echo` "g425 … (watermarked)"; `w:version-child-read-by-B` 200, `child_description_is_parents` true, `child_data_contentHash_is_parents` true, all four runs. The title echo IS a measured cell; the seat's table under-claims it as "not one of its listed w:* cells". KS-1688 (High), option a on 2026-10-20 and the delivered line "no build on KS-1688 before Stuart's answer" ✔ by `show`; see G426-4 on "recorded on KS-1688". |
| body 48 | custody: "an ISSUER_ADMIN person named themselves new holder of an owner-less document and got 201, and their GET then answered 200. A connector holding the transfer scope also got 201 (its read afterwards was not measured). The route's role list also names ORG_ADMIN, SYSTEM_ADMIN and SUPER_ADMIN (the gate's reading of the code)" | ✔ **Trap (a) is kept apart correctly:** `w:transfer-custody-to-self-by-person` (role ISSUER_ADMIN, newHolderId equal to itself, on A2, which is owner-less) 201, then `w:after-transfer-person-reads-A2` 200; `w:transfer-custody-by-other-connector` 201 on A3 (owner-less) with no read cell after it. ORG_ADMIN is labelled as reading, and I confirmed it: `DOCUMENT_WRITE_ROLES` = ISSUER_ADMIN, ORG_ADMIN, SYSTEM_ADMIN, SUPER_ADMIN (`middleware/documentWriteRoles.ts` 37; `documents.ts` 2167). The cited lines are true: 2188 role-or-scope, 2435 load, 2538-2542 `SET owner_user_id`. Unstated but not hidden: that connector named a PERSON (U_B) as the new holder, so the read it enables would be that person's. No ticket key is invented. |
| body 49 | "At the head the same callers' direct GET of that document is 404" | ✔ `ctl:other-connector` 404 and `ctl:issuer-admin` 404 at the head (200 on develop). These cells read document A, a sibling made the same way as A2 and A3. |
| body 55 | the 24 of 36 citation moved to the entry heading; "the split … is from the coordinator's note of that day, which is not in this repository" | ✔ The '2026-10-20 — Seat D 27th' entry (history.md 14441 today) says "19 of 31 → 24 of 36". The split "(12 with creation row, 12 without)" is in Wednesday's daily note 2026-10-20 line 367. "under live traffic" is old text: the entry says the owner-less figure moved "during this round", and its "live dev-ps traffic" is about the 055 count. Not in this delta, and not a safety claim (the seat flagged it). |
| body 56 | 055: 7 rows on Kintsugi, 31 on demo, cited by entry heading | ✔ The D 27th entry: "MIGRATION 055 … inserted 7". The '2026-10-21 — Seat D 28th' entry (14390): "055 inserted 31". **Trap (e) holds.** |
| body 68 | "Every 'this head' figure … is from 6c4e93b4b957 …; the second hook verdict and the second docs-fragments check below are the new head's … byte-equal" | ✔ **Trap (d):** the jest, tsc, eslint, vitest and first docs-fragments figures are all the gated head's; only lines 86 and 87 are the new head's, and I re-derived both. Nothing is presented as run at the new head that was not. "Byte-equal" is my point 1. |
| body 79 | "Run by QA gate 425 …: … eleven init files docker/init 01 to 08, the application role's grants and all 60 migrations (60 applied, 0 failed). Head: 4 of 4 … both roles. Arm A: I2, I3 fail with 200 on both roles; I1, I4 pass. Whole suite: 424 cells on each arm, arm A 299 pass, head 301; exactly I2 and I3 differ" | ✔ Every figure re-derived from gate 425's raw outputs: `docker/init/0[1-8]*.sql` = 11 files at the new head; `migrate_one.log` "applied=60, failed=0"; `integ_i4_head_{super,app}` 4/4; `integ_i4_a_{super,app}` 2 pass, 2 fail; `integW_a` 424 = 299 pass, 124 fail, 1 pending; `integW_head` 424 = 301, 122, 1; the cell diff is exactly the 2 cells. See G426-3 for what the whole-suite clause leaves out. |
| body 86 | "The pre-push hook at this round's push (head 5e6310bd2b4b): it printed no line … no path under Blockchain/Dev or systemTest, so the hook ran no preflight leg (`.githooks/pre-push` line 395). This is not a pass." | ✔ The seat's `push/real/push.out` captures stderr (`pushlock_c50_existing.sh` 232: `> push.out 2>&1`) and holds only git's two lines; its precheck confirms the hook was armed. Line 395 at the new head is `[ -z "$changed" ] && exit 0`. The KS-989 format gate runs before it (326-392) and printed nothing; it is not a preflight leg. |
| body 87 | docs-fragments at the new head, OK, ADVISORY lines byte-identical | ✔ Re-derived in my own tree (point 5). |
| body 89 | the four cells "NOT run by the builder … QA gate 425 ran them …" | ✔ |
| body 145 | "(line numbers in this list are develop 5e6f287b591a's; the new block at 1247-1261 and the lines after it are the gated head's)" | ✔ Harmless: the list cites only develop lines. Gate 425 confirmed 3258, 1308 and 3783 at develop. |
| body 151 | "The list still shows an owner-less document to a verified designated recipient whose address matches the document's recipientEmail, and to a token with no user id (… measured on both arms and both database roles; the filter is documents.ts 377-390 at the head). An ordinary person and the creating connector do not see it there. Its GET answers 404 at the head." | ✔ **Trap (c):** `list:verified-recipient` has the document listed, `list:no-userId-token` has it listed, and `list:ordinary-person` and `list:creating-connector` do not, on all four runs; `list:verified-recipient-get-by-id` 404 at the head (200 on develop). The filter is 377-391 (`if (userId && !isAdmin)` … `ownArm \|\| (verified && emailMatches)`). It is narrower than the code by one arm that nothing populates: G426-2. |
| body 153-154 | "Who may write is unchanged …"; the two routes named, KS-1688 for version, custody "to be ticketed by the coordinator" | ✔ |
| body 155 | create replay: 200 with seven fields to another connector, another hash 409 | ✔ `w:create-replay-same-hash-by-B` 200, keys contentHash, createdAt, documentUuid, id, requiresWalletSignature, status, txHash, type; `-other-hash-` 409, all four runs. The body's seven fields leave out `requiresWalletSignature`, a boolean flag and not content; not a finding. "serves owned rows too" is gate 425's reading (its line 166). |
| body 156 | version: 201 echoes the title; an unknown id answers 404 | ✔ `title_echo`; `w:version-unknown-id` 404, all four runs. |
| body 157 | "The list applies no owner filter to such a token (`documents.ts` 377)" | ✔ It is the whole filter that is skipped, not only its owner term (line 377). The old "is also listed every row of its tenant" was a reading of the code the gate measured only as "lists it too" (9 rows, the document among them). The new wording is true and does not hide anything that matters: a reader can see that no filter means every row the page returns. |
| body 159 | the held items: G425-3, G425-4 (measured: a row planted in another tenant admitted a connector on a connection that bypasses RLS), G425-6, the R18 title, any fix to either write route | ✔ G425-4 is gate 425's line 162. The R18 title at the new head, test file line 368, reads "…ruled by Wednesday 2026-10-20 as option (a)", as quoted. |
| cheat 4 / flow 4 | "every rule on who may write, the (document) list (it still shows an owner-less document to a verified designated recipient and to a token with no user id)" | ✔ The same as body 151. |
| cheat 7 | cell title "Who loses a read on this route."; appended "This route only: two write routes, … /version (KS-1688) and … /transfer-custody (no ticket at the time of writing), still hand an owner-less document's content to callers this route refuses (QA gate 425, 2026-11-29)." | ✔ It says "no ticket at the time of writing", not "held" (S2). The grammar of "This route only:" is awkward but the meaning is clear. |
| flow 7 | "A real-SQL file has four cells … The builder could not run it; QA gate 425 ran it on a database built from the stack's init files 01 to 08 and the migrations: 4 of 4 on this branch, and on develop plus the test files the two refusal cells fail with 200." | ✔ It replaces the old "proves the predicate" (G425-7). |
| flow 18 | "…still reads OWNED documents, and the list applies no owner filter to such a token …"; "Two write routes still hand … QA gate 425 measured both on real SQL, the same on develop." | ✔ It agrees with body 157 (Q6) and body 46. |

**The seat's overclaim table** (READY lines 83-105, plan line 71): I judged each row against the cells above.
- Every row is correct, except one that under-claims: the title echo was measured (`title_echo`).
- Its row "B4 and F6 … the gate's reading of code, consistent with what it measured" is right.
- The READY's "no person named ('Stuart' 0 …)" is true only case-sensitively: see G426-5.

## Point 3: G425-2

- **The search:** case-insensitive over the new body and both new fragments, for:
  - `already hid`, `already hides`, `hidden`, `hides`, `hide`, `hid ` (with a space);
  - `does not list`, `not listed`, `HIDDEN from every non-platform caller`;
  - `not shown`, `does not show`, `invisible`, `excluded from the list`, `filtered out`, `only platform`.
  - Result: **0 hits** in all three files.
- **Positive control, the same search over the old texts:** hits on 2 lines of the old body (line 45: `already hid`, `hid `; line 144: `already hid`, `already hides`, `hides`, `hide`) and on 1 line of the old cheat fragment (line 4: `already hid`, `hid `).
- **Every remaining mention of the list,** found with a `\blist(ed|s|ing)?\b` search:
  - body 45, 151 and 157;
  - cheat 4;
  - flow 4 and 18.
  - Each says the list SHOWS such rows to the recipient and to the no-userId token, or applies no owner filter to that token. Each is true as measured (point 2).
- **Beyond the brief:** none of the four PR test files carries `already hid`, `hides` or `hidden`; control: "owner" occurs 28 times in the ownerless unit file.
- **Verdict: MET.**

## Point 4: G425-1 named truthfully

- **'Who can no longer read what'** (body 37-49):
  - it opens "On `GET /api/documents/:id`";
  - its bullet 46 is headed "**Not closed by this PR: two write routes still hand an owner-less document's content to callers this route now refuses.**";
  - its sub-bullets give the measured answers, KS-1688 for /version, and "No ticket yet: to be ticketed by the coordinator" for /transfer-custody.
- **'NOT IN THIS PR'** (153-154, 159) names both routes again, and "any fix to either write route" as held.
- **Both fragments** name both routes, with KS-1688 and "no ticket at the time of writing" (cheat 7, flow 18). No ticket key is invented.
- **Would a reader of the body alone believe only the creator and platform admins can read an owner-less document?** No. "The rule as built" opens "`GET /api/documents/:id` only", and the routes are named in bold in the section a merge reader reads.
- **A reader of one fragment alone:** the body of each fragment says it plainly. Each headline (cheat 1, flow 1), and the PR title, still states the rule with no route named: G426-1.
- **Gate 425's line-147 expectation** ("GO WITH NOTES once the routes are named and G425-2 corrected"): it **holds**. Nothing in this delta stops it.

## Point 5: nothing else moved

- **No person is named** in the body except one lowercase "stuart" inside the card id `secuura-ks1688-ask-stuart-platform-s-version-1020`, which S7 kept by ruling (G426-5).
  - There is no capitalised "Stuart" and no at-sign in the body, and 0 control characters.
  - The fragments have 0 at-signs and 0 "stuart".
- **Linear keys:**
  - old body: KS-1536, KS-1557, KS-1695, KS-2275, KS-278;
  - new body: the same plus **KS-1688** only;
  - each fragment adds only KS-1688.
- **docs-fragments in my own tree at the new head** (`node …/docs-fragments.mjs check`, rc 0; load1 5.49). The last two lines:
  ```
  docs-fragments: flow 117 legacy + 324 new, cheat 112 legacy + 324 new; lint clean, render passes html_docs_check
  OK
  ```
  - The two ADVISORY lines (flow at 6249, cheat at 6235) and the whole log are **byte-identical** (`diff`) to:
    - my own run at the gated head;
    - gate 425's `frag_head.log`.
  - **Control:** I appended an unbalanced `<table><tr><td>` to the cheat fragment in my tree. The check failed (rc 1: "tags are not balanced … FAIL — 1 finding(s)"). The file was restored by copy and its sha256 is 11d4f761…, before and after; porcelain is empty.
- **R18 and the other held items:**
  - The R18 cell title is untouched (blob equal).
  - G425-3, G425-4 and G425-6 and any write-route fix are unchanged in code (blobs equal) and named as held in body 159.
  - The commit's author name and the builder's DECLARED.md were left by Wednesday's S8.

## G425-1 to G425-7

| finding | status at 5e6310bd2b4b | evidence |
|---|---|---|
| G425-1 (Blocker; pre-existing write routes) | **NAMED AS OPEN BY RULING** (way b) | body 45-49, 153-154, 159; cheat 7; flow 18. The measured cells are kept apart from the readings of code. KS-1688 is the version route's ticket, held under the 20 Oct card. No key is invented for custody. The route's fix is not this PR's (Kam's 20 October card). |
| G425-2 (Medium; the list) | **MET** | point 3: 0 hits with a positive control; every list sentence is true as measured. |
| G425-3 (Low; survivors) | **NOT IN THIS ROUND** (named as held, body 159) | test blobs equal |
| G425-4 (Low; no tenant term) | **NOT IN THIS ROUND** (named as held, body 159, with its measured sentence) | `provenance.ts` not in the diff |
| G425-5 (Note; further paths) | **MET** (named, body 155-156) | `w:create-replay-*`, `w:version-unknown-id`, `title_echo` |
| G425-6 (Note; silent catch) | **NOT IN THIS ROUND** (named as held, body 159) | — |
| G425-7 (Note; record items) | **MET for the three edited items**; the author name and DECLARED.md were left by Wednesday's S8 | history cited by entry heading, both figures found (point 2); develop-lines parenthesis (body 145); flow "proves" sentence replaced (flow 7). The new commit's author equals the gated commit's. |

## New findings

### G426-1 (Low; pre-existing text, not in this delta): the PR title and both fragment headlines still state the rule with no route named
- **Found.** Three places state the rule and name no route:
  - the PR title: "a document with no recorded owner opens only to its creating connector or a platform administrator";
  - the cheat fragment, line 1 (`<h2>`): "A document with no recorded owner opens only to its creating connector or a platform administrator";
  - the flow fragment, line 1: "…its creating connector or a platform administrator only".
- **Tested** by reading. The text in each place is unchanged since gate 425, which read it and did not flag it.
- **Why Low and not Medium:**
  - Each headline is literally true of each document's own read decision:
    - in the /version case, the other connector reads a different document, the child, which its own creation row names;
    - in the custody case, the document is owned before it is read.
  - Each fragment's next cells scope the rule to `GET /api/documents/:id` and name both routes in plain words. The body's merge sections do the same.
  - Read by impression rather than by letter, the title would be the one place a merge reader meets the rule with nothing scoping it, and it becomes the squash subject on develop. That is why I name it.
- **Why it does not block:** the body a merge or deploy reader reads states the open routes plainly. The title was outside this round's licence.
- **Smallest change:** at the merge seat, or in any later text round, scope the title and the two `<h2>` lines to the route. For example: "… opens on GET /api/documents/:id only to …".

### G426-2 (Note; pre-existing code, text narrower by one dormant arm): the list's third keep-arm
- **Found:** `documents.ts` 378 at the new head keeps a row when `d.owner?.id === userId || d.rightsHolderId === userId`. Body 151 and both fragments name only the recipient and the no-userId token.
- **Tested by reading the writers:**
  - In the repository, `rights_holder_id` is only ever created as a column (`index.ts` 462, the gateway's `startup-migrations.ts` 581, `seed-azure-dev.sql` 33-34).
  - It is read at `documentRepo.ts` 185 and `adminConfig.ts` 1713, and copied from a source at `documents.ts` 2754, 3509 and 3710.
  - No INSERT sets it.
  - So no owner-less row carries it today, and the sentence is true of every row a writer makes.
- **Why it does not block:** the arm is dormant.
- **Smallest change:** a clause for the follow-up ticket only ("and to a rights holder, once rights_holder_id is ever written").

### G426-3 (Note; body 79): the whole-suite clause leaves out its role and its failures
- **Found:** "The whole integration suite there: 424 cells on each arm, arm A 299 pass, head 301; exactly I2 and I3 differ." The clause leaves out two things:
  - gate 425 ran that suite as superuser only, with no `TEST_APP_DATABASE_URL` (gate 425's verdict, line 115);
  - 124 and 122 cells fail on both arms for environmental reasons.
- **The risk:** the clause sits right after "Head: 4 of 4 pass, as superuser and as the application role", so a reader may take the suite as run on both roles and nearly green.
- **Tested:** `integW_a`/`integW_head`: superuser, 299/124/1 and 301/122/1, and the cell diff is exactly the two cells.
- **Why it does not block:** the figures given are true. The only claim, that exactly I2 and I3 differ, holds.
- **Smallest change:** "(superuser only; 124 and 122 fail on both arms for want of the application-role URL and the platform pool)".

### G426-4 (Note; body 47 and 154): "the Platform S question recorded on KS-1688" is not verified
- **Found:** the card's option a says Kam sends Stuart "one line pointing at KS-1688". Its delivered line is a WhatsApp draft.
- Whether the question is recorded ON the ticket I cannot see without a Linear read, which this gate does not make.
- The card id, option a, the date and "no build … before" are all true by `show`.
- **Why it does not block:** the hold itself is true. Only where the question sits is unverified.
- **Smallest change:** none needed now. If Wednesday knows the question is not on the ticket, "the Platform S question that decision put" is exact.

### G426-5 (Note): one lowercase "stuart" in the body
- **Found:** inside the decision id `secuura-ks1688-ask-stuart-platform-s-version-1020` (body 47), which S7 kept whole by ruling.
- Wednesday's count ("the word Stuart 0") and the seat's ("'Stuart' 0") are true case-sensitively.
- **Why it does not block:** it is an identifier, not a sentence naming a person.
- **Smallest change:** none. It is ruled.

### G426-6 (Note; body 8): the key-count duty of option a is carried only by its label
- **Found:** option a of `secuura-ks1695-gap2-shared-connector-identity-1129` says in its detail: "Before any deploy a deploy seat counts, read-only, how many keys on each box lack their own connector id".
- The body carries the label ("… measure before deploy"). Its recount line (58) speaks only of the document counts.
- S5 restricted body lines 6-8 to the ids and labels "and nothing more", so this is as ruled.
- **Why it does not block:** the duty belongs to the deploy seat, and the brief's RULED BY KAM line records it.
- **Smallest change:** for the deploy brief, not the PR.

## NOT TESTED
- **No run of any kind** on the code: no jest, tsc, eslint, vitest, integration, mutants or database. The delta changes no code; point 1's blob equality carries gate 425's results.
- **Gate 425's raw cells were read, not re-run.** Every write-route and list claim rests on its four `atk_*.jsonl` runs and its attack file as written.
- **KS-1688's live state** (priority, whether the question was put or answered), and any Linear content.
- **The seat's push kit, edit tool and READY mechanics** beyond `push.out`, `status.txt`, the evidence body copies and the overclaim table. In the READY, the "KS-989 format gate … its line 739" figure is not checked; it is not in the body.
- **Whether `/transfer-custody` by a connector enables a read by that connector:** not measured by gate 425. The body says so.

## Process disclosures
- **Writes:**
  - this gate folder (`_work/` clone and worktrees, verdict.md, STATUS.md) and /private/tmp/g426 only;
  - one fetch into my own clone from the fix seat's `s-c50-fix` (a read of their tree; no write there);
  - one planted line in my own `_work/new` cheat fragment, restored by copy and checked by sha256.
- **Slip 1:** a hook refused two commands (one used a shell variable for a git path, one an unquoted `=` word). I re-made each with literal paths. No effect.
- **Slip 2:** in my end-of-gate PR re-read I sent `pr.py`'s stderr to /dev/null, against the shell rule. The only stderr it had printed at the start was a Python `utcnow` DeprecationWarning, and the stdout figures are complete.
- **No database, no Docker, no box, no extranet, no Linear, no GitHub write.**
