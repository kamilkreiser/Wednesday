# VERDICT X477-B (Reader B, security), commission B3086, shape B3075 Reader B list. Kit B3068A, branch b3068a/x477-oxpd-flow1-card-blob-codec at ceac460eac0b980b90dec9425381077573de41a8

Reader B, model claude-opus-5-5. Read only. Clocks printed by `date`: start Fri 11 Dec 2026 20:27:28 AEDT, verdict written after `date` printed 20:28:44 AEDT.
Branch files read by `gh api -X GET "repos/datasecau/OXPd_2/contents/<path>?ref=ceac460eac0b980b90dec9425381077573de41a8" -H "Accept: application/vnd.github.raw"` (GH_CONFIG_DIR = the project's `4_Credentials/.gh-config`), saved to the scratchpad `/private/tmp/claude-501/s/289321304998/scratchpad/b3086b/` (WorkpathCardBlobCodec.cs 12240 B, ICardKeySource.cs 530 B, README.md 9527 B, CardBlobCodecTests.cs 10963 B). Below, `WC:n` = line n of that WorkpathCardBlobCodec.cs (`cat -n`), `IR:n` = line n of that README.md, `CT:n` = line n of that CardBlobCodecTests.cs. No git verb run in the project; no build or test run (the seat's runs are relayed from STATUS and labelled so).

Read whole: commission B3086; commission B3075; the stamped kit B3068A (75 lines, `cat -n`); its CHECK-RECEIPT (B3073A, PASS) and REBASE-RECEIPT (B3078A, CORRECTIONS 2); rulings B3072 (lane A section and the rest); drafter report B3068; STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3068A_X477_STATUS.md` (last line `READY B3068A-X477: ceac460eac0b980b90dec9425381077573de41a8`); the project `CLAUDE.md`. `ls` of Tuesday's briefs folder for `X477_ANSWER`: 0 files.

## 1. FIRST JOB: the GHASH multiply against S4 Q7 item 1 (kit:69), line by line

Method body, printed from the branch (`cat -n` of WC, lines 280-307):

```
   280	    /// <summary>
   281	    /// X = X * H in GF(2^128), SP 800-38D Algorithm 1 with R = 0xE1 || 0^120, the leftmost bit first. Written with no
   282	    /// branch, conditional or index on a bit of X, H, V or Z: each bit becomes an all-ones or all-zeros mask, and the
   283	    /// loop always runs 128 times.
   284	    /// </summary>
   285	    private static void Multiply(ref ulong xh, ref ulong xl, ulong hh, ulong hl)
   286	    {
   287	        ulong zh = 0;
   288	        ulong zl = 0;
   289	        ulong vh = hh;
   290	        ulong vl = hl;
   291	        ulong ah = xh;
   292	        ulong al = xl;
   293	        for (int i = 0; i < 128; i++)
   294	        {
   295	            ulong take = unchecked(0UL - (ah >> 63));
   296	            zh ^= vh & take;
   297	            zl ^= vl & take;
   298	            ah = (ah << 1) | (al >> 63);
   299	            al <<= 1;
   300	            ulong reduce = unchecked(0UL - (vl & 1UL));
   301	            vl = (vl >> 1) | (vh << 63);
   302	            vh = (vh >> 1) ^ (Reduction & reduce);
   303	        }
   304	
   305	        xh = zh;
   306	        xl = zl;
   307	    }
