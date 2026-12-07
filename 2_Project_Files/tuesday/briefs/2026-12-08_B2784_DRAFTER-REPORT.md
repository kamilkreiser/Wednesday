STARTABLE: YES (kit A, N225) | YES (kit B, M193), each after Tuesday's stamp; machine load1 read 25.40 at 03:19 and 17.25 at 03:26 (the seats' launch waiters and heavy-lock gates hold until under 24).

# B2784 DRAFTER REPORT (commission B2784, Tue 2026-12-08, drafted 03:12 to 03:27 AEDT, clocks by `date`)

## BLUF
- Kit A `2026-12-08_B2784A_SEAT-N225_nexusai-rd1084-feedback-created-by-refuse.md` (10238 bytes): RD-1084, refuse a non-text `created_by` on create (400), and a meta line in `showDetail` that never throws. Recipe: N224's STATUS and tools (the twin, PR 303). The twin's answered STOP (B2753B ANSWER-1, five acquisitions under four conditions) is carried as a LOCK BUDGET section, with the two slips it came from (jsdom require, shared seed) written into T1's instructions.
- Kit B `2026-12-08_B2784B_SEAT-M193_mps-dependabot-14-minimatch-11-0-10.md` (10237 bytes): alert 14, raise the typescript-estree minimatch override from 11.0.8 to 11.0.10 (a patch bump, same dependencies). Recipe: M184's STATUS (the twin, MPS #235). The drafter adapted M184's three tools by program into scratch and ran a TRIAL on copies: one lock entry changes, the alert's version is gone, and `npm audit` goes from 1 low to 0.
- `stamp_check.py` exits 0 on both kits: A has 7 of 7 claims measured, B has 11 of 11.
- Seat numbers: N225 and M193 are free. `ls` gave 0 hits in `tuesday/briefs/` and in each project's `Briefs/`. Controls: N224 and M192 are present.

## Per kit
| | Kit A (NexusAI N225) | Kit B (MPS M193) |
|---|---|---|
| Lock | jest lock `session-tools/nexusai-lock.sh` (slots-jest `2`, queue 0, jest/dotnet/vitest/playwright processes 0 at 03:15:43); at most 5 acquisitions | MPS heavy lock `.tools/.heavy-lock-1`/`-2` and `.git-lock` (absent at 03:17:32; control `b2763b-m192` folder present) |
| Ports | lane slot 18 (31520-32159), vf slot 4 (22560-23199), by `worktreeSlot()`. Controls b2753b 18/0 and b2724a 16/10, equal to the twin. LISTEN 0 on both. The 53 SEAT kits of 12-07 and 12-08 name neither edge (`22560` appears only as a quoted control in B2724A) | Playwright 5183: LISTEN 0 |
| Model | Opus, C3 `model-routing.md:93`, G1 `:108` (Q-1) | Sonnet, C2 `:92`, G1 (Q-3) |
| Read list | 116281 bytes: kit, CLAUDE.md 36904, B2753B STATUS 37102, `.tools/b2753b/tools` 31511, runcq.sh 526 | 46258 bytes: kit, CLAUDE.md 8103, M184 STATUS 21924, 3 tools |
| Never run by the drafter | jest, the lane, counts, CodeQL; T1 and P1/P2 are not written or compiled. D1/D2 red-first rests on a plain-node probe only | `npm ci`, lint, vitest, Playwright, build, check-bundle, `npm ls`; base totals 151/1759 are RELAYED from M192 |

**Disjointness (by program):** `d2784/disjoint2784.py` over both kits' owned blocks gives repo-relative overlap 0 and absolute overlap 0. Both planted controls FIRED (relative 1, absolute 1). OXPd paths owned: 0, with the planted control 1 (`d2784/disjoint2784.out`). The live pane list at 03:17 held Tuesday and the OXPd2 X339 pane, and no NexusAI or MPS pane.

