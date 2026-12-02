# COMMISSION B2460 (Tuesday s362, 2026-12-02): draft the kit for seat M183, round 2 of MPS lane 4 (M182), closing gate B2452's F1 and F2

**You are a read-only drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2460_SEAT-M183_mps-lane4-round2-f1-f2.md`, its REQUIRED `.measured` sidecar (`stamp_check.py --init`, filled, exit 0), your report `..._B2460_DRAFTER-REPORT.md` (first line `STARTABLE: YES` or `STARTABLE: NO <why>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2460/`. **The form** is M182's own kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2435B_SEAT-M182_mps-lane4-issued-acceptance-authref.md` (read whole, with its STATUS and the gate verdict `tuesday/briefs/2026-12-02_B2452_verify/VERDICT.md`, whole).

## The work (from gate B2452, GO WITH FINDINGS @ a2cb2fd; re-read each finding in the VERDICT and cite its lines)
- **F1:** in `QuotePersistenceTests.cs`, the warm-up read at line 103 sits after the clock advance, so the restart test's "GET never moves updatedAt" check is disarmed. Move it before the advance. Red-proof by the gate's own planted fault (name it from the VERDICT), green after.
- **F2:** move the WORDS-PENDING B2435 block out of the open B444 block in `QuoteEndpoints.cs` (lines 1343 to 1348 per the gate). No behaviour change; prove it with the suite.
- Read both locations at the branch head `a2cb2fd3...` of `b2435/m182-mps-lane4-issued-acceptance` by GitHub GET (full sha from M182's READY line in its STATUS) before you freeze any line number.
- One commit on top of that branch (plain push, no force); the whole suite in the project's form; the counts pair; nothing deployed; no Jira write.
- Gate: a re-check of the round-2 diff only (G2 scope over two files), per the two-NO-GO rule.

## Hold that binds
M182's LANDING waits for Kam's ONE MPS names card (DELTA 1780: N1-N8 built, N9 checklist unbuilt, words W-1..W-6). This round lands nothing; it ends READY. Say so in the kit's HOLDS.

## Partition
Name every live MPS pane at drafting (expected none). M183 owns the two files above on that branch and its own lane folder only.

## Binding lines
No `cd`; quote every path. Never enter `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` except the in-process credential reads DRAFTER_RULES allows; every recursive search excludes them. Never type a clock. GETs only on GitHub and Jira. Seat model per `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/specs/model-routing.md` (name the row). Pane `Datasec/MPS-M183`.
