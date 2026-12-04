# COMMISSION B2592 (Tuesday s386, 2026-12-04, written after the 21:30 note line): the next two OXPd heavy-slot lanes from sweep B2580 (OX1/OX2 shipped as X240/X241; the OXPd floor is empty). TWO DRAFTERS share this file; each writes ONLY its own lane.

**You are a read-only drafter** (Opus). Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Your launch message names YOUR lane letter. Write ONLY:
- your lane's kit, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2592<letter>_SEAT-<seat>_<slug>.md`;
- its REQUIRED `.measured` sidecar (`python3 -I -B /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, then filled, exit 0);
- your report, `..._B2592<letter>_DRAFTER-REPORT.md`, whose first line is `STARTABLE: ...`;
- scratch files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s386/d2592<letter>/`.
Nothing in any project folder, no Jira write, no GitHub write, no mail, no board post. Git in the OXPd_2 checkout: read verbs only; any clone goes in your scratch.

**Source of the lanes:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2580_SWEEP.md` section 1 (read it whole: the actionable predicate, the custody-dependent exclusions, the lane table). The sweep was written about 15:xx on main `a1c8eadc`; **main has moved since** (OXPd PRs 166-170 landed; R401 recorded them as C-260 to C-267, owed 314-316). So every item is RE-MEASURED at main's head at draft time (GET main; `git show <sha>:<path>`): an owed item already closed by a later PR is dropped with its evidence, never built twice. Read the OXPd owed list and CLARIFICATIONS from the FILES, not from the sweep.

**Held, never in these lanes:** anything depending on card `datasec-oxpd-token-custody-1204` (OPEN with Kam: the sweep's custody-dependent list; X238/X239 and their files, named in the sweep's OX10 row); anything needing a device run, a tenant or Azure write, or a word from Kam or HP; anything HPSM.

| lane | letter | seat | sweep row | owned paths (from the sweep; re-check disjointness against each other by program over the lane's planned file list) |
|---|---|---|---|---|
| Lab | A | X245 | OX3: owed 156, 157 (measured open at 15:xx), 153, 155 (carried); load reds 267, 292, 294, OXPD2-89, OXPD2-95 ("measure first") | `src/Datasec.Suite.Lab/**`, `tests/Datasec.Suite.Lab.Tests/**` |
| UP library | B | X246 | OX4: X224 M1, M2; owed 161; plus the onboarding doc line `src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs:38` as a single-file doc add (the sweep rides it with OX4) | `src/Datasec.Suite.UniversalPrint/**`, `tests/Datasec.Suite.UniversalPrint.Tests/**`, that one Onboarding file |

Seat numbers X245/X246 are provisional: before writing, check `ls /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs | /usr/bin/grep -i -c X245` (and X246) print 0, with a positive control on X240; if taken, use the next free and say so in the report.

**The form and the nearest model kits:** the lane rules of `2026-12-04_B2581_WAVE-FROM-SWEEP-B2580_COMMISSION.md` (read whole) apply; lane A copies the SHAPE of `2026-12-04_B2581A_SEAT-X240_oxpd2-up-settings-and-registration-pages.md`, lane B the shape of `2026-12-04_B2581B_SEAT-X241_oxpd2-common-pages.md`. **Learn from what those seats hit today** (their ANSWER files in the same folder, `2026-12-04_B2581A_ANSWER-*`, `_B2581B_ANSWER-*`, and the pickup's ledger rows for 12-04 in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/_ledger_laptop_datasec.md`): e.g. the Step 7 'no """ in any added file' check false-positived on a verbatim-string close; a kit that adds a ProjectReference must census tests that pin the reference list. SIZE each kit so the seat's total reading fits well inside one Opus window: point by path and line, do not inline what the seat can read. The heavy-slot lock and launch go through `launch_when_cool.sh` (read its header for the OXPd slot rule) — the kit says which lock it takes.

**Report:** first line `STARTABLE: yes|no — <why>`; then the kit's byte count, its reading total in KB, each sweep item with its re-measured state (open / closed by PR n / held, with the read), every default as a Q-n with your recommendation, and anything you could not measure.
