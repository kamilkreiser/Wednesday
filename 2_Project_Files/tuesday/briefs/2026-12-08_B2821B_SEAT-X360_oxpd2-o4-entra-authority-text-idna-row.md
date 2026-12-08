From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X360 (kit B2821B): the device-code options' authority text names the allow-list (BACKLOG 401), and cells pin what IDNA-mapped Unicode host forms do (BACKLOG 402).** One commit, gate **G2** (a doc line and tests; a sign-in surface: gate on Opus). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen. The drafter compiled nothing in this project; it ran ONE probe of `Uri` outside it (below). No STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY
`<project>/BACKLOG.md:3165` (401) and `:3172` (402), RELAYED from the security gate of pull request 227 (F4, F5, Info). At f0daf636 (MEASURED): `DeviceCodeOptions.cs:17` names only the address checks; `:26` hands the host to `EntraOptions`, whose rule is `EntraOptions.cs:45` (`IdnHost` lower-cased against `KnownAuthorityHosts`, `:63`); E19's one Unicode row is `idn` (`EntraTests.cs:581`, `:598`, Cyrillic, refused).
**The drafter's probe (MEASURED, .NET 10.0.15 osx-arm64; `<src>/idn_probe_*`):** the full-width and the ideographic-dot forms of rule 2b both give `IdnHost` `login.microsoftonline.com` (listed: ACCEPTED), and so does the token address built from them; a trailing ideographic dot (rule 2a) gives `login.microsoftonline.us.` (not listed: REFUSED). The gate read that as acceptable (RELAYED, item 402): **the rows pin ACCEPTED**. Linux and Windows are UNMEASURED: the hosted legs measure them (a red there is a STOP).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2821b-x360`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2821/kit-tools-b`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `EN` = `src/Datasec.Suite.Identity.Entra`, `ET` = `tests/Datasec.Suite.Identity.Entra.Tests`. Branch `b2821b/x360-authority-text-idna-row`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE RULES TO BUILD (lines at BASE f0daf636)
1. **401, text only.** `EN/DeviceCode/DeviceCodeOptions.cs:17`: the `authorityHost` parameter text names the whole rule, in the words of `EN/EntraOptions.cs:24`-`:25`: the default port, and a host that is one of `<see cref="EntraOptions.KnownAuthorityHosts"/>` (compared in its IDN form, lower-case) or ends in the reserved label `<c>test</c>`, judged by `<see cref="EntraOptions"/>`. Two `///` lines at most.
2. **402, cells.** `ET/EntraTests.cs`: (a) E19 gains row `idntrailingdot` (`[InlineData]` after `idn` `:581`; its arm after `:598`): `new EntraOptions(new Uri("https://login.microsoftonline.us\u3002/"), Synthetic.Tenant, Synthetic.Client)`, refused. (b) New theory `E25_a_unicode_host_form_that_idna_maps_to_a_listed_host_is_accepted_and_its_token_address_is_on_that_host`, placed right after E24 (ends `:633`), rows `("https://\uFF4C\uFF4F\uFF47\uFF49\uFF4E.microsoftonline.com/", "login.microsoftonline.com")` and `("https://login\u3002microsoftonline\u3002com/", "login.microsoftonline.com")`: construction does not throw; `AuthorityHost.Host` is NOT the listed text (control: the row is a Unicode form); `AuthorityHost.IdnHost` and `TokenAddress.IdnHost` equal it; its summary says the rows pin today's behaviour. `\uXXXX` escapes only: the file stays ASCII.
**Who else can call this with a value they choose:** nobody new; the host comes from the preset or fixed configuration, never a request (RELAYED, `BACKLOG.md:1314`).

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 2 rows of `<src>/owned_x360.txt`, each `M`. Any other path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2821b` by GET not 0 (control `heads/b2814` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x360` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2821B_X360_STATUS.md`: `PROGRESS B2821B-X360: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock (same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'E25_' -- ET` and `git grep -c -F 'idntrailingdot' -- ET` print nothing (control `E24_` prints 1). Read the READ LIST. BASE (HEAVY): locked restore, build, the Entra test executable whole; its Total (0: STOP).
2. **The change.** Rules 1 and 2; build `0 Warning(s)` (the doc line's `cref`s resolve); Entra Total = BASE + 3, Failed 0. Rows pin BASE behaviour; Step 3 proves them.
3. **Mutants:** `<lane>/scratch/mutants_x360.json` (`mutants_c3.py` form, lines 1-40); suite `entra`: project `ET/Datasec.Suite.Identity.Entra.Tests.csproj`, exe `ET/bin/Release/net10.0/Datasec.Suite.Identity.Entra.Tests`, prefix `EN/`, cells `EntraTests.E19`, `EntraTests.E24`, `EntraTests.E25`, `DeviceCodeTests.DC21` (the drafter's census of cells built from a Microsoft host literal, plus E25). Rows on `EN/EntraOptions.cs:45`, OLD `authorityHost.IdnHost.ToLowerInvariant()` (once): **mHostNotIdn** NEW `authorityHost.Host.ToLowerInvariant()`, expected `EntraTests.E25`; **mTrailingDotTrimmed** NEW `authorityHost.IdnHost.ToLowerInvariant().TrimEnd('.')`, expected `EntraTests.E19`. sha256 in STATUS before the run; compile each NEW once (an error: STOP question); ONE `run`, owner `'B2821B seat X360'`; all MATCH, all undone; DIFFER with only class-247 extras: re-run once; else STOP.
4. **Chain** (every restore, build, publish `CI=true`, `--locked-mode` on restore, `-p:NuGetAudit=false`): `git add` the 2 paths by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` file count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `EN/EntraOptions.cs`: fires); `gitleaks git --staged` clean (planted `ghp_` control finds 1, quarantined); `words.py` on added lines and the message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in the 2 staged files 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x360.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved: an owned path changed by GET is a STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?` unless S2 names them. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 3> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (f0daf636's push run 48015939155: PASS, total 5823, rules 1167). Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2821B_X360_HANDOVER.md`, last line `HANDOVER B2821B-X360: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (401 and 402 close on landing). **LAST LINE:** `READY B2821B-X360: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (29693 bytes by program, ranges named; lines at f0daf636)
`<project>/CLAUDE.md`; `EN/DeviceCode/DeviceCodeOptions.cs` 1-30; `EN/EntraOptions.cs` 20-65, 150-162; `ET/EntraTests.cs` 1-20, 560-635; `EN/DeviceCode/README.md` 98-108; `gate/idn_probe_out.txt`; `gate/mutants_c3.py` 1-40.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot through `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. Local classes 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED; any hosted red is a STOP.
**Partition** (`d2821/partition2821.py`, run by the drafter, `PARTITION: 0 shared paths`): no path of X356, X357, X358, held PR 242, X359, X361 or M194; no shared test project (control: a planted shared path FIRED). No printer, Azure, Microsoft call or deploy.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole, to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 the rows pin ACCEPTED: (a) yes; (b) refuse such hosts (a product change, not this kit). Q2 the trailing-dot Unicode row joins E19: (a) yes.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X360 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2821B_SEAT-X360_oxpd2-o4-entra-authority-text-idna-row.md'"`

READ-WHOLE-BY-TUESDAY: ____
