# DRAFTER REPORT: Seat S 152nd brief (cross-spawn and glob bump), 2026-12-01 16:58

## Commission facts found WRONG or overstated
- **C1. "cross-spawn 7.0.6 in the root tree and 14 standalone locks" is the hook's in-scope set, not the count.** JSON parse of all 47 locks at develop 013afdf5ed42 (full clone s-c56-base): 16 locks carry cross-spawn 7.0.6, all vulnerable. The 16th is `Blockchain/Dev/mobile/secuura-app/package-lock.json` (prod flag), outside leg 7 by KS-1981 (hook text, push.out lines 85 to 87). Source: census plus `.../2026-12-01_seatC-56th/push/real1/launch/push.out`.
- **C2. "glob 14.0.3 in anchoring and nft-certificate" omits the root lock.** The root lock holds two vulnerable copies (`node_modules/node-pg-migrate/node_modules/glob`, dev flag; `node_modules/rimraf/node_modules/glob`, prod flag). 4 rows in 3 locks. Leg 6 (root tree) is what sees them. Union to refresh = 17 locks (root, 14 standalone, anchoring, nft-certificate), 18 with mobile.
- **C3. The C 56th mail is not on disk under that name.** The mail text is `evidence/mail_status1.txt` in its record folder; the counts match the push.out which I read directly. The coordinator's later relay (05:55Z) is folded in as [C] fact 7a.
- **C4. "same legs passed on 29 Nov up to 22:42Z" is NOT ESTABLISHED by me**, and is explained by timing rather than a change: both advisories were published 2026-12-01 (01:39Z and 02:58Z). Fixed versions existed earlier: glob 14.0.6 on 2026-11-12, cross-spawn 7.1.0 on 2026-11-28.
- **C5. Severity wording:** glob is "medium" on GitHub, "moderate" in the hook's text; the commission's list is consistent with GitHub.
- **C6. Not wrong but material:** glob 14.0.3 is held by an `overrides` selector (`"glob@>=9.0.0 <=14.0.1": "^14.0.2"`, in root, anchoring, nft-certificate package.json), not by a declared range (rimraf declares ^11.0.0). Whether `npm update glob` moves it is NOT ESTABLISHED; brief makes it a dry-run question (STAMP Q7).
- **C7. Leg 6 "5 baselined" is a count of baseline entries, not of reported ones:** 6 distinct reported, 2 NEW, 1 baseline entry stale (GHSA-gcqx-w48m-w2h4). Predicted after: 4 distinct. Prediction, not measured.
- **C8. "Verify at develop tip 013afdf5ed42":** confirmed by ls-remote at 16:5x; nothing had moved.

## Could not establish
- Whether any ticket or PR for these advisories exists (no Linear or GitHub read); the seat searches in ITEM 0.
- Whether any shipped entry loads cross-spawn or glob (I measured only: 0 direct source imports of cross-spawn, glob, execa, foreground-child outside node_modules and dist, control 600 for express). My first grep attempt with escaped quotes returned control 0 and was discarded; the second used plain quoting.
- Whether `npm update glob --package-lock-only` moves override-held pins; any dry run (I did not run npm against any lock).
- Every Dockerfile base except mcp-server's (node:24-alpine); the weekly gauge; the date of the earlier "measure-first" ruling (the card text says "you ruled measure-then-rule", no date); the card secuura-wednesday-go-counts... (cited via the S 78th brief only).
- The advisories card concerned four OTHER advisories (nodemailer, morgan); I labelled it a pattern, not a ruling on these two, and did not license its baseline-on-cascade clause.
- Aside, not in the brief: mobile lock holds glob 13.0.0 and 10.5.0, which sit in GHSA-3g3m-2fjr-6pw4's range (>=9.0.0 <13.0.7); that lock is out of the legs' scope; unverified beyond the range read.
- Size: brief is about 36.6 KB (target about 35; the two grants rows are quoted whole). Scope words: none used outside the word "irreversible" in quoted standing text; no at-sign; no x-digit clock.

## Lean on each STAMP question
1. Model/launch clause: Sonnet 5.5, row C2; lean as drafted, subject to the gauge.
2. QA tier: lean tier 1 (S 78th precedent, 17 locks, a critical advisory), default as drafted.
3. Registry licence: lean yes, listed fetches only.
4. Mobile lock: lean leave untouched, name it in the PR body; a follow-up ticket is a judgment call, lean yes.
5. Ticket: lean seat files after licence, priority 1.
6. Targets: lean in-range newest (7.1.2, 14.0.7); 7.1.0 and 14.0.6 are the minimum fixed versions if Wednesday wants the smallest move (7.1.0 to 7.1.2 landed within 9 hours; I read no reason for it).
7. Glob fallback: lean STOP and ask; do not edit overrides without an answer.
8. Stale baseline row: per the coordinator's late message, default "propose, do not do without the licence"; lean that removal is worthwhile (it also stops the advisory line) but it is Wednesday's call.
9. Pane, OTHER_SEATS, ordering: as drafted.
