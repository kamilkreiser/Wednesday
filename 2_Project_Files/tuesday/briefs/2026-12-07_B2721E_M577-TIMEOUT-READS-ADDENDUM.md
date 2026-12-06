# Time-out reads for the M577 retest hour (B2721E, owed 383)

**Where it fits:** after step 4 of the step sheet, once Kam has told us how step 4 went, and before step 5. The sheet's three questions are answered by then. These steps sign him out, so they must not come sooner. They end with nobody signed in, as Part B needs.
**Added time (estimate):** about 8 minutes if the printer's timer is 60 seconds, about 16 if it is 300. Skip them if less than that is left.
**Not in this hour:** design note B2706D section 5 steps 3 (a test page, not built) and 4 (changing the timer). No setting is changed.

## Part 1: what Kam does at the printer

You need a stopwatch on your phone. Scrolling counts as a touch, so keep your hands off the screen while timing.

**T1.** In OneDrive, press **Apps**. *You should see* the list of apps.
**T2.** Start the stopwatch as the list appears. Do not touch the screen.
**T3.** Stop it when the home screen comes back. *Note* the seconds. If nothing has happened after 6 minutes, note that and go on.
**T4.** Press the **Datasec** button. *You should see* Microsoft's sign-in page. If the apps list opens instead, tell us and skip to T7.
**T5.** Time this page the same way, without signing in. *Note* the seconds until the home screen.
**T6.** Press **Datasec** again and sign in. *You should see* the apps list.
**T7.** Tell us you are about to sign out, and wait for our "go".
**T8.** Press **Sign out** under the list. *You should see* "Sign out of this printer?".
**T9.** Press the **Sign out** button and start the stopwatch. *You should see* the home screen within about 15 seconds, perhaps after a brief "You are signed out."
**T10.** *Note* the time of day, the seconds, and whether the home screen came by itself. If "You are signed out." stays, note how long, then press Home.

Then go on to step 5.

## Part 2: what an agent reads

| Read | How | Pass |
|---|---|---|
| **A. The timer's setting**, before the window opens | Printer admin page `/hp/device/DisplaySettings/Index`, field `InactivityTimeout`. GET only, never Apply. Use a re-cut copy of `OXPd_2/.tools/b2472-x191/scratch/ews_cert_x191.py` (`signin`, `fetch --path`, `signout`); its lane path is fixed in the file. | A whole number from 10 to 300 |
| **B. The two timings** | Kam's T3 and T5 against A | Each within 5 s of A: the printer's timer is the cause |
| **C. The sign-out call** | Before "go" at T7, start a second azbridge on the lab Mac: kit B2697A's recipe with `-R lab-to-site:192.168.8.157:7627` in place of `-L` (as X233 ran it). Count `TcpRemoteForwarder` lines in its log before T9 and after T10; stop it by pid. | Count rises and the home screen came by itself well before A seconds |

**C needs the second azbridge.** The server reaches the printer only through `lab-to-site`, and the retest kit (B2717B) does not open it: it allows one azbridge and excludes that path. Without it the sign-out call cannot arrive, and T9 would look like a printer fault. Tuesday's reopening instruction must allow it; otherwise drop T6 to T10.

**Reading C.** No new line: the call never reached the printer (no `OXPd.UIContextId` header, or no path). A new line but no home screen: the printer refused it or did nothing. The design's other pass line, "the ender returned true", cannot be read: `PanelRoutes.cs:594` discards the result and nothing logs it.

**Grants** (`EXPIRING-GRANTS.md`):
- A and C, row 19, Kam 2026-11-27 17:54:13: "this printer is yours for the project. We can wipe it after. do what you need, install what you need, provision what you need". The admin password is read by name only.
- C's relay, row 10, Kam 2026-12-03 15:59:23: "you have the authority to spin up any resource necessary for OXPd development and testing in an emulated client environment". About A$0.02 an hour (X233's rate).

## What was checked, and what was not

- **Already known:** this page was saved on 24 November (`.tools/b2044/ews/m1/m09...`): the timer was **60 seconds**, range 10-300. Today's value is unread. The sheet says Kam "raised" the timer; the records show he raised the subject (C-323), not the setting.
- **Followed in the code at `89f9a3b5`:** T1, T8, T9 and their words (`BrowsePage.cs`, `LauncherPage.cs`, `SignOutPage.cs`). The server calls the printer before it draws "You are signed out.", waiting up to 10 seconds.
- **Not checkable without the printer:** T3 and T5 (the timer), T4 and T6 (Microsoft's page on this screen, and whether the time-out clears the sign-in), T9 and T10 (how the printer answers). T4 to T10 also need sheet steps 2 and 3 to have worked.
- **Changed from the design:** the second timed screen is Microsoft's page, which saves a third sign-in. An agent reads the setting, not Kam.
- **For Tuesday:** B2706D says changing the timer needs a new grant. Row 19 already lists "settings", so step 4 looks covered.
