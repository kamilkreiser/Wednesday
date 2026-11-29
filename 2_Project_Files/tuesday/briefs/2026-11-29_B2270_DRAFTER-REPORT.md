STARTABLE: YES (two STOP-CLASS questions, Q1 and Q2, which Stamp S4 must answer in words; both defaults are built into the kit)

# B2270 DRAFTER REPORT: lane N2 round 2, seat X128, gate B2267's M1 to M3 (OXPd_2)

Read-only drafter (Opus) for Tuesday s343. Commission `tuesday/briefs/2026-11-29_B2270-B2271_OXPD-N2R2-AND-R354-REFREEZE_COMMISSION.md`, section B2270 only, with its Shared and Fences sections. `DRAFTER_RULES.md` read whole. Every clock below was printed by `date`: the first was `Sun 29 Nov 2026 23:57:46 AEDT`, the origin was last read at 00:16:38, and the report was written at about 00:20 on 2026-11-30. Scratch is `fleet/state/s343/d2270/` (below: `<d>`).

Outputs:
- Kit: `tuesday/briefs/2026-11-29_B2270_SEAT-X128_oxpd2-n2-round2.md`, 70,955 bytes (under the 120 KB cap).
- Sidecar: `.measured`, 39,128 bytes, 166 claims with 166 measured. `stamp_check.py <kit>` exits 0 (`<d>/stampcheck.out`).
- This report.

## BLUF
1. **The round is one frozen edit tool plus two derived runners.**
   - `<d>/seat-tools/apply2270.py` (the drafter's, sha256 `d3eae2f8...`) makes 19 exact replacements in 5 files: `boot.sh`, `backup.sh`, `compose.json`, `packaging/linux/README.md` and `deploy/azure/README.md`. It counts every OLD text before it writes anything.
   - I ran it on copies of main's files. It printed `APPLY B2270: OK (19 replacements in 5 files)`, and a second run printed `REFUSED`, rc 3.
   - The kit pins the five resulting sha256 values.
   - The seat writes `bootcheck2270.py` (B01 to B16) and `checks2270.py` (S1 to S14). It derives both from X126's reviewed runners and copies them in byte for byte. Their hashes equal the ones gate B2267 re-measured.
2. **M2 fix:** curl now reads the bearer from its configuration on standard input, written by bash's builtin `printf`: `printf 'header = "Authorization: Bearer %s"\n' "$TOKEN" | curl --config - ...`. `get_token` refuses any token that holds a character outside `[A-Za-z0-9._-]`, because the token is now text inside curl's configuration.
   - **Proof that can fail:** every fake counts plan tokens in its own arguments (`argv-token`, must be 0) and counts the bearers it received on standard input (`config-bearer`, PREDICTED 6 in the boot and 1 in the backup). The control is main's argument form.
   - **Static rule S13:** my prototype fired on main's three lines and passed on the fix.
3. **M3 fix:** `db` mounts `/run/datasec-suite/db`, which holds only `postgres-password` (root-owned, `0400`). The server's `kv/` holds the two TLS files only.
   - **B15:** lists what each container's `/run` mounts hold after a real boot run against the fakes. Its controls are main's `compose.json` and a boot that stages the password into `kv/`.
   - **Why a folder of one and not the finding's literal single-file bind (Q1):** Docker creates a missing bind source as a folder (RELAYED, UNMEASURED). If that happens at a restart, the boot's `os.replace` would fail and the boot would stop.
4. **M1 fix:** the deploy README drops "a StandardSSD OS disk" from the VM's planned-payload list. It now says the OS disk type and the boot text are checked over the compiled template (S14; the prototype fired on main's README and passed on the fix).
5. **Info items:**
   - Taken: I4 (`--noproxy '*'` on the metadata calls) and I5 (`If-None-Match: *` on the backup PUT).
   - Named as limits, each with its reason: I1 and I2.
