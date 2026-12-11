# WIN-SECURITY: second reader's findings, replace blocks, and work order WO-S0 (2026-12-11)

Second reader for the coordinator, under `B/2026-12-11_coagent_DRAFTER-COMMON.md`. Text under read: `B/2026-12-11_coagent_WIN-SECURITY_brief_DRAFT.md` (202 lines, 60604 bytes at reading; D:n = its line). Base read at: `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (`git ls-remote origin main`, RAN 2026-12-11, equal to the draft's base). Product code read only by `git show`, `git grep`, `git ls-tree` at that SHA; every `path:line` below is at it. Nothing built, run or sent.

## FINDINGS, in order of weight

**F1. The owner rules can refuse the owner's own folders with no way forward (likely `STOP Q6`; a NO GO at the check if it lands as is).** The draft (A1, D:91) and RULING-W2 as ruled require the owner to be THIS USER for the data folder, `quarantine/`, every state file, and the folder `USERPROFILE` names (A4, D:99). Two things the owner does not control break that:
- The folder `USERPROFILE` names may be owned by SYSTEM rather than by the user on a default Windows install (general knowledge, UNVERIFIED; nobody has read it on the PC). If so, RULING-W2 refuses every start on the real machine. WO-S0 step 2 reads it.
- If the daemon is ever started from an elevated window, the folders and files it makes are owned by the Administrators group, not the user (general knowledge, UNVERIFIED: an elevated administrator's default owner). After that every start, elevated or not, is refused on the owner rule, and only an `icacls /setowner` or a new data folder gets him out. The daemon makes the data folder itself (`datadir.rs:885-890`) and writes its files (`datadir.rs:964-970`). Nothing in the product creates them elevated today: the installer is per-user (`apps/desktop/src-tauri/bundle/windows.json`, `"installMode": "currentUser"`), and the app starts the daemon with its own inherited token (`apps/desktop/src-tauri/src/service/daemon.rs:290-292`). But "Run as administrator" on the app is one click away.
Allowing SYSTEM and Administrators as owner costs nothing in safety, because OWNER-3 (ruled) already lets both hold full control in the access list, and an owner gains only the rights to read and change the access list. **For the coordinator to rule:** (a) the owner set is {this user, SYSTEM, Administrators} in every class, the profile folder included (my recommendation); (b) keep "this user" as ruled, with WO-S0 deciding and `STOP Q6` if the census contradicts it. The blocks below build (b), the rulings as given, and tie both cases to `STOP Q6` (REPLACE 12, 15). Either way the refusal text must say what to do (F9).

**F2. RULING-W3's "its one assertion" is two assertions; the test goes red if only one is opened (would cause a `STOP Q3`/`Q4`).** `tests/win_rules.rs:963-972`, the one test function `the_windows_notice_and_refusal_texts`, holds an `assert_eq!` on the whole notice (`:964-969`) and a needle loop (`:970-972`) requiring "the only check", "NOT checked" and "your own machine only". The OWNER-1 default text (D:186) holds none of the three. So both must be opened; REPLACE 7 and the RULED section name both (`:964-972`), and keep the `WINDOWS_NO_HOST_TEXT` assertion from `:973` byte-equal. If the coordinator meant only `:964-969`, the brief cannot keep the promise.
Also under W3:
- `tests/dn_help.rs` (Unix-run, not named by the draft) rebuilds `coagentd --help` from the `USAGE` literal of `main.rs` (`dn_help.rs:26-43`, `:77`) and requires the line `On Windows:` and the Command Prompt intro and line after it (`:49-59`). The `main.rs:59-64` edit must keep those lines. REPLACE 3 adds `--test dn_help` to the Mac runs; REPLACE 9, 24 and 32 protect it.
- Two places outside `main.rs` repeat the notice and become false. Neither is in the draft's docs-pass list: `preview/demo/windows.md:69-70` ("this is the only check of the folder") and the comment `crates/coagent-daemon/src/engine.rs:416-417` ("one line saying it is the only check"). REPLACE 22 adds both.
- The doc comment of the Windows `impl DataDir` (`datadir.rs:842-846`, "No owner and no access list is read on Windows") and the section comment `:474-477` are not clearly OWNED. REPLACE 6 names them.

**F3. The promise "each Windows run-time check has a red control shown red on the PC" (D:15) is not met for the daemon's Windows tests (a NO GO at the check against the brief's own promise).** A6 (c) and (d) (D:116-117) name no red. The daemon's `coagent_red` mechanism is forbidden (`build.rs`, `scripts/red-controls-daemon.sh`; D:30). The mutated-copy text guards of (e) are Mac-only. REPLACE 18 gives them a PC red through a `coagent-ipc` `red_*` feature that makes A1's rule accept all, named from the daemon's command line as `--features coagent-ipc/<red>`. The daemon depends on `coagent-ipc` by path (`crates/coagent-daemon/Cargo.toml:27`). That cargo accepts a direct dependency's feature this way is REASONED and UNVERIFIED, so the block has the seat show it by a Mac type-check first.
A6 (d)'s owner half also cannot be built on the PC. An account without a restore privilege cannot set another SID as owner: WO-1 item 22 got `os error 1307` for SYSTEM, Administrators and a made-up SID (`NOTES/windows/2026-11-21_WO-1_results.md`, item 22). REPLACE 17 limits (d) to the access-list half and leaves the owner clause to the pure tests of (a).

**F4. Class (ii)'s list of refusing rights is a deny-list, and a deny-list fails open on any bit it forgot (for the coordinator to rule; the table was ruled "as drafted").** For a folder above the data folder, the draft refuses another account only for `DELETE`, `WRITE_DAC`, `WRITE_OWNER`, `FILE_ADD_SUBDIRECTORY`, `FILE_DELETE_CHILD`, generic write or all (D:93). Not on the list: `FILE_ADD_FILE`/`FILE_WRITE_DATA`, `FILE_WRITE_EA`, `FILE_WRITE_ATTRIBUTES`, `ACCESS_SYSTEM_SECURITY` and any bit not named. I found no attack through them on a non-empty folder (REASONED), but the safe shape is an allow-list. Another account may hold only read, execute, synchronize and read-control bits (the `FILE_GENERIC_READ | FILE_GENERIC_EXECUTE | GENERIC_READ | GENERIC_EXECUTE` set, numbers from the vendored source); any other bit refuses. A default profile does not give another account write on these folders (general knowledge, UNVERIFIED; WO-S0 reads it), so the allow-list costs no real folder. **Recommendation: change to the allow-list.** No block written, because it changes a ruled table: if ruled, replace the D:93 clause "(ii) refused only when the mask holds a right that lets the other account replace or rename the folder below (...)" with "(ii) refused when the mask holds any bit outside the read, execute, synchronize and read-control set".

**F5. A2's handle cannot open a folder as drafted, and the walk and the read are two opens (a Part 1 failure if missed).** Opening a FOLDER through `CreateFileW` needs `FILE_FLAG_BACKUP_SEMANTICS` (general knowledge, UNVERIFIED). The draft names only "the flag values" (D:97), and a cold seat that sets only `FILE_FLAG_OPEN_REPARSE_POINT` gets access denied on every folder in Part 1. Also, the walk tests attributes by path (`datadir.rs:883-884`) and A2 then opens the path again. REPLACE 13 makes the seat take the attributes from the SAME handle and refuse a reparse point or a wrong kind there, so the access list read belongs to the object judged. The race that remains is the same-user one already stated (`datadir.rs:855-856`, "anything that changes after the start").

**F6. Two text guards a cold seat trips with an ordinary refactor (`STOP Q3` otherwise).** `win_guards.rs` requires exactly ONE `#[cfg(windows)]` item whose first line begins `impl DataDir {` (`windows_item`, `win_guards.rs:131-143`, used at `:194` and `:205`), so a second Windows `impl DataDir` block for helpers fails two guards. It also requires `Ok(md) => win_check_dir(&md)?,` and `win_check_dir(&md)?;` each exactly once inside `open_windows`, compared as whole lines (`:196-197`, `lines_equal` at `:121`). The draft's W-5 (D:31) states the guards but not these traps. REPLACE 14 adds them to A3.

