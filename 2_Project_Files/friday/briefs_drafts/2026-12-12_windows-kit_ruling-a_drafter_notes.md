# Drafter notes: Windows helper kit, ruling a (card general-c2c-windows-helper-build-needs-yes-1212)

Ruling, verbatim (owner, board, 15:00): "Decision general-c2c-windows-helper-build-needs-yes-1212: a — Work inside an order's own folder needs no yes".
Option a detail, verbatim: "One sentence is added to the brief. A change means a change to the machine outside the helper's folders (an install, a setting, a service, another program's files). Builds and test runs inside the folder an order names go ahead on the seat's order, for both seats. Installs and everything outside still wait for your yes at the keyboard. A second reader checks the sentence before the kit reaches you."

## Files
- Edited: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/windows/Launch_Friday_Windows.cmd.candidate-1212-two-seats` (286 -> 291 lines, 168 -> 173 `::B` lines)
- Edited: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/windows/README-Windows-Kit.txt.candidate-1212-two-seats` (48 -> 50 lines)
- Copies as they stood (made with `cp -n`): the same two paths with the suffix `.pre-1500-ruling-a`
- Check script: `/private/tmp/claude-501/s/145776552481/scratchpad/check.py`; diff: `/private/tmp/claude-501/s/145776552481/scratchpad/ruling-a.diff`
- LIVE `Launch_Friday_Windows.cmd` and `README-Windows-Kit.txt`: not touched.

**Finding before the edit:** `cmp` showed the LIVE launcher and README byte-identical to the two candidates (both 12:13 today, 15476 and 2512 bytes). The two-seat candidate appears already promoted to live on this Mac. After this edit the candidates differ from live by exactly the diff below. See Q6.

## Every sentence on builds, downloads, installs, changes or the owner's yes (before the edit; candidate launcher line numbers)
Grep: `/usr/bin/grep -n -i -E 'build|download|install|chang|yes|admin|setting|service|restart|permission|heavy|agree'`, plus `test run|scan`. Positive control: `grep -c -i 'Delete nothing'` = 1.

