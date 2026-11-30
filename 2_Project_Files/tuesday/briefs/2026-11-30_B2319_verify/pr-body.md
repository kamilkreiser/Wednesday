## What

Removes the word "Datasec" from the 23 display strings held in code (screens, messages, the sample notices, the PDF report cover, readiness line and PDF author, the page description), and updates the 9 test lines that pin them. 25 files, +33 -33.

| Where | Before | After |
|---|---|---|
| Feedback dialog hint and lead | "Something to ask Datasec"; "Tell Datasec what works ..." | "Something to ask us"; "Tell us what works ..." |
| Feedback dialog note | "Datasec keeps it with your sign-in." | "We keep it with your sign-in." |
| Messages after sending (5) | "Datasec's Jira board", "the Datasec team" | "the project team's Jira board", "the team" / "e-mail" |
| Admin review page lead and approval message | "Datasec's Jira board" | "the project team's Jira board" |
| Snapshot result, finding detail | "the Datasec SME" | "the subject-matter expert" |
| Scoring refused message | "once Datasec has approved the rules" | "once the rules are approved" |
| Offer sheet | "once Datasec's offer content is supplied" | "once the offer content is supplied" |
| Sample notes (estimate, CSV line, notice in banner and Revenue results) | "not HP or Datasec pricing/figures" | "not HP pricing/figures" |
| Automation metrics (two screens) | "needs Datasec's baseline hours" | "needs the baseline hours" |
| Page description | "Digital proof of concept (Datasec)" | "Digital proof of concept" |
| PDF cover line (both reports) | "Prepared by Datasec" | "Prepared with the HP Security Playbook Web Platform" |
| Readiness report | "verified by Datasec or HP" | "verified by HP or anyone else" |
| PDF author | "Datasec" | "HP Security Playbook Web Platform" |

The product owner asked for the remaining mentions to be removed; the replacement wording is the coordinator's.

## Not in this change

The versioned content packages are immutable and are a separate change. Four mentions remain in them: the draft snapshot ruleset title, the recommended-action sentence shared by 13 findings (both in the snapshot ruleset, which also shows on the executive report), and two lines of the Playbook snapshot module. No stored or versioned content is altered here. Provenance notes, READMEs, model prompts, schema descriptions and code comments are unchanged.

## Packages

Changes both deployable packages: web (21 files) and API (three strings in `api/src/HpsmPoc.Modules.Reporting`). Merging to main does not deploy; the workflow builds and tests only.

## Proof

- Test lines first: 8 of the pinned tests fail on the old source and pass on the new (47 of 47 in the six files).
- Unit suite by test id: lost 0, added 0, changed 0 at 4345 tests. Lint, typecheck and build pass; dotnet build and test totals equal the base on all five projects.
- Local page walk on the mock API, 12 pages and the feedback dialog: "datasec" 0 times in visible text, titles and descriptions (base: 11 visible, 1 in every description).
- Not run locally: the browser end-to-end shards (one line edited), the SQL Server API runs, infra and code scanning; the checks on this pull request run them. The PDF cover was not rendered; the strings are proven in the built library and by the Reporting tests.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
