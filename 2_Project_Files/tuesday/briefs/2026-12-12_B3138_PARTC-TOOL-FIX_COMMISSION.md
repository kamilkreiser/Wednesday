# COMMISSION B3138 (Tuesday s575, Sat 2026-12-12): narrow fix to the PART C tool and kit B3136B before its stamp

Fixer for Tuesday. Evidence that triggered this: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3137_STAMP-EVIDENCE.md` (read its BLUF and jobs 6, 7 and 9 whole).

## The defect (measured by Tuesday)
`kit-tools-partc/pc3136.py:115` puts `Datasec/OXPd2-X465` in NEVER_BESIDE. gate_check reads `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` (:493), and X465's pane %2363 carries exactly that name and stays open (holding in W1) until 12:45 Sunday. So on Sunday seat X500's `T gate` shuts at Step 2. The kit's own HOLDS forbid only X465's FORWARDER (`-L ... lab-to-server`), which the gate already refuses by shape (selftest case at :1052).

## The fix: this list is CLOSED (anything else you think needs changing: list it under FOR TUESDAY and do not do it)
1. `pc3136.py`: remove ONLY `"Datasec/OXPd2-X465"` from NEVER_BESIDE. Keep every other name. Keep every forwarder rule as it is (one `-R lab-to-site`, never `-L`, never `lab-to-server`).
2. `pc3136.py` selftest: the case at :1055 "GATE SHUT beside X465" becomes "GATE OPEN beside X465's pane with no forwarder of its own" (the same inputs, expecting open). ADD one case: X465's pane present AND its `-L 0.0.0.0:443:lab-to-server` forwarder running -> GATE SHUT. Keep :1052.
3. Re-run `TMPDIR=<your scratchpad> python3 -I -B pc3136.py --selftest` (expect the count to rise by 1 and all PASS) and `list`. Write the new `SELFTEST.txt` from that real run. Then plant a mutant: put X465 back in NEVER_BESIDE on a scratch copy, and show your new OPEN case goes red. Restore, re-run green.
4. Kit `2026-12-12_B3136B_SEAT-X500_oxpd-sunday-part-c-card-reader-registration.md`, three wording corrections, nothing else:
   a. THE TOOL section: "and X465/X440/X454/X464 panes" becomes "X440/X454/X464/X233/X232 panes, and X465's `-L ... lab-to-server` forwarder (X465's pane itself may be open, holding)". The S4 slot label "(allowed beside you; never X465, X440, X454, X464)" becomes "(allowed beside you, X465's holding pane included; never X440, X454, X464, X233, X232)". The HOLDS "Never: beside X465's forwarder" stays.
   b. S1 slot label: "grant rows by title at lines 19, 21, 23 of EXPIRING-GRANTS.md" becomes "grant rows BY TITLE in EXPIRING-GRANTS.md (line numbers move; Tuesday names them in S1)".
   c. WHY, the action-target sentence: say the code fixes the path `/oxpd1/agents/action` and requires the host to equal `Suite:HostName` (`Oxpd1RegisterCardReaderVerb.cs:106-137`); the host `printsuite.mock.datasec-rd.com` is the tool's (`pc3136.py:120`).
   Edit by temp file + `os.replace`; first `cp -n` the kit to `<kit>.pre-b3138`. Leave every `____` slot unfilled.

## Rules
Write only in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` (the kit, its backup, `kit-tools-partc/` files with a `.pre-b3138` backup of pc3136.py and SELFTEST.txt, and your report). Nothing under `!CODING`, no az, azbridge, printer, git write verb, mail, board or pane. Never delete.

## Report
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3138_FIX-REPORT.md`: the unified diffs of pc3136.py and the kit, the new sha256 and bytes of all four tool files, the selftest and list LAST lines quoted from the real runs, the mutant result, FOR TUESDAY. Last line exactly `FIX B3138: DONE` or `FIX B3138: STOPPED <why>`.