**F7. Impersonation changes two behaviours for the owner's own clients; neither is in the draft.** Both are in REPLACE 19, as REASONED and to be measured in Part 1.
- (a) An ELEVATED client of the same user is refused today, by the module's own note ("a client whose token this process cannot open ... is refused", `crates/coagent-ipc/src/windows.rs:83-84`, UNVERIFIED; README item 11 never ran, WO-1 item 11). At identification level its user SID equals ours, so I1 likely admits it.
- (b) A client that connected and closed before `accept` looked is admitted today, then read as end-of-stream (WO-1 item 18). With impersonation it is likely refused and counted.
Outside `coagent-ipc`, nothing reads `rejected_count` (`git grep rejected_count` over `crates` and `apps`: hits only in `coagent-ipc`'s README, `unix.rs` and its tests, `windows.rs:28`). So (b) is invisible to the product. WO-1's evidence for the same-user client (step 6, items 3 "Extra", 10, 21; `win_pipe` 4 passed) is all through the process-number path, so none of it carries over to I1 without Part 1.
On I0: every product client writes before it reads (`apps/desktop/src-tauri/src/client.rs:238-244`). If impersonation needs a read first, `accept` must read, which is a design change, so `STOP Q7` is right. From general knowledge (UNVERIFIED), Windows has error 1368, ERROR_CANNOT_IMPERSONATE, worded "until data has been read from that pipe". REPLACE 31 has the probe print the raw error number.

**F8. The Windows type-check recipe in Item 0 (4) is not complete enough for a cold seat.** `scripts/windows/README.md:1-21`, `:36-67` give only the build script and the cache folder; nowhere does it give the direct `cargo xwin check|clippy` form. The earlier lanes' recorded set-up is a space-free folder of links (the worktree path has spaces) to the project's `tools/cargo/bin`, `tools/rustup`, `tools/xwin-kit` and `tools/cargo/registry`, with a real `target-win/` (`5_Project_History/STATUS_WIN_FOLLOWUP.md:16-20`). It also needs `XWIN_CACHE_DIR` = the folder of `scripts/windows/build.sh:15`, `CARGO_NET_OFFLINE=true`, the kit's `bin` on `PATH`, and its own target folder (`STATUS_WIN_FOLLOWUP.md:81-84`; first in `STATUS_W_DAEMON.md:102-106`). REPLACE 4 points at it. That links folder sits outside `coagent/tools/tmp/ws/` (the draft's scratch rule, D:154). **For the coordinator to confirm:** the same exception those lanes used. Until confirmed, the block makes a refusal `STOP Q9` (REPLACE 25).

**F9. A refusal must tell the owner what to do; the draft's A5 does not require it.** The existing refusal texts name a category only (`datadir.rs:564-595`). When the app starts the daemon, the refusal goes to `<CoAgent>\service\coagentd.log` (`service/daemon.rs:290-292`); what the app shows the owner is NOT ESTABLISHED. REPLACE 16 requires each new text to say what he can do: list only his account, SYSTEM and Administrators on the folder's Security tab, or start with a new data folder inside his profile, or make the folder his own.

**F10. Does the app or the installer make a folder this check then refuses? Not by itself, as read.**
- The installer creates no folder and only asks the daemon: `ctl` (`hooks.nsh:61`, `:68`) goes through `ipc_path` only (`main.rs:359`), and `redirect-check` (`hooks.nsh:109`) never calls `open_windows` (`datadir.rs:1088`). So neither is touched by the new check, and the uninstall path is unchanged.
- The app never creates the data folder (`client.rs:272-303`, "The app never creates it: the daemon does"). It makes `<CoAgent>` and `service/` (`service/daemon.rs:285-288`), which inherit from `AppData\Local`.
- So a fresh data folder is refused only if what it inherits from `AppData\Local\CoAgent` grants another account. WO-S0 steps 2 and 3 show that. `COAGENT_APP_DATA_DIR` (`client.rs:290`) can name any folder, which still has to pass the existing profile rule.

**F11. RULING-W1 needs more than "made private once" for a cold seat.** `base()` only returns a path (`win_support/mod.rs:22-24`). The folder is made by `scratch_in`'s `create_dir_all(parent)` (`:29`), and `base()` is also called by `remove_scratch` (`:44`). So "once" means: make the folder and set its access list behind a `OnceLock` inside `base()`. The SID comes from A2's new public function. The `icacls` switches must be quoted from Microsoft's page. The Part 1 order's RULES must name the access-list changes the tests make on their own folders, because the earlier orders' RULES forbid "setting" changes. The RULED section and REPLACE 20 say this.
It is likely needed. On the PC, every order's target folder is new under `C:\c2c\` (WO-G2 step 2), and a folder under a drive root commonly inherits "Authenticated Users" and "Users" entries (general knowledge, UNVERIFIED, as the draft says at D:27). WO-S0 step 3 reads both a fresh folder and the folder WO-G2's tests actually used.

**F12. The seat's standing rules are not the model's "with only these changes" (D:151).** Compared with `B/2026-11-29_coagent_GATE-BIND_brief.md:158-171`, the draft dropped:
- from Names and redaction (`:163`): the spellings "(plain, backslash-escaped, URL-encoded, slug)", "no session, tool-use, request or message id", the kinds of the two planted controls, "Tool outside the repository", and "Hits on lines byte-identical to a base line are reported as such";
- the "no never/every/only/always without a row" clause of the Words rule (`:168`; the draft has it only in A5);
- "What wakes the coordinator" (`:171`).
The header also lacks the model's `git fetch origin` before the cut and the "NEW seat ... Opus" sentence (`:3`). REPLACE 2 and REPLACE 26 to 30 restore them.

