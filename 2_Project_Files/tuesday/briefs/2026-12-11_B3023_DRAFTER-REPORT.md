# DRAFTER REPORT B3023 (kit X452, OXPd_2 Lane G docs and registers)

## Progress
- Fri 11 Dec 2026 05:38:23 AEDT: started. Kit path checked: does not exist, so drafting proceeds.
- Fri 11 Dec 2026 05:40:23 AEDT: phase 1 (read templates X410 kit/.measured/report, verdict B2942, sweep row 9, items 374/459/476 at BACKLOG; main by GET 3eba0c4c) done. Found: R445's Minors fixed by the later pointer pass (pre-1209c, 21:39 12-09); 374 is not a docs change (no caller yet); live 02 = 1543 lines.
- Fri 11 Dec 2026 05:43:09 AEDT: phase 2 (source lines re-read at 3eba0c4c by tarball GET; frozen texts T372/T757/T1321/TLOG drafted; prototype built 1545 lines, checker PASS with 3 planted controls failing; words.py clean, control 13/13; seat-id 0, control 1) done. Next: kit, .measured.
- Fri 11 Dec 2026 05:46:33 AEDT: phase 3 (kit written 10044 B; .measured 8 of 8, stamp_check rc 0) done. Next: report body.

STARTABLE: YES (scope narrowed: item 374 dropped and the Mailflow README is not touched; read D1 before stamping)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3023A_SEAT-X452_oxpd-lane-g-docs.md` (10044 B, 7 Stamp slots `____`, last line `READ-WHOLE-BY-TUESDAY: ____`). Sidecar `.measured`: 8 claims, 8 measured; `stamp_check.py <kit>` rc 0, launch mode and stamp mode (STAMP_CHECK_REPO = a GET tarball of 3eba0c4c).
- **Read list by `wc -c`: 22210 B** (kit 10044 + `<project>/CLAUDE.md` 12166), under the 60 KB cap. 02 is read by line only.
- The kit changes 02 only: lines 366 (a move), 372, 502 (one `.`), 757 and 1321 (frozen inserts), plus a two-line change-log entry (1543 -> 1545 lines). It then makes Word and PDF of 02 again by the last documents seat's recipe. It uses no git verb, writes no repo file and does not push.
- **D1: item 374 is dropped.** The sentence is true at main, and the item itself says the fix belongs to the change that first wires a caller. So there is no Mailflow README edit, and there is nothing to push.

## Main
`gh api -X GET repos/datasecau/OXPd_2/commits/main` (GH_CONFIG_DIR passed by path) at 05:38:46 AEDT printed `3eba0c4c7dbc17771b6566f575e94d888d457dd9 2026-12-10T14:26:29Z Release guard: ... (#294)`, the same commit Tuesday read. Tree by GET: 1217 blobs, truncated False. All source reads below come from `gh api -X GET repos/datasecau/OXPd_2/tarball/3eba0c4c...`, which I extracted into my scratchpad.

## Items, re-read at source (`<project>/BACKLOG.md`. It is NOT in the repo: `git ls-files` lists no BACKLOG.md, so I read the file at the project root, read-only)
- **459** (:3639, open): "Design document 02: line 502 runs on with no stop before " Read with section 12.6", and row C3's note wraps in the PDF's narrowest column". Fix shape (:3643): "a `.` or `,` (never a `;`) before " Read with section 12.6" at line 502; row C3's note given a wider column, or moved out of the narrow cell, in the PDF build". IN. The kit takes the second option, "moved out of the narrow cell": the note moves into the same row's "Responsibility" cell, right after the sentence it supersedes. It moves within the line, so no line count changes.
- **476** (:3781, open): "Design document 02 drifts from the code: the panel front end's row says "not cookies" and the phone-side sign-in reads "not built"". Its Where adds line 757 (SEC-02). Fix shape (:3785): "line 372 names the panel cookie and what it carries; line 1321 records the phone sign-in as built and under test; line 757 records the link transaction as single-use and short-lived and the session as not device-bound (item 474)". IN, with all three lines.
- **374** (:2952, open): "Mailflow README (seen at pull request 205, C-314): its Limits sentence that no project under src/ calls the reconcile yet goes stale the day a caller wires it". DROPPED (D1). Its Why deferred: "true now; owed to the change that first calls the reconcile from a project under src/ ... this item stays open until it lands". Evidence at 3eba0c4c:
  - `/usr/bin/grep -rn -F ReconcileSendAsync src` hits only `src/Datasec.Suite.Mailflow/` (MailComposer.cs:14,26,108,144; MailDraft.cs:163; MailComposeException.cs:21,28,46; MailSendReconciled.cs:3; README.md:9,100,122,162).
  - Positive control: `SendAsync` is named in 40 src files, including `src/Datasec.Suite.Server/Panel/MailflowRoutes.cs:253` (`composer.SendAsync(...)`). `Reconcile` appears 0 times in Server and Panel.
  - The sentence now sits at README.md:162-163 (the item says line 150).
- **"Mailflow/README.md" resolved:** `src/Datasec.Suite.Mailflow/README.md`, blob `b4f943b6176a30e1b1561b90b95bc5ceb7422e39`. Round trip: `git hash-object` of the GET copy = b4f943b6176a. `src/Datasec.Suite.Panel/Apps/Mailflow/README.md` (e570f270) also exists. The sweep did not mean it, because 374 names `src/Datasec.Suite.Mailflow/README.md`.

## Gate verdict B2942's two Minors (R445): FIXED, so they are not candidates
- After R445 (records), seat X412 (kit B2947A, items 452 and 453) wrote the pointers. `diff <D>/02_architecture.pre-1209c.md <D>/02_architecture.md` shows changed lines 366, 502, 881, 1466 and 1474, plus the appended 1542-1543 entry "Pointers of 2026-12-09 (owed items 452 and 453)".
  - Minor 1 (502/881/1466/1474 corrected only by 1541): each line now points to 12.6 and 1541.
  - Minor 2 (366 row C3 "agent side ... not built"): 366 now carries "**Superseded 2026-12-09 (owed item 453):** ... the authentication and OXPd 1.9 action agent routes are wired into the host ...".
- X412's own leftovers became item 459, which this kit takes.
- No other candidate in 02 was found in what I read.

## Template
- The commission names X410. The live 02, however, is X412's output (`.md` 2a7cb403 / `.docx` e603e0d2 / `.pdf` eba777d4 = X412 STATUS WRITES). So the kit uses X410's shape (frozen texts, the check program, `.pre-<date>` copies, temp + `os.replace`, the render rule) with X412's lane tools (`<project>/.tools/b2947a-x412`: docx02.py and style_r379.html have the same shas as X410's S6; render_x412.py f10bb558...dc3a).
- The new pre-copy suffix is `.pre-1211` (0 such files in `<D>`).
- Push rule: none applies. The project CLAUDE.md says seats push a branch only, and Lane G now has no repo file.
- The OXPD2-55 attach (X412 did one) is left to records: the kit says `jira none` and FOR RECORDS.

