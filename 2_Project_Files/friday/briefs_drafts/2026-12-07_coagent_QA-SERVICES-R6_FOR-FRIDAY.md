OPEN CHOICES 6, CONFLICTS 8, UNVERIFIED 7

# QA-SERVICES-R6: for Friday (the drafter's notes; not for the check seat before its blind list)

Drafts: `2026-12-07_coagent_QA-SERVICES-R6_check_brief_DRAFT.md` and `2026-12-07_coagent_QA-SERVICES-R6_AFTER-BLIND_DRAFT.md` in this folder. The brief's first line points at the FINAL name `…_QA-SERVICES-R6_AFTER-BLIND.md` (no `_DRAFT`), as the R5 brief did; rename on issue or change that line. Code read at `b7182a39` by `git show` into the session scratchpad (`git cat-file -t` printed `commit`); nothing built or run; nothing fetched.

## OPEN CHOICES (slots)

**SLOT 1 (brief RULED 2): time.** (a) As R5: about 90 minutes as an aim, past 150 write what is left and go on, cut one named mutant if over. (b) Shorter for a short check: about 60 minutes as an aim, past 100 the same. (c) No time rule. Recommendation: (b), naming `m6a` as the one cut; R5 took about 26 minutes with four mutants (its verdict :316).

**SLOT 2 (brief RULED 3): what follows the verdict.** The owner's ruling ("One more short round, then a check of those lines") says nothing past the check. (a) "A sixth NO GO goes to the owner" (R5's form). (b) Any verdict goes to the owner with the merge round's question. (c) Friday decides at the verdict. Recommendation: (a).

**SLOT 3 (brief section 4, Suite): the whole suite.** (a) As R5: the whole suite once (about 3.5 minutes at R5, verdict :173). (b) Build, fmt, clippy, deny and only the three binaries round 6 touches (`sv_stranger_never_running`, `sv_one_stop_request`, `sv_relay_reaped`). Recommendation: (a): cheap, and `stop_ours` sits under nine callers; it is not a "full re-check" (no earlier mutants). If (b), drop the `--list` comparison and say so in section 4.

**SLOT 4 (AFTER-BLIND RULED 4): mutants.** Candidates in AFTER-BLIND section 4: `m6r` (page repeat arm → `pl`), `m6s` (`stop_ours` arm → row `m`), `m6e` (End arm → `pe`), `m6pc` (End arm Mac-only → `pep`), `m6a` (app-start guard → `sv_relay_reaped.rs:62`), `m6g` (no gen bump; read only, racy). (a) `m6r`, `m6s`, `m6e`: one per changed arm that has a row. (b) (a) + `m6pc` + `m6a`. (c) (b) + re-run R5's `mse` at H6 (the lane re-runs it under item 7; a check re-run makes it independent). Recommendation: (b). Never `m6g` as a run (a pass or a red would prove nothing). R5's standing rule kept: "Pass, or red elsewhere only: a finding"; a mutant not red as ruled is R6-C.

**SLOT 5 (AFTER-BLIND RULED 5): grading of the words (R6-W).** (a) As R5 (its RULED 3 and section 5): any sentence of section 4's words false at H6 is R6-W, NO GO; R5 graded `found`'s doc and four lane STATUS lines that way (verdict :272-273). (b) NO GO only for the owner's sentence (README:72, `mod.rs:11-13`, `state.rs:19-20`) and the doc/README lines round 6 changes; a false lane STATUS sentence is a Minor with its fix in place. Recommendation: your call. (a) keeps R5's line; (b) avoids a seventh round over a STATUS wording, which the owner's "short" may not want.

**SLOT 6 (AFTER-BLIND RULED 3): README:72 "never sent anything".** Your point (b): untrue as written. ADDENDUM-13's FILES allow README 47-49 only, and its item 6 says any other false sentence is `STOP Q12`, no reword. (a) Report only, not graded: R5's RULED 3 framed the one status request as the check itself; the check states it plainly under "For the owner", and a finding against the coordinator if the order left it standing. (b) Minor. (c) R6-W (NO GO). Recommendation: (a); under (c) the lane is failed for a sentence its order forbade it to touch.

