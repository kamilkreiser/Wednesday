STARTABLE: YES (kit A, X176, N7c) | YES (kit B, X177, owed item 247 diagnosis)

# B2413 drafter report (read-only drafter, Opus, for Tuesday s357)

Commission `2026-12-02_B2413_OXPD-SERVER-LANES-AFTER-117_COMMISSION.md` and `DRAFTER_RULES.md` read whole; plan B2388D read whole; kits X165 and X171 read whole (X171 in two calls) as the form. First `date`: `Wed  2 Dec 2026 04:16:04 AEDT`; last before this report: `Wed  2 Dec 2026 04:34:12 AEDT`. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2413/` (`<d>`).

## Outputs
- Plan: `tuesday/briefs/2026-12-02_B2413_OXPD-SERVER-LANES.md` (53 lines).
- Kit A: `tuesday/briefs/2026-12-02_B2413A_SEAT-X176_oxpd2-n7c-signout-end-user-session.md` (211 lines) + `.measured` (`stamp_check.py` exit 0: 97 claims, 97 measured).
- Kit B: `tuesday/briefs/2026-12-02_B2413B_SEAT-X177_oxpd2-247-start-stall-diagnosis.md` (125 lines) + `.measured` (exit 0: 57 claims, 57 measured).
- Each kit has 9 slot lines and ends `READ-WHOLE-BY-TUESDAY: ____`.

## BLUF
1. **Pull request 117 landed while I drafted.** `main` = `ccaa11e278bd0f64c3bcbdf6a255edee5a446430` (one parent `a8a07d6a`, 04:16:59 AEDT; `pulls/117` `merged=true`, read at 04:26:33). Its tree equals my PREDICTED tree (`a8a07d6a` plus pull request 117's own diff) byte for byte (`diff -r -q`: no output; 972 files). Its push run's linux job: `success`, `total: 3956`, `succeeded: 3952`, `failed: 0`, `GUARD: clean (40 files)`. Both kits are BASED on `ccaa11e2`. Each kit's Step 1 still refuses unless 117 is merged.
2. **Ranked first and second, and parallel:**
   - **A/X176 N7c.** After the host-side sign-out is complete, the sign-out POST calls `EndUserSession` on the session's device. It needs exactly one well-formed `OXPd.UIContextId` line and a device-table record. It sends as guest with a 10 s bound, reads no secret, and the page is the same whatever the device answers.
   - **B/X177 247 diagnosis.** No repository path, no gate. It runs a hosted census, then native stack samples of the stalled test process taken at its CELL-WATCH line.
   - The partition program printed `pairs 21; overlaps total: 2`. Both overlaps are the planned order: the build switch comes after N7c and shares `ServerHost.cs` and the Server README with it. Controls fired 1, 2, 3, and 0 lanes on `Callbacks/`.
3. **Hosted census for 247 (MEASURED):**
   - Scope: 79 CI runs since 2026-11-30, 84 linux jobs.
   - 6 jobs had a 120 s timeout, 4 of them with a CELL-WATCH line. All 4 lines read `step start | sync | 45 s`: H11, W09 `nospool`, P28 `abovedeclared`, P13.
   - The rate is 6 of 84 jobs.
   - On P13 every pool worker was idle in futex and so was the cell's thread. The console-logger threads were idle, not writing.
4. **Row 3 (onboarding caller):** not kitted. It needs Tuesday's choice of shape. My recommendation is S-a, a library-only runner in the Onboarding folders with no entry point, which keeps it unreachable by construction. It can start beside A and B.
5. **Row 4 (build switch):** runs alone on the shared set, after X176 lands and before the 20 December cut.

## Facts re-measured (instrument)
- **Origin:**
  - At 04:16:22, `main` was `a8a07d6a` and 117 was open.
  - At 04:26:33, `main` was `ccaa11e2`.
  - Merge times of 108, 109 and 110: as in the plan.
  - `gh api -X GET`: `matching-refs/heads/b2413` 0 rows (control `heads/b2` 78).
- **Server folders:** 49 blobs equal between 117's head and the PREDICTED tree. `ccaa11e2` equals that tree.
- **Census of `tests/Datasec.Suite.Server.Tests` at `ccaa11e2`:**
  - 22 files.
  - Indented `[Fact` 78, `[Theory` 46, `[InlineData(` 199, column-1 count 0. That gives 277 cases, which equals X171's real `Total: 277` lines.
  - `N18_` to `N24_` count 0 (control `N17_` 1).
- **Pointers:** printed by `grep -n -F` into `<d>/facts_x176.out` (26 rows). Each count is 1, except `EndSession(...)` at 2, which the kit notes.
- **Landed sign-out POSTs:** none sends the UI context header. Read at all 8 `PanelPaths.SignOut` hits.
- **`dotnet --version` of `<project>/.tools/dotnet/dotnet`:** `10.0.404`.
- **The five shared tools' sha256 values:** equal to kit X171's list. `heavy.py` at `s356/d2403` is `df9add82...`.
- **My tool `stall_probe.py --self`:** prints `SELF: 3 of 3 equal`. A planted child's CELL-WATCH line was sampled by `/usr/bin/sample` (459-line report), and the resolver annotated a planted perf-map frame.

## D-decisions (mine, as drafter; each a Q at the stamp)
- **D-1:** A = N7c, B = 247. B ranks above the onboarding caller for two reasons:
  - 247 costs a re-run in about 7% of linux jobs (6 of 84).
  - The commission asks for 247 "first".
- **D-2 (kit A):**
  - A new seam `IPanelSessionEnder` with `Oxpd1PanelSessionEnder` in `PanelSessionEnder.cs`.
  - The call happens after `EndSession`, and its answer is ignored.
  - A malformed header is not a 400.
  - The seat writes the code to FROZEN names. This is X165's form, not X171's frozen-files form, because I built nothing.
- **D-3 (kit B):**
  - No code change, even uncommitted.
  - Two arms: 1 copy, and 3 copies at once.
  - Stop after 3 samples.
  - "Not reproduced" is a valid READY.

## Q for Tuesday (defaults in the kits)
- **Kit A:**
  - Q-N1: header rule; default no call, same page.
  - Q-N2: order; default after.
  - Q-N3: scope; default sign-out POST only.
  - Q-N4: bound; default 10 s.
  - Q5: G1, round 1 of 2.
  - Q6: names.
- **Kit B:**
  - Q-D1: arm 3 beside X176; default yes.
  - Q-D2: stop after 3 samples; default yes.
  - Q-D3: no code change; default yes.
  - Q-D4: no hosted instrument; default yes.
- **Plan:**
  - Row 3 shape: S-a (default), S-b or S-c.
  - Whether row 3 starts now beside A and B: default yes once the shape is answered.

## UNMEASURED
- Every device behaviour.
- `ccaa11e2`'s windows, rules and secret-scan jobs.
- Whether `DOTNET_PerfMapEnabled` writes a map on macOS (kit B Step 3 measures it).
- Whether 3 Server executables can run concurrently (kit B records it).
- Whether a .NET managed frame appears in `sample` as `???` (the planted form).
- Every PREDICTED count: Server 288, hosted 3967, rules 974; mutant `LIST`/`MUTANTS` lines (their form is taken from X171's real lines).
- The NEVER RUN items: all tools but `stall_probe.py`, `census247.py` and `stamp_check.py`, and every CHECK of kit A.

## CHAIN INPUTS (kit A; kit B's steps use only Step 1's clone and build, the GitHub API and `<src>`)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1 to S8 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, 117 merged | drafter scratch; S8; GitHub |
| 2 | files at BASE; kit X171 and its answers | Step 1 clone; briefs |
| 3 | clean BASE built | Step 1 |
| 4 | code, cells, `mutants_x176.json`, compiled tree | Step 3 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree, `words.py`, message file | Steps 5, 1 |
| 7 | commit, `origin/main`, `hosted3.py` | Steps 6, 1 |

## Outside-the-fences disclosure
- **Scratch clone:** made by `git clone` over HTTPS with `gh auth git-credential` under the project's `GH_CONFIG_DIR`. Into it I fetched `refs/pull/117/head`, and later `main`. Everything stays in `<d>`; there were no ref writes anywhere else.
- **GitHub reads:** 84 linux job logs fetched by `gh api -X GET` into `<d>/logs247/`.
- **Commands run:**
  - The project's `.tools/dotnet/dotnet --version`, once.
  - `/usr/bin/sample` on my own planted Python child only. Its `--self` writes one folder under the system temp directory; I copied that sample into `<d>`.
- **Quarantine:** I moved my first sidecar of kit A to `<d>/_quarantine/` before re-running `--init`. Nothing was deleted.
- **Not opened:** `3_Access_Keys/`, `4_Credentials/` (beyond `GH_CONFIG_DIR`), `Source_Documents/`.
- **Not done:** no build, test, lock, Jira, Azure, printer, board or mail.
- **Hook advisories:** case-sensitive grep warnings fired. Every count above that reads 0 has a control that fired.
