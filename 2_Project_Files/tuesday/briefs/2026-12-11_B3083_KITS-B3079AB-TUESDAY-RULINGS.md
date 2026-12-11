# Tuesday's rulings for kits B3079A (X479) and B3079B (X481): S4 answers. Tuesday s559, Fri 2026-12-11.
These are the coordinator's own decisions inside the product owner's ruling `datasec-oxpd-card-tap-callback-correction-1211` = a ("Build it HP's way"), written as Tuesday's, not his. Each one is read against the kit text (B3079A Q2/Q7/Q8, B3079B Q2) and his words on the board.

## Correction to both kits' premise (read at source by Tuesday s559, kam_rulings_today.sh 2026-12-09)
The kits say "his 2026-12-09 word holds the seam off every route until after Fri 18 Dec". His 2026-12-09 16:21 card reads, verbatim: `datasec-oxpd-action-security-proof-not-switch-1209: a — Prove both, switch the sign-in after Fri 18`. That card is about SWITCHING THE SIGN-IN, not about which routes exist. His 2026-12-11 card puts this path in Sunday's test ("Sunday's test checks it"). Tuesday's reading: the route may exist and be PROVED before Fri 18 while it is off by default; the printer's sign-in is not switched to it before Fri 18. The kits' Q4 wording is corrected to this in the Stamp.

## A Q2 (reserve): (a) ONE reserve per decoded card, on the first HID trigger after it (HP's way, B3074 D3). Why: it is HP's way, which he ruled; a reserve per trigger would start repeat sign-ins.
## A Q7 (SECURITY, card-report credential): (a) a per-start credential in `HidStartReadingAction`'s `networkCredentials`, hash only in memory, verified by the callback route. Why: (b) is an unchecked public callback a stranger could feed card bytes into. The exception to `AR:22` ("no builder takes a password") is narrowed to that ONE builder and that ONE field; the kit's cells must show no other builder takes one, and that the plaintext never reaches a log or a STATUS line. The full post-Christmas security review (his 2026-12-09 15:58 words) re-examines it.
## A Q8 (SECURITY, session cap): (a) `MaxSessions` = 64, the 65th device refused until a revoke or restart, named in Limits. Why: fail closed; evicting the oldest lets one caller push out live devices. A fleet over 64 devices per server is a follow-up ticket, not this lane.
## B Q2 (SECURITY, route mapping): (a) map it, OFF by default (404 while off). Why: Sunday's test must be able to reach it once a later wiring step turns it on in the lab only; switching the sign-in stays after Fri 18 as he ruled. Off-state cells must prove 404 with no body and no side effect.

## Not ruled here (owed)
- The accessory context id has no source on main (drafter B3079 item 4): no reader starts on a device without an owned-accessory registration lane. A drafter is commissioned for it (B3084).
- Kit B vs the B3080 phone-app kits on `ServerHost.cs`: checked at the stamp once B3080 reports.
