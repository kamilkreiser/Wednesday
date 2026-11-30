STARTABLE: YES (once stamped; with slot 4 reading W2 and W3 "NOT RULED" the seat stops at Step 2 by design, before any access to the demo)

# B2364 DRAFTER REPORT: kit SEAT-C115, Composer demo deploy of main 58ccf134 (Part D) and the rebuild of EXAMPLE A and B (Part E)

Read-only drafter (Opus), commission `2026-11-30_B2364_COMPOSER-DEMO-DEPLOY-AND-EXAMPLES-KIT_COMMISSION.md` read whole. Clocks from `date`: first instrument 21:36:24 AEDT, last 21:4x AEDT (before the kit was written). Kit: `2026-11-30_B2364_SEAT-C115_composer-demo-deploy-and-examples.md` (150 lines, 12 lines with four underscores: 11 slots plus the last line). Sidecar `.measured`: `stamp_check.py <kit>` printed `stamp_check: 73 claims, 73 measured, 0 not measured`, rc 0.

## BLUF
- **The kit is B1608's runbook re-pinned to `58ccf134`, plus Part E.** Part E replays the rehearsal's own 44 snippets against the demo through a demo copy of the rehearsal's driver. The copies are made by a program that allows exactly 9 substitutions (names and date, expiry, tenant id, ids file, folders) and refuses any other difference.
- **The deploy card is the product owner's own card for this changed release.** I printed it with `decision_queue.sh show datasec-composer-demo-deploy-new-release-1130`: status ruled, `choice='a'`, `ruled_ts=2026-11-30T21:33:42.708608+11:00`, and its option a detail word for word as the commission quotes it. The CONTENT_HASH refusal is met only through slot 2. The kit names no card id; Tuesday prints it at the stamp.
- **The range is small and clean.** 6 one-parent commits and 64 files. There are 0 migration, compose, docker, contract, scripts, DEPLOY.md and package paths. There are 12 `content/` paths, which are the release itself. Each of the 6 PRs has a gate at its merged head (6 of 6). CodeQL reads success on 6 of 6 squashes, and there are 0 open alerts and 0 open PRs.
- **Open item for the stamp (Q-1):** two looks that ship with main are named on no card. W2 is #134, the policy PDF and Word footer cut with three dots; C-161 says "no ruling of the product owner is claimed". W3 is #85, the exception register at 7.2 pt with new word breaks. The deploy card's text names neither. The kit defaults to STOP at Step 2 unless slot 4 covers them. W1, the hint text, is on its own words card: `datasec-composer-justification-hint-words-1130`, choice a, ruled 2026-11-30T08:49:33.

## Facts re-measured (instrument, result)
- `gh auth status` (project `GH_CONFIG_DIR`) reads kamilDatasec active. `git/ref/heads/main` reads `58ccf1343afd7550cbf320c4c02862276575c6bd` (21:36:24). `git/commits` gives tree `37709d59...` and one parent `3222c898`. `b4681297` has tree `7e6e405b...` and one parent `27adb709`.
- `compare/b4681297...58ccf134`: ahead 6, behind 0, 6 commits with one parent each. 64 files: 45 modified, 19 added. +44465 -3189. Paths by area: `content/` 12, migrations 0, `apps/web/src` 2.
- `git/trees?recursive=1` (truncated false):
  - Blobs: 974 at `b4681297`, 993 at `58ccf134`.
  - Migrations: 27 at both, with the name and blob digest equal (`744e647c22b59545`).
  - Blobs equal at both: `compose.yaml` `fc6b69a2`, `Dockerfile` `40a2e426`, `DEPLOY.md` `01832905`, and all 6 api-contract files.
- `DEPLOY.md` raw at `58ccf134`: 764 lines, sha256 `c5169c14...faa26` (equal to what B1608 and C114 recorded).
- `CONTENT_HASH` raw: release-demo `05070f1d...3f047` at `b4681297`, `5db37614...2c1d` at `58ccf134`. Release-draft `62cf4932...97b6`, then `5679855b...f104`.
- PRs, from `pulls/<n>` and the first line of each gate's VERDICT.md:

