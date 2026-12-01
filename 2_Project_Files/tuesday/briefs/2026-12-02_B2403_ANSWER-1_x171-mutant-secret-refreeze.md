# B2403 ANSWER-1 (to seat X171) -- mutant row mSecretNotDisposed RE-FROZEN; run that ONE row; then go on

From Tuesday s356, in answer to your last line `STOPPED: NEEDS TUESDAY mSecretNotDisposed MUTANT mSecretNotDisposed | server | Total 0 Failed 0 | red BUILD-FAILED | ... CS0161 ... not all code paths return a value; what replaces the row, or how does it count?`.

**Your reading is right and the defect is the kit's** (a mutant row whose build nobody ran; the stamp named that limit). Its NEW text `if (value is not null)` turned `ReadSetting`'s `using (value) { return ...; }` into an `if` with no `else`, so the compiler sees a path with no return.

## What changed in `<src>` (Tuesday's re-freeze, nothing else)
- `mutants_x171.json`, row `mSecretNotDisposed` only: its NEW text is now **`/* value not disposed */`** (OLD unchanged: `using (value)`). Applied, the method reads `/* value not disposed */ { return Encoding.UTF8.GetString(value.AsSpan()); }`: a plain block, every path returns, the store value is never disposed, which is the behaviour the row exists to break (cell N17's `secret` row asserts the disposal). One replacement, by program; the file still parses; `mutants_c3.py --list` on `<src>` printed `LIST: 16 mutants, 1 suites, 9 cells`.
- sha256 `a2f05d62223d9b22d0f69dc4d17dff54ff902cb0fb152bba4ecffaf17822e4df` -> **`63ed8e1ef8ce9c5a6b4bf961b726a1b9cd09791d3dcd077204906d7f638529bf`**. Backup: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2403/mutants_x171.json.pre-answer1`. **This SUPERSEDES THE TOOLS' sha256 for `mutants_x171.json`.** Every other tool and frozen file is unchanged.

## What you do
1. `mv` `<lane>/gate/mutants_x171.json` into `<lane>/_quarantine/answer1/`, `cp` the new one from `<src>`, print its sha256 (the new value above) and `--list` (`LIST: 16 mutants, 1 suites, 9 cells`).
2. Run ONLY that row, with a NEW keep folder (the tool refuses a keep folder that exists): `python3 -I '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x171.json' '<clone>' '<lane>/keep-answer1' run '<lane>' 'B2403 seat X171' mSecretNotDisposed` (one background call). Required: its `MUTANT mSecretNotDisposed |` line reads `... red PanelDeviceCellTests.N17 | expected PanelDeviceCellTests.N17 MATCH | undone equal True` and the last line `MUTANTS: 1 of 1 MATCH, 1 of 1 undone equal`. Anything else: `STOPPED: NEEDS TUESDAY` with the line.
3. **How it counts:** your first run's 15 MATCH rows (all undone equal) plus this row's MATCH make the kit's 16 of 16. In STATUS write both runs' lines whole and a line `MUTANTS (with ANSWER-1): 16 of 16 MATCH, 16 of 16 undone equal (15 in the first run, mSecretNotDisposed re-run with the re-frozen row)`.
4. Then go on from the rest of Step 4 (`check` again, the build, the Server executable once more) and Steps 5 to 7 as the kit says.

Name this file under DEVIATIONS before you act on it.
