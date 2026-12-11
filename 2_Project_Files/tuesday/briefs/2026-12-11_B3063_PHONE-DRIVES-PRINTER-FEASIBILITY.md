# Driving the printer from your phone: feasibility

Prepared for Kam, Friday 11 December 2026. Statements we have not checked on a device, with HP or in a tenant are
marked UNMEASURED. Web sources are given with their address; everything else comes from our own design documents and
the code as it stands today.

## BLUF

- **Feasible, and a natural next step.** Our printer apps are already web pages served by our own server; the printer
  only displays them. Showing the same pages, in a phone layout, on the user's phone is mostly a second layout plus a
  safe hand-off, not a second product.
- **The main condition:** the phone must prove it is standing at THAT printer before it can drive it, and the printer
  must stay signed in while its own screen is idle. Both need a short test, and the second needs an answer from HP.
- **The main risk:** someone driving a printer they are not standing at (a photographed or forwarded QR code, a
  phished link). The answer is to tie the phone to the printer with something only a person at the printer can do: a
  Bluetooth tap of our app at the card reader, or picking the number shown on the printer's screen.
- **What we do not know yet:** how far HP's small-screen printers let our page be the first thing a user sees
  (UNMEASURED; no public HP document found).

## Recommendation

Go ahead, in phases, starting with a web version that needs no app: the printer offers "this screen or your phone?",
the phone opens our pages through the QR sign-in we already have, and the printer confirms with its number match. In
parallel ask HP the three questions at the end of this note. Build our own app second, when the web version has shown
the hand-off works on a real printer; the app adds the Bluetooth tap (which proves the person is at the reader) and a
cleaner phone experience. Fold it into the existing Datasec app last, once its code base is in hand.

## How it would work

1. **The choice.** On a small-screen printer the first screen is ours: "Use this screen" or "Use your phone". On
   printers with a large screen the choice can sit beside the usual sign-in methods. Where HP lets our sign-in page be
   the printer's first screen this is our page; whether every small-screen model allows it is UNMEASURED.
2. **The hand-off.** Choosing the phone shows a QR code and a short printer name on the printer. Either
   (a) the user scans it with the phone camera, signs in with Microsoft on the phone, and picks on the PRINTER the
   number their phone shows (this is the phone sign-in we have already built and tested on the lab printer); or
   (b) with our app, the user taps the phone at the card reader over Bluetooth; the app is already signed in, so the
   printer knows who it is and that they are at the reader. The server then binds one phone session to one printer
   session, for a short time, and ends both together.
3. **The same pages on the phone.** OneDrive, SharePoint, Teams, Mailflow and Universal Print appear on the phone as
   the same server pages in a phone layout. Our pages already come in three panel layouts (small, standard, large);
   the phone is a fourth. The printer's own screen meanwhile shows "Controlled from <name>'s phone", with "Take back"
   and "Sign out".
4. **Doing the work on the printer.** Nothing changes on the printer's side of a job: a scan is still started on the
   printer by our server through HP's scan service (the user puts the paper on the glass or in the feeder; the phone
   shows progress and the result), and a print or a released job is still sent to the printer by our server as today.
   Copy and fax stay the printer's own functions on its own screen.
5. **Ending.** Sign-out on the phone or the printer, the printer's inactivity time, the user walking away (Bluetooth
   out of range, with our app) or a lost connection ends both sessions.

## What exists already that it builds on

- **Server-rendered pages** for every app, with per-screen-size layouts (small 480x272 up to large), and a shared
  sign-in session per printer.
- **The phone sign-in by QR code**, with the number match on the printer, a single-use link that lives five minutes, and phone pages designed and approved (and, as you ruled this
  morning, Cancel greys out once a number is tapped).
- **Scan and print through the server**: scans started on the printer and results stored to the user's cloud; prints
  sent to the printer by IPP.
