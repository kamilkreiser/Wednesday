# VERDICT X457 reader A (B3044, G1 round 1), OXPd_2 branch b3035c/x457-oxpd-agents-follow-ups at 45c48268

Started 12:23:01 AEDT, written 12:25:05 AEDT (both printed by `date`). Read only: clone by `git --no-optional-locks` read verbs; GitHub by `gh api -X GET` under the project's GH_CONFIG_DIR; no dotnet run by this reader (every test figure below marked RELAYED is the seat's, from its STATUS and its lane logs).

## Subject, re-read by GET
- `branches/main` = 1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f; `branches/b3035c/x457-oxpd-agents-follow-ups` = 45c48268537becfd7e1d7917e432d8be31b9df68.
- `compare/1b9ae8c5...45c48268`: status ahead, ahead_by 1, behind_by 0; 5 files, all `modified`: AE (+4 -1), CR (+5 -3), SR (+2 -0), AT (+31 -0), AF (+6 -2). Equal to `gate/owned_x457.txt` (same 5 paths).
- Clone HEAD 45c48268537becfd7e1d7917e432d8be31b9df68; `log --oneline` 45c4826 on 1b9ae8c (one parent); `diff --stat` the same 5 files, 48+ 6-.
- Open PRs: 0.

## 1. Diff against RULES 1-5, T1-T9, R1-R2, C1-C5, N25, M1-M7 (by program, scratch script comparing kit labels to `diff -U0`)
- AF added == [T4, T5, T6, T7, T8, T9]: True; removed only BASE AF:121 and AF:127. Rule 2 met.
- AT added == ['', N25 verbatim]: True; removed none; the class `}` is the last line (file 681 lines). Rule 3 met.
- SR added == [R1, R2]: True, now SR:44-45; SR:46 `A reply is refused alike` follows unchanged. Rule 4 met.
- CR added == [C1..C5], removed 3 (BASE CR:7-9); CR:6 unchanged, ends `Later slices`. Rule 5 met.
- AE: removed exactly BASE AE:112; added T3 at AE:115, and T1, T2 plus one blank. The program's strict list compare said False only because git aligns the new blank line after T2 (hunk `@@ -30,0 +31,3`) rather than before T1; the resulting file is AE:29 `bound`, AE:30 blank, AE:31 T1, AE:32 T2, AE:33 blank, AE:34 the constructor summary: byte-for-byte the text Rule 1 produces. Rule 1 met.
- Commit message == M1, blank, M2-M7: True (author and committer the repo's configured identity).
- No change the kit did not name: none found.

## 2. Every changed comment and README sentence is true at 45c48268
- AE:31 (T1) "internal, so only this assembly and its tests set it": TRUE. AE:32 is `internal ... { get; init; }`; the Agents csproj line 3 is the only `InternalsVisibleTo`, naming `Datasec.Suite.Adapters.Oxpd1.Agents.Tests`. Default is `Oxpd1AuthenticationAgentEndpoint.Parse` (`Oxpd1AuthenticationAgent.cs:424`, `internal static XDocument? Parse(byte[] body)`), the same call BASE AE:112 made. The class summary AE:10-13 ("... the signature ... (401); the parse; ...") stays true: AE:96-113 signature block, AE:115 parse.
- SR:44-45 (483): TRUE against `Oxpd1SoapBodyNormaliser.cs`. SN:69 `Holds(root) || Holds(bodies[0]) || HoldsXmlnsOutsideNames(bodies[0])`; `Holds` on an XmlElement reads each attribute's Value (SN:131-140), the same `Holds` the Body walk uses (SN:96) = "read the same way"; `HasXmlns` is `Contains("xmlns", OrdinalIgnoreCase)` (SN:146) = "in any case"; the reason matches the summary SN:32-34 ("InnerXml can write a declaration those two carry into the Body's text") and SN:74 (`bodies[0].InnerXml`).
- CR:7-11 (196 README part): TRUE against the four files.
  - `src/Datasec.Suite.Server/Oxpd1/SecretStoreCallbackHashStore.cs:16` `internal sealed class SecretStoreCallbackHashStore : IOxpd1CallbackHashStore`, summary lines 8-9 "bound to the host's secret store" = "the store over the server's secret store ... in the server".
  - `src/Datasec.Suite.Server/ServerHost.cs:107` `new Oxpd1CheckedAgentEndpoint(` (and :102 builds the credentials over `SecretStoreCallbackHashStore`) = "the host's wiring of the checked endpoint (`ServerHost`)".
  - `src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs:41` class; summary lines 36-40 "the credential is issued ... carried by a copy of the caller's agent record as its network credential" = "writes the issued credential into the device's agent record ... in the onboarding module".
  - `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs:123` `if (!credentials.TryVerify(authorization, out string device))` = "the same check in front of the accessories callback".
  - "(see Limits)": CR:37 `## Limits` exists.

## 3. N25 and its mutants
- N25(False): seam on, `Verifies=false`, body `not xml <`. `TestSignature.TryVerify` adds "verify" and returns false, `&&` short-circuits the bind (AE:101-102), AE:111 returns Refused: Calls == ["verify"], 401, the Refused body, no handler. N25(True): TryVerify "verify", IsDeviceClient "bind" (ClientOfDevice set to ClientA), the parse seam "parse", the reply signer "sign": ["verify", "bind", "parse", "sign"], 200, Fallback once. The expected call lists are right, and the list is the seam's own `Calls` (AF:81), so the order is one assertion.
- RELAYED from STATUS and confirmed in the lane logs (`logs/r3-*.log`, read only): red-first (T3 out) = N25(True) only, Expected "parse" Actual "sign". **mHoist** (T3 moved to just after `byte[] envelope = ...`, i.e. the parse above `if (signature.On)`) = the mutant that moves the parse above the signature block: reds N25(False) AND N25(True), Expected "verify" Actual "parse" in both. mDirect (BASE's static call back) = N25(True) only. Green: ActionEndpointTests 84 failed 0; Agents.Tests 381 -> 383 failed 0, 0 warnings. Measured by the seat at e4f7ee50, 03e90567 and 1b9ae8c5.
- N25(False) is exactly BACKLOG 456's fix shape: malformed body, seam on, verify failing, asserts 401 and that the parse was never reached; mHoist is the order-swap mutant.

## 4. BACKLOG items (BACKLOG.md lines 3651, 3892, 1535)
- **456 MET.** Its words: "a cell that sends a malformed body with the seam on and verify failing, and asserts 401 and that the parse was never reached; a mutant that swaps the order"; and the 12-10 note: "no cell can see the parse, a static call with no seam ... Fix shape added by the gate: a parse seam or a counter the cell can read". N25(False) + the internal Parser seam (AE:32, AE:115) + mHoist red meet each clause.
- **483 MET.** Its words: "this item stays open until the README names the Envelope and Body attribute values"; fix shape "one sentence after line 43: an Envelope or Body element whose own attribute value holds `xmlns`, in any case, is refused, since InnerXml can carry a declaration those two hold into the Body's text". SR:44-45 say exactly that.
- **196 STAYS OPEN; README part met.** The README no longer says the four slices are still to come. Its other points stay open, in its words: "whether its lookup costs the same for a known and an unknown key", "the caller's key bound to the call's server context id", "the device run that measures what the M577 sends" (CR:10-11 keeps the device run owed). For records: 196's 11-30 Evidence still says "the credential written into the device's agent record, the same check in front of the accessories callback ... stay owed"; at 45c48268 both exist (paths in 2), so the records pass may narrow it.

## The seat's three open points (rulings)
1. **AT:11 "(N01 to N24)" with N25 present: MINOR** (stale count in a class summary; no claim about behaviour is false). The seat was right not to touch it: kit Rule 3 froze AT but the cell. Owed to the next lane that owns AT, or a one-word change Tuesday may fold into a later words lane; record it.
2. **The `cd` in one Step 1 grep: INFO, no effect.** It was a read-only grep of the seat's own clone; the same WHY lines were re-printed by absolute path at both moved mains (03e90567, 1b9ae8c5) and match, and this reader re-measured every WHY line it relies on at 45c48268 above.
3. **BASE run: CONSISTENT.** `actions/runs/48685603997` GET: name ci, event push, head_branch main, head_sha 1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f, attempt 1, success. Its job logs by GET (this reader, not relayed): linux 149647411397 `total: 6290` x2, skipped 4, failed 0, GUARD clean (48 files); windows 149647411884 `total: 6290` x2, skipped 21, failed 0, GUARD clean (49 files); rules 149647411915 `RULES: clean (1217 files)`, `UNIT-TEST FLOOR: ran 168, floor 168`. Head run 48687745075 (push, branch, head_sha 45c48268, attempt 1, success), job logs by GET: linux/windows `total: 6292` x2 each = 6290 + 2 (N25's two rows), skipped 4/21, guards 48/49; rules `RULES: clean (1217 files)`, unit 168/168. Rules 1217 equal is what 0 added files (5 M, 0 A) predicts. Check-runs on 45c48268: rules, secret-scan, windows, linux all completed success (4 only; CodeQL runs on the PR). The seat's hosted3 FAIL rows for main were only the placeholder total 6286 it passed; every other row OK.

## Findings
- F1 Minor: `ActionEndpointTests.cs:11` class summary says "(N01 to N24)"; N25 now exists (AT:651-680). Stale text, kit-frozen.
- F2 Info: the `cd` slip (point 2), no effect on any result.
- F3 Info: git aligns AE's added blank after T2; the file equals Rule 1's text.
- F4 Info: `Parser` is `init`, so it is set only at construction and only from this assembly or Agents.Tests (csproj:3); the host's call (`ActionRoute.cs`) sets nothing and keeps the strict parse. (Reader B owns the adversarial side.)
- F5 Info (records): BACKLOG 196's 11-30 Evidence lists two points as owed that now exist at 45c48268.

No Blocker, no Major.

## PR BODY

Agents: a cell pins that the action parse follows the signature; two READMEs catch up

What changed
- src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs: the action endpoint parses through an internal init-only Parser property whose default is the same strict Oxpd1AuthenticationAgentEndpoint.Parse it called before. The host's constructor call is unchanged and keeps that default; only this assembly and its test assembly (the one InternalsVisibleTo) can set it. No behaviour changes: the signature check still runs before the parse.
- tests/.../Action/ActionFakes.cs: the test rig takes an optional parser and passes it to the endpoint (the strict parse when none is given).
- tests/.../Action/ActionEndpointTests.cs: new cell N25 (2 rows). With the signature seam on, the parse logs into the seam's own call list. Verify passes: the calls are verify, bind, parse, sign and the reply is 200. Verify fails on a body that is not XML: the reply is 401 with the fixed refusal, the calls are verify only (the parse never ran), and no handler is asked.
- src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md: two lines name the Envelope's and the Body's own attribute values, which the normaliser also refuses when they hold xmlns in any case.
- src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md: the later slices the README said were still to come are named where they landed (SecretStoreCallbackHashStore, ServerHost, Oxpd1CredentialedOnboarding, Accessories/Oxpd1CheckedAccessoriesEndpoint); the device run stays owed.

Cells
- Agents.Tests 381 to 383 (+2, N25 False and True), failed 0, 0 warnings (measured locally by the lane).

Mutants (measured locally by the lane, each applied alone and undone)
- Red first, the endpoint still calling the static parse: N25(True) only red (expected parse, got sign).
- Parse moved above the signature block: N25(False) and N25(True) red (expected verify, got parse).
- Static parse call restored: N25(True) only red.

Hosted (ci run 48687745075 on 45c48268, attempt 1)
- linux, windows, secret-scan, rules: success. Tests total 6292 on linux and windows (main 1b9ae8c5: 6290, plus 2), skipped 4 linux and 21 windows, failed 0; guards clean over 48 and 49 files; rules clean over 1217 files; unit tests 168, floor 168.

NOT RUN
- No device, tenant, Azure or HP contact; no local whole-solution run (the hosted run is the whole run). CodeQL runs on this pull request.

Records
- Backlog 456 met (N25 sees the parse; the parse-hoist mutant reds it). Backlog 483 met (Security README names the Envelope and Body attribute values). Backlog 196 README part met; its other points stay open. The test class summary still says N01 to N24 (now N25): left for a later lane.

VERDICT B3044A: GO
