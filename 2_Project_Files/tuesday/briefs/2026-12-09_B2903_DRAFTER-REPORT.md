# B2903 drafter report: kit B2903A (seat X400), OXPd_2 inbound vendor JSON media types

Drafter B2903, Wed 2026-12-09 14:49-14:57 AEDT (`date`). Kit: `tuesday/briefs/2026-12-09_B2903A_SEAT-X400_oxpd2-inbound-vendor-json.md` (10152 B, ASCII, 0 non-ASCII lines; Stamp S1-S7 blank; last line `READ-WHOLE-BY-TUESDAY: ____`).

## BASE state at drafting
- GET `pulls/275` at 14:49:41: `state open`, `merged false`, head `6245848f35068a8c682bfe5a98a2ea82a6de29a3`, test merge sha `92960092...` (not a landing). **PR 275 has NOT landed**: the kit's REFUSE AT ONCE line fires until it does.
- GET `commits/main`: `b17d6619474eef5b3a782f92af78e9b5eacb094c` (unmoved).
- Stand-in read: branch `b2890a/x394r-contracts-b11-refresh` = `6245848f` (GET). Counts PREDICTED from it: hosted Total 5955 (run 48220485536, per VERDICT-X394R TESTED (6)), rules 1172. For the kit: S2 total + 6 = **5961 PREDICTED**, rules **1172 PREDICTED** (no new file).

## FOUND
- F1 confirmed at 6245848f: `Oxpd2CallbackHandler.cs:119` calls `IsJson(request.ContentType)`, `:268` exact `application/json`. All five handled operations list a vendor `+json` type first (catalogue `:12,:13,:15,:18,:20`).
- Q-c answered from code: `op` is computed at `:113` (checked `:114`), before `:119`; the smallest change is passing `op` into `IsJson`.
- Q-d from spec: every handled answer lists `application/json` beside a vendor type (`serviceTarget.openapi.json:67,158`; `accessoriesAgentServiceTarget.openapi.json:67,221`); signoutNotification answers no content. Default: unchanged. The answer header is set in Server (`CallbackEndpoint.cs:36`), not owned.
- The host passes `context.Request.ContentType` unmodified (`CallbackEndpoint.cs:28`); 415 at `:49`.
- Test file: `tests/Datasec.Suite.Adapters.Oxpd2.Tests/CallbackCellTests.cs` (B03 `:92-110`); rig `Support.cs:435-449` takes `contentType`.
- README names the media type rule at `src/Datasec.Suite.Adapters.Oxpd2/README.md:54`: owned.
- Catalogue public view: `Oxpd2InboundOperation.RequestContentTypes` (`Generated/Runtime/Oxpd2InboundOperation.cs:39`).
- PRIOR WORK (GET compare `main...<head>` over all 280 branches, filtered to the 3 owned paths): 6 branches, every one the head of a MERGED PR (GET `commits/<sha>/pulls`): b1849/wp12-oxpd2-adapter 610bb7d2 (PR 13, merged f01b907e; handler, README, test file), b1863/oxpd2-tolerant-reading b514a6b0 (PR 14, ca94ed96; README, test file), b1922/e-adapter-readme-limits b1079275 (PR 21, 0fc3344a; README), b1936/f2-store-audit-map-follow-ups b74f0f0c (PR 26, 39f57d6a; README), b1973/ta-device-token-client 4d4e933c (PR 33, 126c95e8; README), b2049/l2-device-root-chain-policy-text 77641b0e (PR 46, c6f5d36a; README). All LANDED: record, not a STOP. Open pulls: 1 (PR 275, contracts/** + Generated/**, does not touch the 3 paths). On main the handler's only commit is f01b907e.
- `matching-refs/heads/b2903a`: 0; control `heads/b2890a`: 1.
- Tools sha256 of `<src>` today equal X398's S6 values (clone 6dc83945..., heavy df9add82..., hosted3 969fe376..., mutants_c3 08e43be7..., words 1863886b...).

## TESTED
- Handler, catalogue, Oxpd2InboundOperation, README, CallbackCellTests, Support read at 6245848f via `gh api contents?ref=`; CallbackEndpoint and the two B11 service-target specs via `git show HEAD:` in the X394R seat clone (HEAD = 6245848f, rev-parse checked).
- Spec request/response media types extracted by `python3 -I` over both specs.
- `git grep -w -e VendorTypes -e VendorTypeOf` at 6245848f: none (rc 1); control `-w IsJson`: 1 file (the handler). `media.Equals` occurs once in the handler today (A1 will be the second, distinct text).
- Mutant reds reasoned against the V-cell rows (DERIVED, not run).

## NOT TESTED
- Nothing built or run; every red/green, the +6 and the counts are PREDICTED.
- Whether ASP.NET's `Request.ContentType` joins duplicate header lines with a comma (DERIVED from StringValues; V06 covers both forms).
- Whether a real Beta 11 device sends the vendor type.
- Compare file lists are capped at 300 files per branch; a branch with a larger diff could hide an owned path (none of the 280 checked for this).
- The label function of `mutants_c3.py` (cells named V01-V06 as method prefixes, as B03 etc.).

## HOW
- `gh api -X GET` only, `GH_CONFIG_DIR` passed as an env var (never opened); git read verbs (`rev-parse`, `show`, `grep`, `ls-tree`, `cat-file`) on the X394R clone and the project checkout; scratch under the session scratchpad. No `cd`, no write under `!CODING`, nothing under 4_Credentials or 3_Access_Keys opened (one tool-output spill landed there by the harness; it was not read). Wrote only these two files. No launch, push, post, stamp, mail or message.

## Launch line (for Tuesday, after PR 275 lands and the stamp)
`Datasec/OXPd2-X400`, level opus, lane `<project>/.tools/b2903a-x400`, branch `b2903a/x400-inbound-vendor-json`, kit `2026-12-09_B2903A_SEAT-X400_oxpd2-inbound-vendor-json.md`.

## Open Questions (defaults in the kit)
- Q-a exact per-operation type (a) vs any `+json` (b). Default a.
- Q-b charset rule unchanged for both types (a) vs also quoted `"utf-8"` (b). Default a.
- Q-c pass `op` (a): answered by code, `:113` precedes `:119`.
- Q-d answer Content-Type unchanged `application/json` (a) vs mirror vendor (b, Server lane). Default a.
- Q-e (new) vendor table built from the generated catalogue and throws if not exactly one entry (a) vs five hand-written literals (b). Default a; a throw would surface at the handler's first use after a regeneration that drops the type.
- BASE: PR 275 still open at drafting; the stamp must re-GET it and fill S2 with its merge sha and the measured main total and rules count.

DRAFTER B2903: DONE
