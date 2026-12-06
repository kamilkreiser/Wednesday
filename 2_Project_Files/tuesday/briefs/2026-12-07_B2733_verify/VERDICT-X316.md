# VERDICT B2733, X316: the addressing version of the sign-out and scan calls (G1, round 1 of 2)

Repository `datasecau/OXPd_2`. Head `32973aba5c30d37648e7ac8f355942065b6cc534`, base (main) `6a7842c6aacf5f40a8ca59aac02dbda56c366f1d`, both re-read by GET at 08:52 AEDT on 2026-12-07: 1 ahead, 0 behind, 7 files. I read both trees from tarballs fetched by GET, not from the seat's clone. The raw logs are the seat's; the hosted logs I fetched myself.

**Blocker 0, Major 0, Minor 0, Info 2.** How the M577 answers these two calls is UNMEASURED, before and after this change.

## The questions
**5. Does any place in the server still build the options without a version?** No. My own census (`census.py`, 525 C# files of `src`) looks for explicit and target-typed `new`, methods that return the options, client constructions and binding by reflection. It finds 7 places that build the options:
- Server, 3: `PanelSessionEnder.cs:56` and `Oxpd1PanelScanStarter.cs:45` name 2004/08; `Oxpd1OnboardAgentVerb.cs:275` takes the operator's required argument.
- Lab tool, 4: each passes its own option on.

The session and scan callers write their envelopes with the client's version. No other server code writes a SOAP request to a printer.

**6. Do N30 and N31 read what the device received, through the product's callers?** Yes.
- N30 posts the panel's sign-out; the host's own ender makes the call. N31 takes the starter that the host binds, asserts its type and calls it; it does not go through the panel's scan POST.
- The fake device parses the body it received. The expected text is written out in the test, not taken from the library.
- On BASE's product they were the only reds: Total 774, Failed 2 (772 and 0 failed before the cells). That BASE was `bd6f12b1`, before the rebase.
- The mutants, from the raw logs, with 0 time-outs and 0 compile errors:

| Mutant | Result | Assertion that failed |
|---|---|---|
| `mSignOut2005` | Total 774, Failed 1 | N30 at `:280`, text compare; actual starts `Action http://www.w3.org/2005/08/addressing` |
| `mScan2005` | Total 774, Failed 1 | N31 at `:191`, 3 of 3 requests, the same actual text |

**7. Is each call still sent once?** Yes. The only code change is the one property in each caller. There is no loop, second try or redirect in the client path. N30 asserts a single request; N31 asserts the three operations once each, in order.

**8. Does any sentence claim too much?** No.
- `Oxpd1ClientOptions.Addressing` names one read, one printer, its firmware and the date; these match `2026-11-24_B2044_STATUS.md` (2005/08: empty 400; 2004/08: 200).
- Both callers still say that the answer of a real device is UNMEASURED. The scan start's two option calls are not the two profile calls that were measured on 2026-12-05, so that is right.
- "The version HP's own client library sends to these services" is true at source: `SoapProxy.cs` of SDK 1.8.4 sets the August 2004 version, and HP's UIConfiguration and Scan clients derive from it.
- "The host's sign-out calls it" is true, and replaces a false line.

**9. Anything not ordered?** No. The paths are exactly the kit's seven, all modified. All seven files have the kit's AFTER sha256. The commit message equals the frozen file.

**10. With X313 landed, in either order.** No shared file, and no text or test of one makes the other false. X313's "sign out there" means the printer's own sign-out and promises nothing about this call. X316's cells hold no text of X313's page. Expected after both: total 5342, rules 1136 (DERIVED: 5324 + 16 + 2; 1135 + 1).

**11. The hosted run 47705768705, attempt 1, success.**

| | Head | Main's own run 47702605628 |
|---|---|---|
| linux | total 5326, failed 0, skipped 4 | 5324, 0, 4 |
| windows | total 5326, failed 0, skipped 21 | 5324, 0, 21 |
| guards | clean: 48, 46 oxpd1, 49, 47 oxpd1 | the same |
| unit / floor | 162 / 162 | the same |
| rules | clean, 1135 files | the same |
| secret scan | success, no leaks in 478 commits; its planted controls fired | 476 commits |

CodeQL: NOT YET RUN on this head (it runs on the pull request).

## Findings
- **I-1 (Info).** FOUND: the adapter README's "Not run against a device" bullet, which this change edits, now says that apart from the one M577 reading, what a device answers is UNMEASURED "until the first commissioned connection". That connection has happened, and other calls were answered in 2004/08 (agent records on 2026-11-24, the button on 2026-12-03, scan profiles on 2026-12-05). It claims too little, not too much. The kit names the neighbouring button bullet as stale, not this one: add it to that records line. TESTED: the text against three STATUS files. NOT tested: a device. HOW: reading.
- **I-2 (Info).** FOUND: `src/Datasec.Suite.Server/README.md` describes the sign-out call in detail (from line 462) but not its version. The kit kept that file out because X309 was changing it; X309 has landed, so a later change can add it. HOW: search of the server folder.

## Not run
.NET build and tests: NOT RUN by me. The mutants and publishes ran before the rebase and were not repeated after it, as the kit orders; the seven files are the same bytes. No printer, so nothing here shows that the sign-out or the scan works on the M577. A printer that accepts only 2005/08 would now refuse these calls; none is known.

Evidence: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/g2733/` (`census.py`, `mutlog.py`, `hosted.sh`, `hosted-x316/`, `hosted-base/`, the trees).

GATE B2733-X316: GO WITH FINDINGS
