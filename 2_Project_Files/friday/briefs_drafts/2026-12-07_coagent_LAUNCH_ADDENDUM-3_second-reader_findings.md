BLOCKERS: 2  FIXES: 8  NOTES: 5
Read: both commits present (`cat-file -t` = commit for H2 7fd47c55… and M 3f800cde…); every cite read with `git show <sha>:<path>`, plus the brief, ADDENDUM-1 line 10, ADDENDUM-2 lines 14/15/24/296-297, and STATUS_LAUNCH.md.

Cites: every file:line in the order was opened and holds what the order says. Brief 117/119/127-143/163/167/178/183/184/202/211/279; launch/mod.rs :7,:19-22,:33,:44,:49,:141-162,:307-343,:470-488; launch/settings.rs :15,:91-134; words.rs:15; commands.rs :17-24,:60-70,:180-194 (M has 178 lines; H2 adds 16 0); settings.rs :5-6,:47,:59,:86-99,:103-109,:135-186,:197-247; service/mod.rs :58-68,:317-367,:720,:728-735; daemon.rs:46-51; state.rs:74,77,95; record.rs:132-159; settings_file.rs:17-19; sv_stranger_never_running.rs :815-823,:827-832,:845-868; as_daemon :74-106; ln_* lines. **No wrong cite found.** The one loose one: ln_support "`:245-255`" covers both the call (:245-248) and `write_settings` (:252-255). It does no harm.

## 1. BLOCKER: the eight bracket notes are still there, so as written the seat must STOP
Order :9-16: each of R2-R9 ends "[R<n> is the drafter's proposal; Friday confirms or replaces it before sending.]". Order :17 says that any R still ending in such a note "is not confirmed. Do no step that rests on it … write `STOP Q<n>` … push nothing." Friday has ruled on all eight, but the text does not yet say so. Sent as it stands, PART B and PART C both stop. R3 and R4 also still say "Proposal:". Repairs: REPLACE 1-10.

## 2. BLOCKER: row s pins a log line that the code cannot write
Order :83 (row s): "`r.app_log()` holds `a request of the page was refused` once". Row s never calls `s.start()`, and it must not: a start would meet the stranger in `classify` → `not_ours` (service/mod.rs:518-524 at M), and the page_ask that follows would be the silent repeat (:341-351). In a service that was never started, `<CoAgent>/service` does not exist. `state::log` (state.rs:173-177 at M) goes through `record::open_log` → `folders_ok(service_dir, 1)` (record.rs:181, :132-140), which fails on a missing folder. Nothing is written, `app_log()` (sv_support:192-194) returns "", and the assertion fails. A red run means a STOP. Row s also never says which `Service` it builds, and never says whether s and o share a `Run`. Repair: REPLACE 11 (make `<CoAgent>/service` 0700 first; a new Run for each row; name the constructor) and REPLACE 12.
Not verified: that `coagentd` starts under `as_daemon::Daemon::start(&bin, &r.coagent, "data", …)`. That helper sets `HOME=<CoAgent>/home` and `TMPDIR=<CoAgent>/tmp`, and neither folder exists (as_daemon:99-100; `run_dir` makes them, but `r.coagent` is not a run_dir). It also writes `<CoAgent>/data.stderr`. sv's own stranger (`hand`, sv_stranger:101-115) uses `HOME=r.home`. See NOTE 12.

## 3. FIX: R4 does not say plainly that it replaces RULING 7 part 2
Friday's ruling requires that. The order :22 only lists brief line 117 as "overtaken", and R4 :11 calls the old clause a fact ("Your part follows links"). Repair: REPLACE 4.

## 4. FIX: R6 leaves out the ruling's frame, and its claim "one of two fixed texts" is false once PART C step 2 is done
Order :13: "today it is one of two fixed texts". PART C step 2 (:79) "flattens `off_thread`'s own failure into the outer `Err`". That puts a third text into `Blocked`: `CoAgent's service step did not finish` (commands.rs:69 at H2/M). The table in step 3 (:80) leaves it out. The ruling's "for now; a words lane may reword later" is also missing. Repairs: REPLACE 7, 8, 13.

