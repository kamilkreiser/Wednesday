Hi Steve, thanks again for the walkthrough. A few follow-ups so we can scope the AuthSuite Manager change for OXPd printers, keeping it as small as possible:

1. Where does the AuthSuite Manager source live, and how should a pull request reach Ian (repository, branch, build and test steps)?
   Why: we can't size the change until we see how jobs and applications are built.
2. Which .NET version is it on, and are you happy for it to reference HP's OXPd .NET library, or would you rather the OXPd calls were written directly?
   Why: you said you don't want a mix of technologies, so we'll match whatever you use.
3. Could the Applications Library hold a second kind of entry beside the .wdpkg packages, an "OXPd button" (server URL, button name, icon) that Install, Uninstall and Update Configurations act on?
   Why: that would let OXPd printers use your existing groups, jobs and history with no new screens.
4. The pre-flight step that turns web services off: which printer setting is that exactly (HP Web Services/ePrint, Web Service Security, or something else), and can it be skipped for OXPd printers?
   Why: the OXPd button is registered through the printer's web-service port, so switching off the wrong one would break every OXPd printer in the job.
5. What else will the pre-flight change on a printer (firmware, date and time, inactivity timeout, passwords), and can each step be turned off per printer type?
   Why: any of those can knock an OXPd printer off our server mid-rollout.
6. Do OXPd printers need HP's essential licence, or is that only for Workpath?
   Why: it decides whether the licence steps belong in an OXPd job at all.
7. When the tool sets or changes a printer's admin password, is that change recorded anywhere other than the tool?
   Why: the button registration uses that password, and anything else holding it would go stale.
8. Does discovery read anything that shows whether a printer supports OXPd, and which version?
   Why: today it shows Workpath and web services columns, and we'd like OXPd jobs to skip printers that can't take a button.
9. Does the tool check the printer's certificate when it connects, or accept any certificate?
   Why: down the track I want customers to define and deploy their own CA through Web Jetadmin, the EWS or our tool, and this is where it would plug in.
10. Can Command Centre, Security Manager, Web Jetadmin or the tool install a CA-issued certificate on a printer today (for example by SCEP), and with what licence?
    Why: it tells us which route, if any, a customer could use to deploy their own CA.
11. Does a printer's certificate survive a firmware update, a clean or a format?
    Why: a firmware step in pre-flight must not undo a customer's certificate.

Thanks, Kam