```
with `WC:27` `private const ulong Reduction = 0xE100000000000000UL;` (R = 0xE1 || 0^120: the top byte of the high word).
The method body is byte-identical to the one the seat printed in STATUS at Step 5.

Line-by-line (data = H, X, Y, V, Z; here H = hh/hl, X/Y = xh/xl -> ah/al, V = vh/vl, Z = zh/zl):
| Line | Text | Branch / ?: / switch / &&,|| / early exit on data? | Index on data? | Verdict |
|---|---|---|---|---|
| WC:287-292 | six `ulong` assignments | none | none | OK |
| WC:293 | `for (int i = 0; i < 128; i++)` | the loop condition reads only the counter `i` against the constant 128; no `break`, `continue` or `return` in the body | none | OK: exactly 128 iterations per call; `Ghash` (WC:265-272) calls `Multiply` once per 16-byte block, so 128 per block |
| WC:295 | `take = unchecked(0UL - (ah >> 63))` | none (arithmetic) | none | OK: X's leftmost bit -> all-ones/all-zeros mask, the S4 form `0UL - bit` |
| WC:296-297 | `zh ^= vh & take; zl ^= vl & take;` | none | none | OK: Z ^= V under the mask |
| WC:298-299 | shift of X left by one across both words | none | none | OK: next bit to the top (leftmost bit first) |
| WC:300 | `reduce = unchecked(0UL - (vl & 1UL))` | none | none | OK: mask from V's LOW bit (the rightmost bit of the 128-bit V), as item 1 requires |
| WC:301-302 | V >> 1 across words; `vh ^= Reduction & reduce` | none | none | OK: reduction by R in the same mask form |
| WC:305-306 | write back | none | none | OK |

No span or array appears in the method at all (its operands are six `ulong` locals and two `ref ulong`), so "indexed only by loop counters" holds vacuously. No `if`, `?:`, `switch`, `&&`, `||`, `break`, `continue`, `return` or `[` token in WC:285-307 (read above).
Callers (same file): `Ghash` (WC:260-278) loops `for (offset = 0; offset < data.Length; offset += 16)` and takes `Math.Min(16, data.Length - offset)` bytes: both depend only on the input LENGTH (public: 6-byte IV, 16-byte length block, 32-byte cipher text), never on a byte value; block spans indexed by slice ranges from the counter. `GcmEncrypt`'s `if (iv.Length == 12)` (WC:157) and argument checks (WC:116-139) are on lengths only. Outside item 1's scope (the multiply), as P3 records.

Correctness of the multiply (independent of the seat): a Python port of WC:285-307 (`/private/tmp/claude-501/s/289321304998/scratchpad/b3086b/mulcheck.py`, run `python3 -I .../mulcheck.py`) against a branching reference written from SP 800-38D Algorithm 1: "random+edge mismatches: 0" over 20000 random pairs plus 4 edge pairs (0, all-ones, 1, top bit). On the published GCM test case 2 (H = 66e94bd4ef8a2c3b884cfa59ca342b2e, C = 0388dace60b6a392f328c2b971b2fe78) the port printed `X1 5e2ec746917062882c85b0685353deb7` and `GHASH f38cbb1ad69223dcc3457ae5b6b0f885` (the standard test-case values). Relayed, not run by me: CB04 (`GcmEncrypt` equals `AesGcm`) green in the hosted run (STATUS Step 7).

**Item 1 result: PASS. No data-dependent branch, conditional, early exit or index in the multiply.** Limit (kit S4 item 3, restated): constant-time by construction in C# source only; the JIT's machine code and real timing are not measured by anyone.

## 2. SPEC 6 Limits (README at the head)
- Item 2 (nonce), IR:105-106: "The 48-bit derived nonce is fixed by the Workpath format (collision near 2^24 cards per key, one key for every customer: two colliding cards share a keystream)." The parenthesis is kit:63's wording verbatim. PASS.
- Item 3, IR:107-108: "The multiply is constant-time by construction in the C# source (no branch or index on key- or data-dependent bits); the JIT's machine code and real timing are NOT measured; no cell tests timing." = S4 item 3 word for word (capital T at the start). PASS.
- P3, IR:109-110, one bullet: "Only the multiply is claimed constant-time: AES, HMAC and the mail lookup (the alphabet index made from the mail's HMAC) are not." PASS.
- Not claimed: `grep -n -i "depends on H\|time depends"` over the four files: 0 hits. PASS. IR:59-60 ("The multiply is the standard's Algorithm 1, written with no branch or index on key- or data-dependent bits") is true of WC:285-307 and scoped to the multiply.

## 3. No key, card id, plaintext or tag in a log or exception message
- `grep -n -i -E "log|console|trace|debug|ToString|Exception\("` over WC and KS: no logging call of any kind; 9 `throw` sites (WC:56, 82, 90, 118, 123, 128, 133, 138, 214), every message a constant string (WC:29-31 constants or literal length texts) plus a `nameof` parameter name; no value interpolated. No `ToString` override (the type's default prints its name). PASS.
- Relayed: CB09 (CT:181-202) asserts the three refusal messages and `ToString()` hold none of the card, mail, `000102030405`, `AAECAwQF`; green on both hosted legs (STATUS Step 7). The five `GcmEncrypt` length messages (WC:118-138) are not in CB09 but are constant text (read above). Info only.

## 4. Key handling and the AES object
- `Aes` disposed in a `finally`: WC:147 `Aes? aes = null;`, WC:150 `aes = Aes.Create();` inside the `try`, WC:199 `aes?.Dispose();` in the `finally`. PASS. Key given by `aes.SetKey(key)` from a `ReadOnlySpan<byte>` (WC:151); no other key array made.
- Key copy: `CopyKey()` once per call, after argument checks (SearchPrefix WC:50-51; Blob WC:79-85, mail checked at WC:80 before the read); cleared by `CryptographicOperations.ZeroMemory(key)` in the `finally` (WC:63-66, WC:97-100) on every path including the wrong-length refusal; a null answer has nothing to clear. Relayed: CB08 green, mutant mNoClear reds CB08 (STATUS Step 4).
- Derived buffers: h, j0, counter, stream, lengths (WC:200-204), mac/padded/body/tag (WC:238-241), tail mac (WC:256), the GHASH block (WC:276), card bytes (WC:68, 102): all `stackalloc` and zeroed in a `finally`. HMAC by the static `HMACSHA256.HashData` (WC:228, 250): no object kept.
- Fields: the only instance field is `private readonly ICardKeySource _keys;` (WC:33); the rest are `const` (WC:18-31); no array field, no writable static. Relayed: CB08's reflection check green.

## 5. `ICardKeySource` surface
KS:7-14 (ICardKeySource.cs): one member, `byte[] CopyKey();`, doc "A NEW array of 32 bytes, the card key. The caller owns it, uses it once and clears it". Exactly kit SPEC 1 (kit:12); nothing else exposes or returns key material; the codec has no member that returns the key or H. PASS.

## 6. Test keys only
K1/K2 are built from byte ranges (CT:23-25, CT:204 `Key(int first) => [.. Enumerable.Range(first, 32)...]`), never typed as literals. `grep -n -o -E '[0-9A-Fa-f]{32,}'` over the four files: only `0123456789abcdef0123456789abcdef` at CT:21 and CT:29, the kit's CB01 test card id (kit:21), not a key. `grep -n -o -E '"[A-Za-z0-9+/_=-]{40,}"'` over the .cs files with the kit's CB expected values and the alphabet filtered out: 0 left. Relayed: secret-scan check-run success; STATUS Step 6 hex/base64 scans 0 with controls fired. PASS.

## 7. Branch state and check-runs (by GET, after `date` 20:27:58 AEDT)
- `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b3068a`: `refs/heads/b3068a/x477-oxpd-flow1-card-blob-codec ceac460eac0b980b90dec9425381077573de41a8`.
- `.../commits/main`: `87793291f8b93c7a98553217fe7b2fb6e1e56cc8`.
- `.../compare/87793291...ceac460e`: `diverged`, ahead 1, behind 1, 4 files: added ICardKeySource.cs, modified README.md, added WorkpathCardBlobCodec.cs, added CardBlobCodecTests.cs (= kit OWNED PATHS, kit:37).
- `.../compare/49ed8c93...87793291` (the behind-1 commit): ahead 1, 5 files, all `src/Datasec.Suite.Panel/CardSignIn/*`, `src/Datasec.Suite.Panel/States/README.md`, `tests/Datasec.Suite.Panel.Tests/CardSignInPageTests.cs`: NONE of the 4 owned files. Confirmed.
- `.../compare/49ed8c93...ceac460e`: ahead 1, behind 0, the same 4 files.
- `.../commits/ceac460e.../check-runs`: total 4: windows, linux, secret-scan, rules, each `completed success`. CodeQL: not on a branch push; read on the pull request (commission).

## Findings
- Blocker: none. Major: none.
- Minor: none.
- Info 1: the 64-bit copies of H and of the GHASH state (`hh`, `hl`, `yh`, `yl`, `sh`, `sl` in GcmEncrypt; `zh`..`al` in Multiply) are `ulong` locals, not cleared; the kit's clearing rule names buffers (spans/arrays), and `h` itself is cleared (WC:200). Runtime stack/register residue, the same class as kit:17's Limit on the runtime's own key copies.
- Info 2: on an argument refusal after `CardBytes` (Blob's mail refusal, WC:80-83) or a throw from `CopyKey()` itself, the stackalloc'd card bytes are not zeroed (the `try` starts after). Card bytes, not key material; the kit does not require clearing them.
- Info 3 (seat's F4, agreed): `Encoding.UTF8.GetBytes(mail)` (WC:250) is an ordinary array not cleared; mail is not key material.
- Info 4: the mail tail's alphabet index (WC:251-252) and AES/HMAC are not constant-time; recorded by P3 at IR:109-110, as ruled.
- LIMITS (never counted against this lane): constant-time is by construction in source only, JIT/timing UNMEASURED (S4 item 3); a Workpath-enrolled card vector is UNMEASURED (kit Q5); the real key and its secret-store source are out (Q1, Q2); one shared deterministic key and the 48-bit nonce are recorded design weaknesses kept for format sharing.

VERDICT B3086B: GO
