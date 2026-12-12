# COMMISSION B3135 — drafter: re-draft seat X465 (Sunday lab window) for main ea74931e with the card-tap switch on

From Tuesday (s574), Datasec / OXPd_2. You are an in-session DRAFTER (Opus). You write ONLY in Tuesday's tree under
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. You never write in `/Volumes/Datasec_DEV/!CODING/`, never call `az`
(the tool's fake az in its own selftest is fine), never contact the printer, never launch a seat, never push, mail or post.
Never `cd`; absolute single-quoted paths. Mark every fact MEASURED (with the command), RELAYED (with its file) or PREDICTED.

## WHY
- Kam's product-owner test is Sun 2026-12-13, path open 12:45 to 15:00 AEDT (card `datasec-oxpd-sunday-test-time-1211` = b).
- Kam ruled card `datasec-oxpd-sunday-action-credential-check-1212` = a: the FIRST trigger on Sunday records only the
  Authorization scheme and whether a signature header is present (values never logged), then adjust inside the window.
  He also asked "please also build the fallback option": PR 328 (lab switch only) is MERGED, main = ea74931e7177473824812344cb567f01b5911f17 (RELAYED, handover DELTA 2684; re-GET it).
- Seat X465's kit `2026-12-11_B3048A_SEAT-X465_oxpd-sunday-printer-test-window.md` was drafted against main 7d93e45f and its tool
  (`kit-tools-x465/`: mk3048.py, vm3048.py, stamp3048.json base b5569e92, SELFTEST 388/388) can add exactly ONE compose.json
  member, `Suite__UniversalPrint__LabHeldJobs=on` (B3050B report). For card tap to work on Sunday at all, the lab container
  needs the card-tap switch configuration (`Suite:Oxpd1:CardTap` and whatever else PR 328 / the earlier card-tap PRs read)
  ON. Drafter B3132's report, FOR TUESDAY 3, says so; its item 15 gives the order: image holding the lane, switch on,
  `oxpd1-register-card-reader --execute` after the image is up, then the first tap.

## THE JOB
1. Read WHOLE: the B3048A kit, `2026-12-11_B3048_DRAFTER-REPORT.md`, `2026-12-11_B3048_STEP-SHEET.md`,
   `2026-12-11_B3050B_DRAFTER-REPORT.md`, `2026-12-12_B3132_DRAFTER-REPORT.md`, `2026-12-12_B3132A_SEAT-X498_oxpd-sunday-action-token-fallback.md`,
   the project's `CLAUDE.md`, and the PR 328 body (`gh api -X GET repos/datasecau/OXPd_2/pulls/328 --jq .body` under
   `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`). Read `mk3048.py` as needed.
2. MEASURE by GET at main ea74931e (or a later main if it moved; say which): every configuration key the card-tap path reads
   (grep the source for the `Suite:Oxpd1:` section, IConfiguration reads, options binding), their defaults, and which must
   be set for (i) the main card-tap path and (ii) the PR 328 token fallback. Whether BASE holds UP2 (X461) and the BACKLOG 486
   tile change. compare/3a52f970...BASE (ahead, behind, files; build inputs changed). check-runs on BASE (count, conclusions).
3. RE-CUT the tool into a NEW folder `kit-tools-x465b/` (never edit `kit-tools-x465/`): from mk3048.py, ON-member set =
   the measured card-tap keys (+ LabHeldJobs only if BASE holds UP2 and 486; else a question with default off), base = BASE.
   Keep every existing refusal; the way back (`back`) removes every member it added. Selftest must pass with a mutant that
   is killed; record LIST / PLAN / DRY-RUN last lines and sha256 of each tool file. Re-hash dep2339/clone/heavy as before.
4. WRITE kit `2026-12-12_B3135A_SEAT-X465_oxpd-sunday-printer-test-window-cardtap.md` (+ `.measured`), standalone,
   6 to 15 KB, superseding B3048A (say SUPERSEDES B3048A in its first lines). Keep B3048A's holds and STATUS discipline.
   Add: the first-trigger record step per card 1212 = a (scheme and signature-header presence only, never values), and
   where in the step sheet it sits. Step sheet: write `2026-12-12_B3135_STEP-SHEET.md` updated for card tap (Kam's words
   only from his recorded messages; no invented steps).
5. The card-reader registration (`oxpd1-register-card-reader --execute`) talks to the printer. The X465 kit forbids printer
   actions by the seat. Do NOT resolve this yourself: put it as a question with a default you recommend, naming who runs
   it, when, against what, and what it writes (MEASURED from the code).
6. Report `2026-12-12_B3135_DRAFTER-REPORT.md`: BLUF, what you measured (with commands), questions each with a default,
   and the stamp slots you could pre-fill. LAST LINE exactly `DRAFT B3135: DONE` (or `DRAFT B3135: STOPPED <why>`).

## LIMITS
Deadline: Tuesday must stamp and launch with time for PART A's deploy before 12:45 Sun; aim to finish within about 2 hours.
Each question carries a default. A fact you cannot measure is written UNMEASURED, never guessed.
