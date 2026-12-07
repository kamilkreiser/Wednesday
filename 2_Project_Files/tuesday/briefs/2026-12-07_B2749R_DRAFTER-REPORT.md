STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-4 default-answerable); no other seat needed first. Kit 11818 bytes; stamp_check 31 of 31 claims measured. S3: no live OXPd2 pane at drafting (tmux count 0).

# B2749 drafter report: seat R433, OXPd records (16:39 words, pull request 223)

## Decisions
- Form of R432: frozen texts beside a small tool (b2749r.py, texts_b2749r.txt). Two C entries: C-340 his 16:39:18 words verbatim (two spaces kept, read with seconds from kam_msgs.sh), his taps 16:39:19 a "Turn it on, test registration" and 16:39:32 a "Land it now, restyle later", AMENDING C-337 by a new entry (C-337 untouched); quotes the gate-b card's risk sentence and option detail as the Minor-3 acceptance, test environment. C-341: 223 landed 17:20:15 AEDT as f25abc4c, one parent b64af75f, tree aa30e3b6 = head b2a01b2a's tree (GET); 3 commits, 17 files, 7 of 7 at merge, 12 of 12 at head; PanelRoutes.cs and PanelDevices.cs not in the compare; both entry MapPost lines and EntryPath "/panel/entry/phone" read at the squash. The seats' deviations and the three verdicts are relayed; Minor-A is a design line with no fix.
- BACKLOG: no tick. The grep of open items (phone, device code, entry/phone) gives 302 and 379; 223 closes neither. One note goes under 382. The tool STOPs if that set changes.
- Card ids, names and coordinator paths stay out of the records. The scanner enforces this, and every quote is checked against its pinned source (7 sha256 pins) and against the texts.

## Questions (defaults in the kit)
- Q-1: one note only, under 382. Alternative: a second note under 302, whose admin-only fence X319 relayed as changed.
- Q-2: Minor-3 recorded as accepted by the gate-b tap.
- Q-3: two entries, not three.
- Q-4: the public-client switch is recorded as tapped only.

## Never run
- write against the real records, and the seat's whole flow.
- Run: selftest 41 of 41 PASS on the final tool; gather (GET); check, build, write CLAR/BACK/HIST, cmp (rc 0 each) and manifest on COPIES in <d>dry/. The real records' sha256 are unchanged (571ac1db, 347e8ea9, 5143dcfd).

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s465/d2749/)
- b2749r.py sha256 1af63aebde66f8c28e741cbcb532005b925f6e02227d19b782f11a40795116c0
- texts_b2749r.txt sha256 7bdf4fbf02580bade81aa159d419104ee05cb63b25445f503dc2e002c0ab6712
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2749R_SEAT-R433_oxpd2-records-phone-signin-landing.md, with .measured.
- Note: the seat's Step 3 runs kam_msgs.sh with WED_AGENT=tuesday (the board read needs this seat's certificate). If the seat's shell cannot reach it, it STOPs.
