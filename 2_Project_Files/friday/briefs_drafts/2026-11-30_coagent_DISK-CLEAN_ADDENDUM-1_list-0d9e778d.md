This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. It is for the seat DISK-CLEAN alone. Read it whole. If your context was compacted, re-read your brief and your STATUS whole first.

## 1. Your question on the project's rule 3: you were right to ask, and the miss is the coordinator's
`coagent/CLAUDE.md` lines 43 to 44 (read by the coordinator at source after your question): "Stay inside `coagent/`. Never delete: move to `_quarantine_<date>/`. Never `rm -rf` anything a test did not itself create." The brief ordered `rm -rf` without laying itself against that rule. Her own rule says to open the project's rules file before ordering an act inside a project; she did not.

**The answer.** For exactly the 355 rows of the list named in section 2, and for nothing else, rule 3's "never delete" is overridden by the owner's own ruling on this exact act (live board, 2026-11-30 06:55:45, verbatim): "Decision general-c2c-disk-full-old-build-output-1130: a — Yes, delete the merged lanes' build output". It is his word, later than the rule and naming the act; a move to a quarantine folder on the same volume frees no space, which is the reason he was asked. The first half of rule 3 stands whole: you stay inside `coagent/`. For every path that is not a row of that list, rule 3 stands as written: nothing else is deleted, and nothing is moved.

This override is the coordinator's reading of his ruling, stated as hers. She tells the owner on the board that the project's rules file says "never delete" and that his answer is being used as the exception for this one job.

## 2. The list phase 2 runs on
`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/dc/471a97/real/candidates.tsv`, sha256 `0d9e778dd610a6177913a250492102cf1ba0a8c92f114d6ef987dd302e76a044`, 355 rows.

The coordinator's own checks of it (RAN 2026-11-30, after your LIST READY line, with a program of her own, not yours): `shasum -a 256` gives that value; 355 rows of 4 columns; every path is its own real path and a directory; every path is a direct child of `tools/target` or lies under `tools/tmp` at most nine parts deep; none is `workspace`, `debug`, `tmp` or begins `ae5` under `target`; none lies under `tmp/poc`, `ae5`, `gb`, `qgb`, `qgb2`, `qae5` or `dc`; none has `win`, `merge` or `measure` in its path below `tools`; every one holds a mark at its top; every top-level entry is one of the brief's names or a non-Windows triple; none is nested in another; the KiB column sums to 104.95 GiB. A control of hers: four planted rows (`target/workspace`, `target/an-win`, `tmp/poc`, `cargo`) were each reported. `git branch -r --no-merged origin/main` (RAN) prints `audit-email-5`, `gate-bind`, `measure-2`, `policy-c`. She did NOT open any candidate's inside and did NOT run your programs.

## 3. Rulings on what you found
- The 23 ODD and the 18 UNSURE folders STAY, as your program left them. Your two corrections of your own program and your UNSURE rules for the Windows names, the Windows triples and the merge-check names are accepted as you made them: they are stricter than the brief, and the brief's E3 was too narrow.
- `target/debug` and `target/tmp` carrying no mark: noted; they stay.
- Your NOT DONE list is accepted as the limit of this job.

## 4. Phase 2, now
Run section 5 of your brief on that list: the sha256 check first; the control of 5.4 on your scratch tree before the real run; each row re-proven at its own moment; one path per `rm`, as an argument list; `removed.log`; `STOP Q3` on any failure. A row that now fails a test (RECENT and IN-USE among them: three lanes are building or about to be checked beside you) is SKIPPED and stays. Your last line: `DONE DISK-CLEAN: removed <n> paths, <GiB> freed, <GiB> available now`.
