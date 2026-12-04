# B2580 COMMISSION (one in-session sweeper, READ-ONLY): Datasec afternoon ticket sweep, 2026-12-04, written after the 15:33 note line

Commissioned by Tuesday s378 under Kam's standing order of 2026-10-24 ("check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request"). The morning sweep (`2026-12-04_B2560_SWEEP.md`, 09:13) is more than four hours old, and lanes have landed since.

**The form:** follow the morning commission `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2560_MORNING-SWEEP_COMMISSION.md` WHOLE: scope, exclusions, rules and output shape. Only the changes below differ. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole.

## Changes from B2560
- **Write ONLY:**
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2580_SWEEP.md`;
  - scratch files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2580/`.
- **Start from B2560_SWEEP.md.** For each lane it named, say whether the lane is DONE (landed: give the PR and main sha read now), IN FLIGHT, or still OPEN. Re-read each board at source; never carry a row from the morning file unread.
- **In flight now; do not re-propose these:**
  - **OXPd:**
    - test-server tool B2570T, for kit X237 (Kam's retest asked for Saturday);
    - X238 and X239, HELD on card `datasec-oxpd-token-custody-1204`;
    - anything that makes the Microsoft sign-in live, also HELD on that card.
  - **NexusAI:**
    - PR 295 (RD-1064 percent cell);
    - drafter B2578 (RD-1064 user-table follow-on).
  - **MPS:**
    - PR 240 (MPSCALC-434 group-size refusal).
- **OXPd FIRST.** Kam wants an MVP and early changes by mid January 2027, and a working copy before Christmas. List every OXPd lane that does NOT depend on the token-custody ruling, the printer, or Azure writes: panel apps against fakes, records passes, BACKLOG owed items, test gaps. Partition them into DISJOINT lanes by directory, each with its owned paths. The build lock allows one heavy OXPd build seat at a time unless the project's lock rules say otherwise, so name which lanes need the lock.
- **Then NexusAI, MPS and Composer, in that order.** HPSM and HPSM-POC stay excluded (Kam's hold to 2026-12-10).
- **The census.** For every lane you propose, check that it shares no file with the in-flight items above.
- **Needs Kam.** List each ticket that needs a ruling from Kam, with its question and a default. Tuesday turns these into cards.

Return under 200 words: the counts per project (actionable, needs-Kam, excluded, each with its predicate), the first wave you recommend (lane ids, owned paths, and whether each needs the lock), and any NEEDS KAM item.
