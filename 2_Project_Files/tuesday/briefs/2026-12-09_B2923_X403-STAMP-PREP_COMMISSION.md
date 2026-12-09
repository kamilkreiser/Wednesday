# B2923: STAMP prep for kit X403 (B2919A, L12 Security core), Datasec / OXPd_2 only

Commissioned by Tuesday s515, 2026-12-09. Read-only. Follow the "Common" section of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2915-B2920_OXPD-STAMP-PREPS-AND-L12-L13-DRAFTERS_COMMISSION.md` (read it whole; same rules, same rulings list, same do-nots).

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2919A_SEAT-X403_oxpd1-security-core.md` (read WHOLE). Report: `..._B2919_DRAFTER-REPORT.md`. Sister kit L13 (X404): `..._B2920A_SEAT-X404_oxpd1-action-route.md` and its stamp prep `..._B2921_X404-STAMP-PREP.md` (read whole). Shape to copy: `..._B2921_X404-STAMP-PREP.md`.

Do the stamp checklist's 16 items (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`) against main by GET (898bfb32 at 16:54, or whatever main is then; name it). Also:
1. **B2921 F6 applies here too:** "rules = files, S2 count + files added" — find the same error in X403's kit and give the corrected Stamp line.
2. **Signing seam:** the drafter report says X403's signing-seam shape differs from X404's. B2921 F1/F2 proposed X404's (signature check ordering vs body read; device binding seam `IsDeviceClient(deviceKey, clientId)` false when Off). Say which shape the two kits must share and the exact Stamp line for X403 so both match. Fix one, at one stamp; name which.
3. **HMAC answer** `sWQ33oEk...` in the kit comes from a Python port never run against HP's code: confirm the kit makes the seat reproduce it from HP's own code/spec or STOP; if the kit does not say so, draft that Stamp line.
4. **Partition by program** against live lanes: X399 (kit B2901A), X401 (kit B2909A, contracts/oxpd1/ + Oxpd1 tests + 2 READMEs), X402 (kit B2917 prep), X404 (kit B2920A), R443 and R444 (records files). Overlap count + planted control. Any shared file (ServerHost.cs, csproj, test project files) named.
5. Rulings that bind: card action-security-proof-not-switch-1209 = a ("Prove both, switch the sign-in after Fri 18": nothing wires the Security check into an existing route before the floor); christmas-plan-19-1209 = b (build 1.9 Action and Security before Christmas). Check the kit against both.
6. Size: kit bytes vs the ~12-14 KB ceiling; list cuts that change no behaviour.

Output `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2923_X403-STAMP-PREP.md`, last line `B2923 DONE: <n> findings, <m> STOP-class`. Reply under 60 words.
