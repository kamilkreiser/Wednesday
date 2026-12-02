STARTABLE: YES

# B2481 row C DRAFTER REPORT: kit X197 (OXPd_2, lane L7 MAILFLOW v2, OXPD2-80)

Written 2026-12-02 by the read-only row-C drafter (Opus) for Tuesday s364. `date` at first read printed `Wed  2 Dec 2026 17:50:42 AEDT`; the kit was written after `18:00:05`; the last check ran at `18:06:39`. Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2481C_SEAT-X197_oxpd2-panel-mailflow-v2.md` with its sidecar `.measured` (`stamp_check.py <kit>`: `143 claims, 143 measured, 0 not measured`, rc 0). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2481c/`.

## BLUF
1. **The lane can start on BASE `c1feee82`** (Tuesday's message: X192 and X193 both squash-landed). At that sha the shell is X192's head byte for byte, and the Mailflow folder and its test project are unchanged from `4d19333a`. Both were checked by GET tree diff.
2. **Round-1 scope (D1 / Q-C1):** M1 (inbox), M2 (message header), M3 (new email) and the page after a send move into `PanelShell.Render`, at Standard and Large only. Compact is refused because the approved document leaves Mailflow off 480 x 272. **M6, M7, M8 and M9 are not built.** M6 and M7 need attachments, which the Mailflow library does not read. M9 needs search and filters, which the library does not have. M8 needs a host design that keeps a typed form across pages (lane L11). This is the smallest honest set. The question shows the cost of drawing the other four now.
3. **The inbox limit changes from 25 to 5 (Standard) and 7 (Large).** This comes from `ds.css`'s fixed frame, content and row heights. `.cnt` hides overflow, so rows 6 to 25 could never be reached. The prototype also shows 5 and 7 visible rows.
4. **Frozen texts:** the whole content and footer text of each page and the control sequence of each part. A Python mock of the frozen markup was checked by my own port of `PageScan.Tags`/`Origins`: 0 findings on all 6 mock pages, and its 3 planted controls fired. It was also checked by a control-sequence reader against the approved prototypes. The closed list DEV-1 to DEV-6 names every difference.
5. **Size:** 9 paths (1 A, 8 M), all under `Apps/Mailflow/` and `tests/Datasec.Suite.Panel.Mailflow.Tests/`. The 15 landed page cells are rewritten in place with their labels kept. 9 new cases (V01 to V08). 12 mutants. Mailflow executable `Total: 25` -> `34` (PREDICTED). Hosted run: S2 + 9 cases, rules + 1 file. G2 gate, Opus.

## The commission's BASE rule (fixed in the kit; Q-B)
The commission says the seat STOPs if `git merge-base --is-ancestor 61e8098f <BASE>` fails. Tuesday lands by squash (`OXPd_2/CLAUDE.md:82`), so after the squash `61e8098f` is not an ancestor of `main`. The rule as written would stop every seat at Step 1. Your later message replaced it: BASE = `c1feee82`, and the seat STOPs if BASE is not an ancestor of its branch. The kit now does exactly that. It also states, as MEASURED, that the shell paths at `c1feee82` equal the `61e8098f` blobs. The kit drops the `61e8098f` rule and says why. Rows A, B and D may have the same wording problem.

## Facts re-measured (instrument; control)
- `main` = `c1feee8270158d10695a9ec3f1ee6bf36cf43508`, one parent `ab64ac58...`, `2026-12-02T07:01:32Z` (GET `commits/main` at 18:04). `compare 4d19333a...c1feee82`: ahead 2, behind 0, 20 files. At 18:04 the linux, windows and CodeQL csharp check runs were still in progress, so S2 must name the green push run.
- Tree diff of `61e8098f` against `c1feee82` over `src/Datasec.Suite.Panel/` and `tests/Datasec.Suite.Panel*`: the only differences are X193's Panel csproj and three new test projects. `PanelShell.cs` `e7a800a0`, `PanelStyle.cs` `b78dead0` and `Panel.Tests/PageScan.cs` `902520be` are the same in both.
- The Mailflow `S/` and `T/` blob lists are the same at `4d19333a` and `c1feee82` (`diff` empty).
- Census of `T/` (indented patterns): `[Fact` 13, `[Theory` 3, `[InlineData(` 12; column-1 `^\[Fact` 0 → 25 cases.
- `PanelFrame.Render` occurs 4 times in `S/*.cs` (Compose 2, List 1, Message 1). `PanelShell` occurs 0 times. `MaxEntries = 25` is at `MailListPage.cs:12`.
- Callers of the Mailflow pages, searched over all 991 files of `61e8098f`: only the 9 files under `S/` and `T/`. As a control, `Apps\.OneDrive` does find Server files. No Server cell asserts Mailflow markup, so there is no `PanelCellTests` breach for this lane.
- `PageScan.cs`: the Panel.Tests copy hashes `a5d028d7...`; the Mailflow copy hashes `6e659827...`. The `diff` is exactly the comment and `"div"`.
- `ds.css` sha256 `ace1afaa...`. The heights, by `grep -n`: `.btn` 44/48 (`:94`/`:96`), `.btn-p` 52/56 (`:97`/`:99`), `.fld` 48/52 (`:128`/`:130`), `.row` 58/62 (`:156`/`:158`). The frame and content offsets are at `:24`, `:26`, `:66`, `:68`, `:72` and `:74`.
- Prototype structure: M1, M2 and M3 read the same skeleton at 800x600, 1024x768 and 1280x800 (`diff` 0 lines each). M1 has 7 rows, 2 marked `r-l6` and 3 marked `r-c3`. No `480x272-M` page exists; as a control, `r800x600-M` gives 9. The 1024x768 body is `p-s p-h`. `ds.css` has no `.p-h` rule (`grep` 0), so Standard covers it.
- Seat tools in `s363/d2474/seat-tools`: six sha256 values, and `heavy.py` = runner v3 `df9add82...`. `heavy-slots` = `2\n`. `.tools/` has 0 entries for x197/b2481 (control: x192 gives 1). `matching-refs/heads/b2481` returns 0 (control: `heads/b2` gives 93). dotnet is `10.0.404`. `.private` and `.permissions.push` both `true`. Load at 18:00 was `3.50 3.82 5.45`.
- `EXPIRING-GRANTS.md` line 18 still holds the OXPd-first, as-many-agents grant. Tuesday's reading runs it to Friday 2026-12-18, and the Christmas goal stands to 12-24 (`sed -n 18p`).
- `models_latest.json:17` `claude-opus-5-5`. `model-routing.md:92` (C2) and `:109` (G2). `OXPd_2/CLAUDE.md:7` says Opus.

## D-decisions (Tuesday's defaults, all in the kit)
D1 scope; D2 the profile check comes first, and the 5/7 limit is `MaxEntriesFor`; D3 the four renderers as frozen text; D4 adds 4 texts (`Open`, `Back`, `Next`, `Mail`) and changes `New message` to `New email`, with no `PanelText` added; D5 `PageScan.cs` becomes a byte copy of the X192 copy with no extra widening; D6 the README.

## Q-questions (each with its default)
Q-B BASE `c1feee82` (default). Q-C1 scope M1, M2, M3 and the outcome page (default). Q-C2 Send inside the form in the content area; a footer button would need the `form` attribute, which the page rule refuses (default). Q-C3 drop Cc, as the approved M3 shows (default). Q-C4 refuse Compact (default). Q-C5 limit 5/7 (default). Q-C6 no body, keep the "not shown" line (default). Q-C7 "New email" (default). Q-C8 keep 10 recipients per line (default). Q5 one G2 gate on Opus. Q6 names X197, `b2481-x197`, `b2481/x197-panel-mailflow-v2`.

## Chain inputs (each produced earlier or present at BASE)
Step 0 kit + stamp → 1 tools/origin/S2/`ds.css`/X192+X193 at BASE → 2 the clone + prototypes → 3 the `Panel.Tests/PageScan.cs` at BASE → 4 the built BASE + frozen texts + empty `keep-compile` → 5 the compiled tree + json → 6 the green tree → 7 the staged tree + `words.py` + the message file → 8 the commit + `hosted3.py`. The table is printed in the kit.

## UNMEASURED / NEVER RUN
No C# of this lane was compiled. No cell, mutant or `--list` was run. Every total is PREDICTED. The frozen markup was checked only by my Python mock and my port of the page rule, not by the project's `PageScan`. These are UNMEASURED: how the panel draws the frame, rows and fields; whether ten 80-character recipients fit the M2 card (Q-C8); and whether `TreatWarningsAsErrors` is set (RELAYED, not fetched).

## Outside-the-fences disclosure
- One `git ls-remote git@github.com:datasecau/OXPd_2.git` ran from my shell with no project key and failed with "Repository not found". It is a read verb and wrote nothing. I used `gh api -X GET` from then on.
- One Bash call contained `cd /dev/null` and the hook refused it, so it never ran.
- I downloaded X192's head tarball (991 files) by `gh api -X GET` into my scratch `d2481c/tx/` and only read it with grep. I checked first: 0 tree paths match `certificates/`, `.key`, `.pem` or `.pfx`.
- I made the scratch folder `fleet/state/s364/d2481c/` and wrote my readers, the mock and the tree listings there.
- I wrote the sidecar twice. The first draft is kept as `d2481c/measured.first` because a control line in the kit changed and its ids moved. The current sidecar was written by `os.replace`.
- I wrote nothing in `OXPd_2`, on GitHub or on Jira. I made no Jira call: Jira facts are RELAYED from the plan. I read no other seat's STATUS, no card store and no ledger.
- I read X192's lane json `.tools/b2474-x192/gate/mutants_x192.json` (read only) to copy the mutant json format.
