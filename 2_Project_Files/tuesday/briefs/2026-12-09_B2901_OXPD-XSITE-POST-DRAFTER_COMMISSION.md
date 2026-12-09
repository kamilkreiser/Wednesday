# B2901: OXPd kit drafter, cross-site POST refusal on `/p/{link}` (Datasec / OXPd_2 only), commissioned by Tuesday s511, 2026-12-09

Kam's standing rule (live board 2026-12-09 10:23:57 + 10:25:01, verbatim: "Please use as many agents as you can to move as fast as you can on this" / "for OXPd, make this a standing rule so we can meet our Christmas deadline"). One drafter; it writes ONLY its two files below.

## Why this lane exists
Stamp prep B2897 (`tuesday/briefs/2026-12-09_B2897_X398-STAMP-PREP.md`, section 7 and finding F6) found that kit X398's `POST /p/{link}` has no Origin or Sec-Fetch-Site check: a page on any site can auto-submit a form to `https://<host>/p/<link>`, spend the link and send the phone to Microsoft without ever showing `RenderLink`'s warning (`HB/HubStrings.cs:271`), the kit's stated mitigation for a forwarded link. Tuesday stamped X398 with that gap as a LIMIT (its S4, QS = a) and committed to close it in its OWN lane before any OXPd lab deploy. This is that lane: seat X399, kit letter B2901A. Closing it is TUESDAY'S DESIGN CALL inside the product owner's option-3 ruling (card datasec-oxpd-security-defaults-530035-1208 = b); write it as Tuesday's, never as Kam's.

## Inputs (read whole)
- X398's stamped kit `tuesday/briefs/2026-12-09_B2891A_SEAT-X398_oxpd2-phone-link-routes.md` (Rules 5, 7, 9; CENSUS; its Stamp S1 and S4 win over its body).
- B2897 prep sections 5, 7, 13 (F6).
- X398 is NOT landed: it is building now on branch `b2891a/x398-phone-link-routes` from main `b17d6619474eef5b3a782f92af78e9b5eacb094c`. Read its branch head by GET when it exists; until then draft from the kit's Rules. Draft with BASE = "S2's main (must hold X398's squash: GET its PR merged; REFUSE AT ONCE otherwise)", counts PREDICTED from X398's numbers (hosted 5981, rules 1175), marked so.

## The rule to draft (a starting proposal; every piece needs its source line or becomes a Question with a default)
A `POST /p/{link}` whose `Sec-Fetch-Site` header is present and not `same-origin`, or whose `Origin` header is present and not `https://<Suite:HostName>` (exact, case rule stated), answers 404 `RenderEnded()`, nothing spent (`Spend`/`begin` never called, link stays Linked), no Set-Cookie. Absent headers: allowed (say why: old browsers; the phone's own page posts same-origin). Questions to settle with defaults: (Q-a) 404 RenderEnded vs 403 RenderNotFinished; (Q-b) `Origin: null` handling; (Q-c) does the GET page's form need anything (e.g. it already posts same-origin: cite HB line); (Q-d) Referer fallback (default: none); (Q-e) host name source and comparison (Suite:HostName vs request Host).
- Cells (new class in a NEW test file, or appended to X398's `PhoneLinkRouteCellTests` only if that file is landed: say which): cross-site Sec-Fetch-Site, foreign Origin, `Origin: null`, same-origin control spends, no-headers control spends. Each asserts link state after.
- One or two mutants on the new guard's anchor, each with its red list; OLD texts exactly once in the file as it will stand.
- SECURITY section (stamp item 15): who else can call this with a value they choose; three inputs not of the tested shape (e.g. header case, duplicate headers, a same-site sibling subdomain).
- OWNED PATHS: `src/Datasec.Suite.Server/Oxpd1/PhoneLinkRoutes.cs` (M), the test file, `src/Datasec.Suite.Server/README.md` phone section only. Anything else: STOP.

## Common (as B2890/B2891's commission, `tuesday/briefs/2026-12-09_B2890_B2891_OXPD-DRAFTERS_COMMISSION.md` "Common": read it and follow it)
- Read code ONLY by `gh api repos/datasecau/OXPd_2/contents/<path>?ref=<sha>` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` into your own scratchpad; git read verbs only in any checkout; never write under `/Volumes/Datasec_DEV/!CODING/`; never open files under any `4_Credentials` or `3_Access_Keys`.
- Kit FORM: copy X398's kit structure; target 6-10 KB; ASCII only; every behaviour sentence carries file:line at a named sha; predicted numbers marked PREDICTED; a rule you are unsure of is a Question with a default.
- Lane `<project>/.tools/b2901a-x399`, branch `b2901a/x399-phone-link-xsite-post`, seat X399, launch name `Datasec/OXPd2-X399`, level opus.
- Do not launch, message, post, mail, push or stamp. Tuesday stamps. Never `cd`; never discard stderr; clocks from `date` in the same command.

## Output
`tuesday/briefs/2026-12-09_B2901A_SEAT-X399_oxpd2-phone-link-xsite-post.md` + `tuesday/briefs/2026-12-09_B2901_DRAFTER-REPORT.md` (sidecar lines FOUND / TESTED / NOT TESTED / HOW, the launch line, open Questions), report's last line `DRAFTER B2901: DONE`.

All `tuesday/briefs/` paths are under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/`.
