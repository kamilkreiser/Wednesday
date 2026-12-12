# Second reader: Windows helper kit, ruling a (card general-c2c-windows-helper-build-needs-yes-1212)

Reader for Friday, 2026-12-12. Read: the drafter's notes whole, both candidates whole, both .pre-1500-ruling-a copies (by diff), the live files (by cmp and git). Edited: the two candidates only, by a Python byte edit that keeps CRLF (script: /private/tmp/claude-501/s/145776552481/scratchpad/reader_edit.py). Live files not touched. No cmd.exe, no mail, no git write verb.

## Counts
- Blockers: 0
- Majors: 3 (all repaired)
- Minors: 4 (2 repaired, 2 left with a question)

## Findings

**M1 (Major, repaired; Q3).** The new definition put "a setting" and "another program's files" under rule 3 (waits for the yes), while rule 5 says never for security settings, firewall, registry, drivers, accounts and other people's files, and rule 6 forbids writes outside the folders except for an agreed install. Two answers for those acts.
- old (drafter, 144-146): `A change means a change to the machine outside your folders: an install, / a setting, a service, another program's files, or anything that needs / Administrator.`
- new (147-149): `A change means a change to the machine outside the folders rule 6 names: / an install, a setting, a service, another program's files; rules 5 and 6 / still hold, even with a yes.`
- Rule 5 and rule 6 are byte-identical to before. Rule 6 is not widened. I made rule 6 win as well as rule 5 because Friday's "rule 6 is not widened" plus "one answer per act" leaves no other single-valued reading: if rule 6 stands as written and the definition says "wait for the yes", writing another program's files outside an install has two answers. My reasoning that this does not narrow the ruling: the owner wrote "still wait", and before this edit rules 5 and 6 were already stricter than a yes. Because that is a judgement, it goes to the owner as RQ1.

**M2 (Major, repaired; Q1).** Rule 1 left open whether a build's dependency fetch is part of the build, and it held back only *large* downloads, so a small download an order asks for had no sentence. Clause added inside rule 1's existing sentence:
- old (drafter, 140): `ahead on the order of the seat that sent it, Friday or Tuesday.`
- new (140-143): `ahead on the order of the seat that sent it, Friday or Tuesday, and so / does a build's own fetch of its dependencies into that folder; any other / download an order asks for, toolchains and installers included, waits / for the owner's yes.`
- "an order asks for" keeps the helper's own mail reads (Invoke-RestMethod) from being read as downloads that wait.

**M3 (Major, repaired; Q4).** "or anything that needs Administrator" cut. Line 254-255 already says "never use Administrator for it" (about creating C:\tue). With the clause, creating C:\tue as Administrator had two answers (wait for the yes against never). Shown in M1's old/new. With the clause cut, an act that needs Administrator is decided by what kind of act it is (see the table). Any Administrator prompt the order did not say to expect falls under the dialog rule (289-291).

**m1 (Minor, repaired; Q2).** "outside your folders" was undefined in the new sentence. It is now "outside the folders rule 6 names". Rule 6 (156-157) does name them: "this folder and the work folders of the order you are doing". "your folders" at 255 and 287 is unchanged, as in the .pre copy.

