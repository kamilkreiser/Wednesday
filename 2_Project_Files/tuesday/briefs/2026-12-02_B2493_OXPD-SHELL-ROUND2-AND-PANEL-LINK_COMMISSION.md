# COMMISSION B2493 (Tuesday s365, 2026-12-02): draft the kit for build seat X200, the OXPd panel shell follow-up (round 2 places) plus the `/panel/..` link-rule fix

**You are a read-only drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2493_SEAT-X200_oxpd2-shell-round2.md`, its REQUIRED `.measured` sidecar (`python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, exit 0), your report `..._B2493_DRAFTER-REPORT.md` (first line `STARTABLE: YES` or `STARTABLE: NO <why>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2493/`. `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. Model: Opus. Time box about 90 minutes.

**The form**: the panel kits of 2026-12-02 (`<T>/2026-12-02_B2481A_SEAT-X194_*`, `B2481B_SEAT-X195_*`, `B2481B_SEAT-X196_*`) and the shell kit that landed as PR 131 (find it by X192). Read X194's whole and the others' round-2 sections.

## Scope (each item sourced; re-read, these are pointers from Tuesday's handover)
1. **Shell round-2 places**: the X194, X195 and X196 kits and/or their STATUS files name places the shell does not yet offer (a context-right area and a header-menu place in PanelShell, per Tuesday s364's handover). Find the exact words in those kits/STATUS files and in the v2 screens Kam approved (card `datasec-oxpd-v2-screens-gate-b-1202` a, his 15:54 words "pales screens approved. go ahead and build"; the screens' source is the X190/B2469 deliverable and `screens.tsv`, NOTE B2469 F1: its `target_min_px` and `text_min_px` columns are swapped in all rows). Build only what the approved screens show; do NOT restyle app pages beyond what the shell places require.
2. **B2488 F1**: at the Large profile the shell's stylesheet keeps 500 px for a preview pane no round builds (PanelStyle.cs per `<T>/2026-12-02_B2488_verify/` VERDICT). Decide from the approved screens whether round 2 builds that pane or the reservation goes; Q-slot with a default if the screens do not say.
3. **B2486 M-1**: StateAction's `/panel/` link rule admits `/panel/..` and `/panel/../admin` (browser resolves outside /panel/), against the README's claim. The fix: refuse any path whose normalised form leaves `/panel/` (dot segments, encoded dots `%2e`, backslashes, double slashes); cells for each shape including the legitimate ones (a CLEAN arm for every legal link). Read the VERDICT in `<T>/2026-12-02_B2486_verify/` whole.

## What the kit must carry
A by-program census of every landed cell that pins the OLD answer of anything this kit changes (grep the landed tests for each literal it changes: bounds, class names, `PanelFrame.Render`, link patterns), listed in the kit (ledger row 2026-12-02 s364: this was missed in three stamps today). Mutant table, red-proof, hosted3 PASS step, `-p:NuGetAudit=false` on every restore/build, heavy-runner lines as the form.

## Partition
Files: `src/Datasec.Suite.Panel/**` shell, style and States files the scope names, and their tests under `tests/Datasec.Suite.Panel*/**`. Name them exactly. B2492 (X199) may run beside on Lab PrintTests and Server CompositionCellTests only: if your set touches those, STOP and say so.

## Binding lines
No `cd`; quote every path. Every recursive search under `<OXPd_2>` carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`. Never type a clock. GETs only on GitHub and Jira at drafting. No Chrome. Pane `Datasec/OXPd2-X200`. Q-slots each with a default.
