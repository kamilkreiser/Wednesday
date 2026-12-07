#!/usr/bin/env python3
"""mk_qa_pair_restart.py: make the FINAL QA-PAIR-RESTART check pair from the two drafts.

Written by the Friday seat that booted 2026-12-07 18:06 (General/Claude to Claude, lane PAIR-RESTART).
UNPROVEN until its first real run is read by hand.

usage:
  mk_qa_pair_restart.py --preview <out-dir>     writes both files with <HEAD> left in (for a second reader)
  mk_qa_pair_restart.py <40-hex head>           asserts `git ls-remote origin pair-restart` prints that sha,
                                                fills every <HEAD>, writes the two final files beside the drafts

Every edit is an exact text that must occur ONCE in its draft, or the program stops and writes nothing.
It refuses to overwrite an existing final file.
"""
import os
import re
import subprocess
import sys

BD = os.path.dirname(os.path.abspath(__file__))
REPO = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files"
P = "2026-12-07_coagent_QA-PAIR-RESTART_"
BRIEF_DRAFT = os.path.join(BD, P + "check_brief_DRAFT.md")
AB_DRAFT = os.path.join(BD, P + "AFTER-BLIND_DRAFT.md")
BRIEF_NAME = P + "check_brief.md"
AB_NAME = P + "AFTER-BLIND.md"

BRIEF_EDITS = [
    ("2026-12-07. DRAFT. READ WHOLE FIRST.", "2026-12-07. READ WHOLE FIRST."),
    ("the lane's brief, and every `<bd>/2026-12-07_coagent_PAIR-RESTART_ADDENDUM*` file present when you start.",
     "the lane's brief, and `<bd>/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-1_question-A-ruled.md`. "
     "A second addendum to the lane exists (`…PAIR-RESTART_ADDENDUM-2…`): it is NOT read in the blind part; "
     "AFTER-BLIND opens it."),
    ("any other `<bd>/*PAIR-RESTART*` file (drafts and reads of the order)",
     "any other `<bd>/*PAIR-RESTART*` file (drafts and reads of the order, the lane's ADDENDUM-2)"),
    ("## RULED BY THE COORDINATOR\n",
     "## RULED BY THE COORDINATOR\n"
     "Process only; substance is in AFTER-BLIND.\n"
     "1. An answer to you is a `<bd>/2026-12-07_coagent_QA-PAIR-RESTART_ADDENDUM*` file named at your prompt. "
     "It may be read at once, the blind part included.\n"
     "2. The lane's ADDENDUM-2 stays closed until your blind list is in STATUS; open it with AFTER-BLIND.\n"
     "3. The logs stay in `Q`, and `/private/tmp` can be cleared: the verdict quotes every line it rests on.\n"
     "4. An offline build that stops for a crate the copied registry lacks is `STOP Q-REG: …?`, never a fetch.\n"
     "5. Section 3's sentence on where unit tests write is a containment rule and stays.\n"
     "6. On NO GO, say in the verdict whether its fix list is one short round (a NO GO at the re-check after that round goes to the owner).\n"),
]

BRIEF_EDITS += [
    ("- After a compaction: re-read this file, every addendum, your STATUS (after the blind part, AFTER-BLIND too); say so.",
     "- After a compaction: re-read this file, the ORDER (R2 and ADDENDUM-1), every `…QA-PAIR-RESTART_ADDENDUM*` named at "
     "your prompt, and your STATUS; only after the blind list is in STATUS also AFTER-BLIND and the lane's ADDENDUM-2; say so."),
    ("`log --format='%h %p %ci %s' BASE..<HEAD>`",
     "`log --format='%h %p %ci' BASE..<HEAD>` (subjects are read with the commit bodies, after the blind part)"),
    ("the lane STATUS; commit bodies.", "the lane STATUS; commit subjects and bodies."),
    ("(A-7) a frame sent by the PC after a failed write at the mark;",
     "(A-7) a pairing frame sent by the PC to the peer after a failed write at the mark (one the impostor logs as "
     "`got <kind>` other than `got PakeMsg`; the `MailboxBurn` to the relay that D3 orders is not one);"),
    ("(A-6) the code, a word, the URL or the pin on disk or in a log;",
     "(A-6) the code, a word, the URL or the pin on disk or in a log (the nameplate number alone is not the code: "
     "D2 stores it, and BASE already logs it);"),
]

