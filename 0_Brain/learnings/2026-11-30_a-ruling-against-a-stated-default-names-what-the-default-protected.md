---
date: 2026-11-30
type: correction
source: "Gate 427's NO GO on PR 2298 (G427-1) and a pre-push refusal on its fix round, both traced to rulings Wednesday made the same night against a seat's or a drafter's stated default"
status: live
supersedes: ""
---

# A ruling against a stated default names what the default protected

**The lesson:** when I overrule a default that a seat or a drafter put in front of me, I write down what that default was protecting and what my ruling costs before I send it. A ruling that makes a request path wait names the bound of the wait and what the caller gets when the bound passes.

**Context:** on the night of 30 Nov 2026, twice in three hours.

1. Seat C 51st, building the KS-1688 access check, proposed awaiting the creation-row write on the version route and gave "no" as its default for the same await on the create route, because it touches the create route. I ruled yes on both, to close a race it had measured, and kept "a failed write still answers 201". I asked what happens when the write fails. I did not ask what happens when it never returns, and I put that question to the gate, not to the builder. Gate 427 held a lock on the table for 40 seconds and both routes held their answer for 40 seconds, where develop answers in under a quarter of a second: NO GO, Major, introduced by the change. One fix round and a second gate on a High security fix.
2. For that fix round the drafter recommended a root install in the seat's tree. I ruled clone copies from an earlier tree after a lock-file check, because a gate had done the same. The gate ran no pre-push hook. The seat's push ran one, and leg 16 type-checks every service's tests: the tree had three sets of dependencies where the hook needs one per service. A fifteen-minute push refused, rc 1, nothing landed.

Both defaults were the conservative option, and both times I took the faster or the fuller one without asking what the cautious one was for. The seats and the gate caught each before anything merged. Kam was told on the panel that the fault was mine.

**How to apply:**
- Before sending a ruling that differs from the default in front of me, one line in the ruling itself: "the default protected X; this ruling gives that up, or covers it by Y".
- "What if it fails" and "what if it never returns" are two questions. Any ruling that adds an await, a retry, a lock or a poll to a request path states the bound, and what the caller receives when it passes, in the same sentence.
- A method borrowed from another seat ("the gate did the same") is checked against what THIS seat will run that the other did not (a hook, a push, a deploy step).
- These questions go to the builder in the plan answer. The gate is the check on the answer, not the first place the question is asked.

**Related:** [[2026-08-16_classification-is-the-field-that-grants-authority]], [[2026-09-10_i-endorse-things-i-have-not-read]], [[2026-11-27_a-rule-that-sorts-free-text-into-safe-and-not-is-a-recogniser-whatever-i-call-it]], [[../people/kam]]
