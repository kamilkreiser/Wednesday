VERDICT 17-DEC: AT RISK; earliest realistic Fri 18 Dec 2026 (the card-tap working copy, WC-1, on the M577; the full product-equivalent MVP is NO for 17 Dec)

**BLUF (read aloud)**
1. The code is about a week ahead of the plan. Almost every code lane the plan dated from 30 Nov to 15 Dec has landed (the card path only in part), 95 pull requests in seven days.
2. The printer side has not started. Nothing of ours has signed anyone in on the M577 yet. The plan's first device milestone was today, and it has not run.
3. A walk-up working copy without a card (sign in, OneDrive, scan, print) is likely by about Fri 11 Dec if device runs start tomorrow. With the card tap it is about Fri 18 Dec, so 17 Dec is at risk.
4. The full MVP, "product equivalent" to Workpath and HPAM in your own words, is not a two-week job. Your own target for it is 15 January.
5. To make the 17th: device runs every day from tomorrow, the card reader on the M577 by Monday, and the QR fallback agreed in advance.

B2545, read-only analyst for Tuesday s371. Clocks by `date`: started Thu 3 Dec 2026 15:46:41 AEDT, last read 15:51:46. Scratch: `fleet/state/s371/d2545/` (`pulls_p1.json`, `pulls_p2.json`). Marks: MEASURED (instrument named), RELAYED (record not re-checked), ESTIMATE, UNMEASURED. `CL` = `OXPd_2/1_Project_Definition/CLARIFICATIONS.md`, `BL` = `OXPd_2/BACKLOG.md`.

## 1. What "MVP" means, from the records

There is **no single written definition** that matches "within 2 weeks". The records hold two separate things:

- **Kam's MVP: the full product.** CL:322, 2026-11-20 16:29:48: *"the MVP needs to be a product equivalent version of what is currently live with work path deployments with work path apps and HPAM"*, plus CL:324 *"only in ODPd infrastructure"*. CL:2470 (C-191, his document of 2026-12-02), Q33: *"Intention is to deliver a fully working MVP to them no later than 15 Jan (tested and vetted by us)"*. CL:2864 (C-214): *"I will test on my printer until MVP and then deliver you the code through Marketplace"*. On the board today at 13:51:36 he wrote *"I am hoping to finish OXPd MVP and early changes by then"*, meaning mid January (pickup DELTA block, RELAYED). In his words, the MVP is full Workpath and HPAM equivalence, with **15 Jan** as his date for it.
- **The Christmas working copy (narrowest reading).** CL:1250: *"please keep prioritising OXPd as I would like a working copy before chistmas"*. CL:1260 is card K1, which he ruled a: *"WC-1 card flow on the M577 (WC-0 floor)"*. The definition of WC-0 and WC-1 is Tuesday's, in B2154:26-28: sign in through Microsoft's page, OneDrive My Drive, scan one page into a folder, print a PDF, sign out (WC-0), plus a known card tap (WC-1). It runs on the M577 over OXPd 1.x, with the server in the mock Azure environment and azbridge as the stand-in connector (B2174 §1; CL:1522, ruled a).
- **The reading used here (Tuesday's, not Kam's):** "an MVP within 2 weeks" = **WC-1 on the M577 by Thu 17 Dec**, with WC-0 as the floor. Kam's full MVP is judged separately in §4.

## 2. Milestones: planned against today (r2 = B2174 §3, B2154 where r2 is silent, B2156 for all apps)

MEASURED: main = `7618be4a72fc65490a870514d7034c66f4e7b256` (`gh api git/ref/heads/main`, 15:46:50; head commit 2026-12-03T04:09:59Z, PR 154). Closed PRs read: **2 pages** (100 + 54). 151 merged in total; **95 merged from 27 Nov to now**, by AEDT day: Fri 27 = 3, Sat 28 = 10, Sun 29 = 16, Mon 30 = 10, Tue 1 = 16, Wed 2 = 24, Thu 3 = 16. Open PRs: 0.

