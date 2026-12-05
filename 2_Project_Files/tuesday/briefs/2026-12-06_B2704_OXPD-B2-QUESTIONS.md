# OXPd: five questions before the next Universal Print and panel build

Datasec | OXPd for HP printers | Prepared for Kam, Sunday 6 December 2026 | Internal: not for HP

## BLUF

The next build serves on the printer the Universal Print settings page, the registration page, the scan and print option pages, the upload result, information and guide pages, and the remaining common status screens. Most of it Tuesday can decide inside your earlier rulings. **Five choices are yours: three on auto release (Q1 to Q3) and two on screen time-outs (Q4 and Q5).** Q1 to Q3 block only the auto release part, and Q4 and Q5 block only the time-out and sign-out screens. Everything else proceeds without them. Answer any subset: type a letter or your own words in each answer box. Any question you leave blank takes the default shown. None of the five involves money, production, HP or anything irreversible.

Already decided by you, so not asked again:

- the per-user auto release switch and its settings screen (your approval of the v2 screens, 2 December);
- if a user declines the release prompt, they go to the apps and nothing is released on a time-out (30 November, answer 10);
- printers are registered by an administrator's sign-in on the Datasec server (18 November);
- an unknown card goes to registration (4 December);
- licence: a 20-day grace period, then new sign-ins stop at expiry (18 November).

## Q1. When a user has never set auto release, should it start On or Off?

**Context.** Each user can turn auto release On (their waiting pull jobs print as soon as they sign in) or Off (they are asked first). Today's Workpath product treats a user who never chose as On, and the design shares that stored setting between Workpath and OXPd.

**Options**

- a) On, as Workpath does: the same user gets the same behaviour on every printer.
- b) Off: every user is asked at sign-in until they turn auto release on.

**RECOMMENDED: a.** The setting is shared with Workpath, so Off would make the same person behave differently on OXPd printers.

**Default if you do not answer: a.**

| Your answer (a letter, or your own words) |
|:--|
| &nbsp; |

## Q2. What may an administrator do with auto release?

**Context.** The design feedback asks that the user's choice be "subject to approved administrative policy", and the approved settings screen already shows "Set by your administrator" when a policy fixes it. No Workpath source we read has such a lock, so this would be new.

**Options**

- a) For the whole site, the administrator leaves the choice to users, fixes it On, or fixes it Off.
- b) The administrator can only fix it Off. Users choose otherwise.
- c) The first release has no administrator control, and users always choose.

**RECOMMENDED: a.** It covers sites that never want unattended printing and sites that always do, and it matches the feedback and the approved screen.

**Default if you do not answer: a.**

| Your answer (a letter, or your own words) |
|:--|
| &nbsp; |

## Q3. When auto release prints a user's jobs at sign-in, what should the printer screen do?

**Context.** With auto release On, jobs start printing straight after sign-in. Workpath then shows the job count with "Cancel print jobs" and "Remain signed in". After a short pause the administrator sets (10 seconds by default), it signs the user out on its own, and printing continues.

**Options**

- a) As Workpath: the count, Cancel print jobs and Stay signed in. The screen signs out by itself after the administrator's pause, and printing continues.
- b) The same screen, but it waits until the user presses something, with no automatic sign-out.
- c) No screen: the user goes straight to the apps while the jobs print.

**RECOMMENDED: a.** Pull users usually tap and walk away, so signing out on its own protects their account. The design already keeps the administrator's pause.

**Default if you do not answer: a.**

| Your answer (a letter, or your own words) |
|:--|
| &nbsp; |

## Q4. How long may a signed-in screen sit untouched before the user is signed out?

**Context.** This morning you said screens time out and return to the home screen far too quickly. Before the sign-out, a warning screen ("You will be signed out soon") gives the user the chance to stay. We have not yet measured whether our pages can keep a screen up longer than the printer's own inactivity setting.

**Options**

- a) 1 minute.
- b) 3 minutes.
- c) 5 minutes.

**RECOMMENDED: b.** It is long enough to read and choose, and short enough that a session someone walked away from still closes.

**Default if you do not answer: b.**

| Your answer (a letter, or your own words) |
|:--|
| &nbsp; |

## Q5. Should screens that show an outcome wait until the user presses something?

**Context.** Outcome screens are the print release result, the scan upload result and the error screens. This morning you said some screens should stay until the user presses something.

**Options**

- a) Yes: they stay until pressed. A signed-in user is still signed out at the Q4 limit.
- b) No: they go back to the home screen after 30 seconds.

**RECOMMENDED: a.** The user sees what happened to their job, and the Q4 limit still closes an abandoned session.

**Default if you do not answer: a.**

| Your answer (a letter, or your own words) |
|:--|
| &nbsp; |

## What happens next

Tuesday reads your answers and builds to them. For any question you left blank, the default above is used and named in the build's record.
