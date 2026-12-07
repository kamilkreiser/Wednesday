# BRIEF: Seat C 65th, Secuura/Blockchain-C. BUILD seat (Opus 5.5, routing row C3: a build on a security surface). KS-1831, PART ONLY: originate `POST /api/documents/:id/sign` (1) refuses a revoked ("withdrawn") or deleted document, (2) verifies the wallet signature. WHO MAY SIGN DOES NOT CHANGE. Plan QUESTION, WAIT, red then green, ONE PR against develop, ONE mail READY FOR GATE, STOP. No merge, no deploy, nothing posted on Linear.

Marks: [C] the coordinator's statement, not established by the drafter. [S166] reported by read-only Seat S 166th at develop a884cf7f3765, not re-read by the drafter. [R] read by the drafter in the SHARED checkout at `0e6479d7b6c06b6f8a77aae1cbad167afbdaa089` (2026-11-10, NOT the tip; that checkout holds neither a884cf7f3765 nor the tip): a pointer, never a fact at your base. [D] two sources differ; both shown.

## CONTEXT RULES
- Read your statusline at boot and after each gate run. 70 percent: write HANDOVER.md. 75 percent: mail ONE line and wrap. If the work will not fit, say so EARLY, in the plan mail, sent well before 70.
- Open NO memory note. Long outputs go to files; read back counts and rc only. EVERY scratch file stays inside your own record folder.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); never `--no-verify`, no force push, no `--admin`; keys only inside python; no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control; never pass a count through `head` or `cut`.
- Work in your OWN full clone from ORIGIN's develop, never in the shared checkout `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files`. Prove it full: `git rev-parse --is-shallow-repository` prints false, `git config --get remote.origin.promisor` prints nothing. List `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/worktrees` at boot; touch no tree that is not yours. State `git branch --show-current` before the first commit. No git in the shared checkout.

## model: claude-opus-5-5
If your pane's model differs, say so first.

