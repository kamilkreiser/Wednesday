VERDICT: GO WITH NOTES — head 0609a3f6612134f3a50d1e14cefb09b60c0e0c2e

# QA-AUDIT-EMAIL-5 — the independent check of `audit-email-5`

Brief: `2026-11-30_coagent_QA-AUDIT-EMAIL-5_check_brief.md` (Friday's `briefs_drafts`). Checked head `0609a3f6612134f3a50d1e14cefb09b60c0e0c2e` on base `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`; item A at `c1073086be75c539708e654b955df9221db84252`. My STATUS: `coagent/5_Project_History/STATUS_QA_AUDIT_EMAIL_5.md`. Evidence: `gate_audit_email_5_tests/` beside this file. Work folders: sources `coagent/tools/tmp/qae5/a9ce68/`, builds and outputs `/private/tmp/qae5-a9ce68/`.

## BLUF
1. **The new version never shows something the old one hid.** I checked 252,492 test texts (the eight earlier checks' corpora re-made, the head's test literals, and two seeds of my own) by byte position: 0 exposures. Every one of the 16,358 differences is a newly blanked address of the allowed classes, and the head equals my own model of the new rule on every input.
2. **Newly blanked and still readable.**
   - Newly blanked: copy targets, prompts with a full machine name, slash-led subjects and access-log fields, addresses glued to a link, and another user's `.git` token (80 of 80 per kind in my texts; 958 addresses on the third check's corpus).
   - Still readable: `git` remotes with a path, the `git` mailbox, a link's own user name (with or without a port after it), and dotless prompts.
3. **The lane's claims are true when re-made from scratch.**
   - Scope is the 12 owned paths only; the protected files are unchanged; item A alone changes 0 inputs.
   - The red script is 200 / 200 RED; the crate tests are 417 / 0 / 18; fmt and clippy are clean.
   - Of 15 mutants, 14 are killed on their own samples and 1 is equivalent, as Addendum 1 rules. All nine planted loosenings are reported.
4. **The committed words are true, with one Minor.** M0's "4 copies of an address shown elsewhere" is right for 2 of the 4. The rest are Notes (stale test comments the lane could not edit, wording, layout).

## Proofs (section 0)
- `git ls-remote origin audit-email-5 main` (2026-11-30 04:10): `0609a3f6612134f3a50d1e14cefb09b60c0e0c2e` / `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`. A new fetch-only repository fetched both from GitHub; `git log --format='%H %P' 4aa9104..origin/audit-email-5` gives exactly `c1073086…` (parent `4aa9104`) and `0609a3f6…` (parent `c1073086…`).
- `0609a3f^{tree}` = `db76bc75b72cfc9d54b7cc8659909c8964f4f270`; `0609a3f:crates/coagent-audit` = `8760eca456590c951d5b671b3cefcdac03379f83`. The seat's STATUS is 485 lines and 74,887 bytes, and ends `Head: 0609a3f6…` / `READY FOR QA AUDIT-EMAIL-5`. Everything matches; no STOP Q1.
- Each copy I built came from that repository by `git archive`. The `redact.rs` sha256 was recorded before each build: base `410d717f…2d21`, item A `410d717f…2d21`, head `0cd9fc4c07e2f4f530c9f23dfdf430a765c3c3e1a7533fa07dcfa68274bdcc1d`.

