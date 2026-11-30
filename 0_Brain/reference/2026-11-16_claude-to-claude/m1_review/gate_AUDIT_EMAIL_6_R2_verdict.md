VERDICT: GO WITH NOTES — head ea36af52f3abdd77e4f4809929f37e2440f708be

# QA-AUDIT-EMAIL-6-R2: second check of `audit-email-6`, the fix round only

Brief: `2026-11-30_coagent_QA-AUDIT-EMAIL-6-R2_check_brief.md` (Friday's `briefs_drafts`). Judged: fix range `014c931..ea36af52f3abdd77e4f4809929f37e2440f708be` (one commit); `main` = `945087df…`, not judged. My STATUS: `coagent/5_Project_History/STATUS_QA_AUDIT_EMAIL_6_R2.md`. Evidence: `gate_audit_email_6_r2_tests/` beside this file. Work folders: `coagent/tools/tmp/qae6r2/71ef73/`, `coagent/tools/target/qae6r2-71ef73/`.

## BLUF
1. **The merge can go ahead on this check (the owner's hold still applies).** All five sentences are TRUE as read below: 0 inputs against outside a link's user-info part; all 8 quoted examples behave as stated. Nothing on the NO GO list.
2. **The round is words only:** two paths, one comment line made two, one document line appended; `redact.rs` byte-equal; same 37 tests, 33 passed, 0 failed, 4 ignored.
3. **Two readings carry the TRUE (Notes 1, 2):** "git" is the user the rule reads (`.git@…` and `a!git@…` count as `git` and stay visible); "link" means `scheme://` (a `git` address glued to `mailto:` is blanked).
4. **Merge by merge commit or fast-forward**, no squash or rebase: confirmed.

## Section 0 (RAN 12:49; refs read again 13:03)
`ls-remote` and a fetch of the two refs into my own new bare repository (CHECK-RULING 1 command): head `ea36af52…`, parent `014c931a…`, main `945087df…`; numstat `ae5_email.rs` 2/1, `docs/M0-OUTCOMES.md` 1/0. As briefed; no STOP Q1.

## R1 to R6
| R | Result (RAN) | Control (reported) |
|---|---|---|
| R1 scope | PASS. `--name-only 014c931 ea36af5` is the two paths; both modified, no mode change | `945087d..014c931` reports six paths |
| R2 comment-only | PASS. 1 `-` and 2 `+` lines, all whole comment lines; old-side hunk `81` alone (new `81-82`); without comment lines the file is equal at both (303 lines, sha256 `f2c6405d55e13263…`); `redact.rs` `0cd9fc4c07e2f4f5…cc1d` at both | one code byte changed: reported; one comment marker removed: reported |
| R3 document | PASS. M0 at `014c931` (50,795 bytes) is a byte prefix of the head; 965 bytes, one line, appended | byte 25397 of the old part flipped: reported |
| R4 tests | PASS. `--list` of the five targets byte-equal at `014c931` and `ea36af5`: 37 tests, sha256 `77f886ab340b3b51a194eff4ef8900d352360014054d8fd08201f5c534cc4214`; at head 33 passed, 0 failed, 4 ignored (ae 4/0/1, ae2 7/0/1, ae3 9/0/1, ae4 9/0/1, ae5 4/0/0) | one name edited: reported |
| R5 words | PASS (table below) | per sentence, below |
| R6 pointers | PASS. The old last line is `:459`, the new line `:460`; `014c931` resolves to the head's parent; 33 headings in M0, exactly **1** holds `2026-11-30` (`:429`), and `:456`, `:458`, `:459` name "the 2026-11-30 section" | planted second dated heading: count 2; `014c930`: does not resolve (rc 1) |

Heavy-run count before my build: **1** (one daemon red script). Disk 103 GiB available. The build logs hold one warning kind (unused workspace dependency `rand_core`).

## R5: how it was judged
- My own probe (`qae6r2_probe.rs`, sha256 `28dbb5ea…9703`), built from `git archive` of the head, `redact.rs` sha256 logged before the build. It prints `patterns::emails` spans, `preview` and `redact`; it judges nothing.
- `r5.py` states each sentence as a predicate in its own words. The domain test is W-3's bracket, clause by clause, not the code's function. "Inside a user-info part" is the documented definition (`redact.rs:727-731`); cross-check: on 0 of 1,127,299 inputs does the code give a span where my definition says inside, and the documented grammar and the code's spans differ on 0.
- Pool: **1,127,299 inputs** (grids over contexts inside and outside a part, users, hosts, scheme words; 713,680 exhaustive short names; 146,371 random compositions): `+`, `_`, digits, hyphen and trailing-dot forms in scheme word and host; `xn--` in lower, upper and mixed case; users `git`, `.git`, `agit`, `git2`, `GIT` and others.
- "Readable / kept / masked" is judged on the email rule. What other rules hide in a preview is counted apart (Note 3).
- My expectations were written in STATUS before any probe ran. I did not open or copy the first check's probe or the build seat's.

## The five sentences (counts are outside a user-info part)
| W | Where | Judged | Against | Wrong-reading control | Verdict |
|---|---|---|---|---|---|
| W-1 "outside a link's user-info part, an address of a user other than `git` before `:/` or `:~` is masked; the user `git` is kept" | `ae5_email.rs:81-82` | 91,348 (other users 49,764; `git` 41,584) | **0** | scope words removed: 19,490 against (every inside input of another user) | **TRUE** (Notes 2, 3) |
| W-2 message of `014c931` says the quoted words, and "that is wider than the rule" | `M0:460`, 1st | quote found once in the message (whitespace runs made one space); 112,781 glued `git` inputs, of which 93,002 masked | **0** | no scope words to remove; one byte of the quote changed: found 0 times | **TRUE** |
| W-3 "…stays readable when the host and the link's scheme word, read as one name, make a domain the rule accepts (…)" | `M0:460`, 2nd | 19,779 accepted names | **0** | scope removed: 0 on the email rule, 4,249 of 25,660 in the preview (see below). Condition removed: 93,002. Each of the 8 bracket clauses dropped in turn: each reports | **TRUE** (Notes 1, 3) |
| W-4 "There too, when only a shorter front part of that name is such a domain, the address is masked" | `M0:460`, 3rd | 93,002 | **0** (span exactly user@front part) | scope removed: 28,358 against (all inside inputs) | **TRUE** |
| W-5 "Outside a link's user-info part, an address of the user git glued to a following link stays readable only in part of the cases: …" | message of `ea36af5` | 112,781 (19,779 readable, 93,002 masked) | **0** | scope removed: 28,358 against | **TRUE** (Notes 1, 4) |

**W-3's control, stated plainly.** Removing only the scope words cannot make W-3 false on the email rule: inside a user-info part that rule keeps every address, so "stays readable" holds there too. The 4,249 preview cases are hidden by other rules, and 3,032 of them are outside a part (they occur with the scope words as well); only the 1,217 inside ones come from removing the scope. The proof that my sweep can fail W-3 is the condition-removed and clause-dropped controls.

**W-3's bracket against the code** (`redact.rs:930-945`, `:1015-1068`): bytes ASCII letters, digits, `.`, `-` (`:810`); two or more labels, none empty (`:1056-1066`); no `.` or `-` at the end (`:931-935`, `:1032`); last label letters only and at least 2, or `xn--` compared in any case (`:1044-1052`, `:1067`). With the whole bracket: 0 against on 19,779 + 93,002. With one clause dropped (against, "accepted => readable" / "front only => masked"): bytes 2,555 / 1,947; two labels 0 / 60,755; none empty 159 / 6,695; end 2,268 / 0; letters only 16,694 / 49,961; at least 2: 2,562 / 55,547; `xn--` 0 / 7,411; any letter case 0 / 4,596. (My first run tested the clauses only on inputs where an address is read, so the two-labels control could not fire; corrected, re-run; `r5_run1.out`.)

**W-5's first two body lines** ("One test comment of ae5_email.rs reworded and one correction line appended to docs/M0-OUTCOMES.md."): true by R1 to R3. The subject line ("narrow two sentences about the user git") also fits.

### Quoted examples (byte for byte)
| Sentence | Input | Stated | Got | |
|---|---|---|---|---|
| W-3 | `git@b.examplehttps://x.example/p` | unchanged | unchanged | equal |
| W-4 | `git@b.example1https://x.example/p` | `[REDACTED]1https://x.example/p` | same | equal |
| W-4 | `git@b.examplehttp2://x.example/p` | `[REDACTED]2://x.example/p` | same | equal |
| W-4 | `git@b.examplesvn+ssh://x.example/p` | `[REDACTED]+ssh://x.example/p` | same | equal |
| W-5 | names `b.examplehttps` / `b.example1https`, `b.examplehttp2`, `b.examplesvn+ssh` (each as `git@<name>://x.example/p`) | readable / masked | readable / masked | equal |

Control: a stated output with one byte removed does not equal the preview. W-1 quotes no example.

### Example rows (`rows.tsv` holds all)
| Input | Preview |
|---|---|
| `git@host.example.com:/srv/x` · `.git@host.example.com:~` | unchanged · unchanged |
| `agit@host.example.com:/srv/x` · `git2@host.example.com:~` · `GIT@host.example.com:~` | `[REDACTED]:/srv/x` · `[REDACTED]:~` · `[REDACTED]:~` |
| `alice@host.example.com:/srv/x` | `[REDACTED]:/srv/x` |
| `ssh://alice@host.example.com:~` (inside) | unchanged |
| `.git@b.examplehttp2://x.example/p` | `.[REDACTED]2://x.example/p` |
| `ssh://git@b.examplehttp2://x.example/p` (inside) | unchanged |
| `git@b.xn--p1aihttps://x.example/p` · `git@b.example.XN--a://x.example/p` · `git@b.example.https://x.example/p` | unchanged |
| `git@b.examplea-://x.example/p` | `[REDACTED]-://x.example/p` |
| `git@bhttps://x.example/p` (no address read) | unchanged |

### Counted apart (inputs the rule does not read as the sentence's address)
- No address read at the `@`, outside a part: 558,166, none with a span.
- W-1, the address read does not stand directly before the `:` (a trailing-dot host, digits after the domain, a glued name): 129,552 with user `git` and 111,078 with another user, all masked.

### Included in the counts, and worth seeing
Users, outside a part, W-1: written `.git` (rule reads `git`) kept 14,489; written with a non-local byte before `git` (`a!git`, `x=git`, `jögit`) kept 6,242. Where a context put more local-part bytes before a written `git`, the rule's user is the longer word and it was masked (633 for `git`, 412 for `.git`): counted as "other user". Resembling users (`agit`, `git2`, `GIT` and the like) 30,668 and other users 18,051: all masked.

## Findings against the lane
**None.** No NO GO reason (a) to (e) was found; no fix list.

## Notes (none is a NO GO reason)
1. **(Note; errs to masking) "link" in W-3 and W-5.** Judged as a `scheme://` link (M0 `:325` "A `scheme://` link"; the user-info part exists only there; all examples are such). A reader who counts a scheme-only URI as a link would find against: `git@b.examplemailto:alice@y.example` gives `[REDACTED]:[REDACTED]` although `b.examplemailto` is a domain the rule accepts (`tel:`, `urn:`, `news:`, `sip:`, `magnet:` glued the same way are blanked too; `data:text/plain,hi` and `file:/etc/x` stay). Words for a later lane, mine, UNRUN as a sentence: "a following `scheme://` link".
2. **(Note; the first verdict's N-3 convention; visible text) the user `git` is the rule's user.** The rule trims leading `.` and starts the local part after any byte outside `[A-Za-z0-9._%+-]`, so `.git@host.example.com:/x`, `a!git@…` and `jögit@…` stay visible. This is the closest call in the round: if "a user other than `git`" in W-1 meant the written user, `.git` alone would give 14,489 inputs against. I judge it TRUE because the brief rules "address" is what the rule reads, and the header of the same file (`ae5_email.rs:5-6`) says "exactly `git` (after its leading `.` are trimmed)".
3. **(Note; the N-9 class) "kept" and "readable" are the email rule's.** Another rule may still hide the text: `key: git@b.examplehttps://x.example/p` gives `key: [REDACTED]`; `https://x.example/x:git@b.examplehttps://x.example/p` gives `https://[REDACTED]@b.examplehttps://x.example/p`; a long label with digits is blanked. Counts: W-1 7,339 inputs; W-3 3,032 of 19,779. Preview truncation caused none.
4. **(Note) W-5 "a domain the rule accepts".** For a name ending `.` or `-` (`b.examplea-`) the sentence holds because the name itself is not a domain and its front part is (so "masked"). A reader who takes "accepts" as "accepts after trimming the end" would expect "readable" (12,269 inputs masked). W-3 and W-4 spell this out; W-5 has no bracket and cannot be reworded without rewriting history.
5. **("There too")** Judged with the carried scope, as ruled. I think a reader would carry it: "There" can only point at the place the sentence before names. "too" reads a little oddly; no change asked.
6. **(Note; the N-8 class, unchanged behaviour)** `git@host.example.com.:/x` gives `[REDACTED].:/x`.

Reproduce any input: `"/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/target/qae6r2-71ef73/target-probe/debug/examples/qae6r2_probe" --one '<input>'`.

## Findings against the coordinator's rulings (apart; none made the product wrong)
- **The brief's control form (R5)** "the sentence with its scope words removed" cannot fail a "stays readable" sentence on the email rule (W-3, and the first half of W-5), and W-2 has no scope words. Handled as stated above; no STOP Q2, because W-3's scope-removed reading does report in the preview and every sentence has a control that reports. Say if you count it otherwise.
- **ADDENDUM-2 and 3:** the corrections ruled in ADDENDUM-3 were needed. My controls show both gaps in the superseded words: `xn--` read in one case only reports (4,596 against), and a masked clause with no scope reports (28,358 against). I found nothing in ADDENDUM-3's wording that is untrue as judged here.

## The merge: "that commit must stay in history"
**Confirmed by my read.** The new line points at commit `014c931` by hash and quotes its message. A squash or a rebase gives main different commits, so the pointer would not resolve in main's history (it would last only while some other ref held the old commit). Today `945087d` is an ancestor of the head, two commits below it: a fast-forward or a merge commit keeps both hashes. A squash would also drop the fix commit's message, which carries W-5.

## For the owner, in plain words
Nothing in what the audit log blanks or shows has changed: the blanking code is byte-for-byte the same, only a test comment and one added note differ, and the email tests list the same 37 tests with 33 passing, none failing and 4 skipped. The corrected sentences now say what the program does, as I measured it: outside a link's own login part, a `git` address stuck straight onto a link stays readable when the machine name and the link's first word together still look like a domain name (`git@b.examplehttps://…`) and is blanked when only a front part of them does (`…http2://…`, `…svn+ssh://…`), while any other user before `:/` or `:~` is blanked. "Stays readable" speaks for the email rule only; the rules for passwords and keys can still blank such text.

## What was NOT checked
| item | why |
|---|---|
| the red script in this round | not run, by the brief; the first check ran it at `014c931` (its claim) and no code byte changed (R2) |
| `scripts/check.sh`; the full workspace suite; fmt; clippy | not in the closed list |
| Windows | this Mac only |
| the 14 sentences the first check found true; its Notes N-1 to N-9; sentences this round did not write | outside the list |
| every input | the sweep is generated, not a proof; names are exhaustive only over small alphabets and short lengths |
| mutants; the build seat's probe and logs; the first check's probe and work folders | not needed; not opened |
| the merged head | main was not judged; merges are held |

No model run, no deploy, no push, no merge, no fix, no write to the repository or a branch, nothing removed. Network: `ls-remote` / `fetch` of the two refs and `cargo fetch --locked`.
