---
date: 2026-12-06
type: principle
source: "measured on the Secuura floor, Sun 2026-12-06: five seats on 40 to 51 KB layered briefs filled their context before their work; two seats on 6 KB standalone briefs finished cleanly"
status: live
supersedes: ""
---

# Seat briefs are short and standalone; the predecessor's HANDOVER is the recipe

**The lesson:** A seat brief is short (about 6 to 10 KB) and stands alone. It names the predecessor's HANDOVER (and the line ranges of any verdict) as the recipe, carries only the pins, the steps, the authority and the out-of-scope list, and tells the seat to open no memory note except the one its lane's predecessor wrote. A successor is never briefed by stacking an addendum on top of the previous seat's stamped brief.

**Context:** On 6 Dec 2026 five Secuura seats in a row (C 57th, C 58th, S 153rd, S 154th on Sonnet; S 155th on Opus) were briefed with 40 to 51 KB briefs, each an addendum layered on the one before. Their pane statuslines read 40 to 58 percent at plan time and 57 to 83 percent before the build; each handed over mid-item. S 153rd disclosed a second cause: two memory notes read at boot (about 25K and 14K tokens). The item (ten advisories, KS-2399) took five seats to reach one local commit. Then Seat S 156th, on a 6 KB standalone brief whose recipe was S 155th's HANDOVER, built, pushed, opened PR 2304 and reached READY at about 50 percent; Seat K 100th, on a brief of the same kind, went from launch to merged in 14 minutes. The seats' own context meters assumed a 1M window and read low, so the pane statusline was the only instrument.

**How to apply:**
- Write the brief from the K 100th model (`2_Project_Files/fleet/briefs_staged/2026-12-06_seatK100_merge_pr2304.md`): CONTEXT RULES, IDENTITY, the row or facts with their instrument, STEPS, AUTHORITY, RULED BY KAM, OUT OF SCOPE, PROVENANCE, SELF-CHECK.
- Point at files and line ranges; do not paste what the seat can read. Read the pointed file myself first (the validate-brief-pointers rule still binds).
- A successor's brief is rewritten short from the predecessor's HANDOVER, never the old brief plus an addendum.
- Tell every seat: no memory note but the one named; long outputs to files; Wednesday reads the statusline.
- A push, a merge or any step that must not be cut gets a seat with room: ask 'push now?' before it and read the statusline before answering.
- Two Sonnet seats running out of context on one item is a brief fault first; shorten the brief before escalating the model.

**Related:** [[2026-11-29_board-brief-names-its-budget]], [[2026-08-04_validate-brief-pointers]], [[2026-10-18_model-routing-v10-approved-route-by-the-table]]
