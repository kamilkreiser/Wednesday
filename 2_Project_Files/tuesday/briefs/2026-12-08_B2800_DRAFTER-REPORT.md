STARTABLE: YES (after the Stamp; X346 is free; Tuesday adds the launch line)

# B2800 drafter report: OXPd lane CQ, seat X346 (restart CodeQL on PRs 236 and 237)

**BLUF.** Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2800_SEAT-X346_oxpd2-codeql-restart-236-237.md`, 5503 B. Sidecar `.measured`: `stamp_check.py` printed `15 claims, 15 measured, 0 not measured`, rc 0. One empty commit per branch, checked by program for tree equality, one parent and identity, then pushed by sha (no force), then a bounded GET-only wait for CodeQL. No build, no test, no merge.

## Facts re-measured (GET under OXPd's GH_CONFIG_DIR, 10:09:22 AEDT by `date`)
- PR 236 open, head `b07e86a8acbc17aab45ab019a4d3810c7983cd83` (`b2795/x344-oxg-306`, tree `b1fdfe51`); PR 237 open, head `142a12a4564b33af66eebff447610cab0e2e55fa` (`b2794/x343-up-settings-link`, tree `a21bde30`); both with one parent, main `2272b752cac80e457a17ca5ad68d62d2b12530fe`, which is still main. `git ls-remote` (read verb, the checkout's deploy key) gave the same three shas.
- check-runs on each head: 8 runs, 4 names (linux, windows, rules, secret-scan, each once for push and once for pull_request), 0 named Analyze or CodeQL. Note: the commission's "these heads show 4" is 4 NAMES, 8 runs. PR 235's head `4e4fc698`: 12 runs, the same 4 names plus `Analyze (csharp)`, `(python)`, `(actions)` and `CodeQL` (github-advanced-security): 8 gated names. That matches.
- Run 47899926327 (`refs/pull/236/head`) reads `queued`; run 47900340918 (`refs/pull/237/head`) reads `startup_failure`. Both are workflow `dynamic/github-code-scanning/codeql` (id 424674806). Unlike every earlier PR run they are titled `CodeQL`, not `PR #<n>`. I did NOT test the refusals to cancel or rerun (those would be writes).

## The CodeQL trigger (evidence)
PR 235's run is **47892414777**, event `dynamic`, title **`PR #235`**, created 18:35:24Z, 2 s after PR 235 was opened (18:35:22Z). Its branch push at 18:17:18Z (ci push run 47888836371) made **no** dynamic run: none exists between `PR #234` 18:10:39Z and `Push on main` 18:20:26Z. So the default setup fires on **pull-request events** (opened, and a push while the PR is open), plus `Push on main`. A push to a branch with no PR does not fire it.
Evidence that a push to an OPEN PR fires it: PR 223 (opened 02:43:17Z, merged 06:20:15Z) has a second run, `PR #223` **47761223957**, created 06:06:36Z, the same second as the push of `b2a01b2a` to its branch (ci push run 47761223035, 06:06:36Z).
The reopens of 236 and 237 (events: closed/reopened 19:51:40/45Z and 20:03:08/13Z) made new ci pull_request runs but no dynamic run.
Conclusion (DERIVED): the empty commit's push is a synchronize event on an open PR, so it should start the default setup. UNMEASURED: whether the ghost `queued` run 47899926327 holds a new run for `refs/pull/236/head` behind it in a concurrency group. The kit's 20-minute bound turns that into `STOPPED: NEEDS TUESDAY`.

## X332's S4, quoted (kit `2026-12-08_B2758B_SEAT-X332_oxpd2-m577-phone-signin-window.md`, line 79)
"(S4) PANES (live OXPd2 panes allowed beside; none may run azbridge or touch the M577): None live at the stamp (cockpit.sh status and tmux list-panes read just before: only the tuesday pane is named). ALLOWED beside: a pane named Datasec/OXPd2-X<n> or Datasec/OXPd2-R<n> that Tuesday launches after this stamp as a build or records seat; Tuesday launches no seat that runs azbridge, touches the M577 or deploys the server before WEND. Any other pane holding OXPd2 is a REFUSE."
`Datasec/OXPd2-X346` fits `Datasec/OXPd2-X<n>`. The kit runs no azbridge, printer, deploy or Azure call: its only network actions are GitHub GETs, two clones and two branch pushes. So it is ALLOWED. WEND is 11:45 (S7 line 82).

