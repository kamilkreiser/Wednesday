# COMMISSION B2723 (Tuesday s457, Mon 2026-12-07): ONE fresh actionable sweep of NexusAI, MPS and Composer, no kit.

Commissioned under Kam's standing order of 2026-10-24 (verbatim: "check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request").

**You are a read-only drafter.** Commission B2619 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2619_FRESH-ACTIONABLE-SWEEP_COMMISSION.md`, read it whole) and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read it whole) bind you, with B2723 in place of B2619 and the changes below. Where they differ, this file wins.

- **Scope: NexusAI, the MPS Commercial Calculator and the Security Composer ONLY.** No OXPd lane (sweep B2720 covers it), and nothing of HPSM or HPSM-POC (Kam's hold runs to the end of Thu 2026-12-10). B2619's OXPd, X260, kit D and token-card paragraphs do not apply to you.
- **Write ONLY** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2723_SWEEP.md` and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s457/d2723/`. STOP if the sweep file exists. Never write to /tmp. Never type `cd`.
- **Read verbs only, everywhere:** no Jira write, no GitHub write, no card, no mail, no board post, no GET to any production or demo host. Project `.env` keys are sourced transiently for tracker reads and never printed or copied.
- **Datasec only:** the card store is shared between clients. Read single cards with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show <id>`, or pipe any `list` straight into a `Datasec/` filter. Never print a raw listing.

**Your starting point:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2619_SWEEP.md` sections 1, 4, 5 and 6. Tuesday has NOT re-read these projects' heads or boards today: read each yourself, and your read wins. Find what landed, launched or was ruled since then with `/usr/bin/grep -n -i -E 'NexusAI|MPS|Composer' /Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/NEXT-PICKUP-TUESDAY.md | head -60` (newest blocks are first; it is a pointer, not a source). For each lane B2619 named, say DONE (PR and sha read now), IN FLIGHT, HELD (why) or OPEN.

**Rulings to carry (open each card with `show` and quote the option's detail):** `datasec-nexusai-rd1062-scim-kept-token-1205` and `datasec-nexusai-rd1069-four-reads-roles-1205`; plus any other Datasec card ruled since 2026-12-05 that names one of these three projects. A lane unblocked by a ruling says which one. The Composer: no DEPLOY of a changed content release without Kam's own card; cutting the release on main is allowed.

**What to return, in the file's head, under 300 words:**
1. Counts per project (actionable, needs Kam, excluded), each with its predicate and the `board_count.sh` line it came from.
2. The ranked lanes: project, ticket key, the scope sentence quoted, owned paths, disjoint yes or no (by program, with a control that fires), whether it needs the project's test lock, rough size, and gate class.
3. The TWO lanes to kit first, and why.
4. NEEDS KAM: each question with a default, after checking for an existing card.

Then the detail, under about 30 KB in total. Name a lane only if a ticket or a recorded finding asks for it. Last line `LAST READ: <clock printed by date>`.

**Reply in under 120 words:** path and bytes, lane count per project, the two lanes to kit first, the NEEDS-KAM count, and anything you could not read.
