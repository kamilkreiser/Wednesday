# VERDICT B2815-X352 (G1 gate, round 1 of 2), 2026-12-08

Head `2b9ffa71b497fa0ed395e257d4788a8970d62ab1` on `b2811/x352-printer-display-name`, base main `09642cbb70b1854c6f9aeaafee9910fe411f7ac9`. Reviewer: read only, claude-opus-5-5.

Pre-check: STATUS last line is `READY B2811-X352: 2b9ffa71b497fa0ed395e257d4788a8970d62ab1` (MEASURED). Branch ref by GET = the head; main by GET = 09642cbb (unmoved); compare by GET: ahead 1, behind 0, 2 files.

Paths below: `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`; line numbers are at the head.

## FOUND

- **F1 Minor**, `ST/PanelDeviceCellTests.cs:50,113` (instrument: reading the code). Row `namecontrol` plants `"\n"` at the END of the value. `char.IsWhiteSpace('\n')` is true, so the refusal comes from the last-character white-space test at `SV/Panel/PanelDevices.cs:237`, not from the `Control` category at :238. No cell isolates `Control`: a mutant that drops `UnicodeCategory.Control` from :238 would pass every cell. The code still enforces the rule (see Q1). Fix in a later lane: put the control character in the middle (for example `Planted + "\u0007" + "x"`).
- **F2 Minor**, `ST/PanelDeviceCellTests.cs:45-56` (instrument: reading the code). These classes, which Q1 names, have no refusing row, so no cell would go red if one were removed from `IsLabel`:
  - `LineSeparator` and `ParagraphSeparator` in the middle of a value (at either end the white-space test refuses them anyway);
  - a lone surrogate (`Surrogate`);
  - `PrivateUse`;
  - `OtherNotAssigned`;
  - a value that is all white space;
  - white space at either end of a `Location`.

  All are enforced by `SV/Panel/PanelDevices.cs:234-240`; only the pins are missing. Rows 3-6 of the five mutants cover only Format and the length bound (N04) and the copy into the record (N18), as designed.
- **F3 Info**, `SV/Panel/PanelDevices.cs:240`. `OtherNotAssigned` follows the .NET runtime's Unicode tables, so a code point that is unassigned today may be accepted on a later runtime. This is harmless (the rule only gets looser as Unicode adds characters, and Format, Control and PrivateUse stay refused). Recorded so nobody reads it as a fixed list.
- **F4 Info**, D2 is confirmed. The STATUS says hosted came from main 09642cbb's own push run. By GET, the linux job 147203439993 of 09642cbb shows `total: 5813` twice, so 5813 + 10 = 5823 holds. D1 and D3-D7 are process-only and do not change the code.

No Blocker. No Major.

## Answers (file:line)

1. **Display text rule: yes, every class is enforced exactly.**
   - Length is `text.Length is >= 1 and <= MaxLabelLength`, counted in UTF-16 code units (`PanelDevices.cs:235`, `MaxLabelLength = 64` at :60).
   - The first and last characters may not be white space (:236-237).
   - The category test (:238-240) refuses Control, Format, LineSeparator, ParagraphSeparator, Surrogate, PrivateUse and OtherNotAssigned, checked per `char`. So a lone surrogate (and a pair too, Q2 (a)) is refused.
   - An all-white-space value has Length >= 1, so it is a candidate, and its first character fails :236. It is refused.
   - Absent gives `entry[...]` null and empty gives `""`. Both skip validation (:177, :183) and are stored as `null` (:192-193), never `""`.
   - Only the pins are missing (F1, F2).
2. **Refused by key, never by value: yes.**
   - The throws at :179 and :185 pass `entry.Path + ":DisplayName"` or `":Location"` only, which is the table's existing form.
   - No value reaches any exception, log or message in the diff. The N04 refusing rows assert `DoesNotContain(Planted, refused.Message)` (`PanelDeviceCellTests.cs` after the switch), and every new N04 row carries `Planted`.
   - `ToString` is unchanged: `=> "PanelDevice"` (`PanelDevices.cs:39`). The good row of N04 and every row of N18 assert it.
