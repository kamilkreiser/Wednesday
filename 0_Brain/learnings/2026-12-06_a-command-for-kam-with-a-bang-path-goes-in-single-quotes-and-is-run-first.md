---
date: 2026-12-06
type: correction
source: "Kam, Friday's terminal, Sun 2026-12-06, pasting his Terminal after running the sign-in line Friday gave him and then opened for him, verbatim: \"same proble I had\" with the output \"zsh: event not found: CODING/Claude\""
status: live
tier: W
supersedes: ""
---

# A command I hand Kam whose path holds `!` goes in single quotes, and I run its quoting before he does

**The lesson:** Every path under the workspace's `!CODING` folder holds a `!`. In Kam's interactive zsh a `!` inside double quotes is history expansion and the line dies with "event not found". A command for his hands quotes such a path in SINGLE quotes, and I prove the quoting in an interactive zsh (`zsh -i -c '<the line with a harmless verb>'`, or the exact line with `echo` in front) before it reaches him.

**Context:** After his `/login` I gave him `CLAUDE_CONFIG_DIR="/Volumes/Laptop-DEV/!CODING/Claude to Claude/…" claude` twice in chat, then opened a Terminal window that typed the same line. It failed, and his words say he had met the same failure before on his own. My own Bash tool runs non-interactive shells, where `!` is plain text, so the line had "worked" everywhere I could see. The Wednesday seat's ledger already holds one row with the same error text: second occurrence across the seats.

**Diagnosis (w=2):** the instrument I test with (a non-interactive shell) differs from the one he types into (interactive zsh with history expansion). A line that only he will run was never run in his kind of shell.

**How to apply:**
- Single quotes around any `!` path in a line for Kam. If the line also needs a variable expanded, close the single quotes around the path only.
- Before sending: run the quoting once the way he will, and say in the message that it was run.
- When I open a window for him with `osascript … do script`, the typed line passes through his interactive shell: the same rule.

**Related:** [[2026-09-08_a-false-absence-is-usually-my-own-instrument]], [[../people/kam]]
