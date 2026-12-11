# VERDICT X477 Reader A (commission B3086, shape B3075 Reader A; kit B3068A, branch b3068a/x477-oxpd-flow1-card-blob-codec at ceac460e)

Reader A, whole lane. Model claude-opus-5-5. Read only: the one write is this file. Clocks from `date`: start Fri 11 Dec 2026 20:27:20 AEDT; last read 20:29:52 AEDT.
Scratch `S` = `/private/tmp/claude-501/s/289321304998/scratchpad/b3086a` (head files fetched by `gh api -X GET repos/datasecau/OXPd_2/contents/<path>?ref=<sha> -H 'Accept: application/vnd.github.raw'`, `GH_CONFIG_DIR` = the project's `.gh-config`). `L` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3068a-x477`. No git verb in the project, no build, no test run (B3075 rule): the seat's runs are RELAYED from STATUS and its logs in `L/logs/`.

## Inputs read whole
- Commission B3086 (10 lines) and B3075 (Reader A list, Rules).
- Kit `2026-12-11_B3068A_SEAT-X477_oxpd-flow1-card-blob-codec.md`: `wc -c` 28400, sha256 fd0f1839ded8c7ae (`shasum -a 256`), last line `READ-WHOLE-BY-TUESDAY: DONE`; `cmp` with the seat's copy in `<project>/1_Project_Definition/Briefs/`: equal. S4 answers Q7 (kit:69).
- `.CHECK-RECEIPT.md` (B3073A PASS, P1-P5), `.REBASE-RECEIPT.md` (B3078A, CORRECTIONS 2, folded into S2), B3072 (lane A section, kit:69 = B3072:6-11 but item 2 cites "the product owner's 2026-11-19 ruling" in place of the card id, as checker P2 proposed), drafter report B3068, STATUS (85 lines, last line `READY B3068A-X477: ceac460eac0b980b90dec9425381077573de41a8`), project `CLAUDE.md`. `ls` of Tuesday's briefs for `B3068A_X477_ANSWER-*`: none.

## Subject (GET, Fri 11 Dec 2026 20:27:45 AEDT)
- `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b3068a`: `refs/heads/b3068a/x477-oxpd-flow1-card-blob-codec ceac460eac0b980b90dec9425381077573de41a8`.
- `commits/main`: `87793291f8b93c7a98553217fe7b2fb6e1e56cc8`.
- `compare/87793291...ceac460e`: `diverged 1 1`, merge base `49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445`; files: `added src/Datasec.Suite.Identity/ICardKeySource.cs 14 0`, `modified src/Datasec.Suite.Identity/README.md 43 3`, `added src/Datasec.Suite.Identity/WorkpathCardBlobCodec.cs 308 0`, `added tests/Datasec.Suite.Identity.Tests/CardBlobCodecTests.cs 230 0`.
- `compare/49ed8c93...ceac460e`: `ahead 1 0`, the same 4 files.
- Behind-1 commit, `compare/49ed8c93...87793291`: `ahead 1 0`, files `src/Datasec.Suite.Panel/CardSignIn/CardSignInPage.cs`, `.../CardSignInStrings.cs`, `.../CardSignIn/README.md`, `src/Datasec.Suite.Panel/States/README.md`, `tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs`. **None of the 4 lane files.** CONFIRMED.
- `commits/ceac460e`: author and committer `kamil.kreiser@datasec.com.au`, one parent `49ed8c93`. `commits/ceac460e/check-runs`: windows, linux, secret-scan, rules: all `completed success`. CodeQL not on a branch push (read on the PR).

## 1. File set and diff against kit, rulings (no ANSWER file exists)
- File set = kit OWNED PATHS (kit:37: `M IR`; `A WC`, `KS`, `CT`): EQUAL (compare above; seat's `L/gate/owned_x477.txt` lists the same 4). No csproj, lock, slnx or `Fakes.cs` change.
- `KS` (`S/head/ICardKeySource.cs:7-13`): `public interface ICardKeySource { byte[] CopyKey(); }`, doc "A NEW array of 32 bytes, the card key. The caller owns it, uses it once and clears it" = SPEC 1.
- `WC` (`S/head/WorkpathCardBlobCodec.cs`) against SPEC 2-5:
  - sealed, `: ICardBlobCodec`, ctor null -> `ArgumentNullException.ThrowIfNull` (:37-41); only instance field `_keys` (:33); other fields are `const` (:18-31), no array field.
  - Arguments first, then `CopyKey()` once (:49-51, :78-85); null or length != 32 -> `InvalidOperationException(KeyMessage)`, KeyMessage = "The card key source did not give a 32-byte key." (:31, :54-57, :88-91); key cleared by `ZeroMemory` in `finally` on every path (:61-69, :95-103); `Blob` uses ONE key copy for prefix and tail (:93).
  - `Aes.Create()` + `SetKey(key)` (:150-151), `EncryptEcb(..., PaddingMode.None)` (:153, :179, :193), `aes?.Dispose()` in `finally` (:197-199); H, J0, counter, keystream, lengths are `stackalloc` and zeroed in that `finally` (:141-146, :200-204); HMAC outputs `stackalloc` and zeroed (:222-241, :247-257).
  - SPEC 3: `CardBytes` (:208-218) null -> ANE, 0 or > 32 UTF-8 bytes -> `ArgumentException(CardMessage, nameof(cardId))`; nonce = HMAC[..6], card zero-padded to 32, GCM, tag cut to 8, `Base64Url.EncodeToString` of 46 bytes (:228-234).
  - SPEC 4: mail null/empty -> `ArgumentException(MailMessage, nameof(mail))` (:80-83); `v = ((mac[0] << 8 | mac[1]) >> 4) & 0xFFF`; `A[v >> 6]` + `A[v & 63]` (:251-252); A (:28) = SPEC 4's string.
  - SPEC 5: `internal static void GcmEncrypt(ReadOnlySpan<byte> key, ReadOnlySpan<byte> iv, ReadOnlySpan<byte> plain, Span<byte> cipher, Span<byte> tag16)` (:114), ranges key 32 / iv 1-64 / plain 0-64 / cipher = plain / tag 16 -> `ArgumentException` (:116-139); J0 for 12-byte IV = IV || 0x00000001, else GHASH(IV padded || 0^64 || [bits]_64) (:157-172); inc32 (:178); tag = E(J0) XOR GHASH(C padded || 0^64 || [len C bits]_64) (:187-195); Multiply :285-307 (mask form; body printed and checked by Reader B; also STATUS:36-60, identical text).
  - Nothing outside SPEC that the kit does not name, beyond private helpers (`CardBytes`, `Prefix`, `Tail`, `Ghash`) and the extra zeroing of the card span: implementation detail, within SPEC.
- `IR` (`diff -u S/base/README.md S/head/README.md`, base = 49ed8c93): IR:7 replacement exact; IR:14 replacement exact; `## The card blob maker` after the IR:31-37 paragraph; "the card blob maker, " removed from Not-in-this-library; Limits added: test keys only; two independent implementations, never a Workpath-enrolled blob (UNMEASURED); no mail no card; one deterministic key (D5, W3); a lookup with a mail-less user ends `CodecFailed` (`CsaStore.cs:75`, re-read at head: `string blob = BlobOf(cardId, user.Mail, prefix);`); runtime `Aes`/HMAC copies not cleared (UNMEASURED, CB08 scope); the 48-bit nonce line in kit:63 wording; S4 item 3 line word for word; the P3 line ("Only the multiply is claimed constant-time: AES, HMAC and the mail lookup ... are not."). `grep -n -i "whose time depends"` over the 4 head files: rc 1 (absent, as S4 requires).
- Commit subject = kit:52 frozen subject; body names the format, the key source, nothing wired, cells CB01-CB09 (`commits/ceac460e --jq .commit.message`). No ruling attributed to the product owner.
- **Findings, item 1: none.**

## 2. Comments, README and commit message true at the head; ids, names, ASCII
- ASCII: `LC_ALL=C grep -c -P '[^\x00-\x7F]'` over the 4 head files: 0 each.
- Ids and names (python `re`, kit:51 X4nn and B3nnn patterns plus `kam|kamil|kreiser|tuesday|wednesday|friday`): 0 in each of the 4 files; controls on `b3068a/x477 Kam Tuesday` fired for all three. Seat's own run over the message and 595 added lines: STATUS:62 (relayed).
- WC doc :8-15, :106-112, :280-284; KS doc :3-12; CT doc :8-12; commit body: each claim checked against the code above and the oracle below: TRUE.
- README new section and Limits: TRUE against the code (e.g. "top 12 bits of the first two bytes" = :251; "arguments are checked first" = :49-51/:78-85; "For a 12-byte IV the result equals the runtime's AesGcm" = CB04, hosted green).
- **Minor M1 (stale text at head, not the lane's SPEC):** README:31-32 at head (`sed -n 31,32p S/head/README.md`): "because it needs the card key, which this library never holds." After this change the library contains the maker that reads the key on every call; the kit itself rewrote IR:7 from "holds a key" to "keeps ... a key in a field" for this reason, but SPEC 6 does not name IR:31, so the seat could not change it. For a later README pass.
- **Minor M2 (stale text at head, outside OWNED, kit forbids the edit):** `src/Datasec.Suite.Identity/ICardBlobCodec.cs:4` "(the card key's holder, another component's: it needs the secret store's key and is not in this library)" and :15 "(null when the user has none)" (`S/base/ICardBlobCodec.cs`, file unchanged on the branch). :15 was checker B3073A P5; :4 is new here. For records.
- **Minor M3 (layout, kit-directed, seat's F2):** the store paragraph "Every call returns its typed result, ... `CsaStoreException` ..." (head README after the new section) now sits under `## The card blob maker`. Kit SPEC 6 placed the section there; text-only.
- Info: IR:14 at head runs past the file's wrap width (one line, 149 characters by `awk 'NR==14{print length($0)}'`); RULES clean (relayed), so no rule breaks.

## 3. Gates relayed from STATUS and the seat's logs (not re-run by me)
- Red-first (STATUS:20-21; `L/logs/stub-test.log`: `total: 14 failed: 14 succeeded: 0`, 14 `CardBlobCodecTests` failed lines): = kit:48 PREDICTED (14 of 14).
- Green (STATUS:23; `L/logs/green-test.log`: `total: 151 failed: 0 succeeded: 151`) = BASE 137 + 14 = kit:30 + kit:49; L02 green unedited.
- Whole run (`L/logs/whole-test.log`: `total: 6447 failed: 0 succeeded: 6443 skipped: 4`) = T 6433 (main 49ed8c93 push run 48747868964, STATUS:31) + 14.
- RULES clean 1252 = 1249 + 3 (STATUS:35; hosted rules job below).
- Mutants (`L/scratch/mutants.py`, `L/logs/mutants.out`; each built 0 warnings 0 errors, restored, `keep/real` equal): mNoPad failed 8, named CB01 RED (extras CB02, CB03, CB06); mLow12 failed 5, CB02 RED (extras CB03, CB06); mKeyKept failed 3, CB03 and CB08 RED (extra CB07); mNoClear failed 1, CB08 RED (`L/logs/mNoClear-test.log`: "Assert.All() Failure: 31 out of 32 items ... did not pass"); mStdB64 failed 10, CB01 RED (extras CB02, CB03, CB05, CB06); mIv12 failed 9, CB01 RED (extras CB02, CB03, CB06). **6 of 6 broke their named cells** = kit:49. Mutant texts in mutants.py match kit:49's descriptions.
- The mutants ran against the committed code: `cmp L/keep/real/<f> S/head/<f>` for all 4 files: EQUAL.
- Hosted (`L/logs/hosted.out`, run 48751898434 attempt 1): linux total 6447 (x2) skipped 4 failed 0 GUARD clean (50); windows total 6447 (x2) skipped 21 failed 0 GUARD clean (51); secret-scan planted controls fired, "no leaks found" x3, "objects of this commit not among them 0"; rules "UNIT-TEST FLOOR: ran 168, floor 168", "RULES: clean (1252 files)"; last line `HOSTED ceac460e...: PASS`. Equals my check-runs GET. Skipped counts equal BASE (4/21), so CB04 RAN on both legs (`AesGcm.IsSupported` true there).

## 4. Cells CB01-CB09 exist and assert what the kit says (`S/head/CardBlobCodecTests.cs`)
- CB01 Theory, 4 InlineData (:27-37) = kit:21's 4 (card, prefix) pairs; CB02 Theory 3 (:39-48) = kit:22 (AQ, 5d, `Data.MailA` -> X-), asserts `PrefixOne + tail`; CB03 (:50-62) K2 prefix and `+ "HY"`, then ONE codec over `FakeKeySource(K1, K2)` gives PrefixOne then K2's, `Calls == 2`; CB04 (:64-84) K1, IV 0x40..0x4b, plain 0x00..0x1f vs `new AesGcm(key, 16)`, cipher and tag `Assert.Equal`, `AesGcm.IsSupported` asserted; CB05 (:86-102) each CB01 card: 62, 64, all in A, StartsWith, repeat equal; CB06 (:104-123) store built as `Kit` builds it (`S/base/Fakes.cs` Kit ctor: GraphClient over FakeTenant, FakeTokens, CsaOptions SchemaCacheLifetime 1 h, test clock) with the real codec; `Enrolled`; written `cardId` collection exactly the kit:26 value; `Found` with `ObjectId == Data.IdA`; CardB `NotFound`; CB07 (:125-156) every kit:27 refusal, exact exception types (xUnit `Throws` is exact), param names `cardId`/`mail`, message StartsWith (card, mail) and Equal (key), `Calls == 0` after all argument refusals, null/31/33 source one call each; CB08 (:158-179) every given array all zero after SearchPrefix, Blob and the 31-byte refusal; reflection `Instance|Static|Public|NonPublic|DeclaredOnly`: no array field, exactly one instance field of type `ICardKeySource`; CB09 (:181-202) the three refusal messages and `ToString()` hold none of the card, `1234567890`, the mail, `000102030405`, `AAECAwQF`. Fake key source (:206-229): fresh copy per call, counts calls, keeps each array. K1/K2 from `Enumerable.Range` (:204), never typed as literals.
- Count: 4 + 3 + 7 Facts = **14** = kit:30.
- Value equality (python over kit, CT and my oracle output; `S/prog/oracle.py`): the kit's 7 backticked 62/64-character values (6 vectors + A) all in CT; CT's 7 such literals: 0 not in the kit; tails AQ, 5d, X-, HY in CT.
- **Independent oracle (Reader A's own, a third implementation):** `python3 -I S/prog/oracle.py` (AES-256 by `openssl enc -aes-256-ecb -nopad`, OpenSSL 4.1.0; GHASH bitwise in the standard's branchy reference form; HMAC by stdlib): SP 800-38D TC14 known answer `True True`; CB01 x4, CB02 x3 (incl. `alpha.mail@contoso.test` -> `X-`), CB03 prefix and `HY`, CB06 `lVZzwSyIo7Go...aQX-` (card `card-a-0001`, mail `alpha.mail@contoso.test` from `S/base/Fakes.cs`): **every value EQUAL to the kit's and CT's**; CB04 cipher `e2b8ac20...8b0ef3c4` tag `d2f52025571be50d28484d19c7374472` = checker B3073A K6b's node value. Control: `oracle.py plant` (K1 first byte flipped) gives different CB01 values (`BR_duD9Z...`, `w87jiceC...`): FIRED.
- The drafter's two oracles byte-equal: drafter report:8 and checker B3073A K6b ("ORACLE: 0 DIFFER"); the seat's node oracle STATUS:16. Relayed; now also equal to mine.

## Limits (not counted against the lane)
- A Workpath-enrolled card vector: UNMEASURED by the kit (Q5); compatibility rests on three independent implementations of the same written algorithm, never on a blob a Workpath printer wrote.
- Timing of the multiply: by construction only (S4 item 3); no cell, no measurement. CodeQL: on the pull request.
- I ran no build or test; every run figure above is the seat's, read from its logs.

## Severity count
Blocker 0, Major 0, Minor 3 (M1 README:31-32 stale "never holds"; M2 `ICardBlobCodec.cs:4` and :15 stale, outside OWNED; M3 store paragraph under the new heading, kit-placed), Info 1.

## PR BODY
**Identity: Workpath card blob codec over an injected key source, test key only**

What changed
- New `WorkpathCardBlobCodec`, the `ICardBlobCodec` of the Workpath card format (analysis report A1, section 4.7), byte-compatible with it: search prefix = base64url (no padding) of a 6-byte nonce (start of HMAC-SHA256 of the card), the AES-256-GCM encryption of the card zero-padded to 32 bytes, and the first 8 tag bytes (62 characters); the blob adds two characters from 12 bits of HMAC-SHA256 of the user's mail (64). A user with no mail is refused, so the store answers `CodecFailed`, as in the Workpath app.
- GCM is built from AES blocks and GHASH (NIST SP 800-38D) because `AesGcm` takes only a 12-byte nonce and a 12-16 byte tag; the GF(2^128) multiply uses masks only, with no branch or index on key- or data-dependent bits, 128 steps per block.
- New `ICardKeySource`: the key is read once per call as a new 32-byte array and cleared on every path; the codec keeps the source and nothing else.
- `src/Datasec.Suite.Identity/README.md`: the maker's section and its Limits (nonce size, constant-time scope, no key source yet, compatibility UNMEASURED against an enrolled card).
- 4 files: `ICardKeySource.cs`, `WorkpathCardBlobCodec.cs`, `CardBlobCodecTests.cs` added; the Identity README modified.

Why
- Flow 1 (card tap) finds its user only through the card store, which cannot run without a blob maker (the product owner, live board 2026-12-11 17:25: a registered card goes straight to MFA; "Please build these whenever you're ready"). Byte-compatibility with the fielded format follows the product owner's 2026-11-19 "Full sharing" ruling. The constant-time multiply and the Limits wording are the coordinator's ruling, not the product owner's.

Measured (the seat's runs, relayed)
- Cells CB01-CB09, 14 new cases: red 14 of 14 against stubs; green Identity.Tests 151 (137 + 14), failed 0; whole solution 6447 (6433 + 14), failed 0, 0 warnings; L02 green unedited.
- Six mutants (no padding, low 12 bits, key kept, no clearing, standard base64, 12-byte IV) each broke their named cell.
- Expected values: computed by the kit drafter with two independent implementations; equal to the seat's node oracle and to the G1 reader's own openssl-based oracle; the GCM core equals `AesGcm` for a 12-byte IV (CB04, both hosted legs).
- Hosted run 48751898434 on ceac460e: linux 6447 (skipped 4), windows 6447 (skipped 21), failed 0; GUARD clean 50/51; secret-scan clean with planted controls fired; rules 168/168, RULES clean 1252 files.

NOT RUN
- No route, no host wiring, no phone, no reader, no printer, no tenant. No real card key and no key source over the secret store (test keys only). No blob enrolled by a Workpath printer (compatibility UNMEASURED against the fielded product). No timing measurement of the multiply (constant-time by construction in source only). CodeQL: on this pull request.

For records
- The Identity README's store paragraph now sits under the new maker heading (kit-placed; a later README pass may move it).
- README:31-32 "which this library never holds" and `ICardBlobCodec.cs:4` "(... is not in this library)" / `:15` "(null when the user has none)" are stale after this change; outside this change's scope.
- A card string with a lone surrogate encodes to U+FFFD in .NET, '?' on the JVM; unreachable through the store's card rule, reachable by a direct caller.
- The mail's UTF-8 array is not cleared (not key material).
- Deferred: the real key and its source, the host wiring, a key id, a Workpath-enrolled vector.

Not deployed; not wired.

VERDICT B3086A: GO
