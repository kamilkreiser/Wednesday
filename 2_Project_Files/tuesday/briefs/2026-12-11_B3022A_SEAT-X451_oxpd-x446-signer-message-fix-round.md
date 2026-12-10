From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X451 (kit B3022A): fix round on X446's `1a561f2fe3712aa29e9d01458d3a25aa9d5ef016`** (Tuesday's ruling after G1 round 1 GO/GO, not the product owner's). Rebase onto the moved main, then ONE commit. **Message text and one cell; any other product edit: STOP.**

## WHY (MEASURED by drafter B3022 at 1a561f2f, after `date` read 01:29:20)
`RS` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1ResponseSigner.cs`, `SC` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/SecurityCoreTests.cs`; READ ONLY `NZ` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`.
- **B3021B M-1** (BACKLOG 491 "until the message covers every case the normaliser refuses"): `RS:64` (OLD2) omits `NZ:69` `Holds(root)` and the `NZ:77` time-out; A I-2: the size cap.
- **NZ refuses (by program)**: `NZ:60` root not a SOAP 1.2/1.1 Envelope; `NZ:66` not one Body; `NZ:71` `Holds(root)`, `Holds(bodies[0])`, `HoldsXmlnsOutsideNames`; `NZ:77` `XmlException` (malformed; DTD `NZ:42`; cap `NZ:45`) or `RegexMatchTimeoutException`. NEW2 names 9 cases.
- **Census**: the message's words in all of `tests/`: 0 (K09 `SC:318` asserts the type).

## RULES (CLOSED; any other edit, or a count not 1: STOP)
1. **Cell** by ONE program: CELLS (blank first line included) after `SC:436` (K14's end); OLD3 becomes NEW3.
```
CELLS

    /// <summary>
    /// The signer's refusal names each case the normaliser refuses: each row's words are in the fixed message of the
    /// ArgumentException a malformed reply throws (the time-out case is not made here, only its words).
    /// </summary>
    [Theory]
    [InlineData("malformed XML")]
    [InlineData("a DTD")]
    [InlineData("more characters than the size cap")]
    [InlineData("a root that is not a SOAP 1.1 or 1.2 Envelope")]
    [InlineData("not one SOAP Body")]
    [InlineData("xmlns in an Envelope attribute value")]
    [InlineData("in a Body attribute value")]
    [InlineData("anywhere under the Body outside a name")]
    [InlineData("a normalising pattern that ran past its time bound")]
    public void K15_the_signer_s_refusal_names_each_case_the_normaliser_refuses(string words)
    {
        MemoryKeyStore store = new();
        new Oxpd1SecurityCredentials(store).IssueResponseKey();
        using Oxpd1ResponseSigner signer = new(store);
        byte[] reply = Encoding.UTF8.GetBytes("<s:Envelope");

        ArgumentException refused = Assert.Throws<ArgumentException>("replyEnvelope", () => signer.Sign(reply));

        Assert.Contains(words, refused.Message, StringComparison.Ordinal);
    }
OLD3
/// The cells of the OXPd 1.9 security core (V01, V02, K01 to K14). The V rows are the values HP's own code printed in
NEW3
/// The cells of the OXPd 1.9 security core (V01, V02, K01 to K15). The V rows are the values HP's own code printed in
```
2. **Message**: in `RS`, OLD1 -> NEW1 (`RS:57-58`), OLD2 -> NEW2; temp + `os.replace`. A block is the text under its label:
```
OLD1
    /// envelope does not normalise: malformed XML, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, or a
    /// Body this module refuses as it refuses a request's (a reply this module would not sign is a fault of the caller).
NEW1
    /// envelope does not normalise; its message names each case the normaliser refuses (a reply this module would not
    /// sign is a fault of the caller).
OLD2
            throw new ArgumentException("the reply does not normalise: malformed XML, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, or a Body this module refuses as it refuses a request's", nameof(replyEnvelope));
NEW2
            throw new ArgumentException("the reply does not normalise: malformed XML, a DTD, more characters than the size cap, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, the text xmlns in an Envelope attribute value, in a Body attribute value or anywhere under the Body outside a name, or a normalising pattern that ran past its time bound", nameof(replyEnvelope));
