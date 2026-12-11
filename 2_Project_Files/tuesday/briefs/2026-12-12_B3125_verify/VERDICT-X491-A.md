# VERDICT X491 Reader A (B3125), read by GET at fea54746b462565d4bd11b02b648c567773984d4, clock from `date` at start: Sat 12 Dec 2026 03:25 AEDT

## Subject (re-read by GET, GH_CONFIG_DIR of the project)
- matching-refs heads/b3114a: exactly `refs/heads/b3114a/x491-oxpd-t1-texts` at fea54746b462565d4bd11b02b648c567773984d4.
- compare fc48e96c...fea54746: ahead 1, behind 0, 5 files: Oxpd1Security.cs +1 -1; ICardBlobCodec.cs +8 -3; Identity/README.md +15 -14; OwnedAccessoryRegistrationTests.cs +2 -1; PhoneBadgePolicyTests.cs +4 -1. Equal to gate/owned_x491.txt (5 lines, same paths, read by cat).
- check-runs: secret-scan, windows, rules, linux: completed success.
- Whole diff printed and read (the five patches, in full).
- No file named `*B3114A*ANSWER*` exists in briefs/ (ls): nothing amends the kit.

## Central questions
1. Code tokens (two src files): NONE changed. Oxpd1Security.cs: one `///` line. ICardBlobCodec.cs: `///` lines only; `string Blob(string cardId, string? mail);` and `string SearchPrefix(...)` lines are unchanged context. Test files: `///` lines only. IRM: text move plus SPEC 3.  No Blocker.
2. Text vs code at fea54746 (raw GET), each new text beside what it describes:
   - SEC "a client id, and a secret that HP takes on a register and never gives back": security.xsd:81 under clientSecret (:76) "This is a write only property ... a Get will not return a value"; clientId (:63-75) has no such line. Oxpd1Security.cs:52 "written into a sent register only, never into a shown one". TRUE.
   - CBC "the library's own maker, WorkpathCardBlobCodec, reads it from an ICardKeySource the host hands in, once per call": WorkpathCardBlobCodec.cs:13-14 "read from the ICardKeySource once per call and cleared"; :33-41 ctor takes the source; ICardKeySource.cs "asks for it once per call". "the store takes any maker it is handed": CsaStore holds `_codec` as ICardBlobCodec (:309). TRUE.
   - CBC Blob summary "refuses a null or empty mail with an ArgumentException": WorkpathCardBlobCodec.cs:80-83 `if (string.IsNullOrEmpty(mail)) throw new ArgumentException(MailMessage, nameof(mail));`. "the store reads any throw of a maker as CodecFailed": CsaStore.cs:309-314 `try { blob = _codec.Blob(cardId, mail); } catch (Exception) { throw new CsaStoreException(CsaFailure.CodecFailed); }`. TRUE.
   - IRM 510 "reads the key from an ICardKeySource the host hands in, once per call, and keeps no key": WorkpathCardBlobCodec.cs:14, :35; IRM own blob-maker paragraph (README:54-59) "It keeps the source and nothing else: no key". "(below)" resolves: `## The card blob maker` follows. TRUE.
   - IRM 512: the "Every call returns..." paragraph now sits at README:40-50, between the store's paragraph and `## The card blob maker` (:52), under `## What the store does` (:9). Moved lines are byte-equal by the diff (15 added lines = 3 SPEC 3 + 12 moved incl. blank; 14 removed = 2 SPEC 3 + 12). Its code citations (CsaStore.cs:242, :243, :254; the PrefixOf :294 and BlobOf :311 catch lines) still hold at this head: :242 `JsonDocument.Parse`, :243 `HoldsANameTwice`, :254 `catch (InvalidOperationException)`, :294 and :311 `catch (Exception)`. TRUE.
   - OAR "The device address is the loopback address 127.0.0.1; the callback address is a synthetic name under example.test": OAR:92 `new Uri("https://127.0.0.1:7627/x")`, OAR:168 `new Oxpd1ClientOptions("127.0.0.1", ...)`; OAR:24 `CallbackText = "https://synthetic-suite.example.test/oxpd1/accessories/owned-event"`. The other http addresses in the file (:30, :32) are HP XML namespace strings, not device addresses. TRUE.
   - PBT "three of its four names (the fourth, nfc-or-phone-or-ble, has its cells in PhoneProximityLevelTests)": PhoneBadgePolicy.cs:17 names four; PBT BG01/BG02 cover off, nfc, nfc-or-phone; the fourth name appears in PBT only inside the refusal-text string (:39); PhoneProximityLevelTests.cs:11 `Ble = "nfc-or-phone-or-ble"`, BG14 :24-27. TRUE.
