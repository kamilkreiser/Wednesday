# B2308 / B2309 drafter report (read-only Agent-tool drafter, 2026-11-30 10:04 to 10:21 AEDT)

## Kits written
- Build: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2308_SEAT-H184_hpsmpoc-platform-label.md` (161 lines) + `.measured` (stamp_check 53/53). **STARTABLE** once stamped.
- Deploy: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2309_SEAT-D70_hpsmpoc-uat-deploy-label.md` (109 lines) + `.measured` (stamp_check 64/64; many lines are honestly UNMEASURED/RELAYED because TARGET does not exist yet and the drafter made no az or hosted call). **HELD** per the 10:07:29 amendment: header says so; Step 0.2 refuses unless S2 quotes the product owner's approval words with a clock after the screenshots. `<<MAIN_SHA40>>` slot in title and S4.
- Before stamping, Tuesday should keep a `.pre-stamp` copy of B2309 (its Step 0.3 control greps the `.pre-stamp` for the `<<MAIN_SHA40>>` slot).

## Census (main d8a1de6d, 1566 blobs; tarball file count = tree API count; `census.py` joins `"..." + "..."` splits, ignores case/space; positive control `Datasec implementation path` = 3)
IN SCOPE (edited):
1. `web/src/components/home/phase-flow.ts:66` caption (source)
2. `web/src/components/home/phase-flow.ts:67` label (source)
3. `web/src/components/home/PhaseFlow.test.tsx:16` label (test)
4. `web/src/components/partner/PartnerDashboard.text.test.tsx:49` caption + label (test; label spans into line 50 `"tform..."`, not edited)
5. `web/src/components/partner/PartnerDashboard.text.test.tsx:98` same (test; line 99)
6. **`web/src/productName.test.tsx:171`** (NOT named in the commission): positive-control list requires `components/home/phase-flow.ts` to carry "HP Security Services Playbook"; the old label was its only such string. Measured red after the source edit alone; Edit 5 drops that one list entry.
Totals: label string 4 hits / 3 files; caption 3 hits / 2 files; plus 1 dependent test. 0 hits in web/e2e, api, infra, scripts, .github, README/docs, content packages.
OUT OF SCOPE (unchanged, by Tuesday's rule 3): `phase-flow.ts:19` eyebrow "Datasec implementation path" (same section, visible in the screenshot above the cards); the 11 "(Optional Datasec services touchpoint)" marks; all other Datasec text (feedback texts, SME notes, PartnerDashboard literal's other Datasec words); "Security Services Playbook" (637 lines / 64 files: the product name and HP content packages); `client-content.test.ts:214` and `productName.test.tsx:154` (a path string and a probe, not labels).

## Measured in Tuesday's scratch (`fleet/state/s347/d2308/`, git-ignored)
- Three-file vitest: base 23/23; red-first tests-only 3 failed; source edit 1 failed (productName control); all edits 23/23.
- Whole web unit suite base vs head: 4345/4345 each, by id lost 0 / added 0 / changed 0 (control lost 1). Lint, typecheck, build rc 0 at head.
- Local app `HPSM_API_MODE=mock npm start -- -H 127.0.0.1 -p 9931`: screenshots at 1280 and 390 read the new caption and label, old strings 0; main control on :9932 read the old pair `[1,1]`. Drafter's PNGs: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2308/shots-head/home-view-1280.png`, `.../home-banner-1280.png`, `.../home-view-390.png`, `.../home-banner-390.png` (usable as a preview for the product owner now, if Tuesday wishes). Servers stopped; 9930-9949 listeners 0.
- Jira: GET-only JQL (`jsearch.py`, token not printed): no ticket for this change. **No ticket; Tuesday files one.**
- Deploy side: UAT runs 36c557ad (B1696, newest of 47 deploy rows). PREV packages kept in `.tools/b1696/repo/out/deploy-packages/36c557ad.../`, hashes equal B1696's; **PREV's CI artifacts are gone (404): the kept folder is the only way back.** Range PREV..d8a1de6d = #334, #335, #336 (never deployed to UAT); `deploy-from-ci.sh` blob unchanged, `deploy-package.py` changed (#335 live-check favicon allowance, #336 docstrings).

## Not measured
- npm audit steps (registry) at head; the 8 e2e shards; CodeQL. Hosted CI on the PR covers them; the dated picomatch exception lapses after 2026-12-18.
- Anything on UAT (fence): live build id, settings, activity log, the B1696 instruments' fitness for this range, TARGET packages and build id.
- That `deploy-package.py verify` at TARGET accepts PREV's packages (B2309 Step 0.5 makes the seat prove it).

## Models (model-routing.md)
- B2308 build: **Sonnet**, row C2 (line 92): four files + local build + browser fails the local predicate; L3 (line 82) does not fit. Gate: **G2** (line 109), Sonnet.
- B2309 deploy: **Opus**, row C6 (line 96); gate tier G1 (line 108) applies to anything deploying.

## STOP-CLASS questions for Tuesday (each with a default)
- **Q-1 (product name rule).** A 2026-10-21 ruling set one product name, "HP Security Services Playbook", wherever a person reads it (`productName.test.tsx` header); the new label drops "Services". Default: the product owner's 2026-11-30 words win for this banner; Edit 5 trims the control list; mention in the showing that the banner no longer uses the full product name.
- **Q-2 (gate).** Default G2 (Sonnet gate); alternative G3 (no gate).
- **Q-3 (caption reading).** Default: Tuesday's reading stands (caption also loses Datasec); the screenshots let the product owner veto it.
- **Q-4 (eyebrow).** "Datasec implementation path" sits in the same section as the banner and will appear in the screenshots. Default: unchanged (rule 3); ask the product owner when showing.
- **Q-5 (deploy scope).** The UAT deploy also ships #334-#336 for the first time (a deploy-script live-check change and CI-only/docstring changes). Default: accept; B2309 D-10 and the closed list cover it.

## Fences kept
Wrote only the two kits, their sidecars, this report and scratch under `fleet/state/s347/d2308/`. `!CODING`: reads only (ls, cat, shasum, git rev-parse/remote/config --get/check-ignore/status via --no-optional-locks) and one `ditto --clone` READ of `.tools/b1695/head/web/node_modules` into scratch. GitHub: `gh api -X GET` only. Jira: GETs only. No az, no hosted URL, no mail, no post, no delete.
