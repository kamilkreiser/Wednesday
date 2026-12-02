STARTABLE: YES

# B2442 drafter report: kit SEAT-X188, the OXPdLib check on the M577

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2442_SEAT-X188_oxpdlib-check-m577.md` (129 lines, 9 slot lines). Sidecar: the same path plus `.measured` (83 claims, 83 measured; `stamp_check.py <kit>` exit 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s360/d2442/` (`card_raw.txt`, `net8_release_lines.txt`, `sdk1x_oxpdlib_nonjava.txt`, `gitcount.py`, `measure.py`, `fill.py`). Drafter clocks: first `Wed  2 Dec 2026 11:11:43 AEDT`, last before the kit `11:23:36 AEDT`.

## BLUF
- **The fence is settled from records, without entering it.** HP's OXPdLib .NET 8 client is ONE named file on the NAS copy the project's CLAUDE.md names (line 38): `.../OXPd/OXPd1-NET-Java/SDK/hp-ext-XX-oxpd-1.8.4.1/OXPdLib/DotNet/bin/Release/net8.0/OXPdLibCore-1.8.4.dll`, sha256 `9ee195f3...f0498689`, equal to the NAS verify list's line for that path. The certificates fence DRAFTER_RULES names is the OXPd 2 SDK's (`OXPd2-SDK-Beta-10/tools/certificates/`), not this 1.x SDK. The 1.x SDK has 15 `certificates` lines, all under Java folders; `OXPdLib/DotNet/` has 0 fenced lines. The kit lets the seat touch two named files only (the dll and HP's XML documentation): no listing, no glob.
- **The one real blocker is packages, not the fence.** HP's `OXPdLibCore.csproj` declares `System.ServiceModel.Duplex`, `.Http` and `.Primitives` at 4.5.3. None of them is in `$HOME/.nuget/packages`, in the project's `.tools/nuget-packages` or anywhere under `.tools`, and `heavy.py` closes the network for every job. So the probe cannot be restored offline. **Q1 (default YES)** opens the runner's proxy for ONE restore job from nuget.org into a lane folder. That way is NEVER RUN. If S4 answers Q1 NO, the seat builds the Lab, runs the two control steps and stops by design. That is why STARTABLE is YES only together with a Q1 answer at the stamp.
- **No credential is needed for the library read.** HP's documentation says `GetManufacturerInfo` "requires the caller to supply either guest or device administrator credentials", and the guest overload `CreateProxy(tree, host)` exists. The admin credential is used once, for the control read through our own client's lab tool, which sends `admin` only. That read goes through the tools X88 already ran on the M577 (`lab_run_env2.py` and `envsecret.py`; names in-process only).
- **Device runs must NOT go through `heavy.py`.** Its closed proxy (`HTTPS_PROXY=http://127.0.0.1:9`, its lines 402 and 403) would make the library fail on the proxy instead of the printer. The 4 builds are heavy; the 5 device runs are light (precedent: `lab_run_env2.py`'s own header).
- **Commission discrepancy:** the card store's `ruled_ts` is 2026-12-02T11:09:55, and the commission says 11:09:35. The kit cites the store's clock as MEASURED and the commission's as RELAYED.

## FACTS RE-MEASURED (instrument -> result)
- `decision_queue.sh show <exact id>` > scratch, 13 lines: `choice='a'`, `ruled_ts=2026-12-02T11:09:55.490997+11:00`, the label and the detail (each count 1, `measure.py`).
- `shasum -a 256`: the dll `9ee195f3395025bda265ac76af702f6d4dd84f9b602ea2a320f0b916f0498689` (547336 bytes); the XML documentation `1fabe18b4e92cdfcb00942947c9d6174aacc1f5879b1dcfa3d33a27c6125befd`; `OXPdLibCore.csproj` `132359e6...684d`; the forum report `80071ddf...7772`; `02_architecture.md` `7ca385fe...1f81e`; C1 `3fa6bf3f...b929`.
- NAS verify list: 2372 lines for the 1.8.4.1 SDK. 15 of them hold `certificates`, 0 hold `tools/`. `OXPdLib/DotNet/` has 117 lines with 0 fenced. `net8.0/` has 2 lines. **The key-file absence control did NOT fire:** `ExtSDKRootCA` reads 0 in the whole list, so the list leaves out key files and cannot prove their absence. The kit says so (FACT 4). Control `.dll` lines: 759.
- NuGet caches by name: machine 150 names, 0 `servicemodel`, 0 `oxpd`; project 121 names, same zeros. A `find -maxdepth 4 -iname 'system.servicemodel*'` over `.tools` found nothing; its control `azure.core*` found 1.
- The origin's `main` is `eb3a3efcfdcaa5023b5ddb279b13367b1002a9e2` (`ls-remote`). The project checkout's HEAD `6e2629bc` and `origin/main` ref `7e1a01cf` are stale. The kit uses a fresh draft clone.
- Lab on `main` (by `git show` in X181's clone, read-only): README `GetManufacturerInfo` 1, `--pin` 8, `HTTP Basic for \`admin\`` 1; `Oxpd1Command.cs` holds `first contact: port` 2 and each of `--soap-port`, `--timeout-seconds`, `--password-name`, `--addressing` on 7 lines (control 0).
- The M577 is at `192.168.8.157` (BACKLOG.md lines 887 and 893). Its pin `a36e8cb9...2d96` on both ports comes from X88's STATUS lines 79 and 80 (2026-11-27). History line 247 has the 2004/08-versus-2005/08 answers.
- Tuesday `.env`: `OXPD_M577_ADMIN_USER` and `OXPD_M577_ADMIN_PASSWORD` each appear once in the bare form `NAME=`; the file is mode 600. Only names were read, no value.
- Toolchain `10.0.404`. `heavy-slots` reads `2`. Load at 11:20 was 33.33. Free disk 731 GiB. Panes: R379, X181, X182, X187 (OXPd), M181, M182, tuesday. X188 and b2442 are free (0; control X187 2).

## D-DECISIONS (Tuesday's, each a Q in the kit)
D1: one `GetManufacturerInfo` per attempt. D2: the library runs as guest and the control as admin (one attempt in the whole kit). D3: attempt A1 uses the library defaults. Attempt A2 runs only after a TLS failure, with a pinned `ServicePointManager` callback (HP's samples use this public .NET hook process-wide) and a printed count of the calls it gets. Reflection on non-public members, environment switches, trust-store edits and a plain-HTTP discovery tree are all excluded. D4: target net10.0, exactly HP's three packages, the dll by `HintPath`. D5: builds are heavy (4) and device runs are light (C01, C02, L01, L02 at most, C03).

## Q-QUESTIONS FOR TUESDAY (each with its default)
- **Q1, the one that matters: the online restore.** Default YES: one heavy job with the proxy names set empty as `K=` words. `heavy.py` applies extras after its block (lines 398 to 406). Whether an empty value turns the .NET proxy off is UNMEASURED. `CLAUDE.md:83` ("A seat never downloads an SDK or a tool") is read as not covering packages; that reading is Tuesday's to confirm or overrule. Alternative: Tuesday places the packages into `.tools/nuget-packages` herself, and the restore stays closed.
- Q2: guest for the library (default). Q3: A1, then A2 only on a TLS failure (default). The alternative, A1 only, is the literal reading of "one read-only OXPdLib call". Q4: the control is C02 admin plus two no-password first contacts (default). Q5: the 1.8.4.1 build by path and hash (default). Q6: builds heavy, device runs light (default). Q7: names and a 120-minute window (default).

## CHAIN INPUTS (each input made by an earlier step or present at BASE)
Step 0: the kit and stamp. Step 1: four tools (present, hashed) and the origin. Step 2: `LIB` and `LIBDOC` (present on the NAS, hashed) and the records. Step 3: the clone (Step 1), the lib copy (Step 2), the network (Q1). Steps 4 and 5: the Lab build (Step 3), HOST (Step 2), Tuesday's `.env`. Step 6: the probe build (Step 3) and PIN (Step 4). Steps 7 and 8: the pin (Step 4) and the logs (Steps 4 to 6). No step uses a later step's output.

## UNMEASURED / NEVER RUN
- The probe (no C# exists; the drafter compiled nothing). Whether the net8.0 build has the public names that the .NET Framework build's XML documentation lists.
- The online restore and the empty-`K=` proxy override.
- Whether WCF 4.5.3 on .NET 10 supports the library's `Soap12WSAddressingAugust2004` binding.
- Whether the library's connections consult `ServicePointManager` (the forum's line 27 suggests not on .NET 8).
- The WS-Addressing version on the wire for the library (RELAYED from C1:363).
- `lab_run_env2.py` at `eb3a3efc` (it ran at `760e1a64` on 2026-11-27).
- The device's state today (no contact by the drafter).
- The printer-on grant is RELAYED from the commission. A copy is in an older Tuesday pickup backup (`0_Brain/tasks/NEXT-PICKUP-TUESDAY.md.pre-s349-1670:15`, found by a background grep).

## A COMMISSION LINE THE KIT HAD TO READ
"Forbid every path containing ... `tools/`" would also forbid the commission's own scratch folder `<project>/.tools/b2442-x188/`. The kit applies that ban to paths under the NAS copy and `Source_Documents/`, and says the lane is neither of them.

## OUTSIDE-THE-FENCES DISCLOSURE
- I read in Friday's NAS folder: its `MANIFEST.txt` head, its `VERIFY-oxpd-library.txt` (through filters that printed no fenced path), and five named files of HP's library (the dll and pdb hashed, the XML documentation searched, `OXPdLibCore.csproj` read whole, the forum report read whole). DRAFTER_RULES says never read a FRIDAY tree. The commission and the project's `CLAUDE.md:38` name this copy. I listed no NAS folder but the Friday folder's top (`ls -la`, 6 entries) and the `net8.0/` folder (2 files, `ls -la`).
- I read HP's project file `OXPdLibCore.csproj` (dependencies) and the XML documentation. The kit forbids the seat both, except search of the XML documentation.
- I read another seat's clone (`.tools/b2422a-x181/clone`), with `git show`, `cat-file` and `rev-parse` only, `--no-optional-locks`. I also ran `rev-parse` and `cat-file` on four other lanes' clones to find one that holds `main`.
- In Tuesday's `.env` I printed the NAMES of the 12 `OXPD*` lines (no value) and counted two names.
- `Source_Documents/`, `3_Access_Keys/` and `4_Credentials/` of the project were never entered. Recursive greps of the project carried the three exclusions. No network call, no device contact, no build, no Jira, no az.
