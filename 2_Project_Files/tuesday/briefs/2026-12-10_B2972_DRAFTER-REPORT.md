STARTABLE: YES (once Tuesday stamps S1-S7 and answers Q1-Q4; the drafter ran no build)

# B2972 drafter report: kit B2972A, seat X425, fix round 1 of X424 (the match's second tap)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2972A_SEAT-X425_oxpd-phone-number-match-second-tap.md` (+ `.measured`). Drafter: in-session Opus agent (claude-opus-5-5), for Tuesday s527, 2026-12-10 12:59-13:1x AEDT (clocks from `date` in the drafter's own commands).

## BLUF
- ONE commit on daaead9c, same branch, 6 files: `PanelAssets.cs` gets a 9-line clause (a sent `ps-pick` form disables every `ps-num` button of the page) plus 3 doc lines; `ShellFrameTests.cs` F09's pins move (402 to 802 bytes, 13 to 22 line feeds, new sha256); the Panel `README.md` and `PanelPhoneSignIn.cs:483` get one doc line each; `PhoneSignInPageTests.cs` gets the helper fixes, a premise on the clause in P14 and the new cell P15 (3 cases); `PanelPhoneMatchCellTests.cs` gets the same helper fixes (copy kept byte-equal).
- Predicted: red at the branch head with the cells in = P14 x3, P15 x3, F09 (7); hosted 6189 + 3 = 6192; RULES 1211 + 0 = 1211.
- **F09 was not in the commission's list but MUST change**: it pins the script's bytes, line feeds and sha256 (`ShellFrameTests.cs:17,196,197`). The kit freezes the new values, computed from the frozen text by a decoder whose output on daaead9c equals F09's pinned 402 / 13 / 3e93e365...46dd (the control).
- Aborted-redeem path: **FOR RECORDS** (Q1 a); reasons in D5.
- The frozen script's BEHAVIOUR was run (node, a fake page; not a cell, CI has no JS engine): every number tap leaves only Cancel enabled; HEAD's script leaves the two other numbers live (the gate's M1, reproduced); a non-match page behaves the same under both scripts.

## Facts re-measured (instrument; all at daaead9c by `git archive` of `<project>/.tools/b2970a-x424/clone` into the drafter's scratchpad, unless said)
- Branch head: `git ls-remote origin` 13:02:24 and `gh api -X GET .../git/matching-refs/heads/b2970a` 13:07:30: daaead9c3c4372a07c60998757244ad7dc7210c9; main dd17b4cfde656f1f877d55996573fdb374fb3844 (both reads). `matching-refs/heads/b2972a` 0 (control `heads/b2970a` 1). PRs for the branch, any state: 0 (control: the head of PR 285, `b2960a/x418-oxpd1-stale-contract-words`, gives 1). Open PRs repo-wide 0.
- Script: `PA:16` `public const string Script =`, literals `PA:17-30`; `PA:25` `buttons[j].disabled = true;`; `PA:26` the loop's closing brace; `PA:27` `return true;` (`awk NR==n`). Decoded value 402 bytes, 13 LF, sha256 3e93e3651d856aba8a383f358ce38d885c3ff043f698fa0ac0fa1c95313546dd = `SFT:17`'s const (MEASURED, control for every DERIVED value).
- Frozen file (drafter's program applies the kit's edits to HEAD's `PA`): `git diff --no-index --numstat` 13 2; 50 lines (HEAD 39, `wc -l`); script 802 bytes, 22 LF, sha256 3ae92cd63ebb1ab066a4695fc6beadb9432249590fee8f46797f054b76a36b5f; starts/ends as F09 asserts; ES5 port of `PageScan.Es5` finds nothing (planted ` class X` fires); ASCII only.
- Census (`/usr/bin/grep -r -i --include='*.cs'` over `src`): `ps-pick` 2 lines (`PanelStyle.cs:316`, `PhoneSignInPage.cs:370`); `button class="ps-num` 1 line (`PhoneSignInPage.cs:371`); `<form` 21 in 16 files; files with `class="ps-` markup 1 (`PhoneSignInPage.cs`). Control: a planted file with one such form and button counts 1 and 1.
- Tests naming `PanelAssets.Script` (`grep -rn` over `tests`): `PhoneSignInPageTests.cs:617,618,700`, `PageRuleTests.cs:63,64`, `ShellFrameTests.cs:193,195,197,199,200`, `PanelPhoneMatchCellTests.cs:594`, `PanelCellTests.cs:613`. Only F09 pins bytes/sha.
- Helper blocks: `PT:686-737` and `MT:580-631` byte-equal (Python slice from `/// <summary>One button of a page` to `BrowserAttributes`' `return found;`: 3460 = 3460 bytes, 52 lines, equal True).
- `PPS:483` holds `one POST form, Cancel` (1; the phrase `one POST form` occurs once in the file); `PPS:683-685` the NoEntry 403 SignInAgain; `PPS:702` `CompleteAsync(..., context.RequestAborted)`; `PPS:704` `catch (EntraException)`; `grep -c OperationCanceledException` in PPS 0, in `UniversalPrintRoutes.cs` 5 (control; `:97` is the `when (context.RequestAborted.IsCancellationRequested)` pattern).
- `EntraTokenClient.cs:91-95` rethrows the caller's cancellation; `EntraSignIn.cs:9` "completes a started sign-in AT MOST ONCE: the entry is removed before anything else".
- Rig: `CT:1021` `internal sealed class PhoneEntra : HttpMessageHandler` (no gate on the token answer); `CT:1153` `GatedPollDelay` gates polls only.
- P15 and M14 names free: `grep -c -E 'P15|M14'` PT 0, MT 0 (control P14 at `PT:614`).
- Partition: X419 owns `M N`, `A NT` (`AG/Security`), X417 `M RD, M EP, M OP, M ET, A PW` (Action) by their kits' OWNED lines; set intersection with the 6 paths 0; test projects disjoint.
- Lanes: `<project>/.tools` names with `b2972a` 0 (control `b2970a` 1); `<briefs>` names with `x425` or `b2972` 0 (control `x424` 2). `<src>` sha256 (13:0x): clone.py 6dc83945...8f62, heavy.py df9add82...9c28, hosted3.py 969fe376...44ce, words.py 1863886b...7ea (= X424's S6). hosted3.py options seen in its source: `--total --rules --skipped-linux --skipped-windows --unit --floor --hardened-scan --guard-linux --guard-windows --wait`.

## Chain inputs (each from an earlier step or at HEAD)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, `<src>` shas, refs, panes | Stamp; GET |
| 1 | clone, branch at daaead9c | `clone.py`; origin |
| 2 | HEAD files; the CELLS contract | Step 1; kit |
| 3 | 4 frozen product files; `REP` blocks; HEAD's PA by `git show` | kit; this report; Step 1 clone |
| 4 | the 6 staged files; `<BASE>` lock files | Steps 2-3; origin |
| 5 | staged tree; `words.py` | Step 4; `<src>` |
| 6 | the commit; hosted numbers 6192 / 1211 | Step 5; kit |

## D-decisions
- D1 The clause uses its own names (`all`, `k`), so `buttons[j].disabled = true;` and `this.getElementsByTagName('button')` stay once each and P14's two old premise lines stay true; token matching (`' ' + className + ' '`) so `ps-nums` or `ps-picker` never fire.
- D2 Script lines are INSERTED only (no script line changed): F09's start and end asserts hold unchanged; only its three pins move.
- D3 `BrowserBody` GET is modelled as `(action + "?" + pairs, "")`: a drift to GET (or a dropped `method`) reds P14/M13 by value, and the controls in P14 prove the helper sees it. No exception-type dependency.
- D4 The second-tap cell is P15 in the Hub tests (render level, 3 cases); no server cell: the server already refuses a second pick (M03); the defect is the page.
- D5 **Aborted redeem = FOR RECORDS.** (1) With the clause, the page no longer sends a second number, which was the trigger the gate described; an abort now needs the browser to leave the page by itself. (2) Catching `OperationCanceledException` (the 4-line `UniversalPrintRoutes.cs:97` pattern) changes no outcome a user sees: the client that aborted reads no answer, and the code is spent either way (`EntraSignIn.cs:9`). (3) A cell needs the rig's fake Microsoft to hold its token answer until the request aborts; `PhoneEntra` (`CT:1021`) has no such gate, so this is a shared-fixture change plus a cancellation cell, not a few lines. What ASP.NET Core logs for the uncaught exception on an aborted request is UNMEASURED.
- D6 No rebase (Q2 a), as Tuesday ruled for X407's round (one fast-forward commit; GitHub's merge ref covers "behind").
- D7 SCRIPT RUN: the only check that executes the frozen text. It is a scratch check (node is machine-local); absence is NOT RUN, not a STOP.
- D8 P15 pins Cancel staying live after a number (its last CONTROL): this is the ruling as written (Q3 a); if Tuesday picks Q3 (b) the clause and P15 need a re-freeze.

## Q-questions for Tuesday (defaults)
- Q1 aborted redeem: (a) FOR RECORDS (drafter's recommendation, D5). Q2 main moved: (a) no rebase. Q3 Cancel after a number: (a) ps-num only, as ruled; FOR RECORDS. Q4 gate: (a) G1 round 2 with an adversarial reader (B saw M1; a reader B again should try a second tap on Cancel and on the same number).
- Q-A (stamp): the commission named no F09 change; the kit owns `ShellFrameTests.cs` (4 frozen lines). Default: accept.
- Q-B (stamp): the kit asks the seat to copy two scratch programs from THIS report (blocks below). Default: accept; else drop SCRIPT RUN and the mutants' SCRIPT RUN line.

## UNMEASURED
- Nothing compiled or run in the project. The frozen C# lines and F09's new values are DERIVED from the decoder (its control on HEAD is exact). Test totals of the `ShellFrameTests` class: the seat prints them (Step 1).
- The M577's WebKit: `className`, `getElementsByTagName` on `document` and a disabled button left out of submission are ES1-DOM-level features (DERIVED); never run on the device.
- Whether a second tap is physically likely: DERIVED by the gate.

## RAN, outside the two files (disclosure)
- `git --no-optional-locks archive daaead9c` and `ls-remote`, `log`, `rev-parse` in `<project>/.tools/b2970a-x424/clone` (read verbs; archive written to the drafter's scratchpad only).
- `gh api -X GET` under the OXPd `GH_CONFIG_DIR` (refs, pulls, commits/main). No HTTP to any hosted site.
- Python and node on the drafter's own prototypes in the scratchpad (decoder, ES5 port, helper model, fake-DOM run). No dotnet, no heavy slot, no lock taken.
- `stamp_check.py` (--init, then check). Nothing written outside the kit, its sidecar and this report.

## stamp_check (13:09:15 AEDT)
- `python3 -I -B .../tools/stamp_check.py <kit>`: `stamp_check: 44 claims, 44 measured, 0 not measured`, rc 0 (launch mode).
- With `STAMP_CHECK_REPO` = the drafter's archive of daaead9c: rc 0, `READ-LIST over the cap, PASSES on (a) RANGES: ... the kit plus the files read whole come to 46381 B <= 153600 B` (total 243011 B, ~60752 tokens, every file of 15360 B or more ranged). Tuesday re-runs it with a checkout at daaead9c.
- Name scan of the kit (underscore-aware `(?<![A-Za-z])kam(?![a-z])`, case-insensitive): 0 (control `x_by_kam_y` 1); card-id pattern 0; non-ASCII characters 0.

## Fenced blocks for the seat (copy byte for byte; the fence lines are not part of a block)

### SCRIPT-OF (`<lane>/scratch/script_of.py`; drafter's copy sha256 b66b3d96ebd42b138e402e417cbc98826fb9d3c7f547b9e400d2d107706e255e)
```python
# script_of.py <PanelAssets.cs> <out.js>: the value of PanelAssets.Script, decoded from its C# literals; prints bytes, LF, sha256.
import hashlib, re, sys
lines = open(sys.argv[1], encoding='utf-8').read().split('\n')
start = [i for i, l in enumerate(lines) if l.strip() == 'public const string Script =']
assert len(start) == 1, 'Script anchor count %d' % len(start)
value = ''
for l in lines[start[0] + 1:]:
    m = re.match(r'^\s*"((?:[^"\\]|\\.)*)"\s*(\+|;)\s*$', l)
    assert m, 'not a literal line: ' + l
    value += m.group(1).replace('\\n', '\n').replace("\\'", "'").replace('\\"', '"').replace('\\\\', '\\')
    if m.group(2) == ';':
        break
open(sys.argv[2], 'w', encoding='ascii', newline='').write(value)
data = value.encode('ascii')
print('SCRIPT bytes %d LF %d sha256 %s' % (len(data), value.count('\n'), hashlib.sha256(data).hexdigest()))
```

### RUN-SCRIPT (`<lane>/scratch/run_script.js`; drafter's copy sha256 b797e4ff1ed6770c884ebf125a942644fd34f91bb0a894968ba155edc8b37ebe)
```javascript
// Fake DOM: runs the frozen script text against the match page's shape (3 ps-pick forms + Cancel form) and a non-match page.
var fs = require('fs');
function page(kind) {
  var all = [], forms = [];
  function form(cls, labels) {
    var f = { className: cls, buttons: [] };
    labels.forEach(function (l) { var b = { className: l[1], label: l[0], disabled: false, form: f }; f.buttons.push(b); all.push(b); });
    f.getElementsByTagName = function (t) { return t === 'button' ? f.buttons : []; };
    forms.push(f); return f;
  }
  if (kind === 'match') {
    form('ps-pick', [['47', 'ps-num']]); form('ps-pick', [['18', 'ps-num']]); form('ps-pick', [['93', 'ps-num']]);
    form('', [['Cancel', 'btn ps-sec']]);
  } else if (kind === 'other') {
    form('', [['A', 'btn']]); form('x', [['B', 'btn ps-num']]); form('ps-picker', [['C', 'btn']]);
  }
  return { all: all, forms: forms, document: { getElementsByTagName: function (t) { return t === 'form' ? forms : t === 'button' ? all : []; } } };
}
var script = fs.readFileSync(process.argv[2], 'utf8');
function run(kind, tapForm) {
  var p = page(kind);
  new Function('document', script)(p.document);
  var f = p.forms[tapForm];
  var r = f.onsubmit.call(f);
  return 'ret=' + r + ' enabled=[' + p.all.filter(function (b) { return !b.disabled; }).map(function (b) { return b.label; }).join(',') + ']';
}
[0, 1, 2, 3].forEach(function (i) { console.log('match tap form ' + i + ': ' + run('match', i)); });
[0, 1, 2].forEach(function (i) { console.log('other tap form ' + i + ': ' + run('other', i)); });
```

### RUN-NEW (node output on the frozen script, 13:07 AEDT)
```text
match tap form 0: ret=true enabled=[Cancel]
match tap form 1: ret=true enabled=[Cancel]
match tap form 2: ret=true enabled=[Cancel]
match tap form 3: ret=true enabled=[47,18,93]
other tap form 0: ret=true enabled=[B,C]
other tap form 1: ret=true enabled=[A,C]
other tap form 2: ret=true enabled=[A,B]
```

### RUN-HEAD (node output on daaead9c's script; also mNoClause's and mTokenNum's)
```text
match tap form 0: ret=true enabled=[18,93,Cancel]
match tap form 1: ret=true enabled=[47,93,Cancel]
match tap form 2: ret=true enabled=[47,18,Cancel]
match tap form 3: ret=true enabled=[47,18,93]
other tap form 0: ret=true enabled=[B,C]
other tap form 1: ret=true enabled=[A,C]
other tap form 2: ret=true enabled=[A,B]
```

DRAFTER B2972: DONE
