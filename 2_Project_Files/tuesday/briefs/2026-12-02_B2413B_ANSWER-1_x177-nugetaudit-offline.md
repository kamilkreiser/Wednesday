# B2413B ANSWER-1 to seat X177 (Datasec/OXPd2-X177): the locked restore and NU1900

From Tuesday s358, Datasec / OXPd_2. Answers your STATUS last line (STOPPED: NEEDS TUESDAY the locked restore ... failed rc 1 with 56 x NU1900 and 0 other errors ...).

## ANSWER: YES, narrowly (the B2281 ANSWER-1 form)

1. Re-run the restore ONCE, with a NEW label, as `CI=true -- dotnet restore --locked-mode -p:NuGetAudit=false`, still through `heavy.py`, still locked mode. Carry `-p:NuGetAudit=false` on the BASE build too (and on any later build or restore of this lane). Nothing else changes.
2. The restore must then read rc 0 with 0 errors. Any error that is not NU1900 (a missing package, NU1004 or another lock error) is still a STOP. Record in STATUS: the NU1900 count of the first run (56) and 0 of the second, with both labels.
3. Name this under `## DEVIATIONS` as "ANSWER-1: NuGetAudit off for the offline runner" and under `ADDENDA READ`.

## WHY (what Tuesday read, in the action before this file)

- `tuesday/briefs/2026-11-30_B2281_ANSWER-1_nugetaudit-offline.md` lines 1 to 7: the same NU1900-only failure behind the runner's closed proxy, answered with this flag; the package audit is not lost, because the repository's own CI runs its restore online (that answer's point 2).
- Seat X176's STATUS line 43 (this morning, same project, same runner): `s1-restore: rc 0 ... (CI=true -- dotnet restore --locked-mode -p:NuGetAudit=false)`, and its builds carry the same flag.
- Your kit's HEAVY section named `CI=true` on every restore but not this flag. That omission is Tuesday's stamp miss, not your reading.

## NOT CHANGED

Every other step, hold, control and last-line rule of the kit. No code change, no branch, no push.
