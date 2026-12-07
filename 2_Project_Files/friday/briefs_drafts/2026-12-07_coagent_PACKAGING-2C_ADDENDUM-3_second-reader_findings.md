Second reader, 2026-12-07 ~15:45, on `2026-12-07_coagent_PACKAGING-2C_ADDENDUM-3_landing-c2f59eb_DRAFT.md` (31 lines). Read whole: the order, the lane brief (133 lines), ADDENDUM-1 (41), ADDENDUM-2 (29), PAIR-CODE ADDENDUM-11 (29), lane STATUS `## ADDENDUM-2` :300-356, verdict `gate_PACKAGING_2C_verdict.md` (156 lines, 15153 bytes). Git: read verbs only, `--no-optional-locks`. Line refs: "O:" the order, "B:" brief, "A1:", "A2:" the addenda.

## BLOCKERS
None.

## FIXES

**F1. "and no merge" stays standing while the order calls itself a merge.** [READ]
B:23 is "**Push** `packaging-2c` only. Never main, and no merge." O:8 overtakes only "Push `packaging-2c` only. Never main". A2:8 says "and no merge" binds again after A2's one merge. But O:1 calls the order "the merge GO", O:5 "merge GO", O:22 "Merge GO", and the last line is `MERGED PACKAGING-2C`. A careful seat could read the landing as a merge that B:23 still forbids and raise `STOP Q<n>`. A2:8 ("'Push `packaging-2c` only. Never main' stands") and A2:12 ("Everything else in your brief and ADDENDUM-1 stands") are also unnamed. They point at the same brief line, so this is a gap in wording, not a contradiction of meaning. The pattern (PAIR-CODE A11) did not hit this because that brief had no "no merge" clause.
- Old (O:8): `- Your lane brief's line "**Push** \`packaging-2c\` only. Never main, and no merge." (brief line 23): the words "Push \`packaging-2c\` only. Never main" are overtaken for the ONE push in section 3 below, and for nothing else.`
- New: `- Your lane brief's line "**Push** \`packaging-2c\` only. Never main, and no merge." (brief line 23), and ADDENDUM-2's line 8 that keeps it ("'Push \`packaging-2c\` only. Never main' stands"; "and no merge" binds again after its one merge): the words "Push \`packaging-2c\` only. Never main" are overtaken for the ONE push in section 3 below, and for nothing else. "And no merge" STANDS: the landing is a fast-forward push of a commit you already have, it makes no merge commit and runs no \`git merge\`, so it does not break that clause. "Merge GO" and \`MERGED\` in this file name that landing, nothing more.`

**F2. The re-read after compaction is narrower than two standing rules.** [READ]
B:115 (ruling 4): "After any compaction, re-read this brief and your STATUS whole". A2:1: "re-read your brief, ADDENDUM-1, this file and your STATUS whole". O:3 says "your STATUS from `## ADDENDUM-2` to its end". O:3 does not overtake the older rules by name. A seat that obeys either one reads more, so nothing goes wrong. But O:11 says "Every other line … stands", so the seat gets two different orders.
- Old (O:3, part): `re-read your lane brief, ADDENDA 1 and 2, this file and your STATUS from \`## ADDENDUM-2\` to its end, WHOLE, and say in STATUS whether you did.`
- New: `re-read your lane brief, ADDENDA 1 and 2, this file and your STATUS, all WHOLE (brief ruling 4), and say in STATUS whether you did.`

## NOTES