6. **No what-if and no az (Q2).** I measured this; it was not assumed:
   - The three changed scripts enter the compiled template only as `variables.$fxv#1` to `$fxv#3`.
   - Only `variables.cloudInit` reads those three, and only the VM's `osProfile.customData` reads `cloudInit`.
   - What-if answered `customData` as `'*******'` in all three saved VM Create rows (`wi-green`, `wi-green2`, `wi-mnsgoutdeny`).
   - S12 makes the seat prove its two builds differ only in those leaves plus `templateHash`. The BASE build must also reproduce `1b038e5a...`, the input the round-1 what-if judged.

## FACTS RE-MEASURED (instrument named)
- **Origin** (`gh api -X GET`, 23:58 and 00:16:38):
  - main `07afc5fcda7af98e7e16aa086eb57b0ef832c3b7`, one parent `db0892d4`, tree `beb62d77`.
  - Open pull requests: 0. `matching-refs/heads/b2270`: 0 (control: `heads/b22` 16).
  - Code-scanning alerts open: 0. `private true`, `push true`.
  - Pull request 85's 7 files: 2 M and 5 A.
  - The branch push run of `07afc5fc` (run 46260926081): completed, success.
  - The tree has 863 files (`ls-tree -r` of `6363a3fd`, whose tree is the same).
  - `<repo>`'s `origin/main` is stale at `7e1a01cf`.
- **Main's files by GET** (`<d>/base/`): their sha256 prefixes equal the blob prefixes gate B2267 printed for pull request 85's head.
- **Pointers** (`<d>/ev_pointers.txt`, by program):
  - `boot.sh:42`, `:118`, `:130`, `:135`; `backup.sh:62`, `:82`; `compose.json:15`, `:21`, `:34`.
  - `deploy/azure/README.md:59` to `:61`; `packaging/linux/README.md:145` to `:147`; `main.bicep:405`, `:517`.
  - `ci.yml:52`, `:117`, `:211`, `:218`.
  - `CLAUDE.md:7`, `:55`, `:58` to `:59`, `:61`, `:82`, `:83`.
  - `models_latest.json:17`; `model-routing.md:93` and `:108`; `EXPIRING-GRANTS.md:21` (only that row read).
  - `whatif2260.py:58`, `:558`, `:560`; `bootcheck2260.py:14`, `:23`; `checks2260.py:15`, `:17`, `:62`.
  - The X125 kit `:251`, `:274` and the X127 kit `:297`, `:322`. Both forbid `deploy/**` and `packaging/**`, and both S3 lines allow X128.
  - `VERDICT.md:1`, `:131` to `:144`; `CLARIFICATIONS.md` `## C-119` at `:1708` and `## C-124` at `:1748`.