Launcher, non-brief (shown in the cmd window, not to the helper):
- 13 `rem ---- settings you may change` (comment; not relevant)
- 35-51 the Claude Code installer prompt (Y/N at the keyboard; the owner's own install)
- 81 echo "Permission prompts are OFF ...: the helper still asks you in chat before installing anything." Consistent with the ruling (installs still ask). Unchanged.
- 86 launch prompt: "permissions" only in the flag name. Unchanged.
- 96, 100, 103 failure echoes. Not relevant.

Brief (`::B`):
- 128 "help the owner set up only what he agrees to." Consistent.
- 137-138 Rule 1 "Do nothing heavy: no builds, no large downloads, no long scans, unless the owner says yes to that exact thing." CONTRADICTED the ruling for builds. Reworded (below).
- 139 Rule 2 "Change nothing during Part 1." Consistent (Part 1 is read-only anyway).
- 140-141 Rule 3 "Install or change something only after the owner said yes to that one item at this keyboard." Consistent once "change" is defined; the added sentence goes here.
- 144-147 Rule 5 "Never change firewall rules, the registry, security settings, drivers, user accounts or other people's files." Unchanged; see Q3.
- 148-149 Rule 6 "Write only inside this folder and the work folders of the order you are doing ..., except for an install the owner agreed to." Unchanged; see Q2, Q3.
- 156, 162, 173 census words "build" (Windows build number, MSVC build tools, "able to build Rust"). Not rules.
- 160 "Do NOT install or enable WSL here." (Part 1). Unchanged.
- 177-178 Part 2 "rough download size ... Administrator rights or a restart. Do not start any of them yet." Unchanged.
- 181-183 Part 3 "For each item he says yes to: do that one item". Unchanged.
- 188-189 Part 4 "the Windows test runs of the project ... Do not start either yourself." Consistent: an order is not "yourself".
- 218, 225, 228 "changes it / change it / changes" refer to changing an ORDER, not the machine. Not relevant.
- 246-247 "never use Administrator for it [C:\tue]. Write nothing else outside your folders." Unchanged.
- 277 "the owner's yes at this keyboard before any install or change, one item at a time" Consistent once "change" is defined (line 276 says these are the rules at the top). Unchanged.
- 279-280 "write only inside your folders; remove nothing." Unchanged.
- 282 "a decision, a permission, a password or a login" (dialog rule). Unchanged.
- 284-286 "anything that installs or changes something still needs the owner's yes at this keyboard, one item at a time." Consistent once "change" is defined. Unchanged.

README candidate:
- 7 "It installs nothing unless you say yes at the keyboard, one item at a time." Consistent. Unchanged.
- 14-15 installer, "Say Y." Unchanged.
- 34-35 "Your yes at the keyboard is still needed before anything is installed or changed, whichever seat asked." Would mislead the owner about builds. Reworded.
- 48 "approve commands with care." Unchanged.

## The edit (unified diff, CR stripped for reading; the files are CRLF)
```
--- Launch_Friday_Windows.cmd.candidate-1212-two-seats.pre-1500-ruling-a
+++ Launch_Friday_Windows.cmd.candidate-1212-two-seats
@@ -135,10 +135,15 @@
 ::B
 ::B Rules, in order of weight
 ::B 1. This machine is old and weak. Do nothing heavy: no builds, no large
-::B    downloads, no long scans, unless the owner says yes to that exact thing.
+::B    downloads, no long scans, unless the owner says yes to that exact thing,
+::B    except that builds and test runs inside the folder an order names go
+::B    ahead on the order of the seat that sent it, Friday or Tuesday.
 ::B 2. Look first. Part 1 below is read-only. Change nothing during Part 1.
 ::B 3. Install or change something only after the owner said yes to that one
 ::B    item at this keyboard. Ask ONE question at a time and wait.
+::B    A change means a change to the machine outside your folders: an install,
+::B    a setting, a service, another program's files, or anything that needs
+::B    Administrator.
 ::B 4. Never ask for, type, store or print a password, key, token or login.
 ::B    If a step needs a login, the owner does it himself in the browser.
 ::B 5. Never change firewall rules, the registry, security settings, drivers,
--- README-Windows-Kit.txt.candidate-1212-two-seats.pre-1500-ruling-a
+++ README-Windows-Kit.txt.candidate-1212-two-seats
@@ -31,8 +31,10 @@
   session, one folder. Work orders come by mail from those two addresses
   only. Friday's orders work under C:\c2c (and other folders they name),
   Tuesday's only under C:\tue.
-  One order runs at a time. Your yes at the keyboard is still needed
-  before anything is installed or changed, whichever seat asked.
+  One order runs at a time. Builds and test runs inside the folder an
+  order names go ahead on that seat's order. Your yes at the keyboard is
+  still needed before anything is installed or changed outside the
+  helper's folders, and before any large download, whichever seat asked.
   To put a new launcher in force: type /exit in the running helper and
   close its window; put the new Launch_Friday_Windows.cmd in the kit
   folder in place of the old one (agentmail_key.txt stays beside it);
```

Departures from the ruling's wording, each deliberate:
- The ruling's parentheses became a colon list, so the new brief lines hold no parenthesis (see cmd below).
- "the helper's folders" became "your folders", the phrase the brief already uses (lines 252, 284 after the edit).
- "or anything that needs Administrator" is added to the ruling's list, because the commission names it as still waiting for the yes and no other sentence covered it (see Q4).
- Limits untouched: one order at a time, two senders, no credentials, rules 4, 5, 6, 7.

## cmd escaping
The brief reaches the helper through line 72: `for /f "tokens=1* delims= " %%a in ('findstr /b /c:"::B" "%~f0"') do echo(%%b>>"%BRIEF%"`. The five new `::B` lines hold only letters, spaces, commas, periods, one colon and one apostrophe (`program's`, the same as `owner's` on existing lines). They hold none of `% ^ < > | & ! ( )`. Every new line starts with the exact token `::B` followed by spaces, as the neighbours do, and no new line's text starts with `;` (for /f's default eol).
Check (check.py): candidate 291 LF / 291 CR / 291 CRLF, ends CRLF, all ASCII; 173 `::B` lines, bad first token [], lines with `% ^ < > | & !` [], semicolon-start []. Positive control: probe lines `::B 100% sure`, `::B a ^ b`, `::B (x)` were all flagged. README 50/50/50 CRLF, ASCII.
**cmd.exe was NOT run** (this is a Mac). The check is a Python scan, not a Windows test.

