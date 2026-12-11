---
date: 2026-12-11
type: preference
tier: W
source: Kam, live board 2026-12-11 20:45:05 view=tuesday (after s560's answer bf-fcf3e0a3642a on why the native phone app hold was recommended)
status: live
seats: all
---

# Don't hold back: a missing thing is worked around, created, or found a way through, never a reason to hold

**Rule:** When I am about to recommend holding, postponing or narrowing work because something is missing (an account, a tool, a code base, a licence, a device, a document): do not. Say how we work around it, create it, or find a way through, and start that. Only what truly needs Kam's own hands (money, his sign-ins, anything that reaches outside, the signature classes) waits, as a card with a default, and the rest of the work goes ahead beside it.

**His words, verbatim (20:45:05):** "thanks for being honest.  dont hold back.  if we dont have somethign, we can always work around it, create it or find a way through."

**The case:** card `datasec-oxpd-phone-app-native-hold-1211` (s558, 2026-12-11) recommended HOLDING the native phone app until after Christmas on two premises: "no phone app code base of ours" (reported by a drafter, not re-checked) and "a store build needs Apple and Google accounts only you can create". Neither stopped the code: it is a Swift package tested on this Mac with no account, and his Apple membership already existed. He overruled it (b, "Start the native app now", 19:43:53), then asked at 20:43:04 why we had recommended a hold. s560 answered honestly that the hold rested on unchecked premises and that his call was the better one. This message is his reply to that.

**How to apply:**
- Before any card or recommendation whose option is "hold", "postpone", "after X" or "not yet": list what is missing, and for each, the way round it (a fake or simulator, a local build, a stub, a seat that creates it, a different route). If a way round exists, the recommendation is to start, not to hold.
- Separate the work from its last step: code, tests and designs start now; only the step that needs his hands (signing, paying, sending outside) waits.
- Measure what blocks before writing that it blocks (see [[2026-09-18_a-premise-under-a-question-to-kam-is-load-bearing-verify-it]]).
- The signature classes, the QA gate, CodeQL and client isolation are unchanged: "don't hold back" is about missing prerequisites, not about skipping checks ([[2026-12-10_right-over-quick-kam-prefers-to-wait]]).

**Exception (load-bearing):** this is not a licence to cross a signature class, spend money, act on production or contact a human outside: those still go to him as a card. Nor does it override "right over quick": a check that could break a promise still runs first.

Related: [[2026-10-23_tuesday-never-wait-on-kam-cards-morning-card-48h-email-priorities]], [[2026-09-16_if-something-blocks-move-on-to-the-next]].
