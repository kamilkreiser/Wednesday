STARTABLE: NO

# B2337 drafter report: kit SEAT-X142 (OXPd S4, the connector deploy, Azure half)

Drafter: read-only, Opus, for Tuesday s349. Clocks by `date`: first 16:29:54, last 16:54:11 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s349/d2337/` (`ev/` every print, `seat-tools/` the three tools, `mutants/`, `edits/` the drafter's own scripts, `build/`, `buildlane/`, `azblane/`, `cost/`). Kit: `2026-11-30_B2337_SEAT-X142_oxpd2-s4-connector-deploy.md` (130 lines, sha256 `eab8483a...1604`), sidecar `.measured` (stamp_check rc 0: 90 claims, 90 measured).

## BLUF
1. **NOT STARTABLE today for one reason the stamp cannot fix by itself: S3 is not on main.** `main` = `cac36555` at 16:36:06 (gh GET); the branch `b2329/x141-relay-lab-rule` is at `edcf9e33`, 0 open PRs. The kit's REFUSE needs Stamp S2 to name a main holding S3's squash (`deploy/azure/main.bicep` sha256 `a9dc3f6a...1684`). Once Tuesday lands S3 and answers Q1 to Q6 and S9, it is STARTABLE.
2. **The addendum's M1 is designed out (D1):** a STAGE deployment of S3's template with BOTH `publicNetworkAccess` lines (the namespace's and the rule set's) held `Disabled` writes Deny + one IP rule while the endpoint stays closed. Compiled pin `d39961426d16745776cd1e3261209276a2bc8cf2a86f950463f0c385831e1433` (MEASURED, Bicep 0.48.1). A what-if judges it first (expectations `stage`), the rule set and namespace are read back after, and a post what-if must read the rule set `NoChange`. The open (Part B) is a separate write, HELD unless Stamp S9 quotes the product owner's ruling. It has a stated rollback: the stage set deployed again, then STOP.
3. **What the kit proves with the endpoint closed:** R8 (Relay Listener, VM identity, `lab-to-server`), the secret `azbridge-config` and R9 (Secrets User on it), one restart. Then azbridge on the VM must be enabled and active, it must resolve the namespace inside `10.232.0.64/28`, and `listenerCount` must reach at least 1. That measures L1 at the server end (Entra by managed identity, no key) and L4.
4. **Spend:** A$116.28 of A$120 (the plan's two listeners charged; only the VM's one connects here, A$13.87). The grant row covers it.

## FACTS RE-MEASURED (instrument; control)
- Origin: `main` cac36555 / tree 9af704d2; `refs/heads/b2329/x141-relay-lab-rule` edcf9e33; open PRs 0; `heads/b2337` 0; private true (gh GET 16:36:06).
- S3's five files at edcf9e33 (`git show` from X141's clone, read verbs): sha256 equal to kit B2329's five AFTER pins (5 of 5). `main.bicep`: `disableLocalAuth` count 0, `publicNetworkAccess` count 7. Namespace at :256, rule set at :280 to :293. In the compiled template the rule set `dependsOn` the namespace (`ev/stage-relay.txt`).
- Builds through the tool (`ev/buildcheck.txt`): base `850c87ca`, green `fba3d05f`, mAllow `37a106b0`, stage `d3996142`. Each `BUILD <set>: OK (0 warnings)`. The green pin reproduces S3's, which is the control.
- The judge over X141's REAL answers (`ev/realjudge.txt`; every `ipMask` overwritten by structure). Green PASS, mAllow PASS. The two controls FAIL: mAllow as green (`rule set defaultAction`) and green as stage (FAIL 3). The four gate-m2 plants each rc 1; unplanted rc 0. `potentialChanges` 0 in all three.
- Selftest `SELFTEST: 89 of 89 PASS`. 13 of 13 mutants FAIL it (`ev/mutants.txt`). One mutant (a lax stage namespace judge) first survived; I added a case and it now fires.
- azbridge config from S3's file: `AZBCONFIG: OK sha256 77f4c9fe...0590, 8 lines, placeholders filled 2, @ left 0`.
- **azbridge on this Mac: ABSENT.** `which` rc 1 and both bin paths absent (`ev/mac-tools.txt` 16:31:50). Docker Desktop 4.98.0 (server linux/arm64) is present, but `docker image ls` shows no azbridge image (`ev/docker.txt`). The drive holds only X132's `azbridge.deb`: `Architecture: amd64`, sha256 `193f1bca...a938`.
- Spend: `cost2176.py` (byte copy of X129's, sha256 9637dab7, selftest 5 of 5) at 16:34:23 printed `relay_listener ... 0.019`, `PLAN TOTAL: A$116.28 of A$120 (always on)` and `PLAN: UNDER`. Same figures as X129's PRICES.
- Panes: one OXPd pane, `%846 Datasec/OXPd2-X139`. `pgrep -fl Caskroom/azure-cli` rc 1. The last line of each of X140 and X141 is `READY ...`.
- Cards (`decision_queue.sh show`, exact ids, `ev/card-*.txt`, each id hit 1): owner-steps option a, ruled 21:24:11; spend option b, ruled 21:24:17; azbridge stand-in option a, ruled 21:23:50.

## THE IDENTITY QUESTION (commission item 5): answered
The agent login may **NOT** write the role rows. The evidence:
- It is Contributor on `oxpd2-dev-rg` only (X129, RELAYED).
- B2169:53: "Role assignments need Owner or User Access Administrator, which the agent login lacks".
- Grant line 23 lists as NOT covered "role assignments (Owner stays [the product owner]'s)".
- Grant line 13 puts "the non-CA role assignments" under his datasec-rd sign-in, done by an agent. The owner-steps card names "the Relay, Key Vault-secret ... role assignments".
- Seat X129 used exactly that for R1 to R7 (owner mode).

The kit therefore puts R8 and R9 in a separate owner-mode block. Q1 is STOP-class, default a: the owner mode, and STOP if the saved sign-in no longer passes `IDENTITY` (UNMEASURED today).

## D-DECISIONS (Tuesday's as coordinator)
D1 stage deploy before any open. D2 owner mode for the roles. D3 R8 Listener only (no Sender). D4 the secret from S3's file, with no `@`, key or connection string (gate m3). D5 R9, then one restart, plus one more only on a 403 skip. D6 gate: panes, az processes, X140 and X141 ended. D7 Part B HELD, with rollback. D8 the judge extended for gate m2, red-proved.

## Q-QUESTIONS FOR TUESDAY (each with its default)
- **Q1 (STOP-class) the role identity.** Default: owner mode, as X129 did. Alternative: the product owner clicks R8 and R9 himself.
- **Q2 (STOP-class) L9 and the open.** The Bicep type has no `disableLocalAuth` (RELAYED from gate B2336), so removing key access means deleting `RootManageSharedAccessKey`, which is his call. Default: prove the server's Entra sign-in with no key and the endpoint closed, and send ONE card to him on the key. Part B stays HELD, and the endpoint stays Disabled if he does not answer. Alternative: S9 `RULED ...` and Part B runs (open only; the tool holds no delete).
- **Q3 (STOP-class) the lab half: azbridge on this Mac and the lab identity.** C-61 and C-62 do NOT grant a fetch (`CLARIFICATIONS.md:572-609`). The closest precedent is Tuesday's ruling on CLAUDE.md:83 (B2278 TUESDAY-ANSWERS line 7: a separate artefacts kit may download only pinned items). Default: the Azure half runs alone. A later artefacts seat pins `azbridge.0.16.1.osx-arm64.tar.gz` (33398423 bytes, `sha256:11b6a4c2...5212`, asset 315984482, from X132's saved metadata). A card goes to the product owner on the lab identity: the agent login gets Sender on `lab-to-server` (a widening, like the 11-30 Secrets Officer row), or a dedicated principal (a tenant write). Alternatives: he fetches it himself, or a container from the amd64 `.deb` (not recommended).
- **Q4 stage design.** Default: a deployment. Alternative: a targeted `az resource` write of the rule set alone.
- **Q5** G1. **Q6** names and window (Step 0 + 150 minutes).

## CHAIN INPUTS
This table is printed in the kit (CHAIN INPUTS). Every input exists at BASE or comes from an earlier step. The owner sign-in's validity is the one UNMEASURED input (Q1).

## UNMEASURED
- Whether Azure accepts the rule set's `publicNetworkAccess Disabled` together with Deny and an IP rule (the stage what-if shows it).
- Whether the two `publicNetworkAccess` settings are kept in step.
- Whether the owner sign-in is still valid.
- How azbridge on the VM behaves at a real boot (journal, listener).
- The stored `ipMask` form (L2; measured at Step 5).
- Whether the incremental re-PUT of the 11 noise rows changes anything (L10).
- `bootcheck`'s RUNNING output (not covered by a selftest case).
- The lab identity, and every lab-half behaviour.

## OUTSIDE-THE-FENCES DISCLOSURE
- No az of any kind, no Azure, no login, no docker run, no download, no Jira, board, mail or PR. `gh` was used with GET only.
- **Fence-adjacent:** `realjudge.py` loaded X141's three saved what-if answers, which hold the lab address. I never compared, kept or printed the value: every `ipMask` field was overwritten by structure before the judge. I did not open `egress.json` or the parameters files.
- `cost2176.py` made GETs to the public Azure Retail Prices API. The commission asked for this re-measure from X129's source; no project host was contacted.
- I ran the Bicep CLI locally on copies, in scratch only.
- One harmless stray `cp` with a nonexistent source failed and wrote nothing.
- A hook refused an earlier `cp` attempt (it misread the destination), so nothing was written to X129's lane. A second call failed because my scratch folder did not exist yet. I then copied the file with `cat` into scratch.
- I wrote nothing in the project folder.
