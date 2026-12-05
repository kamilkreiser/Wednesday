# B2706D DESIGN NOTE: OXPd panel screen time-outs (owed 383, lane TMO)

From a read-only drafter (Opus), commission B2706 lane D, Sun 2026-12-06 (first `date` of the drafter: `Sun  6 Dec 2026 10:06:41 AEDT`). Nothing was written in the OXPd project. No build, no device, no Azure, no Jira or GitHub write, no HTTP. The one remote read was `git ls-remote`.
Marks: MEASURED (printed this session by `sed -n`/`grep -n`), RELAYED, DERIVED, UNMEASURED.
**BASE:** `git ls-remote origin refs/heads/main` printed `5ba45756fabadd0c7a90c87860b88cab49102cb2` at 10:06, so main has not moved. Code was read in sweep B2705's unpacked tarball of that sha (`fleet/state/s447/d2705/src/`, `<src>` below; not the drafter's own tarball, so RELAYED that it is 5ba45756). `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `HPD` = `<P>/1_Project_Definition/Source_Documents/2026-11-19_library-from-friday-nas-backup/OXPd/OXPd1-NET-Java/Docs/`. No key folder was opened.
**Aligned with Kam's question document B2704** (read whole after Tuesday's addendum, about 10:10): its Q4 (sign-out limit, default b, 3 min, with a warning) and Q5 (outcome screens stay until pressed, default a, still signed out at Q4) are Kam's, pending; this note does not re-ask them and designs every value around their defaults. The sweep's Q2 (server 330 s) becomes a design value (D4); the sweep's Q3 is superseded by B2704 Q5 (§4); Q1 (the printer's own setting) stays as a measurement (§4, §5).

## 0. Bottom line

The printer, not our server, sends a screen home: HP's browser returns home, signs the user out and deletes all cookies when the device's UI inactivity time-out (T1) fires: an admin setting, factory 60 s, range 10-300 s; a page may push it back with `window.OXPd.resetUIInactivityTimer()` but "must not override the UI inactivity timeout indefinitely" (MEASURED, §1). Our panel never reads or resets it (0 hits, §2); the server's two 330 s are longer than any T1.

B2704's defaults are a 180 s sign-out limit (Q4 b) with a warning before it, and outcome screens with no timer of their own (Q5 a). There are two ways to reach 180 s, depending on the printer:
- **Route P, the printer holds.** The M577's inactivity time-out (T1) is set to the Q4 limit, 180 s. The printer itself signs out at Q4. The panel only adds the warning screen. This needs a grant for that device setting, which C-98 does not cover.
- **Route R, the page holds.** T1 stays below 180 s. Every signed-in page calls `resetUIInactivityTimer()` until the Q4 limit, and then the server signs out (the landed `EndUserSession` ender). This needs the reset to work on the M577, which the field reports doubt (RELAYED, §1).

Either route is bounded at Q4, so HP's "not indefinitely" rule holds. Q5's "until pressed" means only that an outcome screen sets no timer of its own (no 30 s return). It still ends at Q4.

The server's 330 s needs no change on either route: it is longer than the Q4 limit plus 30 s.

What settles which route applies is one printer session (§5). It reads T1, times a screen, and tests a reset.

## 1. Sources read (and what each says)

| Source (all MEASURED as text this session) | What it says |
|---|---|
| C-323, `<P>/1_Project_Definition/CLARIFICATIONS.md:3922` | His words, verbatim: "for future. once on a screen, things time out and go back to the default screen way too quickly. when on a screen, it should stay on the screen for a much longer period and in some cases until a user clicks something". Not settled: which screens wait, how long, printer's time-out or the panel's. |
| BACKLOG 383, `<P>/BACKLOG.md:2984`-`:2990` | Open; the time-out and its length unmeasured. |
| B2702 §3.6 (`briefs/2026-12-06_B2702_SIGNIN-ON-APP-OPEN_DESIGN.md:92`-`:94`) | Return to home = the printer's UI inactivity time-out; the server's 330 s follow it; whether a page can hold it is UNMEASURED. |
| B2704 Q3-Q5 (`briefs/2026-12-06_B2704_OXPD-B2-QUESTIONS.md`, 5486 bytes, whole) | Q4: 1/3/5 min, default b, with a "You will be signed out soon" warning. Q5: outcome screens stay until pressed (a, default) or return after 30 s (b); still signed out at the Q4 limit. Q3: the auto release screen signs out after the administrator's pause (10 s default). **Kam's, pending.** |
| `PanelSessions.cs:29`-`:30`, `:99`, `:133` | `IdleTimeout = TimeSpan.FromSeconds(330)`; each live read refreshes last use (`:99`); idle ≥ 330 s dropped (`:133`). |
| `AgentHandlers.cs:82`-`:85`, `:137` | 330 s = "the device's inactivity timeout plus 30 seconds, with 300 seconds as the device's until a page has reported one ... no page reports one yet"; passed to `_broker.SignIn` at `:137`. |
| `PanelSessionEnder.cs:23`-`:34`; `PanelRoutes.cs:554`, `:584` | The landed sign-out asks the device to end the user session by HP's `EndUserSession` (bound 10 s); "How a real device answers this call ... is UNMEASURED" (`:29`). |
| `02_architecture.md:679` (+ `:119`, `:258`, `:411`, `:539`) | End at "device timeout + 30 s"; 1.x pages report `window.OXPd.uiInactivityTimeoutPeriod`, 300 s "the platform maximum" until then. `:258` 10-300 s, default 60, no indefinite reset; `:411` the reset is "unreliable, best effort"; `:539` resets every 45 s during scans; `:119` F59 pull sign-out pause, default 10 s. |
| **HP** `HPD/oxpd-browser-use-model-and-ui-configuration-service-specification.md` (81385 bytes; read 95-110, 330-345, 535-592, 640-730, 840-880, 902-904) | `:540`-`:542` the browser "must time out (returning to home screen and logging out any logged in user)"; setting "Administrator -> Device Behavior -> [Control Panel Settings ->] Inactivity Timeout"; "factory default ... 60 seconds ... as few as 10 seconds or as many as 300 seconds"; reset by any touch. `:544` `resetUIInactivityTimer()` may extend it; "Solutions must not override the UI inactivity timeout indefinitely". `:336`-`:340` all cookies deleted on UI timeout. `:552` check an object exists before use. `:574` `uiInactivityTimeoutPeriod` (read only). `:672`-`:673` connection 1 min, response 5 min. `:721`-`:723` `GetConfigurableUIAttributes()`. `:904` `EndUserSession` = a reset button press. |
| **HP** OXPd 2 `applicationServiceOverview.md:448`-`:452` | Same rule on OXPd 2 (the M577 is 1.x). |
| Analysis C1 `:165`; C2 `:69`, `:74`, `:140`, `:252` | Sign-out on inactivity. Field reports (RELAYED from HP's forum): no API writes the timeout; HP 2026: a reset is temporary and does not "extend or bypass"; a partner saw no effect from the server reset; "a kiosk app never times out". |
| C-98, `CLARIFICATIONS.md:1360`-`:1385` | Grants: up to five test buttons; the M577's sign-in pointed at our server; each undone. **No grant for the inactivity setting.** |

Not read: the HP forum threads themselves, any M577-specific manual (so the M577's own range is UNMEASURED; 10-300 s is HP's general range), `oxpd-security-model-overview.md` (0 hits for "inactivity"; control: 13 in the browser spec).

## 2. Where each time-out is set (at 5ba45756)

| # | Time-out | Set by | Value | What happens when it fires |
|---|---|---|---|---|
| T1 | Printer UI inactivity | M577 admin setting | **UNMEASURED** (HP: 60 s factory, 10-300 s) | Home, signed out, cookies deleted. **What Kam saw** (DERIVED: no server timer is under 330 s). |
| T2 | Panel session idle | `PanelSessions.cs:30` | 330 s from the last request | No session; never reached while T1 ≤ 300 s (cookie already gone, DERIVED). |
| T3 | Broker (token) session idle | `AgentHandlers.cs:85`, passed at `:137` | 330 s | Tokens dropped. Same reason as T2. |
| T4 | Browser connection / response | M577 browser configuration | 1 min / 5 min factory, UNMEASURED on the M577 | A failed load; not a screen time-out. |
| T5 | Pull sign-out timeout (F59) | Server setting (design) | Default 10 s (`02:119`) | **Not built** (0 hits for `pull sign-out timeout\|SignOutTimeout\|SignOutDelay` over `<src>`; control: 2 over `02_architecture.md`). |

**What the panel does today:** 0 hits each for `resetUIInactivityTimer`, `uiInactivityTimeoutPeriod`, `GetConfigurableUIAttributes`, `onResetReload` and `window.OXPd` over `<src>/src` and `<src>/tests` (control: `IdleTimeout` printed 26 over `<src>/src`). The one page script, `PanelAssets.cs:5`, "only disables a form's buttons once it is sent". The lab tool cannot read the UI attributes (0 hits for `ConfigurableUIAttributes`; control: `RegisterTopLevelButton` 108). The 300 s fallback (`AgentHandlers.cs:82`-`:83`) is in force.

## 3. The design, built around B2704's defaults (Q4 b = 180 s with a warning; Q5 a)

Below, `L` is the Q4 limit (default 180 s, Kam's, pending) and `W` is the warning lead. `W` = 30 s is the drafter's figure, not measured and not asked: a design value Tuesday may change.

- **D1. One limit for every signed-in screen.** Every signed-in panel screen ends `L` seconds after the last touch. At `L − W` the page shows the warning ("You will be signed out soon"), and its one button is a touch that restarts the count. New code in the one served `panel.js` (CSP `script-src 'self'`, `PanelFrame.cs:39`).
- **D2. Route P (the printer enforces `L`).** T1 is set to `L` on the M577. The printer signs out and deletes the cookies at `L` (HPD `:540`, `:336`-`:340`), and a touch on the warning resets T1 natively (HPD `:542`). No reset call, no server sign-out. **Preferred:** HP's own mechanism, safe if the script fails. Needs a grant for a device setting (§5 step 4), and T1 then applies to the printer's native screens too. Whether the M577 accepts 180 s is UNMEASURED (HP's 10-300 s covers all three Q4 options).
- **D3. Route R (the page holds to `L`), if T1 cannot be set.** Each signed-in page calls `window.OXPd.resetUIInactivityTimer()` before each T1 period ends. (only if `window.OXPd` exists, HPD `:552`). At `L` it stops, and the server ends the session and calls `EndUserSession` (landed, `PanelSessionEnder.cs:23`-`:34`; the M577's answer UNMEASURED, `:29`). A failed reset ends the screen at T1: earlier, never later. **Under R every signed-in page holds,** not only outcome screens (Q4 is about "a signed-in screen"); each reset also sends a same-origin request so T2/T3 move with it (`PanelSessions.cs:99`).
- **D4. The server's 330 s (sweep Q2, now a design value, not a question).** The follow-rule is "device time-out + 30 s" (`02:679`). Under P that is `L + 30` = 210 s at the default. Under R the server itself ends the session at `L`. The landed 330 s exceeds both and stays as the backstop: **no change for B2704's defaults.** Tightening to `L + 30` is optional (a lane on `PanelSessions.cs`/`AgentHandlers.cs`). It must change only if Kam's own words set `L` above 300 s (route R only).
- **D5. Outcome screens (B2704 Q5, Kam's, pending; default a).** The print release result, the scan upload result and the error screens set **no timer of their own** (no 30 s return). They stay until pressed, up to `L` (D1-D3), which carries the warning too. The panel already does this (0 hits for `http-equiv=refresh` over `<src>/src`; control: `<html` 5; the script sets no timer). **If Q5 b:** a new 30 s timer in `panel.js` leaving by `window.close()` (HPD `:151`).
- **D6. Report the period.** Pages report `uiInactivityTimeoutPeriod` to the server (`02:679`'s unbuilt rule, `AgentHandlers.cs:83`). Under R the reset cadence needs the period. Under P the report confirms the setting took effect.
- **Ruled out by default:** the kiosk route (a panel page as the default application, which never times out, C2 `:69`). It breaks Q4's limit, changes the home screen for every user and is outside C-98.

## 4. Questions: Kam's (cited), the measurement (kept), the design's (one)

- **B2704 Q4 (Kam's, pending; default b, 3 minutes with a warning).** Not re-asked here. D1-D4 hold for any of his options, with `L` set to his value.
- **B2704 Q5 (Kam's, pending; default a, outcome screens stay until pressed, signed out at Q4).** Not re-asked here. It **supersedes the sweep's Q3** ("the confirm pages and the pull dialog only").
- **Are the pull dialog and the confirm pages outcome screens? No.** Both are choices before an action (the pull dialog is the release prompt; Kam's ruling of 30 November, answer 10, quoted in B2704: nothing is released on a time-out), not results of one. **So they are ordinary signed-in screens:** they end at `L` with the warning (D1), and a time-out releases or changes nothing. **No separate question is kept:** Q4 bounds them. The one shorter timer is B2704 Q3's auto release screen (the administrator's pause, 10 s default, `02:119`, unbuilt), which signs out before `L` by `EndUserSession`: B2704 Q3's, not this note's.
- **Q1, kept: the M577's own inactivity time-out (T1), a measurement, not a question for Kam.** Default: **read it at the next session (§5 steps 1-2). If the session has a grant for the setting, set it to `L` (route P). Otherwise keep route R.** What would change the default:
  - the M577 does not accept `L` (then use R, or the nearest value the printer allows, and tell Kam);
  - a reset does not extend the time on the M577 (§5 step 3) and no grant comes (then `L` cannot exceed the current T1: a card to Kam with the measured value);
  - a customer deployment rule forbids a solution to change device settings (C-98's "mirror a client deployment"). Then route P becomes an administrator's install step in the deployment guide rather than something the solution sets.
- **Design value for Tuesday (not Kam's): `W`.** Default 30 s. It would change if the session finds the warning too short to read or press.

## 5. The printer measure that settles it (steps for the next M577 session)

For lane STEP2's sheet (design B2702 §4 row S), which quotes C-98 and names any extra grant. Only step 4 changes a device setting, only under a grant. Clocks by `date`; Kam calls each moment.

1. **Read T1, no change.** Kam reads the M577's Inactivity Timeout on its admin pages (HPD `:542` path; which M577 page holds it is UNMEASURED). *Pass:* an integer in 10-300 is recorded, with the page title.
2. **Time a screen at T1.** Open the panel launcher through the session's button, record the last touch, then touch nothing. Record when the home screen shows. Repeat on a second screen, an outcome screen if one is served (for example an error page). *Pass:* both are within ±5 s of T1. That confirms T1 is the cause.
3. **Does a page reset hold the screen (route R)?** This needs a probe page: it calls `window.OXPd.resetUIInactivityTimer()` every (T1 − 15) s, and shows a counter, `typeof window.OXPd` and `uiInactivityTimeoutPeriod`. **It is not built** (0 hits, §2): a small lab page, a build item before the session (lane order is Tuesday's). Leave it untouched to `L` (180 s) or 3 × T1, whichever is longer. *Pass:* the page is still shown, and the period it shows equals step 1. *Fail:* home at about T1 means route R is closed on the M577.
4. **Route P, only under a grant for this setting.** Set T1 to `L` (180 s at the default) and record whether the printer accepts it. Then repeat step 2 once and confirm home at `L` ±5 s. Then restore step 1's value unless the grant makes the change permanent, and record the read-back.
5. **`EndUserSession` on the M577 (needed for route R and for B2704 Q3's auto release sign-out).** From a signed-in panel, take the landed sign-out (`PanelRoutes.cs:554` `SignOutAsync`, which calls the ender at `:584`). *Pass:* the printer returns home signed out, and the ender returned true (`PanelSessionEnder.cs:11`).
6. **Record**, for the records pass: T1 before and after, whether `L` was accepted, the step 2 timings, step 3's result (held / not held / no `window.OXPd`), step 5's result, and the clocks. Then Tuesday picks route P or R. A card goes to Kam only if neither route reaches his Q4 limit.

## 6. UNMEASURED

- The M577's current inactivity setting and its allowed maximum.
- Whether `window.OXPd`/`resetUIInactivityTimer()` exist on the M577 and extend the time (disputed, RELAYED C2 `:252`).
- Which admin page holds the setting on the M577.
- Whether Kam's 08:34 screens ended at T1 (DERIVED; no server log read, C-321).
- The browser connection/response timeouts on the M577.
- Whether the M577 accepts 180 s (or Kam's chosen Q4 value) as its inactivity setting, and how it answers `EndUserSession` (`PanelSessionEnder.cs:29`).
- Kam's answers to B2704 Q4 and Q5 (pending): every value above uses the defaults shown there.
