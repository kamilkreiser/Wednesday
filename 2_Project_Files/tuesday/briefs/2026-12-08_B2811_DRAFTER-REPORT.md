STARTABLE: YES: kit `2026-12-08_B2811_SEAT-X352_oxpd2-printer-display-name.md` (lane L1, printer display name and location; 2 owned paths, shared with X350's 7: none, control FIRED).

# B2811 drafter report (Tuesday s482, 2026-12-08, drafting 14:27 to 14:37 AEDT by `date`)

## BLUF
Design note `2026-12-08_B2811_ROW3-SIGNIN-DESIGN.md` gives row 3 end to end with the printer-side match built in, the fallback, custody, screens, reachability, lanes and the row-5 measurement plan. The first lane (L1) is disjoint from X350 and is kitted; the screen lane (L2) is disjoint but lands only after his screen approval; the server lane (L3) waits for X350 (shares `ServerHost.cs` and `Server/README.md`).

## Items (one line each, with evidence)
1. Row 3 flow: press makes a `Linked` entry with no Microsoft call (today's start calls device code at `PanelPhoneSignIn.cs:91`); 22-character 128-bit link, 5 min, spent by the phone's Sign in POST (not the GET); `EntraSignIn.Begin` PKCE S256 (`EntraSignIn.cs:110`), `prompt=login` kept (`:111`); callback gains a third table between panel (`PanelSignIn.cs:335`) and agent; note section 1.
2. Printer-side match: phone shows N (10-99), printer 3 choices, one try; a wrong tap ends the entry with the code UNREDEEMED (D1: redeem after the match); note 1.1 step 6.
3. Who can call each route: table in note 1.2 (7 routes).
4. CSP catch: `form-action 'self'` on every page (`PanelFrame.cs:39`) can block the Sign-in POST's 303 to Microsoft; the phone page needs its own CSP (DERIVED, UNMEASURED in Safari).
5. Fallback: device code OFF by default behind a new host setting; typed code never beside the QR; reasons in note section 2.
6. Custody: inside the 1204 ruling option c; no token before a right tap (note section 3).
7. Screens: P1-P3 printer, M1-M4 phone, described for a PDF; approval gates L2's landing (note section 4).
8. Reachability: lab needs lab Wi-Fi, certificate tap-through or lab root, relay, redirect URI, the LAB TEST USER (X348 F1); client needs a public name and a publicly trusted certificate (note section 5).
9. Lanes: `d2811/disjoint2811.py` -> L1 none, L2 none, L3 `ServerHost.cs` + `Server/README.md` shared (note section 6).
10. Row 5: four measurements on an OXPd 2 panel, device UNMEASURED; card 1125 stays parked (note section 7).

## Facts re-measured (instruments)
- Main `a6245b77` by GET 14:27, 0 open PRs; X350 not yet pushed (`matching-refs/heads/b2808` 0, control `heads/main` 1). 16 of 16 fetched blobs hash-equal the tree.
- X350 owned list read from `d2808/kit-tools/owned_x350.txt` (7 rows).
- Cards read by `decision_queue.sh show <id>` into scratch, id hit 1 each: token-custody-1204 (c), p4-confirm-1127 (a), passkey-route-1125 (c), phone-signin-v2-design-1207 (a).
- Kit: `stamp_check.py` 14 claims, 14 measured, rc 0; `mutants_c3.py --list` rc 0 (`LIST: 5 mutants, 1 suites, 2 cells`); every mutant OLD text occurs once in the AFTER file; a Python prototype of the display text rule refuses the six N04 values and keeps the eight N18 values; control: the rule without Format lets the two Format rows through (FIRED). `words.py` on the commit message: clean; `--control` 13 of 13.
- Toolchain: `<project>/.tools/dotnet/dotnet --version` 10.0.404.

## Chain inputs (rule 4)
| Step | Inputs | Made by |
|---|---|---|
| 1 | `<src>` (9 files), clone | drafter / Step 1 |
| 2 | `cells_x352.txt`, clone at BASE | drafter / Step 1 |
| 3 | `<aft>/PanelDevices.cs`, Step 2's tests | drafter / Step 2 |
| 4 | `mutants_x352_frozen.json`, Step 3's tree | drafter / Step 3 |
| 5-7 | Step 3's tree, `commit-message-x352.txt` | Step 3 / drafter |

## S6 for Tuesday (sha256, `d2811/tools_sha256.txt`)
cells_x352.txt 2cdec10d5d4d5a840c7d9c3622722954ea50ad0031827fa66100e48198901e59; clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x352.txt cdcf9967ef4677ceb0f886989521fb79014dbe133980636c9540a45e399a62cb; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; mutants_x352_frozen.json 86bf39b5e780aff9b748f3c339406058b76f6f082ce4a307bc6c7fbb34a16c74; owned_x352.txt 273fad4d61e311aeead2d3528db70092715c867393a1e112ca332288d5b202f4; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea; after/PanelDevices.cs 0946cdeb3375f70f3db9ddf8b6e79610db3caab41efd4a93840ce1b859400a29. The five copied tools equal d2808's byte for byte (sha compared).

## Needs Kam
- Screen approval (printer P1-P3, phone M1-M4), drawn as a PDF, before L2 lands.
- Q1 number of choices: 3 (1-in-3 blind guess, as asked) / 6 / typed 2 digits. Default 3, the odds written on the card.
- Q4 lab certificate on his phone: tap-through (default) or install the lab root.
- Nothing signature-class in L1. L3 (new public routes and a token path) wants a second independent check round at its gate.

## Questions for Tuesday (defaults)
Q2 link life 5 min. Q3 fallback setting OFF. Q5 redeem after the match. KQ1-KQ4 in the kit: (a) each. Seat id X352 is the drafter's proposal (no `x352` name in either briefs folder; control `x351` 3).

## UNMEASURED
Safari's handling of `form-action` on the 303; the auth code's life at Microsoft; the app's registered redirect URI; X351's answer (still watching at 14:31); OXPd 2 panel browser, Bluetooth and device models; QR version on `QrCode.cs`; whether the v2 restyle lane has landed.

## Never run / outside the fences
No build, compile or test (the AFTER file was never compiled; Step 3 compiles it). No HTTP to the test server, the relay, Microsoft or any hosted host; GitHub by GET only, including three code-search GETs. No az, printer or device code. Read-only reads inside the OXPd project: three STATUS files (X348, X350, X351 tails) and `CLAUDE.md`. Writes: this report, the note, the kit and its `.measured` sidecar, and files under `fleet/state/s482/d2811/`.
