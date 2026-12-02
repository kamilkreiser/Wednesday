STARTABLE: YES

Condition: PR 141 must have landed and S2 must name a main that holds it.

# DRAFTER REPORT B2505A: lane L4, seat X204, OneDrive round 2 (revised after Tuesday's Q-A1 ruling)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2505A_SEAT-X204_oxpd2-onedrive-round2.md` (215 lines, revised in place by temp file and `os.replace`). Kept beside it: `.pre-qa1` (the pre-ruling kit), `.measured.pre-qa1` and this report's `.pre-qa1`. New sidecar: `.measured`. `stamp_check.py` printed rc=0 with 125 claims, 125 measured. Unfilled slot lines: 9. The revision's first `date` was 03:39:45 AEDT and its last 03:43:40.

## BLUF (plain)
- **Round 2 has NO product code change for OneDrive.**
  - Under Tuesday's ruling (D0: no control until a route exists), no approved O1/O12 control has a route. FACT 7 measured this: PanelPaths holds browse, scan and print only, and the library has no search or sort.
  - So no renderer, text, place or route changes.
- **The kit is now two things only:**
  - the gate B2503 M-1 fence;
  - the README "not served" correction, which is still true: `README.md:11` and `:14` say "not served", while `PanelRoutes.cs:220/:254/:397` serve the v2 pages since PR 140.
- **Size:** 2 paths (1 A, 1 M): `S/README.md` (2 lines) and `T/OneDriveOriginTests.cs` with OG01 (Theory, 8 rows) and OG02 (Fact). That is 9 new cases and 1 mutant (`mOriginOld`).
- **Predicted numbers**, computed by program from FACT 3 (25 Fact / 7 Theory / 29 InlineData, cases 54, + 1 / 1 / 8):
  - OneDrive executable: 54 to 63.
  - `T/` totals: Fact 26, Theory 8, InlineData 37.
  - Hosted: S2 total + 9 (4324 if S2 = 4315); rules + 1 (1021).
- **Where the plant goes:** in the served folder page's header, immediately before the shell's Sign out link.
  - The page really carries this link today: `PanelShell.cs:52` builds it and `:68` writes it once.
  - The v2 BrowsePage body writes no sign-out of its own: `grep -c -i signout` on lines 150 to 204 gives 0; the whole file gives 2 (this is the control).
  - It is also where a later round's header controls will sit.
  - OG01 asserts four things: the clean page passes; the plant sits right after `<div class="hdr-r">` and before Sign out; `Tags` finds nothing; `Origins` and `All` find the bad link.
- **OG02** checks by reflection that the copy's `Origin` equals `StateRules.PanelLink` (pattern and options).
- **Byte checks stay:** Step 1 (b) and Step 7 (4) check line 37. The kit says `PageScan.cs` keeps every byte and line 37 is not the seat's.
- **`mOriginOld`** restores the old line 37 and must turn OG01 and OG02 red.

## Did any landed cell change? (census)
- **No.** `census_b2505a.py` over the tree of 78e7eeec (298 files, control FIRED) names the cells that pin the old answer:
  - C1: OV02 `OneDriveV2Tests.cs:52`, OV05 `:103`, OV06 `:115`;
  - C2: OV11 `:267` to `:269`.
- Under D0, none of the product files these cells read changes: the property allows no `.cs` file of `S/`, and `T/PageScan.cs` keeps every byte. So all four keep their answers, as do the 35 Server C9 lines (DERIVED; the whole solution proves it).
- The pre-ruling edits to OV02, OV05, OV06 and OV11 were removed, along with:
  - `OneDrivePlaces.cs`;
  - the 6 texts;
  - OP01 to OP04;
  - 8 of the 9 mutants.

## Removed by the ruling (recorded in the kit's FOR RECORDS for the round that adds routes)
- **Header, all three pages:**
  - Search (search route and library search, O7);
  - Refresh (refresh of the listing);
  - More (overflow menu items).
- **Folder page, context right:**
  - Select (Select mode and route, O4);
  - Newest (library sort);
  - List and Tiles (view switch; tile view O2 with server thumbnails).
- **The shell's own, also not written:** the user's name and Menu.
- Nothing else is owed: O12 draws no right-place control, and neither page draws a back link.

## Questions for Tuesday (each with its default)
- **Q-A1:** RULED, quoted in the kit as Tuesday's decision as coordinator.
- **Q-A2.** Plant place.
  - Default: header, before Sign out.
  - Alternative: the list body.
- **Q-A3.** How OG02 checks the rule.
  - Default: reflection.
  - Alternative: compare behaviour over K01/K02 rows (X202's G03 form).
- **Q-A5.** The three stale "does not serve" XML docs.
  - Default: leave them, because D0 allows no `.cs` file of `S/`.
- **Q5.** Opus, one G2 gate.
- **Q6.** Names unchanged. READY at Step 0 + 150, push by Step 0 + 120.

## NEVER RUN and UNMEASURED
- **NEVER RUN:**
  - Any build or test, and the `.NET` reflection of OG02 (not compiled by the drafter; a compile error is a STOP).
  - heavy.py, mutants_c3.py and hosted3.py.
  - The `LIST: 1 mutants, 1 suites, 2 cells` line (derived from the tool's print format).
- **UNMEASURED:** how the panel browser reads an href.
- **Tool hashes:** THE TOOLS' sha256 values are unchanged. `places_b2505a.py` still prints the approved-controls comparison; under D0 it is a record, not a build input.

## Outside the fences (disclosure)
- **Wrote:**
  - the kit, rewritten by temp file and `os.replace`;
  - the `.pre-qa1` copies (`cp -n`);
  - the old sidecar, moved to `.measured.pre-qa1` with `mv -n`, nothing deleted;
  - the new sidecar;
  - this report.
- **Read:** only my own scratch in `fleet/state/s366/d2505A/`; no new GitHub reads in the revision.
- **Unchanged from before:** GET-only access, no Jira, no card store, no clone with a key, no sibling lane read.