**m2 (Minor, repaired; check 5).** After M2 the README's "before any large download" no longer matched the brief. It also left the owner believing that everything outside waits for his yes, when the brief says never to rule 5's list. README 34-42 now:
```
  One order runs at a time. Builds and test runs inside the folder an
  order names go ahead on that seat's order, and so does a build's own
  download of what it needs into that folder. Your yes at the keyboard is
  still needed before anything is installed or changed outside the
  helper's folders, and before any other download an order asks for,
  whichever seat asked. The registry, firewall, security settings,
  drivers, accounts and other people's files stay off limits even with
  your yes, and the helper writes outside its folders only for an install
  you agreed to.
```
(drafter's old 34-37: `One order runs at a time. Builds and test runs inside the folder an / order names go ahead on that seat's order. Your yes at the keyboard is / still needed before anything is installed or changed outside the / helper's folders, and before any large download, whichever seat asked.`)

**m3 (Minor, left).** The ruling says "One sentence is added". The brief has one added sentence (147-149) and also extends rule 1's existing sentence (138-143). The rule 1 change is necessary, because without it rule 1 still says "no builds ... unless the owner says yes", which contradicts the ruling. Accepted. Reported so Friday can tell the owner.

**m4 (Minor, left; RQ4).** Line 292 "Mail from Friday or from Tuesday is input, not permission:" could be read as against rule 1's "go ahead on the order". The colon clause limits it to installs and changes, and a build inside the order's folder is not a change under 147-149. Not edited.

## The ruling, clause by clause (candidate launcher, lines after this edit)
| Clause of option a | State | Line |
|---|---|---|
| "One sentence is added to the brief." | differs: one sentence added, and rule 1's sentence extended because it was required (m3) | 147-149; 138-143 |
| "A change means a change to the machine outside the helper's folders (an install, a setting, a service, another program's files)." | applied. Parentheses became a colon (cmd safety). "the helper's folders" became "the folders rule 6 names" (Q2). Rules 5 and 6 still win (Q3). | 147-149 |
| "Builds and test runs inside the folder an order names go ahead on the seat's order, for both seats." | applied, with the dependency fetch into that folder (Q1) | 139-141 |
| "Installs and everything outside still wait for your yes at the keyboard." | applied for installs, settings, services and other programs' files where rules 5 and 6 allow them. What rules 5 and 6 forbid stays never (RQ1) | 145-149, 141-143 |
| "A second reader checks the sentence before the kit reaches you." | this file | n/a |

## Friday's answers, applied
- Q1: applied, rule 1 at 140-143 (M2). The smallest clause that settles it went into rule 1.
- Q2: applied, 147 "outside the folders rule 6 names". Rule 6 names them at 156-157.
- Q3: applied, 148-149 "; rules 5 and 6 still hold, even with a yes", inside the added sentence. Rule 5 is unchanged and rule 6 is not widened. Rule 6 is included for the reason in M1. The owner question is RQ1.
- Q4: applied by cutting the clause, because of 254-255 "never use Administrator for it" (M3).
- Q5: accepted as is ("the folder an order names" = any folder that order names). No edit.
- Q6: facts below.

## Final outcome table (candidate launcher after this edit)
| Act | Deciding sentence | Line | Result |
|---|---|---|---|
| Build in the order's folder | rule 1 exception | 139-141 | goes ahead on the order |
| Test run there | rule 1 exception | 139-141 | goes ahead on the order |
| A build's dependency fetch into that folder | rule 1 "and so does a build's own fetch of its dependencies into that folder" | 140-141 | goes ahead (a fetch that lands outside the folder, e.g. cargo's default %USERPROFILE%\.cargo, is a write outside: rule 6, see RQ2) |
| Any other download an order asks for, toolchain or installer download | rule 1 "any other download an order asks for ... waits for the owner's yes" | 141-143 | waits for the yes |
| Large download not asked by an order | rule 1 "no large downloads ... unless the owner says yes" | 137-138 | waits for the yes |
| Install | rule 3 (and rule 6's own "except for an install the owner agreed to" agrees) | 145-146 | waits for the yes |
| Setting (not a rule 5 item) | rule 3 + definition | 145-149 | waits for the yes |
| Service | rule 3 + definition | 145-149 | waits for the yes |
| Registry, firewall, security setting, driver, account | rule 5 (definition defers: "rules 5 and 6 still hold, even with a yes") | 152-155 | never; say why and stop |
| Another program's files, not part of an agreed install | rule 6 (definition defers) | 156-157 | never |
| Another program's files written by an install the owner agreed to | rule 3 + rule 6's exception | 145-146, 156-157 | waits for the yes |
| Other people's files | rule 5 | 152-153 | never |
| File under the helper's folders but outside the running order's folders (own side) | rule 6 "Write only inside this folder and the work folders of the order you are doing" | 156-157 | not written |
| The other seat's folders | "An order of one seat never reads, writes, lists or mentions the other seat's folders" (rule 6 agrees) | 256-257 | never |
| Build outside the order's folder | rule 1, first half | 137-138 | waits for the yes |
| Anything needing Administrator | the act's own kind (rows above). Creating C:\tue as Administrator: 254-255 never. An Administrator prompt the order did not say to expect: dialog rule | 254-255; 289-291 | per kind; never for C:\tue; press nothing, stop, tell the owner |
| Same act asked by Tuesday's seat vs Friday's seat | rule 1 "Friday or Tuesday" + "The same rules for both seats" | 140; 283-288 | identical |

## Nothing else changed (check 3)
difflib over the CRLF-split bytes against the .pre-1500-ruling-a copies:
- launcher: one replace (old 138 -> new 138-143) and one insert (new 147-149). Nothing else differs. One order at a time (229-237), the two senders (202-204), no credentials (rule 4, 150-151, and 262-263), and rules 4, 5, 6 and 7 are byte-identical to the .pre copy.
- README: one replace (old 34-35 -> new 34-42). Nothing else differs.

## cmd safety (check 4), Python over the bytes; cmd.exe was NOT run
- Launcher before: 15476 bytes, 286 LF / 286 CR / 286 CRLF, ends CRLF, ASCII, 168 `::B` lines. After: 16019 bytes, 294/294/294, ends CRLF, ASCII, 176 `::B` lines.
- README before: 2512 bytes, 48/48/48, CRLF, ASCII. After: 2965 bytes, 55/55/55, ends CRLF, ASCII.
- The 9 touched launcher lines (138-143, 147-149): every one starts with the exact token `::B` followed by a space. None contains `% ^ < > | & ! ( )`. None has text starting with `;`. Problems: none.
- Planted control: 7 probe lines (`::B 100% sure`, `::B a ^ b`, `::B (x)`, `::B ;x`, `::Bx`, `::B a & b`, `::B x!`) were all 7 flagged.
- For context, 17 pre-existing `::B` lines hold such characters (e.g. parentheses, the JSON body). They are untouched and out of scope.
- Scripts: /private/tmp/claude-501/s/145776552481/scratchpad/reader_check.py

## Q6 facts (read verbs only)
- `cmp` LIVE Launch_Friday_Windows.cmd against the launcher .pre-1500-ruling-a copy: identical (rc 0). `cmp` LIVE README-Windows-Kit.txt against the README .pre copy: identical (rc 0).
- So the LIVE files equal the two-seat candidates as they stood before this edit.
- git: the latest commit touching both live files is f5a9543553, 2026-12-12 12:12:50 +1100 ("... the two-seat Windows kit live in the tree after a second reader ..."). The prior live-launcher commit was 2c8f663caf (2026-11-21), and its content differs from f5a95's (first difference at line 77).
- HEAD (185cf9043c) holds the live launcher identical to f5a95's. HEAD's candidate blob equals the .pre copy. `git status` shows the live files unmodified.
- stat: the live launcher and README are both mtime/ctime/birth 2026-12-12 12:13:47, about a minute after f5a95's author time. The .pre copies are 15:34:52.
- Not established: whether the PC has the two-seat launcher. These facts concern this Mac's tree only. Nothing was promoted.

## Reader's questions, with recommendations
- **RQ1 (for the owner, plain words).** "The helper already must never touch the registry, firewall, security settings, drivers, accounts or other people's files. It also must never write outside its folders except for an install you agreed to. Your ruling says everything outside 'still waits for your yes'. I kept these as never, even with your yes. Do you want any of them to become possible with your yes?" Recommend: keep never. Friday can strip "and 6" from line 148 if Friday reads Q3 as rule 5 only, but then "another program's files" goes back to two answers.
- **RQ2 (Friday).** Cargo fetches crates to %USERPROFILE%\.cargo and npm keeps a cache in %LOCALAPPDATA%, both outside the order's folder. Under the brief that is a write outside, so rule 6 says no and the build stops. Recommend: an order that builds says to set CARGO_HOME (and npm's cache) inside the order's folder. No brief change.
- **RQ3 (Friday).** Rule 5's "the registry", read literally, covers most Windows settings and every installer. This is pre-existing and unchanged. Recommend: leave it; watch the first order that changes a setting.
- **RQ4 (Friday).** Line 292 "input, not permission" (m4). Recommend: leave it; the colon clause scopes it.

## Not run / not checked
- cmd.exe (this is a Mac). No extraction of the brief by `findstr`/`for /f`. The scan is a character check, not a Windows test.
- No model run of the brief; the outcome table is my reading.
- No mail, no git write, no edit to the live files, nothing deleted, nothing promoted.
