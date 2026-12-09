STARTABLE: YES for X416 and X417 after the stamp. NO for the M-lane: MS1 was dropped on reading and no kit was written (MPSCALC-369's work landed in MPS #173 and #205; the 11-17 records note reads every acceptance clause MET; the ticket waits only to be moved).

# B2958 DRAFTER REPORT: kits from SWEEP-B2957 (Datasec: OXPd_2, MPS)

Drafter B2958, Thu 2026-12-10, measured 07:25:51 to about 07:40 AEDT (`date` at the first GET of each project: OXPd 07:25:51, MPS 07:30:17). The only writes are the two kits, their `.measured` sidecars and this report. Scratch: `/private/tmp/claude-501/s/837400179007/scratchpad/b2958/`. Read whole: the commission, SWEEP-B2957, the X405 template kit B2927A with its sidecar, prep B2935 (in part: its header and section 1) and refresh B2953, X415 kit B2955A (today's house shape, used for layout), MPS kits M196 and M197 (M196 whole), DRAFTER_RULES.md, both project CLAUDE.md files, BACKLOG 454-457, MPSCALC-369 with all 4 comments. Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## Per kit
### X416 = OX1 + OX2 (`2026-12-10_B2958A_SEAT-X416_oxpd1-names-readback-cells.md`, 10041 B; sidecar 11 lines, `stamp_check.py` rc 0)
- FOUND (MEASURED, raw GET at d2abf624, XML parsed by ElementTree): 8 Action constant classes have a contract counterpart. AgentNs is the targetNamespace of actionagent.wsdl, actionagent.xsd and the binding. DomainNs is actiondomain.xsd's. The four wsaw:Action/soapAction values sit at `actionagent.wsdl:39,41,51,53` and binding `:26,36`. TriggerNames (17) and ActionNamesList (13) are equal to the xsd enumerations, in the same order. MaxAgentContext 256 is `common.xsd:641`. Security: only the client id bounds (1..512) and the secret bounds (8..32) appear, in the `<para>` text of `security.xsd:71,82`. The header names, scheme, key prefix, date forms and SOAP envelope namespace appear 0 times in the 10 files (control: `actionagent` 8 in actionagent.wsdl). These are recorded as a LIMIT, with no cell.
- TESTED: nothing compiled or run (drafter holds no lock). NOT TESTED: the 9 cells, the 7 mutants, the xunit filter selector (the kit has the seat print each filtered Total and STOP on 0).
- HOW: cells read by XDocument by name, never by line. Mutants are applied to `AN`/`SN` in the clone and undone. PREDICTED hosted 6159 and RULES 1210 (1208 blobs at d2abf624, MEASURED by the trees GET; RULES equals the blob count per B2953).
### X417 = OX3 + OX4 (`2026-12-10_B2958B_SEAT-X417_oxpd1-action-readme-and-reply-write.md`, 10032 B; sidecar 30 lines, rc 0)
- FOUND (MEASURED): the sweep's `:89` for `if (signature.On)` is off by one. It is `EP:90` (`:89` is `byte[] envelope`); TryVerify is `:92`, Refused `:94`, Parse `:103`. The kit uses the corrected numbers. The writer settings (`Oxpd1AuthenticationAgent.cs:500`) leave CheckCharacters at its default, so U+0001 text throws (DERIVED). `Oxpd1ActionOperation`'s constructor is internal (`Oxpd1ActionTypes.cs:103`), so `Operation` is the only public builder. Catching the write closes every path.
- TESTED: none run. NOT TESTED: P01's red at BASE (PREDICTED), N24's 401 and mSwap's 400 (from the code read, `EP:437`), and whether XmlWriter throws something other than the three named exceptions for any payload.
- HOW: Q1 (a) catches the triggered reply's write and adds no new rule to `Operation`. Q2 (a) keeps N20's name and adds N23. PREDICTED hosted 6153 and RULES 1209.
### M-lane MS1: NOT DRAFTED (`..._B2958C_SEAT-M198_...` not written; M198 is the next free number: `ls` of both briefs folders shows 0 `M198` names, newest M197)
- FOUND (MEASURED): `jira_get.py` (GET-only, `.tools/b2298-m178/scratch/`, reads `.env` in-process, never opened by me) on MPSCALC-369 returned 4 comments. Comment 41321 (2026-11-17, records note REC-LAND-369-17NOV) says MPS #205 (squash 56bfe232) landed. It reads clause 1 MET (20 of 20 whole-suite runs at load 7 to 22) and clauses 2-4 MET, and the ticket stays open only because "this note moves nothing". At MPS main cf7d38fc (GET 07:30:17, open PRs 0): `PriceReason.test.tsx:18` and `PurchaseBomEditor.test.tsx:20` hold `const WAIT_MS = 10_000;`. The newest commit on both files is 56bfe232 (`commits?path=` GET). The sweep quoted only the description and missed the comments.
- A build lane would redo landed work. The open item is a ticket move, which is records work and not a seat's.

## D-decisions (mine)
- D1 Shape follows X415's kit (today's house form), not the longer X405. Both cite `X395K` Steps 1, 5-7, 9 for setup, chain, checks and hosted, as X405 and X415 do.
- D2 Each kit is about 10.0 KB, at the commission's upper bound after trimming.
- D3 X417 owns `EP` whole, because one seat now does both halves; OX4's "lines 160-215 only" no longer applies. mSwap is an applied-and-undone mutant.
- D4 The predictions assume each kit lands on d2abf624. Whichever of X416, X417 or X415 lands second follows the kit's moved-main words.

## Q-questions for Tuesday (each with a default)
- Q-A X416 Q1: K03 header-equality guard. Default (a) none.
- Q-B X417 Q1: also enforce `OP:17-18` in `Operation`. Default (a) catch the write only.
- Q-C MS1: write a records note or move MPSCALC-369 in a records pass (not a seat kit). Default: carry it into the next MPS records commission. Nothing written here.
- Q-D Gates: X416 G2, X417 G1 (the commission's). Model: claude-opus-5-5 for both (`models_latest.json` opus; OXPd `CLAUDE.md` line 7 "every agent on this project runs on the newest Opus").

## UNMEASURED
Local dotnet totals and timings (no build). Whether X415 has launched or holds the heavy slot (no pane list read). MPS hosted totals (not needed once the lane is dropped). The sweep's 1208 RULES count is equal to the blob count but is not re-read from a ci log. `security.wsdl`/`SecuritySoap12Binding.wsdl` were grepped only for the six literals, not read whole.

## Outside the fences
None crossed. `gh api -X GET` only, under each project's own `GH_CONFIG_DIR`: commits/main, pulls?state=open, matching-refs, git/trees, contents?ref, commits?path. Jira: one GET of MPSCALC-369 through the project's GET-only reader, with no token printed. No `.env`, `3_Access_Keys`, decision-queue, scoreboard or ledger read. No git verb in a project repo. One recursive `grep -r` over the MPS Briefs folder ran too long and was stopped (TaskStop). It was replaced by `ls`.

DRAFTER B2958: DONE