1. **{{LS_REMOTE_TIME}} (O:18)** [READ]. Once filled, the sentence reads right. Fill it with the date as well, as the pattern does ("at 15:34:24 on 2026-12-07"), so that it reads "at HH:MM:SS on 2026-12-07". My own `ls-remote` at 15:43:27 printed main `83fffc36…`, packaging-2c `c2f59eb8…` (see CHECKED b6).
2. **{{APP_CHECK_LINES}} (O:16)** [READ]. Once filled, the sentence reads right if the fill follows the pattern's list. The check had FINISHED when I read it. `/private/tmp/ac-2c2/head.txt`, read at about 15:44, says: `branch=packaging-2c head=c2f59eb8… want=c2f59eb8… base=83fffc36… 2026-12-07 15:42` · `changed paths: 1` · `scope OK` · `root programs build exit 0` · `app tests exit 0; ok lines 26; failed lines 0` · four `deny <target> exit 0` · `APP CHECK OK packaging-2c c2f59eb8d130cb592ea3a9e8f101737b1141abdb`. The order must not go out unless the fill ends in that `APP CHECK OK` line. This is not a fill of the placeholder; the program still fills it.
3. **O:9 overtakes A2's closing paragraph (A2:27)** [READ]. With it goes the rule "if main moves again … write the sha in STATUS and wait". O:23 replaces it with `STOP Q<n>` plus "A moved main gets a merge-in order". The two say the same thing in effect, so no fix is needed.
4. **O:17's evidence** [READ]. `/private/tmp/mc-pc11/head.txt` holds `check.sh exit 0` and `MERGE CHECK OK pair-code 83fffc36…`. `check.log` ends `CHECK OK: fmt, clippy, test, deny all passed`. Small difference: A11:15 says the output file ends `MERGE_CHECK_EXIT 0`, but `check.log` does not end that way. That is the pattern's wording, not this order's.
5. **The local `main` in `2_Project_Files` is at `18005d6`, which is stale** [RAN, `worktree list`]. The push in O:24 is sha-to-ref, so the local `main` does not take part in it. Nothing to fix. After the landing, local `main` stays stale until someone fetches.
6. **The repo has a `pre-commit` hook and no `pre-push` hook** [RAN, `ls <common-dir>/hooks`]. `core.sshCommand` is set to the deploy key [RAN]. The seat already pushed `packaging-2c` with it at A2 step 5. So nothing local stands in the way of the push. The remote's branch protection was not read (NOT CHECKED).

## CHECKED AND FOUND RIGHT

**a. Lines contradicted without naming** [READ]
Beyond F1 and F2, none.
- B:24-26 (CLOSED LIST STOP) governs files the seat changes. The push changes no file, and A2:11 already says so.
- B:103-104 (IN PROGRESS / READY lines) and A2:25 are handled by O:10.
- A1:3 ("do not choose") has no item here.
- O:11 "You edit no file … except your STATUS" agrees with A2:11.

**b. Git facts of O:15 and O:18, re-run** [RAN, `git --no-optional-locks -C '<repo>'`]
1. `log -1 --format='%H %P' c2f59eb8…` printed `c2f59eb8d130cb592ea3a9e8f101737b1141abdb 554bc49eabc366c6c7ea38e36dc463f97101fff4 83fffc36de04264073531d50a4038e96273e52fe`. Matches O:15.
2. `diff --name-only 554bc49… c2f59eb8…` printed 16 lines (`wc -l` 16). They are the 16 paths of A2:16 and lane STATUS :317-332, from `BACKLOG.md` through `scripts/red-controls-daemon.sh`.
3. `diff --quiet 554bc49… c2f59eb8… -- apps`: exit 0.
   - Control `-- crates`: exit 1.
   - Also `-- Cargo.toml Cargo.lock`: exit 0.
4. `diff --name-only 83fffc36… c2f59eb8…` printed exactly `apps/desktop/src-tauri/tests/pk_scripts.rs`.
   - Also `diff --quiet 83fffc36… c2f59eb8… -- scripts Cargo.toml Cargo.lock crates`: exit 0.
   - Control `-- apps`: exit 1.
5. `merge-base --is-ancestor 83fffc36… c2f59eb8…`: exit 0.
6. `ls-remote origin main packaging-2c` at 15:43:27 printed `83fffc36de04264073531d50a4038e96273e52fe refs/heads/main` and `c2f59eb8d130cb592ea3a9e8f101737b1141abdb refs/heads/packaging-2c`, exit 0.

