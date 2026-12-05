# PROVENANCE: OXPd M577 sign-in step sheet (2026-12-06)

Records: X238 = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-05_B2659A_X238_STATUS.md`; X237 = `.../2026-12-05_B2659B_X237_STATUS.md`; GATE = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2664_verify/VERDICT.md`; SWEEP = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2685_SWEEP.md`; CARD = `decision_queue.sh show datasec-oxpd-printer-hour-1205`.

| Fact in the sheet | Record and line |
|---|---|
| Nothing touches the printer until Kam names his hour | CARD, `default:` line |
| The test server runs the latest build (main 1dd593c6) | X237:137 READY line (`server datasec-suite-server:1dd593c6d143`); X237:131; CARD bluf |
| The build has Microsoft sign-in (the two sign-in ids in its settings, the client secret in its store) | X237:73-74 (CMP), X237:82-83 (PUT), X237:90 (STORE) |
| Pressing Sign In makes the server send the browser on to Microsoft's sign-in page | X237:93 (`/oxpd1/signin http 302` to `login.microsoftonline.com/.../oauth2/v2.0/authorize`); GATE:21 (PAGES row) |
| Checked on the server itself, never from the printer | X237:93 (run ON the VM against 127.0.0.1); X237:123 (press NOT RUN); X237:124 (UNMEASURED) |
| Two open questions: does the M577 show Microsoft's page; does sign-in come back | X237:124 (UNMEASURED: VM's outbound path to Microsoft; whether the M577 browser renders Microsoft's page); X237:131 (nothing past the redirect is measured); CARD bluf |
| Someone reads the server's logs while Kam presses | CARD, option [a] detail ("A seat stands by to read the server's logs while you press") |
| Account must come from the test organisation; only that organisation's accounts can sign in | X238:43 (registration `OXPd Test Server`, signInAudience `AzureADMyOrg` = this organisation only) |
| The test organisation's accounts are datasec-rd.com | X238:39 (owner identity in the test tenant: "a user account of the datasec-rd.com domain") |
| Which account Kam uses | NOT IN A RECORD: asked of Kam on the sheet |
| The app's name on the panel and the button that opens it | NOT IN A RECORD: "to confirm at the printer" on the sheet |
| The app's first page is a proper titled page | X237:93 (`/panel/entry http 200`, `text/html`, `title yes`); GATE:21 |
| After Microsoft accepts, the sign-in returns to the app (the return address on the server) | X238:51 and :53 (web redirect `https://printsuite.mock.datasec-rd.com/oxpd1/signin/callback` added); X238:22 (BACKLOG:1733: "the redirect address on the server's host name at `/oxpd1/signin/callback`") |
| Which page comes back after sign-in is unseen | X237:124, X237:131 |
| The server's address (not printed on the sheet) | X238:51 / X238:22: host `printsuite.mock.datasec-rd.com`. How the printer itself reaches it (directly or through the relay, X237:87 `listenerCount 1`) is NOT IN A RECORD read here |
| How to close the session on the printer after the test | NOT IN A RECORD: the sheet says we tell Kam if anything is needed |
| No settings changed, nothing installed on the printer | Commission B2693 section list; X237:123 and GATE:3 (no device write by the seats) |
| Optional extras: HP Forma page, masked field, undo of two kept device records, item 284 | SWEEP:197; X237:137 (NEXT line); CARD bluf |
| "Removing two test records left on the printer by earlier tests (this one does change the printer, so we will ask you first and you can say no)" | SWEEP:197 (item 316, the undo); X237:137 ("undo of the two kept device records"); wording from Tuesday's fix 1 |
| Extras listed as "if time allows, we will guide you" | No read record says how any of them is done (SWEEP:197 lists them only; X237:137 names them only) |
| After: logs read against Kam's times, a short note, fixes before another hour | CARD bluf and option [a] (log reader); the rest is the plan this sheet states, not a record fact |