## Frozen texts: source lines re-read at main 3eba0c4c (tarball GET)
- T372: `PanelSessions.cs:15` "found by its id, which the panel's browser sends back as the cookie"; `:16` "Each entry holds its id (32 random bytes, base64url, 43 characters)"; `:30` `IdleTimeout = TimeSpan.FromMinutes(3)`; `:33` `CookieName = "__Host-dspanel"`; `PanelRoutes.cs:59` `CookieAttributes = "; Path=/; Secure; HttpOnly; SameSite=Strict"` (the same attributes are at `Oxpd1/PanelSignIn.cs:222` and `Oxpd1/PanelPhoneSignIn.cs:520`). "Host-only" is from the `__Host-` prefix and the `:32` summary "host-only by its prefix (no Domain, Path=/, Secure)".
- T757:
  - `PhoneLink.cs:36-38` "The link is <LinkBytes> random bytes ... live for <LinkLife> from its start and spent ONCE, by <TrySpend> (the phone's Sign in POST)"; `:52` `LinkBytes = 16`; `:70` `LinkLife = TimeSpan.FromMinutes(5)`.
  - `PanelSessions.cs:84` `Find(string? cookie)` and `:94` `_sessions.TryGetValue(cookie, ...)`: the session is found by the id alone. No device argument is compared in Find (`:84-100`).
  - The phone path ends in a panel session: `Oxpd1/PanelPhoneSignIn.cs:826` sets `PanelSessions.CookieName`.
  - "works from any client that reaches the host" is item 474's DERIVED reading, and the text attributes it to item 474.
