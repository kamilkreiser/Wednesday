# DRAFTER REPORT: Seat C 56th brief (KS-937 item F-F, the re-link guard reads Dockerfile variants)

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-01_seatC56_ks937_build.md
Drafter: read-and-draft only. Nothing sent, posted, committed or pushed; no Linear, no GitHub, no server. Two reads ran code: the guard `check-shared-relink.sh` (read-only shell) against the real tree in D94 and against a scratch fixture in the session scratchpad. No git object was read in any partial clone (files only; D94 porcelain empty, HEAD 013afdf5ed42 by rev-parse).

**RATING: BUILDABLE.** One line of the guard (line 90), cells that go red on develop (reproduced by the drafter), no migration, no auth, no payment, no person.

## THE PICK

**Pick: KS-937, item F-F.** `check-shared-relink.sh:90` finds its corpus with `find . -name Dockerfile`; both the class selector (108-109) and the cross-check (126-127) read that list, so a `Dockerfile.prod` or `Containerfile` is invisible to both. Reproduced: a root with one good `Dockerfile`, one broken `Dockerfile.prod` and one broken `Containerfile` answers `OK - 1 Dockerfile(s)`, rc 0, under STRICT. Smallest scope on the list (one expression plus cells), a test that goes red on arm A, a second file only for cells, no service touched, no person in the ticket text, not payment.

