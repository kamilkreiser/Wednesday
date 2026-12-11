STARTABLE: YES (both kits, after Tuesday's stamp; no Question blocks a start: every Q has a default)
# DRAFTER REPORT B3068 (lanes F1-A -> kit B3068A seat X477; F1-E -> kit B3068B seat X478). Started 2026-12-11 18:15:57 AEDT (`date`); this text written 18:32 (`date` printed 18:32:11).

## BLUF
- Kit B3068A, F1-A card blob codec: `2026-12-11_B3068A_SEAT-X477_oxpd-flow1-card-blob-codec.md`, 18218 B, ASCII, stamp_check rc 0 (launch mode) and rc 0 (stamp mode, `STAMP_CHECK_REPO` = the drafter's tarball of main 111a6156). LIGHT. 4 owned paths (3 added, `src/Datasec.Suite.Identity/README.md` modified), 14 new cases.
- Kit B3068B, F1-E card pages: `2026-12-11_B3068B_SEAT-X478_oxpd-flow1-card-pages.md`, 18355 B, ASCII, stamp_check rc 0 (launch) and rc 0 (stamp mode, same tarball). LIGHT. 5 owned paths (4 added, `src/Datasec.Suite.Panel/States/README.md` modified), 25 new cases.
- Main measured: `111a61569bf4e4625b97947ef26a22d304795754` (`gh api -X GET repos/datasecau/OXPd_2/commits/main`, project GH_CONFIG_DIR, 18:16:10); open PRs 0; `heads/b3068` 0 (control `heads/b3050a` 1).
- KEY FINDING (F1-A): the Workpath blob uses AES-GCM with a 6-byte nonce and an 8-byte tag (library copy `CardValidator.kt:16-17`); .NET's `AesGcm` accepts neither (12-byte nonce only, 12-16 byte tag), so the kit has the seat build GCM from AES single blocks + GHASH (SP 800-38D), with a cross-check against `AesGcm` where both apply (CB04). Golden vectors under two TEST keys were computed by the drafter twice, independently (node 26 `crypto` aes-256-gcm authTagLength 8; a python GHASH over `openssl enc -aes-256-ecb -nopad`): every value equal.
- F1-E reuses the landed ST-08 `BadgeUnknown` state template for the six refusals and the H4 hub frame for "badge linked": no new layout or style, new namespace (Hub's H17 export count untouched).

## PRIOR WORK (what exists on main for each lane, and why)
- F1-A: the seam `ICardBlobCodec` (`src/Datasec.Suite.Identity/ICardBlobCodec.cs:10`) and the CSA store that uses it (`CsaStore.cs:28`, form checks `:299`, `:316`; any codec throw is `CodecFailed` `:294`, `:311`) landed as a library with NO implementation (`git grep -l` equivalent over the tarball: 3 files in src, the interface, the store, the README); README `:68-70` lists the blob maker as not built, because it needs the card key, which the library never holds (README `:31-35`). Kept whole; the kit adds the implementation beside it and edits three README places. The tests' `FakeCodec` (`tests/Datasec.Suite.Identity.Tests/Fakes.cs:49`) stays; the kit does not edit `Fakes.cs`.
- F1-E: H4 `LinkBadgePage` (linking step only), ST-08 `BadgeUnknown` on `StatePage` (one template, caller texts), `HubFrame`; hub README's Not built names "the completion of a linking and its refusals beyond the landed state page". All kept and reused read-only; nothing removed. `AG/Accessories/` card files (B3063 section 7) belong to lanes C/D, not these.

## PARTITION (each kit's OWNED list against every lane the commission names; drafter program `partition.py`, globs with `**`, `*`, `{a,b}`, whole-segment match)
- Lanes and their globs, expanded from the kits' own alias lines by program: A X468 (B3057A), B X469 (B3057B), C X470 (B3057C), D X471 (B3057D), PH X455 (B3035A), X474 (B3065A), C X479 (B3069A as written: `AG/Action/*`, `AG/Security/*`, their tests) and D X480 (B3069B not yet written when measured: globbed as `src/Datasec.Suite.Adapters.Oxpd1/**`, its tests, and `src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs` + its test per B3063's table), the other B3068 lane, records files, and shared build files (`**/*.csproj`, `**/packages*.lock.json`, `Datasec.Suite.slnx`, `Directory.*.props`). 51 globs per kit.
- Kit B3068A: 0 hits (4 owned x 51 globs). Kit B3068B: 0 hits (5 owned x 51 globs).
- Planted controls, one per lane, 12 paths per kit: 12 of 12 fired in each (A: incl. `src/Datasec.Suite.Identity.Entra/EntraSignIn.cs` against lane A's Entra glob, the near-miss for F1-A's folder; B: incl. `src/Datasec.Suite.Panel/Hub/HubFrame.cs` and `src/Datasec.Suite.Panel/README.md` against PH).
- `src/Datasec.Suite.Panel/States/README.md` (kit B's one modified file): `/usr/bin/grep -o -i -c -F 'States/README'` 0 in each of the six written kits (B3057A-D, B3035A, B3065A); control `Hub` 1 to 7 in each. Kit B3065A names `Suite.Identity/` once (a read-only WHY pointer to `CsaStore.cs:107`), not as owned.
- Residual: B3069B's final owned list was not read (not written at measurement). If it owns anything under `src/Datasec.Suite.Identity/`, `src/Datasec.Suite.Panel/CardSignIn/`, `src/Datasec.Suite.Panel/States/README.md` or the two new test files, Tuesday re-runs the partition at the stamp.

## D-decisions (drafter's, each in the kit's SPEC)
- D1 F1-A class name `WorkpathCardBlobCodec` (B3063's name) and `ICardKeySource.CopyKey()` returning a fresh 32-byte array cleared after each call; no key in any field (L02's ban on a `Datasec.Suite.Secrets` reference, `LimitTests.cs:50`, forces the interface into Identity).
- D2 F1-A refuses an empty card and a card over 32 UTF-8 bytes, and a null/empty mail (Workpath's `emailPart` requires non-empty, `CardValidator.kt:77`); Workpath itself accepts a 0-byte card in `cardPart`, but the store's card rule refuses it first.
- D3 F1-E refusals on ST-08 with a "Start again" action to `HubPaths.Prompt`; badge linked in the hub frame with Continue to `/panel/apps`.
- D4 F1-E does NOT draw the known-card "approve on your phone" page (it would duplicate PH's phone-link waiting page and script); Q1.

## Questions for Tuesday (each with a default)
Kit B3068A: Q1 real key: (a) later, secret store, by the product owner through a secure channel; test keys only. Q2 key source over the secret store: (a) lane F. Q3 user with no mail: (a) refused as in Workpath (`CodecFailed`, lane F maps to a refusal page). Q4 versioned key id (design D5): (a) later, with a per-tenant key. Q5 a Workpath-enrolled card's vector: (a) a later cell when the product owner supplies one. Q6 unpredicted red: (a) STOP q.
Kit B3068B: Q1 known-card phone-approve page: (a) none of its own; lane F starts PH's phone link with the hint; a "signing in as" line on PH's page after PH lands. Q2 Continue after linking: (a) the launcher. Q3 the 21 texts: (a) as written, rewordable. Q4 ST-08 also for limits and linking off: (a) yes. Q5 unpredicted red: (a) STOP q.
For Tuesday only: QT1 the drafter read the algorithm lines of the supplied library's `CardValidator.kt` (see disclosure); if Tuesday rules that read out of bounds, kit A's SPEC 3-4 fall back to A1:189's shape and CB01-CB03/CB06 become UNMEASURED interop. Default: keep (the read is what makes the codec byte-compatible, which design D5 rules).

## Step inputs (MEASURED LITERALS rule 4: each input made by an earlier step or present at BASE)
Both kits: Step 0 needs the stamped kit and `<briefs>` (BASE); Step 1 needs `<src>` tools (S6) and makes `<lane>`, `<clone>`; Step 2 writes the owned files; Step 3 needs Step 2's files (stubs from them); Step 4 needs Step 2; Step 5 needs Step 4's green; Step 6 needs Step 5's staged diff and the message; Step 7 needs Step 6 and `hosted3.py` (S6); Step 9 needs all. No step uses a file a later step makes.

## Measured facts (instrument + control)
- Tree 1229 files (`find -type f | wc -l` on the tarball), as B3063 and B3057D printed.
- Census A: `WorkpathCardBlobCodec`, `ICardKeySource`, `CardBlobCodecTests`, `CardKey` 0 files each (control `ICardBlobCodec` 4); `CB[0-9]+_` cells 0 (control `E[0-9]+_` 5). Census B: `CardSignIn` 0, `CardSignInRefusal` 0 (control `SignInPromptPage` 8; `CardRefusal` 9 files, all `CardRefusalReason` in Cards, so the longer name); `CS[0-9]+_` 0 (control `H[0-9]+_` 5).
- Blobs (`git hash-object` on tarball files; README cross-checked with the `contents` API sha): Identity README c71a0ff8f5; States README 2328769450; StatePage.cs 285dbc1d4b; StateAction.cs 72b2cac343; HubFrame.cs 5a98b01a4c; LinkBadgePage.cs d4dc5da611.
- dotnet `<project>/.tools/dotnet/dotnet --version` -> 10.0.404 (DOTNET_CLI_HOME in drafter scratch).
- words.py (kit-tools-a copy, sha256 prefix 1863886bb7e2a421) on kit A's frozen subject `Identity: Workpath card blob codec over an injected key source, test key only`: WORDS clean, rc 0; on kit B's `Panel: card sign-in end pages (badge linked and its refusals), not served`: WORDS clean, rc 0; `--control`: CONTROL FIRED 13 of 13.
- Id regexes (python `re`) over both subjects: X4nn 0, B3nnn 0; controls `_X477_`, `b3068a/x477`, `_X478_`, `b3068b/x478` fire X4nn; `b3068a/x477`, `B3068A`, `b3068b/x478`, `B3068B` fire B3nnn; `0x401`, `0xB3065` fire neither.
- Kit B prototype: a python port of `HubFrame.Render` + SPEC 2a at three profiles: `<title>Badge linked</title>` 1, Continue link 1, `tag tag-ok` 1/3/3, no form, one script, tags and attributes inside PageScan's lists, prefix before `<div class="ctx">` equal to LinkBadgePage's with the title swapped, 863/1076/1076 bytes, 0 non-ASCII. Port of the frame, not the C#.

## UNMEASURED / NOT RUN
- No code compiled, no test run (no lock held; kits say so and carry compile-first). Mutant red sets are PREDICTED, not run; each kit makes extra reds a record, a named cell that stays green a STOP q.
- Hosted Total T, guards, skipped, unit/floor and rules counts at BASE: Tuesday's S2.
- Whether the codec matches a blob a Workpath printer actually wrote: UNMEASURED (no real key, no enrolled card).
- `AesGcm.IsSupported` on the seat's macOS runner and the hosted legs: UNMEASURED (kit: STOP q if false).
- Kit B: CS02's byte-equality and PageScan on refusal pages (StatePage was not ported); fit on a 480x272 panel; panel browser rendering.
- B3069B's final owned list.

## Outside-the-fences disclosure
- Read under `<project>/1_Project_Definition/Source_Documents/2026-11-19_library-from-friday-nas-backup/OXPd/HPAM - Docs and Notes/Source Code/HPAuthenticationManager-main/.../util/CardValidator.kt`: printed by a python filter that skipped line 10 (the key literal, A1:544) and replaced every quoted literal by its length and any 24+ character run by a mask; then compared five literals by program (True/False only). Also lines 100-161 and 440-469 of `.../repository/MSEntraApiRepositoryImpl.kt` with 32+ character runs masked (null-mail handling). No key value seen, printed, copied or hashed. The project CLAUDE.md allows read-only use of the supplied source and forbids copying; the kits copy no code and tell the seat to read nothing there. `find` over `Source_Documents` by file name to locate the file (names only).
- Scratch only: tarball, tools and oracles in `/private/tmp/claude-501/s/738322810838/scratchpad/b3068/`. No git verb in any project checkout; no fetch; `gh` GET only.

## Progress log
- 18:15:57 started; 18:18:28 main read, tarball, algorithm pinned, vectors from two oracles; 18:22:13 partition sources read, F1-E shape chosen; 18:25:36 kit A first draft (20049 B, then cut to size); 18:28:35 kit A done, words.py rc 0; 18:31:13 kit B written; 18:31:58 both stamp_check rc 0 in both modes.

DRAFT B3068: DONE
