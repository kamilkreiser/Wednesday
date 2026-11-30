# B2315 drafter report (read-only Agent-tool drafter, 2026-11-30 10:42:34 to 11:01:17 AEDT)

## Kit
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2315_SEAT-H185_hpsmpoc-remove-other-datasec-mentions.md` + `.measured`. **STARTABLE after B2308 has pushed (it has: `8268d714`) and the H184 pane is done.** It works either way B2308 lands; its base rule (Case L landed / Case N not landed) is decided at Step 0 by program.

## Scope decision (STOP-CLASS, needs Tuesday): the 4 content-package mentions are carved out
- The 27 census places split into **23 in code** (this kit) and **4 in versioned content** (the ruleset title, the action sentence shared by 13 findings, and the 2 lines of the Playbook snapshot module).
- Content versions are immutable: `PROVENANCE.md:12` says "A new version, not an edit: versions are immutable (RS-02) and stamped assessments re-check the hash". Editing 0.7.2 or 0.1.4 in place would break the hash re-check.
- Removing the 4 therefore needs new versions `playbook-placeholder@0.7.3` + `snapshot-policy-aligned@0.1.5`. Measured wiring that would move:
  - web: the source, client and SeedContent copies; `registry.ts:33` hash stamps; `lib/ruleset.ts:12`; `client-content.mjs` SOURCES; a PROVENANCE row; a new content test.
  - api: `ShowcaseSeeder.cs:91` `SnapshotPackageVersion`; `HostedDemo.cs:35`.
  - infra: `appservice.bicep:143` and `test_security_baseline.py:278` `HostedDemo__DraftRuleset`.
- **No database migration** (seed content is files). **But the deploy then needs a UAT app-setting change** (`HostedDemo__DraftRuleset` 0.1.4 -> 0.1.5). The B2309 runbook forbids that without the product owner's word.
- Older versions (0.5.0 to 0.7.1, 0.1.0 to 0.1.3) still render for assessments stamped with them and can never change. The site chooses them by the version stamped on each assessment (`registry.ts` keeps every version, "0.6.0 stays for what is stamped with it", PROVENANCE line 13).
- **Q-1 default:** this kit ships the 23. The 4 follow in a separate kit (new versions + a deploy that changes one app setting, with the product owner's word). Tell him that old stamped assessments keep their old wording.

## Before -> after (all 23; Tuesday's wording)
| # | Where | Before | After |
|---|---|---|---|
| 1 | Feedback dialog, "A question" hint | Something to ask Datasec | Something to ask us |
| 2 | Feedback dialog lead | Tell Datasec what works, what doesn't, or what is missing. ... | Tell us what works, ... |
| 3 | Feedback dialog note | Datasec keeps it with your sign-in. ... | We keep it with your sign-in. ... |
| 4 | after sending (held) | ...It goes on to Datasec's Jira board only if it is approved. | ...the project team's Jira board... |
| 5 | after sending (received) | It is on Datasec's Jira board and was e-mailed to the Datasec team. | It is on the project team's Jira board and was e-mailed to the team. |
| 6 | after sending (sent) | It was sent to Datasec's Jira board and the Datasec team. | It was sent to the project team's Jira board and e-mail. |
| 7 | after sending (switched off) | Sending it on to Datasec's Jira board and e-mail is switched off... | ...the project team's Jira board... |
| 8 | after sending (queued) | ...queued to go to Datasec's Jira board and e-mail... | ...the project team's Jira board... |
| 9 | Admin feedback review lead | Approve sends one on to Datasec's Jira board. | ...the project team's Jira board. |
| 10 | Admin, after Approve | Approved. It will go to Datasec's Jira board in the next few minutes. | ...the project team's Jira board... |
| 11 | Snapshot result, no ruleset | When the Datasec SME's rules exist, ... | When the subject-matter expert's rules exist, ... |
| 12 | Finding detail, no rationale | ...Playbook content the Datasec SME has not authored yet. | ...the subject-matter expert has not authored yet. |
| 13 | Scoring refused message | ...complete it again once Datasec has approved the rules. | ...once the rules are approved. |
| 14 | Offer sheets, Inclusions | ...once Datasec's offer content is supplied. | ...once the offer content is supplied. |
| 15 | Revenue, one-customer estimate | Sample model: not a quote, and not HP or Datasec pricing. | ...not a quote, and not HP pricing. |
| 16 | Revenue CSV download, first line | Sample model: not HP or Datasec figures | Sample model: not HP figures |
| 17 | Automation metrics (customer) | ...needs Datasec's baseline hours. | ...needs the baseline hours. |
| 18 | Automation metrics (dashboard) | same | same |
| 19 | Page description (link previews) | Digital proof of concept (Datasec): clickable prototype, synthetic data. | Digital proof of concept: clickable prototype, synthetic data. |
| 20 | Sample notice (Revenue results, Prototype banner on 5 pages, "Sample" tag hover) | ...These are not HP or Datasec figures, rates or commitments. | ...These are not HP figures, rates or commitments. |
| 21 | PDF cover, both reports | Prepared by Datasec | Prepared with the HP Security Playbook Web Platform |
| 22 | Readiness PDF | ...Nothing in it was verified by Datasec or HP. | ...Nothing in it was verified by HP or anyone else. |
| 23 | PDF file properties, Author | Datasec | HP Security Playbook Web Platform |
Census addition: the sample notice (row 20) also appears in the Prototype banner on `/revenue`, `/revenue/results`, `/services`, `/services/implementation` and `/services/managed`. It is the same string; the census's section 6 named only its other two places.

## Measured (scratch `fleet/state/s347/d2308/g/h3` = B2308 head `8268d714` + these edits)
- Red-first: the 9 test edits on the old source give 8 failed | 39 passed (47). All edits: 47/47.
- Unit suite: 4345/4345; lost 0, added 0, changed 0 against main (control lost 1). Lint, typecheck and build rc 0.
- Diff: 25 files, +33 -33. `client-content.mjs` regenerated exactly 1 copy.
- dotnet (SDK 10.0.404 at `.tools/dotnet-10.0.404`; `.tools/dotnet` fails `sdk-not-found` against `global.json`): build rc 0; tests rc 0 at base (B2308 head) and at head, each tree: Rules.Tests 164/164, Assessment.Tests 302 passed + 9 skipped of 311, Reporting.Tests 865/865, Feedback.Tests 478/478, Api.Tests 2348 passed + 13 skipped of 2361; failed 0 everywhere; base and head equal (the Api.Tests run took 6 to 7 minutes per tree).
- Page walk on the loopback mock: "datasec" in visible text, title and meta description reads 0 on all 12 routes and the Feedback dialog at h3. The B2308 head reads 11 (control), and main d8a1de6d reads 26. Screenshots:
  - head: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2308/shots-2315-head/`
  - main: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2308/shots-2315-main/`
  - B2308 head: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2308/shots-2315-b2308head/`