## IDENTITY
Seat C 65th (lane C, pane `Secuura/Blockchain-C`). Record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatC-65th/`. Ordinal: `history.md` in that folder's parent holds 'seat c 65th' once (line 14), a forward mention in the 64th's entry ("a NO GO fix round goes to Seat C 65th"), not a seat entry. Count 'seat c 65th' and 'seat c 66th' and read each hit; if a 65th ENTRY exists, take the next free ordinal and say so. Mail to Wednesday only: `[Secuura/Blockchain-C -> Wednesday] <KIND> ... (Seat C 65th)`, body line 1 `Seat C 65th`, no at-sign. Save the boot preflight; every warning goes verbatim into the plan mail.
KIT: the 64th's record `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-64th/`: read its `HANDOVER.md` (push line, gh env note, hook timing); copy what fits from its `tools/` (boot_sweep.py, gates.py, measure.py, push.py, send.py, watch.py, wrap.py) into YOUR folder; never edit theirs.

## AUTHORITY
Grant row, `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` line 11, row `WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED` (card `secuura-grants-reask-after-stop-1206` = b). EXPIRES words: "END OF SUNDAY 2026-12-13". Build-lane words: "build lanes on tickets with real work left, each behind its QA gate". The same row: "NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD."
YOU DO NOT MERGE AND YOU DO NOT DEPLOY. Your PR goes to a tier 1 QA gate. Demo, production, money, messages to people, irreversible steps: Kam's. The repo is Secuura/Distributed_Secuura on GitHub [C]; use the remote the clone already has. Push only after the push-now step.

RULED BY KAM, NOT YET IN AN ARTEFACT
The card `secuura-ks1831-who-may-sign-a-document-1207` is OPEN and UNRULED (drafter's read, 2026-12-08: `choice=None`). Who may sign is NOT decided. Its default, verbatim: "Nothing changes in who may sign. The signature check and the refusal for withdrawn or deleted documents are built behind a QA gate; KS-1831 stays open for this rule." So this build must not change who may sign, who may ask to sign, or whether an API key or connector may sign. Re-read it at boot (`bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks1831-who-may-sign-a-document-1207`, to a file); if ruled since, STOP and mail.

## THE TICKET
KS-1831: Bug, priority 2, Backlog in the saved copy (last update 2026-10-30); its title says any tenant user can sign any document, can turn a revoked one into signed, and no signature is verified. Read it WHOLE on the board at boot (description, every comment), report any difference from the saved copy. NOT yours to move, assign, close or comment on; it STAYS OPEN for the who-may rule. The PR title `Refs KS-1831:` may move it via the Linear integration: read its state after the PR opens, report any move, do not undo it.

What the sources say, to re-verify at your base:
- [S166, mail line 61] documents.ts about 1397: no role, owner or status check; about 1438: accepts any signature starting `mock_signature_` or longer than 50 characters; about 1451-1454: writes "signed" over any state. Request-to-sign (about 1343): no role or owner check (KS-1832, not yours). The Sign button sends a wallet signature (DocumentDetail.tsx about 253-257).
- Gate 19 comment (2026-10-29): revoke, sign with a `mock_signature_` value, anchor: the document is un-revoked. "Fixing this route (a terminal-status refusal, plus `preserveTerminalStatuses` on its write) is what closes that end to end."
- Gate 32 comment (2026-10-30): a connector `sk_` key with only `documents:read` reaches this route through the gateway's `/api/documents` mount and passes the handler's user check. That is WHO-MAY: not yours to close; your table shows it unchanged.
- [D] The S 166th mail and the card say "withdrawn"; the ticket says "revoked". [R] documentRepo.ts 31 types status `'draft' | 'pending_signature' | 'signed' | 'anchored' | 'revoked'`; its terminal guard (627, 656) is `status IN ('revoked', 'deleted')`; no document status 'withdrawn' in originate src. Establish the names at your base.

## STATE OF THE WORLD
- Develop's tip at the coordinator's last GitHub read: `c629ea9d694f58960fb2f5e92b9425df1bcdef9d` (PR 2313's squash) [C, her note's 01:45 line]. Pin it yourself at boot with `git ls-remote origin refs/heads/develop`, say the sha, re-run before push. Re-read every line number here with your own `grep -n`.
- [R] pointers at 0e6479d7, all to be re-read:
  - `services/originate/src/routes/documents.ts`: `/:id/sign/request` 1251 (stores `walletAddress || user.walletAddress || ''` with the nonce, 1275; returns message `Sign this document hash: <contentHash>`); `/:id/sign` 1305, requires `signature` and `nonce` (1309-1310); lax check 1347; the body's `walletAddress` wins over the request's in the stored signature (1355); write with no options (1360-1363). Precedent for (1): the anchor route's refusal at 1540, 400 `BAD_REQUEST` "Document is <status> and cannot be anchored". Precedent for (2): `/:id/sign-wallet` (3532) calls `verifyMessageSignature(walletAddress, source.contentHash, signature, key)` (3586), 400 `INVALID_WALLET_SIGNATURE`; its role-or-scope gate (3549) must NOT be copied onto `/sign` (that changes who may sign).
  - `services/originate/src/repositories/documentRepo.ts`: `updateDocument` 523, option `preserveTerminalStatuses` 540.
  - `packages/shared/src/cardano/wallet.ts` 352: `verifyMessageSignature(address, message, signature, key)` needs the COSE `key`, checks only that `address` is non-empty (358), binds the payload to the message (390); in what the drafter read it does NOT tie the key to the address.
  - `frontend/issuer/src/components/DocumentDetail.tsx` 247-257: signs `hex(JSON{documentId, contentHash, signedAt})` with CIP-30 `signData`, posts `{walletAddress, signature: JSON.stringify(signedData) when not a string, payload}`. It sends NO `nonce`; no front end calls `/sign/request`. `frontend/issuer/src/services/api.ts` 327-330: a `sign` helper typed `{walletAddress, signature, network}`.
  - Gateway `services/api-gateway/src/routes/verification.ts` 1127-1128: both sign routes behind `authenticateToken(true)` and `blockPendingApproval`. Gateway `src/index.ts` 909: the SAME lax check on the mock wallet authenticate route inside `ENABLE_MOCK_ENDPOINTS` (883-885): OUT OF SCOPE; report it only.
  - `mock_signature_` users under `tests/e2e/tests/`: `recruitment/fixtures/recruitment-helpers.ts` 292 (`mockWalletSignature`), used by `recruitment/happy-path-wallet.spec.ts` 117-160 (request, then sign with a mock value, expects ok). `documents.api.spec.ts` 131-160 signs with no signature and no nonce and expects 200.
  - Originate unit test on `/sign`: `ks1868-documents-signing-routes-message-coercion-unreadable-throw.test.ts` 169.
- `packages/shared/src/__tests__/wallet-signature.test.ts` cell 'accepts a valid wallet signature over the message' is RED on untouched develop, a known older fault: Seat C 64th saw this FILE fail one cell on base 9e21b3b3c20d (its HANDOVER lines 36, 42, cell not named there); the cell's name and "two seats' runs" are the coordinator's statement, not established by the drafter. Do NOT paper over it: run it at your base; if your design uses `verifyMessageSignature`, say whether that red means the helper rejects valid signatures today. Fixing the helper is a STOP and a QUESTION.

## TASK
ONLY originate's `/:id/sign` handler and its tests (plus what the ANSWER licenses):
(1) a revoked or deleted document (names as at your base) is refused BEFORE any write, and the write passes `preserveTerminalStatuses: true` so a race cannot un-revoke it;
(2) the signature is verified cryptographically; the `mock_signature_` prefix and over-50-characters rule are gone.
Nothing else changes: same callers admitted, other refusals as today, same success shape.

## THE PLAN MUST ANSWER, FROM THE CODE AT YOUR PIN
1. What exactly is signed: the server's issued message, the raw contentHash, or the front end's JSON payload (they differ today [R]); which one (2) verifies, and why.
2. Which key or wallet it is verified against and where that binding comes from (the request's stored address, the body's address, the user's registered wallet, the COSE key alone); whether the key is tied to the address, by what code; where the COSE `key` comes from (no `key` field today [R]).
3. What `mock_signature_` serves today (tests, e2e, demo data, seeds, a dev mode, the front end), what breaks when refused, and whether a running demo flow needs it.
4. Which statuses (1) refuses, the code and error body (default: the anchor route's 400 `BAD_REQUEST` shape). `signed` written over `anchored`: default NOT touched, reported.
5. EVERY call site: gateway mounts and proxy, front ends, api.ts helpers, connectors and Platform S, scripts, seeds, e2e and unit tests; per caller, what it sends and whether it still succeeds after.
6. Whether stored signatures or demo flows depend on the lax check (from code; no query against any box).
7. The table design (below).
If (2) cannot be designed without deciding who may sign (say the only usable binding is the caller's registered wallet, refusing callers with none), STOP and ask. Never guess. If the front end's Sign button cannot succeed today (no nonce [R]) say so; changing the front end is a QUESTION.

## THE BEFORE-AND-AFTER TABLE
BY PROGRAM over callers (each role at your base and none; owner; non-owner; platform admin; connector `sk_` with `documents:read` only and with `documents:write`; other tenant) x document status (each at your base) x signature (valid; forged; wrong key; wrong message; `mock_signature_...`; 51+ characters of junk), the REAL handler at base and head. Proves: for a live document with a valid signature the admitted callers are IDENTICAL; every changed cell is a refusal by (1) or (2). CONTROL: a mutated head (say the 3549 role gate pasted in) that the table shows DIFFERENT. Save evidence/table.md and its generator.

## STOP (mail a QUESTION, do not decide)
Any change to who is admitted, who may ask to sign, or whether a connector may sign; any migration or stored-data change; any change to the gateway, the contract or packages/shared (the red helper included); a new dependency; a request field added or renamed, or a front-end change, unless the ANSWER licenses it; the mock path needed by a running demo flow; the card ruled since boot; anything you cannot establish from code.

## STEPS
1. Boot: preflight saved; ordinal; identity; card re-read; develop pinned and said; own clone proven full; worktree list; KS-1831 read whole; this brief's sources read; open PRs touching `routes/documents.ts` listed (read only).
2. Run `npm --prefix services/originate run generate` from `Blockchain/Dev` in the fresh clone before the first push (the pre-push hook's leg 14 fails without the generated Prisma client). Build `packages/shared` before the first test.
3. PREDICTIONS written to your folder before the first run: which cells go red at base, which go green at head, with names and counts; the shared wallet-signature cell's state.
4. PLAN mail (QUESTION, topic `plan confirmation`), then WAIT for the ANSWER before ANY edit; re-check the inbox about every 3 minutes. It carries: the pin; answers 1-7 above; every call site, listed before anything is gated; files to touch; the exact edit; the branch name (no ticket key); lint and typecheck commands; originate suite and the shared wallet-signature cell at base; launcher warnings verbatim; the statusline figure; whether it fits before 75 percent.
5. Build: tests first, RED for the stated reason, then the change, then GREEN. Cells named by what they pin: refuse revoked; refuse deleted; write keeps a terminal status (race); accept a valid signature on a live document; refuse forged; refuse wrong key; refuse wrong message; refuse `mock_signature_` prefix; refuse over-50-characters junk. MUTANTS (drop the status check; drop `preserveTerminalStatuses`; restore the prefix rule; restore the length rule; verify the wrong message): each turns a named cell red; runs saved. NO assertion weakened: shown by program (assertion lines and cell names of every touched existing test, base vs head). Whole originate suite before and after, counts and failing set. Lint and typecheck over touched files and tests. ONE commit, message `Refs KS-1831: ...`.
6. Ask `push now? (Seat C 65th)` (a QUESTION) and WAIT. Push through the hook, no bypass, `ServerAliveInterval=30` on the ssh command of every push; quote the verdict verbatim and the legs run. A REFUSAL is mailed, never retried; a dropped push: mail and ask; a second push uses the same commit. `git ls-remote origin <branch>` in the same action before saying it landed. ONE PR into develop, title `Refs KS-1831:`, Test Evidence block (touched / ran / NOT run), the line "who may sign is unchanged; card secuura-ks1831-who-may-sign-a-document-1207 is open", no closing word. Fragment pair if asked, then `scripts/docs-fragments.mjs check`.
7. THE ONE MAIL, `[Secuura/Blockchain-C -> Wednesday] READY FOR GATE: KS-1831 sign refuses revoked and deleted, verifies the signature (Seat C 65th)`: PR number; head's 40-hex hash read from origin in the same action; diff stat; red-proof table (cell, base, head, assertion tripped); mutants; suite counts before and after; the admission table and its control; every call site and its fate; the shared wallet-signature cell; the Node version of every run; the hook verdict verbatim; what was NOT run. No merge asked.
8. A ticket comment is NOT yours: draft ONE (BLUF first) in your record folder, mail its path, bytes and sha256, leave it UNPOSTED. WAIT; wrap on Wednesday's word. HANDOVER.md kept current throughout. A fix round after a NO GO goes to Seat C 66th.

## ORDER
Boot; pin; card; ticket; call sites; predictions; plan QUESTION; WAIT; red; green; mutants; table; gates; push now?; WAIT; push; PR; READY FOR GATE; draft; WAIT; wrap.

## OUT OF SCOPE
Who may sign or ask to sign; KS-1832; connector admission; the gateway; the contract; packages/shared; every route but `/:id/sign`; the front end unless licensed; migrations and stored data; merging; the gate; any deploy, live box, container or stack (unless the coordinator opens Docker); writing to KS-1831; messages to people; any Datasec project.

NOT read by the drafter: develop at c629ea9d or a884cf7f3765; KS-1831 on the live board; proxy.ts; the connector token code; Platform S; seeds, scripts, demo data; KS-1832; any PR; the e2e specs beyond the lines named; wallet-signature.test.ts beyond its cell names. Every [R] line is at 0e6479d7.

PROVENANCE:
- KS-1831 findings at a884cf7f3765 (1397, 1438, 1451-1454, 1343, DocumentDetail 253-257), the two buildable parts, gate 19 and gate 32 named | /private/tmp/wed_newmail/batch_20261207T113029Z.txt | read 2026-12-08
- Card secuura-ks1831-who-may-sign-a-document-1207 open, ruled choice None, its default line | /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/decisions.json | read 2026-12-08
- Ticket title, BLUF, revoked wording, preserveTerminalStatuses off on the write | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1831_description.md | read 2026-12-08
- Gate 19 chain and gate 32 connector reach | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1831_comments.md | read 2026-12-08
- Bug label, priority 2, Backlog, last update 2026-10-30 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-166th/tickets/KS-1831.json | read 2026-12-08
- Sign, request-to-sign, anchor refusal and sign-wallet lines at 0e6479d7 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/originate/src/routes/documents.ts | read 2026-12-08
- Document status union and terminal guard | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/originate/src/repositories/documentRepo.ts | read 2026-12-08
- verifyMessageSignature signature, address check, payload binding | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/packages/shared/src/cardano/wallet.ts | read 2026-12-08
- wallet-signature cell names | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/packages/shared/src/__tests__/wallet-signature.test.ts | read 2026-12-08
- Front end Sign payload and body | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/frontend/issuer/src/components/DocumentDetail.tsx | read 2026-12-08
- Gateway sign mounts | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/routes/verification.ts | read 2026-12-08
- Gateway mock authenticate lax check | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/index.ts | read 2026-12-08
- mockWalletSignature | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/tests/e2e/tests/recruitment/fixtures/recruitment-helpers.ts | read 2026-12-08
- e2e mock sign | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/tests/e2e/tests/recruitment/happy-path-wallet.spec.ts | read 2026-12-08
- e2e sign expects 200 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/tests/e2e/tests/documents.api.spec.ts | read 2026-12-08
- Grant row line 11, expiry, build-lane and deploy words | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md | read 2026-12-08
- Develop tip c629ea9d (PR 2313 squash) | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-08.md | read 2026-12-08
- 65th forward mention at line 14, wallet-signature red on develop | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08
- Kit, push line, wallet-signature red on base 9e21b3b3c20d | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-64th/HANDOVER.md | read 2026-12-08
- Form of this brief | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC64_ks1536_gdpr_onto_shared_role_check.md | read 2026-12-08

COORDINATOR'S STAMP: <<COORDINATOR STAMP>>

SELF-CHECK: re-read end-to-end for contradictions | <<SELF-CHECK TIME>>
