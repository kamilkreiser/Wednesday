STARTABLE: YES for X418, X419 and R447 after the stamp (each `stamp_check.py` rc 0 in STAMP mode against the drafter's tarball tree of e6342f79).

# B2960 DRAFTER REPORT: kits X418 (OX5), X419 (OX6), R447 (records), Datasec / OXPd_2

Drafter B2960, Thu 2026-12-10, 08:24 to about 08:45 AEDT (`date`: 08:25:14 first board read, 08:25:49 first GET, 08:41:30 last GET). Writes: the three kits, three `.measured` sidecars and this report. Scratch: `/private/tmp/claude-501/s/400981377834/scratchpad/b2960/` (tarball tree, board and card reads, hosted logs, prototypes `proto418/`, `model419.py`). Read whole: the commission, SWEEP-B2957, kits B2958A (with sidecar) and B2956A (with sidecar), drafter reports B2958 and B2956, R446 STATUS, X415 STATUS and kit, VERDICT-X405, VERDICT-X407-A, VERDICT-X415, DRAFTER_RULES.md, OXPd `CLAUDE.md`, BACKLOG 457-462 (ranged read). Marks: MEASURED / RELAYED / DERIVED / PREDICTED.

## Facts re-measured (instrument; control)
- Main by GET `e6342f790f636eb457a53689df381e0a18b7e10a` (PR 283) at 08:25:49 and again 08:41:30; open PRs 0. Hosted push run 48407787741 at e6342f79 (job logs by GET with `--allow-escape-sequences`): linux and windows `total: 6175` x2, `failed: 0`; rules `RULES: clean (1209 files)`, `Ran 162 tests`. So Tuesday's PREDICTED 6175 / 1209 is now MEASURED by the drafter.
- X416 is live and pushed: `matching-refs/heads/b2958a` = `b2958a/x416-oxpd1-names-readback-cells` at bfd68d1f (08:41:30); its STATUS shows it rebased onto e6342f79. Each build kit names the second-landing numbers (X416 first: 6184 / 1211, from its own +9 / +2).
- `<src>` tools sha256 equal to kit B2958A's S6 (clone.py 6dc83945..., heavy.py df9add82..., hosted3.py 969fe376..., words.py 1863886b...). dotnet `<project>/.tools/dotnet/dotnet --version` -> 10.0.404. `matching-refs/heads/b2960` -> 0 (control heads/b2955a -> 1). No `b2960`, `x418`, `x419`, `r447` name in `.tools` or Briefs (controls b2958 1, b2956a/r446 2).
- Partition: `grep -o -i -c -F` of the five owned names over the X413, X414, X416, X417 kits: only X416 names `Oxpd1ActionNames` (2: its read list and mutant targets; its OWNED PATHS are its two new files). X418's `Oxpd1ActionNames.cs` is therefore not owned by X416 or X417: no STOP.

## Per kit
### X418 = OX5 (`2026-12-10_B2960A_SEAT-X418_oxpd1-stale-contract-words.md`, 10163 B; sidecar 22 of 22; rc 0)
- FOUND (MEASURED, tarball e6342f79): bindings counted by ElementTree: 14 `*Soap12Binding.wsdl` files, 14 `wsdl:binding`, 14 `wsdl:port`. The gate's 14 is confirmed. `CR:9`, `AN:6-7`, `TS:28` hold the stale words. `CR:15` "seven bindings the device serves" is true of the first set and is left alone. `CR:23-27` already describe the 11 1.9 files.
- TESTED: a prototype of Step 2 on copies of the three files. Every grep check in the kit reads as predicted (0, 1, 0, 0; the BASE copies give 1 as control). `git diff --no-index --numstat` gives 2 1, 2 2, 1 1. In `AN`, only `///` lines change. The frozen lines are ASCII, widths 114/113/117/87/103.
- NOT TESTED: compile, the class run and hosted. A doc-comment edit under TreatWarningsAsErrors is PREDICTED safe; Step 3 compiles it.
- HOW: LIGHT means no whole-solution local run. The seat builds the one test project via heavy.py and filter-runs `TestServiceTests` against its BASE total. Hosted +0 / +0.
### X419 = OX6 (`2026-12-10_B2960B_SEAT-X419_oxpd1-soap-normaliser-namespaces.md`, 10398 B; sidecar 24 of 24; rc 0)
- FOUND (MEASURED): the gap lines `N:67`, `:91`, `:129-136`, `:72`, `:20`. K12's 9 rows all go through `SecurityFakes.cs:82` `Envelope(body)`, which carries no Envelope or Body attribute, so K12 does not cover NA1. 152 Envelope/Body start tags in `src`/`tests` `*.cs` hold 0 attribute values with `xmlns`, so existing cells should stay green. The normaliser also serves `Oxpd1ResponseSigner.cs:61`.
- Fix chosen (Q1 a): `if (Holds(root) || Holds(bodies[0]) || HoldsXmlnsOutsideNames(bodies[0]))`. This reuses the existing attribute-value check on the two elements whose declarations are in scope for Body children. It is one product line plus a doc-comment sentence.
- Adversarial rows: 13 N01 refusals covering prefix shapes (`p-x`, `p.x`, `p·x`, word prefix), default namespace (Envelope, Body), redeclared prefixes (inner and on Body), case, char reference, and non-declaration attributes. Also 2 N02 identity rows (HP JS shape, unused prefix), 2 N03 nothing-hidden rows and an N00 premise cell, which measures in .NET the verdict's DERIVED InnerXml re-emission. Red-proof: mRevert, mBodyOnly, mEnvelopeOnly and mOrdinal, each with its predicted red set.
- TESTED: a Python model (`model419.py`: expat attribute values plus the existing walk) over all rows. BASE reds 13; the fix reds 0; bodyonly reds 9; envonly 4; ordinal 1 (env-upper); N02/N03 are refused in no mode. HP step 1 on the derived text of env-nonword-clean keeps EVIL, and hp-js-shape's derived payload equals Probe.
- NOT TESTED: nothing compiled or run in .NET. In particular: whether .NET's reader accepts a namespace value with a space (Python minidom refuses it, because its expat uses space as the namespace separator; ElementTree accepts it), and whether InnerXml re-emits the inherited declaration. N00 and Step 2's red set STOP on either.
- HOW: 18 cases, hosted 6193 / 1210 on e6342f79 (6202 / 1212 if X416 lands first). I dropped a 19th row (`p:xmlns` attribute) because its .NET parse is uncertain and the kit is size-bound.
### R447 records (`2026-12-10_B2960C_SEAT-R447_oxpd-records-x415-and-owed.md`, 11320 B; sidecar 17 of 17; rc 0)
- FOUND (MEASURED):
  - (a) The 20:57 board row's option label is `Both: passkey proof Thu 10 Dec about 19:15, full test when the match step lands`, byte-equal. C-380 supersedes C-379's reading by a new entry (Q-2 a), because the project's rule is supersede, never edit.
  - (b) 17:01:48 is a TAP of option a with no note. The board row shows no `note:`. `decision_queue.sh show` gives `ruled_ts=2026-12-09T17:01:48.441380+11:00`, and the option detail is byte-equal to C-381's quote. "Set the lab printer to 180 seconds" is the OPTION LABEL, not typed text. CLARIFICATIONS has no entry (`17:01:48` count 0). The change was made 20:53, 60 -> 180 (X411 STATUS :43-47).
  - (c) MINOR-1 and MINOR-2 lines were re-cited at e6342f79 and become items 463 and 464, with one OXPD2 Task each.
  - (d) X415 closes no item. Items 430, 434, 437 and 446 were re-read at main and each still meets its own stay-open clause, so each gets a Note and none is ticked. Two open FOR RECORDS points become item 465 (Q-1).
  - (e) R446 left nothing undone of its list; its DEVIATIONS 3 is item (a).
- TESTED: the four frozen C paragraphs (ASCII; `r446_prove.py`'s six patterns 0 hits; control `B2960` fires). The two board byte-compares and the card detail compare are True.
- NOT TESTED: Jira (no query; the label set OXPD2-108..114 is RELAYED from R446 STATUS). The BACKLOG item bodies are outlined, not frozen (as in R446's kit).
- HOW: board read with `KAM_READ_MARKER` pointed at scratch. The script writes a marker only for today, and `fleet/state/kam_read_tuesday` kept its mtime (9 Dec 21:49).

## Chain inputs (each from an earlier step or BASE)
X418: Step 1 BASE run -> Step 3's total; Step 2 texts -> Step 3 build. X419: Step 1 BASE -> Step 2 red set -> Step 3 product + mutants -> Step 4 totals. R447: Step 3 board/card files -> Step 4 C-entries; Step 5 Jira keys -> Step 6 BACKLOG. None needs a later step's output.

## D-decisions (mine)
- D1 None of the three kits carries a launch line (template B2958A has none, and the lines were cut for size). Tuesday writes all three, each with `BRIEF_SEAT_LEVEL=opus` inside the quotes (OXPd CLAUDE.md line 7, C-56; models_latest.json opus = claude-opus-5-5).
- D2 R447 is 11.3 KB, over the 10 KB bound by the ~1.5 KB of frozen C-entry text. X418 is 10.2 KB and X419 10.4 KB.
- D3 The X418 README wording claims only what is measured: "come from 1.9.0 alone and have no pair here". Whether `faults.xsd` exists in 1.8.4.1 is UNMEASURED (Q1).
- D4 X419 leaves the Security README untouched (commission ownership); Q2 offers (b).

## Q-questions for Tuesday (each with a default)
- Q-A X418 Q1 README wording: default (a) as frozen. Q2 `TS:28`: default (a) no count.
- Q-B X419 Q1 shape: default (a) Envelope + Body attribute values. Q2 README: default (a) untouched. Q3: default (a) G1 with an adversarial reader.
- Q-C R447 Q-1 item 465: default (a). Q-2: default (a) new C-380. Q-3 history.md for PR 283: default (a) none (X415's records pass writes no history, as R446); say if a seat owes it.
- Q-D Order: X416 lands first (pushed). X418 and X419 can then run in either order through the one heavy slot. R447 has no slot and can run now.

## UNMEASURED
Local dotnet totals (no build). .NET's handling of a spaced namespace value and InnerXml's re-emission (N00). The 1.8.4.1 jar's file list. The Jira label set (RELAYED). Which panes run now (no pane list read).

## Outside the fences
None crossed. `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR` passed as a value: commits/main, pulls, matching-refs, tarball, actions runs and jobs and job logs. `decision_queue.sh show <one Datasec id>` only; no `list`. `kam_rulings_today.sh 2026-12-09` with the marker redirected. No `.env` or `3_Access_Keys` opened, and no git verb in a project repo. A first combined command was refused by the no-rm hook before it ran; nothing was deleted. Reading `<project>/.tools/b2927a-x405/scratch` and the X411 STATUS was read-only.

DRAFTER B2960: DONE
