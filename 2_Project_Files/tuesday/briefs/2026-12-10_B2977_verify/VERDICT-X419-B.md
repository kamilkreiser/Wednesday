# VERDICT X419-B — adversarial reader B2977B (claude-opus-5-5), commit 1ddd66a468bbca6ef7fb084ed6ba98f50213f6a9

Written 14:33:54 AEDT 2026-12-10 (`date`). `N` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs` at 1ddd66a4.

## Source checks (MEASURED, gh api GET with the project's GH_CONFIG_DIR, 14:33:02)
- compare 46522dcb...branch: ahead 1, behind 0, 1 commit, exactly 2 files: `N` +4 -2, `tests/.../Security/SoapBodyNormaliserNamespaceTests.cs` +115 -0.
- 1ddd66a4 has one parent 46522dcb28021c1a1ffbdf882fd57670449430db; main = 46522dcb.
- check-runs on 1ddd66a4: windows, linux, secret-scan, rules: completed success. Run 48462988882 headSha 1ddd66a4, success.
- Job logs (API, `--allow-escape-sequences`): linux `total: 6210` x2, `failed: 0`; windows `total: 6210` x2, `failed: 0`; rules `RULES: clean (1212 files)`.
- Open code-scanning alerts on `refs/heads/b2960b/x419-...`: 0. Positive control: the same endpoint repo-wide returns 2 alerts (both dismissed), so it answers.
- Diff read whole; `N` read whole at 1ddd66a4; kit, .measured, stamp prep and seat STATUS read whole. Product change = the kit's FROZEN text (N:33-35, N:69).

## Findings
- **Blocker:** none. **Major:** none. **Minor:** none.
- **Info I1 (MEASURED, N:69 / N:123-140):** the Envelope/Body check over-refuses: an Envelope or Body attribute value holding `xmlns` refuses even when it never reaches the Body's InnerXml (try 1s `kind="xmlns"`; 3c Envelope dirty but child redeclares clean). Fail-closed and no realistic M577 shape hits it (try 6). Accept as stated by the kit (Q1 a).
- **Info I2 (DERIVED, N:146 with N:20) — recogniser:** `HasXmlns` is a substring recogniser, but it runs over parser-decoded DOM values (character references already resolved: tries 1f, 1g, 1j), not over raw text, and it is a case-insensitive superset of the case-sensitive literal HP's pattern needs to start a match. InnerXml escapes (`&amp; &lt; &gt; &quot; &#xA; &#xD; &#x9;`) cannot form that literal, and the other places `xmlns` can appear in InnerXml (element names after `<`, attribute names like `xmlnsx` (1r), prefixes after `:`) cannot satisfy `\s+xmlns(?::\w+)?="`. So the deny-on-trigger guard is sound for HP's regex. A parser-based normalisation (dropping declaration nodes in the DOM) would be the sounder form in isolation, but it would not reproduce the device's regex result, so the HMAC would not match: the guard is the right form here.
- **Info I3 (MEASURED/DERIVED, N:77-81, Oxpd1HmacVerifier.cs:179):** refusal is fail-closed: every refused try returned `false` with payload length 0. 0 throws in 46 tries (`/usr/bin/grep -i -c THROW` → 0; control `grep -i -c FALSE` → 33). Only XmlException/RegexMatchTimeoutException are caught. Any other exception escapes to the verifier, which has no catch around :179: a throw, never a pass. The summary's "never a throw" slightly overclaims for non-XML faults (e.g. OOM). No action needed.
- **Info I4 (MEASURED):** look-alikes pass and are consistent: zero-width `x​mlns` (1o), full-width `ｘｍｌｎｓ` (1p), a `"` in a value written as `&quot;` (1n). Each returns TRUE with EVIL in the payload, the same as the DOM: nothing is hidden, no two readings.
- **Info I5 (MEASURED):** Header declarations do not flow into the Body: 3d (Body child uses a prefix declared only on the Header) gives XmlException → false; 3e (dirty Header declaration, clean Body) gives TRUE with Probe. This confirms the kit's OUTSIDE THE FRAME.
- **Info I6 (RELAYED, STATUS):** Security README :40-43 still names only the Body's own nodes; the words lane owes one sentence (Q2 a).

