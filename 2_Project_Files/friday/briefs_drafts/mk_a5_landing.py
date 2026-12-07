#!/usr/bin/env python3
"""Make the PC-UNINSTALL-GUARD landing order (ADDENDUM-5) from its DRAFT: cut FOR FRIDAY,
apply the second reader's five fixes by exact single-match replacement, fill the slots.

usage: mk_a5_landing.py '<root check line, e.g. its output file ends with the two lines `...` and `MERGE_CHECK_EXIT 0`>' '<HH:MM read by date in the command that ran ls-remote>'
Refuses if any slot is left, or if the root line does not hold MERGE_CHECK_EXIT 0."""
import os, sys

B = "/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/"
SRC = B + "2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-5_landing-c2f59eb_DRAFT.md"
DST = B + "2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-5_landing-c2f59eb.md"
if len(sys.argv) != 3:
    sys.exit("usage: mk_a5_landing.py '<root check line>' '<ls-remote clock>'")
ROOT, CLOCK = sys.argv[1], sys.argv[2]
assert "MERGE_CHECK_EXIT 0" in ROOT, "root line lacks MERGE_CHECK_EXIT 0"

t = open(SRC, encoding="utf-8").read()
parts = t.split("\n---\n")
assert len(parts) >= 2 and "FOR FRIDAY" in parts[1][:200], "cut marker not as expected"
t = parts[0].rstrip("\n") + "\n"

FIX = [
    ("app check, folder `<APP CHECK FOLDER>`, its output ends `<APP CHECK OK LINE>` and `MERGE_CHECK_EXIT 0`",
     "app check, folder `/private/tmp/ac-ug1`, its output file ends with the two lines `APP CHECK OK pc-uninstall-guard fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` and `MERGE_CHECK_EXIT 0`"),
    ("folder `<ROOT CHECK FOLDER>`", "folder `/private/tmp/mc-ug1`"),
    ("If refused, STOP and quote it.",
     "Quote what it prints. If refused (another lane may have landed in between): quote git's lines whole, then last line `STOP Q<n>: push refused: <git's reason>; what now?`. Do not push again, fetch, pull, rebase, merge, reset or force: wait for an order."),
    ("last line `STOP Q<n>: main is <sha>, not c2f59eb` (or what differs)",
     "last line `STOP Q<n>: main is <sha>, not c2f59eb; merge which?` (or what differs, as a question)"),
    ("Not `M`: `STOP Q<n>`, no push.",
     "Not `M`: last line `STOP Q<n>: main is <sha>, not c2f59eb; merge which?`, no push."),
    ("Main not `L`: `STOP Q<n>` with what it printed.",
     "Main not `L`: last line `STOP Q<n>: after the push main is <what it printed>, not fcfe303; what now?`."),
    ("the last line of STATUS after this order is `MERGED PC-UNINSTALL-GUARD`.",
     "the last line of STATUS after this order is `MERGED PC-UNINSTALL-GUARD`, or a `STOP Q<n>: …?` line from section 3."),
    ("`<ROOT CHECK LINE>`", ROOT),
    ("`<LS-REMOTE CLOCK>`", CLOCK),
]
for i, (old, new) in enumerate(FIX, 1):
    n = t.count(old)
    assert n == 1, "fix %d: old text found %d times" % (i, n)
    t = t.replace(old, new)

for slot in ("<APP CHECK", "<ROOT CHECK", "<LS-REMOTE"):
    assert slot not in t, "slot left: " + slot
assert "FOR FRIDAY" not in t
tmp = DST + ".tmp"
open(tmp, "w", encoding="utf-8").write(t)
os.replace(tmp, DST)
print("written", DST)
print("bytes", len(t.encode("utf-8")), "lines", t.count("\n"))
print("last line:", t.rstrip("\n").splitlines()[-1])
