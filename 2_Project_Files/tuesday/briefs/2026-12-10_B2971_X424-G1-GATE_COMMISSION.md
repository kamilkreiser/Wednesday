# B2971 — G1 gate commission for X424 (kit B2970A): OXPd phone sign-in number match posts its pick in a hidden field

From Tuesday s527, 2026-12-10. Two in-session Opus readers (claude-opus-5-5): **B2971A whole-lane reader** and **B2971B adversarial reader**. Both die with s527: RE-COMMISSION any whose VERDICT file is absent.

## Under review
- Branch `b2970a/x424-oxpd-phone-number-match-pick` of `datasecau/OXPd_2`, ONE commit `daaead9c3c4372a07c60998757244ad7dc7210c9`, one parent `dd17b4cfde656f1f877d55996573fdb374fb3844` (main). No PR yet.
- Kit: `2_Project_Files/tuesday/briefs/2026-12-10_B2970A_SEAT-X424_oxpd-phone-number-match-pick.md` (stamped). Seat STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-10_B2970A_X424_STATUS.md` (the seat's claims: RELAYED until you check them). Diagnosis: `2_Project_Files/tuesday/briefs/2026-12-10_B2969_NUMBER-MATCH-DIAGNOSIS.md`.
- The seat's lane (read-only): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2970a-x424/` (clone at the commit, logs, hosted job logs).

## Why it matters
The product owner tapped the right number twice on the real printer today and was refused. This commit is the fix his next retest depends on. It is a sign-in path: G1.

## Each reader
Read the kit whole, the diff whole (`git -C <lane>/clone show daaead9c` — read only; never checkout/switch/commit/push in it; or `gh api` with `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`), and the seat's STATUS whole. Verify at source: owned paths exactly the kit's six; one commit, one parent; hosted run 48450368175 jobs all success with `total: 6189`, `failed: 0` and RULES 1211 by job logs (`gh run view --log` needs `--allow-escape-sequences`); open code-scanning alerts on the branch ref.
- **B2971A (whole lane):** does the product change do what the kit froze (each number its own POST form, hidden `pick` = place 0/1/2, nameless button; `.ps-pick` inline; PanelAssets untouched)? Do P14 and M13 truly model a browser after the frame script runs (disabled submitter excluded; only hidden inputs sent), or could they pass on a page that would still fail on the device? Do the rewritten P08/P11/C26 keep their strength? Are the doc lines accurate? Landing text: a PR title and body draft (plain, no seat ids or B-numbers).
- **B2971B (adversarial):** try to break it. Can a tap now send the NUMBER instead of the place, or a place outside 0-2, or two picks? Does a second tap on another number change the outcome (the kit records Q2 a: a 403 on the second POST)? Any way the hidden field lets a client choose a place without seeing the page (it could before too: say whether the risk changed)? CSRF/binder: does each new form still carry whatever token/cookie the old single form relied on (compare the old and new markup: a hidden field the old form held and the new forms lack would be a Blocker)? HTML injection via the numbers? Layout on the M577 panel (three inline forms) — anything that could wrap or hide a number?

## Output
Each writes `2_Project_Files/tuesday/briefs/2026-12-10_B2971_verify/VERDICT-X424-<A|B>.md`: findings as Blocker / Major / Minor / Info, each with file:line at daaead9c and MEASURED/DERIVED; last line `VERDICT B2971<A|B>: GO` or `VERDICT B2971<A|B>: NO GO <n> Blocker/Major`.

## Holds
Read-only everywhere except your one verdict file. No PR, merge, push, branch, comment, Azure, printer or message to anyone. Never cd; never write in `/Volumes/Datasec_DEV/!CODING/`. No secret printed or saved.