## Required tries: what the normaliser returns (MEASURED; NEW = 1ddd66a4 `N`, BASE = 46522dcb `N`; full output in the scratch file `tries.out` named under HOW)
| try | input | NEW | BASE |
|---|---|---|---|
| (1) 1a | Envelope `xmlns:p-x="v xmlns="`, H(p-x) | false, empty | true, EVIL hidden |
| 1b | the same value single-quoted | false | true, hidden (InnerXml re-quotes with `"`) |
| 1c | ` xmlns:p-x = "v   xmlns  ="` | false | true, EVIL kept |
| 1d / 1e | `&#9;xmlns` / a raw newline before xmlns | false / false | hidden / hidden |
| 1f / 1g | `&#x78;mlns` / `xm&#108;ns` | false / false | hidden / hidden |
| 1h / 1i / 1j | `XMLNS` / `XmLnS` on Envelope / `&#x58;MLNS` on Body | false x3 | true, EVIL kept |
| 1k | CDATA inside an attribute value | false (XmlException) | false |
| 1l | CDATA ` xmlns="` in Body text | false | false |
| 1m | CDATA with xmlns as Envelope text outside the Body | true, Probe (not in InnerXml) | same |
| 1q | dirty `xmlns:xsi` on Envelope, child uses `xsi:type` | false | true |
| 1s | Envelope `kind="xmlns"` | false (I1) | true, Probe |
| (2) 2a-2c | dirty declaration on a child, a grandchild, a child default | false x3 | false x3 (the existing walk) |
| 2d | clean non-word declaration on a child | true, declaration kept | same |
| (3) 3a | Envelope clean, Body redeclares p-x dirty | false | true, hidden |
| 3b | Envelope dirty, Body redeclares clean | false | true, urn:ok |
| 3c | Envelope dirty, child redeclares clean | false (I1) | true |
| 3d / 3e | Header only | false (XmlException) / true, Probe | same |
| (4) 4a / 4b | default namespace dirty on Envelope / Body | false / false | true, EVIL kept |
| 4c / 4d | clean default on Envelope; child `xmlns=""` | true, Probe | same |
| (5) 5a / 5f | UTF-8 BOM / UTF-16LE BOM + Probe | true, Probe | same |
| 5b / 5g | UTF-8 / UTF-16LE BOM + attack 1a | false / false | hidden / hidden |
| 5c / 5e | whitespace before the root (no declaration) / an XML declaration | true, Probe | same |
| 5d | whitespace before `<?xml` (illegal XML) | false | false (unchanged) |
| 5h / 5i | a comment or PI holding xmlns before the root | true, Probe | same |
| (6) 6a-6e | SOAP 1.2 xsi/xsd on Envelope + agent default ns; WS-Addressing Header with mustUnderstand + xsi/xsd on Body; SOAP 1.1 `soap:` prefix; `soap:encodingStyle`; `xsi:schemaLocation` | true, Probe, each | same |

- No hiding (MEASURED): over 46 tries, NEW returned true with EVIL in the DOM but not in the payload **0** times. Positive control: BASE did so 9 times on the same inputs.
- (6) No false refusal of a legitimate shape was found. Each refusal NEW adds over BASE has `xmlns` in an Envelope/Body attribute value, and no published OXPd/SOAP namespace URI holds that text (DERIVED).

## FOUND / TESTED / HOW
- **FOUND:** the fix closes every Envelope/Body route into the Body's InnerXml I could build: value spellings, quoting, spacing, entities, case, redeclaration, default namespace, BOM and encodings. Nested declarations were already closed by the walk. Nothing reaches a verifier/consumer split.
- **TESTED:** the 46 tries above, against NEW and BASE `N`, byte for byte. The SDK's own XmlDocument stood in as the consumer's view.
- **NOT TESTED:** real M577 captures (the try 6 shapes are synthetic, built from public SOAP 1.1/1.2, WS-Addressing and OXPd namespace forms); the HMAC end to end through `Oxpd1HmacVerifier` (only `TryNormalise` was run); the device's own serialisation against ours; envelopes near or over the 65536 cap; UTF-16 without a BOM; a Windows runtime (local run was macOS arm64); the existing normaliser tests (reader A's part); CodeQL locally.
- **HOW:** I built a scratch console app (light, `net10.0`, no packages) in `/private/tmp/claude-501/s/886411044758/scratchpad/b2977b/app/`. It holds `N` taken by `git show 1ddd66a4:` (sha256 213834ed…c794), BASE `N` taken by `git show 46522dcb:` (renamed only), and a two-constant stub of `Oxpd1SecurityNames`. I ran it with the project SDK binary `.tools/dotnet/dotnet` 10.0.404, with DOTNET_CLI_HOME and NUGET_PACKAGES pointed at the scratchpad. No lane was touched, and nothing was written under `!CODING`. The program is `Program.cs` (sha256 cef07556…c6af); the output is `/private/tmp/claude-501/s/886411044758/scratchpad/b2977b/tries.out` (sha256 cb2d9c5e…c30e). Clone read by `git show` only.

VERDICT B2977B: GO
