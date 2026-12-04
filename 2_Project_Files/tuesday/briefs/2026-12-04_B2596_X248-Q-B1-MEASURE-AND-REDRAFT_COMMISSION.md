# COMMISSION B2596 (Tuesday s388, 2026-12-04): measure Q-B1 of kit X248 from real device captures, then amend the kit to match

**Read-only drafter** on Opus 5.5 (OXPd's model line, `<project>/CLAUDE.md:7`). Follow `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole, as the B2593 drafters did. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s388/d2596/` (create it). Write nothing in any project and send nothing.

## Why (Tuesday's ruling on Q-B1, mine as coordinator, not Kam's)
Kit X248 (`tuesday/briefs/2026-12-04_B2593B_SEAT-X248_oxpd1-agents-frame-and-census.md`, unstamped, and its report `_B2593B_DRAFTER-REPORT.md`) proposes D1: the Agents library's two request readers (`Oxpd1AuthenticationAgent.cs:337`, `Oxpd1CheckedAccessoriesEndpoint.cs:161`) refuse text or CDATA beside the envelope's body or the body's element. The server wires that reader (`AgentRoute.cs:25`, relayed by the drafter). What a real HP device sends there is UNMEASURED. Sign-in is the component Kam called the most critical (board 2026-12-04 14:29). **I will not tighten a live device-facing reader on an unmeasured shape.** So D1 stays in only if real captures show it is safe.

## Do
1. Read the kit and its report whole, and the `.measured` sidecar.
2. **Find every real device capture** of a request to either reader (the authentication agent and the checked accessories endpoint): recorded fixtures, Lab run logs, STATUS files of device-run seats, saved request bodies. Search `<project>` (repo at origin main by tarball into scratch, plus `1_Project_Definition/` read-only) and the lane folders `<project>/.tools/b*/` read-only. Start from the device runs of 2026-11-24 and 2026-12-04 (the printer at 13:32, seat X228). State every search with its positive control. Never open `4_Credentials/`, `3_Access_Keys/` or `Source_Documents/`.
3. Decide by these rules:
   - **(a) At least one real capture to that reader exists, and none holds text, white space or CDATA beside the body or the body's element:** D1 stays. Add the capture's path and the bytes around the body to the kit as MEASURED evidence, and add a cell built from that capture's shape that must still be accepted.
   - **(b) Any real capture holds such a node** (white space included): D1 is withdrawn. Note 1 stays open for a lane that designs the rule against the capture.
   - **(c) No real capture exists:** D1 is withdrawn, and note 1 stays open, owed to a device-capture lane. **Name that lane in one paragraph:** what to capture, which seat and which run, and that Kam's printer is on.
   In (b) and (c), drop D1's product edits and their cells and mutants from `edits_x248.py`, re-word note 2's README sentence so it is true without D1, and keep owed 269's three points and K13 as drafted.
4. Write the amended kit as `tuesday/briefs/2026-12-04_B2596_SEAT-X248_oxpd1-agents-frame-and-census.md`: a new file, never the old one. New seat-tools go under your scratch. Re-run the drafter checks the old kit ran: the edits applied over BASE, the expected diff, the mutants' OLD texts occurring once, `stamp_check.py` rc 0. Re-measure main at the time and use it as BASE: main moved to `c69b8f110e9553fba45bd7fc2bed85f4206295e5` at 22:42, when PR 171 landed, and PR 172 (Lab paths) may land too. Keep the seat name X248, but use a branch name that holds `b2596`.
5. Write `tuesday/briefs/2026-12-04_B2596_DRAFTER-REPORT.md`. Its FIRST line is `STARTABLE: yes|no — Q-B1 outcome (a|b|c): <one line>`, followed by the evidence for the outcome with paths.

Return to Tuesday in under 120 words: the outcome letter, the capture paths (or the searches that found none), and the kit's path and byte count.