| Milestone (plan) | Planned | Status today (source) |
|---|---|---|
| L0 scaffold | Mon 30 Nov | LANDED PR 60, Sat 28 00:49 |
| L1c contracts; L1x context calls | Mon 30 / Tue 1 | LANDED PR 63 Sat 28 03:20; PR 69 Sat 28 05:48 |
| L2 Entra sign-in | Tue 1-Wed 2 | LANDED PR 62 Sat 28 02:49; round 2 PR 91 Mon 30 |
| L1 agent host (+ AZ-1X credential) | Wed 2-Mon 7 (AZ-1X Tue 8) | LANDED PR 66 Sat 28; PR 71, PR 76 Sun 29 |
| L5 OneDrive slice 2 | Mon 30 | LANDED PR 61 Sat 28 01:57 |
| L3a host / L3b agent route + sign-in | Fri 4 / Wed 9-Thu 10 | LANDED PR 64 Sat 28; PR 77 Sun 29; PR 90 Mon 30 08:14 |
| L6 1.x scan | Thu 3 | LANDED PR 81 Sun 29, PR 84 |
| L4 panel pages (served by host) | Thu 10-Fri 11 | LANDED PR 86 Mon 30; served PR 105 Tue 1; v2 design PRs 131-148 |
| L7 onboarding v1 (bound to client) | Fri 11 | LANDED PR 93 Mon 30; PR 108 Tue 1; PR 125 Wed 2 |
| N7b print + device scan start | (B2356: Fri 4) | LANDED PR 110 Tue 1 22:08 |
| L8 card path (code) | Mon 14-Tue 15 | PARTLY: slice 1 PR 80 Sun 29, HID decode PR 113 Tue 1, cells PR 120 Wed 2; host wiring owed (BL item 265, RELAYED via sweep B2508) |
| AZ-1 Bicep; AZ-4 VM | Mon 30 / Tue 1 | LANDED PR 65, 85, 87; **deployed 2026-11-30** (BL:219 evidence, C-151, RELAYED) |
| AZ-CA ceremony + printsuite cert | Tue 1 | DONE Mon 30 Nov (CL C-155, RELAYED) |
| AZ-3R azbridge on the VM | Wed 2 | DONE Mon 30: listener count 1 (BL item 235, RELAYED); boot-order fix PR 96 "not deployed" |
| **M-a / AZ-8**: M577 ↔ Azure server over TLS | **Thu 3 Dec (today)** | **NOT STARTED.** No record found: "AZ-8" 0 hits in CL and BL (`grep -o -i -c`; control "listener count" 1 and 1). Other device runs did happen: AZ-T echo 27 Nov (BL:888); CA-certificate run 2 Dec (BL item 283); X213 https Print-URI printed on the M577 today 10:24 (daily note) |
| **M-b / L1d**: panel sign-in reaches our agent | Mon 7 Dec | **NOT STARTED.** BL item 284: *"no button has been registered on a device"*. `GetPrePromptResult` 0 hits in CL and BL |
| M-c / L-C76: Microsoft's page on the M577 panel | Wed 9 Dec | NOT STARTED (no record) |
| WC-0 on the M577 | r2 Tue 15; B2154 Fri 18; B2356 Tue 8 | NOT STARTED |
| WC-1 (card tap) | r2 Fri 18; B2154 Wed 23 | NOT STARTED; no reader connected per CL:1120/1152 ("no card reader is connected") |
| All apps at core (B2156) | Wed 23 at the earliest | Libraries and panel pages LANDED for OneDrive, SharePoint, Teams, Mailflow; UP in progress (PRs 150-154 today); none run on the device |

**Live seats now** (`tmux list-panes`, 15:49:31): X219 (OXPd libraries; STATUS last line *"Step 5 green done; mutant run running"*), X220 (panel docs; *"Step 8 hosted3.py --wait running"*), X221 (release binding; *"Step 8 pushed f4f6291d; hosted3.py --wait running"*), M186 (MPS), N216 (NexusAI). **None of the live seats is on the device chain.**

## 3. What is left for the MVP (WC-1 reading)