```
3. **Blobs** after Rules 1-2 (drafter's round trip of this text): `git hash-object` RS `6e7b2721a517c7623550ae6dc4f6ad0dda173962`, SC `299187c5a85811d699ad9d541024db92f6877f5b`. Else print the diff, STOP q; never hand-edit.

## CELLS, MUTANTS (PREDICTED: nothing compiled)
K15, nine rows (+9). **Red-first** (Rule 1 alone): the rows of the six new clauses below red, nothing else. After Rule 2 each mutant deletes ONE substring (count 1) of NEW2 by program, runs, restores from `<lane>/keep/` (RS = Rule 3's blob); red: ONLY the row whose words it drops: **mDtd** ` a DTD,`; **mCap** ` more characters than the size cap,`; **mEnvAttr** ` an Envelope attribute value, in`; **mBodyAttr** ` in a Body attribute value or`; **mUnder** ` or anywhere under the Body outside a name,`; **mTimeout** `, or a normalising pattern that ran past its time bound`.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3022a-x451`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy the four tools of S6); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3012a/x446-oxpd1-action-security-cells-2` (push only it); launch `Datasec/OXPd2-X451`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder, only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`). No PR, no merge.
**OWNED** (`<lane>/gate/owned_x451.txt`, `diff --name-status --no-renames`): `HEAD~1 HEAD` exactly `M` of `RS`, `SC`; `<main> HEAD` exactly `M` of kit B3012A's 7 (AE, SG, AR, RS, SF, PW, SC); `rev-list --count <main>..HEAD` = 2. **Else STOP.** **PARTITION**: X445/X450 (Panel), X449 (Server), R454 (BACKLOG.md, CLARIFICATIONS.md); a seat beside on an owned path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3012a` (GET) not the one branch at 1a561f2f; main not S2's; an `x451` name in `<briefs>` but this seat's; dotnet not 10.0.404; a pane S3 refuses; blobs at 1a561f2f not RS `dda681b645`, SC `38b15bb3e2`, NZ `b9a86f064f`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3022A_X451_STATUS.md`: `PROGRESS B3022A-X451: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`).
1. **Setup.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools (cmp); owned list; `<lane>/gate/commit-message-x451.txt` = MESSAGE; `python3 -I <lane>/clone.py '<clone>' seat`; `switch` to the branch; **rebase** onto S2's main (conflict: STOP); the three blobs again. **PRIOR WORK** (`gh api -X GET`): open PR or unlanded branch on an owned path: STOP. WHY by `awk` (mismatch: STOP q). Agents.Tests via heavy.py: Total 372, Failed 0.
2. **Rule 1** (red-first): compile; Total 381; red as above.
3. **Rules 2-3**: 0 warnings; Total 381, Failed 0; `RS` to `<lane>/keep/`; **MUTANTS** in order.
4. **Chain:** `git add` the 2 by name; OWNED by program (plant a byte in `NZ`: fires; quarantine, restore); lock files equal main's; ONE whole run (heavy, slot per S3): `failed: 0`, total S2's T + 11; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on MESSAGE and added lines: `WORDS: clean (2 files)`, exit 0; `--control` `CONTROL FIRED: 13 of 13`; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` 0 over both (control `_X451_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -2`; OWNED; push with `--force-with-lease=b3012a/x446-oxpd1-action-security-cells-2:1a561f2fe3712aa29e9d01458d3a25aa9d5ef016`; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --hardened-scan` with S2's flags, `--total` T + 11. Main moved: Q2. Hosted red: STOP, never re-run.
7. ~70% context no new step; ~75% `<briefs>/2026-12-11_B3022A_X451_HANDOVER.md`, last `HANDOVER B3022A-X451: next <n> | done <ns>`.
8. STATUS: PRIOR WORK, rebase, red-first, mutants, NOT RUN; FOR RECORDS: B3021B M-1, 491's message half met at `<sha40>`; Info items: R454. **LAST LINE:** `READY B3022A-X451: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## MESSAGE (frozen, 12 lines, LF, final LF; sha256 `52a195dc2c1417b55c505ba8df5b5e5c1a401354f8b4df72eff8e8221f669534`, else STOP)
```
OXPd 1.x Security: the signer's refusal names each case the normaliser refuses; one cell pins it

The signer's ArgumentException message now names each of the nine cases
the normaliser refuses, among them the text xmlns in an Envelope
attribute value, more characters than the size cap and a normalising
pattern that ran past its time bound; the summary of Sign points to it.
Cell K15 (nine rows) pins the words of each case in the message.

This closes the message half of BACKLOG item 491. The message is fixed
text and is never sent to a device; nothing else changes.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
```