## (H) Scope and history (TESTED, `h/h_scope.py`, output `logs/h_scope.txt`)
| Check | Result | Control (opposite case) |
|---|---|---|
| `git diff --name-only 4aa9104 0609a3f` | the 12 paths of the brief's section 0, every one in the owned list [LB :144] | range `4aa9104~3..4aa9104` reports 18 paths outside it (coagent-policy files) |
| 23 protected files (parsed from the AUDIT-EMAIL-2 brief, lines 103-125) | 23 of 23 equal at `4aa9104`, at `c107308` and at `0609a3f` | `ae5_email.rs` at the base is refused (rc 128), not hashed as empty |
| host tree | `7808b4ddc5414b6a3f592a7d647ee54a9de130e7` at all three | — |
| `ae2_email.rs` | `876bfc5f…` at base and `c107308`; `7e6259ef0f7517dbe17fe0c56d7550c87c54b33099244ca968a46395f7e7251b` at head (= [S :254]) | — |
| bodies of `redact.rs` (QA's `qa_bodies.py`) | 30 fns and 15 `pub const` at both; only `fn emails` differs | one byte added to `email_xn` in a scratch copy: reported |
| `emails`, changed lines | every added non-comment line is in `led` (head `:993-997`); the only removed non-comment lines are the two old `led` arms | — |
| `build.rs` | one insert: a comment line and the two names before `];`; `RED` name lines 165 → 167 (22 `email_*`) | — |
| `Cargo.toml` | one insert: a comment line and `[[test]] name = "ae5_email"` after `ae4_email` | — |
| red script | the 196 base rows unchanged and in order, then a comment line and two rows before `)`; `MUTANTS` unchanged | a copy with two base rows swapped is reported |
| `BACKLOG.md` (RULING 7 proof re-made) | 7 lines inserted, 0 removed; the rest equals the base byte for byte | one flipped byte in the base part: not equal |
| `docs/M0-OUTCOMES.md` | the base file is a byte prefix of the head file; 42 lines appended | a flipped byte: not a prefix |
| `docs/AUDIT.md` | base hunks (46,1), (691,1), (710,4), (715,5), (721,1), (918,1), all inside `:38-46`, `:686-722`, `:918` | — |
| `Cargo.lock`, root `Cargo.toml` | no diff | — |
| `unsafe` or a new dependency in the 604 added lines | none | two planted lines (an `unsafe` block, `serde_yaml = "0.9"`) are both reported |
| history (fetch-only repository) | `4aa9104..origin/audit-email-5` holds exactly the two commits of W-1; no force push visible | — |

## (C) CLARIFICATIONS (READ by program; never written)
- `CLARIFICATIONS.md` has sha256 `7ec72dc8…d523`, 272 lines and 19,137 bytes, the same as the seat's after-value [S :17].
- C-29 is at `:258`, headed `2026-11-29 15:40:38`. C-30 is at `:266`, headed `2026-11-29 15:40:33`. Both are the board's times (RULING 9).
- The quoted lines `:264` and `:272` are byte-equal to the one line between each `BEGIN-RULING`/`END-RULING` pair of the lane brief, 102 and 94 characters. The control (the same line with one byte changed) is not found.
- No card id appears in any added line or in either commit message. Control: the same grep over the base `BACKLOG.md` finds 8.
- PASS.

## (G) Names (TESTED, `h/qae5_scan.py`)
- **Words.** 121 words were given only on the command line, never written to a file: the three coordinator seat names, the owner's names and account names, `whoami`, `hostname -s`, `$HOME`, the drive and workspace path parts, and every folder name under `!CODING/` and one level below. Each was checked as written, as a slug, with separators removed, in three URL encodings, backslash-escaped and as UTF-16LE, in any letter case.
- **Scope.** The 12 files at the head, whole, and both commit messages.
- **Hits.** 1,026 in all; 1,009 are on lines byte-identical to a base line (listed, not graded).
  - 17 are on added lines. Each is a generic word that is also a folder name in another project (`doc`, `docs`, `tests`, `tmp`, `report`), or `Claude` in the commits' attribution line.
  - None is a person, machine, account, path or client name.
- **Controls.** A planted line in a scratch copy of `ae5_email.rs` is found, and so is a planted binary (UTF-16LE).
- **Example domains.** These `@` + non-reserved dotted domains occur on added lines and in the messages:
  - `b.examplehttps` ×4 and `example.comhttps` ×3: the glued-link samples;
  - `example.com-1` ×1: the glued sample;
  - `2.0.0.beta1` ×1: a version pin;
  - `anthropic.com` ×2: the attribution line of each commit.
  - None is a mailbox. Control: a planted made-up non-reserved address is listed.
- C-18 is the same as the seat's [S :241]. It found two hits on added lines (`/api/v1/users`). My word list matches the home path whole rather than its `/Users` part, so those two lines are not hits here.
- PASS.

## (E) The words as built (READ + TESTED by program; `logs/words_E.txt`)
Every sentence the lane added or changed is checked against the code or one of my runs. W-5 is judged under CHECK-RULING 7: an "only when" sentence is wider only if its own text calls a link's own user name an address. For each one I say what a reader of that single sentence would take it to cover.

| # | file:line (head) | sentence (short) | evidence | judgement |
|---|---|---|---|---|
| S-1 | `redact.rs:755-772` | colon test keeps only (a) AND the user `git`; "Masked, the user and the host together, whatever follows the `:`, when the user is not `git`"; dotless prompt readable | code `:946-1000`; (vi) 0 on 252,492 inputs; (R) table | TRUE. W-5: the sentence is a bullet of the "Not an address" list whose first bullet takes the link's user-info `@` out of the grammar, so a reader takes "address" to mean what the rule finds. The K1 port forms are readable at base and head (R) |
| S-2 | `redact.rs:715-724` | found "glued to a following link (`a@b.examplehttps://x.example/p` gives `[REDACTED]://x.example/p`)" | (R): `[REDACTED]://x.example/p`, also with http, ftp, port, query | TRUE |
| S-3 | `redact.rs:777-788` | "Not caught: … the user-info part of a link and the colon forms kept" | (R) | TRUE |
| S-4 | `docs/AUDIT.md:46-49` | 316 × `a@b.test:/` or `:~` 3,475 bytes; 257 × `.git` 3,597 bytes; scp form not | (S): first N 316 and 257, the same byte counts; scp none | TRUE (names the smallest N only; W-14) |
| S-5 | `AUDIT.md:694` | glued link removed from "passes through" | (R) | TRUE |
| S-6 | `AUDIT.md:713-727` | kept only for (a) AND user `git`; "an address of any other user before a `:` is masked"; "Still readable: … dotless prompt … a link's own user name" | code; (R); doc examples probe `logs/rtable.txt` | TRUE IN CONTEXT. W-5: the same paragraph says first "An `@` in a link's user-info part is left to the URL rule", so a reader does not count a link's own user name as "an address". "A link's own user name" is qualified two sentences earlier in the same paragraph (no dot and no end byte; `https://first.last@…` gives `https://[REDACTED]/r`) |
| S-7 | `AUDIT.md:728-729` | glued link listed as masked | (R) | TRUE |
| S-8 | `AUDIT.md:926` | row: "the colon test keeps, which keeps the user `git` alone"; the new tests and red names | code; (H) red names | TRUE |
| S-9 | `BACKLOG.md:374` | 316 to 372 / 3,475 to 4,091; 257 to 292 / 3,597 to 4,087; scp not; daemon sends no summary | (S) the same ranges; `coagent-daemon/src/audit.rs:831` `summary: None` | TRUE |
| S-10 | `BACKLOG.md:1859` | rule; the masked list; "stays readable, and so does a link's own user name"; 2,107 → 1,149 (558, 240, 160); 233,921 / 11,657 / 0 unattributed / none shows a byte | survivors re-made; differential: my (a)-(h) and (e) give the same differing counts, 0 headline | TRUE (W-5 as S-6: the line `:1857` above names the link conditions). The seat's own corpus (i) is not re-made (C-12) |
| S-11 | `BACKLOG.md:1860` | "an scp target is masked unless its user is exactly `git`" | (R); `scp x git@host.example.com:file.txt` is masked at both (bare file name) | TRUE IN CONTEXT: it corrects `:1853`'s "`user@host.example.com:/path` keeps its user name", i.e. a target with a path. Read alone, "unless" claims too much readability for a `git` target with a bare file name (masked). Fail-closed: Note |
| S-12 | `BACKLOG.md:1862` | `http://localhost=al%zzice@example.org` is kept, as before | probe at base and head: kept at both | TRUE |
| S-13 | `BACKLOG.md:1863` | four boundary samples (0x02, 0x08, 0x0E, 0x1F); "every control byte a link token can hold now has its own sample" | READ: a token ends at ASCII whitespace other than 0x0B, so it holds 0x00-0x08, 0x0B, 0x0E-0x1F, 0x7F = 29; the loop holds those 29 (I)(3) | TRUE |
| S-14 | `M0:428-435` | the rule; "Now masked …" | as S-1; (R) | TRUE |
| S-15 | `M0:436-439` | "Still readable: a remote whose user is exactly `git` …, a mailbox called `git` before a path, a link's own user name, a dotless prompt" | (R) | TRUE IN CONTEXT: the sentence before states the (a) conjunction, so "a remote whose user is exactly `git`" is qualified (`git@host.example:repo` is masked at both). Note: read alone it is the label the lane brief's W-2 warned against |
| S-16 | `M0:441-445` | 2,107 → 1,149 (558 / 240 / 160; 880 = 800 + 80); 4,984 → 4,252 (618 / 110 / "4 copies of an address shown elsewhere"); 320 user `git` | survivors re-made (a) and (f) | (a) TRUE. (f) totals TRUE, but the "4" are 2 copies of an address shown elsewhere (input 3912) and 2 links' user and host that showed at the base (inputs 4997 and 19750). In those 2, a neighbouring address glued to a following link is now masked, and its local-part run reaches back over the link's host. Mislabelled, not wider: **Minor** (W-4) |
| S-17 | `M0:445-448` | "Every other rule answers as before: over 233,921 inputs … differ on 11,657 … (0 unattributed), and on none of them does the new redactor show a byte the old one masked" | my differential R3 (find = base ∪ new email spans) and headline 0 on 252,492 inputs | TRUE (the seat's 25,429 of its corpus (i) not re-made) |
| S-18 | `M0:450-451` | "with those tests alone the old and new redactor differ on no input" | (I): 0 on 12 corpora | TRUE |
| S-19 | `M0:410-424` | N-R2-1; N-4 (560 = 312 + 248); N-5; N-8 | N-4 re-made at base on (f); N-5 re-derived: `qa3_corpus.py` has no dotless-host template, every J join follows `x.example.com` or `api.example.com`; N-8 READ: `ae4_old_previews_are_kept_as_written` uses `Identity` and compares the stored full-tier bodies | TRUE |
| S-20 | `ae5_email.rs:1-16` | header; "each test's first sample is a guard …, so a red row's evidence names a sample that the neighbouring controls do not reach" | the evidence matrix (F) | see (F): true for the cfg controls; a narrower source fault of the same branch (M-1) reaches it. Note |
| S-21 | `ae5_email.rs:84-86, 173-174, 190-191` | the three tests' doc comments | (R) | TRUE |
| S-22 | both commit messages | rule, masked list, 18 samples, 233,921 / 11,657; item A: "the outputs equal the base's byte for byte" | as S-10, S-17; (I) | TRUE |

**Pointers.**
- BACKLOG `:1861` names "the two indented lines dated 2026-11-29 at the end of this file". At the head these are `:1917` and `:1919`, the file's last two non-blank lines but one: the lane's own N-R2-1 line `:1918` sits between them. They are identified by their first words, so the pointer holds; Note.
- BACKLOG `:1918` "the line above" is `:1917`, which holds "the independent check's corpus" once.
- M0's N-R2-1 "the line above" is base `:409`, which holds the phrase once.
- M0's pointer to the paragraph that begins "By the coordinator's ruling an address stays readable before `:/` or `:~`" is base `:404`, which begins exactly so.

**Programs over the 604 added lines.**
- 28 lines use "never", "every", "only", "always", "none", "whole" or "as before" in a comment or document; each is listed in `logs/words_E.txt`. Each one's scope is proved or measured:
  - "every `%`" (RM4-2: `%` is a local byte and no end byte, READ);
  - "every control byte a link token can hold" (S-13);
  - "Every helper names the kind of failure first" (READ `ae5_email.rs:39-78`);
  - "Every address here uses a reserved example name" (domain scan of `ae5_email.rs`: none other);
  - "every stored preview is kept byte for byte" (the test asserts exactly that);
  - "Every other rule answers as before" / "none of them" (the differential);
  - "as before" (RM4-2 and the relative-target sentence: both measured masked or kept at base and head);
  - "only when" (W-5, judged above);
  - the rest are reflowed older doc-comment text ("whole", "only", "forward-only").
- No seat, person or machine name (G). No card id (C).
- Rulings are named "the owner's ruling" or "the coordinator's ruling". `ae5_email.rs:81` says "// The ruling: …" and M0 `:440` says "this ruling", each pointing at the owner's ruling named in the same file or section. Note.
- Doc comment `:696-806`: longest line 100 characters, none over (N-7).
- `docs/AUDIT.md:47` and `:727` are new lines far wider than the paragraph around them (not reflowed). Cosmetic Note.

**Stale comments the lane could not edit (W-7; Notes for the next audit lane, FC-1).**
- `ae2_email.rs:227` "an scp target with a path keeps its user name": the list below it now holds `git@` forms only.
- `ae3_email.rs:352-353` "Item 2's forms that stay kept … and the over-masking …": `AE3-2o` now also holds the copy targets the owner's ruling masks.
- `ae3_email.rs:549` "`~` alone after the colon keeps the address": only for the user `git` now.
- Older dated M0 history `:326`, `:343`, `:362` still says an scp target keeps its user name. These are history; the new section names only the `:404` paragraph as answered.

## (R) The owner's ruling as built, and what stays readable (TESTED through my probe at base and head; `logs/rtable.txt`)
**Forms (77; the 73 asserted all answer as expected at the head):**

| form | base | head | class | documenting line |
|---|---|---|---|---|
| `scp notes.txt alice@host.example.com:/srv/notes/` | kept | `scp notes.txt [REDACTED]:/srv/notes/` | D(b1) | `redact.rs:762-765`, AUDIT.md `:716` |
| `rsync -av alice@host.example.com:/srv/ .` | kept | `rsync -av [REDACTED]:/srv/ .` | D(b1) | same |
| `user@host.example.com:~/x` | kept | `[REDACTED]:~/x` | D(b2) | same |
| `alice@host.example.com:~/src$` | kept | `[REDACTED]:~/src$` | D(b2) | `redact.rs:765-766` |
| `alice@host.example.com:/var/log# ls` | kept | `[REDACTED]:/var/log# ls` | D(b1) | prompt with a full host name |
| `alice@example.org:/etc/hosts: fix typo` | kept | `[REDACTED]:/etc/hosts: fix typo` | D(b1) | `redact.rs:767` |
| `alice@example.org:/api/v1/users 200` | kept | `[REDACTED]:/api/v1/users 200` | D(b1) | same |
| `alice@example.org:~`, `alice@example.org:~bob/x` | kept | `[REDACTED]:~`, `[REDACTED]:~bob/x` | D(b2) | `redact.rs:767` |
| `alice@example.comhttps://x.example/p` (also `http`, `ftp`, `:8443`, `?q=1`) | kept | `[REDACTED]://x.example/p` (…) | D(b1) | `redact.rs:720-722` |
| `alice@example.org:notes.git`, `deploy@host.example.com:repo.git` | kept | `[REDACTED]:notes.git`, `[REDACTED]:repo.git` | D4 | `redact.rs:768-769` (RULING 1) |
| `deploy@host.example.com:/srv/app.git`, `alice@host.example.com:/home/alice/notes.git` | kept | masked | D(b1) (b4 also true) | same |
| `a@b.example:c@d.example:e@f.example:/x` | `[REDACTED]:[REDACTED]:e@f.example:/x` | `[REDACTED]:[REDACTED]:[REDACTED]:/x` | D(b1) | AE3-2 |
| `git@host.example.com:/srv/repo.git`, `git@host.example:~`, `git@host.example:~/repo`, `git@host.example:org/repo`, `git remote add o git@host.example:repo.git`, `.git@host.example:x/y`, `user:git@host.example.com:org/repo`, `git@example.org:security/report` | kept | kept | — | `redact.rs:760-762` |
| `git@host.example:repo`, `git@host.example:Repo.GIT`, `(git@host.example:repo.git)`, `git@host.example:repo.git,` | masked | masked | — | `redact.rs:770-771`, Over-masking |
| `legit@host.example:x/y`, `gix@host.example:x/y` (R2-1) | masked | masked | — | AE4-4 |
| `legit@host.example.com:/srv/x` (RULING 4) | kept | masked | D(b1) | AE5-1 (xii) |
| RULING 2 / W-5: `https://alice@example.org`, `ssh://git@host.example.com/r`, `sftp://alice@files.example.com/x`, `scp://alice@host.example.com//srv/x`, `https://alice@example.org:8080/x`, `ssh://alice@host.example.com:22/srv`, `sftp://alice@files.example.com:/x` | kept | kept | — | "Not an address" first bullet; AUDIT.md `:694-704`, `:726` |
| `alice@laptop:~/src$`, `user@laptop:~$` | kept | kept | — | `redact.rs:771-772` |
| R2-2: `http://localhost`+b+`alice@example.org`, for the 29 bytes | `…[REDACTED]` | `…[REDACTED]` | — | AE4-6 loop |

W-5 is confirmed: a link's own user name before a `:` stays readable for any user, at base and head. The reason is that the `@` lies in the link's user-info part, which ends at the first `.`, so the colon test is never reached.

**What stays readable at the head, from my corpora (counts in the test texts, never real-world rates):**
- Survivors on (a) (25,704 inputs), base → head (shown + domain only):
  - colon test, the user `git` alone (b3), e.g. `git@3q.example.net:security/report`: 800 → 800;
  - the user `git` before a `.git` token (b3 and b4), e.g. `git@n6fso77.imgdrw8sbcyt64t.ddgb.example:repo.git`: 80 → 80;
  - a link's user name and host read as an address, e.g. `see https://wmpa@shop.example.xn--qae0`: 269 → 269 (259 + 10);
  - `:/` 558 → 0, `:~` 240 → 0, b4 alone 160 → 0.
  - Total 2,107 → 1,149.
- On (f) (24,110 inputs), 4,984 → 4,252:
  - b3 alone 320 → 320;
  - "not an address" 560 → 560 (e.g. `https://bob:ebgc\t@git.example.com`);
  - link user and host 1,749 → 1,747;
  - joins after a dotless host, after a port or after an earlier `@` (e.g. `ts=1 url=http://localhost$lmxnsymihjp@mgy.invalid`) unchanged.
- On my corpus (i), per shape, two seeds:
  - unchanged, 0 of 80 inputs differ: K1 with a port (`https://…:8080/x`), with `ssh … :22`, `sftp … :/x`, `ssh://git@…`; `git remote add o git@…:<path|.git>`; the git mailbox; the dotless prompt `alice@laptop:~$`; the relative subject `…:net/ipv4: fix`;
  - 80 of 80 newly masked: copy targets (scp three forms, rsync two, sftp), prompts with a full host name (two forms), access-log fields, slash-led subjects, glued links (five forms), the chain.

## (I) Item A alone (TESTED)
1. W-10's tree id is confirmed: `crates/coagent-audit/src` is `8a90184091e7546bc5cd557771cd68d56381072a` at `4aa9104` and at `c107308`, and `git diff --stat` shows `ae4_email.rs` 40/1 only.
2. Item A was probed on ALL 12 corpora (279,317 inputs), not one: every output file equals the base's byte for byte. **0 differing inputs.** Control: the head's outputs differ from the base's on 9 of the 12.
3. By program over `ae4_email.rs`:
   - the 23 base `assert*`/`check_*` invocations are present, unchanged and in order, at `c107308`;
   - the added lines are exactly the two R2-1 samples, the 29-byte loop (`assert_eq!(owned.len(), 29, …)` and one `check_masked`), and the two comment lines replacing base `:278`;
   - control: one invocation renamed in a scratch copy is reported.
- PASS (C-8).

## (S) Summaries (TESTED; `logs/summ.txt`)
| form, joined by | stored at base, refused at head | bound rows (raw → head redacted, base / head) |
|---|---|---|
| `a@b.test:/`, space | N 316 to 372 (57, contiguous) | 315: 3,464 → 4,094 stored / stored; 316: 3,475 → 4,107 stored / **refused**; 372: 4,091 → 4,835 stored / **refused**; 373: 4,102 → 4,848 refused / refused |
| `a@b.test:~`, space | N 316 to 372 (57) | same as `:/` |
| `a@b.test:.git`, space | N 257 to 292 (36) | 256: 3,583 → 4,095 stored / stored; 257: 3,597 → 4,111 stored / **refused**; 292: 4,087 → 4,671 stored / **refused**; 293: 4,101 → 4,687 refused / refused |
| `scp x alice@host.example.com:/x`, space (N 1 to 520) | none: the head stores MORE of these, since `[REDACTED]` is shorter than the address | the raw cap first refuses at N 513 (16,415 bytes), at both |
| `a@b.test:/`, nothing (not asked; my extra row) | N 342 to 409 (68) | — |

- **Different fault excluded.** Every refused row has raw at most 4,102 < 16,384 and a head redacted length > 4,096. READ: `chain.rs:233-238` refuses raw > 4 × 4,096 first, then redacted > 4,096. So these rows are refused by the redacted length.
- **Gain search.** The mask is 10 bytes. The shortest address under a reserved name is 8 bytes (`a@b.test`): a one-byte local part, `@`, and a domain of two labels whose last is a reserved TLD, the shortest being `b.test`. REASONED from the domain grammar. So no class-D/D4 form gains more than 2 bytes per address, and none beats `a@b.test`. A join of nothing gains more per raw byte than a space join, so its N range is wider (68 values against 57).
- **The daemon.** READ `crates/coagent-daemon/src/audit.rs:831`: `summary: None` (doc `:12`). "The daemon sends no summary, so only a program calling the library sees the refusal" holds.
- **S-4 / S-9 (W-14).** BACKLOG `:374` gives the ranges (316 to 372, 3,475 to 4,091; 257 to 292, 3,597 to 4,087) and AUDIT.md `:46-49` the smallest N with its bytes. Both are true as worded for space-joined forms. Each sentence says "joined by spaces", so the wider no-separator range is not claimed: a Note only. The documents say it, so this is not a finding (QA-AUDIT-EMAIL-4 RULING 1 (6)).

## (A) The headline promise, by a differential of my own (TESTED; the heart)
**Set-up.**
- Base `4aa9104` against head `0609a3f`, each built in its own empty target under `/private/tmp`.
- The probe is QA's: V2's `qae4_probe.rs`, line 1 reworded, `cmp`-silent between the two trees. Per input it gives `find` (clean and window), `emails` (clean and window), `redact`, `preview`, and the chain's stored summary or its refusal.
- The oracle and the comparer are my own, written into STATUS at 04:20 before the first run. The new grammar comes from the BASE doc comment, item B, RULING 1 and the owner's ruling. Only the colon clause differs from QA's base-grammar oracle: keep iff (a) AND the user is exactly `git`.

**Comparer rules.**
- R1 checks each output against `apply_mask` of the spans (both sides), including the summary limits.
- R2, the headline, is POSITIONAL. Bytes covered at the base must be covered at the head, on the clean text and on the window. The head preview's and summary's SHOWN positions are rebuilt by walking mask and truncate (the rebuilt string is checked equal to the probe's) and must not meet a base-covered position. A byte next to a mask therefore cannot fool it (W-2).
- R3 is (i)-(iii); R4 is (iv) and (vi).

**Controls.**
- Noise: (a) probed twice at the base gives 0 differences.
- My base-grammar oracle equals the base `emails` on every input of every corpus (0).
- Oracle control: the base outputs judged under a grammar with b4 removed are reported on 162 inputs.

**Corpora.** The earlier sizes were re-made first at the base, all equal (no STOP Q3).
- (e) holds the head's literals in the five placements; `ae5_email.rs` is also run alone (W-13).
- (i) is my own corpus, two seeds of 22,000 inputs each. Every shape of (A)(i) is present in each seed, shown by program: 190 shape checks, none missing. The shapes include inputs over 65,536 bytes with the `@` or the `:` past the window.

| corpus | inputs | identical | differing | headline | unattributed | (vi) | D(b1) spans / inputs | D(b2) spans / inputs | D4 spans / inputs | >1 class (inputs) |
|---|---|---|---|---|---|---|---|---|---|---|
| (a) qa3 `0x3ae5eed3` | 25,704 | 24,420 | 1,284 | 0 | 0 | 0 | 836 / 824 | 303 / 303 | 162 / 162 | 5 |
| (b) qa2 `0x2ae5eed2` | 20,980 | 19,653 | 1,327 | 0 | 0 | 0 | 986 / 976 | 270 / 270 | 81 / 81 | 0 |
| (c) qa `0x0ae5eed` + `d4979df` literals | 28,962 | 28,503 | 459 | 0 | 0 | 0 | 455 / 454 | 0 / 0 | 5 / 5 | 0 |
| (d) builder ae3 `0xae3c0` | 38,530 | 37,097 | 1,433 | 0 | 0 | 0 | 821 / 807 | 458 / 457 | 171 / 171 | 2 |
| (e) head literals, 5 placements | 5,705 | 5,587 | 118 | 0 | 0 | 0 | 90 / 75 | 42 / 35 | 15 / 12 | 4 |
| (e) of which `ae5_email.rs` alone (W-13) | 415 | 342 | 73 | 0 | 0 | 0 | 54 / 45 | 24 / 20 | 15 / 12 | 4 |
| (f) builder ae4 `0xae4f00` | 24,110 | 23,335 | 775 | 0 | 0 | 0 | 50,659 / 660 | 125 / 125 | 0 / 0 | 10 |
| (g) V1 `0x4ae5eed4` | 37,552 | 37,552 | 0 | 0 | 0 | 0 | — | — | — | — |
| (h) V2 cg / cw | 26,640 / 309 | all | 0 | 0 | 0 | 0 | — | — | — | — |
| (i) mine `0xf94376df` | 22,000 | 16,550 | 5,450 | 0 | 0 | 0 | 3,366 / 2,801 | 2,269 / 1,863 | 973 / 786 | 0 |
| (i) mine `0x724c5940` | 22,000 | 16,488 | 5,512 | 0 | 0 | 0 | 3,368 / 2,810 | 2,267 / 1,885 | 1,011 / 817 | 0 |
| **total** (ce5 counted once) | **252,492** | | **16,358** | **0** | **0** | **0** | | | | |

**Units (W-3).** A span is one new `emails` span. A D(b1) span may also have b4 true: 9, 3, 0, 10, 5, 0, 551 and 522 such spans per corpus row. Class D4 means b4 is the only true clause. An input counts once per class it holds. (f)'s 50,659 D(b1) spans sit in 660 inputs, long repeated glued runs.

**Headline search.** None in 252,492 inputs: no byte covered at the base is uncovered at the head, and no base-covered byte reaches a head preview or stored summary. The model check (v) holds on every input at both SHAs. Attribution: (i)-(iii) hold on every input, every new span is class D or D4 by my rule, and (vi) the head's `emails` equals my new-grammar oracle everywhere.

**W-16, my reading before the run.** With no red name, head `led` = `git_user`; base `led` = b1/b2 or `git_user` or `git`. `old_keep`, `stop`, the two forward indexes and the push are unchanged. The colon test is reached for the same `@` at both SHAs, so the indexes hold the same values. Hence every address the head keeps, the base kept. I agree, and the run agrees.

**Survivors** (QA's `qa4_why.py`, copied, with the colon classes split by my clause values):
- (a): base 2,107 = `:/` 558 + `:~` 240 + git/.git 1,040 (b3 alone 800, b4 alone 160, both 80) + link user and host 269. Head 1,149 = b3 alone 800 + both 80 + link 269.
- (f): base 4,984, head 4,252. The 732 removed are:
  - 618 `:/` and 110 `:~`;
  - 2 "masked where planted, a copy shown elsewhere" (input 3912);
  - 2 "link user and host" (inputs 4997 and 19750): a neighbouring address glued to a following link is now masked, and its local-part run reaches back over the link's host.
- So M0's "4 copies of an address shown elsewhere" is right for 2 of the 4 (W-4, S-16: Minor).

**Planted loosenings** (each a head copy with one edit or one cfg name, built in the one reused target, probed on all 12 corpora; then compared base → copy):

| PL | what | reported by | count over the corpora | first report | equals my grammar |
|---|---|---|---|---|---|
| PL-1 | cfg `email_colon_path_led_kept` | (vi); headline 0 as expected | (vi) 14,394 | (a) `grax@l6hw-a.jlehl1.j-mnqskusrrzz.2.um3xh4.TEST:/etc/hosts: fix typo` | `b12`, every input |
| PL-2 | cfg `email_colon_git_token_kept` | (vi); headline 0 | 2,923 | (a) `k@i6k-ee2n.0d.test:notes.git` | `b4g` |
| PL-3 = M-1 | b1 alone | (vi); headline 0 | 9,452 | (a) the `/etc/hosts` form | `b1g` |
| PL-4 = M-2 | b2 alone | (vi); headline 0 | 4,958 | (a) `gmXw@kh4lxfwq.kfeyt-t5tdl.hfs9130.Test:~` | `b2g` |
| PL-5 | cfg `email_git_any_case` | **headline** | 1,791 | (a) `GIT@z-rhgq0nd5k3.37y.TEST:x/y` (base masked byte 0, shown) | `anyc` |
| PL-6 = M-7 | V2's `v4_ends` | **headline** (relative forms) and (vi) | headline 8,102 | (a) `xgit@r02azkw9d.srj6fz3bq3.invalid:x/y` | — |
| PL-7 | `if led` for `if old_keep && led` | **headline** | 5,575 | (a) `git@j75bsi0hztwd69c.y3ad0.mc90of3yfv8em.tj-y.EXAMPLE.ORG:x"y` | `noa` |
| PL-8 | cfg `redact_no_url` | **headline** | 39,626 | (a) a `https://x.example.com:8443!…` link | — |
| PL-9 | V1's p7 (span end + 1) | (vi); headline 0 by construction (it masks a superset) | (vi) (a) 16,314 … | (a) `id,link,email\n3,https://x.example.com …` | — |

Every PL is reported, with no corpus addition and no STOP Q5. (vi) counts are summed over the 12 corpora with ce5. The seat's counts [S :245-255] are on its own corpus (i). PL-8 is equal (39,626); the others differ because the seats' corpora (i) differ.

The seat's "p7: headline reports 33" is not an exposure. My positional search finds 0 base-covered bytes shown at p7. Its own first case on (c), `Jo6m0DD@fvfd6.example.org\nSECRET_KEY=…`, works like this: p7 also masks the `\n`, so the preview gains a line, and that line holds bytes equal to a masked window elsewhere (`.example`). This is a Note on C-13 and W-2: the seat's text-window detector still mixes a text coincidence with an exposure.

## (F) The closed mutant list (TESTED)
**Method.**
- Each mutant is a `git archive` copy with ONE edit of `redact.rs` (by `h/qae5_plant.py`; each diff is 1 line, in `logs/pl/`). Tests are untouched and every `.rs` is touched. Builds share the reused target `/private/tmp/qae5-a9ce68/tp`, and each log shows `Compiling coagent-audit` from its own copy.
- Suites: `ae5_email`, `ae4_email`, `ae3_email`, `ae2_email`, `ae_email`, `redaction`, `gate` (that is `gate_attacks.rs`) and `gate_r2`. Each copy is also probed against the HEAD on corpus (i) and the 77 forms.
- M-7, M-8, M-9, M-10, M-11, M-12, M-13, M-14 and p7 come from V2's `plant6.py`; each text occurs once at the head (asserted). The rest are written new.

| M | edit (head line) | first red test, its own assertion (first panic line) | input that loosens vs the head | equivalent? | rating |
|---|---|---|---|---|---|
| M-1 | `led` + `matches!(b.get(q), Some(b'/'))` (`:996`) | `ae5_path_led_colon_address_is_masked`: `AE5-1: address shown: subject led by /: "alice@example.org:/etc/hosts: fix typo"` (also AE2-2, AE2-3, AE3-2, AE3-2o, AE5-3, the logs test) | killed (2,801 / 2,810 inputs show bytes the head masks) | no | killed |
| M-2 | `led` + `Some(b'~')` | `AE5-1: address shown: home copy target: "user@host.example.com:~/x"` (also AE2-2 "home path", AE3-2o) | killed | no | killed |
| M-3 | `:997` `\|\| git` with no cfg | `ae5_git_token_of_another_user_is_masked`: `AE5-3: address shown: a .git token: "alice@example.org:notes.git"` (also AE3-2o, the logs test) | killed | no | killed |
| M-4 | `:969` `tilde \|\|` dropped | `ae3_tilde_alone_is_kept`: `AE3-5: kept address masked: tilde alone: "git@host.example:~"`; `AE5-2k: … tilde alone` | masks more | no | killed |
| M-5 | `:969` `slash < tok_end \|\|` dropped | `AE2-6: ssh remote, no .git`, `AE2-2: path holding a slash`, AE3-2d, AE3-2k, AE4-5, `AE5-2k: … relative path` | masks more | no | killed |
| M-6 | `:969` `\|\| git` dropped | `AE2-2: ends .git: … "git remote add o git@host.example:repo.git"`; `AE5-2k: … remote add` | masks more | no | killed |
| M-7 | `:986` `user.ends_with(b"git")` | `AE4-4: address shown: user ending in git: "legit@host.example:x/y"`; `AE5-1: … user ending in git, absolute target` (RULING 4) | killed | no | killed (C-20) |
| M-8 | V2's `v6_gi_any` | `AE4-4: address shown: three letters starting gi: "gix@host.example:x/y"` | killed | no | killed |
| M-9 | V1's `s26_trtrim` | `AE4-4: address shown: git with a trailing dot: "git.@host.example:x/y"` | killed | no | killed |
| M-10 | any case | `AE4-4: address shown: upper-case git: "GIT@host.example:x/y"` | killed | no | killed |
| M-11 | `:979` `&b[run..at]` | `AE4-5: kept address masked: leading dot: ".git@host.example:x/y" -> ".[REDACTED]:x/y"` | killed | no | killed |
| M-12 | `rfc` arm excludes 0x05 | `AE4-6: address shown: control byte 0x05 in a loop, dotless host` | killed | no | killed |
| M-13 | excludes 0x03-0x07 | the loop's 0x03 sample | killed | no | killed |
| M-14 | excludes 0x0F-0x1E | the loop's 0x0F sample | killed | no | killed |
| M-15 | `:815` `INFO_END` without `\x0B` | survives (every suite passes) | none: byte-equal to the head on 44,077 inputs (ci1, ci2, the 77 forms incl. the 29 loop inputs) | **yes**: with `email_userinfo_no_rfc_end` in both, exactly 1 of the 77 differs (`http://localhost\x0balice@example.org`) | equivalent by [A1], not a gap |

- **C-9.** At `c107308`, M-7, M-8, M-12, M-13 and M-14 are each red on their own new R2-1 sample or loop sample. At `4aa9104` each passes `ae4_email` as it stood (the gap, now closed).
- **No mutant survives except the equivalent M-15.** The drop order of CHECK-RULING 3 was not needed: all 15 ran in about 30 minutes.
- **Evidence matrix at the head (W-12).** 22 `email_*` cfg names (counted by program), p7, p7b, p7m, M-1, M-2, M-7, PL-7 and the positive control, run against AE5-1 and AE5-3 alone.
  - The control passes both.
  - `email_colon_path_led_kept` on AE5-1 and `email_colon_git_token_kept` on AE5-3 give evidence count 1, each on its own evidence.
  - The only other count of 1 is M-1 on AE5-1, the narrower fault of the same branch that [LB :120] names.
  - `email_colon_path_led_kept` fails AE5-3 on "absolute .git path" (count 0). `email_colon_any` and `email_colon_later_slash` fail on the guard. p7, p7b, p7m and `email_keeps_domain` fail as "masked differently". The rest pass.
  - The seat's matrix [S :96-155], re-made at the head, is the same in every row it has. PASS.
- **Extra (N-R2-5, which the seat did not run).** AE5-2k under `email_eats_scp_and_urls` fails on its first sample: `AE5-2k: kept address masked: absolute .git path`.

## What the seat's record does not say: my judgement of W-1 … W-18
| W | judgement | the run it rests on |
|---|---|---|
| W-1 | CONFIRMED: ls-remote, the two commits and their parents, the STATUS end `Head: 0609a3f…` / `READY FOR QA AUDIT-EMAIL-5`, local `main` stale `18005d63…` (not used) | section 0 |
| W-2 | CONFIRMED and handled: my headline is positional from its first run, so a byte next to a mask cannot read as an exposure; the comparer needed no rule correction. The seat's text-window detector still reports p7 ("33") by text coincidence | (A), PL-9 |
| W-3 | CONFIRMED: units now given per input and per span (the (A) table). (i)'s seat sum is above its inputs because one input can hold spans of several classes | (A) |
| W-4 | NARROWER than M0 says: the 4 are 2 copies shown elsewhere and 2 link user-and-host survivors whose host a neighbouring glued-link mask now covers | survivors (f) |
| W-5 | CONFIRMED in code (`https://alice@example.org:8080/x`, `ssh://alice@host.example.com:22/srv`, `sftp://alice@files.example.com:/x` readable at base and head). The five sentences are judged in context under CHECK-RULING 7: none calls a link's own user name an address; each sits in a document that excludes the link's user-info `@` from the grammar or names the link's user name as readable. Not wider | (R), (E) |
| W-6 | CONFIRMED: the removed `check_kept("AE2-3", "glued link changed", …)` held that one sample and nothing else (C-2 by program). Note against RULING 5 (FC-3), not against the lane | C-2 |
| W-7 | CONFIRMED: `ae2_email.rs:227`, `ae3_email.rs:352-353`, `:549`, and M0 history `:326`, `:343`, `:362` are stale | (E) |
| W-8 | CONFIRMED (units); see C-1 | C-1 |
| W-9 | CONFIRMED: five of the fifteen duplicate cfg controls; built as source edits anyway (CHECK-RULING 5), each red where its cfg twin is | (F) |
| W-10 | CONFIRMED: tree id equal; my 12-corpus run adds nothing the id does not prove, as the drafter read | (I) |
| W-11 | CONFIRMED: equivalent by reading and by run (1 differing input only with the RFC arm off) | (F) M-15 |
| W-12 | RE-MADE at the head: the evidence matrix, the differential, the eight planted controls and the summaries, every build with its `redact.rs` sha256 logged first (head `0cd9fc4c…`). The pre-commit figures stand at the head | (A), (F), (S) |
| W-13 | CONFIRMED and counted apart: `ae5_email.rs` alone gives 415 inputs, 73 differing, all attributed | (A) |
| W-14 | CONFIRMED: both sentences true as worded (smallest N vs range; both "joined by spaces") | (S) |
| W-15 | Note: true of the cfg controls (none but each row's own reaches its evidence); M-1, a source fault of the same branch, reaches AE5-1's | (F) matrix |
| W-16 | AGREED before the run, and the run agrees (0 headline on 252,492 inputs) | (A) |
| W-17 | CONFIRMED | (H) |
| W-18 | CONFIRMED | (C) |

## (B) The seat's claims that carry the lane, re-made
| claim | STATUS line | my figure | same / different / not re-run |
|---|---|---|---|
| C-1 red runner at the head | :269-275 | whole script once at the head (05:18-05:52): exit 0, `rows: 198 cfg rows + 2 source-mutant rows`, 200 RED / 0 NOT-RED in script order, `GREEN: 345 tests ok`, `RED CONTROLS OK`; the lane rows red on their own evidence (quoted in (F)); every base row RED with its test | same |
| C-2 W-9 flips | :72-93 | 287 base tuples, 223 judged; 0 fail at base; exactly the 18 W-9 pairs flip; tuple-level base→head changes are those 18 rows only (+ item A's 2 samples); control reported | same |
| C-3 `ae2_email.rs` | :93, :254 | the five W-8 samples plus the emptied one-sample `check_kept` call and its comment line (W-6, ruled a Note); sha256 `7e6259ef…251b` | same |
| C-4 protected 23 + host tree | :32, :254 | 23/23 at all three SHAs; host tree equal | same |
| C-5 `redact.rs` owned ranges, bodies | :254 | 30 fns / 15 consts, only `emails`; changed non-comment lines only in `led` | same |
| C-6 BACKLOG / M0 | :177-178, :409-412 | 7 inserted / 0 removed, rest == base; M0 base a prefix, 42 appended | same |
| C-7 build.rs, Cargo.toml, red script | :69, :94, :276 | appended only; RED names 165 → 167; base rows a prefix | same |
| C-8 item A 0 differing | :50 | 0 on 12 corpora (279,317 inputs with ce5) | same |
| C-9 item A's mutants | :42-48 | red on own sample at `c107308`, pass at `4aa9104`; also red at the head | same |
| C-10 `no0b` equivalent | :49-55 | byte-equal on 44,077 inputs; 1 differing input with the RFC arm off | same |
| C-11 item 0 / head answers | :21, :70 | 73 asserted forms of (R) as expected at the head; item-0 base answers as the lane brief reads | same |
| C-12 the seat's differential | :165-175 | NOT re-run on the seat's harness; replaced by my (A): my differing counts equal the seat's on (a)-(h), (e); its own (i) not re-made | not re-run (replaced) |
| C-13 nine planted controls | :245-255 | all nine reported by my comparer (five by (vi), four by the headline); the seat's p7 "headline 33" is a text-window coincidence, positionally 0 | same outcome; p7's mechanism different (Note) |
| C-14 survivors | :27, :176 | (a) 2,107 → 1,149 and its split; (f) 4,984 → 4,252, the "4" split 2 + 2 | same totals; the (f) "4" label different (Minor) |
| C-15 summaries | :158-163 | 316-372, 257-292, scp none; by the redacted length | same |
| C-16 crate tests, fmt, clippy | :240, :261 | 55 targets, 417 / 0 / 18; only the 4 `ae5_*` new; fmt exit 0; clippy `-D warnings` exit 0 | same |
| C-17 linear | :256-260 | exit 0, `1 passed`; the four families' lines in STATUS (noisier machine) | same verdict |
| C-18 byte and domain scan | :241 | 0 names; domain hits the same kinds (+ the attribution line of the first commit) | same |
| C-19 CLARIFICATIONS | :14-18 | C-29 / C-30 as recorded | same |
| C-20 RULING 4 `v4_ends` | :157 | M-7 at the head red on AE5-1 (xii) and AE4-4 | same |

## Findings against the lane (none is a NO GO reason)
No input breaks the headline promise (kind a: 0 in 252,492). No claim C-1 to C-20 is false in a way that matters (kind b). Every difference falls in the allowed classes, and the head equals my oracle (kind c: 0 unattributed, 0 oracle differences). No sentence about what is blanked or what stays readable is wider than the code or a measurement (kind d), each judged in its own context under CHECK-RULING 7. Every mutant that can stop a merge is killed.

1. **Minor — M0 `docs/M0-OUTCOMES.md:444-445` (S-16, W-4).**
   - **Problem.** "… they fall from 4,984 to 4,252 (618 by `:` and `/`, 110 by `:` and `~`, and 4 copies of an address shown elsewhere)". Measured, the 4 are 2 copies of an address shown elsewhere (input 3912 of the fourth builder's corpus) and 2 links' user and host that the base showed (inputs 4997 and 19750). In those 2, a neighbouring address glued to a following link is now masked, and its local-part run reaches back over the link's host.
   - **Repro.** `python3 -B -I h/qae5_why.py <corpus prefix cf> cf.base.out cf_base` and the same with `cf.head.out` (corpus from `builder_ae4_corpus.py 0xae4f00`).
   - **Fix in words.** One dated correction line in M0 naming the two kinds, 2 and 2.
2. **Note — the seat's record, C-13.** "p7: headline reports 33" is the seat's text-window detector finding equal bytes elsewhere, not an exposure. p7 masks a superset, and my positional search finds 0. Nothing is committed; a fact for the next check's method.
3. **Note — BACKLOG `:1860` (S-11).** "an scp target is masked unless its user is exactly `git`" is true for the quoted `user@host:/path` shape. A `git` target with a bare file name is masked too, so the sentence errs toward masking.
4. **Note — M0 `:436` (S-15).** "a remote whose user is exactly `git`" is qualified by the rule two sentences earlier (`git@host.example:repo` is masked). Read alone, it is the label the lane brief's W-2 warned against.
5. **Note — `ae5_email.rs:11-14` (S-20, W-15).** "a red row's evidence names a sample that the neighbouring controls do not reach" holds for the cfg controls. The source fault M-1 reaches AE5-1's evidence; the lane brief allowed that.
6. **Note — naming.** `ae5_email.rs:81` says "The ruling" and M0 `:440` says "this ruling", each meaning the owner's ruling named just above. Elsewhere rulings are named in the required form.
7. **Note — layout.** `docs/AUDIT.md:47` and `:727` are new lines far wider than their paragraphs.
8. **Note — BACKLOG `:1861`.** "the two indented lines dated 2026-11-29 at the end of this file": the lane's own `:1918` now sits between them, though they are found by their first words.
9. **Note — summaries.** `a@b.test:/` joined by nothing gives a wider range (N 342 to 409) than the space-joined forms the documents name. True as worded.
10. **Notes for the next audit lane (W-7, FC-1).** The stale comments `ae2_email.rs:227`, `ae3_email.rs:352-353`, `ae3_email.rs:549`, and the older M0 history lines `:326`, `:343`, `:362`.

## Findings against the coordinator's rulings (apart; none made the product wrong)
- **Lane-brief RULINGS 1-11.**
  - 1 (b): b4 removed. Measured as built: the 160 b4-alone survivors of (a) are gone, and AE5-3 is red under its control.
  - 2 (a): K1 not built, so the link's own user name stays readable, including before a `:` and a port (W-5).
  - 3 (a): item A is its own first commit, 0 differing.
  - 4 (a): the twin is appended, and `v4_ends` is red on it.
  - 5: see FC-3.
  - 6: RM4-2 recorded only; its sample is kept at both SHAs.
  - 7: lines inserted, proof re-made.
  - 8, 9: C-29 / C-30 with the board's times.
  - 10: moved as ruled.
  - 11: names as proposed.
  - All confirmed.
- **Addendum 1.** Confirmed: M-15 is equivalent in a normal build (my run). **Addendum 2:** see FC-5.
- **FC-1** confirmed (three stale test comments, Minor for readers): they go to the next audit lane.
- **FC-2** confirmed (W-8 units).
- **FC-3** confirmed: the emptied call held exactly one sample.
- **FC-4** confirmed: the five duplicated mutants were each red where their cfg twin is red. Mutants no control covers, such as the brief's examples `led` on `git_user` without (a) (= PL-7, which I did run as a planted loosening; the headline catches it) or `slash <= tok_end`, were not added.
- **FC-5** confirmed: this check fitted the removal rule to `B`. I removed nothing.
- **FC-6** confirmed: no sentence is wider in context (S-1, S-6, S-10, S-14, S-22, `ae5_email.rs:3-5`).
- **FC-7 (new, Note).** This brief lists PL-9 (V1's p7) among loosenings the comparer "MUST report". p7 masks MORE, so a positional headline cannot report it, and QA-AUDIT-EMAIL-4's brief listed it as a control the headline must NOT report. My comparer reports it by (vi) only. A later brief should place p7 under "different fault".
- **FC-8 (new, Note).** Section 4 (F) names the suite `gate_attacks`. That is a file compiled through the test target `gate` (and `gate_r2.rs` through `gate_r2`). My first PL-7 suite was refused by cargo because of it, and I re-ran it (STATUS).

## For the owner, in plain words
1. **Now blanked:** an address in front of a colon and a slash or a tilde. That covers a copy target, a prompt with a full machine name, a commit subject starting with a slash, an access-log field, an address glued to a link, and another user's name before a `.git` file. For example, `scp notes [REDACTED]:/srv/notes/`. In my test texts every such case was blanked, 80 of 80 per kind. The third check's texts lost 958 readable addresses this way (558 + 240 + 160).
2. **Still readable:** git remotes whose user is exactly `git` with a path (800 + 80 in the third check's texts), a mailbox called `git`, a link's own user name (`https://alice@example.org`, even with a port after it), and a prompt whose machine name has no dot (`alice@laptop:~$`).
3. **The cost:** the log no longer shows which user and machine a copy or a prompt named.
4. **Two small test gaps** the last check found are now closed by tests. With those tests alone, nothing changed in what is blanked: 0 differences in 279,317 test texts. And nothing the old version hid is shown by the new one: 0 in 252,492.

## What was NOT checked
| item | why |
|---|---|
| `scripts/check.sh` | the brief forbids it; Friday's merge check runs it |
| the base crate suite | CHECK-RULING 6 (a); C-2's extraction stands in |
| the seat's own corpus (i) (25,429, seed `0xae5c0de`) | its generator is the seat's; never copied or run here (C-12 replaced by mine) |
| Windows | not in scope; this Mac only |
| real-world rates | every count is in test texts only |
| mutants dropped | none: all 15 ran (CHECK-RULING 3 not needed) |
| the merged head | not judged (section 0.3) |
