STARTABLE: YES

# B2509B drafter report: lane OA2 Server, seat X209 (OXPd_2)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2509B_SEAT-X209_oxpd2-oa2-server.md` (265 lines, sha256 `5b3a0f4d...74bf1`). Sidecar `.measured` 171 claims, 171 measured; `stamp_check.py <kit>` rc 0 (output in `<d>/stampcheck.out`). Stamp slots: 9 lines of four underscores (S1 to S8 and READ-WHOLE), as the kit says. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2509B/`. Clocks by `date`: first 05:21:34 AEDT, last before writing the kit 05:29:12, before this report 05:34:42.

## BLUF
- One Server round (round 1 of 2), ONE G1 gate, Opus (`OXPd_2/CLAUDE.md:7`: "every agent on this project runs on the newest Opus"). Base: main `8221dd32` (PR 141 still open, not on these paths).
- In this round: 199 (the host refuses to build if the forwarded-headers key is set), 84 part (2) (Kestrel's BadRequests log category set to None), the host half of OXPD2-75 (`no-store` on every `/panel` answer, set in the path guard), 293 (5 wire rows R10, the entry-identity check R11, the README guard row), 266 points (3) to (5), 272 (`CertificateWatch.Off` switched to PostConfigure, plus 3 CW01 rows), and the second half of 224 (an S23 row for a prefix rule, plus the README sentence).
- Size: 10 paths (2 added, 8 modified; 3 product, 7 test). 36 new cases; the Server executable goes from 363 to 399 (PREDICTED). 10 mutants over 2 suites.
- Out of this round, each named: 262 (needs a scan stub device; round 2, Q-B1); 266 point (1) (Q-B2); the OneDrive README half of 293, which is a Panel path. **That last one needs no STOP: lane X204's kit already owns it as its D2** (kit B2505A line 23, MEASURED).

## Facts re-measured at source (instrument; control)
- main = `8221dd3265ab1e1dc7e5c85d62b3b07a00b9687c` (`gh api -X GET git/ref/heads/main` at 05:21:58). Its 7 check-runs are all completed success. The only open PR is 141 (head `3c052718`).
- 199 is OPEN. `AgentRoute.cs:27` still reads `if (!context.Request.IsHttps)`. `Forwarded` appears on 0 lines in Server src or tests (control: the 8 IsHttps lines across 6 files print). The key `ForwardedHeaders_Enabled` appears once as a UTF-16 string in the drive-local `Microsoft.AspNetCore.dll` 10.0.15 (control `zzqxnonexist` 0).
- 84 (2) is OPEN: `README.md:459-463` says "The host sets no level for that category". Parts (1) and (3) are ALREADY-ON-MAIN (`README.md:75`).
- 224's first half is ALREADY-ON-MAIN (`README.md:401` "The two alerts are closed as won't fix"). The second half, the prefix shape, is OPEN (`README.md:413`).
- 266 points (3) to (5) are OPEN: N18 has 3 rows and no log assert, N21's probe reads the panel table only, and no 128 or 129 cell exists. Id rule: 32 to 128 characters (`Oxpd1AuthenticationAgent.cs:55`, `:58`).
- 272 is OPEN: `CertificateWatch.cs:19` uses `Configure<IConfiguration>` (count 1).
- 293 is OPEN: `README.md:36` "or an empty segment". `Skip(skip)` appears once (`PanelRoutes.cs:206`). The v2 row has one `class="rn"` (4 of 4 row kinds, `BrowsePage.cs`).
- OXPD2-75 host half is OPEN. Early answers without no-store are at `PanelRoutes.cs:68`, `:74`, `:81`, `:89`, `:285`, `:423`, `:572` (sed). The Server source mentions `preview` 0 times (control: Panel 3).
- Cell census of T/: `[Fact` 83, `[Theory` 57, `[InlineData(` 261, `[MemberData` 1 (W11, 19 rows), so 363 cases. Labels F, NS, R10, R11, N24, N25 are unused in the Server tests (control R09 1).
- Toolchain: `.tools/dotnet/dotnet --version` 10.0.404. heavy-slots reads `2\n`. Load 4.97 at 05:25. `.tools` holds 0 names matching x209/b2509 (control x20: 3). `matching-refs/heads/b2509`: 0 refs.
- Tools: five programs copied `cp -n` into `<d>/seat-tools/`; their sha256 equal kit X202's and X201's lists.

## D-decisions (Tuesday's defaults)
- D1: `ForwardedHeaders_Enabled`, any non-empty value, throws InvalidOptions by key before `:83`.
- D2: `AddFilter("Microsoft.AspNetCore.Server.Kestrel.BadRequests", None)` after `:56`.
- D3: the guard gets `Applies()` plus an OnStarting `no-store` for `/panel` requests.
- D4: five README places.
- D5: N18 gets 3 rows plus the log assert; `Watch` gets an async overload; S23 gets a `providerprefix` row; CW01 gets 3 `-extra` rows and its control moves to PostConfigure.
- D6: `Off` uses PostConfigure.

## Q for Tuesday (each has a default)
- Q-B1: 262 goes to round 2 (default).
- Q-B2: 266 point (1) waits for a device run (default).
- Q-B3: refuse the key, rather than change the 8 checks (default).
- Q-B4: any non-empty value refuses, `false` included (default).
- Q-B5: `no-store` lives in the guard (default). Note: after this, the guard's own `no-store` no longer tells its 404 from the framework's. R08's dot rows still prove the guard.
- Q-B6: the final `/` is worded in the README, not refused (default).
- Q-B7: PostConfigure plus 3 census rows (default).
- Q5: Opus, G1, round 1 of 2.
- Q6: names, and READY at Step 0 + 300 minutes.
- **Q-T (for the stamp):** if PR 141 lands first, S2 re-pins BASE and the totals add its 9 cases. The kit already says so.

## Chain inputs (every input exists at BASE or comes from an earlier step)
| Step | Inputs | Source |
|---|---|---|
| 0 | kit, S1-S8 | stamp |
| 1 | `<src>` + heavy.py; origin; S2 | `<d>/seat-tools`; S8; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | DECISIONS; `Thirty` lines | kit; clone |
| 4 | built BASE; files of Step 3; 4 BASE blobs (`git show`); empty keep-compile | Steps 1, 3 |
| 5 | compiled tree; json; empty keep | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; words.py; message file | Steps 6, 1 |
| 8 | commit; origin/main; hosted3.py; S2 | Steps 7, 1; stamp |

## UNMEASURED / NEVER RUN
- Nothing was compiled or run: every C# file, mutant NEW text and test total is PREDICTED. `mEnderLogsId` may hit an analyzer; if it does, compile-first turns that into a STOP question.
- Several framework points are GENERAL KNOWLEDGE, not measured here:
  - that the framework reads the key through configuration;
  - that OnStarting runs for the framework's 404 and 405;
  - that a later Kestrel loader replaces an earlier one and the unused one takes no watch;
  - provider-scoped prefix rule selection;
  - Kestrel's answers to the 5 R10 forms.
- The kit's single red-proof run checks each of these. A different outcome is a STOP question there, not a fix by the seat.
- Step 7 checks (1) to (8) are NEVER RUN on a staged tree (marked so in the kit).
- CI line numbers are RELAYED from kit X202; the seat re-prints them.
- BASE hosted totals (4306 / 1019) are RELAYED from kit X202 and gate B2503.

## Outside the fences
- Writes: only this report, the kit, its `.measured`, and scratch under `<d>`: base.tgz and base/, items.txt, prs.tsv, seat-tools/, prog/fill.py, stampcheck.out, and an empty dnhome/ made by the `dotnet --version` call.
- GitHub: GETs only, under OXPd's GH_CONFIG_DIR.
- No Jira call; the OXPD2-75 text was read from the sweep's own dump.
- `BACKLOG.md` was read (project root). Nothing under `Source_Documents`, key folders or `.env` was read. The tarball held 0 key or certificate paths.
- No `decision_queue.sh`, no `_ledger.md`, no WEDNESDAY or FRIDAY tree.
- No test was run and no lock taken.
- Port block: none. The rigs use 127.0.0.1 port 0.