| Piece | Size | Waits on |
|---|---|---|
| D1 Server image current on the Azure VM (PR 96 boot fix and the main of 7618be4a deployed; CI image publication is not built) | S-M, ESTIMATE | an Azure deploy seat; the VM's current image is UNMEASURED |
| D2 M577 → `printsuite.mock.datasec-rd.com` over TLS through azbridge, with the mock root in the M577 store (old M-a) | S device run | the printer on; the lab-side azbridge; whether the M577 accepts the forwarder (UNMEASURED) |
| D3 Onboarding run on the M577: CA, sign-in agent with credential, one button (BL item 284's five Button Manager differences) | S-M device run + likely fix round | D2; K6/K7 are already ruled (CL:1392) |
| D4 Panel sign-in through Microsoft's page (S2 + C-76 risks: the printer calling a .NET SOAP endpoint, WebKit on an old panel, IPQFS and cookies) | M, highest risk | D3; fallback K14 (QR device code) is not yet ruled |
| D5 Browse, scan to folder, print a PDF, sign out on the device (EndUserSession) | M device runs + fixes | D4; owed 278 print reconcile is not on the panel path (SendAsync is used) |
| D6 Card path host wiring + card tap (WC-1) | S-M code + device | reader and test card on the M577 (K3: Kam "by 7 Dec", CL:1358; connected: UNMEASURED, records say no) |
| D7 Evidence E1.2, E1.4-E1.8 + runbook | S | D5/D6 |

External inputs: cards awaiting Kam = **1** (`kam_awaiting_counts.sh` 15:50:15): `datasec-oxpd-dev-ca-fingerprint-1202` (open 33.2 h, default b). It blocks only the release-mode publish, **not** the working copy. Ruled today at 08:29 (`decision_queue.sh show`): the Graph scopes card = a (SharePoint, Teams and Mail can now be switched on in the tenant); the DEV-16 card = **a, "Both, in the first build"** (panel-editable print and scan defaults: new scope, unsized); AuthSuite first change = b (waits on Steve's code); client CA out of first change = a; UP analysis = a. Tenant: test user, app registration and CSA set made by agents (CL:1358, RELAYED); licence assigned (card `datasec-oxpd-assign-licence-test-user-1129` = a, RELAYED via the daily note at 10:21). The redirect URI for the printsuite host and live consent are UNMEASURED.

## 4. Verdict and pace

**Pace evidence (arithmetic):** r2 dated 13 code milestones from Mon 30 Nov to Tue 15 Dec (the code rows of the §2 table, counted by hand). 12 landed between Sat 28 Nov and Wed 2 Dec; L8 has landed in part. The median gain is about 6 working days (L4: planned Thu 10, served Tue 1, 7 working days early; L7: Fri 11 → Tue 1, 8 early; L1: Wed 2 → Sat 28, 3 early). Merges ran 95 in 7 days, 13.6 a day, against r2's plan of about 2 lock-days a day. **Device milestones: 0 of 4 met.** M-a was due today and has not started. B2356's prediction (11-30) of WC-0 on Tue 8 Dec assumed the device chain from Fri 4. The code met its part of that prediction; the device part has not begun. Device runs so far have taken about one per working day, each with its own findings (2 Dec CA run: two missed keychain prompts, 4 review corrections, BL item 283).

**WC-1 by Thu 17 Dec: AT RISK.** There are 10 working days (Fri 4, Mon 7 to Fri 11, Mon 14 to Thu 17). The device chain D1 to D7 is about 6 to 8 device days plus fix rounds (ESTIMATE). That puts **WC-0 about Fri 11 Dec** and **WC-1 about Fri 18 Dec**, if D1 and D2 start Fri 4. Every day before the first device run moves both by a day. **Kam's full MVP (CL:322, Q33): NO by 17 Dec.** B2156's estimate was full match about Fri 29 Jan on 27 Nov pace. At the measured code pace (about 2x the plan), his own 15 Jan date is plausible but unproven, because no app has run on a device yet (ESTIMATE).

**What brings it forward:** (1) a device-chain seat from tomorrow morning, given priority over hygiene and docs lanes (the 3 live OXPd seats today are hygiene, docs and release); (2) the printer on, and Kam reachable for device windows daily; (3) the reader on the M577 by Mon 7; (4) K14 ruled now, so a failed Microsoft page does not cost a day; (5) a scope cut: WC-0 as the 17 Dec bar, with the card tap on the 18th.

## 5. What needs Kam (each with a default)

1. **Which bar for 17 Dec?** Default: the WC-1 working copy on the M577 (WC-0 as the floor), with the full product-equivalent MVP kept to his 15 Jan.
2. **Card reader + test card plugged into the M577 by Mon 7 Dec** (K3, ruled a). Default: if it is not there, the 17th is WC-0 only.
3. **K14: if Microsoft's sign-in page fails on the M577 panel, use the QR device code for the working copy?** Default: yes.
4. **Device windows Fri 4 to Thu 17:** printer on, with him reachable for any prompt (keychain, card tap). Default: on, as he said on 11-27.
5. **DEV-16 = a (panel-editable defaults "in the first build")**: is that inside the 17 Dec copy? Default: no, it comes after the working copy, inside the 15 Jan MVP.
6. Open card `dev-ca-fingerprint-1202`: default b stands. It does not block the MVP.

**UNMEASURED:** the image running on the Azure VM and whether the VM is up now; whether azbridge on the lab side is running; the M577's behaviour on every WC step; the reader's presence; Jira (not read); live consent and the redirect URI. No Azure, device, board or mail action was taken.

DONE B2545
