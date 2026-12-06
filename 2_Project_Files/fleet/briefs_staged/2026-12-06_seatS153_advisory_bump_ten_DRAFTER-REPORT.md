# DRAFTER REPORT: Seat S 153rd brief (ten-advisory bump), 2026-12-06 14:16

## Commission facts found WRONG, overstated or unverifiable
- **C1. "ONE lock-only bump PR that makes legs 6 and 7 pass" cannot be met by lock-only edits.** GHSA-c6wh-w8c3-cv3g (glob <= 14.0.5, patched 14.0.6) hits glob **7.2.3** (root dev, services/governance dev, services/originate dev). The highest 7.x on the registry is 7.2.3 (`npm view glob versions`, read 2026-12-06), so no patched 7.x exists; the parents (`@jest/reporters`, `jest-config`, `jest-runtime` `^7.1.3`, `test-exclude` `^7.1.4`, `rimraf` 2.7.1 `^7.1.3`) cannot move inside range. Lock-only clears 9 of 10 ids. Predicted: legs 6 and 7 each still FAIL on that one id. It needs an override edit (package.json, plus a suite risk), a jest major move, or a baseline row (Kam's word). Answers Wednesday's carried item (1).
- **C2. "11.0.3 pinned by the root override" is wrong.** Every one of the 17 package.json files carries `"minimatch": "^11.0.1"` (a range); the lock holds 11.0.3 inside it. No override edit is needed for a lock-only move, so KS-2398 (override as a whole) is not touched by the bump; the brief says Refs, not close.
- **C3. "minimatch patched 11.0.7" is not enough.** GHSA-c859 (<= 11.0.7) and GHSA-hqmv (11.0.3 to 11.0.7) are patched only at **11.0.8**; a further LOW GHSA-3924 (11.0.6 to 11.0.9) is patched at 11.0.10, which is `latest` and has no advisory (`gh api advisories?affects=minimatch@11.0.10`, 0). Target 11.0.10, floor 11.0.8.
- **C4. minimatch moves TWO entries per lock, not one.** 11.0.5 and later require `@isaacs/nonrecursive-glob-match ^1.1.0`; locks hold 1.0.3 (root and anchoring read). Predicted numstat is 3 3 for each of two entries (prediction; dry run decides).
- **C5. dompurify needs 3.5.0 (a minor move from 3.4.x)** for GHSA-hrxw (< 3.5.0), not 3.4.18 (that fixes only qm7q). Inside issuer's `^3.4.13`. Answers Wednesday's carried item (2): terser fix 5.51.3 (inside `^5.49.0`), dompurify 3.5.0 (3.5.1 is latest, clean).
- **C6. The ten are not all in the commission's lock counts.** The root lock also holds dompurify 3.4.17, ws **7.5.11** (not 7.5.13), http-proxy-middleware 2.0.10, terser 5.49.0 and glob 7.2.3 (leg 6 reports all ten). terser is in four locks (admin, issuer, verifier, root), not issuer alone. Union = 17 locks (all are among the 17 minimatch locks). Census matches Seat C 58th's `advisories_table_c58.txt` for legs 7's 16-lock figures.
- **C7. The glob 14.0.7 "just installed" does not hit** (the feed returns nothing for glob@14.0.7); the commission already said so. The `glob` hit is only 7.2.3, in three locks, all dev.
- **C8. Brief size 43.9 KB against the 35 KB target**, mainly the two grants rows quoted whole and the ten-row table.
- **C9. Grants.** The two rows S 152nd quoted (lines 19 and 30) end tonight; the open re-ask card `secuura-grants-reask-after-stop-1206` defaults to c (lapse). The rows the commission names (line 87 open-ended; line 12 ends Mon 14 Dec) stand today. The brief says so and says the seat exercises neither.
- **C10. Ruled advisory cards.** The commission named the measure-then-bump pattern; I found two instances: `secuura-four-advisories-ruled-after-measurement` = bump (2026-09-09) and `secuura-five-new-advisories-block-every-push-0929` = a bump (2026-09-29). Both were about other advisories; labelled pattern, not ruling.
- **C11. Mobile lock.** Not audited by leg 7 (KS-1981), but the census shows many vulnerable rows there (minimatch 9.0.5 and 10.1.1, terser 5.44.1, ws 7.5.10 x4 / 6.2.3 x2 / 8.19.0, glob 7.2.3 x3 / 10.5.0 / 13.0.0). Whether each feed id applies to those rows is not established. Left out of scope.

## Could not establish
- Whether any shipped entry loads minimatch, dompurify, ws, http-proxy-middleware or terser (not grepped; the seat measures; gate 433 had 0 imports of glob/rimraf/cross-spawn/execa/foreground-child).
- Whether glob 14's CommonJS export still works with `test-exclude` 6.0.0 (`promisify(require('glob'))`, line 5, read in an installed copy); I read no glob 14 code. Whether any jest major avoids glob <= 14.0.5: not measured.
- Any dry run of `npm update` (I ran no npm against any lock); the landed versions are predictions from the registry and ranges.
- Whether a ticket or PR for these ids exists (no Linear or GitHub read); KS-2398's content (named by Wednesday, not read).
- The weekly gauge; other live seats; whether the hook's low-severity filter is a threshold (inferred from GHSA-3924 being unreported).
- The brief's own caveat: the Blockchain `ls-remote` read went through the checkout's own config; develop = 1d4c4cfe78f30fcca7f1da65f9a20cd3368deebd (matches Wednesday's).

## Lean on each STAMP question
1 default (Sonnet, C2). 2 tier 1. 3 licence only as listed. 4 mobile untouched, follow-up ticket lean yes. 5 seat files after ANSWER. 6 verb's pick in range. 7 lean: card Kam on glob 7.2.3 now, in parallel; do not wait to build the nine. 8 propose only. 9 default.