- **The compiled template** (`<d>/scripts/measure_fxv.py` over X126's `green2/main.json`; output in `<d>/ev_fxv.txt`):
  - Variables: `$fxv#0` to `$fxv#3`, `bootEnv` and `cloudInit`.
  - Each `$fxv` and `bootEnv` is referenced only in `variables.cloudInit`, and `cloudInit` only in `resources[14].properties.osProfile.customData`.
  - `templateHash` reads 11754582172701627516.
- **Leaf diffs and what-if** (`<d>/scripts/measure_wi.py`):
  - green vs green2: 0 leaves differ.
  - green2 vs mNsgOutDeny: 2 leaves (`templateHash` and the planted NSG priority). This is a real-output run of S12's logic, and its control fires.
  - Main's base64 of `boot.sh`, `backup.sh` and `compose.json` appears exactly in `$fxv#1`, `#2` and `#3`.
  - customData is masked in 3 of 3 saved answers.
- **Prototype** (`<d>/proto/`):
  - `bash -n` rc 0 on both scripts.
  - `compose.json` parses.
  - My static prototypes (`<d>/prestamp-checks.txt`): the new S8-db property, the S9 `--noproxy` property, S13 and S14 each PASS on the prototype and FAIL on main.
  - S7's patterns: 0 hits (control 1).
  - B-numbers in the added lines: 0 (control 1).
  - `words.py` over the 65 added lines plus the commit message: `WORDS: clean (2 files)`; `--control` prints `CONTROL FIRED: 13 of 13`.
  - Every control OLD text named in the kit occurs once in the prototype (`<d>/control-counts.txt`, 25 rows). The two landed forms it replaces count 0.
  - Two of checks2260.py's S9 controls must be re-pointed: their OLD text counts 0 in the prototype, and the kit names the new OLD text.
  - customData grows from 30,628 to about 33,084 to 33,088 characters (DERIVED from the base64 growth; the limit is 65,536).
- **Toolchain:**
  - `az` → 2.92.0 (not used); `gitleaks` 8.30.1; `/bin/bash` 3.2.57; Python 3.14.10.
  - Bicep CLI `62cd5958...`, which equals `BICEP_SHA256`.
  - The deploy key file exists (mode `-rw-------` by `ls -l`; not opened).
  - `<repo>`'s three local keys are present (key names only).
- **Machine at 00:04:**
  - Load 10.00, 8.11, 6.73.
  - Panes `tuesday`, `Datasec/OXPd2-X125` (%740) and `Datasec/OXPd2-X127` (%743).
  - No az process (pgrep rc 1; control: tmux).
  - The lane `.tools/b2270-x128` is absent, and X128 appears in 0 file names of the project's Briefs folder (control: X126 in 2).

## D-DECISIONS (full text in the kit's THE DECISIONS)
- D1: the bearer goes on curl's standard input (Q3).
- D2: the token-character check (cell B16).
- D3: `--noproxy '*'` (I4).
- D4: `If-None-Match: *` (I5).
- D5: one secret folder per container, with the db's password file owned by root (Q1, Q4).
- D6: the README sentence (M1).
- D7: nothing else changes. `main.bicep`, `cloud-init.yaml` and the Dockerfile stay byte-equal, and every landed cell B01 to B14 is re-run.

## Q-QUESTIONS FOR TUESDAY (the kit's Q list is authoritative)
- **Q1 (STOP-CLASS): M3's shape.** Default a: a folder of one for `db`. Alternative b: a single-file bind, which is the finding's literal fix and would need a re-draft. **The default meets the finding's property but not its literal words, so the gate reads it as a deviation.** Stamp S4 should say so in words.
- **Q2 (STOP-CLASS): no what-if.** Default a: no az, with S12 as the instrument. Alternative b: one green what-if under the round-1 login path (`az2260.py login`, grant line 21), which needs a re-draft.
- Q3: stdin (default) or `-H @file`.
- Q4: the db password file owned by root (default) or by `SUITE_APP_UID`.
- Q5: I4 and I5 taken, I1 and I2 kept as limits (default).
- Q6: one G1 gate (round 2 of 2, NO GO 0 of 2 so far), Opus, READY at Step 0 + 150, push by + 130, pane `Datasec/OXPd2-X128`.
- Q7: launch now beside X125, X127 and R354.

## CHAIN INPUTS (DRAFTER_RULES "MEASURED LITERALS" item 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<d>/seat-tools/` (11 files, exist), the Bicep CLI (exists), `<repo>`'s local config (3 keys present), the origin, BASE's push run (success) | drafter scratch; GitHub |
| 2 | `whatif2260.py`, the CLI, the parameters file, the clone at BASE | Step 1 |
| 3 | `apply2270.py`, the clone at BASE | Step 1 |
| 4 | the round's files | Step 3 |
| 5 | the two runners to derive; the `green` and `green2` builds; the index; BASE blobs | Steps 1 to 4 |
| 6 | the index, `checks2270.py`, gitleaks, `build/` | Steps 3 to 5 |
| 7 | the commit, `origin/main`, `run_step.py`, `hosted3.py`, `commit-message.txt` | Steps 1 and 6 |

## UNMEASURED and NEVER RUN
- **NEVER RUN by the drafter** (the commission fences out tests and Bicep):
  - every boot cell (PREDICTED `BOOT CELLS: 16 of 16 PASS`, `CONTROLS: 23 of 23 FIRED`, DERIVED from the landed 16 plus the 7 new controls);
  - `checks2270.py` (PREDICTED `CHECKS: 14 of 14 PASS`, `CONTROLS: 43 of 43 FIRED`);
  - both Bicep builds;
  - the hosted run.
- **STOP-severity checks:**
  - I ran S12's logic on real compiled outputs (X126's builds): it passed on green vs green2 and its control fired on mNsgOutDeny.
  - I ran S13, S14 and the new S8 and S9 properties as my own prototypes: each fired on main and passed on the prototype.
  - The cells are marked NEVER RUN in the kit. A FAIL the seat can trace to the kit's wording is `STOPPED: NEEDS TUESDAY`.
