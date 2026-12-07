STARTABLE: YES - after the stamp (S1 to S7; Q-1 answered in words); no other seat needed first. The seat stops after the look for Tuesday's GO (ANSWER-1) unless S2 says go on. Kit 13763 bytes; stamp_check 18 of 18 claims measured.

# B2738 lane C drafter report: seat X321, the M577's clock in three pages

**In short.** A new tool, `clock_x321.py`, replaces X318's one-save tool. It matches the page X318 kept. The date form must hold exactly the 20 controls X318 read, in order. The zone and the time server sit on the pages behind the `TimeZoneSettings` and `NTSSettings` submits, and nobody has measured those pages yet. So the tool first LOOKS at them with no save: it prints their forms (names and types, no values), records the old values to `look-x321.json` and signs out. The kit then STOPS for Tuesday. After a GO there is a second run in a new folder, with `--expect` pinning the forms seen in the look. It makes three saves: zone to Sydney, server to a public one, then the date form with NTP on and the manual time set to this Mac's Sydney time. Each save is read back. The undo works per step.

## Decisions the drafter made
- **How a sub-page is reached (Q-1, STOP-class).** The commission asks for the pages to be read "read-only first". The tool tries GETs of four guessed paths per page first. Those cost nothing, but they are guesses. Only with `--nav-post` does it then click the submit: one POST of the date form exactly as served, with only that submit in it, which is what a browser sends. This M577 has done this before: X191's CertificatesTabs button POST answered 302 to a page it could GET (B2472 STATUS line 157, RELAYED). If the click also saves the date form, it saves the fields as served, so the clock fields would be a few seconds stale. To catch that, the tool re-reads the date page after every click and stops on any other setting change (`NAV CHANGED`). Clicks are counted apart from saves (`nav posts <n>`).
- **The date form is pinned, the sub-pages are generic.** The date form must equal `DATE_NAMES`. On the zone page the tool needs exactly one POST form whose list holds `Sydney` exactly once. On the time-server page it needs exactly one server field (a port, interval or hour field is not one). Both pages need exactly one distinct Apply/Save/OK pair; the hidden base-focus twin X318 met counts as the same pair. The tool refuses before a write on anything else.
- **Write-ahead ledger.** Every save is listed in `saves-x321.json` before it is sent. The undo reverses only what is listed, in this order: zone, server, then the date form. It runs the date form only if step 1 or 3 was saved, because a zone change can move the wall clock. It is one undo per folder, and one run per folder.
- **A confirmation dialog after a save is not answered.** The run ends in FAIL with the undo owed (Step 6 rule (a)).
- **Scrub fix.** X318's kept page still holds `var CSRFToken = "..."` twice in its scripts. Only the input values were blanked. The token belonged to a session that had already ended. The new tool also blanks script tokens. The fixture is a copy with them blanked; the original in X318's lane is untouched (not mine to change).
- The step 6 FAIL rule reuses X318's three undo triggers, with the zone check made per step.

## Questions (5; one STOP-class)
- **Q-1 (STOP-class):** may the look click the submits (`--nav-post`)? Default yes.
- **Q-2:** after the look, stop for Tuesday (two sign-ins) or go on (one sign-in)? Default: stop.
- **Q-3:** undo only by Step 6's rule. Default yes.
- **Q-4:** the server is `au.pool.ntp.org` or the form's own list. A server that is already public gets no save. Two server fields are a refusal. Default yes.
- **Q-5:** the DST box stays as found, and the run refuses if it is unchecked. Default yes.
- For S3: lane B's seat X320 is an OXPd2 pane (code only, never the printer). If it runs at the same time, S3 must name it, or REFUSE AT ONCE fires.

## Tool (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s464/d2738C/seat-tools/`)
| File | sha256 | Selftest |
|---|---|---|
| `clock_x321.py` | `edfa9eb1abbff22f0cdf72c22cace7d092f5cec0b9308f6bbc4682229d463d60` | `SELFTEST: 35 of 35 PASS` (`<d>/selftest.out`, TMPDIR `<d>/tmp`, rc 0, run once) |
| `datetime-x318-fixture.html` | `a7400a107238b599dba374258eac197b789644c70f0cfc91dce8039f7e842a59` | X318's kept page (sha256 `dac8e9d6...`) with its 2 script tokens blanked |
`m577_x315.py` 01931048... and `envsecret.py` 53174619... were re-hashed in X318's lane; both equal. `<info>` is fa2a3d34... (MEASURED).

## What was never run
- `clock_x321.py run` and `undo` against the printer; `m577_x315.py`; `sntp`. Nothing was sent to the printer, the server, Azure, Jira, the board or mail.
- The selftest runs on the real date page, but the zone and time-server pages it uses are imagined (`TimeZone/Save`, `NTSSettings/Save`, one server field). The real pages' forms, paths, click answers and save answers are all UNMEASURED. That is why the look stops first.
- No mutant runs. Ten selftest temp folders were left under `<d>/tmp`.