## READ LIST, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` at 1a561f2f: `RS` 55-68, `NZ` 15-82, `SC` 1-16, 284-321, 424-437. No device, Azure or human message; quarantine, never delete; no B-number or seat id in the repo; no history.md.

## AFTER READY
G1 round 2, ONE reader (Tuesday's call).

## Questions with defaults
Q1 old clause "a Body this module refuses as it refuses a request's": (a) replaced by the xmlns cases; (b) kept too. Q2 main moves before push: (a) rebase (conflict: STOP), Steps 1, 4 again, that main's numbers, same lease; (b) STOP. Q3 a red not listed: (a) STOP q; (b) record.

## Stamp
- (S1) STAMP: Tuesday s540 at 05:31:40 by `date` (Opus 5.5). Checklist: kit and B3022 report read whole with the Read tool; who-decided grep 1 hit (line 1: the ruling is Tuesday's, not the product owner's: correct); state words 0 (control STOP 10). Source lines printed by Tuesday at 1a561f2f by gh contents GET: RS:55-68 (Sign, OLD1, OLD2 = the kit's texts), NZ:38-82 (DtdProcessing.Prohibit :42, MaxCharactersInDocument :45, root :57-60, Body count :63-66, Holds/HoldsXmlnsOutsideNames :69-71, catch XmlException or RegexMatchTimeoutException :77): the nine cases are true. K15's setup = K08's (SC:262-264, MemoryKeyStore new(), IssueResponseKey, signer). Red-first and the six mutants run by Tuesday by program on OLD2/NEW2 and the nine rows: OLD2 reds exactly the six new rows; each mutant reds only its own row; each mutant substring count 1. Census: tests/ at 1a561f2f holds 0 files with the message's words (control ArgumentException 61 files): the list is the full red set, not a minimum. words.py at the stamp on the 9 frozen texts: WORDS clean (9 files), --control 13 of 13; MESSAGE sha256 52a195dc...9534 = the kit's. Blobs at 1a561f2f equal the REFUSE list (RS dda681b645, SC 38b15bb3e2, NZ b9a86f064f).
- (S2) BASE: branch b3012a/x446-oxpd1-action-security-cells-2 = 1a561f2fe3712aa29e9d01458d3a25aa9d5ef016 (matching-refs 1, GET by Tuesday just before the S1 clock); main = 3eba0c4c7dbc17771b6566f575e94d888d457dd9 (PR 294 squash, parent 6ca09c66, 4 paths disjoint). Main push run 48567814073 read by Tuesday with hosted3.py: HOSTED PASS; T 6261; skipped 4 linux / 21 windows; unit 166 floor 166; guards 48 linux / 49 windows; rules 1217. So Step 6: --total 6272 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 166 --floor 166 --guard-linux 48 --guard-windows 49 (T + 11 PREDICTED: X446's +2 and K15's +9; if Step 4 measures another total, --total = the measured whole-run total, said in STATUS).
- (S3) PANES AND SLOT: no OXPd2 seat pane live at the stamp (tmux list: %0 Tuesday, %1519, %1520 only). Allowed beside: Datasec/OXPd2-X450 (Panel paths only) and Datasec/OXPd2-X449 (Server paths only) if launched. Any other OXPd2 pane: STOP q. Heavy: heavy.py queues, never a STOP.
- (S4) Q-ANSWERS: kit Q1 (a) replace the old Body clause; Q2 (a) rebase, Steps 1 and 4 again, that main's numbers, same lease; Q3 (a) STOP q. Report Q2 (a) the summary points to the message; Q3 (a) DTD and size cap added; Q4 records only (R454); Q5 answered in S2.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json opus entry) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 59% at s540 boot.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum at this stamp).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 06:15; push by 07:45; READY by 08:30; hard stop 09:00 (HANDOVER per Step 7).

READ-WHOLE-BY-TUESDAY: DONE
