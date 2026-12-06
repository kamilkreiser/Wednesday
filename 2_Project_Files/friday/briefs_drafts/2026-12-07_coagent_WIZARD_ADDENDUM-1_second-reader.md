ADDENDUM-1 to the WIZARD brief, from Friday, 2026-12-07. Seat WIZARD only. Finish the step you are in, then read this and the file it names WHOLE, and say in STATUS under "## ADDENDUM-1" what you did with each numbered finding (done / already so / not so, with the line / STOP).

A SECOND READER went over your brief as you started. Its findings are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_WIZARD_second-reader_findings.md` (12 numbered findings, a CHECKED AND FOUND SOUND list, a NOT READ list). They are UNVERIFIED BY FRIDAY: a reader's readings of the code at main `71a85fcd20933f31bb8830557518423290e6cbf9`, nothing built or run; Friday read the reader's summary, not the file and not the code. Where a finding contradicts the code, follow the code and say so. Its "what the seat should do instead" lines are the reader's PROPOSALS; take them unless the code says otherwise or an order below differs.

FRIDAY'S ORDERS ON THEM (hers):
- Finding 1 (Item 1 needs crates.io; your brief's rule says no network). ALLOWED, narrowly: for Item 1 only you may fetch from crates.io, and from nowhere else, what `tauri-plugin-dialog` at a version that fits the pinned Tauri needs. This is the same allowance the packaging lane had. Before the fetch, write in STATUS the exact crate names and versions the lock file will gain; the lock file may only GAIN packages (no existing version moves). After it, list what was downloaded and where it sits. A licence outside `deny.toml` is still `STOP Q3`. If the fetch would move any existing pin, `STOP Q3` with the lines.
- Finding 2: the one `lib.rs` line is `pub mod setup;`, and every `wz_addon` row lives under `tests/`, as the reader proposes.
- Finding 3: SERVICES and LAUNCH also edit the module list in `lib.rs`. That overlap is EXPECTED and is not a stop: put it in your MERGE-IN NOTE. The brief's "a shared file is STOP Q1" for pair-code stands only for pair-code, and the reader found none there.
- Finding 4: build the pure function (result to action and words) tested on every hand-built value, plus disk tests for the rows a Mac can reach; list in STATUS the rows that cannot be produced through the real function on a Mac, each with why.
- Finding 5: go by the pinned test FILES for the forbidden words, not by your brief's short list.
- Finding 7: the dialog crate in `src-tauri/Cargo.toml` is `.workspace = true`, one pin only.
- Finding 8: use the reader's narrower early-part scope pattern for the early part; the brief's wider one is for part 2.
- Findings 9 and 10: add the row "all eight aside names taken" (refuse, nothing moved); write the UTC stamp by hand, no new date crate. Whether Replace is allowed while a session is using the `plugin` folder: for the early part, the function takes a "session in use" argument and refuses when it is true; who passes it is part 2.
- Findings 6, 11, 12: note them in STATUS for part 2; nothing to build now.

Your stop line is unchanged: `READY FOR PART 2 WIZARD` with the head SHA on the line above, or a `STOP Q<n>:` line.
