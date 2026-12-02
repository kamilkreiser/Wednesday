#!/usr/bin/env python3
"""count_source_check.py - does a message to Kam carry a COUNT of agents/seats/cards/PRs/tickets/pages?

B2530 (Tuesday s368, 2026-12-03). Ledger w=3 regression: boot-greeting counts given to Kam with no
listing behind them (s346 2026-11-30, s365 2026-12-02, s368 2026-12-03; s357/s358 board count rows).
Lesson: 0_Brain/learnings/2026-08-15_a-cap-is-never-neutral.md - a count is only as good as the
listing (and its bound and predicate) it came from, so the path asks for that listing.

Contract (callers: voice/speak.sh, tools/chat_reply.sh):
  stdin  = the message text
  rc 0   = no count found (stdout empty)
  rc 10  = count(s) found; stdout = one matched phrase per line
  rc 2   = error (the caller decides: chat_reply refuses, speak.sh warns and carries on)

The rule: a NUMBER (digits, or a word one..twenty) followed within three words (0-2 words between)
by agent(s), seat(s), card(s), pull request(s), PR(s), ticket(s), item(s) wait, page(s).
Deliberately FORWARD only: "PR 148", "page 2", "seat 10:17" are identifiers, not counts.
A digit run glued to an identifier is not a number here: s368, C-227, #148, 2026-12-03, 10:17,
1.5, 144-147 (the run must not touch a letter, '-', '#', '/', ':' or '.' followed by a digit).
Intervening words are plain words; punctuation (a comma, a full stop) breaks the window.
A noun joined by a hyphen to a following word ("agent-live", "seat-x") is a compound label, not a count.
"""
import re
import sys

WORDS = ("one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
         "fifteen sixteen seventeen eighteen nineteen twenty").split()
NUM = (r"(?:(?<![\w#/:.\-])\d+(?![\w])(?![-/:.]\d)"
       r"|\b(?:" + "|".join(WORDS) + r")\b)")
NOUN = (r"(?:agents?|seats?|cards?|pull[ \t-]+requests?|PRs?|tickets?"
        r"|items?[ \t]+(?:wait|waits|waiting)|pages?)\b(?!-\w)")
# (?!-\w): a hyphen-joined compound is a label, not a counted noun - "2 agent-live", "1 seat-x"
# (Tuesday's ruling 2026-12-03 ~10:26: never let the guard silence rotate_liveness's alarm line).
GAP = r"(?:[ \t]+[A-Za-z][\w'-]*){0,2}[ \t]+"
PAT = re.compile(NUM + GAP + NOUN, re.IGNORECASE)


def hits(text):
    return [m.group(0) for m in PAT.finditer(text)]


def main():
    try:
        text = sys.stdin.read()
    except Exception as e:  # unreadable input is an error, never a pass
        print("count_source_check: could not read stdin: %s" % e, file=sys.stderr)
        return 2
    found = hits(text)
    for h in found:
        print(h)
    return 10 if found else 0


if __name__ == "__main__":
    sys.exit(main())
