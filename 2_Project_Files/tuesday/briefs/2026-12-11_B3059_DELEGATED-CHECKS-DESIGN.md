# B3059 DESIGN: delegated checks for the coordinator seats

Drafted by in-session drafter B3059 (Opus) for Tuesday s553. `date` at start of drafting: Fri 11 Dec 2026 17:06:59 AEDT.
Read whole for this design: the stamp-checklist lesson (16 items + the merge sibling), the rules card sections checks-that-can-fail, qa-gate-and-merge, enforcement-in-the-path, autonomy-grants-and-signature-classes (and coordinator-role-and-delegation beside them), the headers of stamp_brief.py, stamp_check.py, stamp_paths_check.py, pr_checks_wait.sh, main_checks_wait.sh, launch_when_cool.sh, status_watch.sh, DRAFTER_RULES.md, today's note lines 115-129 (15:43-16:49), NEXT-PICKUP lines 80-83, and kit B3050A's CENSUS/PLACES/Stamp sections.
Measured at drafting (by drafter, `tmux list-panes -a | wc -l` and `sysctl vm.loadavg`): 3 panes (the coordinator + two harness sleepers per kit B3050A's S3 pattern; build seats 0), load1 3.55.

## 0. The problem in one paragraph
Every kit passes through one serial step: Tuesday's stamp, a 16-item checklist run by hand, then launch. Every landing passes through another one: READY verification, the pre-merge reads, the merge, and the post-merge checks. Both steps sit in the coordinator's context window, and the window also has to carry rulings, Kam's messages, STOP answers and rotations. Today shows the cost. Kit B3050A (X466) was stamped at 15:41. The seat STOPPED at 15:48 (a census site SPT:207 that no E row named) and again at 15:58 (17 reds measured against 18 predicted, because the prediction counted theory rows). Both stops were stamp faults that a census run by program at the stamp would have caught (note 15:48: "Fault: ... which my stamp did not re-run (checklist item 6)"). At 17:02 no build seat was live and load1 stood at 2.70 of 24. The machine was idle while the coordinator worked through checklists. The fix: mechanical checks become scripts with receipts, checks that need judgement go to a CHECKER agent that works to written rules and leaves a receipt, and the coordinator keeps authority and audits adherence.

## 1. Inventory and classification
Classes: **M** = MECHANICAL (a script decides PASS/FAIL), **D** = DELEGABLE (a checker agent decides by written rules and leaves a receipt naming every instrument), **C** = COORDINATOR-ONLY (rulings, authority, signature classes, anything Kam-facing).
Several items split: the mechanical part goes to a script and the judgement goes to the checker or the coordinator. The table shows both parts.

### 1a. Per kit (the stamp)
| # | Check (source) | Class | Instrument / who | Why this class |
|---|---|---|---|---|
| K1 | Read whole, really whole (item 1) | D | Checker reads with the Read tool in pages; receipt records lines read = `wc -l`, and the kit's sha256 at start and at end | Reading needs an agent. The number of lines read is something a script can check. |
| K2a | Who decided: grep the ruling words; for each hit, `decision_queue.sh show <id>`; the card's client_project equals the lane's project (item 2) | M | `stamp_gate.sh` leg `who_decided` (grep + show + field compare) | Grep and field equality are mechanical |
| K2b | The card's option detail names the lane's scope; a decision Tuesday made is written as "the ticket's proposed default, approved by Tuesday" | D, always audited | Checker quotes the card's option text beside the kit sentence | Reading scope against text is judgement, but a checker can show its working |
| K2c | Whether a ruling actually covers the work, or whether new scope needs a card for Kam | **C** | Coordinator | Authority: deciding what Kam has or has not ruled is the coordinator's grant (protocol v1.3), and a card goes to Kam |
| K3 | Sentences about behaviour have their source lines printed beside them (item 3) | D | Checker: one `sed -n`/contents GET per sentence, pasted into the receipt | The checker decides whether the source says what the sentence says |
| K4 | Commands in the consuming tool's syntax (item 4); selectors match real names (DRAFTER_RULES 11-19) | M + D | `selector_check.py` runs each `-t`/`--filter` literal against the class lines and names at BASE and refuses a 0 match; the checker judges any literal the script cannot parse | Matching a regex against names is mechanical. A new kind of tool needs a reader |
| K5 | Predicted numbers measured or removed (item 5) | M | `stamp_check.py` (exists: sidecar per claim) + receipt re-runs 5 sidecar lines chosen at random by `stamp_gate.sh` | It already exists. The spot-measure is what was missing |
| K6a | Census by program at BASE; every hit named by an E row or marked not-a-pin (item 6; today's X466 15:48 STOP) | M | NEW `kit_census.py` | Grep plus a set difference. Today's first STOP is its red-proof |
| K6b | Expected outputs quoted from a real run; step inputs table | M + D | `stamp_check.py` (claims) + checker verifies the inputs table against step order | Order is checkable once the table exists. The table's truth is read |
| K6c | Predicted red set measured (today's X466 15:58 STOP: 18 predicted, 17 real) | D (heavy) | Checker seat in a cockpit pane, heavy slot: applies the kit's test-side rows to a scratch clone at BASE, runs red-first, and records the measured red set in the receipt. If no heavy slot is free, the Stamp marks the set PREDICTED and any difference is a STOP q (today's S4 wording) | It needs a build, so it can't be a script over text. It is still an instrument run, not a ruling |
| K7 | Clocks printed, never typed (item 7) | M | `stamp_brief.py` (exists: refuses `HH:Mx` and Tuesday's own reading clocks) + `stamp_gate.sh` greps the whole kit for `CLOCK_X` | It already exists for slots. The leg extends it to the body |
| K8 | After the stamp: `wc -c` never 0, `tail -n 1` matches Step 0, temp file + `os.replace` (item 8) | M | `stamp_gate.sh --post` | Pure measurement |
| K9 | Lane still live? grep pickup and today's note for the lane id and keys, read DROPPED/HELD lines (item 9) | M + C | `stamp_gate.sh` leg `lane_live` lists every hit line. **The coordinator reads the hit list** | Listing is mechanical. Whether a HELD line still binds depends on rulings, and that is the coordinator's call |
| K10 | Queue, don't fire (item 10) | M | `launch_when_cool.sh` (exists: one waiter, load inside) | Already enforced in the path |
| K11 | What lies outside the frame: three things the subject is handed that are not the tested shape (item 11) | D, always audited | Checker writes the three-line block. It names gaps and never invents behaviour | Analysis a checker can do to a written rule. It is always audited because missing this is how security misses happen |
| K12 | STOP-severity checks never run are run once on the prototype or marked "never run" (item 12) | M + D | `stamp_gate.sh` lists the STOP-severity checks the drafter report marks NOT RUN; checker runs each one (PASS + control FIRED) or writes the never-run mark into the slots draft | List mechanical, run delegable |
| K13 | Frozen rules against EACH OTHER: banned shapes grepped across D-lines and landed FORM files; frozen tool rules (mutant cells, MATCH) run against the D-lines (item 13) | M + D | NEW `frozen_conflicts.py` (grep the ban list against D-lines, cited FORM files, and the mutant list against the frozen suite) + checker writes any exemption **as a proposal** | The conflict list is mechanical. Writing an exemption changes the kit's meaning, so the checker proposes it and the coordinator accepts it (see K17) |
| K14 | Each REFUSE condition read as the seat will act on it against the correct stamped copy (item 14) | D | Checker evaluates every REFUSE bullet on the stamped copy and the measured tree, then records a table: bullet, fires? (Y/N), why | Reading a rule as an actor is judgement with a checkable output |
| K15a | The other live lane's paths by program through this kit's STOP list, with a planted control (item 15) | M | NEW `partition_check.py` (liveness = STATUS tail not final, or an open pane, per DRAFTER_RULES s550) | Set intersection. The liveness rule is already written |
| K15b | Security surface: "who else can call this with a value they choose?" | D (analysis) + **C** (ruling), always audited | Checker answers for every new input. Any input a caller can choose that the kit doesn't fence is a Question with a default for the coordinator | Accepting a security risk is a ruling. The analysis can be delegated |
| K16a | Main moved past the drafting base: compare GET, list landed PRs and lane names since, grep frozen texts for state words (item 16) | M | NEW `state_words.py` (compare + merged PR list + grep for `not landed|in build|in flight|open|owed` + every landed PR number and lane name) | Listing hits is mechanical |
| K16b | Each hit corrected in the Stamp or held by name | D | Checker writes the correction line into the slots draft | A wording correction, not a behaviour change (item 11's bar) |
| K17 | Q-answers (the drafter's questions with defaults), exemptions, S4 rulings | **C** | Coordinator | Rulings are the coordinator's authority. A checker that answers its own kit's questions is marking its own work |
| K18 | BASE blob equality: every blob prefix in REFUSE AT ONCE equals a contents GET at BASE | M | NEW `base_blobs_check.py` | Equality of hex prefixes |
| K19 | Paths and `path:line` pointers resolve at the pinned ref | M | `stamp_paths_check.py` (exists) | Already a script; the `--show` output is read by the checker (D) |
| K20 | Read-list size within the cap | M | `stamp_check.py` STAMP mode with `STAMP_CHECK_REPO` (exists, B2946) | It already exists |
| K21 | Tools sha (S6), model row (S5), panes and slot (S3), matching refs 0 with a control (S3) | M | `stamp_gate.sh` legs `tools_sha`, `model_row`, `refs_zero` (each prints its control) | Pure reads |
| K22 | The STAMP attestation itself: running `stamp_brief.py` | **C** (one command) | Coordinator, after reading the receipt | The stamp says "by Tuesday". The coordinator signs it, and it costs one command once the receipt exists |
| K23 | The launch | M (+ C for order) | `launch_when_cool.sh` (exists). The coordinator picks queue order and heavy-slot priority | Order between lanes is a prioritisation ruling. The launch itself is mechanical |

### 1b. Per landing
| # | Check | Class | Instrument / who | Why |
|---|---|---|---|---|
| L1 | READY verification at GitHub: branch sha = READY line's sha; ahead N behind 0 of main; files changed ⊆ owned list (+ ANSWER additions by name); commit identity equals the repo's configured email | M | NEW `ready_verify.sh` | All GETs and equality. Today's 16:45 check was done by hand |
| L2 | STATUS numbers against kit predictions (totals, mutants, hosted PASS at the head) | M + D | `ready_verify.sh` prints both sides; checker re-reads the hosted run (today's 16:45 note: "hosted run not re-read by Tuesday") | The comparison is mechanical. The hosted re-read is an instrument run |
| L3 | G1 gate (two readers) | D (exists) | Gate commission (B3054 shape) | Already delegated today |
| L4 | Gate verdict at the CURRENT head | M | `landing_gate.sh` leg `verdict_head` (VERDICT file's sha = PR head) | Equality |
| L5 | Pre-merge: check TABLE names every expected job (`--min-checks N`), MIXED/suites refused, CodeQL exactly success | M | `pr_checks_wait.sh` (exists) | Already a script |
| L6 | Pre-merge: alerts on `refs/pull/N/head` open 0, with control main all-states > 0 | M | `landing_gate.sh` leg `alerts` | GET + count + control |
| L7 | Pre-merge: mergeable CLEAN; main re-read equals the main the gate read | M | `landing_gate.sh` legs `mergeable`, `main_reread` | Equality |
| L8 | THE MERGE (head-pinned squash), one at a time | **C** | Coordinator | Merge authority is the coordinator's grant (2026-10-16 rule 2). The brief keeps it there |
| L9 | Post-merge: main checks + hosted on main's push run | M | `main_checks_wait.sh` + hosted3 wrapped by NEW `post_merge_receipt.sh` | Already scripts; the wrapper writes the receipt |
| L10 | Landing line to Kam (board, COUNT_SOURCE), "ready for card reader / registered app testing" trigger | **C** | Coordinator | Anything Kam-facing stays with the coordinator |
| L11 | Pane close after READY, listener census | M + D | `pane_close.sh` (exists); checker identifies any listener that disappeared by cwd (today's 16:45 note: "not verified by cwd") | The close is the tool's job. Identifying the listener is an instrument read |
| L12 | STOP answers (ANSWER-n files) | D (draft) + **C** (sign) | Checker verifies the STOP at source and drafts ANSWER with options + default; coordinator rules and taps | Today four STOP answers each needed a source read (SPT:200-208, TeamsPlacesTests.cs:25-42, SP04:67, shell-sidebar). The read can be delegated, the ruling can't |
| L13 | Deploys to demo/staging per grant, prod/money/external comms/irreversible | **C** | Coordinator / Kam | Signature classes |

### 1c. COORDINATOR-ONLY, justified once
- **Rulings and scope (K2c, K9 reading, K17, L12 sign):** they carry Kam's delegated authority under the signed delegation. A checker that rules would be authority the coordinator originates, which is Kam's class.
- **The stamp attestation (K22) and the merge (L8):** both are signatures. The commission keeps them with the coordinator. Each costs one command once its receipt is read.
- **Security acceptance (K15b ruling):** accepting a risk on a security surface is a ruling, and the 2026-12-06 B2702A miss (M-1 open through two drafter rounds and a stamp) shows that reading alone fails here. The checker analyses, the coordinator decides, and the gate re-reads.
- **Queue order (K23):** prioritising lanes against Kam's live asks is coordination.
- **Kam-facing (L10, L13):** signature classes and external words.

## 2. The design: the CHECKER role

### 2a. What a checker is
A CHECKER seat checks one kit, or one landing, against written rules and produces one receipt. It writes nothing else. A checker never edits the kit, rules on a Question, stamps, launches, merges, posts to the board, mails, or taps a pane. Two kinds:
- **Kit checker (KC):** an in-session Agent (Opus, read-only plus the scripts) for K1-K21 minus K6c. Most of its work is reading, so in-session matches the rule "in-session subagents only for short read/draft passes". It typically finishes in under 20 minutes.
- **Measure checker (MC):** a cockpit pane seat (`brief_seat.sh`, BRIEF_SEAT_LEVEL per model routing) for K6c and any red-first or compile measurement. It holds a heavy slot and writes only a scratch clone under `<project>/.tools/<bNNN>-check/` and its receipt. It never pushes.
- Landing checks L1, L2, L4-L7, L9, L11 run as KC (scripts + reads). L3 stays as today's G1 gate.

### 2b. Inputs to a checker (the commission names each path)
1. The kit (absolute path) and its drafter report.
2. BASE sha40 (main at commission time, printed by `gh api -X GET`) and the drafting base the kit names.
3. The project's `GH_CONFIG_DIR` path (GET only) and the project directory (read only).
4. The live lanes list at commission time (from `partition_check.py --list-live`, printed into the commission).
5. The CHECKER RULES file (`tuesday/CHECKER_RULES.md`, to build) and the stamp-checklist lesson.
6. The receipt path to write, and the slots-draft path to write.

### 2c. Receipt format (`<kit stem>.CHECK-RECEIPT.md`, beside the kit)
```
# CHECK RECEIPT <B-number> for <kit file name>
CHECKER: <id> | MODEL: <model id> | KIND: KC|MC
KIT-SHA256-START: <64 hex>  (shasum -a 256, printed)
KIT-SHA256-END:   <64 hex>  (must equal START, or the receipt is void)
KIT-LINES-READ: <n> of <wc -l n>  (Read tool pages: 1-200, 201-<n>)
BASE: <sha40> (gh api -X GET repos/<r>/commits/main, printed at <date output>)
DRAFTING-BASE: <sha40>; compare ahead <a> behind <b>; files <list or count>
TOOLS: <tool path> sha256 <16 hex> (one line per script used; must equal the tracked tool's sha)
STARTED: <date output>  ENDED: <date output>

| Item | Class | Instrument (exact command, absolute paths) | rc | Printed (verbatim, the deciding lines) | Control (what fired) | Verdict |
|---|---|---|---|---|---|---|
| K6a | M | python3 -I .../kit_census.py <kit> --repo <clone@BASE> | 0 | "census: 41 hits, 41 named, 0 unnamed" | planted unnamed pin -> FAIL fired | PASS |
| K14 | D | (reading) REFUSE bullet 3 on stamped copy vs tree | - | "bullet 3: fires? N — blob table equal" | - | PASS |
...
NOT-RUN: <item>: <why> (the third state; never folded into PASS)
PROPOSALS FOR THE COORDINATOR (never applied by the checker):
- P1 <exemption / correction / Q-default>: <text>, source <file:line printed>
SLOTS-DRAFT: <path to slots.draft.json> (values attributed "checker <id> measured"; no "Tuesday" attestation; @NOW@ only where stamp_brief fills it)
CHECK <B>: PASS | FAIL <items> | STOPPED <reason>
```
Rules on the receipt: every row names its instrument, and a row with no instrument counts as NOT-RUN. Every zero or empty result carries a control that fired. The printed text is copied, never paraphrased. The last line is one of the three CHECK forms, and `receipt_verify.py` refuses any other.

### 2d. Checker STOP conditions (write `CHECK <B>: STOPPED <reason>` and end)
1. Any M instrument returns rc other than 0/1 (did not run), or prints UNREADABLE. This is the third state, never PASS.
2. The kit's sha256 changes during the check.
3. A tool's sha256 differs from the tracked tool's (someone's copy, not the instrument).
4. A finding needs a ruling: scope not named by the card, a security input a caller can choose, a Q with no default, a signature-class element (prod, money, external comms, irreversible, deploy).
5. The check would need a write outside the receipt, the slots draft, or (MC only) its scratch clone.
6. BASE moves during the check (re-read main at the end; if it differs, STOPPED "BASE moved", because the receipt is pinned to one BASE).
7. Own context at or above 70% (the receipt is written up to the last completed row, ending `STOPPED context`).

### 2e. How it runs in parallel
```
drafter DONE ──> KC commissioned at once (one per kit; no shared writes; N kits = N checkers)
                 └─ K6c needed & heavy slot free ──> MC pane (queued by launch_when_cool like any seat)
KC receipt PASS ──> coordinator: receipt_verify.py (mechanical) + audit (sampled, 2f) + Q-rulings (K17)
                 ──> stamp_brief.py (K22) ──> launch_when_cool.sh (K23) ──> status_watch.sh
seat READY ──> landing KC (L1, L2, L4-L7) in parallel with G1 gate readers (L3)
both PASS/GO ──> coordinator merge (L8) ──> post_merge_receipt.sh (L9) ──> landing line (L10)
seat STOPPED ──> STOP checker drafts ANSWER at source (L12) ──> coordinator rules, taps
```
The coordinator's serial work per kit drops from the 16 items to: receipt_verify, read the receipt's D rows and PROPOSALS, the audit when sampled, rule the Qs, run one stamp command, and queue. Several checkers run at once, limited only by load (launch_when_cool's LOAD_MAX) and, for MC only, the heavy slots. A drafter for wave N+1 runs while the checkers for wave N and the builders for wave N-1 run. This is the "drafting a full wave ahead" rule from DELTA 2586.

### 2f. What the coordinator still does: ADHERENCE AUDIT
- **Every receipt:** `receipt_verify.py <receipt> <kit>`, which is mechanical. It checks that the kit sha matches START = END = the current kit, that every K-item has a row or a NOT-RUN line, that every tool sha equals the tracked tool, that every zero has a control, that clocks are in `date` format, and that the last line is legal. It also reads the PROPOSALS and the NOT-RUN list. This costs minutes, not the checklist.
- **Sample rate:** **100% for the pilot** (the first 4 kits and the first 2 landings, per the earned-autonomy rule: new mechanisms run supervised first). After that, **1 in 3** receipts, picked by program (first hex of the kit's sha256 mod 3 = 0) so neither the checker nor the coordinator chooses. An audit re-runs 2 M rows chosen at random and compares the printed text, then reads 1 D row against source.
- **Always audited, whatever the sample:** (a) a security surface (filter, deny-list, scanner, parser, auth, session, anything that accepts a caller-chosen value); (b) every landing, meaning anything merged to main (L1, L4-L7 receipts are read whole before the merge); (c) a kit that changes an answer the code gives (item 6's class); (d) any receipt with a NOT-RUN line or a PROPOSAL; (e) a checker's first 2 receipts; (f) the next kit of any lane whose seat STOPPED on a stamp fault.
- **A failed audit** means a row is false, an instrument wasn't run as written, or a D row's reading doesn't hold at source:
  1. The kit is held. If it has already launched, the coordinator writes an ANSWER that halts the seat at its next step boundary.
  2. A ledger row, with the fault assigned to the checker lane, never to the seat that found it (rule: an agent that refuses or catches something is the system working).
  3. **Cost to the checker's lane:** its next 3 receipts are 100% audited. A second failed audit in the same item class within 7 days sends that class back to COORDINATOR-ONLY until a fix lands. The fix is a script leg, or a CHECKER_RULES line with a red-proof. Three clean receipts after the fix earn the class back.
  4. A failed audit whose cause is a script defect (a false PASS) is a w≥2 regression in the checks-that-can-fail family: fix the script with an arm first, and re-run every receipt that used that script version since its last arm.
- **The coordinator never silently re-does a checker's work.** If the coordinator ends up doing a check by hand, that is a NOT-RUN or a failed audit, and it gets recorded.

## 3. What to BUILD (one cockpit build seat on Tuesday's own tooling; all files under `2_Project_Files/tuesday/`)
Every script: `python3 -I` or `bash`, macOS bash 3.2, read-only on project repos (GET or read verbs), prints one `RESULT <name>: PASS|FAIL|NOT-RUN` line and a table, rc 0 PASS / 1 FAIL / 2 usage / 3 could-not-run. An arms file in `tuesday/tests/` proves each script's fire path and quiet path, and every arm is run before first use (exercise-before-arming).

| Script | Inputs | Output | Red-proof (arm that must FIRE) / quiet arm |
|---|---|---|---|
| `tools/kit_census.py` | kit; checkout or tarball at BASE; the kit's census patterns. A machine-readable `CENSUS-PATTERNS:` block, added to DRAFTER_RULES so drafters emit it | every hit `file:line`, named-by (E row / NOT-A-PIN line) or UNNAMED; rc 1 on any UNNAMED | **Fire:** kit B3050A's pre-stamp copy (`...oxpd-up-launcher-tile-on.md.pre-s551-stamp`) at 894acec6 must FAIL naming `SPT:207` (today's 15:48 STOP). **Quiet:** the same kit with SPT:207 named → PASS. **Empty:** a pattern with 0 hits → NOT-RUN, never PASS |
| `tools/base_blobs_check.py` | kit (REFUSE AT ONCE blob table); repo; BASE; gh config | each alias: expected prefix, GET blob, EQUAL/DIFFER; files changed drafting-base...BASE ∩ owned | **Fire:** one prefix altered by one hex → FAIL. **Quiet:** B3050A at 894acec6 → 15 EQUAL |
| `tools/partition_check.py` | kit owned list + STOP list; `.tools/*/gate/owned_*.txt`; STATUS tails; `tmux list-panes -a` | live lanes, overlaps; `--list-live` for commissions | **Fire:** a planted LIVE lane owning one of this kit's paths → FAIL. **Quiet:** the finished X412 lane's list (R458's 12-11 false STOP, DRAFTER_RULES s550) → not counted |
| `tools/state_words.py` | kit; repo; drafting base; BASE | hits: state word or landed PR/lane name, line, the landed fact | **Fire:** kit B2714A's H-NOTDONE text against main after PR 214 → hit. **Quiet:** a kit with no state words, main not moved → 0 hits with a control token found |
| `tools/frozen_conflicts.py` | kit (REQUIRED ban rules, D-lines, cited FORM files, mutant/MATCH lists) | conflicts: rule × line | **Fire:** kit B2702A's `public override string ToString()` vs its public-line ban (X299 STOP 09:47) → FAIL. **Quiet:** after the exemption line → PASS |
| `tools/selector_check.py` | kit's `-t`/`--filter`/path selectors; BASE checkout | per selector: names matched, count; rc 1 on 0 | **Fire:** a grep-syntax `a\|b` handed to jest `-t` (B1687) → 0 → FAIL. **Quiet:** the JS-regex form matches ≥1 |
| `tools/stamp_gate.sh` | kit; repo; BASE; gh config; `--post` after stamp | runs stamp_check (STAMP mode), stamp_paths_check, the six above, who_decided, lane_live, tools_sha, refs_zero, clock grep; writes the M rows of the receipt | **Fire:** each child's fire arm propagates to FAIL; a child that can't run → NOT-RUN, never PASS. **--post fire:** a 0-byte kit / wrong last line → FAIL |
| `tools/ready_verify.sh` | repo; PR or branch; READY sha; owned list; ANSWER additions | head = READY sha, ahead/behind, files ⊆ owned, identity per commit | **Fire:** a branch one commit past READY → FAIL; a file outside owned → FAIL. **Quiet:** X466's 412bd94b against its 15 + SP04 → PASS |
| `tools/landing_gate.sh` | repo; PR; head sha; min-checks; VERDICT files | verdict-at-head, alerts open on PR ref 0 with main control > 0, mergeable CLEAN, main re-read; calls `pr_checks_wait.sh` | **Fire:** VERDICT for an older head → FAIL; the NexusAI #220 shape (1 of 7 checks) → not green; alerts control reading 0 → NOT-RUN |
| `tools/post_merge_receipt.sh` | repo; merge sha40; expected count; hosted3 args | wraps main_checks_wait + hosted3 into a receipt | **Fire:** expected count one higher than real → times out rc 3 → NOT-RUN, never PASS |
| `tools/receipt_verify.py` | receipt; kit; tools dir | structure, sha equalities, controls present, last line | **Fire:** a receipt with one row's tool sha changed; a zero with no control; KIT-SHA END ≠ current kit → FAIL |
| `CHECKER_RULES.md` + `briefs/_TEMPLATE_CHECKER_COMMISSION.md` | (below) | the brief template file | Dry run: one KC on an already-launched kit (B3050A) must reproduce today's two stamp faults as FAIL rows before the pilot |

Kept with the coordinator, not built: the merge, `stamp_brief.py`'s run, Q-rulings, the board and mail, and every signature class.

### 3a. Checker brief template (draft text for `briefs/_TEMPLATE_CHECKER_COMMISSION.md`)
```
# CHECK COMMISSION <B> (<seat> <session>, <date>): <KC|MC> for <kit path | PR n>. Write only your receipt and slots draft.
## Inputs
KIT <abs path> (sha256 at commission <64 hex>); DRAFTER REPORT <abs path>; BASE <sha40>; DRAFTING BASE <sha40>;
PROJECT <abs dir> (read only); GH_CONFIG_DIR <abs> (gh -X GET only); LIVE LANES (partition_check --list-live, printed): <...>
## Read whole first
CHECKER_RULES.md; 0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md; the kit (Read tool pages); the drafter report.
## Do
1. Print `date`, both shas, `wc -l` of the kit. 2. Run `stamp_gate.sh <args>` and paste its rows. 3. Do the D items K1, K2b, K3,
K6b, K11, K12, K13 (proposals only), K14, K15b (analysis only), K16b, each as a receipt row with its instrument. 4. Re-read BASE and the kit sha.
5. Write the receipt to <path> and the slots draft to <path>. The last line is `CHECK <B>: PASS|FAIL <items>|STOPPED <reason>`.
## Never
Edit the kit; answer a Q; stamp; launch; merge; push; post, mail or tap; type a clock; `cd`; open 4_Credentials/ or 3_Access_Keys/;
GET a hosted/demo/production host; write "Tuesday read/checked" anywhere.
## STOP conditions
(2d, 1-7, verbatim)
## Reply
Under 60 words: the CHECK line, counts of PASS/FAIL/NOT-RUN, the proposals count.
```

## 4. Rollout

### 4a. Pilot: Tuesday's OXPd lanes, this evening and this weekend
- **Phase 0 (tonight, before the scripts exist):** KCs work from CHECKER_RULES v0 and the existing tools (stamp_check STAMP mode, stamp_paths_check, pr_checks_wait, main_checks_wait), and run census, blob, partition and state-word checks by hand-written program, recorded as instruments. First use: the B3057 A-D kits (X468-X471) and the re-stamp of PH B3035A (X455) against 111a6156. Audit at **100%**. The coordinator still runs stamp_brief and the launch. In parallel, one cockpit build seat builds section 3, scripts first in this order: kit_census, base_blobs_check, partition_check, stamp_gate, receipt_verify, then the landing scripts.
- **Phase 1 (weekend):** scripts armed (fire and quiet arms run, receipts saved). KCs switch to `stamp_gate.sh`. Sampling stays at 100% until 4 kits and 2 landings have passed audit, then drops to 1 in 3 plus the always-audited classes.
- **Phase 2 (Monday):** read the measures, write the lesson and its rules-index row, then do the hand-off.

### 4b. Measures of success (each measured by program, baseline taken at pilot start)
| Measure | Instrument | Target |
|---|---|---|
| Build seats live | `tmux list-panes -a` filtered to the build-seat names, sampled at every checkpoint and written into each DELTA | OXPd: 4 live while kits exist (DELTA 2586 rule); today 17:02: 0 |
| Kit-to-launch time | drafter report's DONE clock → `launch_when_cool` launch clock, from the daily note's receipts | Baseline: compute from this week's notes before the pilot (not estimated here). Target: under 30 minutes per kit, with kits stamped in parallel |
| Stamp-fault STOPs per kit | seat STOPs whose ANSWER names a stamp or checklist fault | Today X466: 2 in one kit. Target 0 |
| Audit failure rate | failed audits / audited receipts | Pilot under 10%. Any false PASS from a script: fix before the next use |
| Coordinator minutes per kit | stamp action clocks in the daily note | Falling, without a rise in stamp-fault STOPs |
Stop the pilot (back to hand stamps) if, within the pilot, two failed audits come from the same checker class or one false PASS reaches a launched seat. Either one goes to Kam in one line.

### 4c. Hand-off note for the Wednesday and Friday seats (coordination only; client-neutral)
```
Subject: [Tuesday -> Wednesday|Friday] adopt delegated checks (process only)

What: a coordinator's serial pre-launch checklist and landing checks were the bottleneck between drafters and build seats.
We split every check into three classes: MECHANICAL (a script decides, prints PASS/FAIL/NOT-RUN), DELEGABLE (a checker
agent decides by written rules and leaves a receipt naming each instrument), and COORDINATOR-ONLY (rulings, scope, the
stamp signature, the merge, every signature class, anything owner-facing).

The checker: one per kit or per landing, run in parallel; writes only a receipt (kit sha at start and end, BASE,
each check as: instrument, rc, printed lines verbatim, control that fired, verdict; NOT-RUN is a third state, never
PASS; proposals for the coordinator, never applied) and a slots draft. It never edits the kit, rules, stamps,
launches, merges, posts or mails. It stops on: an instrument that did not run, the kit or base moving, a tool copy whose
sha differs, anything needing a ruling, any write outside its files, context 70%.

The coordinator: verifies every receipt by program, audits 100% during a pilot, then 1 in 3 picked by program plus
always: security surfaces, anything merged to main, receipts with NOT-RUN or proposals, a checker's first two. A failed
audit holds the kit, costs the checker class 3 receipts at 100%; a second in 7 days returns the class to the
coordinator until a fix with a red-proof lands.

To adopt: classify your own pre-launch and landing checks into the three classes, script the mechanical ones with a
fire arm and a quiet arm each, write your checker rules file and commission template, and pilot on one project at
100% audit. Measure: build seats live, drafter-done-to-launch time, stamp-fault stops per kit, audit failure rate.
Our templates (rules and commission shape) are available as process text on request; no code, client names or findings
travel between seats.
```

## 6. ADDENDUM (Kam, live board 17:08:06): a MIDDLE TESTER and two QA roles between builder and coordinator
Kam, verbatim: "think of a way to i'insert a middle tester agent' give it QA skills, I am sure there are best practice guidelines. and create code best practice QA and Security QA. then you delegate, they action, you check and approve." The sections above cover what happens BEFORE a build (the kit checker). This section covers what happens AFTER a build. `date` at addendum start: Fri 11 Dec 2026 17:10:12 AEDT.

### 6a. Sources used (opened by drafter B3059 at 17:08-17:10 with WebFetch; what each page showed)
| Source | Opened? | What it gives the roles |
|---|---|---|
| ISTQB CTFL v4.0 page (istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) | Page OPENED: it names Black-Box, White-Box, Experience-Based and Collaboration-Based test techniques, and Risk Management under managing test activities. The syllabus PDF was fetched as binary only, and its saved copy sits under a folder this commission forbids, so I did **not** read it | The Middle Tester's technique families. The named techniques it uses (equivalence partitioning, boundary values, decision tables, state transition, error guessing, exploratory, checklist-based) are the standard CTFL set as I know it. **I did not read them in the syllabus text**, so they are UNMEASURED against the PDF |
| OWASP ASVS 5.0.0 (asvs.owasp.org: stable, 30 May 2025; chapter list from github.com/OWASP/ASVS 5.0/en) | OPENED | Security QA's checklist frame: V1 Encoding and Sanitization, V2 Validation and Business Logic, V3 Web Frontend Security, V4 API and Web Service, V5 File Handling, V6 Authentication, V7 Session Management, V8 Authorization, V9 Self-contained Tokens, V10 OAuth and OIDC, V11 Cryptography, V12 Secure Communication, V13 Configuration, V14 Data Protection, V15 Secure Coding and Architecture, V16 Security Logging and Error Handling, V17 WebRTC. Level definitions (L1-L3) were not on the pages opened: UNMEASURED |
| OWASP Top 10:2025 (top10.owasp.org/2025) | OPENED | Security QA's risk triage: A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions |
| OWASP Secure Code Review Cheat Sheet (cheatsheetseries.owasp.org) | OPENED | Security QA review areas: Input Validation; Authentication and Session Management; Authorization; Cryptography; Business Logic; Configuration and Deployment; Security Monitoring |
| Google Engineering Practices, "What to look for in a code review" (google.github.io/eng-practices) | OPENED | Code QA's checklist: Design, Functionality, Complexity, Tests, Naming, Comments, Style, Consistency, Documentation, Every Line, Context, Good Things |
| Stryker Mutator docs (stryker-mutator.io/docs) | OPENED | Mutation testing: mutants killed = failing test run, survived = passing; supports JS/TS, C#, Scala. The model for the red-proof and mutant legs (the repos already use hand mutants: kit B3050A's mTileOff, mSwitchIgnored) |
| NIST SP 800-218 SSDF (csrc.nist.gov) | Landing page OPENED (Feb 2022, secure-development practices). The practice groups (PO/PS/PW/RV) were not on that page: **NOT read** | Cited only as the frame for "secure development practice". No practice IDs are claimed |
| Exploratory test charters (Hendrickson, *Explore It!*, 2013; session-based test management, Bach) | **NOT opened** (book / no fetch) | The charter form used below ("Explore <target> with <resources> to discover <information>") is from memory, marked UNMEASURED |

### 6b. The three post-build roles (they replace today's G1 "two readers", they do not add to it)
Today's G1 gate already runs two Opus readers after READY (B3054, B3058). The rule "batch QA gates, never re-gate an unchanged diff" applies, so these roles become the G1 gate with named skills. They are not an extra layer.

| Role | Question it answers | Main methods (source) | Writes | Never |
|---|---|---|---|---|
| **MIDDLE TESTER (MT)**, the lane's QA lead | Does the build do what the kit and the ticket say, including at the edges? Does the test suite fail when the product is wrong? | Risk-based test selection (ISTQB risk management); black-box design: equivalence partitions, boundary values, decision tables, state transitions (e.g. the switch on and off); white-box: which branches the diff adds and whether a test reaches each one; experience-based: error guessing, plus one exploratory charter per risk; red-proof by mutation (revert or mutate the PRODUCT, a test must go red: Stryker's killed/survived model); a real browser for browser-facing work | `MT-RECEIPT` + the lane's `QA-SUMMARY` (folding in CQ and SQ) | edit the branch; push; rule; merge |
| **CODE QA (CQ)** | Is it good code for THIS repo? | Google eng-practices list, read against the repo's own conventions (the surrounding code wins where the guide is silent); "tests that can fail" (rules card checks-that-can-fail); early-return or gate changes enumerate caller cells (qa-gate rule, lesson 2026-09-20 early-return); PRIOR-WORK check present | `CQ-RECEIPT` | edit; style-only Blockers (nits are labelled Nit) |
| **SECURITY QA (SQ)** | Can someone who controls an input, an identity or a dependency make it do harm? | OWASP Top 10:2025 triage of the diff, then the matching ASVS 5.0 chapters as the checklist; the OWASP code-review cheat-sheet areas; for every new input, "who else can call this with a value they choose?" (stamp item 15); secrets scan of the diff and commit messages; supply-chain read of every added or changed dependency and lockfile line (A03); conservative rule for any recogniser of safe input (lesson 2026-11-17) | `SQ-RECEIPT` | edit; dismiss or downgrade a CodeQL alert; accept a risk (that is a ruling) |

**When each runs** (tier per qa-gate-tiers rule): MT and CQ run on every READY at tier full or code-only. SQ runs ALWAYS on a security surface (filter, deny-list, scanner, parser, auth, session, token, an input from the network or a device, a new dependency, CI/workflow files, secrets handling), and otherwise when Top 10 triage by CQ or MT flags a category. Hygiene tier: none of the three (unchanged).

### 6c. The flow ("you delegate, they action, you check and approve")
```
seat READY <sha> ──> coordinator: ready_verify.sh (M, L1) ──> ONE commission action launches MT + CQ (+ SQ) in parallel,
                     all pinned to the same head sha; each reads the kit, the diff at that sha, the ticket
MT, CQ, SQ act ──> each writes its receipt (findings: Blocker / Major / Minor / Nit, each with file:line printed by program,
                   the instrument run, and the planted or mutant proof where one is claimed)
MT folds CQ + SQ into QA-SUMMARY: GO | NO GO <n of 2 on class X> | STOPPED, the head sha, every Blocker listed
coordinator CHECKS: receipt_verify.py on all three (M) + audit (2f rules; always audited: SQ receipts, anything to main)
coordinator APPROVES: NO GO ──> commissions the fix round to the builder (findings file, never relayed by hand)
                      GO     ──> landing_gate.sh (L4-L7) ──> MERGE by coordinator (L8) ──> post_merge_receipt.sh (L9)
```
Unchanged: the merge, every signature class, deploys, anything Kam-facing, the two-NO-GO cap (round 3 needs Kam), and CodeQL never bypassed with no alert dismissed. **A QA receipt pinned to an older head is void** (L4).

### 6d. Templates (separate files beside this design)
- `2026-12-11_B3059_TEMPLATE-CHECKER.md` (the pre-build kit checker of section 2)
- `2026-12-11_B3059_TEMPLATE-MIDDLE-TESTER.md`
- `2026-12-11_B3059_TEMPLATE-CODE-QA.md`
- `2026-12-11_B3059_TEMPLATE-SECURITY-QA.md`
The build seat copies them to `tuesday/briefs/_TEMPLATE_<ROLE>.md` and writes `tuesday/QA_RULES.md` (shared receipt grammar, severities, STOP list) beside `CHECKER_RULES.md`.

### 6e. How each role is TESTED before rollout: the planted-defect trial
1. **Subject:** a scratch copy (never a project repo, never a branch on origin) of a lane that has already landed, at its READY sha. First choice: OXPd X466 at `412bd94b` (a print path, small diff, known mutants). A second copy of the same sha stays CLEAN as the false-positive control.
2. **Seeder:** a separate in-session agent that only writes inside the scratch copy. Before any role runs it writes the ANSWER KEY (seed id, file:line, defect class, expected severity, the role that must catch it) to a file whose sha256 is printed into the coordinator's note. **The roles never see the key.**
3. **Seeds per role** (at least 6 each, at least 2 marked CRITICAL):
   - MT: a boundary off by one; an off-switch that is ignored (the mSwitchIgnored shape); a test that calls a helper copy, not the product; a filter that matches 0 tests and returns rc 0; a missing state transition; a theory whose red count differs from its row count (today's TP01 shape).
   - CQ: a swallowed exception; duplicated logic beside an existing helper (prior work ignored); an early return that disarms a negative test; an assertion that cannot fail; a naming break against the repo convention; a stale comment that contradicts the code.
   - SQ: a route without an authorization check (A01); a caller-chosen id that ends another user's session (the B2702A M-1 shape); an unvalidated value reaching a path or command (A05); a canary secret-shaped literal (a fake, never a real key); an added dependency without a pinned version or lockfile line (A03); a token written to a log (A09); an error page that returns a stack trace (A10).
4. **Pass bar per role:** every CRITICAL seed caught as Blocker; at least 80% of all seeds caught; on the CLEAN copy, no Blocker (a Blocker there is a false positive and fails the trial); every catch carries its file:line and instrument; every receipt passes `receipt_verify.py`.
5. **The coordinator scores against the sealed key**, by program (a seed id matched by file:line within ±3 lines and class), and writes the score into the daily note. A role that fails gets its template fixed, then the trial is re-run on fresh seeds (a new seeder run, a new key). A template change after rollout also triggers a re-trial before that template's next use.
6. The kit CHECKER gets the same kind of trial: the B3050A pre-stamp copy must produce the two stamp faults (SPT:207 unnamed, 18 vs 17 reds) as FAIL rows (section 3, last row).

### 6f. Rollout changes
- **Phase 0 tonight** (adds to 4a): seed trial for MT, CQ, SQ and the checker on the X466 scratch copies, running in parallel with the B3057 drafters. The roles go live only on a passed trial. Until then, G1 stays two readers as today.
- **Phase 1 weekend:** the first X467/X468+ READYs go through MT + CQ (+ SQ where triggered) at 100% audit.
- **Measures added:** QA escapes (a defect found after GO: by hosted CI, main checks, a later lane, or Kam), with a target of 0; seeded-trial catch rate per role; G1 time from READY to QA-SUMMARY.
- **Hand-off addition** (one paragraph, client-neutral, appended to 4c): "After a build, three roles act in parallel on the same head sha: a Middle Tester (risk-based and black/white-box test design, red-proof by mutation, one exploratory charter per risk), Code QA (a published code-review checklist read against the repo's own conventions), and Security QA (OWASP Top 10:2025 triage, then the matching ASVS 5.0 chapters). Each leaves a receipt, and the Middle Tester folds them into one GO / NO GO. The coordinator verifies, audits and merges. Each role passes a planted-defect trial (sealed answer key, clean control copy) before first use. Templates are available as process text on request."

## 7. ADDENDUM 2 (Kam, live board 17:11:36): security controls, self-updating roles, a central agent pool
`date` at start: Fri 11 Dec 2026 17:13:27 AEDT.

### 7a. Sources for Security QA (opened 17:11-17:13 by drafter B3059 with WebFetch)
| Source | Opened? | What was read |
|---|---|---|
| NIST SP 800-218 SSDF v1.1 (csrc.nist.gov/pubs/sp/800/218/final) | Landing page OPENED (Feb 2022, core secure-development practices). The practice IDs were **not** on that page, and the PDF was not opened | The groups PO/PS/PW/RV and the IDs PW.4, PW.5, PW.7, PW.8, PS.1, RV.1 used below are **from memory: UNMEASURED** until the pool steward reads the PDF |
| NIST SP 800-53 Rev 5 (csrc.nist.gov/pubs/sp/800/53/r5/upd1/final) | OPENED: Rev 5 Update 1 (Dec 2020); a **minor release 5.2.0 (note dated 27 Aug 2025)** adds SA-15(13), SA-24, SI-02(07) and revises SI-07(12); the SA and SI families are listed | The control IDs below other than those four (SA-8, SA-11, SI-10, SI-11, AC-6, IA-2, AU-3) are **from memory: UNMEASURED** |
| ASD Essential Eight (cyber.gov.au, two URLs) | **NOT opened**: both timed out at 30 s | The eight strategies and maturity levels below are **from memory: UNMEASURED** |
| ISO/IEC 27002:2022 (iso.org/standard/75652.html) | **NOT opened**: HTTP 403. The standard is paywalled | Control numbers 8.25-8.29, 8.31-8.33 and 8.4 are **from memory: UNMEASURED** (the pool needs a licensed copy to confirm them, which is a purchase and therefore Kam's call) |
| GDPR Art. 25 and Art. 32 (gdpr-info.eu) | OPENED | Art. 25: by design, safeguards "such as pseudonymisation", data minimisation; by default, only data "necessary for each specific purpose" (amount, use, retention, access). Art. 32: pseudonymisation and encryption; ongoing confidentiality, integrity, availability and resilience; timely restore; regular testing of the measures |
| OWASP Top 10:2025, ASVS 5.0.0, Secure Code Review cheat sheet | OPENED (section 6a) | The working checklist |

### 7b. Selection: which controls matter for code review, and why
Rule of selection: a control goes into Security QA only if it can be checked **in a diff, its tests, its dependencies or its configuration**. Organisational and host controls (backups operations, OS patching, Office macros) belong to infrastructure owners and are out of scope for a code-review role. The role names them as out of frame (stamp item 11) instead of pretending to check them.
| Control (source; UNMEASURED marks per 7a) | Concrete check in our reviews | Where in the SQ template |
|---|---|---|
| SSDF PW.7 review/analyse human-readable code; PW.8 test executable code | SQ + CQ receipts exist at the head; MT's mutation red-proof; CodeQL alerts 0 with control | Method 8, MT step 4 |
| SSDF PW.4 reuse well-secured components; SP 800-53 5.2.0 SA-24 (new, opened) / SA-15(13) (opened; content not read) | Each added dependency: pinned version, lockfile line, source, maintained, no known critical advisory (the ecosystem's audit tool output, online where CI does it) | Method 6 |
| SSDF PS.1 protect code; GDPR Art. 32 confidentiality | No secrets in diff, messages or files; secret scan with a canary; key folders never opened | Method 5 |
| SP 800-53 SI-10 input validation; OWASP A05; ASVS V1/V2 | The input-trust table: every new input, who can supply it, the validation point, the sink | Method 3 |
| SP 800-53 AC-6 least privilege; Essential Eight "restrict administrative privileges"; ASVS V8; OWASP A01 | Every new route or action names its role; a test refuses it without that role; caller-supplied ids checked for ownership; service identities scoped to what the change needs | Method 4 |
| Essential Eight "multi-factor authentication"; SP 800-53 IA-2; ASVS V6/V7 | Any new sign-in or session path does not bypass existing MFA/session policy; session ends and tokens expire as designed | Method 4 |
| Essential Eight "patch applications" | No dependency pinned to a version with a known fix available (audit output read); outdated major versions noted as Minor | Method 6 |
| Essential Eight "application control" / "user application hardening" | No new path that executes downloaded or user-supplied code; web output sets the repo's existing security headers/CSP (not weakened) | Methods 3, 6 |
| SP 800-53 SI-11 error handling; OWASP A10; ASVS V16 | Failure paths fail closed; no stack traces or internals returned to callers | Method 7 |
| SP 800-53 AU-3 audit content; OWASP A09; GDPR Art. 32 | Security events logged (sign-in, refusal, admin action) **without** tokens or personal data | Method 7 |
| ISO/IEC 27002 8.28 secure coding; 8.29 security testing in development and acceptance | Covered by the rows above. The receipt names the ISO control beside the check for audit traceability | Receipt column |
| ISO/IEC 27002 8.31 separation of dev, test and production; 8.33 test information | Test fixtures hold no real personal data or production secrets; no code path points tests at production hosts | Method 9 (new) |
| GDPR Art. 25 by design and by default | Personal-data table: every new field that holds personal data, why it is needed, the default (off or minimal), retention, who can read it; pseudonymised where the purpose allows | Method 9 (new) |
| GDPR Art. 32 encryption, restore, regular testing | Personal data encrypted in transit (and at rest where the repo's store supports it); a schema change keeps restore working (migration is reversible or has a documented backup step) | Method 9 (new) |
Out of frame (named, not checked): Essential Eight Office macro settings, OS patching and backup operations; ISO 27001 management-system clauses; GDPR lawful basis and records of processing (owned by the data controller's people, which is a Kam/client matter).

### 7c. SELF-UPDATING (each call checks for newer guidance; what it may change alone)
- **A dated source list**, `sources.tsv` in the pool (7d): `id | title | version in use | version-date | URL to check | cadence-days | last-checked (date output) | last-result`. Example rows: `ASVS | OWASP ASVS | 5.0.0 | 2025-05-30 | https://asvs.owasp.org/ | 30`; `SP80053 | NIST SP 800-53 | 5.2.0 | 2025-08-27 | csrc page | 30`; `TOP10 | OWASP Top 10 | 2025 | ... | 90`; `E8 | ASD Essential Eight | UNMEASURED | ... | 30`; `ISO27002 | 2022 | ... | 180`; `GDPR | Regulation 2016/679 | ... | 180`; `SSDF | SP 800-218 | 1.1 | 2022-02 | ... | 90`.
- **At each call:** the role reads `sources.tsv`. If any row's last-checked is older than its cadence, it runs `pool_sources_check.sh`, which takes a lock (one checker at a time across all seats), GETs only the public standards pages listed, compares the page's version/date text with the row, and writes `last-checked` and `last-result` (`same` | `NEWER: <text seen>` | `UNREACHABLE` as a third state, never "same"). Public standards sites only, never a client or hosted system.
- **What the role may change on its own:** the `last-checked`/`last-result` columns, and its own notes file `notes/<role>.md` (a dated line: what it saw, a link, and the checklist lines it thinks are affected). That's all.
- **What needs approval (the pool steward, 7d):** any change to a checklist line, a severity, a template, a new or removed source, or a version bump of a standard in use. A `NEWER` result sets a flag that every receipt then prints in its header (`SOURCE UPDATE PENDING: <id>`), so the update can't go silently unread. A flag older than 7 days is a doctor warning on every coordinator seat.
- Why not let it rewrite its own rules: a rule an agent rewrites from a web page with nobody checking is a recogniser (lesson 2026-11-27). The risk is a skill degraded or poisoned by page content. Agents notice, the steward decides, and the seeded trial re-runs before the new version is used.

### 7d. CENTRALISED AGENT POOL (recommended over propagation)
**Recommendation: POOL.** Reasons: (1) one copy is obeyed. Propagated copies drift: today's own tree shows it, with 18 `.pre-*` versions of `DRAFTER_RULES.md` and its rules living in one seat. (2) A change lands once, and every seat's next commission carries the same pinned version, so receipts are comparable across seats. (3) Client-neutral by construction is easier with one place that holds no client material than with N copies each edited inside a client seat. (4) Propagation needs every receiving agent to apply the update correctly, which is the "promise is not a mechanism" failure.
**Shape:**
- One git repository, `agent-pool`. It holds `roles/<role>/ROLE.md` (definition, method, STOP list), `roles/<role>/TEMPLATE.md`, `roles/<role>/notes.md`, `sources.tsv`, `RECEIPT_GRAMMAR.md`, `trials/<role>/` (seed **classes** and the scoring script; no seeded code from any client), `CHANGELOG.md`, and `VERSION` (a tag per release).
- **Location: a Kam card.** It needs a home that all three coordinator seats can read and that no client folder owns. Default proposal: its own folder and git repo beside the coordinator projects on the master drive, synced like the vault and pulled at boot. It is not inside any seat's project tree, because hard rule 1 means no seat writes into another seat's folder.
- **How seats read it:** the launcher pulls it at boot (`git pull --ff-only`), and doctor warns if the pull fails or the copy is older than a day. A commission names `POOL <tag> <sha>`, and every receipt prints that pool sha. `receipt_verify.py` refuses a receipt whose pool sha isn't the commission's.
- **Local overlay, per seat (stays in the seat):** client-specific facts such as repo conventions, expected CI job counts, lane names and project paths live in each seat's own `qa_overlay/`. The pool template has slots for them. This is how the pool stays client-neutral by construction.
- **Who may change it:** one **pool steward** (proposal: the Wednesday seat, as the general coordinator, with a deputy, since this touches another seat's role: **Kam card**). Any seat or role files a proposal as a file in `proposals/` (what, why, which trial covers it). The steward applies it, re-runs the seeded trial for each changed role, tags a version, and writes the CHANGELOG. A rule change that relaxes a check, or that the steward originates for its own seat, needs a second coordinator's approval (two-key). Signature-class content never enters the pool.
- **How a change is announced:** one coordination mail per release, `[Pool] v<tag>: <one line>`, to the coordinator inboxes (process text only), plus the CHANGELOG. Seats pick it up at their next boot, or at once if the mail says `URGENT`, meaning a false PASS was found.
- **Client-neutral guard (in the path, not beside it):** a pre-commit and CI check in the pool repo refuses (a) any path or token from a per-seat deny-list that the guard reads from each seat's overlay (client names, org names, repo names, hostnames, tenant ids), (b) any file over a size cap in `trials/` (code doesn't belong there), (c) any absolute path into a client tree. This is a backstop, not the boundary. The boundary is the construction: the pool holds generic rules, and overlays hold client facts. Arms: a planted client name must be refused, and a generic rule must pass.
- **Seats:** Tuesday's Datasec work, Wednesday's and Friday's all instantiate the same role versions. Findings, code and receipts stay in each seat. Only role definitions travel.

### 7e. Rollout changes
- **Phase 0 tonight:** the roles run from the B3059 templates in Tuesday's briefs folder, and the pool doesn't exist yet. `sources.tsv` v0 is written by the build seat with the 7a rows, and every UNMEASURED cell stays marked.
- **Phase 1 weekend:** a card to Kam for the pool location and steward, then the pool is created and the templates move in. Tuesday's commissions switch to `POOL <tag>`.
- **Hand-off to Wednesday and Friday** then becomes "adopt the pool": point at the pool, run the seeded trial on your own scratch copy, add your overlay. That replaces the hand-off text in 4c and 6f.
- **Owed by the pool steward:** read the SSDF PDF, the 800-53 5.2.0 catalogue entries and the Essential Eight page, and get a licensed ISO/IEC 27002 copy if Kam buys one. Then replace every UNMEASURED control ID above, or remove it.

## 5. BLUF for Kam (6 lines; also in `2026-12-11_B3059_BLUF-FOR-KAM.md`)
1. Agents sat idle because every kit queued behind one serial thing: Tuesday checking it by hand, one at a time.
2. Now, before a build, a "checker" agent checks each kit in parallel with scripts and hands back a receipt showing every check it ran.
3. After a build, three QA agents act in parallel: a Middle Tester tries to break it, Code QA reviews the quality and Security QA looks for ways to abuse it, each following published best practice (ISTQB, Google code review, OWASP).
4. Tuesday keeps the decisions: your rulings, the final sign-off, every merge and security risk calls. Every agent must first catch deliberately planted bugs in a practice copy before it is trusted.
5. Security QA checks against the parts of NIST, Essential Eight, ISO 27002 and GDPR that apply to code. It checks for newer versions each time and flags them for approval instead of rewriting itself.
6. All three coordinators will use one central set of these agents, so everyone runs the same current version. Your OK is needed on where it lives and who keeps it. Then Wednesday and Friday adopt it.

DESIGN B3059: DONE
