# Tuesday seat overlay for the shared agent pool (brief B3061)

The pool (`/Volumes/DEV-Working/Agent-Pool/`, version in `VERSION`) holds generic roles only. Every `<overlay:...>` slot in a pool TEMPLATE.md is filled from THIS file when Tuesday commissions a role. Client facts live here and nowhere in the pool.

Status words: a value is either sourced (the source is named beside it), `TO BUILD` (a tool or file the design names that does not exist yet, measured by `test -e` at writing), or `UNMEASURED` (not known to seat X472; Tuesday fills it).
Written by build seat X472, Fri 11 Dec 2026 (clock: see the B3061 report).

## Pool binding
| Slot | Value | Source |
|---|---|---|
| `<pool>` | `/Volumes/DEV-Working/Agent-Pool` | brief B3061 (Kam ruled NAS) |
| `pool_steward` | Tuesday (interim, "you take the lead"); deputy UNMEASURED | brief B3061 lines 4-5 |
| deny-list for neutral_guard.sh | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/qa_overlay/denylist.txt` | this folder |
| guard wiring for Tuesday's commits | `git -C /Volumes/DEV-Working/Agent-Pool config --add pool.denylist <the path above>` (NOT set by X472: Tuesday sets it at first commit) | pool `tools/pre-commit` |

## Seat identity and seat files
| Slot | Value | Source |
|---|---|---|
| `<overlay:coordinator seat>` | Tuesday | seat |
| `<overlay:seat checker rules file>` | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/CHECKER_RULES.md` — TO BUILD | design B3059 2b.5 / 3 |
| `<overlay:seat QA rules file>` | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/QA_RULES.md` — TO BUILD (may now be a pointer to the pool's RECEIPT_GRAMMAR.md plus Tuesday-only rules) | design B3059 6d |
| `<overlay:seat lessons to read>` | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (exists) | design B3059 3a |
| `<overlay:credential folders>` | `4_Credentials/`, `3_Access_Keys/` of every project | workspace rule 3 |
| `<overlay:browser rules file>` | UNMEASURED | — |
| `<overlay:ticket read helper>` | UNMEASURED | — |

## Seat tools (absolute paths under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/`)
| Slot / catalogue id | Value | State |
|---|---|---|
| `<overlay:check gate command>` (checker M items) | `bash tools/stamp_gate.sh <kit> <owner/repo> <BASE> --gh-config <dir>` | TO BUILD (design 3) |
| K5, K20 | `tools/stamp_check.py` (STAMP mode with `STAMP_CHECK_REPO`) | exists |
| K19 | `tools/stamp_paths_check.py` | exists |
| K7 (slots), stamp signature (C) | `tools/stamp_brief.py` | exists |
| K10, launch | `tools/launch_when_cool.sh` | exists |
| watch | `tools/status_watch.sh` | exists |
| `<overlay:live lanes command>` / K15 | `python3 -I tools/partition_check.py --list-live` | TO BUILD |
| K6 census | `tools/kit_census.py` | TO BUILD |
| K18 | `tools/base_blobs_check.py` | TO BUILD |
| K16 | `tools/state_words.py` | TO BUILD |
| K13 | `tools/frozen_conflicts.py` | TO BUILD |
| K4 | `tools/selector_check.py` | TO BUILD |
| receipt verifier | `tools/receipt_verify.py` (must also refuse a receipt whose `POOL` sha differs from the commission's) | TO BUILD |
| ready verification (landing) | `tools/ready_verify.sh` | TO BUILD |
| landing gate | `tools/landing_gate.sh` (calls `tools/pr_checks_wait.sh`, exists) | TO BUILD |
| post-merge | `tools/post_merge_receipt.sh` (wraps `tools/main_checks_wait.sh`, exists) | TO BUILD |
| pane close | `tools/pane_close.sh` | ABSENT at this path (design names it as existing; Tuesday to point at the real one) |
| `<overlay:heavy slot command>` | `heavy.py` — no copy under `tuesday/tools/`; one copy at `tuesday/briefs/2026-12-05_B2643_tools/heavy.py`; the live path is UNMEASURED | measured by `find`, X472 |
| seat launcher for MC seats | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh` | exists |

## Forge (read-only)
| Slot | Value | Source |
|---|---|---|
| `<overlay:forge GET main command>` | `gh api -X GET repos/<owner/repo>/commits/main --jq .sha` | design B3059 2c |
| `<overlay:forge config dir>` | the project's `4_Credentials/.gh-config` (GH_CONFIG_DIR, GET only) | workspace rule 5 |
| `<overlay:alerts GET command>` | `gh api -X GET "repos/<owner/repo>/code-scanning/alerts?ref=refs/pull/<n>/head&state=open"` with control `...?state=all` on main > 0 | design B3059 L6 |
| code scanner | CodeQL (never dismissed, never bypassed) | design B3059 6c |

## Repos (expected CI job counts are the pool's `<overlay:expected CI job count>`)
| Repo | Expected check names (count) | Source |
|---|---|---|
| `datasecau/OXPd_2` | 8: CodeQL, Analyze x3, linux, rules, secret-scan, windows | `tuesday/tools/pr_checks_wait.sh:49` (measured 2026-12-01 on PR tables) |
| `datasecau/Reporting_Dashboard_Au` (NexusAI) | 7: CodeQL, Analyze x3, audit-production-deps, build, scan | `tuesday/tools/pr_checks_wait.sh:48` (re-read 2026-12-01) |
| any other repo | none: `pr_checks_wait.sh` refuses without `--min-checks N` | `pr_checks_wait.sh:53` |

| Slot | Value | Source |
|---|---|---|
| `<overlay:project dir>` | per lane: the project under `/Volumes/Datasec_DEV/!CODING/...` named by the kit — UNMEASURED here | kit |
| `<overlay:scratch root>` | `<project>/.tools/` (checker: `<b>-check/`, MT: `<b>-mt/`, SQ: `<b>-sq/`) | design B3059 2a, templates |
| `<overlay:landing rule>` | head-pinned squash, one at a time, by the coordinator | design B3059 L8 |
| `<overlay:configured commit email>` | UNMEASURED per repo (read `git config user.email` in the project) | — |
| `<overlay:conventions files>` | UNMEASURED per repo | — |
| `<overlay:test command and filter syntax>` | OXPd: `dotnet test` with `--filter` (restore/build via `heavy.py` with `CI=true`, `--locked-mode`, `-p:NuGetAudit=false`); NexusAI: jest `-t` takes a JS regex, never grep `a\|b` | `DRAFTER_RULES.md:107`; design B3059 3 (selector_check fire arm) |
| `<overlay:secret scan job>` | OXPd: `secret-scan` (a required check); NexusAI: `scan` | pr_checks_wait.sh:48-49 |
| `<overlay:ecosystem audit command>` | NexusAI: `audit-production-deps` CI job; OXPd: NuGet audit runs in the repo's own CI (offline in heavy.py) | pr_checks_wait.sh:48; DRAFTER_RULES.md:107 |

## Commission ids
Tuesday's `<id>` is its B-number (`B<nnnn>`), and `<lane>` its seat X-number.
