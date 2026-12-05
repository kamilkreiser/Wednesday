# COMMISSION B2705 (Tuesday s447, Sun 2026-12-06, written after a clock read of 09:58:45): ONE fresh OXPd actionable sweep, no kit.

Commissioned under Kam's standing order of 2026-10-24 (verbatim: "check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request"), OXPd FIRST (Kam 2026-11-27: "please keep prioritising OXPd as I would like a working copy before chistmas").

**You are a read-only drafter** (Opus). Commission B2685 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2685_OXPD-MORNING-SWEEP_COMMISSION.md`) binds you token for token, and through it B2657, B2630, B2619 and DRAFTER_RULES.md (read each whole), with B2705 in place of B2685 and these changes. **Scope: OXPd_2 ONLY.** Write ONLY `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2705_SWEEP.md` and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s447/d2705/`. Never write to /tmp; never cd. STOP if the sweep file exists.

**Your starting point:** the morning sweep `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2685_SWEEP.md` (read whole). Since then (GET each yourself; your GET wins): PRs 206 to 210 landed; **main = `5ba45756fabadd0c7a90c87860b88cab49102cb2`** (PR 210, read by Tuesday by GET at s447; 0 open PRs). Records R425 to R427 wrote BACKLOG to item 384 (REPORTED; re-measure). For each B2685 lane say DONE (PR + sha read now), IN FLIGHT, HELD (why) or OPEN.

**IN FLIGHT, never in any lane you propose (read each kit's owned-path / partition section whole to get the paths):**
- **X299** (kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2702A_SEAT-X299_oxpd2-signin-on-app-open.md`, design `..._B2702_SIGNIN-ON-APP-OPEN_DESIGN.md`): sign-in on app open (heavy slot 1).
- **X298** (kit `..._B2701A_SEAT-X298_oxpd2-up-pull-dialog-and-release-pins.md`): Universal Print pull dialog + owed 380/381 (heavy slot 2).
- **OXHR2 PART B2** (U3, U4, C1-C6, the 13 States): awaits Kam's answers (drafter B2704 is writing his question document): EXCLUDED as "awaits Kam (B2704)".
- **Records:** the next records pass R428 owns `BACKLOG.md`, `1_Project_Definition/CLARIFICATIONS.md`, `5_Project_History/history.md`; records items are "to R428", never a lane.
- Kam's 08:34 words (panel screens time out too fast) are an owed DESIGN item: list it under NEEDS-KAM only if the records show the time-out values need his choice; otherwise propose it as a lane with the values as a Question with a default.
- Log Analytics / telemetry / audit-feed items: check `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/kam_awaiting_counts.sh` and the decision store (`decision_queue.sh show <id>`, read verbs only) for B2655's card: if ruled, they are actionable under the ruling; if not, EXCLUDED.
- Measure live panes yourself with `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`.

**Ranking:** both heavy slots are held, so rank (1) NON-heavy lanes that can start NOW beside X298/X299 (docs, design notes, step sheets, records-free text, read-only analysis lanes, tooling under OXPd's own scripts), each with disjoint owned paths (run the disjointness tool on a copy, controls firing), and (2) the ONE best heavy lane for the first slot that frees, with its overlap against X298 and X299 stated by line. Keep under about 40 KB. Reply under 120 words: path and bytes, lane count, the beside lanes, the next heavy lane, NEEDS-KAM count, differences from the facts above.
