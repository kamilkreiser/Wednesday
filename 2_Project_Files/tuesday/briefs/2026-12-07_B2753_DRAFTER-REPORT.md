STARTABLE: A YES | B YES | C YES (C on Q-C1's default, which widens the sweep's owned file; see below)

DRAFTER REPORT B2753 (Tuesday s466, Mon 2026-12-07 evening). One drafter. Kit A was drafted directly; kits B and C were drafted by two forks of the drafter under the same commission and DRAFTER_RULES.md. This report re-checked each kit's stamp_check rc, size and last line.

## BLUF
- **A** `2026-12-07_B2753A_SEAT-X328_oxpd2-qr-host-login-microsoft-com.md`: 10234 B. Adds `login.microsoft.com` to `QrHosts` (`PhoneSignInPage.cs:65`) and nothing else. It also adds a new panel cell P05 (QR drawn for `https://login.microsoft.com/device`; six lookalikes refused) and two frozen mutants. Main is `f25abc4c`. stamp_check rc 0, 9 of 9 claims measured.
- **B** `2026-12-07_B2753B_SEAT-N224_nexusai-rd1083-feedback-page-url-refuse.md`: 10180 B, RD-1083, main `a7c9ec48`. The scope sentence was quoted from a Jira GET at 18:35:08 and matches the sweep byte for byte. stamp_check rc 0, 5 of 5.
- **C** `2026-12-07_B2753C_SEAT-M191_mps-442-refuse-two-tier-store.md`: 10240 B, MPSCALC-442 refusal half, main `4494f2d9`. The names half (wire names, openapi enums) is named OUT. stamp_check rc 0, 8 of 8.
- **C finding:** `ActiveSources.cs:210` is one of five store reads. All five go through `SourceDocumentChecks.EngineRead` (`SourceDocumentChecks.cs:460`): governed start, activate/rollback and stage validation as well as line 210. A refusal at line 210 alone leaves stage and activate open.
- All three kits: branch only, ONE push, no PR by the seat, READY FOR QA (Tuesday gates, squash-merges and keeps CodeQL), PRIOR WORK check, the project's CLAUDE.md read, launch level opus, and "No history.md entry, even at wrap: STATUS only".

## Per kit: lock, disjointness, questions
Disjointness: `fleet/state/s466/d2753/disjoint2753.py`, using each kit's owned set plus X326's (its lane, briefs, the M577 and the test server; X326 writes no repository file per its kit B2748B).
- Clean run: `pairs 6 overlapping-hard 0`. The one shared item is a lock, A x X326 on the OXPd heavy slots (heavy-slots reads 2; `heavy.py` arbitrates).
- Control (`--plant`, which adds A's page file to X326): `overlapping-hard 1`, so the control FIRED.
- The three kits are in three repositories.

**Kit A (X328, OXPd_2):**
- **Lock:** one OXPd heavy slot via `heavy.py`, for the build, tests, mutants and chain. No ports.
- **X326:** it is waiting for ANSWER-1 until 21:15 (its STATUS, 18:33:30). A tmux census at 18:37 showed only the `tuesday` pane by `@cockpit_name`, so X326's pane was not found by name. That control is weak; re-check at the stamp (S3).
- **Sweep B2752 overlap (it was written):** CP1 has `Hub/**` on its STOP list (:96), so no lane touches `src/Datasec.Suite.Panel/Hub/`. CP1 will own `src/Datasec.Suite.Server/README.md` (:86), the same file as A's line 292-293 edit. CP1 edits line 18, so the overlap is in the file but not on the same lines. The kit STOPs if a CP1 branch exists at Step 0. PHV2 (a design note, no code) reads `Hub/PhoneSignInPage.cs`.
- **Q-A1:** add only `login.microsoft.com`? Default yes. The Microsoft Learn device-code page (updated 2026-12-05) names no verification host, and a shortener host would redirect anywhere.
- **Q-A2:** keep the Server README line in scope despite CP1? Default yes; the README otherwise misstates the list.
- **Q-A3:** P05 as a new Fact (Hub 71 -> 72, solution 5406 -> 5407) rather than editing P01? Default yes; the commission says the existing cells stay unchanged.
- **Who chooses the address (stamp rule 15):** nobody can call this with a value they choose. The address comes only from Microsoft's start answer: `DeviceCodeSignIn.cs:192` and `:208`, `PanelPhoneSignIn.cs:94`, drawn at `:515`. The start address is configured (`DeviceCodeOptions.cs:40`).

**Kit B (N224, NexusAI):**
- **Lock:** jest lock `session-tools/locks-laptop-1017`, at most four acquisitions. No fixed ports; the jest slot edges were free at 18:36:35.
- **Q-B1:** model and gate. Default Opus (routing row C3 :93), gate G1, round 1 of 2.
- **Q-B2:** refuse or drop. Default refuse with 400 `page_url must be text`.
- **Q-B3:** the detail view for a stored value that is not text. Default: the fixed text `Page: (not a text address)`.
- **Constraint:** the landed rd1081 test lifts `showDetail` with only `esc`/`escAttr`, so the fix stays inside `showDetail`.
- **Shared file:** `scripts/verify-expected-counts.json` is owned by every NexusAI build lane; the later lander regenerates it.

**Kit C (M191, MPS):**
- **Lock:** MPS heavy slot `.tools/.heavy-lock-1|2` and `.tools/.git-lock` for the one fetch. At 18:36:38 there were no locks and 0 MPS panes.
- **Q-C1:** where the refusal goes. Default: inside `EngineRead`, which adds `SourceDocumentChecks.cs` to the sweep's single file. The alternative is the ticket's literal line 210, in `ActiveSources.cs`.
- **Q-C2:** default: no new log text or issue code; reuse the unreadable path and `DATA-IMP-002`.
- **Q-C3:** default: Opus, C3, G1.
- **OUT:** the Scale Plus wire names (NEEDS KAM 1 of sweep B2751).

## UNMEASURED / never run
- No compile, build, test, jest, mutant, CodeQL or gitleaks run in any kit. Every frozen text (A's P05 and M1/M2) is uncompiled, and each kit says so.
- A's BASE totals are RELAYED from X323 on an identical tree (`aa30e3b6`, GET).
- C's base test counts: UNMEASURED.
- B's `server.js` line pointer: carried from the sweep.
- B's neighbour census: not run.
- No pane census beyond the one tmux read.

## Outside the fences
None crossed. Reads were `gh api -X GET` under each project's own `GH_CONFIG_DIR`, one Jira GET per ticket (token in-process), and one public Microsoft Learn page (WebFetch; not a Datasec host). Nothing was written to any project, tracker, repository, card or mail. Superseded sidecar drafts were moved into scratch, not deleted.