## CONFLICTS
1. **The STATUS last line.** Your brief to me: "VERDICT GO SERVICES R6" or "VERDICT NO GO SERVICES R6" as STATUS's last line. R5's convention, which I followed as told: STATUS last line `VERDICT WRITTEN: <line 1>`, verdict line 1 `GO`, `GO WITH NOTES` or `NO GO` (R5 brief :15, :48, :55; R5's STATUS ends `VERDICT WRITTEN: NO GO`). R5 also has `GO WITH NOTES`, which your form lacks. If you want your form, change brief 0.2, section 6 and section 7 "Done".
2. **Main's sha.** R5 fixed `M=c2f59eb8…` (its `ls-remote`). The local remote-tracking `origin/main` now reads `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`, a descendant of `c2f59eb8` (`merge-base --is-ancestor` exit 0), with `merge-base` against `b7182a39` still `6358137` (B). So main may have moved; I wrote `{{MAIN}}` and kept B fixed.
3. **Row `pe` pins a running line.** ADDENDUM-13 item 5 orders `pe` to assert "line still `Running`" after End over a holder with no usable answer. `state.rs:99-100`: a running-kind line "may stand only while a fresh probe finds the daemon this app holds". At HEAD5 the line was also left (R5 verdict, its (b) table). Carried as attack A7, not ruled.
4. **The renewed watcher can start over a silent holder.** Order item 4(a) renews `watch_held(st.gen, pid, watch.is_none())`. For an adopted daemon (`watch` None) three misses call `died` (`mod.rs:978-983`), which refuses only when a program answers (`:910`) and starts a daemon (`:932`): against `mod.rs:13` "no answer → never started over it" and, arguably, the ruling. The second reader called it pre-existing (NOTE 4). Carried as A6.
5. **"A check of those lines" against R5's standing rules.** R5 ran the whole suite and kept its full NO GO set; the owner asked for a short check. I kept R5's form and put the suite in SLOT 3.
6. **README:72 against the order's FILES** (SLOT 6): your point (b) says the sentence is untrue; the order forbids its edit and makes a false sentence a STOP.
7. **Where mutants are named.** R5's brief named its mutants and their targets in section 3; your brief to me says name them only in the AFTER-BLIND. Followed yours: the brief says targets are one per mutant, named in the AFTER-BLIND; the seat writes each anchor from H6 in STATUS first.
8. **Reading lists.** R5's brief section 2 named only the orders. I added the order's second-reader file to brief section 2 and pointed the AFTER-BLIND at ADDENDUM-13's FOR-FRIDAY notes (headed "not for the lane seat"; the check seat is not the lane seat). Remove either if you do not want the check to see them.

## UNVERIFIED
- U1. H6, its diff and the lane's ADDENDUM-13 section: none existed. Every line number in the drafts is at `b7182a39`.
- U2. Whether main moved (conflict 2): local refs only; nothing fetched.
- U3. That `strip_named.py` (R5: `commands.rs`, `tray.rs`) handles `mod.rs`'s functions. Not opened.
- U4. Every mutant prediction (AFTER-BLIND section 4): by reading.
- U5. That `pe`/`pep`'s front (`StopFront::swap` to a path where nothing listens) gives `NoAnswer` to `probe`: reasoned from `sv_support/mod.rs:493-495` and `daemon.rs:423` (the second reader's FIX 1 says the same; not run).
- U6. The lane's four in-place corrections sit at STATUS_SERVICES.md lines 1384, 1439, 1440, 1461 now; they may move by READY (the AFTER-BLIND tells the seat to grep).
- U7. Socket path lengths of the new rows' scratch names.

## Placeholders (fill by program at READY)
- `{{HEAD}}`: H6, the full sha above `READY FOR QA SERVICES R6`. Brief: "Fixed" line and section 6 line 2; AFTER-BLIND: header paragraph.
- `{{MAIN}}`: `ls-remote origin main` at READY. Brief: "Fixed" line; AFTER-BLIND: section 6.
No `{{HEAD_SHORT}}` is used.

## Coordinator points carried (your three)
(a) known cost: AFTER-BLIND section 2 (a) and RULED 2 (accepted, not a section-5 reason; weighed and reported). (b) README:72: section 2 (b), RULED 3 = SLOT 6; the check reports whether round 6 changed it and what it says. (c) 7(c): section 2 (c), RULED 6, and brief section 6's NOT CHECKED line (say plainly whether run; no widening).

## What I read
**Whole:** the R5 check brief; the R5 AFTER-BLIND; ADDENDUM-13 (issued); its second-reader findings; ADDENDUM-13's FOR-FRIDAY; the R5 verdict (`gate_SERVICES_R5_verdict.md`); the lane STATUS from `## ADDENDUM-12 (fix round 5)` (:1348) to its end (:1518; ADDENDUM-13's section then held only its heading and one IN PROGRESS line, quoted nowhere).
**In part, at `b7182a39`:** `mod.rs` 8-16, 310-360, 415-432, 473-502, 617-705, 780-1104, 1105-1232, 1356-1545, 1548-1745; `tray.rs` 1-12, 53-86, 95-102, 150-180; `daemon.rs` 375-430; `state.rs` 15-22, 60-115; `session.rs` 36-45, 80-128; `README.md` 40-80, 94-118; the stranger test 1-60, 125-140, 440-500, 700-760; the stop test 280-329; `sv_support/mod.rs` 160-180, 325-340, 395-505; `sv_relay_reaped.rs` 55-66; lane brief section 7 (:271-272). R5 evidence: `scripts/` names, `runin.py`/`T.sh` path literals, `logs/list5.txt` (60 lines).
**Greps with controls:** `self.stop_ours(st)` 9 sites (control `fn stop_ours` 1); `set_line(` 39 lines in `mod.rs`; `.reload(` 0 in `src/` (control `.quit(` 1); `run(` in `src/`: 4 hits, none a call of `uninstall::run` (control: its definition found). One grep of mine (`\brun\(` with `git grep -E`) also missed the definition, so it was thrown away and redone with `-F`.
