PR 2300: GO WITH NOTES (at head 74694d691c2cdadb0db9d98a5f0cefec83cb70fb; delta, tier 2)

# QA GATE 432, delta, tier 2: PR 2300, KS-1688, the ONE text round after gate 430

Gate: claude-sonnet-5-5, findings only. Started about 2026-11-30T00:11Z, verdict written 2026-11-30T00:20:55Z.

**PR state** (GitHub as `kksecura` after `gh auth status`, raw JSON through urllib)
- Start (00:11:29Z), end (00:19:01Z) and once more after writing (00:21:00Z): open, not draft, not merged; head 74694d691c2cdadb0db9d98a5f0cefec83cb70fb, one parent bf1d513482422afa9e9bd6e29494e117beb35d8a; base c3c630d3152536972ba105d60e60b2c6a0c35d7b = develop's ref; 2 commits, 7 files, +381 -14; mergeable true, unstable.
- Body 15,011 bytes, sha256 7c43145992aaf28e1c8f250b33ce270c0e66852cfe819db87ea36997f54749c9, 99 lines, 0 CR, 0 at-signs; byte-identical start to end. Old body re-hashed from the build seat's saved copy: 12,826 bytes, sha256 8eb67429028069a87636f97f2a0aead4e4fda926877faccc9a20555b80747094. Title unchanged (sha16 7a45456b4ede72db). One issue comment (linear[bot], dated 22:23Z yesterday UTC, before this round), no reviews.
- **No moved head, base or body. Every figure equals Wednesday's read.**

**Trees:** read with git read verbs in `s-c55-base` (full: not shallow, no promisor; it holds the new head; `s-c55-fix` is its worktree). The checker and format gate ran in my own `--no-local` clone under `_work/repo` (full, head checked out, porcelain 0 at the end).

## BLUF
- **GO WITH NOTES. The delta is text only, the four findings are answered, and I found no new sentence that gives anyone more or less version, certify or read access than the code at the head does.**
- G430-2 MET WITH A NOTE (G432-1, Low). G430-3 MET. G430-4 MET. G430-5 MET WITH A NOTE (G432-2, Note).
- One Low (G432-1): "on the multi-tenant path it answers when the lock clears" is measured to 7 s only, and the repository's pooler config carries a 120 s query timeout on the route the deploy script gives that path.
- Seven Notes (G432-2 to G432-8). No Major, no Medium.

## 1. The delta is text
- `git diff --no-renames --name-status bf1d5134 74694d69`: exactly three paths, all `Projects Documents/fragments/` (cheat new pair 1/1, cheat corrected 1/1, flow new pair 3/3: 5 lines in, 5 out). GitHub's commit endpoint lists the same three.
- `git diff bf1d5134 74694d69 -- Blockchain/Dev`: 0 bytes, `--quiet` rc 0; the `Blockchain/Dev` tree id is 5ba1bc4a8af8 at both. **Positive control:** the same filter develop to head lists the three code and test files (+92 -1, +223 -4, +37 -4), tree id 0ce463308e0d at develop. At top level only the `Projects Documents` tree differs between the two heads. **No code and no test line changed.**
- develop to the new head: the same seven paths, with the same A/M letters, as develop to bf1d5134.
- Changed lines, all accounted for:

| fragment, line | change | answers |
|---|---|---|
| cheat `...a-verified-recipient...` 3 | "the default of card" becomes card, option a, label, "the option he chose" | G430-4 |
| cheat `...version-needs-access...` 7 | "Two ways" becomes "Three ways", third item added | G430-3 |
| flow `...a-verified-recipient...` 3 | as the cheat's line 3; "still open when this was built" removed | G430-4 |
| flow, same, 12 | who can certify; whose the derived document is | G430-5 |
| flow, same, 13 | bound, never-returns, Prisma 500, multi-tenant, who can wait | G430-2 |

## 2. Each finding, sentence by sentence (file:line at the new head; `D` = `services/originate/src/routes/documents.ts`)