- **The card and Bluetooth badge sign-in** now being built (the same "the reader tells us who you are, then Microsoft
  confirms" flow), and the existing HP Secure Authentication app, which already sends a Bluetooth badge to the two
  supported reader families.

## Hard parts and risks

- **Proving the phone is at this printer.** A QR code can be photographed or forwarded, and a link can be sent to a
  victim; our own security review of the QR sign-in found exactly these paths. So a QR alone must never be enough: the
  printer-side number pick or the Bluetooth tap at the reader is the proof, and it is repeated before anything
  sensitive (a release of someone's held prints) if the phone session has been quiet. Bluetooth range is adjustable
  in the app and can reach a neighbouring printer at the far setting, so the reader distance is set short.
- **Session hijack.** The phone session is bound to the one printer and the one phone, lives only as long as the
  printer session, and is ended from either side; a copied phone address alone must not work. The phone pages keep
  the protections the printer pages have (no caching, no framing, our host only), and the printer's sign-in stays
  Microsoft's own (with phishing-resistant methods recommended to customers).
- **HP platform limits.**
  - Small screens: whether HP's small-screen devices run OXPd apps and let our page be the first screen is
    UNMEASURED. A third party's note lists an "8 inch or larger touch screen" for its embedded web add-on and marks
    4.3-inch models unsupported (seen only as a search summary, UNMEASURED). HP's public Workpath page says only that
    "Apps can be used directly from the control panel" (https://www.hp.com/gb-en/solutions/business-solutions/workpath.html).
  - Keeping the printer signed in while its screen is idle: the printer's own inactivity time (300 seconds on our lab
    printer) would sign the user out while they work on the phone. Whether OXPd lets our server keep that session
    alive is UNMEASURED and is a question for HP.
  - Whether HP accepts a scan started remotely without a press on the panel, and whether driving a printer from a
    phone raises any platform or certification concern: UNMEASURED.
  - We found no public statement that OXPd or Workpath supports driving the printer from a phone. HP's own phone
    release products release prints by QR code or Bluetooth (JetAdvantage Secure Print: "simply scanning the QR code
    attached to the device", https://apps.apple.com/us/app/-/id1172515050; HP Roam with Bluetooth beacons, per a
    reseller's page, https://usherwood.com/blog/hp-roam-a-serverless-print-management-solution); none drives scan
    and the apps from the phone. That makes the idea distinctive, and also untested ground.
- **Offline and time-outs.** If the phone loses its connection, the printer returns to its own screen after a short
  wait and any scan already started finishes into the user's cloud; the phone page says what happened when it
  reconnects. Every waiting step has a time limit and a clear "start again at the printer".
- **Bluetooth needs an app.** A phone web page cannot talk Bluetooth on iPhone: Safari does not support Web Bluetooth
  or Web NFC (MDN's compatibility data, https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API and
  https://developer.mozilla.org/en-US/docs/Web/API/Web_NFC_API). So the web version uses the QR and number match;
  the Bluetooth tap comes with our app.
- **App store and device management.** A business-only iPhone app can be distributed privately through Apple Business
  Manager and device management, but still passes Apple's review ("Once your app is approved, the organization will
  be able to see it", https://developer.apple.com/custom-apps/). For managed company phones, Microsoft's Intune App SDK
  "enables your app to support Intune app protection policies"
  (https://learn.microsoft.com/en-us/intune/intune-service/developer/app-sdk). Microsoft sign-in in the app goes
  through Microsoft's library with the Authenticator app as broker on iPhone (https://learn.microsoft.com/en-us/entra/msal/objc/)
  and Authenticator or Company Portal on Android (https://learn.microsoft.com/en-us/entra/msal/android/single-sign-on),
  which brings single sign-on and the customer's Conditional Access with it.
- **Accessibility.** This is an advantage: the phone brings the user's own text size, screen reader and contrast
  settings, which a printer panel cannot. It also means our pages must honour them (below).

## Phone UX approach

- **Follow the platform.** On iPhone, Apple's guidance: default control size 44x44 points and never below 28x28;
  "give people the option to enlarge text by at least 200 percent"; support Dynamic Type and "Describe your app's
  interface and content for VoiceOver" (Apple Human Interface Guidelines, Accessibility,
  https://developer.apple.com/design/human-interface-guidelines/accessibility, read from Apple's data copy of that
  page). On Android: touch targets "at least 48dp x 48dp. Larger is even better", content descriptions for TalkBack,
  and text contrast of at least 4.5:1 (https://developer.android.com/guide/topics/ui/accessibility/apps). Material
  Design's own pages did not load for this note (UNMEASURED beyond the Android page).
- **One task per screen**, the main action at the bottom within thumb reach, a persistent header naming the printer
  and its state ("Ready", "Scanning page 2"), and "Take back on printer" and "Sign out" always one tap away.
- **System type, light and dark mode, native lists and pickers** for folders and options, so it feels like the phone
  and not a shrunken printer screen. The printer layouts stay as approved; the phone gets its own designs, drawn and
  approved before build as the printer screens were.
- **Clear progress and failures** in words, with haptic confirmation when a scan lands or a print is sent.

## Rough phases and size

All sizes are estimates (UNMEASURED); calendar time depends on printer test sessions and HP's answers.

| Phase | What | Rough size |
|---|---|---|
| 0 | HP's answers; one lab test that the printer stays signed in while a phone drives it | 1-2 weeks elapsed, little build |
| 1 | Web version: "this screen or your phone?", hand-off by QR and number match, the phone layout of OneDrive scan and print and Universal Print release, the printer's "controlled from phone" screen | 3-4 weeks |
| 2 | Our app (iPhone and Android): Microsoft sign-in through the Authenticator broker, Bluetooth badge tap at the reader, the same pages inside the app, private distribution | 6-8 weeks plus store review |
| 3 | Native screens for the most used journeys, the managed-phone (Intune) edition, SharePoint, Teams and Mailflow on the phone | 6-10 weeks |
| 4 | Fold into the existing Datasec app | depends on that app's code base (UNMEASURED) |

## What we need from HP or from Kam

**From HP:**
1. On the small-screen printers, can an OXPd sign-in page be the first screen, and do OXPd apps run there? Which
   models count as small-screen?
2. Can our server keep a user's printer session alive while the panel is idle and the user works on a phone, and is
   there a supported way to show "controlled remotely" on the panel?
3. Is a scan or print started from a phone, for a user signed in at the printer, acceptable on the platform (any
   certification or policy concern)?

**From Kam:**
1. The go-ahead for phase 0 and phase 1 (web version first).
2. Apple and Google developer accounts under Datasec, for our app in phase 2.
3. Test phones (one iPhone, one Android) and, when available, one small-screen OXPd printer for testing.
4. Later, access to the existing Datasec app's code base for phase 4.
5. A rule for one edge: may a user release held prints from the phone only after the printer-side proof (default:
   yes, only after it).

ANALYSIS B3063: DONE