AB_EDITS = [
    ("AFTER-BLIND FILE for the QA-PAIR-RESTART check. DRAFT. Do NOT read",
     "AFTER-BLIND FILE for the QA-PAIR-RESTART check. Do NOT read"),
    ("## FOR FRIDAY TO RULE (substance; numbered)\n",
     "## 6. The two addenda to the lane (the coordinator's, added after the drafter's read)\n"
     "- ADDENDUM-1 (`<bd>/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-1_question-A-ruled.md`) is in your ORDER: "
     "the owner ruled Q-A (refuse the start and name the file).\n"
     "- ADDENDUM-2 (`<bd>/2026-12-07_coagent_PAIR-RESTART_ADDENDUM-2_check-drafter-findings.md`): OPEN IT NOW, WHOLE. "
     "It sent the lane seven of this file's readings, each marked unverified, to check at the source and answer "
     "in the lane STATUS under `## ADDENDUM-2`: row 8's no-frame assertion never shown red (one mutant ordered); "
     "the STATUS claim on the row 8 test and the file-naming line; the Q-A site at row 8's restart; "
     "the `docs/DAEMON.md` sentence wider than `save_dead_codes`; times from `date` from then on; "
     "mutants run alone if any two overlapped; row 14's `mailbox join failed` line quoted, or a STOP.\n"
     "- So the head may differ from this file's readings (made at `7d5bd12`) at each of those seven. "
     "For each: read the lane's answer, then YOUR run or read at the head decides. "
     "An answer \"false, nothing changed\" is tested like any claim. "
     "From here ADDENDUM-2 is part of the ORDER, as corrected by its own (A) and (B).\n"
     "- ADDENDUM-2 also corrected two of the coordinator's own orders: (A) the `Q-A` marks STAY in committed files, "
     "and ADDENDUM-1's sentence \"Name no card or question id in anything you commit\" is withdrawn as worded "
     "(it means the owner's decision ids); (B) test runs MAY write `<proj>/worktrees/tools/tmp/m1-daemon` "
     "(left out of the lane brief's write list). Grade neither against the lane.\n"
     "\n"
     "## FOR FRIDAY TO RULE (substance; numbered)\n"),
    ("## RULED BY THE COORDINATOR ON SUBSTANCE\n",
     "## RULED BY THE COORDINATOR ON SUBSTANCE\n"
     "On the six points above, by number, and a seventh. These bind.\n"
     "1. As the drafter: A-3 if no single edit turns the no-frame assertion red while the status assertion before it "
     "stays green. The lane's own mutant (ADDENDUM-2 item 1) is a claim; yours decides.\n"
     "2. Row 14 red, or SESSION_ACTIVE: A-1. Green where the refusal comes from nothing listening: Minor on the words "
     "only if a lane sentence says the relay refused a used code (true words: no rating); that the row's test cannot "
     "tell the two worlds apart is a Note against the coordinator (L-4). Quote the PC's `mailbox join failed` line.\n"
     "3. Minor if the sentence at the head still says more than the code; closed if it now says what the code does.\n"
     "4. Times written BEFORE the lane's `## ADDENDUM-2` answer: a Note (the order did not ask for clock reads: L-5, "
     "the coordinator's). A time after it that is not from `date`: Minor.\n"
     "5. As the drafter: Minor each, closed where the head fixed it; A-8 does not apply to a reading claim.\n"
     "6. Not graded against the lane; this file's section 6 (A) settled it.\n"
     "7. For every owner-visible sentence under W: false or wider on the side that promises more protection than the "
     "code gives is a Major; false or wider on the safe side is a Minor.\n"),
]


def apply(path, edits):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    for old, new in edits:
        n = text.count(old)
        if n != 1:
            sys.exit(f"REFUSED: {os.path.basename(path)}: expected 1 occurrence, found {n}: {old[:70]!r}")
        text = text.replace(old, new)
    return text


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--preview":
        out, head = sys.argv[2], None
    elif len(sys.argv) == 2 and re.fullmatch(r"[0-9a-f]{40}", sys.argv[1]):
        out, head = BD, sys.argv[1]
    else:
        sys.exit(__doc__)

    brief = apply(BRIEF_DRAFT, BRIEF_EDITS)
    ab = apply(AB_DRAFT, AB_EDITS)

    if head:
        r = subprocess.run(["git", "--no-optional-locks", "-C", REPO, "ls-remote", "origin", "refs/heads/pair-restart"],
                           capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit(f"REFUSED: ls-remote rc {r.returncode}: {r.stderr.strip()}")
        got = r.stdout.split()[0] if r.stdout.split() else "(no such branch on origin)"
        if got != head:
            sys.exit(f"REFUSED: origin pair-restart is {got}, not {head}")
        for name, text in (("brief", brief), ("after-blind", ab)):
            if text.count("<HEAD>") < 1:
                sys.exit(f"REFUSED: {name}: no <HEAD> slot found (the control)")
        brief, ab = brief.replace("<HEAD>", head), ab.replace("<HEAD>", head)
        for name, text in (("brief", brief), ("after-blind", ab)):
            for bad in ("<HEAD>", "DRAFT", "{{"):
                if bad in text:
                    sys.exit(f"REFUSED: {name}: {bad!r} left in the final text")

    for name, text in ((BRIEF_NAME, brief), (AB_NAME, ab)):
        dest = os.path.join(out, name)
        if os.path.exists(dest):
            sys.exit(f"REFUSED: {dest} exists")
    os.makedirs(out, exist_ok=True)
    for name, text in ((BRIEF_NAME, brief), (AB_NAME, ab)):
        dest = os.path.join(out, name)
        with open(dest, "x", encoding="utf-8") as f:
            f.write(text)
        print(f"WROTE {len(text.encode('utf-8'))} bytes  {dest}")
    print("HEAD " + (head or "(preview: <HEAD> left in)"))


if __name__ == "__main__":
    main()