### G430-2: MET WITH A NOTE (body 23, flow 13)
- "No bound of its own: the call waits for the lock." TRUE of the code: `utils/callerEmailVerified.ts` 33-39 sets no timeout; gate 430 point 3 measured no bound to 12 s. The never-returns case is carried by "the call waits for the lock".
- "On the Prisma path a wait past about 5 s ends in a 500 (Prisma's transaction timeout; ... 500 at the end of a 7 s and a 12 s lock, for verified and unverified recipients, where develop answers 404 at once)": TRUE. Code: `db.ts` 187-198 (a scoped raw read runs in an interactive transaction with no timeout option; default 5000 ms, named at 354); D 2880-2882. Measured: gate 430 point 3 table (head, both roles; develop's 404 as superuser).
- "on the multi-tenant path it answers when the lock clears (7 s measured)": the 7 s is measured (gate 430, superuser only, one database as both). The general form is wider than that: **G432-1**.
- "Only a caller whose token address matches an owned document's recipient address can wait on this read; the owner, a platform administrator and the creating connector never make it": **TRUE as scoped.** D 2758-2759 calls the arm only when `callerMayAnchorDocument` refused; D 1582-1585 admits platform role, owner, creating connector; D 2679-2684 returns before the read without an owner, two non-empty strings and a folded match; `callerEmailVerified.ts` 29 makes no query for a non-uuid id (so no connector makes it, even if its creation-row check failed). Gate 430: 0 reads in 80 owner / admin / connector A calls. The flow's shorter "only a caller whose address matches ..." is TRUE too. A connector's other `users` read: G432-7.

### G430-3: MET (corrected cheat 7)
- "Three ways round it ... and the verified designated recipient of a document that has an owner, if it holds a document-write role or the `documents:write` scope (card ..., see *A verified recipient may version an owned document*)."
- Condition equals the route: D 2703 `isAllowedByRoleOrScope(req, ALLOWED_VERSION_ROLES, 'documents:write')`, D 2663 the list is `DOCUMENT_WRITE_ROLES`; D 2679-2684 owner, match, verified. Equals gate 430's cells: R2 (`OWNER` + scope) 201, R1/R3 201, R4 (`OWNER` without the scope, VERIFIER) 403.
- Card id exact; the cited title equals the new pair's heading. The later sentence on a document with no owner is unchanged and still agrees.

### G430-4: MET (new cheat 3, new flow 3)
- Both: card `secuura-ks1688-recipient-version-what-it-may-change-1130`, option a, ("Recipient may make the version, but not change its details"), "the option he chose". Card file (`decisions.json`): `ruled_choice` a, `ruled_ts` 2026-11-30T08:31:09.074385+11:00, label character for character. The first card: `ruled_choice` b, label exact in both.
- "the default of" and "still open" count 0 in both new fragments (control: the same count finds "default" in the new cheat's scope sentence and "still opens" in the unchanged corrected flow, neither about this card).

### G430-5: MET WITH A NOTE (body 19, flow 12)
- "A recipient holding a document-write role can certify it": TRUE. `routes/certifications.ts` 298 (`DOCUMENT_WRITE_ROLES` or `certifications:write`), 139-150, arm 144-148, asked at 328 and 551. Gate 430 point 5: 201 for an `ISSUER_ADMIN` recipient; other write roles by reading (G432-2).
- "(an `OWNER`-role recipient holding only `documents:write` is refused, 403 ...)": TRUE. 298-299; `hasScope` (`packages/shared/src/security/scopes.ts` 163-180) matches only `*`, the exact scope or `certifications:*`. Measured by gate 430.
- "that file posts an anchor ... at 669": TRUE (the `fetch` of `/api/anchors`).
- "a lineage certification's derived document is then owned by the recipient": TRUE and no stronger than measured. 808 and 828-832 (`owner: { id: issuer.id }`, only with `parentDocumentId`); gate 430 point 5 measured it on the lineage certify. "lineage" is the right narrowing.
- Flow: "so a recipient holding a document-write role can certify from a version it made (...)": TRUE (the child copies `data.recipientEmail`, D 2819; the recipient sets no metadata, D 2769-2771). "that route is not changed here": TRUE (no diff on `certifications.ts`).

## 3. Every other new sentence against its basis
| where | sentence | basis | result |
|---|---|---|---|
| body 9 | round line: gate 430 verdict, one commit on that head, fragments only, the four topics, no code or test line | verdict 430 line 1; point 1 above | supported |
| body 72, first sentence | every figure and column H measured at bf1d5134 unless a line names another head | gate 430 points 6 and 9; build record | head arm supported; A arm imprecise (G432-4) |
| body 72, second | fragments only; only the second-head lines are new measurements | lines 92 and 93 are the only lines naming 74694d69 in the block | consistent with 92 and 93 |
| body 85 | label "first push, head bf1d5134; rc 0, 1037 s" | gate 430 Test Evidence check (the push log) | supported (1037 s carried, not re-read) |
| body 92 | rc 0; printed no line; exits before the preflight (line 395); format gate found no gated package; no leg ran; not a pass | below | **supported** |
| body 93 | checker at the new head: summary line, then `OK` | re-run by me, rc 0 | true; quotation is partial (G432-3) |

**Line 92, checked.** The build seat's `push/real1/push.out` (stdout and stderr, `2>&1`) holds only git's two lines (`To github.com:...`, `bf1d51348..74694d691`); `push.rc` 0. The hook was armed: `core.hooksPath=.githooks`, the file in `s-c55-fix` is byte-equal to the head's blob and executable; the blob is the same at develop, bf1d5134 and the head; the kit pushes with no `--no-verify` (count 0 in its three push files; control "push" found in each). `.githooks/pre-push`: the branch exists at the remote, so lines 137-147 take the pushed range; line 146 keeps only `Blockchain/Dev/` paths (empty here); the format gate runs first, line 388, on all three paths; line 395 exits. `systemTest/scripts/check-package-format.sh` 728-739 selects only `systemTest/<package>/` paths and exits 0 silently when none. My run in my clone (three paths on stdin, `FORMAT_GATE_TREE` = head, an `npm` stub that logs and was never called): rc 0, 0 bytes; `--list` control names akto, api-explorer, oxlint, performance, playwright. "Found no gated package" rests on that silence plus the code; the push itself prints nothing about it.

## 4. The sentences the builder left alone
- Body 7 and new cheat 4 (unverified recipient gets the unknown-source 404, no G430-1 exception): **Note**, G432-5. Nothing about who can version is false.
- The `documentId` certify arm: **Note**, G432-6. No sentence denies it.

## 5. What a text commit can still break
- **Fragment checker, re-run at the new head** in my clone, no install, temp inside `_work/tmp`: rc 0, two ADVISORY lines, `docs-fragments: flow 117 legacy + 326 new, cheat 112 legacy + 326 new; lint clean, render passes html_docs_check`, `OK`. Byte-equal to the build seat's log. With the three bf1d5134 blobs swapped in, the output is byte-equal to the head's. **Controls:** one `</td>` removed from each changed fragment in turn: rc 1, `FAIL`, naming that file. Restored; porcelain 0.
- **No table row or rowspan change:** the sequence of table/row/cell/div/heading/paragraph/list tags with their attributes is identical in all three (22, 40, 50 tags); the only tags added are `code` and `em` pairs; line counts unchanged.
- **0 at-signs** in the three fragments, the added body lines and the new commit message. **No person named** and no "Kam said"; the only new pronoun is the ruled "the option he chose" (once in each new fragment).
- **Author and committer** equal the gated commit's: name `kksecura` and the same address in all four fields, offset +1100; committed 2026-11-30T11:04:08+11:00. `git cat-file -p` of both.

## Findings (new)

### G432-1 (Low): the multi-tenant clause is wider than its measurement, and the repository's pooler config points the other way past 120 s
- **Where:** `Projects Documents/fragments/flow/KS-1688-a-verified-recipient-may-version.html` 13 (no measurement named there); PR body 23 ("7 s measured").
- **Read at the head:** `docker/pgbouncer/pgbouncer.ini` 101 `query_timeout = 120`; the Dockerfile copies that file (line 11); `entrypoint.sh` does not override it (count 0; control "pgbouncer" 38) and `deployment/azure/services.bicep` sets no query, statement or lock timeout (count 0; control `PGBOUNCER_` 10). `deployment/azure/deploy.sh` 695-697 sends the runtime `DATABASE_URL` through pgbouncer when the app-role secret exists; `services.bicep` 818 turns multi-tenancy on for originate and sets no `PROVISION_PER_TENANT_DB`; `db.ts` 437 and `packages/shared/src/db/tenant-pool-manager.ts` 168-174 build the shared pool on `DATABASE_URL`.
- **Inference, not measured:** pgbouncer cancels a query running past `query_timeout`, so on that wiring a lock longer than about 120 s would end the wait in an error (the route's 500) before the lock clears. That behaviour is pgbouncer's documented one as I know it; I did not run it or read any live box. Gate 430 measured this path direct to Postgres, to 7 s.
- **Smallest change** (body 23 and flow 13): "on the multi-tenant path a 7 s lock was answered when it cleared (measured direct to Postgres; longer waits and a pooler's own query timeout were not measured)".
- **Does not block:** it concerns only which answer a matching caller gets during a users lock of minutes; nobody gains or loses access and nothing is written.

### G432-2 (Note): "QA gate 430 measured both" is one write role; the flow names no scope path
- Body 19: both behaviours (201 and 403) were measured, the first as `ISSUER_ADMIN` only; the code (298, 139-150) answers the same for every write role. I grade it Note rather than Low for that reason.
- Flow 12 gives "a document-write role" and omits `certifications:write`, which also passes line 298 (OAuth mints carry granted scopes, `services/auth/src/services/jwt.ts` 203-205). It does not say "only", so it is not false; body 19 names the scope.
- **Smallest change:** "measured as `ISSUER_ADMIN` and as `OWNER`"; in the flow "a document-write role (or the `certifications:write` scope)".
- **Does not block:** both sentences give the access the code gives.

### G432-3 (Note): line 93 says "verbatim" and quotes two of four output lines
- The run also prints two ADVISORY lines (flow at 6249, cheat at 6235) ahead of the summary; they are the same with the first head's fragments.
- **Smallest change:** "... verbatim, after the two ADVISORY lines also printed for the first head's fragments: ...".
- **Does not block:** the verdict quoted (`OK`) and the counts are exact.

### G432-4 (Note): line 72 puts the A-arm figures under "head bf1d5134"
- Lines 77-82 carry arm A figures (develop plus the new test files; defined at line 37), which were not measured at bf1d5134. Line 37's "H = this head" now reads as the new head until line 72 corrects it.
- **Smallest change:** "... was measured at head bf1d5134 (the first push), and arm A on develop plus the new test files, unless a line names another head."
- **Does not block:** the arm is named on the lines themselves and no figure is claimed that was not run.

### G432-5 (Note): three "unknown-source 404" sentences carry no fault exception
- Body 7; new cheat 4; also the corrected cheat 2 ("Everyone else gets the route's unknown-source 404, byte for byte"), which the builder did not flag. For a caller whose address matches an owned document, a failing users read, or on the Prisma path one waiting past about 5 s, answers 500 (G430-1). Body 23 and flow 13 say so for the long lock; the cheat pages do not.
- **Smallest change:** append "(a users read that fails or times out answers a matching caller 500 instead)".
- **Does not block:** the caller still cannot version and nothing is written.

### G432-6 (Note; inherited, out of this PR): the `documentId` certify form rewrites the named document
- `routes/certifications.ts` 322-332 admits through the same recipient arm; 875-896 then sets the NAMED document `certified` (from draft, pending_signature, anchored or signed) and writes certification metadata carrying the caller's `data`. So a verified recipient holding the certify role or scope can do that to the owner's own document, not only certify from its own version. Body 19 points at line 328; neither body nor flow states the effect. Gate 430 measured the 201 and the anchor on the source; the row update is my reading.
- **Smallest change:** a ticket, or one clause after "can certify it": "(the `documentId` form marks the named document itself certified, 875-896; inherited)".
- **Does not block:** pre-existing (KS-2275 / KS-1538 arm), unchanged here, and no sentence says otherwise.

### G432-7 (Note): a creating connector sending `onBehalfOf` can wait behind the same lock, on another read
- D 2722 to `services/provenance.ts` 127-133 reads `users` for an org-bound connector before the source is loaded; a failure there is swallowed (156-161). Body 23 and flow 13 say "this read", so both are TRUE; the connector figures "under 30 ms" are for calls without it (reading, not measured).
- **Smallest change:** none required; optionally "(a connector sending `onBehalfOf` reads `users` earlier, as on develop)".
- **Does not block:** the sentences are correctly scoped and the behaviour is develop's.

### G432-8 (Note): the first commit's message still calls the second card "its default a"
- Commit bf1d513482422afa9e9bd6e29494e117beb35d8a, message body. Not one of gate 430's findings, and a fragments-only round cannot change it.
- **Smallest change:** a squash or merge message written by the merge seat should not carry that wording.
- **Does not block:** the merged files and the PR body have it right.

## NOT TESTED
- Any test suite, `tsc`, eslint or mutant at the new head (no code or test line changed; gate 430's results are for bf1d5134 and are not re-measured here). No preflight leg for either head.
- Anything against a database: no lock, wait, status or role cell was re-run. Every measured figure quoted above is gate 430's or the build seat's.
- The multi-tenant wait beyond 7 s; anything through pgbouncer; the deployed pooler image and config, whether the app-role secret exists on any box, any server's `statement_timeout` or `lock_timeout`.
- Connection-pool exhaustion while matched reads wait: the shared pool holds 10 (`tenant-pool-manager.ts` 170) with a 5 s connect timeout, and gate 430 ran 8 concurrent callers. By reading, enough waiting reads could fail other callers; the new sentences speak only of waiting "on this read".
- Certify by any role other than gate 430's two; the `certifications:write` path; the legacy path's row update. `/recertify` (`certifications.ts` 1550-1590) was read only: a party rule with no role gate, on an existing certification; no sentence in this PR speaks to it.
- The push hook was not re-run; its output is the build seat's saved file. The format gate's selecting case (a `systemTest/` path) was not run, because it installs.
- The "one body edit" claim (GitHub's edit history not read). GitHub check runs. The rendered pages by eye.
- Linear (any ticket, the URL), the extranet, any box, Docker, npm, deploy.

## Process disclosures
- **Writes:** this gate folder only (`verdict.md`, `STATUS.md`, `_work/`: my clone, `tmp`, checker outputs, copies of my tools and reads) and `/private/tmp/g432` (drafts, tools, extracted sources, an `npm` stub). The harness itself saved one oversized command output in its own session folder. Builder trees, the build record and `decisions.json` were read only; I read the card file directly instead of running the queue tool. No push, comment, Linear or GitHub write. No message sent.
- **GitHub token:** taken by `gh auth token` inside python under the named `GH_CONFIG_DIR`, never printed or put in argv. Connection strings in repository files were masked where printed.
- **My clone:** the checker removes its own temp folder (inside `_work/tmp`). One `git checkout` of my clone, written with a shell variable, was refused by the no-cd hook as a write verb it read as outside the project; nothing in that command ran. I then did the controls by swapping file bytes and restoring them, with no further git write verb. An earlier detached checkout of my own clone, also through a variable, had passed.
- **Slip:** several of my commands echoed separator words that begin with an equals sign, which the shell rules bar. Nothing expanded. One command failed on zsh's `$H1:s...` modifier and was re-run with braces.
- No `cd`, no `rm` of my own, no stderr discarded by my commands.
