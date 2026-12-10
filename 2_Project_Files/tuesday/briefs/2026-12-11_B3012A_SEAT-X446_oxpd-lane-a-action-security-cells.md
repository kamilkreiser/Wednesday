From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is its last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X446 (kit B3012A, Lane A): BACKLOG 492, 493, 490, 491, 495, 494, 461 (point 3), against fakes.** Cells and comments only: NO route wiring, nothing in `src/Datasec.Suite.Server/` (C-376). One commit, gate **G1**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (drafter B3012, 00:00-00:05 Fri 2026-12-11, read at 087be3f3; main is now 70711e0b, PR 292, none of these paths)
`AE` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`, `SG` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/IOxpd1ActionSignature.cs`, `AR` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md`, `RS` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1ResponseSigner.cs`, `SF` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionSeamFaultTests.cs`, `PW` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionPayloadWriteTests.cs`, `SC` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/SecurityCoreTests.cs`; READ ONLY: `NZ` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`, `AF` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionFakes.cs`.
- **492** `AE:101` catches a seam throw at verify/bind. F05 (`SF:78-90`) pins a live-token cancellation at `Sign` only.
- **493** P05 (`PW:120-168`) has no witness that its flipper ran.
- **490** `AE:196`'s widened filter: breadth reached by P03 (`PW:82-97`, a nulled entry throws NullReferenceException in the write; PREDICTED). Cancellation half: the write runs no handler code and reads no token (DERIVED): equivalent mutant, recorded.
- **491** `RS:63` omits what `NZ:57-61` (root not a SOAP Envelope) and `NZ:77` (malformed XML) refuse. No test reads it.
- **495** `SG:14` says nothing of a throw; `AE:101-104` makes a throw a 500, a false the 401 (`AE:106-108`).
- **494** record only; `AR` Limits silent. **461 (3)** K13 (`SC:398-423`) 1 s bound vs mutant M9 (`NZ:20`, `NZ:22`) 1275-1319 ms (RELAYED); (1), (2) already on main.
- **Dropped:** 270 (needs a device capture), 196 (device record, the accessories path C-375 does not build, Azure, a device run).

## RULES (CLOSED; prose frozen and word-checked at drafting; else STOP q)
1. **492** SF summary: `(F01 to F05)` reads `(F01 to F06)`; after `(F05)` add `, and so is a cancellation of no token from the verify or the bind (F06)`. Theory after F05, rows `"verify"`, `"bind"`: `F06_a_seam_s_cancellation_at_verify_or_bind_while_the_request_s_token_is_live_is_500_Receiver_unsigned(string where)`: seam `new() { ThrowAt = where, Canceled = true }`; F01's body; calls `["verify"]` or `["verify", "bind"]`.
2. **493** P05: `int renames = 0;`, flipper `Interlocked.Increment(ref renames);` per pair; `int made = 0;`, `made++` after the two asserts; after `finally`: `Assert.True(Volatile.Read(ref renames) > 0, "P05 the other thread renamed nothing");` and `Assert.True(made > 0, "P05 no operation was made and checked");`.
3. **490** Above `AE:196`: `// No cancellation rises in this write (it runs no handler code and reads no token); the filter matches the catches around it.`
4. **491** `RS:63` text: `the reply does not normalise: malformed XML, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, or a Body this module refuses as it refuses a request's`; `RS:56-57` names the same cases.
5. **495** `SG:14` summary adds: "A malformed signature header answers false (the endpoint's 401 refusal), never a throw (a throw is its 500 Receiver fault)."
6. **494** `AR` bullet after line 54: "A handler does not change its payload element on another thread while `Operation` copies it: the copy is not thread-safe and can throw (a NullReferenceException among others), which the endpoint answers as the 500 Receiver fault, so it fails closed."
7. **461 (3)** K13 summary adds: "The bound is machine-dependent for the mutant that drops the linear-time option from both patterns: it ran 1275 to 1319 ms on the machine of 2026-12-09, 1.3 times the bound, so a faster machine could let that mutant pass; this is a mutant result, not a product fault."