## Seat free
`ls <project>/1_Project_Definition/Briefs | grep -i -c x346` printed 0. Controls: x344 gave 3 and x345 gave 2. `<project>/.tools/b2800*` does not exist. GET `matching-refs/heads/b2800` returned 0 (control `heads/b27` returned 29).

## READY line
`status_watch.sh` line 56 (`sed -n 56p`) holds `"READY B"[0-9]*`. A bash `case` run of `READY B2800-X346: 236 <40 a> 237 <40 b>` printed MATCH; the control `READY: x` did not match. Line 56 also holds `STOPPED:*` (grep -c 1).

## Tools (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2800/kit-tools/`, sha256 for S6)
- clone.py=6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62 (byte copy of X344's, `cmp` equal)
- words.py=1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (byte copy, `cmp` equal; not called by the kit, kept as the scanner the commit message passed)
- commit-message-x346.txt=8ab61c4db7fc43180498111fb488e83dc635508c61b6b783cb3449c04ad65cf0. words.py printed `WORDS: clean (1 files)`; `--control` printed `CONTROL FIRED: 13 of 13`; a planted "Tuesday ... B2800 seat X346" line gave `WORDS: 3 hits`.
- cqwait.py=b8de6fd9cc41f632c260b09b5a13357cfd837a0020161bdcd7b19eaabcf53ff1 (new, GET only). Run once on real heads, all three outcomes FIRED: 4e4fc698 GREEN rc 0; b07e86a8 and 142a12a4 CODEQL ABSENT rc 2; 76bc5667 RED (linux cancelled) rc 3. NOT DONE (rc 4) was never reached; the kit says so.
- emptycheck.py=ce86302aebe4d5b8ef9be2ed26c21e266dfafc4aa0911d3a90fdf9f4aa8f4904 (new, read verbs). Tried on a throwaway local repo in scratch: an empty commit gave PASS rc 0; a content commit gave FAIL (tree, parents) rc 1; a different email gave FAIL (identity) rc 1.

## Dropped from the B2794/B2795 form, and why
- heavy.py, the slot, dotnet version, restore and build, the whole-solution run, unittest and repo_rules, and the 247/204 classes: there is no local build or test, because the tree is unchanged by assertion.
- mutants and their compile: no code changes.
- hosted3.py totals: hosted ci re-runs on the same tree. cqwait requires all 8 gated names to read `success` instead of counting totals.
- owned-paths program, gitleaks, comment-only diff, partition program: there are zero changed paths. Tree equality is the stronger check.
- READ LIST and MOVED-MAIN: no source is read and no rebase is done. The PRs' own base is not touched.

## Chain inputs
Step 1: `<src>` and the recorded heads (present at BASE). Step 2: the gate copy (Step 1) and origin. Step 3: the new shas (Step 2). Step 5: Steps 1 to 3.

## Questions (defaults)
- Q1: CodeQL absent at 20 min. Default STOP; (b) a second empty commit.
- Q2: push both before waiting. Default yes; (b) wait for 236 to go green first.

## Never run
- No clone of OXPd, no commit or push to it, no cqwait on a new sha.
- Not tried: cancelling or rerunning the stuck CodeQL runs.
- The NOT DONE path.
- Whether the queued ghost run blocks a new run.
- tmux and cockpit panes were not read (S3 is Tuesday's).

## Outside the fences
- Writes: the kit, its `.measured`, this report, `fleet/state/s482/d2800/` (kit-tools, controls, proto: a throwaway local git repo and clone with an example.invalid identity), and one scratchpad file.
- `gh api -X GET` only. One `git ls-remote` and one `git log -1` in OXPd's checkout, both with `--no-optional-locks`.
- No file under `3_Access_Keys` or `4_Credentials` was opened. No `cd`, no Jira, no mail.
