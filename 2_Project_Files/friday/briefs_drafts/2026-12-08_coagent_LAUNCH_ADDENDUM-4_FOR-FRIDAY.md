FOR FRIDAY: LAUNCH ADDENDUM-4 (main 3266ab9 in), drafter's note. Order: `2026-12-08_coagent_LAUNCH_ADDENDUM-4_main-3266ab9-in_DRAFT.md` (68 lines, 16196 bytes).

## VERIFIED [RAN, in `coagent/2_Project_Files`, read verbs only]
- `cat-file -t`: H3 `50fb78d6…` commit, M `3f800cde…` commit, M2 `3266ab97…` commit. All three present.
- `merge-base H3 M2` = M. `merge-base --is-ancestor M M2` rc 0.
- `diff --name-only M M2`: exactly the four expected paths (BACKLOG.md, pk_nsis_hooks.rs, windows/hooks.nsh, redirect_check.rs); `--stat` 94+ / 10-.
- `diff --name-only M H3`: 30 paths. Overlap with main's four: `grep -x -F -f` rc 1 (none). So the merge cannot conflict on content (REASONED; no trial merge, see surprises).
- `diff --numstat M2 H3` for the six named files: commands 26 0, lib 3 0, tray 31 6, as_client 76 2, as_handler 6 3, as_web_view 27 2 (equal to the seat's figures against M).
- Object ids of ADDENDUM-3's 20 guarded paths at M, M2, H3: 19 equal at all three; `crates` moves 650570d8 -> 60efc937 (main's redirect_check.rs). Main's four blob ids at M2 put in the order.
- Suite totals: `#[test]` count in pk_nsis_hooks.rs is 1 at M and at M2; redirect_check.rs 15 at both and lives in the root workspace (suite builds it `--bins` only). So 57 ok / 86 passed should not change. pk_nsis_hooks' labelled control list: 13 entries at M (12-24), 17 at M2 (12-28), so its fired lines go 24 -> 28.
- `git grep -c std::process|Command::new` at M2 under src: service/ 6,3,1,1,3,1 (unchanged; main touched no src file).
- No app test reads BACKLOG.md; as_web_view_rules and pk_bundler_pin name hooks.nsh only as a config path / doc.
- `df -g`: /private/tmp 203 GiB, /Volumes/Laptop-DEV 19 GiB.
- Every path in the order checked with `ls -d` (STATUS, heavy_runs.sh, worktree env.sh, both Cargo.toml, brief, ADDENDUM-2, ADDENDUM-3). Brief line 205 and the READY line at 7 located by grep. Order: one `{{LSREMOTE_TIME}}`, no other `{{`.

## NOT VERIFIED
- The merged tree id (left "to be read by you"; pinned instead by H3..HEAD = main's 4 with M2's blob ids, and M2..HEAD = the lane's 30).
- That the merge really reports no conflict, and git's exact merge subject.
- Any build or test at M2 or the merged head; that pk_nsis_hooks passes on Mac at M2 (no cfg gate, so it runs).
- The seat's worktree state and its STATUS lines 1-295 (I read 296 to the end only).

## RULINGS for Friday (each carries a drafter bracket in the order; replace with your ruling or the seat stops)
- R1 scope (merge, one suite run, invariants vs M2, push; no change, no landing). Recommend: confirm.
- R2 zero conflicts expected; ANY conflict, BACKLOG.md included, is a STOP, not resolved by the seat. Keeps ADDENDUM-2 line 34's rule. Recommend: confirm.
- R3 (the one I most need) the invariants AND the byte scan move to M2: scan `git diff M2 HEAD` + the merge message, not `git diff M HEAD`. Reason: main's added lines would be scanned as the lane's, and they hold a card id (hooks.nsh: "card general-c2c-uninstall-folder-left-message-1207") and "the owner's PC" / "Friday's PC work order" (BACKLOG.md). With the old base the seat's scan would likely hit and stop. Recommend: confirm; main's text is the guard lane's gate's business, not this lane's. If you want main's lines scanned anyway, say what a hit on them means (a note, not a stop).
- On sending: rename the file without `_DRAFT` (the order tells the seat to read no `_DRAFT` file). Suggested: `2026-12-08_coagent_LAUNCH_ADDENDUM-4_main-3266ab9-in.md` (none of the nine words).

## Surprises
- M2 is not a merge INTO main: its first parent is the guard lane's 93b23375, second parent M. Main was fast-forwarded to the lane's own merge of M. So "first-parent diff against M" does not hold literally: first-parent of M2 is the lane, and `git log --first-parent` on main now runs through the guard lane. The order states the parents; anyone reading main's history by first parent should know.
- `merge-tree --write-tree` was refused by the FRIDAY hook (a write verb outside FRIDAY), so there is no trial merge; "no conflict" rests on disjoint paths.
- `/private/tmp` is at 203 GiB free (it was 8-10 at ADDENDUM-2); no disk stop expected.
