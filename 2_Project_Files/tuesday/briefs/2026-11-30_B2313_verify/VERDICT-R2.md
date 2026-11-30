GATE B2313 R2: GO WITH FINDINGS on kit B2312

G1 reader, round 2 of 2, 2026-11-30 10:41-10:46 AEDT. I re-read the kit (151 lines), the email (173 lines) and the drafter report's ROUND 2 section, all whole. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s347/d2313/r2/`.

**Condition for GO:** Tuesday applies the text under R2-M1 below. It is two sentences in the email plus one line in the kit, and needs no tool change. Nothing else blocks.

## The round 1 findings: each one applied?

### B1: APPLIED
- **FOUND:** `d2312/seat-tools/ca2312.py` matches my `d2313/fix1/ca2312_fix.py` (`diff` rc 0, no output). Its sha256 is `0fa8fcf7…66bb`, the value pinned at kit line 29. The other five tool hashes are unchanged (kit lines 30-34 match `shasum`). Kit line 37 now explains the stand-in extension file.
- **TESTED:** `cp -Rc` of the tools into `r2/gate/`, then `python3 -I -B r2/gate/ca2312.py selftest r2/selftest-1 …`. All 12 PASS lines printed, then `SELFTEST: 12 of 12 PASS`, rc 0, at 10:43:21.

### M1 (timing): APPLIED
- Email line 1 now reads "today Mon 30 Nov". Email line 5 begins "Today at <TIME>". Kit lines 3, 14, 56, 63, 65, 116 and 148 are re-timed. The lane name `ca-ceremony-20261201` is kept, as I advised.

### M2 (detach on every stop): APPLIED
- Kit line 126 now says: on every STOP or timed-out wait after C2, `hdiutil detach`, then `test -e` rc 1, then NEXT.txt, with a plain-words fallback. R3a (line 94) detaches. Email lines 169 and 171 carry the `ls /Volumes` / `hdiutil detach` lines and the corrected "once it is closed".

### m1 to m5: APPLIED
- **m1:** the deprecation WARNING is explained (email lines 66 and 73).
- **m2:** each of the three wait lines has the 15-minute Control-C rule (email lines 99, 124 and 137), and line 7 now says the roles "stay on until step 10".
- **m3:** R1 (kit line 91) now matches email line 74. But see R2-M1: the fix as I wrote it in round 1 left Kam with no way to signal the agent.
- **m4:** kit line 7 is corrected. K8 and email line 116 now query `keyOps`, and C6 STOPs if `sign` is absent.
- **m5:** R3a is added (kit line 94).

### m6
- Stated in the HOLDS (line 129) and in FOR TUESDAY (line 119).

## New findings (what the edits broke)

### R2-M1 (Major): the passphrase-typo path is a dead end
This comes from my own m3 fix text.
- **FOUND:**
  - Email line 74 tells Kam to "Wait until the agent's message says the old image is set aside (paste `cat "$X/NEXT.txt"`)".
  - Kit R1 (line 91) has the seat `mv` the image and write that message.
  - But nothing tells the seat that step 4 was refused. C1 (line 69) only watches for `<vol>` to be mounted. Until its T+30 deadline, a refused attach looks exactly like a slow one.
  - Meanwhile NEXT.txt keeps saying "Agent: ready. Start at step 1." Kam's wait has no 15-minute rule, so he waits with nothing to tell him what to do.
- **TESTED:** read only. I traced every write to NEXT.txt in kit lines 54, 63, 74, 78, 80, 91 and 126. None of them is triggered by a refused attach.
- **FIX:**
  - **Email line 74, replace the text from "Do not guess." to the end of that paragraph with:**

    Do not guess. Paste
    `touch "$X/passphrase-refused"`
    then paste
    `until grep -q -E 'set aside|STOPPED' "$X/NEXT.txt"; do sleep 5; done; cat "$X/NEXT.txt"`
    You should see `Agent: the old image is set aside. Do step 3 again.` Then do step 3 and step 4 again. You keep the permissions; step 10 still ends the hour. If nothing appears within 5 minutes, press Control and C together and go to "If something goes wrong". If step 4 refuses a second time, go to "If something goes wrong".

  - **Kit C1 (line 69), append:** `C1 also watches <x>/passphrase-refused: when it exists and hdiutil info does not list <img>, do R1 once, then mv the marker to <lane>/_quarantine/passphrase-refused-1; a second marker or the T+30 deadline is a STOP (NEXT.txt: step 10).`
  - **Kit R1 (line 91):** change "you `mv '<img>'`" to "on the marker `<x>/passphrase-refused` (C1), you `mv '<img>'`".
  - **Kit CHAIN INPUTS:** add the row `| R1 | <x>/passphrase-refused | his step 4 line |`.

### R2-m1 (Minor): R3a asks the seat for something it cannot get
- **FOUND:** R3a (kit line 94) says "you record his error (he pastes it to the board; Tuesday relays)". The seat cannot receive anything mid-run. It actually learns of the failure only through C6's T+50 timeout.
- **FIX:** `R3a K7 itself refused: C6's wait times out (T+50); you STOP by line 126 (detach, then NEXT.txt step 10); his error text reaches Tuesday on the board, not you.`

### R2-i1 (Info): stale lines, harmless
- Kit line 11 still says "(the drafter never ran the helper)".
- The drafter report's round 1 lists under "NOT measured" are superseded by its ROUND 2 header.
- The premises table still says "AZ-CA Tue 1 Dec".
- FOR RECORDS (line 113) names the lane's missing B-number, but not its date, which now differs from the ceremony date.

### R2-i2 (Info): order and cross-references checked
- Email steps 1-12 run in order, and the recovery block is numbered 1-5.
- Each wait line greps for a word that only the intended NEXT.txt text holds: "step 7", "step 9", "step 10" or "STOPPED". The STOPPED texts in lines 54 and 126 contain both "step 10" and "STOPPED".
- K1-K12 and C0-C11 are consistent across the table and the CHAIN INPUTS table.
- The R1-R6 and R3a references resolve. The C7 retry folder `leaf-2` is named in line 126.
- In the email, the only names remain "Tuesday" and "the board".

## Fences
- READ-ONLY except the scratch folder `r2/` and this file.
- No `az`, no keychain, no mail, no board, no git verb, no delete this round.
