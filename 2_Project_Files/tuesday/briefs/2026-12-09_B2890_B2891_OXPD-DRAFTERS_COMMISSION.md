# B2890 + B2891: two OXPd kit drafters (Datasec / OXPd_2 only), commissioned by Tuesday s509, 2026-12-09

Kam's standing rule (live board 2026-12-09 10:23:57 + 10:25:01, verbatim: "Please use as many agents as you can to move as fast as you can on this" / "for OXPd, make this a standing rule so we can meet our Christmas deadline"). Two drafters run in parallel; each writes ONLY its own files below.

## Common
- Repo: datasecau/OXPd_2. Main now `586ff2953b9738671fd8f7eb37f8eec6aabf734c` (PR 271). Read code ONLY by `gh api repos/datasecau/OXPd_2/contents/<path>?ref=<sha>` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` into your own scratchpad. In the checkout under `!CODING`: git read verbs only. Never write under `/Volumes/Datasec_DEV/!CODING/`.
- Kit FORM: copy the structure of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md` (WHY / RULES CLOSED / CENSUS / PLACES / REFUSE AT ONCE / THE WORK / SECURITY if any / READ LIST, HEAVY, HOLDS / Questions with defaults / Stamp slots S1-S7 / `READ-WHOLE-BY-TUESDAY: ____`). Target 6-10 KB (seat briefs are short and standalone: `0_Brain/learnings/2026-12-06_seat-briefs-are-short-and-standalone-the-predecessors-handover-is-the-recipe.md`). ASCII only.
- Every behaviour sentence carries its source line (file:line at a named sha). Predicted numbers are marked PREDICTED or measured. Mutant OLD texts must occur exactly once in the file as it will stand. A rule you are unsure of is a Question with a default, never invented.
- Drafter report beside the kit: sidecar lines (FOUND / TESTED / NOT TESTED / HOW), the launch line, open Questions, and its last line as given below. Never `cd`; never discard stderr; clocks from `date` in the same command.
- Do not launch, message, post, mail, push or stamp. Tuesday stamps.

## B2890: kit X394 re-run (B11 contracts refresh), letter B2890A
- Inputs: the stopped kit `tuesday/briefs/2026-12-09_B2882B_SEAT-X394_oxpd2-contracts-b11-refresh.md`, its STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2882B_X394_STATUS.md`, the generator report `tuesday/briefs/2026-12-09_B2886_DRAFTER-REPORT.md` section "X394 RE-RUN NOTES" (apply every note), and X397's kit `..._B2886A_SEAT-X397_oxpd2-generator-b11-shapes.md` + its live STATUS `.../Briefs/2026-12-09_B2886A_X397_STATUS.md` (branch `b2886a/x397-generator-b11-shapes`, head read by GET).
- The re-run BASES ON the main that holds X397's landing (not landed yet). Draft with BASE = "S2's main (must contain X397's commit; REFUSE AT ONCE otherwise)", and give PREDICTED counts from X397's branch head as a stand-in, marked so.
- NEW lane `<project>/.tools/b2890a-x394r`, branch `b2890a/x394r-contracts-b11-refresh`; the old lane `.tools/b2882b-x394` is untouched (never deleted).
- S8 (Kam's agreement) stays as in X394: card datasec-oxpd-hp-spec-files-in-repo-1121 = b, written as TUESDAY'S READING that it covers Beta 11.
- Output: `tuesday/briefs/2026-12-09_B2890A_SEAT-X394R_oxpd2-contracts-b11-refresh.md` + `..._B2890_DRAFTER-REPORT.md`, last line `DRAFTER B2890: DONE`.

## B2891: kit for phone sign-in step S2 (+S3 if it fits one commit), letter B2891A
- Inputs: `tuesday/briefs/2026-12-09_B2881_PHONE-SIGNIN-LIVE-STEP.md` (S1-S6; S2 = `GET /p/{link}` page with its own CSP; S3 = callback branch for a held link's state), the X395 v2 kit (S1+S6, NOT landed; it adds `LinkOf`, `FindLink`, `Start`, `WaitEnd`, `StartedAt` to `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`), its drafter report `..._B2887_DRAFTER-REPORT.md` and the v1 prep `..._B2885_X395-STAMP-PREP.md` ("to S2" notes: `FindLink` returns ended links; `/p/<link>` sits in logged request paths).
- Draft against "S2's main = the main holding X395's commit" (REFUSE AT ONCE otherwise). Owned paths stay in `src/Datasec.Suite.Server/` + `tests/Datasec.Suite.Server.Tests/` (+ a new `Oxpd1/PhoneLinkRoutes.cs` if cleaner). Decide S2 alone vs S2+S3 by size; say why in the report.
- SECURITY section required (stamp item 15): for each new input (`/p/{link}` path text, callback `state`, `code`, `error`, the phone-key cookie) who else can call it with a value they choose; link text in logs (request paths) is a finding to design for, not to ignore: propose the mitigation as a Question with a default.
- S5(a) (AwayLife 10 + MatchLife 2 = 12 min vs the sign-in record's 10 min) is NOT in this kit unless the report shows S3 cannot be correct without it: then a Question with a default.
- Output: `tuesday/briefs/2026-12-09_B2891A_SEAT-X398_oxpd2-phone-link-routes.md` + `..._B2891_DRAFTER-REPORT.md`, last line `DRAFTER B2891: DONE`.

All `tuesday/briefs/` paths are under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/`.
