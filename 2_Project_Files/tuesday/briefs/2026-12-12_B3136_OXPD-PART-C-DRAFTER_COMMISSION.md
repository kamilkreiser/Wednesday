# COMMISSION B3136 — drafter: PART C (card reader registration + card tap on) and the first-trigger record, for Sunday

From Tuesday (s574), Datasec / OXPd_2. You are an in-session DRAFTER (Opus). You write ONLY in
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. Never write in `/Volumes/Datasec_DEV/!CODING/`, never call `az`
(a tool's fake az in its own selftest is fine), never contact the printer or the lab VM, never launch, push, mail or post.
Never `cd`; absolute single-quoted paths; in zsh never an unquoted word starting with '='. Mark facts MEASURED (command),
RELAYED (file) or PREDICTED.

## WHY (RELAYED)
- Kam ruled card `datasec-oxpd-sunday-cardtap-needs-registration-1212` = a at 11:40:55 today, label verbatim: "Build step C
  today, run it Sunday morning". The card's option detail (Tuesday's words he chose): "A seat builds and tests the registration
  step and the first-trigger record today (more usage, about two seats); it runs Sunday before 12:45 only if ready by Saturday
  10pm and the lab reaches the printer. Otherwise card tap is not live Sunday and I tell you on the board before the window."
- Card `datasec-oxpd-sunday-action-credential-check-1212` = a: the FIRST trigger records only the Authorization scheme and
  whether a signature header is present, values never logged.
- Drafter B3135's report `2026-12-12_B3135_DRAFTER-REPORT.md` (read WHOLE) and kit `2026-12-12_B3135A_SEAT-X465_...-cardtap.md`
  (STAMPED, seat X465 RUNNING PART A: lab to main ea74931e, card tap off, DEPLOY DONE BY 18:00 Sat) give: the verb
  `oxpd1-register-card-reader --execute` (printer write, server stopped, needs the response key path), its Q-5 and Q-6, and
  `kit-tools-x465b/` (mk3135/vm3135 with a tap-on mode: members `Suite__Oxpd1__CardTap=on`, `Suite__Oxpd1__CardTapAgentId=<id>`).
- Grants (EXPIRING-GRANTS.md lines 19, 21, 23, RELAYED by Tuesday's stamp): the OXPd emulated client environment; the Azure
  mock client environment up to A$120 a month; "the M577 is ours for the OXPd project" (Kam 2026-11-27 17:54:13).

## THE JOB — three outputs, each standalone (6 to 15 KB), each with `.measured` sidecar and a Stamp section of four-underscore slots
1. **Kit B3136A, a BUILD seat on OXPd_2 (first-trigger record, Q-6 (a)).** The smallest lab-only change that logs, on the action
   route, the Authorization scheme word (Basic / Bearer / none / other) and signature-header present yes/no, never a value, only
   when the card tap switch is on. Branch from main by GET; tests red-first then green; RULES clean; READY line for a G1 gate;
   no merge (Tuesday merges after the gate, head-pinned squash through CodeQL). MEASURE at main: the log line, the test project,
   the existing cells, and whether any logging rule bans it (grep the frozen rules against it).
2. **Kit B3136B, the PART C seat.** Runs Sunday morning AFTER X465's `PART A: READY` (or after a second image if B3136A lands:
   say which, and whether PART C must re-image to carry B3136A's change; if so it is PART C's `up-img`). Steps: login; a
   READ-ONLY reach check from the VM to the printer (measured how, at which address; a FAIL = STOP, card tap not live); server
   stop; the verb with `--execute` against the M577 by the VM's device entry (args MEASURED from the verb's code and history.md);
   the two compose members via a tool cut from `kit-tools-x465b` tap-on mode (the agent id from the verb's output, never typed);
   restart; health; store check; logged out; last line `PART C READY ...` or `STOPPED`. Way back: compose restored, the image
   kept, and what the registration leaves on the printer named. Never beside X465's forwarder (PART C closes before 12:45).
   Cut the tool into a NEW folder `kit-tools-partc/` with a passing selftest and a killed mutant; never edit `kit-tools-x465b/`.
3. **Report `2026-12-12_B3136_DRAFTER-REPORT.md`:** BLUF; the timeline to 22:00 Sat (B3136A build + gate + merge; B3136B tool
   ready) and to 12:45 Sun (PART C run), with each step's PREDICTED length; questions, each with a default; stamp slots you
   could pre-fill. LAST LINE exactly `DRAFT B3136: DONE` (or `DRAFT B3136: STOPPED <why>`).

## LIMITS
Finish within about 90 minutes. A fact you cannot measure is UNMEASURED. No question without a default. If the 22:00 gate is not
reachable on your measurement, say so in the BLUF's first line.
