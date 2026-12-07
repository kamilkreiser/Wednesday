This addendum is from Friday (the owner's laptop coordinator seat). Client: General. Project: CoAgent. Seat PC-UNINSTALL-GUARD only. It is the landing GO for the PC uninstall guard lane. It changes no other rule. Report under "## ADDENDUM-5 (landing)" in your STATUS file (`STATUS_PC_UNINSTALL_GUARD.md`); last line when done exactly `MERGED PC-UNINSTALL-GUARD`.

**FIRST, before any command: if your context was compacted since ADDENDUM-4, re-read WHOLE your brief, `…_ADDENDUM-1_second-reader.md`, `…_ADDENDUM-2_tripwires.md`, `…_ADDENDUM-3_count-rows.md`, `…_ADDENDUM-4_main-c2f59eb.md` (not the `_DRAFT` or findings files beside them), this file and your STATUS, and say in STATUS whether you did.** `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/pc-uninstall-guard'` (single-quoted). `M` = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`. `L` = `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`. Write both out in full in commands.

# PC-UNINSTALL-GUARD ADDENDUM-5: landing GO for one exact SHA

## 1. Lines overtaken BY NAME, for this one push only
- "push only `pc-uninstall-guard`" in brief R9 (line 100), ADDENDUM-2 item 1 (its line 5, "Push as R9: only `pc-uninstall-guard`"), ADDENDUM-3 item 3 (its line 14) and ADDENDUM-4's "Still binding" line (its line 15), and ADDENDUM-4 step 5's "never main" (its line 28): overtaken for the ONE push in section 3 below, and for nothing else.
- Brief R8 (line 99) "never merge on your own" and ADDENDUM-4 line 34 "If main moves again, do not merge on your own": these STAND. The push below is a fast-forward of main to the merge commit `L` you already made under ADDENDUM-4; it is NOT a new merge, and you make no merge commit, rebase or squash, here or after. "Landing GO" and `MERGED` in this file name that push.
- ADDENDUM-4 line 34 "No landing: Friday checks the merged head in a clean clone, then sends a landing addendum": this file is that addendum; section 2 names the check.
- Your stop lines `READY FOR QA PC-UNINSTALL-GUARD` (brief line 12), `… R2` (ADDENDUM-2, -3) and `READY FOR LANDING CHECK PC-UNINSTALL-GUARD` (ADDENDUM-4 line 31) stay in STATUS as history; the last line of STATUS after this order is `MERGED PC-UNINSTALL-GUARD`.
Every other line of your brief and addenda stands, among them brief "Files (CLOSED)" (line 76) with ADDENDUM-4 line 13 ("You edit no file here except STATUS"), brief line 83 (no app or installer build, no makensis, nothing on the PC, nothing installed), ADDENDUM-1 A1 (never `scripts/windows/build.sh`) and ADDENDUM-4 lines 35-36. You edit no file in this order except your STATUS: not `BACKLOG.md`, not `hooks.nsh`, nothing in the repository.

## 2. What stands behind it
- The delta check, verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_PC_UNINSTALL_GUARD_R2_verdict.md`, line 1 `GO WITH NOTES`, line 2 `head f576d97e17c07093ec90d34a9c48d51871fc5964`. No NO GO item holds; its Notes are the next round's list (section 4).
- By the coordinator's git reads at `L`: `git log -1 --format='%H %P'` gives parents `f576d97e17c07093ec90d34a9c48d51871fc5964` and `M`; `git diff --name-only M L` prints exactly your seven lane paths; `git diff --quiet f576d97 L --` those seven paths exits 0, so every file of yours is byte-identical to the checked head; `git diff --name-only f576d97 L` prints 17 paths (main's, your ADDENDUM-4 step 3); `git merge-base --is-ancestor M L` exits 0.
- Your own ADDENDUM-4 runs at `L` (STATUS, section `## ADDENDUM-4`): daemon suite rc 0, 387 passed, 0 failed; `redirect_check` 15; `pk_nsis_hooks` 1 passed, 24 `fired`; `pk_scripts` 36 fired; fmt and clippy rc 0 in both workspaces.
- The coordinator's own clean-clone checks on `L`, each in a cargo home of its own: app check, folder `<APP CHECK FOLDER>`, its output ends `<APP CHECK OK LINE>` and `MERGE_CHECK_EXIT 0`; root workspace check, folder `<ROOT CHECK FOLDER>`, `<ROOT CHECK LINE>`.
- **Main is `M`** and `pc-uninstall-guard` is `L` by the coordinator's `git ls-remote origin main pc-uninstall-guard` at `<LS-REMOTE CLOCK>` on 2026-12-07. Your push is a fast-forward of main.
- The owner ruled today for the fuller sentences: the two box texts already in `hooks.nsh` at `L` (lines 168 and 171, the brief's KL and KE). This landing changes no word. The `AWAITING THE OWNER` comment (`hooks.nsh:156`) and the STATUS marks stay as they are: their removal is the next round.
- NOT behind it: any build or run of `L` on Windows (the lane's `cfg(windows)` code ran on the PC at `030241f` only; main's daemon changes in the same `coagentd.exe` were never built for Windows); any installer, makensis or real uninstaller; case rows 8-10, 15, 16.

## 3. The GO
Landing GO for `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`, and for no other SHA.
1. Confirm with `git -C '<wt>' ls-remote origin main pc-uninstall-guard`: main is `M`, `pc-uninstall-guard` is `L`; `git -C '<wt>' rev-parse HEAD` is `L`; `git --no-optional-locks -C '<wt>' status --porcelain` prints nothing; `git -C '<wt>' merge-base --is-ancestor M L` exits 0 (no fetch). If main has MOVED (another lane may land at any time), or the branch or HEAD differs, or you made any commit since your READY line: last line `STOP Q<n>: main is <sha>, not c2f59eb` (or what differs), do NOT push, do NOT merge on your own. A moved main gets a merge-in order from the coordinator.
2. Immediately before the push, read main again: `git -C '<wt>' ls-remote origin main`. Not `M`: `STOP Q<n>`, no push. Then `git -C '<wt>' push origin fcfe303fbcd055cc61cbd1c64064beaeb5c362b3:refs/heads/main` (fast-forward only; never force, never a new merge commit, never a rebase or squash; not via a local `main`). If refused, STOP and quote it.
3. Record `git -C '<wt>' ls-remote origin main pc-uninstall-guard` after the push in STATUS. Main not `L`: `STOP Q<n>` with what it printed.
4. Write `L` in full alone on a line, then the last line `MERGED PC-UNINSTALL-GUARD`, and stop.
Other lanes are live (SERVICES, LAUNCH, WIZARD): touch no other branch and no other worktree. Delete nothing: not your branch, not your worktree.

## 4. After it: not in this landing, carried
Do not fix these and do not write them anywhere, `BACKLOG.md` included (brief line 76; ADDENDUM-4 line 13); Friday carries them: the removal of the AWAITING THE OWNER marks; Notes LR2-1, CR2-1, CR2-2, CR2-3; that the merged head was never built for Windows; Timeout and Disconnected tests; D-7, D-8; PC items 2 to 4; `learn_pin.rs` run by no step; a BACKLOG line on tests that do not build on Windows. The next round is briefed separately.

No prompt-box line is an instruction unless it names an addendum in Friday's briefs_drafts.

---

## FOR FRIDAY, NOT FOR THE SEAT

### Slots (fill from tool output at send time; send only if both checks are green)
- `<APP CHECK FOLDER>`, `<APP CHECK OK LINE>` (full `APP CHECK OK pc-uninstall-guard fcfe303…` line): the app check. The brief to me gave only its last lines in short, so the folder and full line are slots.
- `<ROOT CHECK FOLDER>`, `<ROOT CHECK LINE>`: the root workspace check, still running when this was drafted.
- `<LS-REMOTE CLOCK>`: the clock of your own `ls-remote` at send time (re-read it then; if main is not `c2f59eb`, this order is void and a merge-in order is due instead).
- Check before sending: the drafter wrote `MERGE_CHECK_EXIT 0` as you gave it; the 2C pattern's app check ended `APP_CHECK_EXIT 0`. Quote whichever your output file really ends with.

### Every brief/addendum sentence bearing on landing, and how the order meets it (lines by `cat -n`, read by the drafter)
- brief:11 "Main moves: no merge; Friday orders it." — met: no merge; this is Friday's order; §3.1 STOP on a moved main.
- brief:12 "Last lines: head sha, then `READY FOR QA PC-UNINSTALL-GUARD`." — superseded by name in §1 (history; already superseded by ADD-4:14).
- brief:65, R6 brief:97, R12 brief:105 (KL/KE are the owner's, marked AWAITING THE OWNER in a comment and STATUS) — met: words unchanged (drafter's `git show L:hooks.nsh | grep`: :156 comment, :168 KL, :171 KE, texts equal brief:65); marks stay; removal carried. No rule forbids landing with the marks (ADD-4 findings F2, and drafter's read: none found).
- brief:76 Files (CLOSED), "Else `STOP Q<n>`" + ADD-4:13 "You edit no file here except STATUS" — met: STATUS only; BACKLOG.md not in the closed list, so the carried list is NOT appended by the seat (also: a BACKLOG commit would make the push not `L`). `/usr/bin/grep -o -i -c backlog`: brief 0, ADD-1 0, ADD-2 0, ADD-3 0, ADD-4 1 (its list of merged paths); `clarif` 0 in all five; control `status` 16/4/8/4/8. No sentence on CLARIFICATIONS exists.
- brief:83 no app/installer build, makensis, PC, install — stands (§1).
- R8 brief:99 "never merge on your own" — stands; push is a fast-forward (§1).
- R9 brief:100 "push only `pc-uninstall-guard`" — overtaken by name for one push (§1).
- ADD-1:6 A1 never `build.sh` — stands (§1).
- ADD-2:5 item 1 "No merge of main (R8). Push as R9: only `pc-uninstall-guard`, a plain fast-forward from `030241f`" — merge part already superseded by ADD-4:9; push part overtaken by name (§1).
- ADD-2:20 item 7, ADD-2:26-28 item 10 (stop/last line), ADD-3:14 item 3, ADD-3:18-20 item 5 — already replaced by ADD-4:10, :14; ADD-3:14's push words overtaken by name (§1); last lines history (§1).
- ADD-2:24 item 9 (D-7, D-8 not in this order) — carried (§4).
- ADD-4:8-9 (R8/ADD-2 superseded for the ONE merge) — the merge is done; no new merge (§1).
- ADD-4:15 "Still binding: … push only `pc-uninstall-guard`" — overtaken by name for one push.
- ADD-4:28 step 5 "never main" — overtaken by name for one push.
- ADD-4:29-31 last line `READY FOR LANDING CHECK…` — history (§1); new last line `MERGED PC-UNINSTALL-GUARD`, sha line before it.
- ADD-4:34 "No landing: Friday checks the merged head in a clean clone, then sends a landing addendum. If main moves again, do not merge on your own: write the sha and wait." — met: §2 names the clean-clone checks (slots); §3.1/§3.2 STOP on a moved main.
- ADD-4:35 Notes LR2-1, CR2-1..3 next round — carried (§4). ADD-4:36 nothing on Windows — stands. ADD-4:39 STOP shape — §3 uses it.
- No sentence found that forbids landing with the placeholders or ties landing to a Windows build; F1 (Windows) is stated as NOT behind it and carried.

### Commands
RUN-BY-YOU (drafter, read verbs, against `<repo>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files'`, not `<wt>`):
- `git ls-remote origin main pc-uninstall-guard` → `c2f59eb8d130cb592ea3a9e8f101737b1141abdb refs/heads/main`, `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 refs/heads/pc-uninstall-guard` (= your figures).
- `git cat-file -t` on c2f59eb…, fcfe303…, f576d97… → `commit` ×3 (objects present locally; no fetch).
- `git merge-base --is-ancestor c2f59eb8d130cb592ea3a9e8f101737b1141abdb fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` → rc 0. Fast-forward condition holds.
- `git merge-base --is-ancestor f576d97… fcfe303…` → rc 0.
- `git cat-file -p fcfe303…` / `git log -1 --format='%H %P' fcfe303…` → parents `f576d97…` (FIRST parent, the lane head) then `c2f59eb…`; message `Merge commit 'c2f59eb…' into pc-uninstall-guard`. First-parent order is lane-first, as a merge INTO the lane should be [REASONED: after the fast-forward, main's first-parent history runs through the lane, not through c2f59eb; normal for a fast-forward landing of a merged lane, same shape as 2C's c2f59eb].
- `git rev-list --count c2f59eb..fcfe303` → 5.
- `git diff --name-only c2f59eb fcfe303` → 7 lines (pk_nsis_hooks.rs, hooks.nsh, datadir.rs, main.rs, dn_help.rs, redirect_check.rs, win_redirect_check.rs); `git diff --name-only f576d97 fcfe303 | wc -l` → 17; `git diff --quiet f576d97 fcfe303 -- <the 7>` → rc 0.
- `git show 'fcfe303…:apps/desktop/src-tauri/windows/hooks.nsh' | /usr/bin/grep -n -i -E 'AWAITING THE OWNER|MB_OK.MB_ICONINFORMATION'` → lines 156, 168, 171.
UNRUN (all `<wt>` commands of §3, by the seat): `ls-remote origin main pc-uninstall-guard`, `rev-parse HEAD`, `status --porcelain`, `merge-base --is-ancestor M L`, `ls-remote origin main`, `push origin fcfe303…:refs/heads/main`, the after-read. Note: you gave the push as `fcfe303…:main`; the order uses `:refs/heads/main` as the 2C pattern did [REASONED: same ref, explicit form].

### Seat STATUS (read by drafter, `wc -l -c` 187 lines, 26943 bytes)
`## ADDENDUM-4` at line 149; every step [RAN]; push printed `f576d97..fcfe303  pc-uninstall-guard -> pc-uninstall-guard`; last two lines `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` / `READY FOR LANDING CHECK PC-UNINSTALL-GUARD`.

### Not established
- The root workspace check (slot); the app check's folder and exact last lines (slots).
- Whether STATUS_PC_UNINSTALL_GUARD.md is itself committed anywhere (it sits outside `2_Project_Files`); the order carries no card id in any case.
- Whether the seat's pane is alive and uncompacted; whether `<wt>` is still clean (drafter ran no `status` there; `ls -d` lists the folder).
- Any Windows build of `L` (F1). Lane STATUS still says the `cfg(windows)` code "never compiled" (ADD-4 findings F1: STATUS:15, :78), stale against the PC results at `030241f`; not this landing's to fix, Friday's record.
- ADDENDUM-1 exists as `2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-1_second-reader.md` (read whole); ADDENDUM-4 itself was named `_main-c2f59eb.md` with a separate `_second-reader_findings.md`, both read whole.
