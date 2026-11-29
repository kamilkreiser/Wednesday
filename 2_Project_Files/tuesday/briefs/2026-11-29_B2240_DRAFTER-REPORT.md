STARTABLE: YES, after Tuesday's stamp (S1 to S8 and the READ-WHOLE line), with S4 answering the two STOP-CLASS questions Q1 and Q3 in words. No other precondition: BASE `main` 33e3598a (PR 78, the re-send rule) is the kit's; the lane folder `.tools/b2240-x123` and the branch `b2240/x123-teams-slice3` are free; the moved-main rule carries X119 to X122 landing first.

# B2240 DRAFTER REPORT: kit `2026-11-29_B2240_SEAT-X123_oxpd2-teams-slice3-r2.md` (seat X123, Teams slice 3 r2, re-draft of X116)

Read-only drafter (Opus, claude-opus-5-5) for Tuesday s340, commission B2239-B2240, LANE T. First `date`: Sun 29 Nov 2026 16:38:55 AEDT; last before this report: Sun 29 Nov 2026 17:05:50 AEDT. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2240/`.

## BLUF
- **Narrow re-draft, one kit, NOT split (Q1 default a).** X116's lane, halves, owed rows, D3/D4/D6 to D9, cells M01 to M05 and M07 to M10 and fifteen of its mutants are KEPT. The WHAT CHANGED table (W1 to W15) says what forced each change.
- **Q2 settled from Tuesday's source read (RELAYED; the drafter did not open the NAS library):**
  - D5 rewritten: the attachment id is the FIRST 8-4-4-4-12 hex run ANYWHERE in the eTag, case kept. The pattern has no anchor (`Regex.Match`), and there is no brace reader.
  - M06 reshaped: `nobrace`/`noclose` out, because they hold a GUID now; `underscores`/`missinggroup` in.
  - New cell M11 (6 rows): braces; no braces; lower case kept; two GUIDs, the first taken; a GUID inside a longer hex run; a 13-digit last group.
  - `mGuidUnchecked` re-frozen; three new mutants: `mGuidAnchored`, `mGuidLast`, `mGuidCaseChanged`.
  - Cut and placeholder: no code change; both are now marked as the source's rule.
  - `html` is kept as Tuesday's design choice, UNMEASURED against Graph. Q2 is no longer STOP-CLASS: it asks about the content type alone.
- **The landed re-send rule (W7):**
  - The post's `GraphRequest` names `resend: GraphResend.ByMethod`.
  - New M12: a 429 or 503 on the post gives `NotResent`, `Attempts` 1, requests 2.
  - New M13: a 401 is sent once more, with the new token and the same body bytes. This uses a new `RefreshingTokens` in the fake, because the landed `TeamsTokens` refresh gives null.
  - New mutants: `mPostResendAllowed` (M12 red after the 1 s fallback) and `mPostResendNever` (M13 red).
  - R16 and Q7 are rewritten against the rule. The product owner's ruling is quoted RELAYED, with no card id in the kit.
- **PREDICTED:**
  - Teams executable: 102 -> 104 (pin-first) -> 169.
  - Whole solution: 3019 -> 3086 (linux succeeded 3082).
  - Rules: 839 -> 843 (MEASURED by the drafter's `repo_rules.py` over the simulated tree).
  - Guards stay 30 / 31; FLOOR stays 117.
  - 21 mutants over 37 cells; 65 new cases in `TeamsMessageTests` plus 2 T04 rows.
- **Size:** about 60 heavy jobs. Windows 330/300 (Q8).
- **Kit is 125,395 bytes**, over the commission's "about 120 KB". I cut it from 140,732 and stopped near X119's stamped 127,374. Tuesday may ask for a further cut.

## Facts re-measured (instrument, clock)
- **Origin** (`gh api -X GET`, project GH_CONFIG_DIR, 16:41:05):
  - `main` = 33e3598a21f15188a191e7b1bf88fa2ef1f697f7, tree 48237299, one parent 71c27cdf, subject (#78).
  - Open PRs 0; `matching-refs/heads/b2240` 0 (control `heads/main` 1); private and push both true.
  - `contents/src/Datasec.Suite.Teams` 11, tests 7, control OneDrive 10.
- **Main's push run:** Tuesday's `fleet/state/s340/main33e3/hosted.out` ends `HOSTED 33e3598a...: PASS` (3019 / 839 / 30 / 31, as the commission expected). My own `hosted3.py` (16:46:10) also printed PASS; control `--total 3020` printed `FAIL 4`, rc 1.
- **Tree and scratch repo:**
  - Tarball 839 files.
  - Scratch repo `<d>/sim`, commit 9effa09b, `HEAD^{tree}` 48237299 = main's tree.
  - `diff -rq` against X116's d483f570 tarball: no Teams path, no `Directory.*`, no slnx. The Graph folder changed, and so did others outside the lane.
- **Teams files:** the 18 sha256 values are a set equal to X116's FACTS 3 (program).
- **Anchors:** every `file:line` comes from `<d>/gen/anchors.out`, printed by program. Examples: GraphClient.cs:62 / :83 / :489 / :493 / :500 / :504 / :508; GraphRequest.cs:14; GraphResend.cs:15/18/24; GraphOptions.cs:51 (1 s fallback); TeamsFake.cs:66 (the refresh gives null).
- **BASE-test literal:** `git grep -c -F 'GraphResend.ByMethod'` over GraphRequest.cs prints `:2` (lines 14 and 18). The kit was corrected to `:2` after measuring. The Teams folder gives rc 1.
- **Machine (16:48:46):**
  - dotnet 10.0.404 (one version print, no build); gitleaks 8.30.1; heavy-slots `2`; no `wave1-heavy.lock.d*` folder.
  - Load 3.84 / 11.27 / 14.24; 822 GiB free.
  - Panes: `Datasec/OXPd2-X119`, `-X120`, `-X121`.
  - `.tools/b2240-x123` absent.
- **Partition:** `grep -o -i -c 'Suite.Teams'` over kits X119, X120 and X121 printed 0, 0, 0. Their owned-path tables list only their own folders.
- **Project sources:** sha256 of CLAUDE.md, CLARIFICATIONS.md, A2, 02 and 03 are all equal to X116's reads. CLAUDE.md lines 7, 25, 55, 82, 83 and A2 lines 317, 320, 381 were read by awk.
- **Drafter tool runs:**
  - `checks_teams3.py` (sha 775cb2fd...):
    - BASE index: `CHECKS: 2 of 10 PASS`, all 10 controls FIRED.
    - Simulated staged tree: `10 of 10 PASS` (Fact 12->16, Theory 13->22, InlineData 90->153, column-1 0).
    - Planted bad file (`Allowed` + `ToUpperInvariant`): `8 of 10`, checks 4 and 8 FAIL. The file was restored after (`cmp` 0).
  - `mutants_c3.py --list` over 21 prototype rows (sha dacebc93...): `LIST: 21 mutants, 1 suites, 37 cells`, rc 0. Bad row: `LIST REFUSED: rows mBad`, rc 1.
  - Apply/undo of all 21: 21 applied, 21 `equal True`. Scratch status after: the same 7 staged rows.
  - Python model (DERIVED, `<d>/gen/model.out`):
    - M11: the head and the source's Java pattern `eq` on 6/6.
    - `mGuidAnchored`: none on rows 1, 3 to 6. `mGuidLast`: DIFF on row 4. `mGuidCaseChanged`: DIFF on row 3.
    - M06: null on the head, `TAKEN` under `mGuidUnchecked`, 6/6.
  - `repo_rules.py` (no `--source-documents`; `1_Project_Definition` absent): `RULES: clean (843 files)`. `build/tests`: `Ran 117 tests`, OK.
  - `words.py`:
    - `--control` printed `CONTROL FIRED: 13 of 13`.
    - Over the commit message plus `added.txt` (759 lines): `WORDS: clean (2 files)`.
    - A probe line holding `X123` also printed clean. `words.py` misses three-digit seat ids, which is why W14 adds `X1[0-9]{2}` to Step 6(a).
    - `B2[0-9]{3}|X1[0-9]{2}`: 0 in `added.txt`, 0 in the commit message, 1 in the probe.
  - gitleaks: control rc 1, moved to `<d>/_quarantine/gl-control`. 17 neutral-named files (7 prototype blobs, 8 tools, rows, `added.txt`): rc 0, "no leaks found".
  - `stamp_check.py` on the kit: `204 claims, 204 measured, 0 not measured`, rc 0. The first `--init` sidecar (taken before the size cut) was moved to `<d>/_quarantine/measured-init1`, then I re-ran `--init`.
- **Hashes at writing (17:05):** kit `aff1fc7a...` (125,395 bytes, 320 lines); sidecar `e746033c...` (43,507 bytes).
- **Kit scans:**
  - Underscore-aware name scan: 0 (control fired). Card ids: 0 (control fired).
  - Slots: 9 `____`, 8 stamp lines.
  - Non-ASCII: one character, the verbatim A2 ellipsis on line 51.
- **Tools:**
  - `<d>/seat-tools/` holds 8 files. Five are `cmp`-equal to X116's.
  - `heavy.py` is `cmp`-equal to runner v3 (df9add82...). Tuesday's `v3adopt/v3.out` ends `8 of 8 as required`; `v2ctl.out` ends `FAILED dead busy reused`.
  - `commit-message.txt` (cd2a1efd..., 308 bytes, subject 250 characters) differs from X116's only in `M10` -> `M13`.

## D-decisions (Tuesday's defaults, each a Q)
- **Kept from X116:**
  - D1: one commit, both halves.
  - D2: one file, no typed text. The source's typed-text-first and many-files form is a later slice.
  - D3/D4: read the file again from Graph; take it only as the file given.
  - D6: the cut, html, the placeholder, one `reference` attachment.
  - D7: the message id rule.
  - D8: two failure kinds.
  - D9: the arguments.
  - D11: new cells only.
- **D5 (rewritten):** the first GUID anywhere in the eTag, case kept (the source's rule).
- **D10 (new):** `resend: GraphResend.ByMethod` written out; `NotResent` is left unwrapped.

## Questions for Tuesday (each with its default; S4 answers Q1 and Q3 in words)
- **Q1 STOP-CLASS. One kit or the split.** Default a: one commit, about 60 jobs, 330/300. Alternative: the B2222 rows alone.
- **Q2 (no longer STOP-CLASS). Body content type.** Default a: `html`, UNMEASURED (the commission's choice). Alternative b: unset, as the source sends it. M01's literal and the README line would change.
- **Q3 STOP-CLASS. Where the eTag and webUrl come from.** Default a: read again from Graph. Alternative b: from the upload's answer, which leaves B2222 F3 open.
- **Q4, Q5:** kept.
- **Q6. Typed text and several files.** Default: a named later slice. Alternative: typed text now, html-encoded, directly before the placeholder.
- **Q7. The post's re-send rule.** Default: `ByMethod`, so 429/503 gives `NotResent` and a 401 is sent once more. Alternative: `Never`, so a 401 stands; M13 and its mutant flip.
- **Q8.** One G1 gate; Opus; 330/300; pane X123.
- **Q9.** S2 with the moved-main rule; never beside the IAppModule kit or a revived X116.
- **Q10.** Runner v3. Alternative: v2 89223aca.
- **Q11, Q12:** named limits, kept.
- **Q13 (new). A throttled READ.** Default: no cell; the layer's own cells cover it. Alternative: one M12 row, slower because it uses a real 1 s wait.
- **Q14 (new). The GUID's reach.** Default: mirror the source, so a GUID inside a longer hex run gives its leftmost part (A2:381 "worth porting exactly"). Alternative: lookarounds to refuse it, diverging from the source.
- **Card naming:** the ruling the kit quotes as "the product owner's 2026-11-29 ruling" is card `datasec-oxpd-graph-send-429-e33-1129`, option a, as RELAYED by the commission. I did not read the card.

## UNMEASURED (each in the kit by name)
- How Graph answers the read and the post, including after a 401, 429 or 503.
- Whether `$select` is honoured, and whether `parentReference.id` names the folder.
- The eTag's real form.
- Whether Graph takes the id in the eTag's case.
- What Graph does with `html` or an unset body type.
- The web address's host.
- `Uri.TryCreate` with a line break (R24).
- A message id's form.
- Whether a service that answered 401 had posted.
- Java's `\p{XDigit}` read as ASCII hex (DERIVED from its documentation).
- .NET leftmost-match equal to Java `find` (DERIVED; the Python model is not .NET).
- Every mutant's red and every total (PREDICTED, NEVER RUN); whether the prototype compiles (no compiler has read it).

## Chain inputs (rule 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; the Stamp slots | Tuesday's stamp |
| 1 | `<src>`; `<repo>` local values; origin main and the 18 Teams files; BASE's push run | the drafter's scratch (exists); `<repo>`; GitHub (PR 78 landed) |
| 2 | BASE files; A2, 02, 03; B2222 VERDICT/FOR-RECORDS; B2238 FOR-RECORDS; the source read | Step 1 clone; the project folders; Tuesday's briefs (exist) |
| 3 | the two rows (3a); C1 to C3, the rig, the cells (3b) | this kit; Step 1 |
| 4 | the pinned tree; C4; the rows file (written in Step 4 before its run) | Steps 3 and 4 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `checks_teams3.py`, `words.py`, `commit-message.txt` | Steps 5 and 1 |
| 7 | the commit; origin/main; `run_step.py`, `hosted3.py` | Steps 7a and 1 |

## NEVER RUN (STOP-severity checks nobody has run on a real output of this lane)
- `checks_teams3.py` on real code.
- `mutants_c3.py run`.
- The pin-first, pin and green runs.
- `run_step.py`'s neutral scan on this lane.
- `hosted3.py` on a head of this lane.
- Runner v3 on a real job.

The kit marks each as NEVER RUN: a failure the seat can trace to the kit's wording is `STOPPED: NEEDS TUESDAY`.

## Outside-the-fences disclosure
- **Writes:** only the kit, its `.measured` and this report in `tuesday/briefs/`, plus my scratch `fleet/state/s340/d2240/`. Nothing was written in the OXPd project folder.
- **Scratch git repo:** `git init`/`add`/`commit` ran in the scratch copy `<d>/sim`, with a scratch identity (`-c user.name=drafter-scratch -c user.email=scratch@example.test`, on that scratch repo only). It is not a project repository and has no remote. I staged a planted bad file there and then restored it.
- **Moves (nothing deleted):** to `<d>/_quarantine/`: `checks-base-wrongref` (a first `checks_teams3.py` run aimed at a sha the scratch repo lacks, rc 128), `gl-control`, and `measured-init1` (the first sidecar, taken before the size cut). Two `sed -i` edits, both on my own scratch files: one on `tools/model.py` (a docstring prefix) and one on my copy of `seat-tools/commit-message.txt` (`M10` -> `M13`).
- **Hook refusals:** two shell calls were refused before anything ran: an unquoted `======` separator, and an unscoped `find` over `fleet/state`. Both were redone, the second with a `scope-ok` note over my own extract.
- **Reads:**
  - GitHub by `gh api -X GET` only: commits, pulls, matching-refs, contents, the tarball, check runs and job logs through `hosted3.py`.
  - `dotnet --version` once; gitleaks over scratch only.
  - `ls` of `<project>/.tools/`; `cat heavy-slots`; `tmux list-panes`; `uptime`; `df`.
  - Project files read-only: CLAUDE.md (hash and awk), CLARIFICATIONS.md, 02 and 03 (hash only), A2 (hash and awk).
- **Not read:** the NAS library or any source app code (Tuesday's source read is RELAYED); `Source_Documents/`; `4_Credentials/` beyond the GH_CONFIG_DIR; any key folder; any WEDNESDAY or FRIDAY tree; any decision card; `fleet/briefs_staged/`; the scoreboard; `_ledger.md`.
- **Not done:** no lock taken; no dotnet job; no az; no Jira; no mail; no push.