## 5. FIX: the order does not say what the check now sets going
PART C's lead-in (:77) says "one it adopts now" and "sets the tray line". At H2 the check only read (`client.call`). Through `page_ask` it now changes the service's state:
(a) `found` → `adopt` (service/mod.rs:671-677, :628-651) calls `watch_held` (:972-1011), a thread that probes every `adopted_probe` (10 s in the app, :161). Three misses lead to `died(gen)` (:1005-1008), and that path can start a daemon. `adopt` also sets the line Running or SessionLeftOpen.
(b) `not_ours` (:655-663) sets `owner=Foreign` and `gen+=1`, which ends any held watcher (:983). It also logs its own line, besides page_ask's (:354).
(c) `blocking_lock` (:331) makes the check wait while Start session, a daemon start or Quit holds the lock (READY_WAIT 15 s :102, QUIT_BOUND 30 s :109).
The order says none of this to the seat. Repair: REPLACE 14.

## 6. FIX: `git rm` conflicts with "no removal outside B", and the order does not say which wins
Order :55 says "`git -C '<wt>' rm` of that one path". Order :30 says "Still binding: … no removal outside B". Repair: REPLACE 15.

## 7. FIX: row n "always runs", but `Run::new` needs a bin path
sv_support:96 `Run::new(bin: &Path, tag)` only stores `bin` (:115). Without `COAGENT_TEST_BIN_DIR` the order gives no bin, so the seat has to guess. Row n also does not name its `Service` constructor. Repair: REPLACE 16.