| PR | squash | head | gate | verdict |
|---|---|---|---|---|
| #85 | `3638da61` | `2a58dc5` | B1818 | GO WITH FINDINGS |
| #131 | `423516cb` | `6aa6a5f` | B1951 | GO WITH FINDINGS |
| #132 | `8b9ab200` | `ceff5cf` | B1962 | GO |
| #133 | `d06508f8` | `7e10c62` | B2035 | GO |
| #134 | `3222c898` | `75d2789` | B2117 | GO WITH FINDINGS |
| #135 | `58ccf134` | `694f74c` | B2305 | GO WITH FINDINGS |

- CodeQL check-runs: both analyzers success on 6 of 6 squashes.
- Code-scanning alerts: open on main 0 (control: fixed 20). Open PRs: 0. `pulls/9999` answers 404.
- Markers, raw `contents`, each count before (at `b4681297`) and after (at `58ccf134`):

| marker | file | before | after |
|---|---|---|---|
| new hint text | ControlDetail.tsx | 0 | 1 |
| old hint text | ControlDetail.tsx | 1 | 0 |
| `footerFirstLine` | policy-document.ts | 0 | 2 |
| `EXCEPTION_FONT_SIZE` | policy-document.ts | 0 | 3 |
| `isCamelBoundary` | pdf-fit.ts | 0 | 2 |
| `renderedTextCredentialShapes` | engine `index.ts` | 0 | 1 |

- Release-demo `bundle.json` patch: +269 -0. Its keys are `sm`, `item_id` and `sub_setting_ids` (55 each), plus source rows. No label text was added.
- From the rehearsal clone, read-only at `58ccf134`:
  - `authz.ts:119` is `getRunningContentRelease: ["content_manager", "platform_admin", "consultant"]`.
  - `b110-create-policy-dom.test.tsx:494` reads "S2 warns on a due date in the past, and still creates".