3. Test assertions: none changed. The two test-file patches touch `///` lines only (the PBT and OAR hunks above); no `Assert`, `InlineData` or `[Fact]` line is in any hunk.

## Findings
- Blocker: none. Major: none.
- Minor M1: ICardBlobCodec.Blob summary keeps "(null when the user has none)" as the mail's description beside the new sentence that the library's maker refuses null mail. Both statements are true (the interface takes `string? mail`; the library's maker is the one that refuses). Reads slightly in tension; the kit's SPEC orders this text. No change asked.
- Info I1: the new CBC comment line 1 is 122 chars; every added line is <= 122 (awk over the added lines: 0 long), ASCII only and no CR (grep -P: 0), no X4xx or B3xxx token (0).
- Info I2: SPEC 3 differs from BACKLOG 508's own fix shape ("a client id, and its secret, which ...") by wording only; the sentence says the same and is true.
- Info I3: no changed line attributes a ruling to Kam or the product owner (no "Kam", "product owner", "ruled", C-number in the diff or the commit message). Nothing to check against CLARIFICATIONS. The commit message cites "pull request 311" only.
- Info I4: commit message (read by GET): subject "Texts: six stale comments and one README paragraph, no behaviour change"; body one line per SPEC item with item numbers 508, 510, 511 (x2), 512, 513, 514 and L1-L3; its statements match the diff. Trailer is the model attribution line.

## Gates RELAYED from STATUS (not re-run here; no builds or tests run by this reader)
- BASE per-project totals S0a 424, S0i 151, S0s 118; head runs equal, failed 0; build 0 Warning(s) 0 Error(s).
- Whole run total 6614 failed 0 succeeded 6610 skipped 4 = the kit's PREDICTED 6614; rules clean 1315 = S2's 1315.
- Hosted run 48822211063: four jobs success, totals 6614 both legs, rules 168/floor 168, guard 50/51, `HOSTED fea54746...: PASS`, no FAIL rows. Blob match for all five files with the kit's FINAL blobs and the comment-only program with a control (fired 2) are also STATUS relays. The check-runs I GET myself agree with the four successes.
- Step 4 (no mutants) as the kit orders: no behaviour line changes.

## PR BODY
Texts: six stale comments and one README paragraph, no behaviour change

What changed (5 files, +30 -20, comments, summaries and one README only):
- `Oxpd1Security.cs` (BACKLOG 508): the summary says only the client secret is never given back; HP's security.xsd marks clientSecret write-only and not clientId.
- `ICardBlobCodec.cs` (511): the interface summary says the library's own maker reads the card key from an `ICardKeySource` once per call; the `Blob` summary says that maker refuses a null or empty mail with an `ArgumentException` and the store reads any throw of a maker as `CodecFailed`.
- `Datasec.Suite.Identity/README.md` (510, 512): the card blob paragraph names the library's own maker and where its key comes from, and keeps no key; the paragraph on what every call returns moves back after the store's paragraph, where it sat before pull request 311 (its lines are byte-equal).
- `OwnedAccessoryRegistrationTests.cs` (513, first half): the summary names the device address as loopback 127.0.0.1 and the callback as a synthetic name under example.test.
- `PhoneBadgePolicyTests.cs` (514): the summary says the file covers three of the four names; the fourth has its cells in `PhoneProximityLevelTests`.

Items closed on landing: BACKLOG 508, 510, 511, 512, 513 (first half), 514.

Measured (relayed from the seat's run and the hosted run): whole run 6614 tests, failed 0, 4 skipped; per-project totals unchanged (Adapters.Oxpd1.Tests 424, Identity.Tests 151, SignIn.Tests 118); rules clean over 1315 files; hosted checks linux, windows, rules, secret-scan success.

Limits: L1 text only; no test can see these lines, so the proof is the file blob match, the comment-only check of the diff and word censuses, not a red cell. L2 the second half of 513, items 507 and 509 and `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/README.md` lines 11-12 stay open. L3 other test summaries that call a loopback address SYNTHETIC (for example `ScanTests.cs:14`) are not in this change (UNMEASURED whether each is loopback).

Not deployed; not wired; no device, tenant or service touched.

VERDICT B3125A: GO