**F13. Smaller points.**
- Part D omits the BACKLOG entry "Windows caller check: a process id can be reused between connect and lookup" (`BACKLOG.md:858`), which I1 resolves for the listener side (REPLACE 23).
- A mapped network drive letter passes the text rule (`datadir.rs:493-495` refuses only `\\` forms). The access list then read is the server's file list, not the share's. A drive-type test needs a feature that is not enabled (from memory `GetDriveTypeW` is in `Win32_Storage_FileSystem`; NOT READ in the vendored source). Left as a stated limit; WO-S0 step 5 records the profile drive's type.
- A state file is judged when it is `read` (A3), not at start. A file with an explicit entry for another account that the daemon writes but never reads is never judged. That falls under the stated limit "anything that changes after the start"; it should be said in BACKLOG (no block: the seat's BACKLOG entry for the limits covers it if the coordinator wants it named).

**Every cited line I re-read was true at the base**, with one wording note. Checked: `datadir.rs:470-472`, `:474-481`, `:539-562`, `:564-595`, `:722`, `:779-782`, `:786-801`, `:803-811`, `:842-846`, `:855-856`, `:861-901`, `:865`, `:907-919`, `:940-953`, `:975-986`, `:1035`, `:1043-1044`, `:1095`; `engine.rs:419-422`; `win_support/mod.rs:22-24`, `:58-69`; `win_rules.rs:963-972`; `main.rs:13-16`, `:59-64`; `win_guards.rs:5-10`, `:193-197`; `coagent-ipc` `windows.rs:1-5`, `:86-88`, `:306-363`, `:411-`, `:466-499`, `:587-614`, `:628-665`, `:747-789`; `lib.rs:33-47`; `Cargo.toml:18`, `:23-25`; `README.md:3`, `:21`, `:107-113`, `:118`; `client.rs:233-240`, `:272-303`; `service/daemon.rs:177-185`, `:285-304`; `docs/WINDOWS-TESTS.md:81-100`; BACKLOG `:163`, `:238`, `:858`, `:863`, `:874`, `:879`, `:884`, `:945`, `:1029`, `:1034`, `:1071`. The wording note: `BACKLOG.md:163` holds its title, "Windows named pipe: no caller-identity check, never run", inside a long first line that begins "(2026-11-21, WIN-IPC ADDENDUM 1 ..."; the draft's quote of it is right.

### The access-list rule as drafted, written out, and the attacks tried

Classes: (i) the data folder and `quarantine/`; (iii) a state file; (ii) a folder from the profile down to the data folder's parent.

| Case | (i) and (iii) | (ii) |
|---|---|---|
| Owner this user | pass | pass |
| Owner SYSTEM or Administrators | REFUSE (F1) | pass (the drafted table), but A4 refuses it for the profile folder itself |
| Owner another account | REFUSE | REFUSE |
| No access list at all (NULL DACL) | REFUSE | REFUSE |
| Empty access list | pass (nobody but the owner's implicit rights; the daemon's own I/O then fails) | pass |
| ALLOW for this user, SYSTEM, Administrators, any mask, inherited or not | pass | pass |
| ALLOW for CREATOR OWNER, inherit-only | pass | pass |
| ALLOW for any other SID (Everyone, Users, Authenticated Users, INTERACTIVE, OWNER RIGHTS, ALL APPLICATION PACKAGES, another local account, CREATOR OWNER not inherit-only), any mask, inherited, explicit or inherit-only | REFUSE | pass with read-class bits only; REFUSE with a listed right (F4: unlisted write bits pass) |
| DENY entries of any kind | ignored | ignored |
| Object, callback, audit or unknown entry types | REFUSE | REFUSE |

Attacks tried:
- An Everyone, Users or Authenticated Users read entry on a parent, inheritable: it arrives on the data folder as an inherited ALLOW, so the folder is refused. On a class (ii) folder, read passes, which is right: reading a parent lists names, and the data folder's own list is judged. The rule holds.
- A deny entry: it can neither make a folder acceptable nor refuse one. It holds; a deny against the user himself only breaks the daemon's I/O.
- Owner Administrators on a folder made from an elevated window: refused for good. Safe, but it locks the owner out (F1).
- A sync-redirected or network folder: `\\` forms are refused by the text rule; a mapped drive letter is judged on the server's file list and the share list is not seen (F13).
- A reparse point between the handle and the path: the handle is opened without following links, and a link someone else made is owned by its maker, so the owner rule refuses it. It holds better with F5.
- A race between check and use: only a holder of delete or write rights on a judged folder can swap something under it, and the rule refuses such holders other than this user, SYSTEM and Administrators. Changes after start stay the stated limit. It holds, as REASONED.

## REPLACE BLOCKS

### REPLACE 1 (the header line becomes a brief's, rulings bind)
<<<OLD
DRAFT for the coordinator (Friday). Not a brief yet: the section FOR THE COORDINATOR TO RULE holds every point the drafter could not settle; the brief becomes final when those are ruled and the OWNED/FORBIDDEN lists are adjusted to the rulings. Drafted 2026-12-11 by an in-session drafter under `B/2026-12-11_coagent_DRAFTER-COMMON.md`. Client: General. Project: CoAgent.
OLD>>>
<<<NEW
This brief is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Drafted 2026-12-11 by an in-session drafter under `B/2026-12-11_coagent_DRAFTER-COMMON.md`, read by a second reader (`B/2026-12-11_coagent_WIN-SECURITY_second-reader_findings.md`). The coordinator's rulings on the drafter's twelve open points and four owner items are the section RULED BY THE COORDINATOR, after the drafter's options; they bind. Where the body says "RULING-Wn" or "OWNER-n", read that ruling.
NEW>>>

### REPLACE 2 (the model's cut: a new seat, fetch first; GATE-BIND:3)
<<<OLD
**Header.** Lane `WIN-SECURITY`. Branch `win-security`, new worktree `coagent/worktrees/win-security`, cut from `origin/main` with no upstream (
OLD>>>
<<<NEW
**Header.** You are a NEW seat, WIN-SECURITY, with no memory of earlier seats; you run on Opus. Lane `WIN-SECURITY`. Branch `win-security`, new worktree `coagent/worktrees/win-security`, cut from `origin/main` after `git fetch origin` (as the model brief `B/2026-11-29_coagent_GATE-BIND_brief.md:3` does; say which commit you cut from), with no upstream (
NEW>>>

### REPLACE 3 (dn_help reads main.rs's USAGE literal, which RULING-W3 opens)
<<<OLD
`cargo test --locked -p coagent-daemon --test win_rules --test win_guards --test redirect_check` (they run on every system), counts quoted.
OLD>>>
<<<NEW
`cargo test --locked -p coagent-daemon --test win_rules --test win_guards --test redirect_check --test dn_help` (they build on the Mac; `dn_help` rebuilds `coagentd --help` from the `USAGE` literal of `main.rs` and needs the line `On Windows:` with the Command Prompt lines after it, `dn_help.rs:26-43`, `:49-59`, `:77`, and RULING-W3 lets you edit that literal), counts quoted.
NEW>>>

### REPLACE 4 (the type-check recipe a cold seat can follow, from the earlier lanes' records)
<<<OLD
The kit's cache path rule (no space, the owner's granted folder) binds you (`scripts/windows/README.md:57-67`).
OLD>>>
<<<NEW
The kit's cache path rule (no space, the owner's granted folder) binds you (`scripts/windows/README.md:57-67`). That README gives only the build script, not the direct `check`/`clippy` form; copy the earlier lanes' recorded set-up, found by their words: `5_Project_History/STATUS_WIN_FOLLOWUP.md:16-20` (a short folder of links with no space in its path, because the worktree's path has spaces, to the project's `tools/cargo/bin`, `tools/rustup`, `tools/xwin-kit` and `tools/cargo/registry`, with a real `target-win/` for the Windows type-checks) and `:81-84` (`XWIN_CACHE_DIR` = the folder named at `scripts/windows/build.sh:15`, `CARGO_NET_OFFLINE=true`, `PATH` with the kit's `bin`, its own target folder, run from the tree's folder), as `STATUS_W_DAEMON.md:102-106` did first. That links folder holds links and build output only and is the one folder outside your scratch folder, as it was for those lanes; if any rule of yours refuses it, `STOP Q9`. Nothing is installed or downloaded.
NEW>>>

### REPLACE 5 (RULING-W5 ruled: the windows-sys line stays)
<<<OLD
 and, only if RULING-W5 allows it, one feature name added to the `windows-sys` line (`Cargo.toml:18`).
OLD>>>
<<<NEW
; the `windows-sys` line (`Cargo.toml:18`) stays byte-equal (RULING-W5: no feature is added; a call that needs one is `STOP Q5`).
NEW>>>

### REPLACE 6 (the datadir.rs comments that state the old rule are named as OWNED)
<<<OLD
`WINDOWS_DIR_NOTICE` (`:481`) only as RULING-W3 says.
OLD>>>
<<<NEW
`WINDOWS_DIR_NOTICE` (`:481`) with its doc comment (`:479-480`), the section comment above it (`:474-477`), and the doc comment of the Windows `impl DataDir` (`:842-846`, "No owner and no access list is read on Windows"), each made true to what the lane builds (RULING-W3).
NEW>>>

### REPLACE 7 (RULING-W1 and RULING-W3 granted: the exact spans they open; both notice assertions)
<<<OLD
- `docs/WINDOWS-TESTS.md`.
- `BACKLOG.md` and `docs/M0-OUTCOMES.md`: append only, the base file a byte prefix of the head file, both sides kept at a merge.
OLD>>>
<<<NEW
- `docs/WINDOWS-TESTS.md`.
- RULING-W1 (granted): in `crates/coagent-daemon/tests/win_support/mod.rs`, the body of `base()` (`:21-24`) and only the `use` lines it needs; nothing else in the file.
- RULING-W3 (granted): in `crates/coagent-daemon/tests/win_rules.rs`, inside the one test function `the_windows_notice_and_refusal_texts` (`:963-`), the `assert_eq!` on `WINDOWS_DIR_NOTICE` (`:964-969`) AND the needle loop under it (`:970-972`: its needles "the only check" and "NOT checked" cannot stay true); the `WINDOWS_NO_HOST_TEXT` assertion from `:973` on stays byte-equal. In `crates/coagent-daemon/src/main.rs`, text only: the module notes `:13-16` and the Windows lines of the `USAGE` literal `:59-64`; the line `  On Windows:` and the Command Prompt lines stay byte-equal (`tests/dn_help.rs:49-59` finds them). Another lane may add one command arm elsewhere in `main.rs`: a different hunk; at a merge both are kept.
- `BACKLOG.md` and `docs/M0-OUTCOMES.md`: append only, the base file a byte prefix of the head file, both sides kept at a merge.
NEW>>>

### REPLACE 8 (FORBIDDEN: main.rs except RULING-W3's two places)
<<<OLD
`store.rs`, `main.rs` (sister lanes or nobody), and every other source file;
OLD>>>
<<<NEW
`store.rs`, `main.rs` outside the two text places of RULING-W3 (sister lanes or nobody), and every other source file;
NEW>>>

### REPLACE 9 (FORBIDDEN: the opened test spans, and dn_help named)
<<<OLD
every existing daemon test, above all `tests/win_rules.rs`, `tests/win_datadir.rs`, `tests/win_guest.rs`, `tests/win_guards.rs`, `tests/win_support/mod.rs`, `tests/win_redirect_check.rs`, `tests/redirect_check.rs`;
OLD>>>
<<<NEW
every existing daemon test, above all `tests/win_rules.rs` (outside RULING-W3's two assertions), `tests/win_datadir.rs`, `tests/win_guest.rs`, `tests/win_guards.rs`, `tests/win_support/mod.rs` (outside `base()`, RULING-W1), `tests/win_redirect_check.rs`, `tests/redirect_check.rs`, `tests/dn_help.rs`;
NEW>>>

### REPLACE 10 (the widening is done, not pending)
<<<OLD
RULING-W1 and RULING-W3 may widen this list by named lines; nothing else does.
OLD>>>
<<<NEW
RULING-W1 and RULING-W3 (both granted) open exactly the spans named under OWNED; nothing else does.
NEW>>>

### REPLACE 11 (A1's table is ruled)
<<<OLD
The exact rule is RULING-W2's; the drafter's recommended table:
OLD>>>
<<<NEW
The rule is RULING-W2's, ruled as the drafter's table below:
NEW>>>

### REPLACE 12 (STOP Q6 covers the owner cases the census may show, and a fresh folder)
<<<OLD
If Part 0 shows that the owner's real `AppData\Local\CoAgent\data` (or its parent) would be refused by the table, `STOP Q6` with the census lines: the rule is not changed by the seat.
OLD>>>
<<<NEW
If Part 0 (work order WO-S0, its results by addendum) shows that the owner's real profile folder, `AppData`, `AppData\Local`, `AppData\Local\CoAgent` or `AppData\Local\CoAgent\data` would be refused by the table or by A4 (an owner that is not this user counts: for example SYSTEM on the profile folder, or Administrators on a folder made from an elevated window), or that a folder made fresh under one of them would be, `STOP Q6` with the census lines: the rule is not changed by the seat.
NEW>>>

### REPLACE 13 (A2: a folder needs backup semantics to open; judge the object the handle holds; RULING-W7 ruled)
<<<OLD
read through a HANDLE opened without following a reparse point (std `OpenOptions` with `std::os::windows::fs::OpenOptionsExt::access_mode` and `custom_flags`, the flag values as local constants with their vendored file and line),
OLD>>>
<<<NEW
read through a HANDLE opened without following a reparse point (std `OpenOptions` with `std::os::windows::fs::OpenOptionsExt::access_mode` (`READ_CONTROL`) and `custom_flags` (`FILE_FLAG_OPEN_REPARSE_POINT`, and `FILE_FLAG_BACKUP_SEMANTICS`, without which, from general knowledge and UNVERIFIED, a folder cannot be opened at all: read Microsoft's `CreateFileW` page that day and quote it), the values as local constants with their vendored file and line); from the SAME handle, its metadata (`File::metadata`, then `std::os::windows::fs::MetadataExt::file_attributes`): a reparse-point attribute, or a kind other than the one judged (a folder, or a file for class (iii)), is a refusal, so the access list read is the one of the object judged,
NEW>>>

### REPLACE 14 (A3: the two win_guards traps a new helper falls into)
<<<OLD
Keep W-5's guarded lines exactly as they are.
OLD>>>
<<<NEW
Keep W-5's guarded lines exactly as they are. Two traps a new helper falls into: `win_guards.rs` requires exactly ONE `#[cfg(windows)]` item whose first line begins `impl DataDir {` (`windows_item`, `win_guards.rs:131-143`, used at `:194` and `:205`), so put new helpers in free `#[cfg(windows)]` functions, never in a second `impl DataDir` block; and the lines `Ok(md) => win_check_dir(&md)?,` and `win_check_dir(&md)?;` must each stay exactly once inside `open_windows` (`:196-197`, compared as whole lines by `lines_equal`, `:121`), so a new check there never writes either line again.
NEW>>>

### REPLACE 15 (A4 as ruled: RULING-W2 (a))
<<<OLD
- **A4. `USERPROFILE` no longer taken on trust** (RULING-W2). Recommended option (a): the profile folder must pass class (ii) with owner this user (the owner rule of class (i)), judged by A2's read; `win_profile_from_env` unchanged (W-3). Option (b) adds a comparison of `USERPROFILE`'s text with the system's profile folder for this token (`GetUserProfileDirectoryW`, feature `Win32_UI_Shell`, RULING-W5) and breaks every made-up profile of the existing tests (W-1).
OLD>>>
<<<NEW
- **A4. `USERPROFILE` no longer taken on trust** (RULING-W2, ruled (a)): the folder `USERPROFILE` names must be owned by this user and pass class (ii), judged by A2's read; `win_profile_from_env` unchanged (W-3); no comparison with the system's own profile folder (no `GetUserProfileDirectoryW`, no new feature). If the census shows that the real profile folder's owner is not this user, that is `STOP Q6` (A1), never a change of the rule by the seat.
NEW>>>

### REPLACE 16 (A5: a refusal says what the owner can do; OWNER-1 ruled)
<<<OLD
- **A5. Texts.** The new refusal categories' texts and the notice (RULING-W3, OWNER-1).
OLD>>>
<<<NEW
- **A5. Texts.** The new refusal categories' texts and the notice (RULING-W3; OWNER-1 ruled: build behind the default notice text of OWNER-1 below, word for word). Every new refusal text names the category AND what the owner can do next, in plain words, so a refusal never leaves him without a way forward: for an entry of another account, that only his own account, SYSTEM and Administrators may be listed on that folder's Security tab, or that he may start CoAgent with a new data folder inside his profile folder; for a wrong owner, that the folder must belong to his own account. No path, no account name and no SID in any text.
NEW>>>

### REPLACE 17 (A6 (d): the owner half cannot be built on the PC; WO-1 item 22)
<<<OLD
  - (d) Windows, daemon: a profile folder whose owner is not us, or which grants Users the right to delete children, is refused (A4 option a).
OLD>>>
<<<NEW
  - (d) Windows, daemon: a profile folder which grants Users the right to delete children is refused (A4). The owner half cannot be built on the PC: an account without a restore privilege cannot set another SID as owner (WO-1 item 22: `os error 1307` for SYSTEM, Administrators and a made-up SID; `NOTES/windows/2026-11-21_WO-1_results.md`), so the owner clause is proven by (a) only; say so in STATUS and in BACKLOG's entry for Part 3.
NEW>>>

### REPLACE 18 (PC reds for the daemon's Windows tests (c) and (d))
<<<OLD
  - (e) every system, daemon `win_acl_*`: text guards
OLD>>>
<<<NEW
  - PC reds for (c) and (d): one `red_*` feature of `coagent-ipc` that makes A1's rule accept every owner and every list (added to the release refusal, `crates/coagent-ipc/src/lib.rs:41-47`), run on the PC as `cargo test --locked -p coagent-daemon --features coagent-ipc/<that feature> --test <the win_acl_ file> -- --exact <test>`: each test of (c) and (d) must FAIL on its own assertion text. That cargo accepts a feature of a direct dependency named this way is REASONED from cargo's `--features` rules and UNVERIFIED: show it on the Mac first with the same `--features` on a Windows type-check (the daemon depends on `coagent-ipc` by path, `crates/coagent-daemon/Cargo.toml:27`); if it is refused, `STOP Q<n>`.
  - (e) every system, daemon `win_acl_*`: text guards
NEW>>>

### REPLACE 19 (I1: what changes for the owner's own clients; client writes first)
<<<OLD
`other_end_user_sid(…, OtherEnd::Server)` in `connect` (`:656`) stays:
OLD>>>
<<<NEW
Two changes for clients of the owner's own account, to be measured in Part 1 and written in README and BACKLOG: an ELEVATED client of the same user, refused today because its process token may not open (module notes `windows.rs:83-84`, UNVERIFIED; README item 11 never ran), is likely admitted through impersonation (same user SID; REASONED); and a client that opened and closed before `accept` looked, admitted today and then read as end-of-stream (WO-1 item 18), is likely refused and counted, since no client is left to impersonate (REASONED). Outside `coagent-ipc` no code reads `rejected_count` (`git grep rejected_count` over `crates` and `apps` at the base: hits only in `coagent-ipc`), so the count is the only visible difference. Every product client writes before it reads (`apps/desktop/src-tauri/src/client.rs:238-244`): if I0 shows that impersonation needs a read first, `accept` would have to read, so `STOP Q7`. `other_end_user_sid(…, OtherEnd::Server)` in `connect` (`:656`) stays:
NEW>>>

### REPLACE 20 (Part 1: RULING-W1 granted; the tests' own access-list changes named in the order's RULES)
<<<OLD
If Part 0 showed the test base inherits other accounts' entries, the order's step that prepares the test base is whatever RULING-W1 rules, written as an exact command with its exit code checked.
OLD>>>
<<<NEW
RULING-W1 (a) is granted: if the census shows the test base inherits other accounts' entries, `win_support::base()` makes it private itself, so the order has no preparing step. The order's RULES then say in one sentence that the tests (A6 (b) to (d), and `base()`) change the access lists of folders they make inside the order's own folder with `icacls`, and that the helper makes no access-list change by hand.
NEW>>>

### REPLACE 21 (Part 0 is sent ahead as WO-S0; RULING-W12 YES)
<<<OLD
- **Part 0, the access-list census (read only; no build; can go BEFORE the lane's code, and the drafter recommends it does: RULING-W12).**
OLD>>>
<<<NEW
- **Part 0, the access-list census (read only; no build): SENT AHEAD of the lane as work order WO-S0 (RULING-W12); its results reach you by addendum, and A1's `STOP Q6` test, RULING-W1's need and RULING-W4 rest on them. Do not write A3 before that addendum is in.** What it reads, for the record (the order as sent is the text in `B/2026-12-11_coagent_WIN-SECURITY_second-reader_findings.md`, section WORK ORDER WO-S0; where it and the list below differ, the sent order is what ran):
NEW>>>

### REPLACE 22 (the docs pass: two more places that repeat the notice; main.rs is now the lane's)
<<<OLD
- STATUS, heading "FOR THE DOCS PASS": the replacement lines for `docs/DAEMON.md` §6a (`:648-652`, `:699-712`) and for `main.rs:13-16`, `:59-64`, quoted old and new, for whoever owns those files next.
OLD>>>
<<<NEW
- STATUS, heading "FOR THE DOCS PASS": the replacement lines, quoted old and new, for whoever owns those files next, for `docs/DAEMON.md` §6a (`:648-652`, `:699-712`), `preview/demo/windows.md:69-70` (it quotes the notice: "this is the only check of the folder"), and the comment `crates/coagent-daemon/src/engine.rs:416-417` ("one line saying it is the only check"). `main.rs` is not in this list: RULING-W3 lets the lane change its two places itself.
NEW>>>

### REPLACE 23 (BACKLOG: the process-id reuse entry is resolved on the listener side)
<<<OLD
one resolution entry each for `:874`, `:879`, `:863`, `:945`, `:1029`, `:1034`, and `:884` if I3 runs,
OLD>>>
<<<NEW
one resolution entry each for `:874`, `:879`, `:863`, `:945`, `:1029`, `:1034`, `:858` (the listener side only: the client's process half in `connect` keeps that limit; say so), and `:884` if I3 runs,
NEW>>>

### REPLACE 24 (protected list follows RULINGS W1 and W3; dn_help protected)
<<<OLD
`crates/coagent-daemon/src/{engine.rs, main.rs, gate.rs, ipc.rs, store.rs, lib.rs}`, `crates/coagent-daemon/tests/{win_rules.rs, win_datadir.rs, win_guest.rs, win_guards.rs, win_redirect_check.rs, redirect_check.rs, win_support/mod.rs}`,
OLD>>>
<<<NEW
`crates/coagent-daemon/src/{engine.rs, gate.rs, ipc.rs, store.rs, lib.rs}`, `crates/coagent-daemon/tests/{win_datadir.rs, win_guest.rs, win_guards.rs, win_redirect_check.rs, redirect_check.rs, dn_help.rs}`,
NEW>>>

### REPLACE 25 (a stop for the type-check set-up, as REPLACE 4 refers to it)
<<<OLD
`STOP Q8` (f)'s red cannot be told apart on one account (once).
OLD>>>
<<<NEW
`STOP Q8` (f)'s red cannot be told apart on one account (once). `STOP Q9` the Windows type-check needs a folder or a tool that the earlier lanes' set-up of Item 0 (4) does not name, or a rule of yours refuses that set-up (once).
NEW>>>

### REPLACE 26 (Names and redaction as the model words it, GATE-BIND:163)
<<<OLD
- **Names and redaction.** No person's name, account name, machine name, mail address, home path or workspace path, in any spelling, in any committed file or commit message;
OLD>>>
<<<NEW
- **Names and redaction.** No person's name, account name, machine name, mail address, home path or workspace path, in any spelling (plain, backslash-escaped, URL-encoded, slug), in any committed file or commit message; no session, tool-use, request or message id;
NEW>>>

### REPLACE 27 (the model's planted-control kinds and base-line hits, GATE-BIND:163)
<<<OLD
plus two planted controls the scan must find. Output quoted in STATUS.
OLD>>>
<<<NEW
plus two planted controls (a planted line in a scratch copy of one file, and a planted binary) that the scan must find. Tool outside the repository; output quoted in STATUS. Hits on lines byte-identical to a base line are reported as such.
NEW>>>

### REPLACE 28 (what wakes the coordinator, GATE-BIND:171)
<<<OLD
a difference in an invariant: the question in STATUS, last line `STOP Q<n>`. Do not guess.
OLD>>>
<<<NEW
a difference in an invariant: the question in STATUS, last line `STOP Q<n>`. Do not guess. What wakes the coordinator: the last line of your STATUS file; a question written anywhere else is not seen.
NEW>>>

### REPLACE 29 (the never/every/only clause of the model's Words rule, GATE-BIND:168)
<<<OLD
and say what was measured and no more.
OLD>>>
<<<NEW
and say what was measured and no more: no "never", "every", "only" or "always" without a row that covers the whole space it speaks of ("measured on these shapes" otherwise).
NEW>>>

### REPLACE 30 (the copy note made true: what was restored)
<<<OLD
the card-id sentence of its `:168` removed (it named that lane's card ids). NOT byte-checked by program:
OLD>>>
<<<NEW
the card-id sentence of its `:168` removed (it named that lane's card ids); the model's list of heavy scripts replaced by this lane's heavy runs. The second reader restored four clauses the draft had dropped: the spellings and ids of Names and redaction, the planted controls' kinds and the base-line hits, what wakes the coordinator, and the never/every/only clause of the Words rule. NOT byte-checked by program:
NEW>>>

### REPLACE 31 (I0 prints the raw OS error; a read-first need is a real possibility)
<<<OLD
It prints both outcomes (OS error or "same SID as ours").
OLD>>>
<<<NEW
It prints both outcomes (the raw OS error number, or "same SID as ours"; from general knowledge and UNVERIFIED, Windows has an error 1368, ERROR_CANNOT_IMPERSONATE, worded "until data has been read from that pipe", so a read-first need is a real possibility, not a remote one).
NEW>>>

### REPLACE 32 (invariant for the three files the rulings open)
<<<OLD
- In `datadir.rs`: every byte outside the OWNED items equal,
OLD>>>
<<<NEW
- `main.rs`, `tests/win_rules.rs`, `tests/win_support/mod.rs` (opened by RULING-W3 and RULING-W1): every hunk of `git diff <base>...HEAD` on each lies inside the spans named under OWNED, shown by a program with a control (a change planted outside a span, in a scratch copy, must be reported); `cargo test --locked -p coagent-daemon --test dn_help` green at the head.
- In `datadir.rs`: every byte outside the OWNED items equal,
NEW>>>

### REPLACE 33 (the drafter's options are kept as the record)
<<<OLD
## FOR THE COORDINATOR TO RULE (each with options and the drafter's recommendation)
OLD>>>
<<<NEW
## THE DRAFTER'S OPTIONS (kept as the record; the section RULED BY THE COORDINATOR below binds)
NEW>>>

### REPLACE 34 (the coordinator's rulings, written in)
<<<OLD
- **RULING-W12. Send Part 0 (the census) now, before the seat starts.** It needs no code and decides RULINGS W1, W2's table and W4. **Recommended: yes.**
OLD>>>
<<<NEW
- **RULING-W12. Send Part 0 (the census) now, before the seat starts.** It needs no code and decides RULINGS W1, W2's table and W4. **Recommended: yes.**

## RULED BY THE COORDINATOR (2026-12-11; these bind)
- **RULING-W1: GRANTED in principle, final after the census.** `crates/coagent-daemon/tests/win_support/mod.rs` `base()` joins OWNED (section 4) so the base folder is made private ONCE; no assertion of any test changes. How: on its first call `base()` makes the folder (`std::fs::create_dir_all`) and, behind a `OnceLock`, runs ONE `icacls` command on it that removes the inherited entries and grants full control, inherited by folders and files, to this user's SID (read at run time through A2's public function, never printed; the daemon already depends on `coagent-ipc`, `crates/coagent-daemon/Cargo.toml:27`), to SYSTEM (`*S-1-5-18`) and to Administrators (`*S-1-5-32-544`), its exit code asserted to be 0; every later call returns the path only. The switches are taken from Microsoft's `icacls` page read that day and quoted (from general knowledge, UNVERIFIED: `/inheritance:r` and `/grant:r *<SID>:(OI)(CI)F`). `scratch_in` (`:26-34`), `remove_scratch` (`:41-48`) and the rest of the file stay byte-equal. If the census (WO-S0 step 3) shows that a folder made under an order's folder inherits no entry for another account, `base()` is NOT changed, and STATUS says so.
- **RULING-W2: (a), as recommended.** The folder `USERPROFILE` names must be owned by this user and pass the access-list rule (class (ii)); `win_profile_from_env` unchanged; no comparison with the system's profile folder. A1's table as drafted. A census that contradicts either is `STOP Q6`.
- **RULING-W3: GRANTED.** The notice constant; its assertion in `tests/win_rules.rs`, meaning the `assert_eq!` at `:964-969` and the needle loop at `:970-972`, both on the notice inside the one test function; and the `main.rs` text at `:13-16` and `:59-64` (text only). The new notice is OWNER-1's default text, word for word. Another lane may later add one command arm elsewhere in `main.rs`: a different hunk.
- **RULING-W4: (a), refuse only, as recommended.** If the census shows that a folder made fresh under `AppData\Local\CoAgent` would be refused, (b) applies as the drafter wrote it, confirmed by the addendum that carries the census.
- **RULING-W5:** nothing is added to the `windows-sys` line; a needed feature is `STOP Q5`.
- **RULING-W6: (a). RULING-W7: (a), the handle. RULING-W8: (a), `open_temp` unchanged. RULING-W9: (a):** Parts 0 and 1 are the merge condition; Part 3 lands later by its own addendum, BACKLOG keeping its entry open. **RULING-W10: (a)** after Part 1, else (b). **RULING-W11: (a)**, words only.
- **RULING-W12: YES.** Part 0 is sent now, as work order WO-S0, ahead of the lane.
- **OWNER-1:** build behind the drafted default notice text and refusal texts written as A5 says; they are shown to the owner at landing. **OWNER-2:** the second account stays the LAST part (Part 3) and is his act; the PC helper creates no account and handles no login. **OWNER-3:** the default stands: SYSTEM and Administrators are allowed, and the notice says so. **OWNER-4:** not asked now; README items 11 and 20 stay listed as open.
NEW>>>

## WORK ORDER WO-S0 (send as is)

Send with `2_Project_Files/friday/windows_wo_send.sh '<the SUBJECT line below, without "SUBJECT: ">' <a file holding the text between the markers>` (no attachment). The body holds no `<<` and its WHERE folder (`C:\c2c\s0`) is not on a DO NOT TOUCH line, so the sender's two guards pass (`windows_wo_send.sh:20`, `:21-38`; run with `WO_DRY=1` first). The DO NOT TOUCH list copies WO-G2's (its line 7) plus `C:\c2c\g2` itself. Any folder made under `C:\c2c` after WO-G2 is covered by "nor any other folder that already exists". Every PowerShell form below is UNRUN, by the reader and by Friday.

<<<WO-S0-BEGIN
From Friday (the Mac coordinator). Results and questions go by mail to friday-laptop-agent@agentmail.to.
SUBJECT: [Friday -> Windows agent] WO-S0 (read-only census: owner and access list of the data folders and the test folders; no build)

WO-S0. Reply subject: [Windows agent - Friday] WO-S0 results. No code, no build, no test. This order READS who owns a few folders and who may open them, and makes one empty folder and one small file of its own to see what a new folder gets by default. A coming change will make CoAgent refuse a data folder that another account of this PC can open; before that rule is written, Friday must see the real folders. EVERY COMMAND BELOW IS UNRUN BY FRIDAY.

WHERE. C:\c2c\s0 only. It must be ABSENT when you start; you create it in step 0. Everything this order makes goes inside it.
DO NOT TOUCH C:\c2c\g2, C:\c2c\pg, C:\c2c\mP1, C:\c2c\mP1m, C:\c2c\woP1, C:\c2c\pkwalk, C:\c2c\pkrmdir, C:\c2c\logs, C:\c2c\tP1, C:\c2c\pkkit, nor any other folder that already exists under C:\c2c (write nothing in them; step 3 only READS the access list of the drive root, of C:\c2c and of one test folder inside C:\c2c\g2).
DO NOT TOUCH the owner's real profile <PROFILE>: steps 2 and 4 only READ owners and access lists there and list the file names of one folder; nothing there is opened for writing, changed, moved or deleted.

RULES. No Administrator: never "Run as administrator", never answer an elevation prompt. Install nothing (a missing tool is reported, never added). No setting, registry, firewall, permission or account change anywhere: no Set-Acl, no takeown, and icacls ONLY with a folder or file name and no switch at all (every icacls switch is forbidden in this order). The registry is READ once, in step 5. No model run. Run no CoAgent program, installer or uninstaller. Commit nothing, push nothing. Never repair, never retry another way. Any dialog or prompt: do not answer it, record its exact words, STOP. If a step seems to need any of these, STOP and mail. Delete nothing. No network.
NAMES. These commands print account names, SIDs and paths. Every block from step 1 on begins with DEF, which defines a function R, and passes ALL its output through R before anything is shown or saved. R puts <PROFILE> for your profile path, <ACCOUNT> for your DOMAIN\name, <PC> for this machine's name, <USER> for your user name, <ME> for your own SID, and <MACHINE-SID> for the machine part of the other local accounts' SIDs: another local account then reads <MACHINE-SID>-1002, and built-in groups such as S-1-5-32-545 stay as they are, which is what Friday needs. Send only what R printed. Step 6 checks the saved files for anything R missed.
SHELL. Every [pwsh] block is ONE call to your PowerShell tool and is self-contained. Where a block begins with DEF, type in place of DEF this line, exactly, then the rest of the block:
$me = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value; $mach = $me.Substring(0, $me.LastIndexOf('-')); function R([string]$t) { $f = @($env:USERPROFILE, "$env:USERDOMAIN\$env:USERNAME", $env:COMPUTERNAME, $env:USERNAME, $me, $mach); $r = @('<PROFILE>', '<ACCOUNT>', '<PC>', '<USER>', '<ME>', '<MACHINE-SID>'); for ($k = 0; $k -lt 6; $k++) { if ("$($f[$k])".Length -ge 3) { $t = $t -ireplace [regex]::Escape($f[$k]), $r[$k] } }; $t }; function A([string]$p) { '--- ' + $p; if (-not (Test-Path -LiteralPath $p)) { 'ABSENT'; return }; $i = Get-Item -Force -LiteralPath $p; 'attributes: ' + $i.Attributes + ' | linktype: ' + $i.LinkType; $a = Get-Acl -LiteralPath $p; 'owner: ' + $a.Owner; 'protected: ' + $a.AreAccessRulesProtected; 'sddl: ' + $a.Sddl; icacls $p; 'icacls exit ' + $LASTEXITCODE }
Do not save DEF or any block to a file. A failed step does NOT stop the order unless the step says STOP; go on to the next.

0. START.
[pwsh] Test-Path C:\c2c\s0
 -> False. True: send Get-ChildItem -Force C:\c2c\s0 | Select-Object FullName,Length, then STOP.
[pwsh] New-Item -ItemType Directory C:\c2c\s0, C:\c2c\s0\out | Out-Null; Test-Path C:\c2c\s0\out
 -> True.

1. WHO RUNS THIS SHELL.
[pwsh] DEF; & { 'elevated: ' + ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator); whoami /user; 'whoami exit ' + $LASTEXITCODE; whoami /groups /fo csv | Select-String -SimpleMatch -Pattern 'S-1-5-32-544', 'S-1-5-32-545', 'S-1-5-11', 'S-1-5-4"', 'S-1-16-'; 'groups exit ' + $LASTEXITCODE } 2>&1 | Out-String -Width 400 | ForEach-Object { R $_ } | Tee-Object C:\c2c\s0\out\S1.txt
 -> "elevated: False" (True: STOP; this order must not run in an elevated window). Then the whoami /user table with one row (<ACCOUNT> and <ME>), "whoami exit 0", then up to five CSV lines (Administrators, Users, Authenticated Users, INTERACTIVE, and the Mandatory Label line, expected "Medium Mandatory Level"), "groups exit 0". Administrators absent, or marked "Group used for deny only", are both answers.

2. THE PROFILE FOLDERS (read only).
[pwsh] DEF; & { foreach ($p in @($env:USERPROFILE, "$env:USERPROFILE\AppData", "$env:USERPROFILE\AppData\Local", "$env:USERPROFILE\AppData\Local\CoAgent", "$env:USERPROFILE\AppData\Local\CoAgent\data", "$env:USERPROFILE\AppData\Local\CoAgent\data\quarantine", "$env:USERPROFILE\AppData\Local\CoAgent\plugin", (Split-Path -Parent $env:USERPROFILE))) { A $p } } 2>&1 | Out-String -Width 400 | ForEach-Object { R $_ } | Tee-Object C:\c2c\s0\out\S2.txt
 -> eight blocks, each beginning "--- <path>": either ABSENT, or the lines attributes, owner, protected and sddl, then the icacls listing (one line per entry, then "Successfully processed 1 files; Failed processing 0 files") and "icacls exit 0". An error from Get-Acl or icacls on one folder: keep it whole, go on.

3. A NEW FOLDER AS THE TESTS MAKE THEM, AND THE LAST TEST RUN'S.
[pwsh] DEF; New-Item -ItemType Directory C:\c2c\s0\t\tmp\wd\probe | Out-Null; Set-Content -LiteralPath C:\c2c\s0\t\tmp\wd\probe\f.txt -Value 'probe'; $ps = @('C:\', 'C:\c2c', 'C:\c2c\s0', 'C:\c2c\s0\t\tmp\wd', 'C:\c2c\s0\t\tmp\wd\probe', 'C:\c2c\s0\t\tmp\wd\probe\f.txt', 'C:\c2c\g2\t\tmp\wd'); if (Test-Path -LiteralPath 'C:\c2c\g2\t\tmp\wd') { $pf = Get-ChildItem -Force -Directory -LiteralPath 'C:\c2c\g2\t\tmp\wd' -Filter 'prof*' | Select-Object -First 1; if ($pf) { $ps += $pf.FullName } }; & { foreach ($p in $ps) { A $p } } 2>&1 | Out-String -Width 400 | ForEach-Object { R $_ } | Tee-Object C:\c2c\s0\out\S3.txt
 -> seven or eight blocks of the same form as step 2. C:\c2c\g2\t\tmp\wd is where WO-G2's tests made their folders: only read here, and ABSENT is an answer. The last block, if there is one, is a made-up profile folder those tests left (a name beginning "prof").

4. THE DATA FOLDER'S OWN FILES (only if that folder exists).
[pwsh] DEF; $d = "$env:USERPROFILE\AppData\Local\CoAgent\data"; & { if (-not (Test-Path -LiteralPath $d)) { 'ABSENT'; return }; Get-ChildItem -Force -LiteralPath $d | ForEach-Object { $_.Mode + ' ' + $_.Length + ' ' + $_.Name }; foreach ($f in @(Get-ChildItem -Force -File -LiteralPath $d | Select-Object -First 8)) { '--- ' + $f.Name; $a = Get-Acl -LiteralPath $f.FullName; 'owner: ' + $a.Owner; 'sddl: ' + $a.Sddl } } 2>&1 | Out-String -Width 400 | ForEach-Object { R $_ } | Tee-Object C:\c2c\s0\out\S4.txt
 -> ABSENT, or one line per entry of the data folder (mode, size, name), then for up to eight files a "--- <name>" line with its owner and sddl. No file's content is read.

5. WHERE WINDOWS RECORDS THE PROFILE (True/False lines only).
[pwsh] DEF; & { $reg = (Get-ItemProperty -LiteralPath "HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList\$me" -Name ProfileImagePath -ErrorAction SilentlyContinue).ProfileImagePath; 'registry profile path found: ' + [bool]$reg; 'USERPROFILE equals it, exact case: ' + ($env:USERPROFILE -ceq $reg); 'USERPROFILE equals it, any case: ' + ($env:USERPROFILE -ieq $reg); 'USERPROFILE equals GetFolderPath(UserProfile), exact case: ' + ($env:USERPROFILE -ceq [Environment]::GetFolderPath('UserProfile')); $v = [System.IO.DriveInfo]::new($env:USERPROFILE.Substring(0, 3)); 'profile drive type: ' + $v.DriveType + ' | file system: ' + $v.DriveFormat } 2>&1 | Out-String -Width 400 | ForEach-Object { R $_ } | Tee-Object C:\c2c\s0\out\S5.txt
 -> five lines: True or False four times, then "profile drive type: Fixed | file system: NTFS" or what it really says.

6. END, AND THE NAMES CHECK.
[pwsh] Get-ChildItem -Recurse -Force C:\c2c\s0 | Select-Object FullName,Length
 -> C:\c2c\s0\out with S1.txt to S5.txt, and C:\c2c\s0\t\tmp\wd\probe\f.txt with the folders above it; nothing else.
[pwsh] DEF; $w = @($env:USERNAME, $env:COMPUTERNAME, $me, $mach) | Where-Object { "$_".Length -ge 3 }; 'control: ' + @("x $env:USERNAME x" | Select-String -SimpleMatch -Pattern $w).Count; 'names left in the saved files: ' + @(Select-String -Path C:\c2c\s0\out\*.txt -SimpleMatch -Pattern $w).Count
 -> "control: 1" and "names left in the saved files: 0". Control not 1: the check is broken; send no saved file, STOP. Names left not 0: send no saved file and no output of steps 1 to 5, only these two lines and the file names, then STOP.
Leave everything in place.

RESULTS MAIL. Attach S1.txt to S5.txt from C:\c2c\s0\out WHOLE. If your mail tool cannot attach files, paste each one WHOLE in the body under a line `=== <file name>`, and say which you did. In the body: one block per step (0 to 6) with every command exactly as you typed it (write DEF as DEF), marking any change you made to it, and what it printed (for steps 1 to 5 the saved file is what it printed); the step 6 listing, the control line and the names line; `UNRUN: <step>: <reason>` for anything not run, and a plain line for anything skipped and why; and one line "Written outside C:\c2c\s0: <nothing / what and where>". On a STOP: the step, the command, what you saw WHOLE (passed through R), nothing repaired.
WO-S0-END>>>

What each step decides, for the coordinator (not part of the order):
- Step 1: whether the folders the helper makes carry the user as owner (unelevated), and whether the account is an administrator.
- Step 2: A1's table and RULING-W2 against the real folders (F1: the profile folder's owner). RULING-W4: what `AppData\Local\CoAgent` passes down. `C:\Users` is included for context only.
- Step 3: RULING-W1's need. The probe folder copies the tests' layout (`CARGO_TARGET_DIR` = `C:\c2c\<order>\t`, WO-G2 step 2; `CARGO_TARGET_TMPDIR` = `<target>\tmp`; `win_support/mod.rs:23` adds `wd`). The `g2` folder is the real one, if WO-G2 left it.
- Step 4: whether an existing real data folder's files would pass class (iii).
- Step 5: whether `USERPROFILE` matches what Windows records (context for RULING-W2; nothing is built on it), and the drive type (F13).

## NOT READ / NOT ESTABLISHED

- NOT READ: the vendored `windows-sys-0.61.2` sources (the draft's W-8 file:line claims were not re-checked); `crates/coagent-ipc/src/endpoint.rs`, `error.rs`, `stream.rs`, `sid.rs`; `windows.rs` outside the ranges listed in the line check; `tests/win_pipe.rs`, `tests/win_name.rs`; `tests/win_datadir.rs` beyond its `grep` hits (that every scratch folder there goes through `win_support::scratch` rests on `win_datadir.rs:18`'s `use win_support::{remove_scratch, scratch}` only); `win_guards.rs`'s `lines_equal` body (that it compares trimmed whole lines is from its name and the doc comment at `:33-34`); `docs/DAEMON.md`; `scripts/red-controls-daemon.sh`; `crates/coagent-daemon/build.rs`; `apps/desktop/src-tauri/Cargo.toml`; how the app shows a daemon start failure on the PC; `heavy_runs.sh`; note 25, note 15 and note 33 (the draft's quotations of them were not re-checked); the verdicts; `STATUS_WIN_IPC.md`; WO-1's order itself; Microsoft's pages (every Windows behaviour I state from memory is marked UNVERIFIED).
- NOT ESTABLISHED: the owner and access lists of the PC's real folders and test folders (WO-S0 reads them); whether an elevated window's new folders are owned by Administrators on that PC; whether `ImpersonateNamedPipeClient` works before the first read (I0); whether `FILE_FLAG_BACKUP_SEMANTICS` is needed through std's `OpenOptions` (std may or may not add it itself); whether cargo accepts `--features coagent-ipc/<red>` on the daemon's command line; whether the PowerShell forms of WO-S0 run as written (`-ireplace` with an escaped pattern, `Tee-Object` encodings, `whoami /groups /fo csv` column text in the PC's language); whether Claude Code on the PC gives a hook a restricted token (I2 would then refuse the owner's own hook; nothing in the notes read says either way); which folders exist under `C:\c2c` after WO-G2.
- Scratch: one temporary copy of `datadir.rs` at the base was written to this session's scratchpad (`/private/tmp/claude-501/s/026419996831/scratchpad/datadir.rs`) to read it by line; nothing else was written outside this file.
