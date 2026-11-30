STARTABLE: NO (not yet: kit X152 launches only after X151 has LANDED on main; otherwise ready for the stamp once Q1 is answered "a")

# B2356 drafter report (read-only planner and kit drafter, Opus, for Tuesday s351)

Commission: `tuesday/briefs/2026-11-30_B2356_OXPD-NEXT-LANES-REFRESH-AND-N7-KIT_COMMISSION.md` (read whole). `DRAFTER_RULES.md` read whole. The template kit was B2259 (N1, the newest stamped OXPd build kit with a `.pre-stamp` beside it), read whole (283 lines, two pages). Clocks by `date`: first `20:23:36 AEDT`; plan writing began `20:30:25`; kit writing began `20:32:30`; sidecar finished `20:37:27`. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2356/`.

## BLUF

1. **PLAN written:** `2026-11-30_B2356_OXPD-NEXT-LANES.md`. Its findings:
   - Main is `ee89ecfd`.
   - **PRs 88 and 89 are ALREADY CLOSED (unmerged)**, not open as the commission's state line said. Their heads are ancestors of 90's head (88 ⊂ 89 ⊂ 90, with controls). Nothing needs closing; only the two stale branch refs remain.
   - One lane can start NOW on the WC chain: **W1, the writer's record round** (IPQFS on the button, the agent's network credential, sign-out notification on).
   - Three panel app-page lanes can also start now.
   - The disjointness program printed `overlaps total: 0`, and its 3 controls fired.
   - The longest chain to WC-0 on the M577 gives **Tue 8 Dec (PREDICTED)**, against B2154's Fri 18 Dec and B2156's Mon 14 Dec.
2. **N7 was SPLIT.** N7a (mount, session, browse, scan receiver with the OneDrive upload, sign-out) is drafted as kit `2026-11-30_B2356_SEAT-X152_oxpd2-n7-host-app-routes.md`. Its sidecar `.measured` has 131 claims, and `stamp_check.py` rc 0. N7b (print, the device table, the real scan start) is not drafted, because it needs a per-device record and no registry is wired.
3. **N7a and X151 OVERLAP** (29 shared paths at BASE). They are ordered: X151 lands first. Kit X152's REFUSE AT ONCE requires X151's squash to be in Stamp S2's BASE.
4. **Two findings the kit is built on (MEASURED):**
   - (a) The landed sign-in asks only `User.Read` (`LibraryWiring.cs:147`), so no OneDrive call of the panel could succeed. N7a adds `Files.ReadWrite`, and the registration must consent it.
   - (b) The landed writer writes NO IPQFS (`initialPostQueryFormatString` on 0 lines of `Oxpd1Writer.cs`; control `RegisterTopLevelButton` 14). So no device can hand the host the session today. That is W1's work.

## Facts re-measured (instruments)

- `gh api -X GET repos/datasecau/OXPd_2/commits/main` → `ee89ecfd3f93c1fcfafb577021ecc38691582871` (20:23:40).
- `pulls?state=all` → 96 rows: 93 merged, open = 96 only, 88 and 89 closed with `merged=false` (`pulls.tsv`, `pr_88_89_90_96.txt`).
- Compares, `compares_88_89_90.txt`:
  - 88→89 `ahead 1 behind 0`; 89→90 `ahead 1 behind 0`;
  - control 90→89 `behind 1`;
  - squash `b9f496d9` tree = 90's head tree `ed61a374...`, on main;
  - control 89's test merge diverged.
- Tree of `ee89ecfd`: 903 blobs, `truncated=false`. The scratch clone `ls-tree` count is 903.
- `hosted3.py` (kit B2296's copy, sha256 `969fe376...`) at `ee89ecfd`: `--total 3530 --rules 903 --skipped-linux 4 --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 32 --guard-windows 33` printed PASS rc 0. Control `--total 3531` printed FAIL 4 rc 1.
- `disjoint.py` (20:29:47) printed `overlaps total: 0`. Controls: N7a vs X151 29, `.github/*` vs PR 96 1, Panel vs PSP 1.
- Cell census: Server.Tests 9 files, Fact 46, Theory 18, InlineData 68, column-1 0 (control fired).
- Landed cells that pin old answers: H12 (the exact ProjectReference list, `HostCellTests.cs:258`, 9 names) must gain `Datasec.Suite.Panel`. A03 pins only `/oxpd1` routes, and the kit adds none. W07 is unchanged. No cell names `User.Read` (0 in 3 test files; control `LibraryWiring.cs` 2).
- HP library copy:
  - the 1.8.4.1 XML (sha256 `1fabe18b...`, the same as kit B2259's): line 33209 `$AUTHUSER_OPAQUEAUTHNTOKEN$` and line 33073 `$DEVICE_SERIAL_NUM$`, both in the IPQFS macro table;
  - the browser spec (sha256 `f3543d2e...`): lines 332 to 342 (cookies per user session, deleted at logout), 576 (`UIContextId`), 792 (the button's request header).
- Merge pace by AEDT day: 10 / 16 / 8 on 28 / 29 / 30 Nov.
- Machine: `heavy-slots` holds `2\n` (`od -c`). No `wave1-heavy.lock.d*` folder. `<lane>` `.tools/b2356-x152` absent.

## D-decisions (the drafter's defaults, Tuesday's at the stamp)

- D0: split N7 into N7a and N7b.
- D1: the session entry, `POST /panel/entry`, from the IPQFS.
- D2: 64 panel sessions, 330 s idle.
- D3: a form key on every POST.
- D4: handles instead of item ids, 1024 per session.
- D7: the scan start goes through the port `IPanelScanStarter`, bound to a refusing `NotWiredPanelScanStarter`.
- D8: the receiver `POST /jobs/scan/{scan}/{secret}`, which uploads while the device waits, then always closes and wipes the job.
- D9: print answers `503` `TryLater` until N7b.
- D12: add `Files.ReadWrite`.

## Q-questions for Tuesday (defaults in the kit)

- **Q1 (STOP-CLASS)** the IPQFS and cookie session: a.
- Q2 the split: yes.
- Q3 the device key = the serial (couples with W1): yes.
- Q4 the cookie attributes.
- Q5 the 100 MiB in-memory upload bound.
- Q6 upload while the device waits.
- Q7 `Files.ReadWrite`.
- Q8 the stale Panel and Jobs README sentences: left out of this lane.
- Q9 the names.

**For the plan:**
- commission W1 now (G1, `src/Datasec.Suite.Adapters.Oxpd1/**` and its tests);
- choose N7b's device-table home (Q-N7b-1);
- the three card texts in plan §6 are NOT posted.

## Chain inputs (kit X152)

Every step's inputs exist at BASE or come from an earlier step (the kit's CHAIN INPUTS table). The one outside input is X151's landing, which is named as a REFUSE.

## UNMEASURED

- Device behaviour: the IPQFS POST, cookie keeping, `OXPd.UIContextId` on a form POST, and how the M577 posts a scan and how long it waits.
- Whether `Files.ReadWrite` is enough.
- X151's real paths (its kit is not yet written; RELAYED from commission B2355).
- Every date in plan §5 (PREDICTED).
- The H12 list after X151, if X151 changes the Server project file.

## Outside the fences, disclosed

- **I edited no project file. I wrote only the four files named: PLAN, kit, `.measured` and this report.** Scratch files are in `d2356/`.
- The scratch clone used `git clone` over HTTPS with `-c 'credential.helper=!gh auth git-credential'` under the project's `GH_CONFIG_DIR`. This is a fetch into scratch, which the commission allows. No token was printed, and nothing under `4_Credentials` was read.
- I copied five tools by `cp -n` from `fleet/state/s345/d2296/seat-tools/` into `d2356/seat-tools/` (sha256 printed, equal to kit B2259's). `heavy.py` is left for Tuesday (S8).
- No dotnet, no build, no test, no lock, no listener. HP's library copy on `/Volumes/DEV-Working` was read with `sed`, `grep` and `shasum`. No certificates or keys folder was listed.
- PRs 88 and 89: no action taken (recommendation only).
- The first `gh repo clone` attempt failed (`exit status 128`, no directory made). I retried with the HTTPS credential-helper form.