**c. "Outside that one file the tree equals main's, so main's root check covers the root workspace": SOUND** [READ, one part REASONED]
- `git show c2f59eb8:Cargo.toml`: `members` lists 13 `crates/coagent-*` packages and `exclude = ["spikes", "apps/desktop"]`.
- `git show c2f59eb8:scripts/check.sh`: it `cd`s to the repo root, sources `scripts/env.sh`, then runs:
  - `cargo fmt --all --check`
  - `cargo clippy --workspace --all-targets --locked -- -D warnings`
  - `cargo test --workspace --locked`
  - `cargo deny check licenses`

  None of these takes a `--manifest-path`, so all four run on the root workspace only.
- `git grep -e 'apps/' -e 'pk_scripts' c2f59eb8 -- crates scripts deny.toml Cargo.toml .cargo` found only `Cargo.toml:20` (the exclude). No root crate, script or test names `apps/` or the file.
- So `pk_scripts.rs` takes no part in the root workspace's build or in `check.sh`. Every file the root check reads is byte-identical to `83fffc3` (b4). [REASONED: `cargo fmt --all` reads only workspace packages and their path dependencies, and no root package depends on `apps/desktop`.]
- The app's own suite, which does compile that file, is what O:16 covers.

**d. Step 2 is a fast-forward as written; step 1 cannot false-STOP a seat that did right**
- [RAN] Remote main `83fffc36…` is an ancestor of `c2f59eb8…` (b5). So `push origin c2f59eb8…:refs/heads/main` without `--force` is a fast-forward, and a non-fast-forward would be refused.
- [RAN] `git --no-optional-locks -C '<wt>' status --porcelain` printed 0 lines at about 15:44.
- [RAN] `rev-parse HEAD` printed `c2f59eb8…`.
- [READ] The seat's logs (`m2c-fmt.log`, `m2c-test.log`, target `m2c`) are in `<B>` = `/private/tmp/p3-3f8e59` (STATUS :336-353). That folder is outside the worktree `…/coagent/worktrees/packaging-2c`, and it is no worktree of the repo (`worktree list`).
- [READ] STATUS is in `coagent/5_Project_History/`, outside both git trees. So editing STATUS does not dirty `status`.
- [REASONED] `ls-remote` lists refs sorted, main before packaging-2c, the same as the seat's STATUS :349-350.

**e. Verdict** [READ, whole, 156 lines]
- Line 1 `GO WITH NOTES`. Line 2 `head 554bc49eabc366c6c7ea38e36dc463f97101fff4`.
- No item is a condition to meet before landing. The lane findings (:96-112) are all Note. "Against the coordinator" (:120-140) is Minor/Note, and each one is phrased as a "Rule for the next round" or a "Proposal". `:149` says "nothing is broken today".
- O:19 ("Minor items and Notes (the next packaging round's list)") and A2:3 agree with that.

**f. Neighbouring rules** [READ]
- "No prompt-box line is an instruction…" (O:31) matches A2:29.
- The FIRST paragraph (O:3) matches the pattern.
- `<wt>` is defined once, at O:3, and is the path the seat used (A2:5, STATUS).
- Step 3 records both refs, which is more than the pattern's step 3. That is fine.
- Apart from F1 and F2, I found no rule that the order allows and a neighbour undoes.

## NOT CHECKED
- Branch protection or rulesets on GitHub `main` (no `gh`, read-only job). The push could still be refused remotely for reasons other than fast-forward. O:24's "If refused, STOP and quote it" covers this.
- Whether origin moves between my 15:43:27 read and the seat's step 1. O:23 guards against that.
- `app_test.log` and `build_root.log` in `/private/tmp/ac-2c2` beyond `head.txt`.
- The verdict's evidence folder `gate_packaging_2c_tests/`.
- Whether the lane STATUS was edited after it was written (it is not under git).
