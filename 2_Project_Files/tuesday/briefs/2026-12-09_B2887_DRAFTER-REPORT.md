# B2887 drafter report: kit X395 v2 (B2887A, replaces B2883A)

Drafter B2887 for Tuesday s508, 2026-12-09, Datasec / OXPd_2 only. Two files written: the kit `2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md` (13846 B, 68 lines, 0 non-ASCII bytes by python, last line `READ-WHOLE-BY-TUESDAY: ____`, Stamp slots `____`) and this report. Nothing was compiled, run, pushed or launched; no project folder written; no git write verb; nobody messaged.
OXPd code read ONLY by `gh api .../contents/<path>?ref=f810c296e23d14b7ba1fe62abe6ab14302df091c` (project GH_CONFIG_DIR) into `/private/tmp/claude-501/s/884049724130/scratchpad/b2887/` (tree GET truncated False; all 95 `.cs` of SV and ST under `.../b2887/tree/`, 11:50:27). The lane files under `<project>/.tools/` were listed and one mutants JSON read for its suite shape (not code). Clocks from `date` in the reading command.

## 1. B2885 findings -> fix in the kit (line numbers of the new kit)

| B2885 | Finding | Fix (kit line) |
|---|---|---|
| F1 | Who decided: card's words do not say "authorization code from OUR link" | L4: Kam's 14:25:24 words verbatim, option 3 = B2810:16 row text, card b's label verbatim. See section 3: the card's "option 5" is row 5 (passkey), not this link. |
| F2 | Numbers | L21-23: 26 cells / 50 cases at BASE, DERIVED 47 (-3); L19 cookie = Lifetime seconds 1320; L36 Step 3 "change not -3: STOP question"; L45 `--total <S2's total>`. |
| F3 | mDeviceCodeStart under-listed reds; placement had no HttpContext | L17 anchor A1 in the ROUTES `StartAsync` (BASE :479, `context` in scope); L22 every proven-start cell pins `Entra.Starts` 0; L38 NEW text with full names; red list = all 23 non-KEEP cells. |
| F4 | mQrOtherLink: no `time` in `QrAsync`; C07 must compare bytes | L17 anchor A2; L39 NEW uses `context.RequestServices.GetRequiredService<TimeProvider>()`; L22 C07 link row compares PNG bytes as BASE :271. |
| F5 | mReplacedLive survives (lookup after replace) | L22 C11 takes `PhoneLink first = FindLink(LinkOf(<first binder>))` BEFORE the second start, asserts `State == Refused`, `IsLive` false; L17 anchor A4; L41 NEW `_ = _entries[own];`. |
| F6 | C26 vacuous | L23 C26 asserts `State == PhoneLinkState.Refused` (End :306-308 moves Matching to Refused), Refused drawn, binder cleared, Count 0; the link object is taken by `FindLink` before the page. |
| F7 | C09 crosses LinkLife | L22 C09 "expired links stay held: 503 at 33; comment 22 min". |
| F8 | 247 never-STOP vs Step 4 DIFFER | L42 "a DIFFER (a 247-shape red included): STOP question"; L54 247/204 RECORDED "in Steps 1, 3 and 5 only". |
| F9 | Prior-work rule fired on landed lanes | L34: LANDED = head in main (`compare` `ahead_by` 0) or a merged PR's head; recorded, not a STOP. |
| F10 | Other REFUSE lines | Unchanged; re-measured: `<lane>` absent 11:55:03; `x395` names in `<briefs>` 0 (control x396: 2). |
| F11 | Other live lanes | L27: X396 live (HB/, Hub tests), X394 stopped, X397 drafted (`contracts/oxpd2/generator/**`); all disjoint from the four owned paths. |
| F12 | Who else can call this | L13 host from config, never `Request.Host`; L50 stolen panel key can end a sign-in as at BASE; L47 FOR RECORDS to S2: `FindLink` returns ended links. |
| F13 | Outside the frame | L16 QR PNG is the one carrier, `ToString` named; L22 C10 "page body" (PNG is not a body); L50 a new holder with default `ToString`: STOP question; L47 request-path logging to S2. |
| F14 | "PR 269 may land" | L54 "PRs 269, 270 landed (Identity.Entra only)"; L3 WHY now MEASURED at f810c296. |
| F15 | INT-1 hold is not the seat's | L9 "Tuesday's hold, not your step ... (Tuesday's STATE). You deploy nothing." |
| F16 | Rule 7 literal vs S5(a) | L19 Max-Age = Lifetime in seconds; L22 C01 pins both the constant and 1320; L22/L23 C06, C25 use `PhoneLink.AwayLife`, not "10:00". S5(a) under FOR RECORDS (L47), NOT built. |
| F17 | Drafter ran no check | L1 "a failure traceable to this kit's wording is a STOP question, not yours to amend". |

## 2. Mutants (all OLD/NEW in `SV/Oxpd1/PanelPhoneSignIn.cs`; suite `server`, cells = the 27 `PanelPhoneSignInCellTests.*` labels)

MATCH semantics, read whole (`mutants_c3.py` 145 lines): `apply` refuses unless OLD occurs exactly once (:65-68); the run builds the suite project and runs its exe WHOLE, no selector, `TIMEOUT=600` (:121-126); a red is any `[FAIL]` line's `<Class>.<id>` label (:133-134, label regex :38); MATCH = built AND Total > 0 AND expected <= reds AND reds <= suite cells (:140). So an expected cell that stays green is DIFFER, and a red in ANY other class (247 included) is DIFFER.

| Mutant | OLD (anchor, frozen by Rule 6) | NEW | Compile reasoning (names at the site, f810c296) | Red set (DERIVED from the test code) |
|---|---|---|---|---|
| mDeviceCodeStart | A1 `        string caller = "device:" + device.Serial;` (BASE :479, count 1) | `        _ = await new global::Datasec.Suite.Identity.Entra.DeviceCode.DeviceCodeUserSignIn(context.RequestServices.GetRequiredService<HttpClient>(), context.RequestServices.GetRequiredService<global::Datasec.Suite.Identity.Entra.EntraOptions>(), context.RequestServices.GetRequiredService<TimeProvider>()).StartAsync(context.RequestAborted);` + newline + A1 | Site: routes `internal static async Task StartAsync(HttpContext context, ...)` (:471), still async after Rule 1 (other awaits stay). Ctor `public DeviceCodeUserSignIn(HttpClient http, EntraOptions options, TimeProvider? time = null, IDeviceCodeDelay? delay = null)` (DeviceCodeUserSignIn.cs:34), `public Task<DeviceCodePrompt> StartAsync(CancellationToken)` (:55); namespace `Datasec.Suite.Identity.Entra.DeviceCode` (:5). `HttpClient` unqualified compiles: ImplicitUsings true (Directory.Build.props) and ServerHost.cs uses it with no `using System.Net.Http` (:107). `GetRequiredService` used in this file without a using (:454). | 23: C01 C04 C06 C07 C08 C09 C10 C11 C12 C14 C15 C16 C17 C20 C21 C22 PD01 PD02 PD03 C23 C24 C25 C26. Why: the rig's HttpClient singleton (:1325) reaches `PhoneEntra`, which counts a start (:1122-1124) and answers 200; every cell with a proven, non-resumed phone POST then has Starts >= 1 against its frozen `Assert.Equal(0, rig.Entra.Starts)`. Green: C02 (existing entry only), C03 (routes only), C13 (400 before the route start), PD04 (503 before it). No other ST class names the phone path (grep -l over ST: this file only). |
| mQrOtherLink | A2 `string? link = context.Request.IsHttps ? phone.LinkOf(BinderOf(context)) : null;` | `string? link = context.Request.IsHttps && phone.LinkOf(BinderOf(context)) is not null ? PhoneLink.Create(context.RequestServices.GetRequiredService<TimeProvider>()).Link : null;` | Site: `QrAsync(HttpContext context, PanelPhoneSignIn phone)` (:545); `PhoneLink` same namespace `Datasec.Suite.Server.Oxpd1` (PhoneLink.cs:5), `Create` internal static (:163), `Link` internal string (:102); `TimeProvider` as at :480. | C07 (link row compares bytes), C24. Green: C04 (no/wrong/two binders: LinkOf null), C10 (QR headers only). |
| mAwayAtLinkLife | `started + PhoneLink.LinkLife + PhoneLink.AwayLife` (once, inside A3) | `started + PhoneLink.LinkLife` | Both params still used; `LinkLife`/`AwayLife` internal static (:70, :73); result type DateTimeOffset. | C25 only: at 5:15 `now >= start + 5:00`, so RenderLinkWaiting draws the refresh and no script (PhoneSignInPage.cs:262-265). C15 reads at the start's clock; C06 expired-away and C26 are not drawn through WaitEnd. |
| mReplacedLive | A4 `_entries[own].End();` (BASE :111, count 1) | `_ = _entries[own];` | Discard of an indexer value: valid C#; no analyzer in build (no EnforceCodeStyleInBuild). | C11 only: `first` (taken before the second start) stays Linked. Other replacing cells (C12, C20-C22, PD02) never read an old link. |

UNMEASURED: whether the whole Server exe finishes inside the tool's `TIMEOUT=600` (X356 and X358 ran a `server` suite through the same tool: precedent, not a measure).

## 3. Who decided (quoted, nothing added)

`decision_queue.sh show datasec-oxpd-security-defaults-530035-1208` (11:47:09): status ruled (Datasec/OXPd), `choice='b' ruled_ts=2026-12-08T21:00:14.036713+11:00`.
- Option b label: "Keep security defaults on, build a sign-in that passes them"
- Option b detail: "No tenant change. Tonight's test ends here; the phone sign-in is redesigned (your option 5 build path) and tested against security defaults later."

'option 5' / 'option 3' (`/usr/bin/grep -i` over daily_tuesday 2026-12-08, 2026-12-09 and briefs 2026-12-08_*, 9 hits):
- `0_Brain/daily_tuesday/2026-12-08.md:135`: "Kam 14:25:24, verbatim: "lets go with option 3 and 5.  Option 3 is immediate and 5 is added as a build path while we are testing the solution" (rows of the workshop page tuesday/briefs/2026-12-08_B2810_SIGNIN-OPTIONS.md: row 3 = QR to our one-time link, Microsoft's normal sign-in on the phone, Authenticator number match or passkey; row 5 = passkey cross-device with the printer requesting)".
- `B2810_SIGNIN-OPTIONS.md:16` row 3: "QR to our one-time link, then Microsoft's normal sign-in on the phone (Tuesday's position)"; `:18` row 5: "Passkey cross-device with the printer as the requesting device"; `:29` "Rows 5 and 6 are out for the M577 (cited above)."
- `daily_tuesday/2026-12-09.md:131` (s503): "card datasec-oxpd-security-defaults-530035-1208 = b (keep security defaults on, build a sign-in that passes them) already decides the direction; the read supports Kam's option 3 (12-08 14:25: QR to our link, Microsoft's normal sign-in on the phone)".

**For Tuesday:** the card's parenthesis "your option 5 build path" names row 5 (passkey), not the link. The link rests on Kam's 14:25:24 "Option 3 is immediate"; the card adds "keep defaults on". The kit writes exactly that (L4). If Tuesday reads the card differently, it is a stamp ruling.

## 4. Proposed sidecar lines (stamp_check on the final kit: 22 claims, 0 measured, 22 MISS; all measured at f810c296 by B2887, 11:55)
```
ee13e0f4 | B2887: gh api SV/Oxpd1/PanelPhoneSignIn.cs @f810c296, sed -n 90,91p -> "        DeviceCodeUserSignIn signIn = _signIn();" / "        DeviceCodePrompt prompt = await signIn.StartAsync(cancellationToken).ConfigureAwait(false);"
de08f21f | B2887: grep -rn 'class PanelSignInFull' SV @f810c296 -> SV/Oxpd1/PanelSignIn.cs:16 "internal sealed class PanelSignInFull : Exception"; thrown at PanelPhoneSignIn.cs:106, :208
4587df9c | B2887: PhoneLink.cs @f810c296 sed -n 163p -> "    internal static PhoneLink Create(TimeProvider time)"; PanelPhoneSignIn.cs:38 "private readonly TimeProvider _time;" (design literal: the seat's call)
28646fda | B2887: grep -c -F '        string caller = "device:" + device.Serial;' PanelPhoneSignIn.cs @f810c296 -> 1 (line 479)
f16325d2 | B2887: PanelPhoneSignIn.cs @f810c296 sed -n 471p -> "    internal static async Task StartAsync(HttpContext context, PanelPhoneSignIn phone, PanelDevice device)"
d5083c0e | B2887: same file sed -n 473p -> "        if (phone.Resumes(device.Serial, BinderOf(context)))"; :485 closes the TryTake block (:481-485)
d6c0d043 | B2887: grep -n -F 'Assert.Equal(0, rig.Entra.Starts)' ST/PanelPhoneSignInCellTests.cs @f810c296 -> 98, 480, 661, 700, 836 (C02 C13 C20 C21 PD04); design: the seat's AMEND text for the rest
bc4fc6a2 | design literal (C11 rewrite); FindLink in 0 of 95 SV/ST files @f810c296; nothing to print before the seat writes it
5d2e6fb8 | B2887: ST/PanelPhoneSignInCellTests.cs @f810c296 grep -n 'internal int Polls' -> 1098
9908521d | design (C26 assertion); PhoneLink.cs @f810c296 sed -n 306,308p -> "if (_state is PhoneLinkState.Linked or PhoneLinkState.Away or PhoneLinkState.Matching)" ... "_ = EndAs(PhoneLinkState.Refused);"
fc69ad3f | B2887 11:55:03: ls -d <project>/.tools/b2883a-x395 -> "No such file or directory"
32dc0774 | instruction to the seat (re-print by grep -n); WHY lines re-printed by B2887 at f810c296 (report section 4, lines above)
b4e05a3b | B2887: grep -rl -w LinkOf over the 95 SV/ST .cs @f810c296 -> tests/Datasec.Suite.Server.Tests/CellWatch.cs only (Step 2 names the seam the seat adds)
55b9b320 | B2887: grep -rl -w FindLink over the 95 .cs @f810c296 -> 0 files; control -w TrySpend -> ST/PhoneLinkCellTests.cs, SV/Oxpd1/PhoneLink.cs
0dbd89ce | B2887: grep -c -w Start PanelPhoneSignIn.cs @f810c296 -> 0 (control -w StartAsync -> 6)
d4303e10 | B2887: grep -rn -F 'started + PhoneLink.LinkLife' over the 95 .cs @f810c296 -> 0 (the seat writes it once, in A3)
b5225e46 | template wording from X391/X393 Step 7 (identity rule); no literal output
393d8b0e | as b5225e46
362d1c39 | as b5225e46
203c1aca | design (FOR RECORDS to S2): PhoneLink.cs @f810c296 :173-192 Find returns the last equal link, no state check
c4381e2b | B2887: HB/PhoneLinkPage.cs @f810c296 sed -n 80p -> "    public const string PathPrefix = "/p/";"; request-path logging UNMEASURED (B2885 F13)
d94994b6 | B2887: grep -c -i TrySpend SV/Oxpd1/PhoneLink.cs @f810c296 -> 2 (definition :198)
```
Ids from the final kit (13846 B). Any kit edit at the stamp: recompute first.

## 5. Proposed Stamp values (Tuesday prints every clock with `date` in the filling command)
- **(S1)** Tuesday s508, `<date>`. Kit read whole (Read tool, 68 lines). Who decided: L4 as written (section 3 of this report). B2885's 17 findings are fixed in the kit text (this report section 1). Re-printed at f810c296 by B2885 section 1 and B2887 section 4. Sidecar 22 of 22.
- **(S2)** BASE main f810c296e23d14b7ba1fe62abe6ab14302df091c (tree 0ddbcf26 = X393 head 71265916's, whole run total 5949, RULES 1172 files). Hosted `--total` = 5949 - 3 = **5946** if X395 lands alone on f810c296; **5947** if X396 lands first (5950 - 3). `--rules 1172` unless Step 5 prints otherwise.
- **(S3)** tmux list-panes at the stamp; allowed plain shells by title as X396's S3; one OXPd heavy slot via heavy.py, shared with X396.
- **(S4)** Q1 a (Tuesday keeps the INT-1 deploy hold in STATE until S4 lands); Q2 a (1320 s, the Lifetime); Q3 a; Q4 a. (B2885's recommendations.)
- **(S5)** claude-opus-5-5, level opus (row C3, `fleet/specs/model-routing.md:93`).
- **(S6)** shasum at the stamp; B2885 11:42 = X396's S6: clone.py 6dc83945..., heavy.py df9add82..., hosted3.py 969fe376..., mutants_c3.py 08e43be7..., words.py 1863886b... (full values B2885 section 5).
- **(S7)** start at launch; push within 90 min; READY within 120; stop at 165 (HANDOVER if not READY).
- **READ-WHOLE-BY-TUESDAY:** DONE only after the stamped kit is read whole; then `wc -c` not 0 and `tail -n 1` this line.

## 6. Launch line (form of B2882 D9; after the stamp, queued)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X395 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md'"`

## 7. Deviations and limits
- D1 Size 13846 B, over the 10-12 KB aim (old kit 11719 B). The growth is the four frozen anchors and the mutants' exact OLD/NEW text, which the commission requires; no split (B2885 section 6: a split leaves main red).
- D2 Lane, branch and `heads/b2883a` refuse check keep the B2883A names (no clash: lane absent, refs 0 per B2885 11:37); STATUS, HANDOVER, PROGRESS, READY and mutant owner use B2887A.
- D3 The kit now freezes four anchor texts and the names `Start`, `LinkOf`, `FindLink`, `WaitEnd`, `StartedAt` so that each mutant compiles as written. These are design choices for Tuesday's stamp.
- D4 Every red set is DERIVED from the BASE test code plus the kit's frozen cell text; nothing was built.

DRAFTER B2887: DONE