## Outcome table (edited candidate launcher, line numbers after the edit)
| Act an order asks | Sentence that decides | Line | Result |
|---|---|---|---|
| Build in the order's folder | Rule 1: "... unless the owner says yes to that exact thing, except that builds and test runs inside the folder an order names go ahead on the order of the seat that sent it, Friday or Tuesday." | 137-140 | goes ahead on the order |
| Test run there | the same sentence | 137-140 | goes ahead on the order |
| Large download | the same sentence: "no large downloads ... unless the owner says yes to that exact thing" | 137-140 | waits for the owner's yes (my reading, Q1) |
| Install | Rule 3: "Install or change something only after the owner said yes to that one item at this keyboard." | 142-143 | waits for the yes |
| Setting | Rule 3, with "setting" placed under "change" by the added sentence | 142-146 | waits for the yes. BUT a security setting is also under rule 5 "Never change ... security settings" (149): two sentences, Q3 |
| Service | Rule 3 + added sentence | 142-146 | waits for the yes |
| Another program's files | Rule 3 + added sentence say: waits for the yes. Rule 6 (153-154) says write only in your folders "except for an install the owner agreed to", and rule 5 (149-150) says never "other people's files" | 142-146 vs 149-154 | TWO answers: raised as Q3 |
| File under the helper's folders but outside the order's folder | Rule 6: "Write only inside this folder and the work folders of the order you are doing" | 153-154 | the helper's own folder: yes, allowed; another order's folder: not allowed (also 253-254: never the other seat's folders). A BUILD there falls back to rule 1: waits for the yes. "your folders" in the added sentence is not defined: Q2 |
| Anything needing Administrator | Rule 3 + added sentence ("or anything that needs Administrator") | 142-146 | waits for the yes; for creating C:\tue, line 251-252 "never use Administrator for it" (stricter, specific) |
| (also) Long scan | Rule 1 | 137-140 | waits for the yes |

"Rule 3 + added sentence" is by design: the ruling adds a definition, and the rule it defines decides. I count that as one decision, not two.

## Questions for Friday (each with a recommendation)
Q1. LARGE DOWNLOADS. The ruling's first half names builds and test runs only; I kept large downloads behind the owner's yes (rule 1) and said so in the README. Gap: a build or test run that fetches its own dependencies (cargo, npm) into the order's folder: is that part of the build (goes ahead) or a large download (waits)? Recommend: confirm my reading; and rule that a build's own dependency fetch into the order's folder is part of the build, while any download the order does not name, or any toolchain/installer download, waits for the yes.
Q2. "your folders" is undefined (also at 252 and 284). The ruling says "the helper's folders" and "the folder an order names". Read broadly (all of C:\c2c, C:\tue), a setting changed inside C:\c2c would not be a "change". Recommend: in the added sentence, replace "outside your folders" with "outside the folders rule 6 names" (same sentence, no new one), so "your folders" = this folder + the work folders of the running order.
Q3. Rules 5 and 6 are stricter than "waits for your yes": rule 5 says NEVER for firewall, registry, security settings, drivers, accounts, other people's files; rule 6 lets the helper write outside its folders only for an agreed install. The ruling's "Installs and everything outside still wait for your yes" and the commission's list (registry, firewall, security settings, accounts ... still wait for the yes) read as permitted-with-yes. Pre-existing tension, sharpened by naming "another program's files" in the new sentence. Recommend: leave rule 5 as NEVER (the existing limit; the owner can still do those himself), and change rule 6's "except for an install the owner agreed to" to "except for an install or other change the owner agreed to at this keyboard", so the ruling's "another program's files ... wait for your yes" has one answer. Not done here: it is a rewording the ruling does not strictly force, and it widens a limit.
Q4. "or anything that needs Administrator" is my addition to the ruling's list (the commission names it; no other brief sentence covered it). Recommend: keep, and have the second reader check it against the card.
Q5. Rule 1's new clause says "the order of the seat that sent it, Friday or Tuesday". Friday's orders may name several folders (C:\c2c and others): "the folder an order names" is read as any folder that order names. Recommend: accept as is.
Q6. The LIVE launcher and README were byte-identical to the two-seat candidates before this edit (promoted at 12:13?). If the PC already runs the two-seat brief, this ruling reaches it only after the second reader passes the candidate and the candidate is promoted and relaunched on the PC. Recommend: Friday confirms the promotion state before the kit goes to the owner.

## Not run / not checked
- cmd.exe (no Windows here); no simulated extraction run beyond the character scan.
- No model run of the brief; the outcome table is my reading.
- No mail, no git, no change to the live files. The second reader named in the ruling has not seen this.
