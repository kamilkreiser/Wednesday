# COMMISSION B2730 (Tuesday s461, written 2026-12-07 07:55:43): TWO read-only DRAFTERS, one lane each. Kits are STAGED; Tuesday stamps and launches.

**Both lanes read whole first:** this file; then `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2729_OXPD-SERVER-IMAGE-AND-RETEST-HOUR_COMMISSION.md`, whose sections "Both lanes read whole first", "How to run commands", "Limits", "Output per lane", "Who decided" and "Reply" bind here too, with these changes: scratch is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/d2730<a or c>/`; output names begin `2026-12-07_B2730<L>_`. This file wins where the two differ.

A permission dialog hung an earlier drafter for half an hour: scripts go in files, one plain command per call.

**Main now:** `bd6f12b11dd48bdddd2b59d11a81a59bdc4c552e` (pull request 218 landed; relayed by the handover, re-read it at GitHub). The shared clone does not hold it: read files by GitHub GET. X309 (branch `b2721a/x309-signin-start-page`) and X313 (kit `2026-12-07_B2727A_*`) are in build and land first.

## Lane A: seat X314, the test server to the new main (kit and tool)
The B2729 commission's "Lane A" section, whole, with these changes:
- The first drafter ended in its mutant run with no kit and no report. Its partial work is in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s460/d2729a/`. Read it as a starting point; copy what you use into your own scratch; re-hash and re-run everything; change nothing there.
- The base sha is stamped after X309, X313 AND X316 (lane C below) land.
- Its final line must begin `READY B2730A-X314:` and hold the first 12 characters of the deployed sha. Kit B2729B (X315) looks for `READY B2729A-X314:`; say in the report exactly which lines of B2729B Tuesday must change at its stamp, and give X314's STATUS path.
- If lane C adds a server setting, the deploy must carry it. Lane C is told to need none; check its report if it exists when you finish, else write it as a stamp check with its command.

## Lane C: seat X316, the server's printer calls use an addressing version the M577 accepts (OXPd build kit)
**The defect, read by Tuesday at `bd6f12b1`:** `src/Datasec.Suite.Server/Panel/PanelSessionEnder.cs:55` (sign-out) and `src/Datasec.Suite.Server/Panel/Oxpd1PanelScanStarter.cs:44` (scan) build `Oxpd1ClientOptions` with no `Addressing`, so `Oxpd1ClientOptions.cs:128` gives `Version200508`. `<OXPd_2>/5_Project_History/history.md:448` records that on 2026-11-24 the M577 answered a device information read in 2005/08 with an empty HTTP 400 and in 2004/08 with 200.
**Not measured:** these two calls themselves, in either version, on the M577. Never write that they fail or will work.
- **Outcome:** every call the server makes to a printer uses the version that printer accepts, with no new setting needed for the M577 test server. Find every place in `src/` that builds `Oxpd1ClientOptions` (whole tree at main, by program, with a control) and say for each whether it changes; the two named above are the ones Tuesday read, not a census.
- **Design is yours to propose, with a default:** the simplest candidate is that the server's callers name 2004/08; the alternative is an optional per-device value whose default is 2004/08. Weigh printers other than the M577 (HP's documents in the project's library say what they say: quote them). No automatic retry in the other version for a call that starts or ends something, unless you show it cannot act twice. State the cost of each; Tuesday decides at the stamp.
- The comment at `Oxpd1ClientOptions.cs:112-113` says which version a device accepts is UNMEASURED: that is out of date for the M577's device information read. Correct it to exactly what was measured.
- **Tests:** cells that fail on today's main and pass on the fix, asserting the namespace in the request as sent by the product's own caller (not a helper copy), one per caller. Census by program the landed tests that pin the old version or the options' shape, and name each.
- Check overlap with X309's branch and X313's kit paths by program. Say whether X316 can build beside X313.
- FORM: the newest landed OXPd build kit of the same size, `2026-12-07_B2727A_*` (X313). Opus builder; one G1 gate. Seat's read list under 150 KB.
- Prior work: search BACKLOG.md, history.md and the Briefs folder for the two namespaces, `Addressing`, and `Version2004`; say what was found.