## CELLS, MUTANTS (PREDICTED: nothing compiled)
F06 two rows (+2); P05 changed. No red at BASE (pin cells). Mutants (applied, run, undone, `git diff --quiet`): **mSeamLiveHalf** `AE:101` condition `ex is not OperationCanceledException`: F06 both rows red only. **mFlipIdle** P05's two renames removed: P05 red only. **mWriteOld** `AE:196` condition `ex is ArgumentException or InvalidOperationException or XmlException`: P03 red only. **mWriteNoHalf** `AE:196` condition `true`: no red, RECORDED equivalent. **mLinear** (M9) `NZ:20`, `NZ:22` `RegexOptions.None`: K13 red expected; PRINT both rows' ms; green RECORDED with times. Else STOP q (Q1). Totals: Agents.Tests **+2**; RULES = S2's.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3012a-x446`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy the four tools of S6); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3012a/x446-oxpd1-action-security-cells-2` (push only it); launch name `Datasec/OXPd2-X446`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x446.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `AE`, `SG`, `AR`, `RS`, `SF`, `PW`, `SC`. **Any other path (`NZ`, `AF`, a Server file): STOP.**
**PARTITION** (breach = STOP): Lane P **X445** (`src/Datasec.Suite.Panel/**`, Panel tests), Lane F **X447** (`build/**`, `.github/workflows/ci.yml`), **X442/X444** (OneDrive, SharePoint, Identity, AdminApi), **records seats** (CLARIFICATIONS.md, BACKLOG.md); 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3012a` not 0 (control `heads/b3004a` 1); dotnet not 10.0.404; an `x446` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not AE `28efc2f6a2`, SG `f7aadfb712`, AR `d134552144`, RS `a791f8d41f`, SF `1ca5f51007`, PW `c137aac7d8`, SC `2ef51a055c`, NZ `b9a86f064f`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3012A_X446_STATUS.md`: `PROGRESS B3012A-X446: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x446.txt` (COMMIT MESSAGE below, byte for byte), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or unlanded branch on an owned path: STOP. Re-print WHY lines (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); Total of Agents.Tests; 0: STOP.
2. **Tests first** (Rules 1, 2): compile; green; mSeamLiveHalf, mFlipIdle as predicted.
3. **Rules 3-7.** 0 warnings; Failed 0; Total = Step 1's + 2; mWriteOld, mWriteNoHalf, mLinear as predicted.
4. **Chain:** `git add` the 7 by name; OWNED PATHS by program (plant `NZ`: fires; quarantine); lock files equal BASE; ONE whole run via `heavy.py` (heavy slot after Lane P): `failed: 0`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X446_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+2> --rules <S2> --skipped-linux <S2> --skipped-windows <S2> --unit <S2> --floor <S2> --hardened-scan --guard-linux <S2> --guard-windows <S2>`. **Main moved**: rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 2. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3012A_X446_HANDOVER.md`, last line `HANDOVER B3012A-X446: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, mutants with reds (mLinear's ms), 247, 204, NOT RUN; FOR RECORDS: 492, 493, 491, 495, 494 met at `<sha40>`; 490 breadth by mWriteOld, cancellation half equivalent; 461 (3) with this run's ms. **LAST LINE:** `READY B3012A-X446: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## COMMIT MESSAGE (frozen; words.py clean rc 0 and seat-id regex 0 at drafting)
```
OXPd 1.x Action and Security: a live cancellation at the seam's verify or bind is pinned; limits written down

- Action: cell F06 (verify, bind): a seam's cancellation while the
  request's token is live is the 500 Receiver fault, unsigned.
- Action: P05 asserts that both of its threads ran.
- Action: the seam's contract, the README's limits and one comment say
  more; no behaviour changes.
- Security: the signer's message names every refusal of the normaliser;
  K13's summary says its time bound is machine-dependent for one mutant.
```

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`, `SF`. By `awk` range at BASE: `AE` 48-54, 92-110, 175-202, 243-263, `SG` 1-22, `AR` 42-55, `RS` 55-67, `NZ` 18-26, 37-82, `PW` 1-22, 82-168, `SC` 398-423, `AF` 119-160. Classes 247, 204: RECORDED, never a STOP. No device, tenant, Azure or human message; quarantine, never delete; no seat id in the repo; no history.md entry.

## Questions with defaults
Q1 mWriteOld green: (a) STOP q, default a cell P06 whose write throws a non-old type; (b) record. Q2 mLinear green: (a) record its ms, not a STOP.

## Stamp
- (S1) STAMP: Tuesday s539 at 00:54 (Opus 5.5). Checklist: kit and B3012 report read whole with the Read tool; who-decided: Lane A and its scope are Tuesday's (sweep B3010, commission B3011-B3013), no product-owner claim. BASE re-measured at main 6ca09c66 by gh contents GET: the 8 blobs equal the REFUSE list (PR 293's 9 files disjoint). Source lines printed by Tuesday at 6ca09c66: AE:101 and AE:196 the widened filter; AE:180-182 a handler throw is the 500 Receiver fault (so rule 6's "fails closed" holds); SG:11-15 says nothing of a throw; RS:55-64 message names only "not one SOAP Body, or a Body this module refuses"; NZ:57-61 refuses a root not a SOAP 1.1/1.2 Envelope, NZ:77 catches XmlException; NZ:20,22 NonBacktracking; AR:50-55 Limits (rule 6 goes after AR:54); SF:10 "(F01 to F05)"; PW:163 finally. No every/all property; mWriteNoHalf and mLinear may stay green by design (recorded, Q2). words.py on the frozen message and rules: the drafter's run, clean, control 13 of 13 (RELAYED); the seat re-runs at Step 5. State words (not landed, in build, in flight, owed): 0 in frozen texts.
- (S2) BASE (main sha40; hosted Total T; skipped linux/windows; unit and floor; guard counts; rules count): main = 6ca09c66f07b1ead1bec3a23fc2910fdea10f589. Main push run 48557474671, read by Tuesday with hosted3.py (HOSTED PASS): T 6261 both legs; skipped 4 linux / 21 windows; unit ran 162 floor 162; guards 48 linux / 49 windows; rules 1217. So Step 6: --total 6263 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --guard-linux 48 --guard-windows 49. Main WILL likely move before the push (X447+X448 land: build/** and ci.yml, FLOOR 166): then the moved-main clause: rebase, that main's numbers (unit and floor 166), --total = its T + 2.
- (S3) PANES AND SLOT: allowed beside: Datasec/OXPd2-X445 (pane %2200, Lane P, Panel paths) and Datasec/OXPd2-X448 (pane %2203, the X447 fix round, build/** and ci.yml); 0 shared paths with the 7 owned. Any other OXPd2 pane appearing: STOP q. Heavy: X445 holds or queues the heavy slot; heavy.py queues, never a STOP.
- (S4) Q-ANSWERS: kit Q1 a (mWriteOld green: STOP q; a cell P06 only at Tuesday's word). Kit Q2 a (mLinear green: record its ms, not a STOP). Report Q3 yes (490 closes in records: breadth by mWriteOld red, cancellation half an equivalent mutant). Report Q4: S2 filled above.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json opus entry) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 59%.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum this session).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 01:19; push by 03:54; READY by 04:44; hard stop 05:14 (HANDOVER per Step 7).

READ-WHOLE-BY-TUESDAY: DONE
