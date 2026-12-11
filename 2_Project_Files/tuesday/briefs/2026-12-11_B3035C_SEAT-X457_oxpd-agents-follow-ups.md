From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X457 (kit B3035C, Lane A2): BACKLOG 456, 483, 196 (README part).** One commit, gate **G1**. Drafter built nothing (no lock, no build): a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3035C at bb19c12c, by `gh api -X GET` raw contents and the tarball of that sha)
`AE` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`, `AF` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionFakes.cs`, `AT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs`, `SR` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md`, `CR` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md`; READ ONLY: `AA` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs`, `SN` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`, `AS` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionSeamFaultTests.cs`.
- **456** The signature block is `AE:93-110`; the parse is `AE:112`, a static call `Oxpd1AuthenticationAgentEndpoint.Parse(envelope)` (`AA:424`, `internal static XDocument? Parse(byte[] body)`). N13 (`AT:427`) and N24 (`AT:634`) pin the 401 and `seam.Calls == ["verify"]`; no cell can see the parse, so a mutant moving only the parse above the signature block keeps every cell green. Fix: an internal parse property the cells can wrap, and a cell that logs the parse into the seam's own call list. `InternalsVisibleTo` of the Agents csproj names only `Datasec.Suite.Adapters.Oxpd1.Agents.Tests`: no other assembly can set it. The host's one constructor call (`src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:39`) is untouched and keeps the default.
- **483** `SR:40-43` name only the Body's nodes; the code also refuses an Envelope or Body element whose own attribute value holds `xmlns` (`SN:69` `Holds(root) || Holds(bodies[0])`, summary `SN:32-34`). Two README lines after `SR:43`.
- **196** `CR:6-9` say "Later slices bring" the store over the server's secret store, the host's wiring, the registration that writes the credential, and the accessories check. All four exist at bb19c12c: `src/Datasec.Suite.Server/Oxpd1/SecretStoreCallbackHashStore.cs`, `src/Datasec.Suite.Server/ServerHost.cs:107` (`new Oxpd1CheckedAgentEndpoint(`), `src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs`, `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs:123` (`credentials.TryVerify`). `CR:7-9` become five lines. Item 196 stays open for its other points (records' call).

## RULES (CLOSED; else a STOP question)
1. **AE** (BASE line numbers): after `AE:29` (`private readonly TimeSpan bound;`) a blank line, T1, T2. `AE:112` becomes T3. Nothing else in `AE`.
2. **AF**: T4 after `AF:2` (`using System.Text;`). `AF:121` becomes T5. `AF:127` becomes T6-T9. Nothing else.
3. **AT**: after N24's closing `    }` (`AT:649`; `AT:650` is the class's `}`) a blank line, then the cell N25 (CELLS) verbatim; the class's `}` stays the last line.
4. **SR**: R1, R2 inserted after `SR:43`; `SR:44` (`  A reply is refused alike: ...`) follows them unchanged.
5. **CR**: `CR:7-9` replaced by C1-C5; `CR:6` unchanged (it ends `Later slices`).
```
T1     /// <summary>The strict parse of the bytes read; internal, so only this assembly and its tests set it.</summary>
T2     internal Func<byte[], XDocument?> Parser { get; init; } = Oxpd1AuthenticationAgentEndpoint.Parse;
T3         XElement? root = Parser(envelope)?.Root;
T4 using System.Xml.Linq;
T5     internal ActionRig(Oxpd1ActionDispatch? dispatch = null, IOxpd1ActionSignature? signature = null, TimeSpan? bound = null, Func<byte[], XDocument?>? parser = null)
T6         Endpoint = new Oxpd1ActionEndpoint(Credentials, signature ?? new Oxpd1ActionSignatureOff(), Dispatch, bound ?? TimeSpan.FromSeconds(4))
T7         {
T8             Parser = parser ?? Oxpd1AuthenticationAgentEndpoint.Parse,
T9         };
R1   The Envelope's own attribute values and the Body's own are read the same way: one that holds `xmlns`, in any case,
R2   is refused, since the Body's InnerXml can carry a declaration either element holds into the Body's text.
C1 bring: the store over the server's secret store (`SecretStoreCallbackHashStore` in the server), the host's wiring of
C2 the checked endpoint (`ServerHost`), the registration that writes the issued credential into the device's agent record
C3 (`Oxpd1CredentialedOnboarding` in the onboarding module) and the same check in front of the accessories callback
C4 (`Accessories/Oxpd1CheckedAccessoriesEndpoint`), each landed in its own module; no device run has yet measured what a
C5 device sends (see Limits).
M1 Agents: a cell pins that the action parse follows the signature; two READMEs catch up
M2 The action endpoint parses through an internal Parser property (the strict
M3 parse by default), so cell N25 sees when the parse runs: with the signature
M4 seam on, it runs after verify and bind, and never for a refused signature.
M5 The Security README names the Envelope's and the Body's own attribute values;
M6 the Callbacks README names the later slices that have landed. Backlog 456,
M7 483, and 196 in part.
```
Each label is followed by ONE space; the text after it is the line, leading spaces included. Added lines: max 166 characters in C# (`AF` already holds longer), README lines at most 118.

## CELLS AND PREDICTION
**N25** (`AT`, after N24), verbatim:
```
    [Theory]
    [InlineData(false)]
    [InlineData(true)]
    public async Task N25_with_the_seam_on_the_parse_runs_only_after_the_signature_is_verified_and_bound(bool verifies)
    {
        TestSignature seam = new() { Verifies = verifies };
        seam.ClientOfDevice[ActionSynthetic.DeviceKey] = ActionSynthetic.ClientA;
        ActionRig rig = new(signature: seam, parser: body =>
        {
            seam.Calls.Add("parse");
            return Oxpd1AuthenticationAgentEndpoint.Parse(body);
        });
        byte[] call = verifies ? Encoding.UTF8.GetBytes(ActionSynthetic.Triggered()) : Encoding.ASCII.GetBytes("not xml <");

        Oxpd1ActionReply reply = await rig.CallAsync(call, rig.Device);

        if (verifies)
        {
            Assert.Equal(200, reply.Status);
            Assert.Equal(new[] { "verify", "bind", "parse", "sign" }, seam.Calls);
            Assert.Single(rig.Fallback.Seen);
        }
        else
        {
            Assert.Equal(401, reply.Status);
            Assert.Equal(Oxpd1ActionEndpoint.Refused().Body, reply.Body);
            Assert.Equal(new[] { "verify" }, seam.Calls);
            Assert.Empty(rig.Fallback.Seen);
        }
    }
