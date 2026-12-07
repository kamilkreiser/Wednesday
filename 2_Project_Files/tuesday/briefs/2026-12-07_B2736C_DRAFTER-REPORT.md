STARTABLE: YES - after the stamp (S1 to S7, Q-1 answered in words); no other seat needed first. Kit 12266 bytes; stamp_check 20 of 20 claims measured.

# B2736 lane C drafter report: seat X318, fix the M577's clock

**In short.** The kit and one new tool (`clock_x318.py`) are ready to stamp. The seat signs in once, reads the Date/Time page, records the old values, then saves the form once with the zone set to Sydney, the NTP box on, a public time server, and the manual time set to this Mac's Sydney wall time. It then reads the page back up to three times, computes the absolute skew against this Mac, and signs out. The undo writes back the recorded values, but only when the admin page breaks or the clock gets worse.

## Decisions the drafter made
- **The form is UNMEASURED, so the tool plans and refuses before it writes.** X317 kept the page's text, not its form: field names, option values and the save address are not known. The tool parses the live form. It refuses with no write if any field is missing or ambiguous (zone, DST box, NTP box, Apply button, day/month/year/hour/minute), if the Sydney zone value is not found exactly once, or if the save would change a field outside the plan. Before any write it keeps the page (hidden values and the serial blanked) and `clock-before-x318.json`, so a refusal still leaves the form for a redraft.
- **The zone list may be in a script.** X317's text shows only ONE zone text on the page. The tool searches the options first, then option tags and `{id/value: ...Sydney...}` objects anywhere in the page (scripts included), then at most 3 same-host pages named in it with "zone" in the path (GET only).
- **Manual time in the same save (Q-1, STOP-class).** The form sends the date/time fields anyway; sent unchanged, they carry the stale page time. They are the only way to fix the absolute clock if the printer cannot reach NTP. They are set to this Mac's Sydney time +30 s, rounded down to the minute, and only when the form has them enabled.
- **NTP server.** The form's own list if there is one (PREFER order), else `au.pool.ntp.org`. X317's text shows no address field, so the address probably lives on a second form. The default is ONE save and the address not set (recorded); `--second-form` (Q-2) allows a second save of that one field.
- **The skew is read at minute resolution** (the page has no seconds field as far as X317's text shows). PASS needs both ends of the range [s, s+60) within 120 s. The before-skew uses the zone text's fixed GMT offset; the after-skew uses Australia/Sydney with DST.
- **Step 3 checks the yardstick**: `sntp time.apple.com` on this Mac (a public NTP query, not to the printer). An offset over 5 s is a STOP.
- **Datasec button read before and after** (`m577_x315.py button`), as a check that the save touched nothing else that matters.
- The DST box is left as found, and the tool refuses if it is unchecked (Q-4).

## Questions (4; one STOP-class)
- **Q-1 (STOP-class):** set the manual date/time in the same save. Default yes.
- **Q-2:** NTP server: `au.pool.ntp.org` or the form's list. If the address is on a second form, the default is not to set it (one save). The alternative is `--second-form`.
- **Q-3:** undo only on a broken page, a worse clock or a stray zone. Default yes.
- **Q-4:** the DST box stays as found. Default yes.

## Tool (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s464/d2736C/seat-tools/`)
| Tool | sha256 | Selftest |
|---|---|---|
| `clock_x318.py` | `59c4e5ed8c60aeb7eeb59eef18bf6db9bc5837d77bc47edf4fd86fac692ee31c` | `SELFTEST: 27 of 27 PASS` (`<d>/selftest.out`, TMPDIR `<d>/tmp`, rc 0) |
The two files the seat copies from X317's lane were re-hashed by the drafter: `m577_x315.py` 01931048..., `envsecret.py` 53174619... (equal to X317's kit). `<info>` sha256 fa2a3d34... (MEASURED).

## What was never run
- `clock_x318.py fix` and `undo` against the printer; `m577_x315.py`; `sntp`. No call to the printer, the server, Azure, Jira, the board or mail.
- The selftest uses an imagined HP form. The real form's names, the zone source and the reply to the save (a redirect, an async job or a 200 page) are UNMEASURED. The tool handles all three, and a mismatch ends in REFUSED with no write.
- Selftest history: the first run was 26 of 27 (a JS zone id with spaces was not parsed). The parser was fixed and the recorded run is 27 of 27. That first run's temp folder was moved to `<d>/_quarantine/tmp-dev-run1`.
- No mutant runs.
