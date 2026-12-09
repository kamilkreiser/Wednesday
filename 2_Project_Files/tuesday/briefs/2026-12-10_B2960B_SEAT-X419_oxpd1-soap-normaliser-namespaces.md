From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X419 (kit B2960B, lane OX6 of SWEEP-B2957): the body normaliser also refuses an Envelope or Body element whose attribute value holds `xmlns` (BACKLOG 460, OXPD2-114).** One commit, gate **G1 security** (a request check), HEAVY. Drafter ran no build: a failure traceable to this wording is a STOP question.

## WHY (MEASURED by drafter B2960, 2026-12-10 at drafting, BASE `e6342f79` tarball by GET; `N` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`, `AGT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests`, `NT` = `AGT/Security/SoapBodyNormaliserNamespaceTests.cs` (new), `T` = `AGT/Security/SecurityCoreTests.cs`, `F` = `AGT/Security/SecurityFakes.cs`)
- Who decided (RELAYED): gate of 2026-12-09, NA1 Minor (`VA` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2945_verify/VERDICT-X407-A.md` lines 10-15): check the Body's and Envelope's attribute values, or every one, or state a LIMIT; C-376: no route wires the check before the floor. Shape (Q1), rows: TUESDAY'S.
- The gap: `N:67` `if (HoldsXmlnsOutsideNames(bodies[0]))`; the walk starts at `N:91` `body.FirstChild`; `N:129-136` reads attribute values UNDER the Body only; `N:72` normalises `bodies[0].InnerXml` with HP's pattern `N:20`. A Body child's in-scope declarations come only from the Body and Envelope.
- The attack (verdict; drafter's Python of HP's step 1 agrees): Envelope D (below), Body H(p-x) normalises to `<p-x:ActionTriggered xmlns:p-x="v<agentId>a</agentId></p-x:ActionTriggered>`: EVIL is hidden. UNMEASURED in .NET: that InnerXml writes the inherited declaration (N00 measures it).
- K12's 9 rows (`T:374-382`) all use `F:82` `Envelope(body)`: nothing on the Envelope or Body. 0 of 152 Envelope/Body start tags in `src`, `tests` `*.cs` hold `xmlns` in a value: existing cells stay green (PREDICTED). `N` also serves `Oxpd1ResponseSigner.cs:61` (FOR RECORDS).

## PRODUCT CHANGE (FROZEN; the only lines of `N` that change)
- `N:67` becomes `            if (Holds(root) || Holds(bodies[0]) || HoldsXmlnsOutsideNames(bodies[0]))`.
- `N:33` is replaced by three lines: `    /// is refused as well (see <see cref="HoldsXmlnsOutsideNames"/>), and so is an Envelope or Body element whose` / `    /// own attribute value holds it (InnerXml can write a declaration those two carry into the Body's text). False for` / `    /// anything else; never a throw.`
- PREDICTED `git diff --numstat <BASE> -- N`: 4 2.

## CELLS (FIXED; `NT`, class `SoapBodyNormaliserNamespaceTests`, namespace `Datasec.Suite.Adapters.Oxpd1.Agents.Tests.Security`)
`E(env, body, inner)` = `<s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope"` + env + `><s:Body` + body + `>` + inner + `</s:Body></s:Envelope>`; `H(p)` = `<p:ActionTriggered><agentId>EVIL</agentId>"<agentId>a</agentId></p:ActionTriggered>`; `U` = H unprefixed; `D` = ` xmlns:p-x="v xmlns="`; `Probe` = `F:78`. Non-ASCII only as a C# escape.
- **N00** (Fact, premise): `XmlDocument.LoadXml(E(" xmlns:p-x=\"v xmlns=\"", "", H("p-x")))`: the Body's `InnerXml` holds `xmlns:p-x="v xmlns="` (printed).
- **N01** (Theory, 13; PROPERTY: an Envelope or Body attribute value holding `xmlns`, any case, refuses: false, payload empty). Rows `name: env | body | inner`: env-dash D | | H(p-x); env-dot, env-middot: D and H with `p.x`, `p\u00B7x`; body-dash | D | H(p-x); env-default ` xmlns="v xmlns="` | | U; body-default | ` xmlns="v xmlns="` | U; redeclared-inner D | | `<p-x:ActionTriggered xmlns:p-x="urn:ok"><agentId>a</agentId></p-x:ActionTriggered>`; redeclared-body ` xmlns:p-x="urn:ok"` | D | H(p-x); env-word-prefix ` xmlns:p="v xmlns="` | | H(p); env-upper ` xmlns:p-x="v XMLNS="` | | H(p-x); env-charref ` xmlns:p-x="v &#120;mlns="` | | H(p-x); env-attribute ` kind="a xmlns b"` | | Probe; body-attribute | ` kind="a xmlns b"` | Probe. Any other row: prove the property or STOP.
- **N02** (Theory, 2, identity: true, payload hex = `Probe`'s, as `T:433`): hp-js-shape | ` xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:xsd="http://www.w3.org/2001/XMLSchema"` | `<ActionTriggered xmlns="` + `Oxpd1ActionNames.AgentNs` + `"><agentId>a</agentId></ActionTriggered>`; env-unused-prefix ` xmlns:a="urn:example:a"` | | Probe.
- **N03** (Theory, 2, nothing hidden: false, or the payload holds `EVIL`): child-nonword-clean | | `<p-x:ActionTriggered xmlns:p-x="urn:a"><agentId>EVIL</agentId><agentId>a</agentId></p-x:ActionTriggered>`; env-nonword-clean ` xmlns:p-x="urn:a"` | | H(p-x).
- 18 cases. PREDICTED red at BASE: exactly the 13 N01 rows. Hosted `total` 6175 + 18 = **6193**; RULES 1209 + 1 = **1210** (BASE's MEASURED: push run 48407787741).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2960b-x419`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy its four tools, S6); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2960b/x419-oxpd1-soap-normaliser-namespaces`, push only it. Never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404).
**OWNED PATHS** (`<lane>/gate/owned_x419.txt`): exactly `M N`, `A NT`. **Any other path (`T`, `F`, the verifier, the signer, the Security `README.md`, X416's files, BACKLOG.md, Jira): STOP.**
**PARTITION** (a breach = STOP): beside X413 (lab window), X414 (tenant reads), X416 (two new read-back test files), queued X417 (Action README, endpoint, operations, their tests), X418 (`contracts/oxpd1/README.md`, `TestServiceTests.cs`, `Oxpd1ActionNames.cs` comment), R447 (records, Jira). 0 shared files (drafter's scan of the four live kits). X416, X417, X419 share the `AGT` PROJECT and the ONE heavy slot: `heavy.py` waits, never forces.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2960b` not 0 (control `heads/b2955a` 1); dotnet not 10.0.404; an `x419` name in `<briefs>`; a pane S3 does not allow; `NT` at BASE; BASE's `N:67` not as WHY quotes it.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B2960B_X419_STATUS.md`: `PROGRESS B2960B-X419: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in it; temp file + `os.replace`).
1. **Setup** as `X395K` Step 1 (names x419; subject `OXPd 1.x security: the body normaliser refuses xmlns in an attribute value of the Envelope or the Body element`) without its FindLink/WaitEnd check. PRIOR WORK by GET (open PR or unlanded branch on `N`/`NT`: STOP). Re-print WHY by `grep -n`. BASE (HEAVY, `CI=true -p:NuGetAudit=false`, restore `--locked-mode`): restore, build, `AGT` whole, whole-solution Total.
2. **Tests first** (product untouched): `NT` only; build `0 Warning(s)`; class run red = exactly the 13 N01 rows. **N00 red: STOP question (premise fails).** N02/N03 red or another set: STOP. Print class line, one test name, filtered Total (0: STOP).
3. **PRODUCT CHANGE**; `AGT` whole Failed 0, Total = Step 1's + 18. **Mutants** (each on `N` in `<clone>`, class run, undone, `git diff --quiet`; compile error: STOP question): mRevert (`N:67` as BASE) reds the 13 N01 rows; mBodyOnly (`Holds(root) ||` removed) reds the 8 `env-` rows and redeclared-inner; mEnvelopeOnly (`Holds(bodies[0]) ||` removed) reds body-dash, body-default, redeclared-body, body-attribute; mOrdinal (`HasXmlns` Ordinal) reds env-upper. Each named row red and no other: else STOP.
4. **Chain** as `X395K` Step 5 (`git add` the 2 by name); OWNED PATHS; lock files equal BASE; whole solution `failed: 0`, Total = Step 1's + 18; publishes and guard as `X395K`; `repo_rules.py .` = S2's RULES + 1.
5. **CHECKS** as `X395K` Step 6 (plant `T`: FIRES; quarantine); `words.py` on message and added lines; non-ASCII ADDED 0 (planted `\xc3\xbc` counts 1).
6. **Commit, push, hosted** as `X395K` Step 7, `--total <S2 + 18> --rules <S2 + 1>`. **Main moved (EXPECTED: X416 live, X417/X418 queued):** rebase (conflict: STOP), Step 1's BASE heavy at the moved main, Steps 3-4 again, numbers = moved main's hosted (ci job logs by GET) + 18 / + 1; X416 first: 6202 / 1212 (PREDICTED). Owned-path conflict or hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-10_B2960B_X419_HANDOVER.md`, last line `HANDOVER B2960B-X419: next <step> | done <steps>`.
8. STATUS as `X395K` Step 9 (PRIOR WORK; N00's InnerXml; mutants; ATTACKER: each N01 row's BASE payload, EVIL in it or not; 247; 204; NOT RUN; FOR RECORDS: 460 closed at `<sha40>` (Q1 a), OXPD2-114 can move; signer side (461); README `:40-43` (Q2)). **LAST LINE:** `READY B2960B-X419: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; `N` whole; `T` lines 360-440; `F` lines 60-100; `VA` lines 8-27; `X395K` Steps 1, 5-7, 9. 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound with a CELL-WATCH `step start` line) and 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single()` empty or `TimedOut`/`Answered`): RECORDED in a LOCAL whole run, never a STOP; a hosted red stays a STOP. No printer, Azure, deploy or human message; quarantine; no B-number or seat id in the repo; configured git identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `%h %ae | %ce`). **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 shape: (a) the Envelope's and Body's attribute values; (b) every attribute value, the Header's too; (c) a LIMIT line only (README not owned: STOP). Q2 Security `README.md:40-43`: (a) untouched, FOR RECORDS; (b) owned, one sentence after `:43`. Q3 gate: (a) G1 with an adversarial reader; (b) G2.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total; RULES): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL (OXPd `CLAUDE.md` line 7, C-56; claude-opus-5-5): ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____


READ-WHOLE-BY-TUESDAY: ____