## 8. FIX: the red control is labelled with the wrong ruling
Order :83 says "**Red control (R4's bypass):**". R4 is the link ruling. The bypass belongs to R5 (and to ADDENDUM-2's R4, a different numbering, which invites confusion). Repair: REPLACE 17.

## 9. FIX: the "new helper" duplicates one that exists
Order :61 says "Add one helper for refusal rows that writes given bytes at a given mode". ln_support already has `write_mode(p, body, mode)` (ln_support/mod.rs:42-50 at H2, `#[cfg(unix)]`). Repair: REPLACE 18.

## 10. FIX: proofs that pin counts, with no rule about comments
Order :73 says "prints exactly two lines". Order :87 says `page_ask(` count "8". Both break if the seat's new doc lines name `settings::read`, `settings.json`, `serde_json` or `page_ask(` (git grep does not skip comments). The order invites doc edits (:55 doc link, :78 doc says "Service::page_ask"). The R7 source rule also counts `page_ask(&Request::Status)` "once" per body; that is safe, because doc comments sit outside `body`. Repair: REPLACE 19.

## 11. NOTE: pins checked; none missed by the order besides ln_mac_start_standin:204
- sv_page_commands_ask_through_the_check (sv_stranger:845-897): this looks at `.call(`/`.ask(` in commands.rs and tray.rs code. The new `s.page_ask(` does not contain `.ask(`. Passes.
- as_handler_list_is_closed: the names and the 12 attributes are unchanged. `cmd: String` and the other banned words are not used.
- as_client_has_six_commands steps 4/5/7/8: `Request::Status` is not quoted; no `std::process`, `remove_` or `Request::Shutdown` in commands.rs. Red controls 18-20 and 24 mutate launch/mod.rs, which stays.
- sv_seam_is_test_only:69-77: signatures must not hold Config or Listen. `State<'_, Service>` is fine.
- as_activity_follows_watch:389 reads only cmd_activity. sv_login_item:201 reads only cmd_login_item.
- ln_mac_start_standin:206 needs `pub async fn start(` with `Ctx::production()` in it. Both are kept.
- ln_no_skip_option: floor 12 (:56). 14 → 13 files.
- tray.rs does not call `crate::launch` (grep at H2). The only callers of check/start are commands.rs:186 and :193.
- Nothing outside ln_settings_view names `launch/settings` (grep at H2).

## 12. NOTE: the stranger's environment (see 2)
Not verified: whether coagentd needs HOME or TMPDIR to exist. Suggest the order add: "if as_daemon's 15 s wait times out, quote `<CoAgent>/data.stderr`, STOP".

## 13. NOTE: `program_state_from`'s `Err` arm has no row that always runs
Only row s pins `Err(line) → Blocked(line)`, and row s needs `COAGENT_TEST_BIN_DIR`. One pure row in ln_check_states (`program_state_from(Err("x".into()))` → `Blocked("x")`) would pin that rule on every run.

## 14. NOTE: placeholders
Only `{{LSREMOTE_TIME}}` (:3). Friday fills it with the time of the `git ls-remote origin main launch` that gave M and H2. No other `{{` in the draft (grep -o).

## 15. NOTE: absolute words
These hold in the code: R2 "Every file main's reader refuses now blocks" (every `Err` → blocked); "the ONE read" (:60); R5 "no longer holds or calls a Client"; "Nothing else in the file changes" (lines 1-178 equal M, and nothing above needs changing: `Service`, `Request`, `State` are already imported at commands.rs:5-9); PART B "The drafter found no file…" (framed as a finding; I found no counter-example either).
These need their frame: R6 "two fixed texts" (finding 4); :73 "exactly two lines" and :87 "8" (finding 10); :1 "Read no `_DRAFT` … file", while this order's own path ends `_DRAFT.md` (the published name must drop it).
Suite totals: nothing in this order adds or removes a test fn or binary. If ln_settings_view and ln_program_state stay one `#[test]` each, 57 and 86 should stay as they are; saying so would let the seat tell a drop from a planned change.

### REPLACE 1 (finding 1)
<<<OLD
[R2 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
(Friday confirmed.)
NEW>>>

### REPLACE 2 (finding 1)
<<<OLD
Proposal: the screen-3 line
OLD>>>
<<<NEW
Ruling: the screen-3 line
NEW>>>

### REPLACE 3 (finding 1)
<<<OLD
[R3 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
(Friday confirmed.)
NEW>>>

### REPLACE 4 (findings 1, 3)
<<<OLD
Proposal: LAUNCH refuses it too
OLD>>>
<<<NEW
Ruling: LAUNCH refuses it too
NEW>>>

### REPLACE 5 (findings 1, 3)
<<<OLD
[R4 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
This REPLACES your brief's RULING 7 part 2 clause "links followed: it is the owner's folder" (brief line 117): from this round a work folder that is a link is refused. (Friday confirmed.)
NEW>>>

### REPLACE 6 (finding 1)
<<<OLD
[R5 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
(Friday confirmed.)
NEW>>>

### REPLACE 7 (finding 4)
<<<OLD
(`state.rs:95` at M). No new sentence.
OLD>>>
<<<NEW
(`state.rs:95` at M); PART C step 2's flattening adds a third, `off_thread`'s own `CoAgent's service step did not finish` (`commands.rs:69`). No new sentence.
NEW>>>

### REPLACE 8 (findings 1, 4)
<<<OLD
[R6 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
These words are `Line::RunningOutsideUnchecked.text()` verbatim for now; a words lane may reword them later. (Friday confirmed.)
NEW>>>

### REPLACE 9 (finding 1)
<<<OLD
[R7 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
(Friday confirmed.)
NEW>>>

### REPLACE 10 (finding 1)
<<<OLD
[R8 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
(Friday confirmed.)
NEW>>>

### REPLACE 20 (finding 1)
<<<OLD
[R9 is the drafter's proposal; Friday confirms or replaces it before sending.]
OLD>>>
<<<NEW
(Friday confirmed.)
NEW>>>

### REPLACE 11 (finding 2)
<<<OLD
`r.settings()`, then a `coagentd` started by
OLD>>>
<<<NEW
a new `Run` (`Run::new(&bin, "ls")`), `r.settings()`, then `sv_support::dir(&r.coagent.join("service"), 0o700)` (a service never started has no `service/` folder, and `state::log` writes nothing without one: `state.rs:173-177`, `record.rs:132-140,181` at M), the service `s = r.mac_probe(Between::Running, sv_support::free_port(), Duration::from_secs(600))`, never started, then a `coagentd` started by
NEW>>>

### REPLACE 12 (finding 2)
<<<OLD
   - **o** (same need): `r.settings()`,
OLD>>>
<<<NEW
   - **o** (same need): a new `Run` (`Run::new(&bin, "lo")`), `r.settings()`,
NEW>>>

### REPLACE 13 (finding 4)
<<<OLD
folders not found → `Line::NoFolders.text()` exactly;
OLD>>>
<<<NEW
folders not found → `Line::NoFolders.text()` exactly; the service step did not finish → `CoAgent's service step did not finish` exactly;
NEW>>>

### REPLACE 14 (finding 5)
<<<OLD
A service that could not find its folders → `Err(Line::NoFolders.text())` (`:327-329`).
OLD>>>
<<<NEW
A service that could not find its folders → `Err(Line::NoFolders.text())` (`:327-329`). What the check now does to the service (at H2 it only read), each to be said in STATUS, none a stop: a daemon `found` adopts (`:671-677`, `adopt` `:628-651`) gets the periodic probe thread `watch_held` (`:972-1011`, every `adopted_probe`, 10 s in the app), which after three missed probes calls `died` and may start a daemon; a daemon refused sets the owner `Foreign` and bumps the generation (`not_ours` `:655-663`, which also logs its own line), ending any held daemon's watcher; and `blocking_lock` (`:331`) makes the check wait while a start, Start session or Quit holds the lock (`READY_WAIT` 15 s `:102`, `QUIT_BOUND` 30 s `:109`).
NEW>>>

### REPLACE 15 (finding 6)
<<<OLD
(`git -C '<wt>' rm` of that one path)
OLD>>>
<<<NEW
(`git -C '<wt>' rm` of that one path: the one removal outside `B` this order allows, a tracked file on your owned list; section 3's "no removal outside B" stands for everything else)
NEW>>>

### REPLACE 16 (finding 7)
<<<OLD
a `Service` over a fresh `sv_support::Run` with no daemon
OLD>>>
<<<NEW
a `Service` (`r.mac_probe(Between::Running, sv_support::free_port(), Duration::from_secs(600))`, never started) over a fresh `sv_support::Run` with no daemon (`Run::new` only stores its bin, `sv_support/mod.rs:96-117` at M: without `COAGENT_TEST_BIN_DIR` pass `Path::new("/nonexistent")`)
NEW>>>

### REPLACE 17 (finding 8)
<<<OLD
**Red control (R4's bypass):**
OLD>>>
<<<NEW
**Red control (the H2 bypass, R5):**
NEW>>>

### REPLACE 18 (finding 9)
<<<OLD
Add one helper for refusal rows that writes given bytes at a given mode (0600 unless the row says otherwise).
OLD>>>
<<<NEW
For refusal rows use the existing `write_mode(p, bytes, mode)` (`ln_support/mod.rs:42-50`; 0600 unless the row says otherwise); add no second helper.
NEW>>>

### REPLACE 19 (finding 10)
<<<OLD
prints exactly two lines, `service/mod.rs:720` and one in `launch/mod.rs`
OLD>>>
<<<NEW
prints exactly two lines, `service/mod.rs:720` and one in `launch/mod.rs` (so no comment you write names `settings::read` in `src/`, `serde_json` or `settings.json` in `launch/`, or `page_ask(` in `commands.rs`: git grep reads comments too)
NEW>>>

## NOT VERIFIED
- Nothing was built or run. Every behaviour claim above was REASONED from the source at M/H2.
- Whether coagentd starts with the HOME/TMPDIR that `as_daemon` gives it when `run = <CoAgent>` (finding 2, NOTE 12).
- The mode `<CoAgent>` gets in `Setup::new`. I read only `plugin/write.rs:55-65` (DirBuilder 0700 on unix). I did not trace that `render_into_with` makes `<CoAgent>` through that path, so I did not prove that main's writer accepts it (the order's STOP covers this).
- ADDENDUM-2's PART C step 1/2 texts, the 31-path list and the 17 tree ids were taken from STATUS :433-436, not from ADDENDUM-2 itself. ADDENDUM-2 was read only at lines 14, 15, 24, 296, 297.
- Brief sections 3 and 4 (STOP rule, byte scan, owned and forbidden list) were not read beyond line 211.
- The drafter's [RAN] grep outputs (:73, :87) were not re-run. I ran only the greps named in these findings.
- The `[RAN]` disk figures (:34).