- T1321:
  - `Server/README.md:33` "The phone entry, the target of a second home-screen button ... starts the phone sign-in by a one-time link".
  - `PhoneLink.cs:13` "the phone is at Microsoft and the callback is awaited"; `:41-44` "one number ... for the phone and two distinct decoys ... for the printer. ONE pick".
  - `ServerHost.cs:207` `MapPost(PanelPhoneSignInRoutes.EntryPath`, `:211-218` the hub phone and phone link routes (`:208-210` are other routes, so the text cites `:207`, `:211-218`).
  - "device tests on the M577 began on 2026-12-10 and are not closed" is RELAYED from BACKLOG item 482 (:the device test sessions of 2026-12-10, open). It is not a code claim.
- A program (`needles.py`) checked the 14 needles the kit lists: PASS 14 of 14. Planted control (one needle changed): 13 of 14. My first run had one needle on the wrong line (:15 for :16). I corrected it, and the kit cites `:15-16`.

## Frozen texts tested at drafting
- `words.py --control` (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-d/words.py`): `CONTROL FIRED: 13 of 13`. `words.py` T372 T757 T1321 TLOG: `WORDS: clean (4 files)`, rc 0. TLOG was shortened later and re-run: `clean (1 files)`.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over the four texts: 0. Control (with `_X452_` prepended): 1.
- Each kit block equals its prototype file (program, 4 of 4 EQUAL).
- The prototype build of the new 02 at WRITE-DATE 2026-12-11: 1545 lines, 423065 B, sha256 f9397a8fb52cbad5e89238f45da69a9276c45ebac73b1ad314514c2295649fb9 (in the kit, Step 4). The check program printed:
  - changed lines [366, 372, 502, 757, 1321];
  - spans 504/1/548/553 B (first version) and 366 a 347 B move;
  - added bytes ASCII only;
  - seat id 0;
  - `CHECK PASS`.
- Planted controls: a byte cut from line 15, a non-ASCII byte, and `X452` in the entry. Each printed `CHECK FAIL 1`.
- I did not render. Whether the moved note stops wrapping in the PDF is UNMEASURED, and the seat measures it (Q3).

## Questions for Tuesday (each with a default)
- Q-A (D1): drop item 374 from Lane G. Default: yes. If no, the only safe edit is to date the sentence ("At main <sha>, no project ..."). That edit puts a repo file and a pushed branch into a docs lane.
- Q-B: row C3's fix is a move inside line 366, not a renderer or style change. Default: yes. A wider column would need a style_r379.html change, which is outside the owned paths.
- Q-C: lines 366 and 502 break the prefix-only habit of the last passes: the item's fix shape forces a mid-line `.` and a move. Default: accept. The check proves the old line is recoverable (old = new minus one span, or with the span moved back).
- Kit Q1 to Q3 have defaults of (a).

## Partition
Owned: `M` of `<D>/02_architecture.{md,docx,pdf}`, the new `.pre-1211` copies, the lane, and the seat's Briefs files. The Mailflow README is not owned (a STOP). X451, X450, X449 and R454 own nothing in `<D>`. Lane G owns no repo path and never edits BACKLOG.md.

## Outside the fences
- GitHub: GET only (commits/main, trees, contents raw, tarball, commits?path=, pulls list), with the OXPd_2 GH_CONFIG_DIR passed by path.
- I ran no `cd`. The only git verbs were read-only: `ls-files`, `log -1`, `status -sb` on the clone, and `hash-object` on scratch files.
- I opened nothing under `4_Credentials` or `3_Access_Keys`.
- Writes: this report, the kit and its `.measured`. Scratch: `/private/tmp/claude-501/s/381380364079/scratchpad/b3023/`.
- Fri 11 Dec 2026 05:47:22 AEDT: phase 4 (report body) done.
DRAFTER B3023: DONE