- What remains in code, not user-visible: collateral provenance (2), READMEs (3), narrative model prompts (3), schema descriptions (2).

## Not measured
- e2e (one line edited, T9) and SQL Server API tests: hosted CI runs them.
- A rendered PDF: needs the API and a database. The cover, line and Author are proven by source and by the API tests.
- npm audit steps (registry).

## Models
- Build: Sonnet, routing row C2 (`model-routing.md:92`).
- Gate: G2 (`:109`).
- The content follow-up kit (Q-1) touches infra and a hosted setting. Its build can stay C2 Sonnet; its deploy is C6 Opus (`:96`).

## Questions for Tuesday (STOP-CLASS, each with its default)
- **Q-1** Content mentions: default = a separate kit (new versions 0.7.3/0.1.5, plus a UAT setting change at deploy, which needs the product owner's word). Not in this kit.
- **Q-2** PDF cover: default "Prepared with the HP Security Playbook Web Platform". "Prepared for HP" would be false on a customer report, and dropping the line leaves an empty cover slot (`Layout.cs:127` prints it).
- **Q-3** Feedback wording: default "us" / "the project team".
- **Q-4** Sample notes: default "not HP figures/pricing". This drops the statement that they are not Datasec's either; the "Sample"/"not a quote" meaning stays.
- **Q-5** Gate: G2.
- **Noticed, not in scope:** the admin feedback review page title quotes a person's first name (`APPROVAL_TITLE`, the text `FeedbackReview.test.tsx:90` holds). It is visible to admins. Not touched.
- **Deploy:** "once done. deploy" covers both changes. B2309 as drafted carries only B2308's range, so it needs re-pinning to the main that holds both squashes (its moved-main rule would otherwise STOP on `api/src/`). Default: Tuesday re-stamps B2309 with TARGET = main after both land, and its D-7 words check expects the 23 + 2 strings. Its `api/` "unchanged" premise no longer holds, so the API package then really changes (3 strings in the Reporting module).

## Fences kept
Wrote only the kit, its sidecar, this report and scratch under `fleet/state/s347/d2308/`. `!CODING`: reads only, plus a `ditto --clone` read of b1695's node_modules (earlier). `gh api -X GET` only. No Jira this round, no az, no hosted URL, no mail.
