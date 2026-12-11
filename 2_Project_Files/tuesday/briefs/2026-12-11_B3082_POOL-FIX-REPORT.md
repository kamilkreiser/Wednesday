# B3082 POOL FIX REPORT: /Volumes/DEV-Working/Agent-Pool (pre-first-commit)

Fixer B3082 for Tuesday, working from audit B3081 (`2026-12-11_B3081_POOL-AUDIT.md`, read whole).
Clock (printed by `date`): started around `Fri 11 Dec 2026 20:01:27 AEDT`, last proof `Fri 11 Dec 2026 20:02:18 AEDT`.
Writes: only under the pool folder, plus scratch under `/private/tmp/claude-501/s/285198160596/scratchpad/b3082/`. No `git add` or commit in the pool, nothing deleted.
Pre-fix copies of all 13 edited files are kept at `<pool>/_quarantine/2026-12-11/<path>.pre-B3082`. That folder is gitignored and shows as `!!` in `git status --ignored`.
Pool git state after the fixes: still 36 untracked `??` entries, no commit, and no `pool.denylist` in `.git/config` (`git config --get-all pool.denylist`, rc 1 = none).

## 1. Deny-list moved out of the shared .git/config (FIX-FIRST 1)
**Files changed:**
- `tools/pre-commit` (rewritten), then copied to `.git/hooks/pre-commit` (`cmp` identical).
- `README.md` step 3 (rewritten).
- `proposals/README.md` steward step 5: the steward uses its own list only, and each seat guards its own proposal.

**What the hook does now:**
- Reads only `POOL_DENYLIST`, which the committing seat sets in its own session.
- Unset or empty means REFUSED, with the how-to: `export POOL_DENYLIST=<absolute path to your seat's denylist.txt>`, and a note never to store it in git config or a pool file.
- A `pool.denylist` entry in git config also means REFUSED. The value is not printed, and the message says to run `--unset-all`.
- New `--worktree [<root>]` mode, so a seat can check a proposal by hand.
- All code that read `git config --get-all pool.denylist` is removed.

**Proofs** (S = the scratch dir, P = the pool):
- **Planted word.** Scratch copy of the pool with `roles/checker/planted.md` holding `zorblax`; S/planted_denylist.txt = `zorblax`.
  `POOL_DENYLIST=S/planted_denylist.txt bash S/poolcopy/tools/pre-commit --worktree`
  ```
  REFUSE denylist roles/checker/planted.md:1:This line carries the planted word zorblax for the guard.
  files checked: 37, files refused (rule hits): 1
  RESULT neutral_guard: FAIL
  pre-commit REFUSED by neutral_guard.sh (rc 1). Move client facts to your seat overlay; never into the pool.
  P1 planted rc=1
  ```
- **Variable unset.**
  `env -u POOL_DENYLIST bash S/poolcopy/tools/pre-commit --worktree`
  ```
  pre-commit REFUSED: POOL_DENYLIST is not set (no seat deny-list, so the guard cannot run).
    Set it in YOUR OWN session only, then commit again:
      export POOL_DENYLIST=<absolute path to your seat's denylist.txt>   (several lists: colon-separated)
    Never store the path in git config or in any pool file; the pool is shared across seats.
  rc=1
  ```
  The same refusal comes in staged (real hook) mode: `GIT_DIR=S/poolcopy/.git GIT_WORK_TREE=S/poolcopy env -u POOL_DENYLIST bash S/poolcopy/tools/pre-commit`, giving `P6 staged unset rc=1`. That scratch repo came from `git init` only; nothing was added.
- **Config entry present.** A `pool.denylist` entry was set in the scratch repo only.
  ```
  pre-commit REFUSED: a pool.denylist entry is stored in the shared git config (its value is not printed).
    Remove it: git -C <pool path> config --unset-all pool.denylist
  P4 config-entry staged rc=1
  ```
- **Real pool against the client words.** S/client_words.txt = datasec, secuura, oxpd, nexusai, hpsm.
  `POOL_DENYLIST=S/client_words.txt bash P/tools/pre-commit --worktree`
  ```
  neutral_guard: Fri 11 Dec 2026 20:01:35 AEDT root=/Volumes/DEV-Working/Agent-Pool mode=worktree tokens=5 from 1 list(s)
  files checked: 49, files refused (rule hits): 0
  RESULT neutral_guard: PASS
  rc=0
  ```
  - Run directly as `bash P/tools/neutral_guard.sh --denylist S/client_words.txt`, it gives `P3 guard direct rc=0`.
  - The 49 files are the 36 pool files plus the 13 quarantine copies. The guard scans those too, and they are clean.