- Model routing: C6 is line 96, G1 is line 108, and `models_latest.json` line 17 is `claude-opus-5-5`.
- Port 18751: `lsof` rc 1. 0 SEAT kits of 11-29 and 11-30 name it (control: 18741 is named by 1, C113's). Composer panes live: 0.
- `EXPIRING-GRANTS.md`: line 60 (the TUESDAY row) holds the NOT list with "read-only content releases". Line 71 (the FRIDAY row) excludes "a content release that makes engagements read-only".
- Prepared inputs (scratch `fleet/state/s351/d2364/proto/`, sha256 in the kit's table): `c115_readback.sh`, `c115_agree.py`, `driver_demo.mjs`, `e00_read_tenant_and_approvers.js`, `e01_running_release.js`, `make_demo_set.py`, `pins.json`.
- Prototype runs of the prepared inputs, scratch only:
  - **`make_demo_set.py`:** with D 2026-12-01 it printed `DEMO-SET: OK 45 files ... lines changed 8; expiry 2027-12-01`. With 2026-11-30 it printed `... lines changed 7; expiry 2027-11-30`.
  - **Its 5 controls each fired with rc 3:** a pin changed by one character, an upper-case tenant id, a wrong-case evidence name, a month 13, and an existing output folder.
  - **Compile checks:** 45 of 45 built files and both new snippets compile as async bodies (a broken-body control was caught). `check_c115.py` passes `py_compile`. `driver_demo.mjs` passes `node --check`. `c115_readback.sh` passes `sh -n`.
  - **`c115_readback.sh`:** its manifest loop ran on fixtures and a planted extra file read `only-in-dir 1`.
  - **`c115_agree.py`:** on C114's real capture with the markers renamed it printed `AGREE=YES` (control `AGREE=NO`). It refused a capture cut at the end (rc 1).
- **Two defects I fixed in my own builder during the prototype:**
  1. A date of 2026-11-30 tripped a check, because the rehearsal's name contains the demo name as a substring. I replaced that check with split/join plus a changed-line count.
  2. Snippet 18 needs the signed-in tenant state. So E00 is self-contained, using a copy of `pc.signIn` that a program showed equal to the helpers' own. E01 ends signed in as the consultant in the demo tenant.

## Chain inputs (each step's inputs come from an earlier step or exist at BASE)

| step | inputs | produced by |
|---|---|---|
| Step 0 | kit, slots, 7 prepared inputs | Tuesday's stamp; drafter scratch (BASE) |
| Step 1/2 | GitHub reads; B1608 `words_*` scripts | BASE (B1608 evidence) |
| Step 3 | `c114_step1.sh`, `c114_agree.py` | BASE (C114 evidence) |
| D1–D9 | B1608 scripts (renamed); the archive | BASE; D6 builds the archive from the scratch clone |
| D7 | `c115_readback.sh`, `c115_agree.py`, `c114_step2.sh` | Step 0 copy; BASE |
| E1 | `driver_demo.mjs`, E00 → tenant id → `make_demo_set.py` → demo 57, then E01 | Step 0 copies; E00's answer |
| E2/E3 | demo snippets; `ids.json` | E1's build; snippets 18 and 59's answers |
| E4 | `check_c115.py`; exports; 56 and 62 `.out.json` | E1; E2/E3 |
| E5 | `c114_step2.sh` | BASE |

## D-decisions (the kit's D-1 to D-7; Tuesday accepts or changes them in slot 8)
D-1 pins S. D-2 uses B1608's access: run-command reads, plus a temporary key and NSG rule closed before Part E. D-3 gives the examples B14's names with the run date. D-4 treats W2 and W3 as NOT RULED by default. D-5 allows one attempt. D-6 runs Part E only after Part D is GREEN and access is closed. D-7 moves no old engagement.

## Q-questions for Tuesday (each with a default)
- **Q-1 (slot 4):** do W2 (the #134 footer cut in the policy PDF and Word file) and W3 (the #85 exception register at 7.2 pt and the camel-case breaks) need the product owner's own looks card? Or does the deploy card of "main 58ccf134" cover them? Default: NOT RULED, so STOP at Step 2. The same footer treatment on the change report was approved on 2026-11-16 ("Ship the footer as built"). That is context for your reading, not a cover.
- **Q-2:** should the rebuilt examples be named with the run date (D-3)? Default: yes, B14's form.
- **Q-3:** what hard stop (slot 5)? From records: B1608's deploy ran about 35 minutes from Step 0 to temp access closed (11:41 to 12:16 AEDT). The rehearsal walk of both examples with exports ran about 55 minutes (18:30 to 19:25). PREDICTED: 2.5 to 3 hours in all with the reads.
- **Q-4:** after Part E, may a rollback still be considered without the product owner? Default: no. D5 step 1 sends any version on `5db37614` to him first.
- **Q-5:** if the demo's sign-in page lacks the `security-reviewer` or `customer-approver-a` choice (UNMEASURED on the demo), the default is STOP. Should the seat be allowed to map them by visible label instead? Default: no.

## UNMEASURED / NEVER RUN
- Anything on the VM or the demo site. That covers: the D5 rollback-archive test, the migrate "registered" lines on the VM, `npm ci` caching, and the `composer.prev` state now. B1608 left it at `d70edf70`, RELAYED.
- Route A and Route B for a content-release change. The rehearsal did not move back, so whether the `05070f1d` registration line reads "already registered" on a rollback is UNMEASURED.
- The demo users `security-reviewer` and `customer-approver-a`, and whether the first approver option is "Synthetic customer approver A".
- Every demo snippet, `driver_demo.mjs`, E00 and E01 against the demo.
- The E5 values (2 and 4) are PREDICTED.

## Outside the fences (disclosure)
1. **I read inside a `4_Credentials` folder once.** I used the Read tool on `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude/projects/.../tool-results/bij0t6rcn.txt`. That is the harness's saved copy of my own `cat` of the B1608 kit, which was too long for the terminal. Its content was the B1608 kit, not a credential. A second oversized output was saved there too (the B1608 STATUS), and I did not open it. After that I kept every output small.
2. **One Bash call was refused by the no-cd hook** before running: I had typed `cd /dev/null` by mistake. Nothing ran.
3. **The `gh auth status` output showed the token masked** (`gho_****`). It was not written to any file.
4. Allowed reads, listed for completeness: `decision_queue.sh show` on two exact Datasec ids, into scratch; `git --no-optional-locks show/grep/rev-parse` in `.tools/b2334a/clone`; `lsof`; `tmux list-panes`.
5. **Scratch writes** went only under `fleet/state/s351/d2364/`: compare and tree JSON, raw files, card prints, proto inputs, prototype runs and fixtures. Superseded runs were moved with `mv`; nothing was deleted.
6. **No az, no ssh, and no HTTP to the demo or any host.** GitHub was read with `gh api -X GET` only. Outside scratch I wrote only the kit, its `.measured` sidecar and this report.
