This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PACKAGING-2 only. It opens a small round, PART 2a. It is NOT the rest of PART 2 (the for-owner build, WO-P3, the NSIS copy name): those wait for their own brief. Report under "## ADDENDUM-3 (PART 2a)" in `STATUS_PACKAGING_2.md`. Stop line, alone on the last line, with the head sha alone on the line above it: `READY FOR QA PACKAGING-2A`.

If your context is compacted during this round: re-read your brief, ADDENDA 1 to 3 and your STATUS whole, and say so in STATUS. Update STATUS at least every 20 minutes with a last line beginning `IN PROGRESS:`.

UNVERIFIED BY THE COORDINATOR: she read the check's verdict (its BLUF and findings), not `package-mac.sh` or `pk_scripts.rs` themselves. Every line number below is the check's. Where the code disagrees with a sentence here, the code wins: write the difference in STATUS and, if it changes what is asked, end on `STOP Q<n>`.

# PART 2a: the check's two Minors and two of its Notes

## Source of the orders
`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PACKAGING_2_verdict.md`, section "Findings against the lane" (you copied it into your STATUS under "FOR PART 2"). Read also its section K (the mutants) and its stand-in scenarios, and the evidence folder `gate_packaging_2_tests/` beside it, for K-4 and scenarios a, b, c.

## Base and branch
New branch `packaging-2a` from main at `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` (confirm with `git ls-remote origin main` first; if main differs, STOP). Your own worktree. Push the branch only; never main.

## Scope: a closed list
You may change ONLY `apps/desktop/scripts/package-mac.sh` and `apps/desktop/src-tauri/tests/pk_scripts.rs`, and append to `BACKLOG.md`. Any other file needed is a `STOP Q<n>`. If you see a sibling fault elsewhere, list it in STATUS and do not fix it.

## Items, in this order
1. **Minor 1 (first: it guards a disk image the owner had open before a build).** The L-2 test must pin the filter in `images_new`, so that the check's mutant K-4 (`package-mac.sh:144` changed to a bare `echo "$d"`) turns a test red. Red first: show the new test or control red with K-4's edit applied and green without it, each on its own assertion. The verdict offers two shapes (a required `case` inside `images_new` with a red control that drops it, or a test of `images_new` over canned `hdiutil info` text); choose one and say why.
2. **Minor 2.** The closing lines must not say that no image this build attached is still attached while one is (the check's scenario b, a reused `/dev/diskN` number). The verdict offers two fixes (record `image-path` with the device and compare both, or word the lines by device number). Give the whole case table for the one you choose (no image; ours detached; ours still attached; a foreign image before; a reused number), one row each with the lines printed, and a test row for the reused number that is red before the fix. If the `image-path` shape also closes your BACKLOG item, say so and amend that BACKLOG line by an appended line, not an edit.
3. **Note 3.** A `hdiutil info` failure before the build ends with a `package-mac.sh` line that says what failed (the check's scenario c). One row.
4. **Note 5.** The pin rule also pins the "differs" refusal (`package-mac.sh:102-105`): a control that replaces that `refuse` with a no-op must turn it red.

NOT in this round: Note 4 (the NSIS write forms: it needs makensis, which is not on this Mac), Note 6 (words: they go to the MERGE-IN notes), the check's points against the coordinator.

## Hard limits (unchanged from your brief and ADDENDUM-1)
No real attach or detach of any disk image: stand-in `hdiutil` only. No for-owner build. No window on the owner's screen. Nothing outside your own folders. The network: none.

## Before the stop line
The app's suite green at the final head; each new red control shown firing; `git diff --name-only ae0714e..HEAD` listing only the allowed paths; the branch pushed and `git ls-remote origin packaging-2a` quoted. Then the head sha on its own line and `READY FOR QA PACKAGING-2A`.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.