- **Hit counts.** `grep -r -i -F --exclude-dir=.git <word> P | wc -l` gives: datasec 0, secuura 0, oxpd 0, nexusai 0, hpsm 0.
- **Positive control.** The same grep for `owasp` gives 16. `POOL_DENYLIST=S/control_word.txt` (`owasp`) through the hook gives `files checked: 49, files refused (rule hits): 10` and `RESULT neutral_guard: FAIL`, with 32 REFUSE lines and `P3 control rc=1`.

## 2. Scripts called with `bash <path>` (FIX-FIRST 2)
**Files changed:**
- `tools/pre-commit`: the guard is called as `bash "$top/tools/neutral_guard.sh"` in both modes.
- The Step 0 line in `roles/checker/TEMPLATE.md`, `roles/middle-tester/TEMPLATE.md`, `roles/code-qa/TEMPLATE.md` and `roles/security-qa/TEMPLATE.md` now reads `bash <pool>/tools/pool_sources_check.sh`.
- `README.md` §41 now says `bash tools/pool_sources_check.sh`, and step 3 has a new rule: "call every pool script with `bash <path>` (or `python3 -I <path>`)".
- `trials/README.md` now says `bash selftest/run.sh`.
- `proposals/README.md` now says `bash tools/neutral_guard.sh`.

**Not changed, already safe:** `trials/selftest/run.sh` calls `python3 -I "$SC"`. `pool_sources_check.sh` calls curl and `python3 -I -` only.

**Proofs:**
- In the scratch copy, `chmod -x` was applied to `tools/*.sh` and `tools/pre-commit`. `ls -l` shows `-rw-rw-rw-` for all three.
- **Control:** executing the guard directly gives `(eval):3: permission denied: .../poolcopy/tools/neutral_guard.sh`, `P1b direct-exec rc=126`.
- With the same non-executable files, `bash .../pre-commit` ran the guard in both modes: `P1 planted rc=1` (worktree, guard ran and refused) and `P5 staged, empty index rc=0` (`mode=staged ... files checked: 0 ... RESULT neutral_guard: PASS`).
- A grep for any remaining direct call (`"$top/tools` or `<pool>/tools/*.sh` without `bash `) over the pool, quarantine excluded, prints nothing.
- **Regression:** `bash P/trials/selftest/run.sh` gives A1 rc=0, A2 rc=1, A3 rc=1, A4 rc=3, A5 rc=3, A6 rc=3, all as expected.

## 3. Sources (FIX-FIRST 3)
**Files changed:**
- `sources.tsv`:
  - **E8:** URL is now `https://www.cyber.gov.au/essential-eight`. Its last-checked and last-result are cleared to `UNMEASURED`, so the junk home-page text with the third-party URL is gone.
  - **ISO27002:** cadence-days is now `manual`, last-checked `UNMEASURED`, last-result `MANUAL`.
- `tools/pool_sources_check.sh`:
  - A `manual` row is never fetched. Its result is `MANUAL` and its last-checked is left alone.
  - UNREACHABLE, UNMEASURED and MANUAL rows each print `WARN source <id>: <state>, <why> (<title>); not a stop`, plus the `SOURCE UPDATE PENDING` line.
  - The rc is now 0 when no row is NEWER (RESULT `WARN` if there are warnings, else `PASS`) and 1 when any row is NEWER. rc 3 is kept only for "could not run" (lock busy, no curl, malformed TSV).
  - The header documentation is updated.
- `RECEIPT_GRAMMAR.md`:
  - The section 2 header line now lists NEWER, UNREACHABLE, UNMEASURED and MANUAL.
  - STOP 1 gains an exception: `pool_sources_check.sh` never STOPs a role, and a WARN or a check NOT-RUN goes in the header as `SOURCE UPDATE PENDING`.
- All four TEMPLATE Step 0 lines say "a source problem is a header line, never a STOP".
- `README.md` §41 is updated to match.
- `roles/security-qa/ROLE.md` has a new line: "**ISO 27001:** the ISO/IEC 27002:2022 controls named above are the ISO/IEC 27001:2022 Annex A controls (same numbering), so each one also answers its 27001 Annex A control."

