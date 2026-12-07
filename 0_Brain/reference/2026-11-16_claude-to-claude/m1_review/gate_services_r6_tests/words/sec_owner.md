## For the owner
In plain words:
- **What round 6 fixed.** When a CoAgent program that this app did not start is running, the app's line now says so every time the window checks, even after another message was shown. The tray's Start session no longer covers that line, and app start no longer covers it with the meeting-point message.
- **A program that holds CoAgent's connection but does not answer** is now treated as not the app's:
  - The app sends it no stop request and no signal.
  - End is refused with "CoAgent's program: does not answer".
  - If the app's own program dies while such a holder is there, the app does not start a second program over it.
- **What the app sends a program it does not hold:** one status request each time it checks, and nothing else. The README's "never sent anything" is not literally true for that one request; the round left that sentence as it was.
- **The cost you accepted** (RULED 2). If the app's own program hangs, the app now leaves it running: it is sent no stop and no signal, and End is refused until the program answers again. If the app started that program itself, the app will not notice if it later dies, until your next Start session or similar action.
- **A "running" line over a program that does not answer.** Yes, this can still happen at H6, by the carried paths:
  - A program the app started that hangs (its periodic check never changes the line).
  - A page check, Start session from the window, or File away that meets a silent holder; none of them changes the line.
  The tray's own Start session replaces the line with "Session: could not start".
- **A second program started over a silent holder.** This can still happen in two narrow races, now written down in the code and in BACKLOG, not fixed:
  - Something takes CoAgent's connection during Start session's meeting-point start while the app holds no program.
  - Something takes it in the moment between the app's last check and a start.
- **If your program dies during a session while a silent holder is there,** the meeting point keeps listening on your home network until you Quit. End is refused, and the line says CoAgent's program does not answer.
- **"Does not answer" can stay on screen** after the program answers again, until your next action changes the line.

## NOT CHECKED
- **Not run here:** the window, the tray menu (the guard at `tray.rs:171` is READ only), a real Tauri command, the PC (`pep` runs the PC rules on this Mac), real `ipconfig`, Start at login, and any model or Claude session.
- **Untested by any row:** an adoptable repeat (A8); the app-start guard's not-ours branch (B4: `m6a` only shows B5 still guarded); A5/A6.
- **No mutant proves `pep`'s line**, and none was added (Friday's ruling, AFTER-BLIND §6).
- **`m6g`** (`stop_ours`'s arm without `st.gen += 1`) was NOT run, as ruled: row `m` would then race the KILLed child's `died`, so a red or a pass would prove nothing.
- **Not established:**
  - What a second `coagentd` does when started at a name a holder already has (ADDENDUM-14 drafter U1). It bears only on `m6d`'s leftovers.
  - The lane's folder B: I did not open it (another seat's), so the red-first copies and the earlier-copy lists are taken as the lane's claims, checked only against the functions named.
- **README "Build and test":** I did NOT run the README "Build and test" block as written. My suite differs: the `RUSTUP_TOOLCHAIN` export and the fixed environment of `runin.py`, `--nocapture`, the `--list` step, my own target and scratch names, and the separate `Q/tr` build.
