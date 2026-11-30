# B2320 / B2321 drafter report (read-only Agent-tool drafter, 2026-11-30 11:44-11:58 AEDT)

**BLUF.** Both kits are written. **B2320 (build) is STARTABLE once Tuesday stamps it.** Its base rule takes either case: change 2 landed (preferred) or the branch head `80970380`. The new content is already made and frozen. A program (`gen2320.py`) writes ruleset 0.1.5 and package 0.7.3 from 0.1.4 / 0.7.2. Its four hashes are pinned, and it was proven in scratch: deep diff 15 and 4 paths, 23 client copies, 0 "datasec" in the new client copies. **B2321 (deploy) is HELD by design.** MENTIONS mode waits for PR #338 to land and for B2309 to end `DEPLOYED`. CONTENT mode waits for the B2320 PR to land and pass its gate. The setting change is one command, copied from the only earlier flip (B1609 second attempt), with a before-read, an after-read and a rollback.

## What I found about content versioning (file:line at 80970380)
- Versions never change after they ship: `web/src/content/PROVENANCE.md:12`. Stamped assessments re-check the package and ruleset hashes at `AssessmentEndpoints.cs:650`, `:657`, `:684`, `:694`, `FindingEndpoints.cs:152` and `ReportingIntegration.cs:223`. Every stamped version must stay loaded (ADR-A04, `api/src/HpsmPoc.Modules.Assessment/README.md:48`).
- The API loads every file in `SeedContent/` (`appsettings.json:11`, `:14`). The web loads the client copies made by `web/scripts/client-content.mjs:12-38`. The web pins hashes in `registry.ts:24-34`. The stamp is Python canonical JSON sha256 (`canonical.ts:1-24`). The API has no hash table of its own.
- How a new version is made: PR #323 (merge `243400dd`, 45 files). It made ruleset 0.1.4 and package 0.7.2 "by program" from 0.1.3 / 0.7.1, wrote web source and API seed byte-identical, and added content-072 tests with a deep diff and a control. It moved the pointers (`registry.ts:92`, `:96`; `ruleset.ts:26-29`; `ShowcaseSeeder.cs:91`) and the hosted-demo pin in three places (`appservice.bicep:143`, `test_security_baseline.py:278`, `HostedDemoTests.cs:31`). It changed no provenance.
- The hosted draft ruleset is `HostedDemo:DraftRuleset` (`HostedDemo.cs:35`).
  - At start-up the API checks it (`Program.cs:96`) and checks the seed against it (`CheckSeedRuleset`, `HostedDemo.cs:76-81`). The API refuses to start if they differ, in either direction.
  - The start log names it (`Program.cs:98`).
  - The checked-in value is `snapshot-policy-aligned@0.1.4`. UAT's value is the same (RELAYED from B1696 and B2309).
- The 4 mentions, in exact JSON paths:
  - ruleset title
  - `remediation.action` on 13 rules (R-001, 002, 003, 005, 006, 007, 008, 009, 010, 011, 014, 015, 016)
  - the callout of module `snapshot-assessment`
  - the snapshot set description
- The title is shown on the PDF cover (`ReportModelBuilder.cs:74`, `:76`). The new action text still reads as not-a-placeholder (`placeholder.ts:7`).

## Could not measure
- vitest, lint, build, dotnet, infra pytest and the page walk on the new versions. The seat runs them.
- Where a web screen shows the ruleset title.
- Whether a Partner session may GET `/api/v1/rulesets/...` on UAT. B2321 records a refusal and falls back to the package proof.
- Zip sha256 of B2309's kept packages (only sizes taken).
- B2309's instruments may still change, because it was running. B2321 re-hashes them at Step 0.

## Models (model-routing.md)
- **B2320 builder: Sonnet**, row C2 (:92).
- **B2320 gate: G1 Opus** (:108). This is Q-4. The change moves a start-up lock.
- **B2321 deploy: Opus**, row C6 (:96).

## Questions (STOP-CLASS, each with a default)
- **Q-1. How to deploy.**
  - Default: two runs, MENTIONS as soon as #338 lands, then CONTENT after the B2320 PR lands.
  - Alternative: one combined CONTENT run, with PREV = 633e8253. That means one outage instead of two, but change 2 goes live later.
- **Q-2. The wording.**
  - Default: the four NEW texts as frozen in `gen2320.py`. They drop the company and say "a security policy baseline" in place of "the Datasec Policy Composer".
  - Changing the wording means re-freezing the hashes.
- **Q-3. Internal provenance text.** It still names the company: 108 sourceRefs, 5 section notes, the header notes and 1 question note. All of it is cut from every client copy, but it is still in the API's full view for Admin and Consultant roles.
  - Default: leave it. This matches change 2 and the 0.1.4 precedent.
- **Q-4. Gate tier for the B2320 PR.**
  - Default: G1 Opus.
  - Alternative: G2 Sonnet.
- **Q-5. The UAT sample customers HP sees.** Their findings are stamped 0.7.2 / 0.1.4, so they will still show "(the Datasec baseline)" after CONTENT. The seed is idempotent, so only a demo reset would re-score them, and a reset is a data write nobody has approved. Also, after the flip, a snapshot in progress on 0.7.2 is refused at submit (PR #323 Deploy note 1).
  - Default: no reset in either kit. B2321 measures the per-customer counts and the screenshots. Tuesday puts a reset card to the product owner with them.
