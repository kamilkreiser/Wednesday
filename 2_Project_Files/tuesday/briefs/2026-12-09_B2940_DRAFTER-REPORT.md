STARTABLE: YES (with D1, which changes one of Tuesday's ruled sentences: read it before stamping)

# B2940 drafter report: kit B2940A, seat X410, fix round 1 of X409's writes to OXPd design document 02

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2940A_SEAT-X410_oxpd1-docs-accessories-fix1.md` (13586 B, 7 Stamp slots empty, last line `READ-WHOLE-BY-TUESDAY: ____`). Sidecar `.measured`: 19 claims, all measured; `stamp_check.py <kit>` rc=0.
- The kit freezes ONE 14-line block that is appended after 02's line 1527: section `12.6` (the `AG/Accessories/` slices on main, unwired; their fate under C-375 is for a records pass, item 451), then one change-log entry with a `**Superseded <WRITE-DATE> (C-375):**` passage. That passage scopes "not built" / "no card handler exists" (02:502, :881, :1466, :1474) to the Action route. No line is changed and none moves. 03 is not touched: it holds no "no card handler" sentence (0; control `not built` 22).
- **D1: the census found a second false absence, in the gate's verdict and in the commission's ruling text.** "No device-side `HidOpen`/`HidStartReading` client" is FALSE at 3ab03792: `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Context.cs` holds `Oxpd1ContextCaller` (`:269`, PR 69, e078e6f6), which builds `HidOpen` (`:147`) and `HidStartReading` (`:152`) and sends them when `Execute` is true (`:133` "False (the default): a dry run. True: the request is sent."). The gate grepped 4 files of that folder (Client, Writer, Session, README) and not this one. What is truly absent: any caller in the host (0 of 46 Server `.cs` name `Oxpd1ContextCaller`; control `Oxpd1Client` 15), the host's wiring of the accessories endpoint, and `RegisterOwnedAccessory` (0 in Adapters.Oxpd1, the 17 AG `.cs` files, the 46 Server files, and tree paths). The frozen block says this. It does not say "no client".

## Measured (GET at main `3ab03792a5910d6c2497f4a7fd18379ebf4e8b90`, read 20:11:26 AEDT; reads 20:11-20:17)
- Tree: 1186 blobs, truncated False. Case-insensitive path-substring census: `card` 48, `handler` 4, `accessories` 23, `hid` 0. The planted control (one path `src/X/HidOpenClient.cs` added to a copy) reads 1. Controls: `AG/Action/` 7, `AG/Accessories/` 5, tests under `.../Accessories/` 4.
- AG/Accessories sha256 (GET): README.md 0dab992c...c762 (89 lines), Endpoint c69681f0...a481 (433 lines), CardDecoder eb65de8d...4da0, CardReportHandler cbe2be24...2d67, Events 5076cc15...324c. Cites, by grep -n/awk at BASE: README `:3`, `:9-10`, `:11-13`, `:19`; Endpoint `:90`; Decoder `:17`; Handler `:13-18` (`:14` "each HidReportEvent is decoded", `:18` the class); Events `:75`, `:171`; Oxpd1Context.cs (92645ca8...7c3e, 438 lines) `:133`, `:147`, `:152`, `:269`; `AG/Action/README.md` 9687e3b4...f64d (= X409's WHY) `:9-10`. A program checked 15 needles: all PASS, and its negative control fired.
- Commits by path (newest first): `AG/Accessories`: eb63df22 #174, 9f9d0bbc #123, c1c65984 #113, b893a4cc #80. `Oxpd1Context.cs`: eb3a3efc, 1707f14f, e078e6f6 #69.
- Content census: the 46 Server `.cs` files (each one GET): accessories-module names 0. The single line that matches `Accessor|CardReport|CardSink` is a comment at `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:14`. Control `Agents.Action` 1. Adapters.Oxpd1, 13 non-lock files: HID-call lines 12, all in Oxpd1Context.cs (control `GetOwnedAccessoryRecords` 6).
- Live 02/03 sha256 equal X409's STATUS "after" (6 of 6). 02 has 1527 lines and ends in LF. `no card handler` is on lines 502, 881, 1466 and 1474. `.pre-1209b` files: 0. `pre-1209`: 6 (X409's). Names with B2940/X410 in Briefs: 0. Control B2936: 3. Lane `b2940a-x410`: absent.
- Prototype of the block (scratch `/private/tmp/claude-501/s/247370683788/scratchpad/b2940/proto/block.txt`): 14 lines, 2961 B, non-ASCII 0, id pattern 0, and byte-equal to the kit's block by program. It was NOT rendered and NOT run through a checker, which the seat writes. The kit says so.

## Checklist items run
- `stamp_check.py --init`, then I filled all 19 lines from real runs. Final run: rc 0.
- Every `file:line` above was printed by grep -n or awk on GET copies. Each zero has a control that fired, and the `hid` zero has a planted control.
- Chain inputs: Step 1 needs `<X>` tools, which exist (S6 shas measured: docx02.py 3dca2b4e...9cdf, style_r379.html 22aac034...c8e8, render_x409.py ea17eea3...b7db). Step 3 needs `before/`, made by Step 1. Step 4 needs the `facts/` files, which Step 2 fetches by GET. Step 5 needs `work/`, from Step 3. Step 6 needs `render/`, from Step 5.
- Name scan of the kit: `kam` appears only in the standing `NEEDS KAM:` marker. The added text contains no names.
- Model: no routing-table row names documents seats directly. X409's S5 was opus (`claude-opus-5-5` in models_latest.json). If Tuesday launches, the line `BRIEF_SEAT_LEVEL=opus` goes inside the quotes per DRAFTER_RULES.

## Decisions (mine)
- D1 above: the block describes the client's HID calls as present and unwired. It does not repeat the gate's "no client" line.
- D2: no line is changed. 12.2 is the list of what is NOT on main, so the slices go in a new section `12.6` appended at the end, not into 12.2. The pointer from 12.2 is Q1.
- D3: a second same-day pass uses `.pre-1209b`, following the `pre-1124b` and `pre-1206b` precedent in `<D>`.
- D4: 03 is left out (Q3), so the seat renders only 02. `render_x409.py` is copied with 03 removed.
- D5: the kit is 13.6 KB, above the 6-10 KB lesson. About 3 KB of that is the frozen block, which the seat must copy byte for byte.

## Questions for Tuesday (each has a default)
- Q-A (D1): accept the corrected sentence about the HID client, which differs from the commission's wording. Default: yes. The commission's own census rule produced it.
- Q1 (in the kit): add a pointer passage on 02:1492 (12.2's lead line), which changes one line. Default (a): no.
- Q2 (in the kit): main moves before the write. Default (a): describe S2's BASE and add FOR RECORDS.
- Q3 (in the kit): re-render 03. Default (a): no, 03 is unchanged.
- Q-B: should the verdict's "no client" line also go to FOR RECORDS? Default: yes. The kit's FOR RECORDS item already names `Oxpd1ContextCaller`'s HID calls.

## UNMEASURED
- How the block renders in Word and PDF (nobody has rendered it yet). Whether docx02.py's 4th argument text appears anywhere visible.
- The contents of the test files under `tests/.../Accessories/` (only their presence was checked).
- Whether any project outside `src/` calls `Oxpd1ContextCaller`'s HID calls. Only Server, Adapters.Oxpd1 and AG were read for content.

## Outside the fences
None. GitHub was used with GET only, under the OXPd_2 `GH_CONFIG_DIR`. I made no git verb, no `cd` and no message. Nothing under `4_Credentials`/`3_Access_Keys` was opened. Scratch files are in `/private/tmp/claude-501/s/247370683788/scratchpad/b2940/`. The only files written in the repo tree are this report, the kit and its `.measured` sidecar.

B2940: DONE