```
Red-first (Rules 1-3 with `AE:112` as BASE, i.e. T1, T2, T4-T9 and N25 in, T3 not): **red = N25(True) only** (the default parse never logs); N25(False) green.
Mutants (each applied alone, compiled, run, undone, `git diff --quiet` on the file after):
- **mHoist**: T3 deleted from its place and inserted after the line `        byte[] envelope = buffer.AsSpan(0, read).ToArray();` (the parse above `if (signature.On)`). Reds **N25(False), N25(True)** exactly.
- **mDirect**: T3 back to BASE's `        XElement? root = Oxpd1AuthenticationAgentEndpoint.Parse(envelope)?.Root;`. Red **N25(True)** only.
Census (drafter, whole `tests/` at bb19c12c): a seam's `Calls` is asserted in `AT` (lines 439, 458, 646), `AS` (32, 47, 62, 76, 90, 106) and `ActionPayloadWriteTests.cs` (63, and 79 as `controlSeam.Calls`); the literal `"parse"` is in 0 files of `tests/` (control `"verify"` 4 files), and no existing cell passes a parser, so the default parse writes nothing to any of them; `typeof(Oxpd1ActionEndpoint)` 0 lines in `tests/` (control `GetProperties(` 21 lines). Any other red: STOP q. Agents.Tests **+2** (PREDICTED, unmeasured: the drafter ran no test); tracked files +0 (5 `M`, 0 `A`).
Selector: the class line is `public class ActionEndpointTests` (`AT:15`, not partial) in namespace `Datasec.Suite.Adapters.Oxpd1.Agents.Tests.Action`; a filtered run names that full class (xUnit v3 on Microsoft.Testing.Platform, `global.json` test runner) and prints its Total line; **a Total of 0 is a STOP**. The filter's flag form is UNMEASURED by the drafter: print the help of the built test exe first.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3035c-x457`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3035c/x457-oxpd-agents-follow-ups` (push only it); launch name `Datasec/OXPd2-X457`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404, printed at drafting), `DOTNET_ROOT` its folder, first on `PATH`.
**OWNED PATHS** (`<lane>/gate/owned_x457.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `AE`, `AF`, `AT`, `SR`, `CR`. **Any other: STOP.**
**PARTITION** (breach = STOP), both sides. This seat owns the 5 above and nothing else. **STOP list, the other four lanes' paths (sweep B3034):** PH `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink,PhoneLinkRoutes}.cs`, `src/Datasec.Suite.Server/README.md`, `src/Datasec.Suite.Panel/{PanelAssets.cs,PanelStyle.cs,README.md}`, `src/Datasec.Suite.Panel/Hub/**`, `tests/Datasec.Suite.Panel.Hub.Tests/**`, `tests/Datasec.Suite.Panel.Tests/{ShellFrameTests.cs,PlaybookStyleTests.cs}`, `tests/Datasec.Suite.Server.Tests/{PanelPhone*,PhoneLink*}.cs`; PA `src/Datasec.Suite.Panel/Apps/{Teams,SharePoint,Mailflow,OneDrive,Common}/**`, `src/Datasec.Suite.Panel/States/StateAction.cs`, `tests/Datasec.Suite.Panel.{Teams,SharePoint,Mailflow,OneDrive}.Tests/**`; F `build/{release_guard,repo_rules,squash_scan}.py`, `build/tests/**`, `.github/workflows/ci.yml`; R `<project>/BACKLOG.md`, `<project>/1_Project_Definition/CLARIFICATIONS.md`, `<project>/SETUP_RUNBOOK.md`, Briefs STATUS files but this seat's. Also NOT this seat's: `src/Datasec.Suite.Adapters.Oxpd1/README.md` (item 270 is out of this kit) and every `src/Datasec.Suite.Server/**` file (`ActionRoute.cs` included). 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3035c` not 0 (control `heads/b3030a` 1 at drafting); dotnet not 10.0.404; an `x457` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not AE `87b03a3183`, AF `ff6bb81104`, AT `1217797204`, SR `5cb522a89d`, CR `bc87063c7a` (a moved READ ONLY file is no refuse: re-print its WHY lines and the census).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3035C_X457_STATUS.md`: `PROGRESS B3035C-X457: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`, the clock printed by `date` in the same command.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x457.txt` (M1, a blank line, M2-M7, each without its label, LF, final newline; sha256 begins `79711fc4149bc841`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's lines with `grep -n` (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`): build, then the Agents.Tests project whole; print its Total; 0: STOP.
2. **Compile the frozen texts first**: apply Rules 1-5, build once; then each mutant's NEW text once (one at a time, undone after). A compile error is a STOP q, never a seat's own fix.
3. **Tests first.** Undo T3 only (BASE's `AE:112`), run `ActionEndpointTests` filtered: red as predicted, else STOP. Re-apply T3: Failed 0; Agents.Tests Total = Step 1's + 2; 0 warnings. Then mHoist, mDirect: reds as predicted.
4. **Chain:** `git add` the 5; OWNED PATHS by program (plant `src/Datasec.Suite.Adapters.Oxpd1/README.md` in a scratch list: it fires; quarantine); lock files equal BASE; Agents.Tests whole run Failed 0; `python3 -I build/repo_rules.py .` clean at S2's count. No local whole-solution run (hosted CI is the whole run).
5. **CHECKS:** `words.py` on the message file and the added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X457_` fires); non-ASCII added bytes 0; README added lines at most 120 characters (awk).
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`, equal to the repo's `user.email`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+2> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved** (PH, PA, F may land first; their paths are disjoint): rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 2, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3035C_X457_HANDOVER.md`, last line `HANDOVER B3035C-X457: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device); FOR RECORDS at `<sha40>`: 456 met (cell N25 sees the parse; mHoist reds it); 483 met (`SR` names the Envelope and Body attribute values); 196 README part met (`CR:7-11`), its other points untouched. **LAST LINE:** `READY B3035C-X457: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md` (12166 B). `awk` ranges at BASE: `AE` 1-125, `AF` 1-157, `AT` 1-25, 420-470, 630-650, `AS` 1-110, `SR` 30-55, `CR` 1-53, `SN` 25-82, `AA` 418-456 (about 40 KB with CLAUDE.md, the drafter's estimate). HEAVY: every dotnet job queues in `heavy.py` (2 slots; PH holds one), never a STOP. No device, tenant, Azure, HP or human message; no Jira write; quarantine, never delete; no seat id in repo or history.md. **No history.md entry, even at wrap: STATUS only.** This seat builds no route wiring and nothing HP-facing; `Parser` is internal (test assembly only).

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. A whole run is not asked; if one is run anyway, the two known local classes (247: a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; 204: a red alone of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04` with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED, not a STOP; every hosted red stays a STOP. Q2 the `??` with a method group in T8 does not compile: (a) STOP q; (b) none. Q3 an analyzer warning on T2: (a) STOP q naming it; (b) suppress.

## Stamp
- (S1) STAMP: 11:03 by Tuesday s546 (16-item checklist run). Main MOVED after drafting: PR 299 (lane F, X458) LANDED, main = e4f7ee50e4b795ec791e9f508ab205379f5f7a85 (one parent bb19c12c; files ci.yml, build/release_guard.py, build/tests/test_release_guard.py by compare GET): read 'F may land first' as LANDED (disjoint). The 5 BASE blobs re-read at e4f7ee50 by contents GET (and git hash-object for SR, CR) EQUAL the REFUSE list. WHY lines printed at e4f7ee50 and match: AE:27-31 (29 = bound), AE:90-113 (signature block 93-110, parse 112), AA:424, AF:1-3 and 119-128 (121 ctor, 127 Endpoint), AT:15, 427 (N13), 634 (N24), 644-650 (649 '    }', 650 '}'), SR:39-45 (44 = 'A reply is refused alike'), SN:32-34 and 69 (at e4f7ee50 line 69 reads 'Holds(root) || Holds(bodies[0]) || HoldsXmlnsOutsideNames(bodies[0])': the kit's quote is its prefix), CR:5-10 (6 ends 'Later slices', 7-9 replaced), ServerHost.cs:107, ActionRoute.cs:39, Oxpd1CheckedAccessoriesEndpoint.cs:123; SecretStoreCallbackHashStore.cs and Oxpd1CredentialedOnboarding.cs exist (contents GET size 2183, 12445). LIVE lanes now: X459 (heavy; Server/Panel paths) and X460 (Panel/Apps/UniversalPrint): their owned lists by program share 0 paths with this seat's 5 (control PanelAssets.cs fired); both are STOPs for this seat under OWNED PATHS (exactly 5, any other STOP). The drafter compiled and ran nothing: every check is NEVER RUN on a real output, so a failure traceable to this kit's own wording is STOPPED: NEEDS TUESDAY, not the seat's to amend.
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): e4f7ee50e4b795ec791e9f508ab205379f5f7a85; T 6285; guards linux 48, windows 49; skipped linux 4, windows 21; unit 168 floor 168; rules 1217. Source: hosted3.out of X458 at 991c881b (run 48672774325, HOSTED PASS), whose tree 0eafb8107e52 EQUALS main e4f7ee50's tree (git/commits GET, both). So --total 6287 at this BASE (T+2).
- (S3) PANES AND SLOT: Read by Tuesday s546 (tmux list-panes): %0 tuesday; %2239 Datasec/OXPd2-X459 (LIVE, heavy); %2242 Datasec/OXPd2-X460 (LIVE, light); %1519, %1520, %2240, %2241 harness sleepers (start command decodes to cd TUESDAY; while :; do sleep ...): allowed, none refuses. This lane is LIGHT; its dotnet jobs queue in heavy.py (2 slots), never a STOP.
- (S4) Q-ANSWERS: Q1 (a) STOP q. Q2 (a) STOP q. Q3 (a) STOP q naming it. Drafter's report: Q1 (a) 270 is OUT (its open note needs a device capture); Q2 (a) keep the 196 README part; Q4 (a) 15.3 KB accepted. All Tuesday's calls.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json levels.opus), BRIEF_SEAT_LEVEL=opus -- model-routing.md C3 security-surface build (signature-before-parse order), Opus -- P1 -- gauge 7d 67% (usage_gate at 11:00:44).
- (S6) TOOLS-SHA (`<src>` files): sha256 prefixes printed by Tuesday s546 (shasum -a 256 <src>/*.py): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421. Equal means the first 16 hex characters equal.
- (S7) HARD-STOP (start, push-by, READY-by, stop): start 11:03; push-by 12:33; READY-by 13:33; stop 14:03 (HANDOVER per THE WORK 7 if not READY).

READ-WHOLE-BY-TUESDAY: DONE