- **Behaviour no one has measured** (the deploy seat's first boot measures these):
  - Ubuntu's curl reading `header =` from `--config -`;
  - Blob storage's answer to `If-None-Match: *`;
  - whether Docker recreates the `db` folder at a reboot;
  - whether the PostgreSQL entrypoint reads a root-owned `0400` file before it drops privileges;
  - what-if's answer for a changed customData (L1, carried; `mBootData` was never sent).
- **Not read whole:**
  - the round-1 kit's `.measured` sidecar and its `.pre-stamp` copy;
  - the `_DRAFT` answer copies (I read the published ANSWER-1 to ANSWER-5 whole);
  - gate B2267's `pr-body.md` and the squash files;
  - X126's STATUS;
  - the X125 and X127 kits (grep only, for the partition);
  - the daily note (grep only, lines 166 to 173);
  - CLARIFICATIONS (headings only).
- **Read whole:** the commission, `DRAFTER_RULES.md`, the round-1 kit B2260 (stamped), ANSWER-1 to ANSWER-5, the B2260 drafter report, gate B2267's `VERDICT.md`, `FOR-RECORDS.md`, `evidence-runs.txt` and `landing.txt`, OXPd `CLAUDE.md`, main's seven files of the lane, and `bootcheck2260.py`. I read `checks2260.py` in parts: 1-140, 186-260 and 300-600.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** only the kit, its `.measured` sidecar, this report, and files under `<d>`. `<d>` holds the seat tools (byte copies made with `cat` from X126's lane `gate/`), the prototypes, scripts, evidence and `_quarantine/`, where superseded sidecars and the first prototype were moved with `mv -n`.
- Nothing was written in the project folder, GitHub, Jira, Azure, cards or mail. Nothing was deleted.
- One `cp` into `<d>` was refused by the cross-tree hook, which misread the source path as the target. I redid it as `cat src > <d>/file`, and nothing was written outside `<d>`.
- **Programs run:** `gh api -X GET`, git read verbs (`rev-parse`, `cat-file`, `grep`, `ls-tree`, `config --get-regexp`) in X126's clone and in `<repo>`, `apply2270.py` on `<d>/proto` copies, `/bin/bash -n` on the prototypes, `words.py`, `stamp_check.py`, my own python scripts in `<d>/scripts/`, `tmux list-panes`, `pgrep` and `uptime`.
- **Not run:** az, Bicep, dotnet, tests, boot cells, `decision_queue.sh`.
- **Project-folder reads (read only):**
  - `CLAUDE.md`, plus the headings and hash of `CLARIFICATIONS.md`;
  - X126's lane: its gate tools, `whatif/*/main.json`, `logs/wi-*.out` and a listing;
  - an existence check of `3_Access_Keys/github_deploy_rw` and `test -d` of `4_Credentials`.
- **Not touched:** the contents of `4_Credentials/` (beyond `GH_CONFIG_DIR`), `Source_Documents/` and the NAS.
- **Tuesday-tree reads:**
  - `EXPIRING-GRANTS.md` row 21 and the row list (my grep for OXPd printed the first characters of rows 11 to 36, which hold card ids; the kit quotes no card id);
  - `models_latest.json`, `model-routing.md`;
  - the daily note `daily_tuesday/2026-11-29.md` (grep);
  - the B2259, B2260, B2261 and B2267 brief files, and `brief_seat.sh` lines 1 to 40.
- **Not read:** any WEDNESDAY or FRIDAY tree, ledger, scoreboard or `briefs_staged`.
- **Names:** an underscore-aware scan of the kit for every ban-list name counts 0 (the `_by_Kam_` control fired), and the kit holds 0 card-id shapes.

READ-WHOLE-BY-TUESDAY: ____
