## What

Two new content versions, made by a frozen program from the previous ones: ruleset `snapshot-policy-aligned@0.1.5` (from 0.1.4) and package `playbook-placeholder@0.7.3` (from 0.7.2). Four texts drop the company name; nothing else in either file moves (a deep-diff test proves 15 paths in the ruleset and 4 in the package). The pointers that name the current version move with them, including the hosted demo pin in the infrastructure template and its tests. Older versions are untouched and stay loaded.

| # | Where | Old | New |
|---|---|---|---|
| C1 | Ruleset title (`snapshot-policy-aligned` 0.1.5; executive PDF cover and its stamp) | Customer snapshot: DRAFT rules aligned to the Datasec Policy Composer (for HP to vet) | Customer snapshot: DRAFT rules aligned to a security policy baseline (for HP to vet) |
| C2 | One-sentence action of 13 findings (R-001, R-002, R-003, R-005, R-006, R-007, R-008, R-009, R-010, R-011, R-014, R-015, R-016) | Apply the HP Security Manager settings listed for this finding (the Datasec baseline). The detailed action wording is being finalised. | Apply the HP Security Manager settings listed for this finding. The detailed action wording is being finalised. |
| C3 | Callout on the Playbook snapshot page (`playbook-placeholder` 0.7.3, module `snapshot-assessment`) | These customer snapshot questions are a DRAFT proposed by Datasec and aligned to the Datasec Policy Composer, for HP to vet. The questions, their weights and the results they give are not approved. | These customer snapshot questions are a DRAFT, aligned to a security policy baseline, for HP to vet. The questions, their weights and the results they give are not approved. |
| C4 | Snapshot set description (0.7.3) | DRAFT for HP to vet: 16 questions proposed by Datasec, aligned to the Datasec Policy Composer and grouped by who answers them. The wording, the weights and the results are not approved. | DRAFT for HP to vet: 16 questions, aligned to a security policy baseline and grouped by who answers them. The wording, the weights and the results are not approved. |

## Why

The product owner asked for the remaining Datasec mentions to be removed; the replacement wording is the coordinator's. Versions are immutable (finished assessments re-check their hash), so the words live in new versions; assessments stamped with 0.1.4 / 0.7.2 keep their old wording.

## Deploy notes

- **The setting is changed by the deploy, not by this PR.** This PR changes only the checked-in value (`infra/modules/appservice.bicep`, its test, the API tests' constant).
- The API refuses to start when the seed's ruleset and `HostedDemo__DraftRuleset` differ, in both directions, so the new API and the setting `snapshot-policy-aligned@0.1.5` must ship together. The new API with the old setting logs the start line naming 0.1.4 and then stops on the seed check ("The hosted demo seed would score its samples with snapshot-policy-aligned@0.1.5, which is not HostedDemo:DraftRuleset (snapshot-policy-aligned@0.1.4) ..."), on every start, even with the seed already in the database; the old API with the new setting stops at once ("HostedDemo:DraftRuleset 'snapshot-policy-aligned@0.1.5' is not a loaded ruleset; refusing to start.").
- Once the setting names 0.1.5, a snapshot in progress on 0.7.2 is refused at submit (422 `ruleset.not-approved`) and stays in progress.
- The showcase seed is idempotent: existing samples keep their 0.7.2 stamps and wording until the demo is reset. No reset is part of this change.
- The API package gains exactly two `SeedContent/` files (`playbook-placeholder.0.7.3.content.json`, `snapshot-policy-aligned.0.1.5.ruleset.json`) and changes no other `SeedContent/` byte. The start log names `snapshot-policy-aligned@0.1.5`, and a start is healthy only when the "Hosted demo seed:" line follows it.
- Nothing in this PR deploys: the workflow runs build and test on a pull request and on main, and on main keeps a deploy package as an artifact; deploying it is a separate step.

## Proof

Red first (the new tests and moved pins failed on the base for missing files and pointers), then green. Unit suite 4345 -> 4357 passed (0 lost, 12 added, 10 titles renamed with their version). dotnet 0 failed (module tests +5, API tests +7); infra 332 as at base. Local page walk: `/playbook/snapshot-assessment` reads 0 mentions where the base reads 2. Not run locally: the 8 e2e shards, `api on SQL Server`, CodeQL (hosted CI runs them).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