**URL proofs** (`curl -sI --max-time 30 -A agent-pool-sources-check <url> | head`):
```
== https://www.cyber.gov.au/business-government/asds-cyber-security-frameworks/essential-eight
HTTP/2 301   location: /essential-eight
== https://www.cyber.gov.au/essential-eight
HTTP/2 200
== https://www.iso.org/standard/75652.html
HTTP/2 403
```
The text of the 200 page reads: "Cyber security frameworks / Essential eight Essential Eight Learn how the Essential Eight helps organis…".

**Checker runs:** all three ran against scratch copies of `sources.tsv` (`--tsv`), so the pool's tracked E8 row stays at `UNMEASURED` for the commit, as the audit asked.
- **S1, due mode:** `bash P/tools/pool_sources_check.sh --tsv S/sources_due.tsv`
  ```
  E8        NEWER: version in use UNMEASURED; page shows: Essential Eight   cyber.gov.au Msn Messenger Logo Streamline Icon: https://stre  (HTTP 200, 6722 chars of text)
  ISO27002  MANUAL  (manual-check source, not fetched; last-checked by hand UNMEASURED)
  SOURCE UPDATE PENDING: E8 (NEWER, checked 2026-12-11T20:02:00+1100)
  WARN source ISO27002: MANUAL, manual-check source (paywalled); the steward checks it by hand (ISO/IEC 27002 Information security controls); not a stop
  SOURCE UPDATE PENDING: ISO27002 (MANUAL, checked UNMEASURED)
  SOURCE UPDATE PENDING: OWASPCR (NEWER, checked 2026-12-11T17:31:18+1100)
  TSV state: 2 row(s) NEWER, 1 WARN (UNREACHABLE/UNMEASURED/MANUAL)
  RESULT pool_sources_check: FAIL
  pool_sources_check: end Fri 11 Dec 2026 20:02:00 AEDT rc=1
  ```
- **S2, `--all`:** SSDF, SP80053, GDPR, TOP10 and ASVS are `same (HTTP 200)`. E8 and OWASPCR are NEWER and ISO27002 is MANUAL. Output ends `RESULT pool_sources_check: FAIL` with `rc=1`.
- **S3, WARN-only control** (SSDF, ISO27002 manual, and a control row pointing at the 403 page with a numeric cadence):
  ```
  UNREACH403 UNREACHABLE  (curl rc 0, HTTP 403)
  WARN source ISO27002: MANUAL, ... not a stop
  WARN source UNREACH403: UNREACHABLE, page could not be fetched (control row: paywalled page fetched as if automatic); not a stop
  TSV state: 0 row(s) NEWER, 2 WARN (UNREACHABLE/UNMEASURED/MANUAL)
  RESULT pool_sources_check: WARN
  pool_sources_check: end Fri 11 Dec 2026 20:02:12 AEDT rc=0
  ```
- After all three runs, `P/.locks` was empty and there were 0 `.sources.*` temp files left in the scratch dir.

**Reading rc 1:** under RECEIPT_GRAMMAR STOP 1, rc 0 and 1 never stop a role, and the new exception covers rc 3 too. E8 and OWASPCR will stay NEWER until the steward fills in their "version in use", because by design a version of UNMEASURED can never be "same". That is a steward task, not something this fix covers.

## 4. .gitignore (advisory)
**File changed:** `.gitignore`, which gains `.sources.*.tmp`, `__pycache__/`, `*.pyc` (the audit's third suggestion) and `_quarantine/` (for the folder this brief named).
**Proof:** `git --no-optional-locks -C P status --porcelain --ignored -uall` lists the 13 `_quarantine/2026-12-11/*.pre-B3082` files as `!!` (ignored). The untracked `??` count is still 36.

## NOT-RUN
- **The hook in staged mode with files in the index.** That needs `git add`, which this brief forbids. Staged mode was run with an empty index (the guard was called through `bash` and gave PASS rc 0). The worktree mode, with the same guard call and the same rules, was shown to refuse.
- **`pool_sources_check.sh` against the pool's own `sources.tsv`.** I did not run this, because it would rewrite E8 back to NEWER with today's stamp. A seat's first due run will do it.

## Left for Tuesday or the steward (not in this brief)
Advisories A1 to A5 and A8 (`CHANGELOG.md:3` is stale after the commit), E8's "version in use", and the receipt verifier (`tools/receipt_verify.py`).

FIX B3082: DONE