3. **Who chooses the value (stamp rule 15): host configuration only.**
   - The new properties are `internal ... { get; init; }` (:33, :36).
   - In `src`, the only code that sets them is `PanelDevices.Read` (:176-193).
   - `Read`'s callers are `ServerHost.cs:139` (singleton at build), `Oxpd1EnrolPanelKeyVerb.cs:69` and `Oxpd1OnboardAgentVerb.cs:226`. All three read configuration; the two verbs are operator CLI verbs.
   - The only `new PanelDevices(` in src is :206. The other `new PanelDevice(` callers are test helpers (`PanelAppRouteCellTests.cs:647`, `PanelDeviceCellTests.cs:473`, `PanelRouteCellTests.cs:417`, `PanelUniversalPrintCellTests.cs:1118`), and none sets DisplayName or Location.
   - No `PanelDevice with {}` exists in src. No route, request or panel input reaches the values.
4. **Can each new cell fail? Yes.**
   - N04 rows `namebidi` (U+202E) and `locationformat` (U+200B) are Cf and not white space, so they reach :238 and fail only via Format. That makes mNoFormat red 2.
   - `namelong` and `locationlong` are 18 + 47 = 65 characters, so mNoLength red 2.
   - `namespace` fails via :236. `namecontrol` fails via :237 (F1).
   - The two `Assert.Null` asserts on the good row go red if empty or absent is not read as null.
   - In N18, `both`, `unicode` and `sixtyfour` go red if the name is dropped or the location is written as the name: 3 + 3, which matches mNameDropped and mLocationAsName. `empty` goes red if `""` is kept: 1, which matches mEmptyKept.
   - The seat's recorded reds match this logic.
   - D7: the test file at the head has 0 lines with bytes outside printable ASCII (`LC_ALL=C grep -c '[^ -~]'` gives 0), and the non-ASCII characters are written as `\u` escapes.
5. **Scope: clean.**
   - The diff touches exactly the 2 owned paths (local `diff --stat` and the compare by GET both show 2 files, 119+/5-).
   - Added lines and the commit message have no secret-shaped literal, B-number, seat id or person name (grep of the added lines and the message: no hit).
   - The README is untouched; its rows are owed to L3, as STATUS FOR RECORDS says.
   - Author and committer are the same configured address.
6. **Hosted proof by GET on the head: PASS.**
   - The check runs `linux`, `windows`, `rules` and `secret-scan` all completed with conclusion success.
   - The linux job 147291045652 log shows `total: 5823` twice, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`.
   - The windows job 147291045390 log shows `total: 5823` twice, `GUARD: clean (49 files)` and `(47 files; edition oxpd1)`.
   - The rules job 147291045692 log shows `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162` and `RULES: clean (1167 files)`.
   - These equal the expected 5823 and 1167.

## TESTED
- The kit (whole), design note section 6, STATUS (whole), and the diff of the head against its base (whole).
- The test file at the head: header, N04 and N18.
- Constructor and `Read` callers across src and tests, by `git grep` at the head.
- Branch ref, main, compare, check runs, three job logs on the head, and the linux job log of base 09642cbb, all by GET.
- The printable-ASCII byte count on the test file at the head.
- A grep of the added lines and the commit message for secret, B-number, seat and name shapes.

## NOT TESTED
- No build, test run or mutant run (forbidden; the logic was checked by reading).
- The `secret-scan` job log was not read (its conclusion, success, was).
- `SuiteHostException`'s message format was not re-read; it is existing code, pinned by the N04 assert.
- CodeQL.
- The seat's lane files (gate, keep, logs) were not opened.

## HOW
- Read tool for the commission, kit and design note; `sed` for the STATUS.
- Read-only `git -C <clone> diff / show / grep / log` at the two shas. No fetch, checkout or commit.
- `gh api -X GET` with the project's `GH_CONFIG_DIR` for refs, compare, check-runs and job logs (`--allow-escape-sequences`).
- One write: this file.

GATE B2815-X352: GO WITH FINDINGS
