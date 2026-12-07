### (a) The known cost, accepted (RULED 2): weighed
When `stop_ours`'s probe gives no usable answer, the app's own daemon is left running and held (`:1056-1065`). The owner meets that arm through the nine callers, and each leaves a different line:
- **Start session 8g** (`:1238-1240`): the page gets "CoAgent's program: does not answer" and the line `NoAnswer`. The tray instead puts `SessionNotStarted` over it (`tray.rs:172`).
- **8h's last arm** (`:1257-1259`): `CouldNotStart`.
- **End's restart** (`:1465`): no restart, then `SessionOff` (`:1472-1476`).
- **End under `Between::Stopped`** (`:1458`) and **adoption under `Between::Stopped`** (`:646`): `WaitsForSession` (tests-only arm).
- **2b** (`:876`): the caller sets `CouldNotStart`.
- **reload**: `NoAnswer` stays (`reload` has no caller in `src`).
- **Quit** (`:1569`): the app exits and leaves the daemon running.
- **Uninstall** (`:1751`): `LeftRunning` (unreachable from `src`).

What happens next depends on how the app holds the daemon:
- **An ADOPTED daemon:** the renewed watcher reaches `died` after three misses, and `died` takes its new arm (owner `Silent`, `NoAnswer`, nothing started).
- **A STARTED daemon:** `asked` is set, so its later exit never reaches `died`, and its watcher counts no misses. It stays held under "does not answer" until an action probes again. If it then answers, nothing puts `Running` back until such an action sets a line.

End over it is refused (`:1414-1417`) until it answers. Both FOR THE OWNER sentences say this plainly and truly (Item W). By itself it is not a section-5 reason.

### (b) README's "never sent anything" (RULED 3)
- **Round 6 did not change the sentence.** Its words at H6, README:73: "A CoAgent program that this app did not start or cannot vouch for (its pid is not the one the app recorded, its gate or its audit log is off, or it does not run exactly the arguments the app would give it now) is left alone: it is never stopped and never sent anything, and Start session is refused until it is gone."
- **What the code sends:** one status request per check (each action's probe, `daemon.rs:415-416`; `page_ask`'s `:333`; every 10 s while the app holds a daemon of its own). Nothing else.
- **The lane did not STOP Q12 on it.** It kept round 5's note: STATUS :1575 ("'never sent anything' keeps round 5's note (the status read)"). The orders left the sentence standing (ADDENDUM-13 item 6 allowed README:47-49 only). That is a finding against the coordinator: C-1.

### (c) The lane brief's section 7(c)
**I did not run the README "Build and test" block as written.** My suite (`T.sh` from an empty `Q/th`) differs from it in at least these ways: the `RUSTUP_TOOLCHAIN` export and the fixed environment of `runin.py`; `--nocapture`; the `--list` step; my own target and scratch names (`Q/th`, `Q/tr`, `Q/it`); and the separate `Q/tr` build of the daemon and CLI. So it is not counted as that block.

### (d) The carried paths and the sentences over them (RULED 7)
- **(i) The five places** where a probe with no usable answer leaves the line as it was are still there at H6:
  - 8b `:1189-1197`;
  - `page_ask` `:333-339`;
  - `watch_held` `:1003`;
  - reload `:1523`;
  - File away `:313`.

  They make **`state.rs:99-100` FALSE at H6** (report only): "may stand only while a fresh probe finds the daemon this app holds". A running line stands over a STARTED daemon that hangs (its watcher sets no line), and after a page check, a page Start session (8b returns without `set_line`), a reload or a File away that met no usable answer. None of these sentences is in the graded set as worded: `mod.rs:7-18`, README:73 and `state.rs:17-20` speak of a program that answers, and of starts.
- **(ii) The two narrow start paths:** (a) 8g after `held_now` → `Nothing`; (b) the starts right after `stop_ours` returned `Ok` (8g, End's restart, reload). **Both are named** in `mod.rs:15-18` and in the BACKLOG entry. I walked all six `start_daemon(` calls and `probe_silent`, and **found no third route over a holder with no usable answer.** Every other start follows a `NotRunning` probe, which is the race the sentence names ("no start probes first"). `died`'s `NoDataDir` restart has no holder.
- **The lane's claim at STATUS :1703** ("true now on every path"): false at A14 because of path (a), and marked so by ADDENDUM-15 item 4. :1576 carries both marks in order (ADDENDUM-14, then ADDENDUM-15); nothing was removed.
- **Grading:** `mod.rs:7-18` at H6, both FOR THE OWNER sentences and the BACKLOG entry are TRUE AS WORDED at H6 (Item W). No carried path makes a graded sentence false.