## Questions for Tuesday (defaults in the kits)
- A Q-1: Opus C3, G1 round 1 of 2.
- A Q-2: refuse 400, as the twin did. This means `false`/`0`, which were stored as `anonymous` before, are now refused. That is the same consequence as the twin's review note I-2 (C-367).
- A Q-3: the fixed text `(not a text name)`.
- B Q-1: pin 11.0.10. Bumping typescript-eslint to 8.74.0 would let the override go (its estree declares `^11.0.1`), but that moves other dependencies, so it is a separate round, and the kit STOPs on it.
- B Q-2: both Playwright modes at base and head.
- B Q-3: Sonnet C2.

## D-decisions
- D-1: kit A writes the two U+00B7 on `feedback-admin.js:92` as `·` if the line is rewritten. Reason: the twin's commit check refuses non-ASCII added product lines. Measured: line 92 holds 2; control line 91 holds 0.
- D-2: kit A's D1 stores both `{"toString":1,"valueOf":2}`, which throws at BASE, and `{}`, which shows `[object Object]`. The probe showed only the first one throws.
- D-3: kit B's tools are written by the drafter in scratch, not frozen in the kit. The seat copies them and prints their sha256 (956aad9459ad, 4189ca29140a, 40290bf39fc7).

## Facts re-measured (instrument; sidecars hold the lines)
- NexusAI main `d4f74cd8`, GET at 03:13:11 and again at 03:26:29: unchanged.
  - **Open PRs went from 0 to 1 in between: #304 `records/b2764-history`, HISTORY.md only.** It does not touch kit A's paths.
  - If #304 lands first, main moves. Kit A's moved-main rule covers this: both product blobs must be unchanged.
  - Kit A's FACTS say "open PRs 0" as of 03:13.
- MPS main `10e3ec3a`, GET at 03:14:39 and 03:26:29: unchanged, open PRs 0. Alert 14 reads open at 03:26.
- RD-1084: Jira GET at 03:13:05, To Do, no COMMENT line. Control: RD-1083 printed 1. The text is `cmp`-equal to the sweep's copy.

## Chain inputs (MEASURED LITERALS rule 4)
**Kit A**
- Step 1 needs the recipe (exists at BASE) and the toolchain (exists).
- Steps 3 to 5 need the tools copied in Step 2 from `.tools/b2753b` (exists).
- Step 7 needs runcq.sh (exists).

**Kit B**
- Step 3 needs `out/alert14.json` (written in Step 1), the tools from scratch (exist), and `base/` (built in Step 2).
- Step 5 needs both vitest JSONs (written in Steps 2 and 4).

## UNMEASURED
- Whether the jest red-first set and the mutant sets come out as predicted in kit A.
- Whether hosted CI accepts either change.
- Whether alert 14 reads fixed after landing.
- How a real browser shows the meta line.

## Outside-the-fences disclosure
- Wrote only:
  - the two kits and their `.measured` sidecars;
  - this report;
  - scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s477/d2784/`, which holds tarballs, the trial copies, the tools, the probe, `disjoint2784.py` and an npm home/cache.
- Network beyond GitHub GET and Jira GET:
  - `npm view`, `npm install --package-lock-only` and `npm audit --package-lock-only` against registry.npmjs.org;
  - these ran on copies in scratch only.
- The Jira read used the sweep's `jq.py` copy. It reads `NexusAI/4_Credentials/.env` in-process (DRAFTER_RULES fence 2). The drafter's shell never opened or printed that file. `gh` used each project's `.gh-config` as `GH_CONFIG_DIR`.
- Nothing was written to any project, repository, Jira, card, mail or board.
- Nothing under `3_Access_Keys/` was opened.
- HPSM-POC and OXPd_2 were not read. `Datasec/OXPd2-X339` was only listed by `tmux`.
- NexusAI CLARIFICATIONS:2138 was read: a MAJOR bump during an advisory fix is a STOP. Kit B's STOP-on-major rule matches it.
