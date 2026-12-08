# VERDICT B2874 (G2 round 2) X387, head 19030004ddbb5d7d2a296ad15e8f4e1337da83b0

STATUS last line: `READY B2867B-X387: 19030004ddbb5d7d2a296ad15e8f4e1337da83b0` (matches). Clone HEAD equals it.

## FOUND
- None at Blocker, Major or Minor.
- Info: the clause "the current slot's key still proves the device" is true only when the rotation has a current slot (record 32 bytes, else configured hash). The line scopes it with "where the record holds the current slot then the new hash", so it is not overstated. A rotation with no current slot is a plan that K4 allows ("else none"); the clause says nothing about it and nothing false follows.

## TESTED
1. Clauses (PK = Oxpd1PanelKeyEnrolment.cs, EV = Oxpd1EnrolPanelKeyVerb.cs):
   - PK:~273-296 `No` arm: Delete throw (record null) and Put-back throw both return UnknownEnd(NotWritten, current): outcome StoppedUnknown, button NotWritten, record as put (Set, or TwoSlots when current != null). TRUE.
   - PK:~249 put = current is null ? hash : current+hash, before the register; PK:254 zeroes keyBytes; the key never leaves the try. So the new hash matches no held key: TRUE on both NotWritten ends, one slot and TwoSlots.
   - PanelSignIn.cs:~305-309 loops over every 32-byte slot and ORs FixedTimeEquals: on TwoSlots the current slot's key proves the device. New clause TRUE. The line does not imply nothing proves it.
   - `Yes` then record Put throw: UnknownEnd(Written, current) and register throw / Unknown: UnknownEnd(MayBeWritten): both-keys sentence stays for those. TRUE (Yes-then-throw: device holds the new key, record holds the hash put before, so the new key proves; the old does only on a rotation; "may hold either key, both prove" is the pre-existing wording, unchanged, and not made worse).
   - EV:174-176 owed texts: NotWritten text "the device refused the new key and the key was not kept ... hash, which no key can match, until the record is put right": the README wording agrees.
2. Diff main...head: one file, README.md, +1 -1, line 118 only; 170 lines; non-ASCII 0; CR 0; 2cffc5af..19030004 touches the same one file, one line. K5 (117) and K7 (119) untouched. No new operator word beyond the verb's text and code names (StoppedUnknown, NotWritten, TwoSlots-free wording uses "slot", from K4/K5).
3. Readers of the README: git grep over *.cs/*.py/*.sh/*.yml/*.csproj/*.props finds no test, rule or build reading the Onboarding README (only comments, and repo-rules tests with their own synthetic README.md fixtures).
4. Hosted: push run 48153064236 on this head, success. Jobs: rules success (log: `RULES: clean (1172 files)`), secret-scan success, linux success (`total: 5936`), windows success (`total: 5936`).
5. Secrets, addresses, B-numbers, seat ids/names in the diff and both commit messages: none found (grep for B2xxx, X387, b2867 in the diff: no hits). Commit trailer names the model only.
6. STATUS PRIOR WORK section: claims consistent with what I could re-check (no open PR; branch list is the seat's claim, not re-run by me).

## NOT TESTED
- No build or test run locally (commissioned read only); hosted logs only.
- PRIOR WORK's 7-branch / 7-PR list not re-derived.
- F2 deliberately left for later, not re-raised.

## HOW
Read the commission, kit, STATUS, the whole diff, PK ~225-340, EV 165-180, PanelSignIn.cs 285-325; clone git read-only verbs; gh api GET for runs, jobs, job logs.

GATE B2874-X387: GO