**Runner-up: KS-1491 (the gate survivors L, B, G, H in the ks1061 mock-completeness guard test).** A test-only change in one originate test file, no person bar in text, no payment. Not picked because its cells are green on today's code and go red only under mutants of the guard's own regexes (a weaker "red first" than F-F's real red), the ticket comment records that the survivors were relayed from a gate and not re-run (a544a88e), and a Peter label edit sits in history (not a bar under the rule in force, but a reason a gate may look twice). The file is in originate, which the k47 round deployed (a test file, no service change).

| ticket | class (S 147th) | verdict | reason |
|---|---|---|---|
| KS-937 | D | **PICK** (F-F) | above. F-B, F-D stay out (U2) |
| KS-1491 | D | RUNNER-UP | above |
| KS-629 | D | not picked | Part B edits `kyc.openapi.ts:195` and regenerates `secuura-api.yaml` (1426707 bytes, a file S 147th's tool could not read); the generator route is NOT ESTABLISHED, so no clean red; the runtime half is a product decision per the ticket's own comment a699de1f |
| KS-1499 | D | not picked | N1 is a docs row whose command is "not established" (HANDOVER line 123); no test can go red |
| KS-1724 | D | not picked | whatsapp-bot parser: whether the connector may import the shared package is NOT ESTABLISHED (HANDOVER line 126); the ticket ships to billing among 30 services (criterion (a) word hit, "billing", though the open item is the parser, not payment) |
| KS-1036 | D | not picked | the open items are board writes and a placement decision (HANDOVER line 127), not build |
| KS-1579 | D | not picked | touches the originate openapi and a real-Postgres cell; the wording item is "or narrow the predicate: decision"; originate is a k47 service (criterion (c), disclosed) |
| KS-1468 | D | not picked | auth test file; ticket prefers a behavioural test on a stubbed pool; item 2 a decision; auth service tests (criterion (c)) |
| KS-851 | D | not picked | kyc `index.ts` 972-977, whether a transaction already wraps the pair is NOT ESTABLISHED; G-1 a decision |
| KS-1033 | D | not picked | three guards, two decisions (which way for guard 2; 9 red findings tied to KS-1032); a Peter relation entry in history (not a bar) |
| KS-1253 | D | not picked | the allow-list question is open and UNOWNED (HANDOVER line 13, 189); the ticket text says "still yours to answer" (comment 69d3c31e): an open question in the ticket's own text, so rule (b) fails; the test row names a `credit` prefix (criterion (a) word hit, though it is a name prefix) |
| KS-1300 | D | not picked | needs a pre-push hook edit the brief must grant (HANDOVER line 145); insertion line not established |
| KS-1284 | D | not picked | anchoring service; a live chain-source sweep stays owed; a Stuart relation entry in history |
| KS-1524 | D | not picked | decision on a cap; the limiter measurement is on a live ingress; api-gateway |
| KS-1605 | D | not picked | three Minors across the package-format gate and the pre-push hook; "check whether a surrounding condition already does this" (line 152) |
| KS-1035 | C | not picked | C for build: the description names the client reviewer on PR 813 and asks for a maintainer dismissal (people in text) |

Criteria check on the pick: (a) the word list: 0 hits in KS-937's text (`/usr/bin/grep -i -c` over the saved read; control: KS-1253 gives 4); (b) none; (c) the file is a repo script, no auth or originate edit; (d) smallest, red first; (e) no migration.

## C-LIST (facts in the commission found wrong, overstated or unconfirmed)

- **C1 (Medium; the model).** The commission names claude-opus-5-5 for a build seat and says to name the routing row after reading. Row C2 (`model-routing.md` line 92) names Sonnet 5.5 first for a multi-file build not decision-shaped; row C3 (line 93, Opus first) is auth, credential, security or money DESIGN and does not fit a corpus selector in a guard script. The table has no row naming Opus first for this work (and its line 27 says an Opus use needs such a row on approval of v1.0). C 55th ran on Sonnet 5.5. Raised as STAMP Q1 with the table's answer as the default; the header names Opus as commissioned.
- **C2 (Low; the widened rule).** The S 147th HANDOVER line 13 and its ANSWER-based consequence line 14 still carry the withdrawn widened rule (client human seen anywhere, including as a history actor, bars a close). Stated in the brief under HARD LIMITS in the rule in force. No effect on KS-937: no client human appears in its ticket text or in S 147th's PEOPLE list.
- **C3 (Low; line numbers).** The ticket's F-F says `find . -name Dockerfile` at `:85`; at develop it is line 90 [read]. S 147th's build list says 90, matching. S 147th's HANDOVER and evidence count the guard at 763 lines and the suite at 1557; `wc -l` gives 762 and 1556. The blobs are identical (bf0af0ca1e93 and 0e523c0c24ba, `git hash-object` on the checked-out files against S 147th's devline_plan.out lines 69-70), so the counts differ by a final unterminated line or the counting method; unexplained, harmless.
- **C4 (Medium; no full clone).** The commission says to read at 013afdf5ed42 in a FULL clone if one exists. None does: the loop over every worktree found only `s-d94-base` holding that commit, `promisor` true. The brief carries the files-only reading and tells the seat to make its own full clone. The two `s-k98-*` partial clones hold other tips.
- **C5 (Low; C 55th's record is not a new-branch model).** C 55th was a text round on an existing PR (2300, existing branch, its kit `launch_driver_c55_existing`). A new-branch push needs C 53rd's kit (`launch_driver_c53_newbranch.py`, `newbranch/pushlock_c53_newbranch_v3.sh`); C 55th's HANDOVER also says the kit's gatetest never runs the hook. Both are in the brief. `C55/tools/existing/` has `develop_gate.sh` and `overlap_gate.sh` but no `newbranch` folder.
- **C6 (Low; the C 54th model).** The commission calls the C 54th brief's "plan-mail gate" and "QA gate after" structure; both are carried. The C 54th brief's U-slot machinery (a ruled card) does not apply: there is no card for this build, so the AUTHORITY section quotes the two register rows only and says so.
- **C7 (Note, sizes).** The brief is 39.9 KB, at the commission's ceiling because the two register rows quoted whole are 3.3 KB.
- **C8 (Note, confirmed).** Held as commissioned: the S 147th list has 16 rows classed C 1 (KS-1035), D 15; the ordinal counts (`^## .*- seat c 56th` 0, control 55th 1; no `seatC-56th` folder, no `s-c56` tree); the register rows at lines 19 and 30 (both ending END OF SUNDAY 2026-12-06, 0 at-signs); the opus id claude-opus-5-5 in models_latest.json.

## WHAT I COULD NOT ESTABLISH
- Develop's live tip; KS-937's live board state; open PRs touching the two files (S 147th found none naming KS-937 by title, branch or body; file overlap is the seat's `overlap_gate`).
- The suite's baseline totals line (not run). Whether leg 16 or the hook applies to a change of two shell files. Whether `scripts/docs-fragments.mjs` wants a fragment for a scripts change (PRs 876 and 1444 are recorded as `repo scripts` only).
- Whether anything on develop outside `Blockchain/Dev` is a `Dockerfile.*` or `Containerfile*` (the drafter's `find` over the whole D94 tree found none).
- Whether a mutant dropping `-not -path '*/node_modules/*'` is killed by any cell; the brief names it as a possible survivor.
- Whether the donor installs (`s-c52-fix`) still exist; the brief tells the seat to say what it finds.
- Kintsugi round k47's exact file list: not needed for this pick; KS-937 edits neither auth nor originate.

## MY LEAN ON EACH STAMP QUESTION
1. **Model:** Sonnet 5.5 build, Opus gate (the table). Opus only if Wednesday wants it recorded as a deliberate choice; the cost of the table's answer is a possible second round on a shell parser.
2. **QA tier:** 2. It is a guard script, no service, no deploy of its own. The only case for tier 1 is reading the guard as a security surface.
3. **U1 names:** default (`Dockerfile`, `Dockerfile.*`, `Containerfile`, `Containerfile.*`). `*.Dockerfile` is not named by the ticket; adding it is a design choice for Wednesday.
4. **U2 F-B:** keep out. It is a test-only cell with a mutant proof, and S 147th lists it as its own row.
5. **U3 cells in the existing suite:** yes; a new suite file needs registration where legs 12 and 14 look, and the drafter has not read that.
6. **U4 ticket line:** `Refs KS-937`; the integration may move the ticket, and F-B and F-D stay open, so never `Closes`.
7. **Slot L:** two config writes yes; the one read-only Linear read yes (it settles the "re-read the ticket WHOLE" duty); no database needed.
8. **Live seats:** Wednesday's to name; none read.
