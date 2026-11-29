This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. It is for the seat QA-GATE-BIND alone. Read it whole. Your STATUS file stays the one your brief names.

It changes HOW you build, not what you check. Your brief names up to 13 planted trees, each with its own EMPTY target directory, beside a base and a head build: together that is more space than the volume has.

**Your roots:** your work dir `coagent/tools/tmp/qgb/<your 6 hex>/` (the target directories `t`, `tb`, `tp*` and any other target directory you make under it).

**For this check, in addition to the rule below:** build the planted trees ONE AFTER ANOTHER. When a planted tree's runs are finished and its logs, its diff and its results are copied into your evidence folder, remove that tree's target directory before the next tree is built (keep the tree's sources and logs). At no time more than three target directories of yours on the volume: base, head, and the planted tree in hand. If the red-script part needs more, say what it needs in STATUS before starting it.

## WHY
The volume that holds the project is full: `df -h /Volumes/Laptop-DEV` read 4.2 GiB available of 1.8 TiB at 01:00 on 2026-11-30 (the coordinator's own read), after 32 MiB a few minutes earlier (the AUDIT-EMAIL-5 seat's read, when one of its builds failed with "No space left on device"). The project's `coagent/tools` folder holds 227 GB by the coordinator's `du`, almost all of it cargo build output of this and earlier lanes. Four seats are building tonight. A build that runs out of space fails in ways that look like test failures: treat any odd failure tonight as a disk question first (`df` before you believe it).

## THE OWNER'S STANDING RULING THIS RESTS ON (live board, 2026-09-29 08:05:14, verbatim)
> there is no need to keep historical CI files. these seem to be very hungry in terms of storage so limit storing what has been used and no longer needed

The coordinator's reading of it, as recorded then: build outputs that a tool makes again, and that are no longer in use, are removed by the seat that made them, its own alone; records are never in scope (logs, evidence, reports, sources, briefs, STATUS files). For exactly the paths this addendum names, your brief's rule against removing files is LIFTED; for everything else it stands.

## WHAT YOU MAY REMOVE, AND HOW (CLOSED rule)
1. **Only cargo target directories that YOU made in this lane**, whole, and only when no process of yours is using them (`pgrep -fl` for the path prints nothing).
2. **Each path is proved before it is removed**, by a program: it is an absolute path; it lies under the roots named for you below and nowhere else; it is a directory, not a link; and its top level holds `CACHEDIR.TAG` or `.rustc_info.json` (the marks of a cargo target directory). A path that fails one test is NOT removed; say so.
3. **One path per command**: `rm -rf -- "<the absolute path>"`, the path written out in the command (no variable holding a list, no wildcard in the `rm`, no `find -delete`). Never `cargo clean` without `--target-dir` naming one of these paths.
4. **In STATUS, under a heading DISK:** `df -h` before; each path with its `du -sh` before; the proof line for each; `df -h` after. This heading is appended ABOVE your last line; your last line keeps the form your brief rules.
5. **Never removed:** a log, a corpus, a harness or helper source, a diff, a planted copy's source tree, a worktree, a scan output, an evidence folder, a key or identity file, anything another seat or an earlier lane made (`tools/tmp/pn`, `pob`, `ae2`, `ae3`, `ae4`, `pom`, `pat` and the like are NOT yours whatever they hold), anything under `/private/tmp`, anything outside the roots named for you.
6. **From now on:** before every build, `df -h /Volumes/Laptop-DEV`; under 8 GiB available, do not start it: free your own finished targets first; if that does not reach 8 GiB, write `STOP Q-DISK` as your last line with the `df` line and wait (this can fire each time the volume fills; each firing costs a pause, nothing built). Reuse ONE target directory for builds of the same kind run one after another, where your method allows it without mixing results (a planted copy's run counts only if its log shows its own crate compiled from its own path: that rule stands, and a reused target directory still shows it when every source file of the copy has a new mtime).
