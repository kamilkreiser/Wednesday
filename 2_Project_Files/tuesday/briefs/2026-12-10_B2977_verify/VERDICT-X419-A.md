# VERDICT X419-A: B2977A, whole-lane reader (G1, round 1)

Reader B2977A, claude-opus-5-5, for Tuesday s529. Reads from `date` = Thu 10 Dec 2026 14:30:25 AEDT to 14:32:21 AEDT. Under review: `1ddd66a468bbca6ef7fb084ed6ba98f50213f6a9` on branch `b2960b/x419-oxpd1-soap-normaliser-namespaces` of `datasecau/OXPd_2`. `N` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`, `NT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/SoapBodyNormaliserNamespaceTests.cs`.

## Headline
- The product change equals the kit's FROZEN text byte for byte (MEASURED by program, control FIRED).
- The 13 N01 rows red on the pre-change N and green after. The other 5 cells are green on both (MEASURED by the seat's logs, which I checked against the code and the mutant script; I did not re-run .NET).
- The existing normaliser tests are unchanged and green: T and F are byte-equal to main, and hosted shows total 6210 = 6192 + 18, failed 0 (MEASURED by GET).
- BACKLOG 460's defect is closed by the first of its three fix shapes. The rows sit in NT's N01, not in a K12 row (records only).
- No Blocker, no Major, no Minor. Five Info findings.

## FINDINGS

### Blocker
None.

### Major
None.

### Minor
None.

### Info
- **I1 (records, DERIVED): `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md:40-43` at 1ddd66a4 now under-states the check.** It still names only the Body's own nodes. BACKLOG 460's "Where" lists these lines as reading "as if this class were closed". After this commit the code is stricter than the README says, which is the safe direction. Q2 (a) left the README untouched on purpose. One sentence about the Envelope and Body attribute values is owed to a words lane. The STATUS records this under FOR RECORDS.
- **I2 (records, MEASURED): BACKLOG 460's fix shape names "a K12 row `inherited-nonword-prefix`"; the rows are NT N01 instead.** `NT:40-54`: env-dash, env-dot, env-middot, body-dash and redeclared-body are the inherited non-word-prefix shapes. At BASE each one returned true and hid EVIL (seat `logs/s2-class.log`, quoted below). Equivalent coverage. The records pass closing 460 / OXPD2-114 should cite N01, as the STATUS says.
- **I3 (MEASURED): code scanning on the branch is vacuous, not clean.** Open alerts: branch ref 0, main 0, repo 0. But the branch ref has **0 CodeQL analyses**, against 3 for 46522dcb on main (csharp, python, actions). A push to this branch triggers only `ci`. CodeQL will first read this code on the PR or on main. That is not a gap in the lane, but "0 alerts on the branch" proves nothing until then.
- **I4 (MEASURED): the STATUS says "The middle dot is `·` in source"; the source holds the escape `·` (`NT:42`).** The escape is what the kit requires. A python byte count finds 0 non-ASCII bytes on the added lines (control `+a\xc3\xbc` counts 1). The STATUS wording is wrong, the code is right. The `·` shows only in the test runner's console output.
- **I5 (DERIVED; B's question for real M577 traffic): N01 refuses a wider class than the attack.** At BASE, 7 of the 13 rows did not hide EVIL (env-default, body-default, env-word-prefix and env-upper kept it; redeclared-inner, env-attribute and body-attribute have no EVIL). They pin Q1 (a)'s property: any Envelope or Body attribute value holding `xmlns` in any case refuses. So an innocent value such as `kind="a xmlns b"`, or a value naming `http://www.w3.org/2000/xmlns/`, now refuses closed. The repo census was 0 of 152 Envelope/Body start tags (stamp prep). HP's corpus holds 0 such values (VA NA1). Whether a real M577 sends one is the adversarial reader's try (6).

## FOUND / TESTED / HOW

### 1. Shape of the commit (MEASURED; clone read verbs and `gh api -X GET` under OXPd_2's GH_CONFIG_DIR, 14:31:21)
- `git rev-list --parents -n1 1ddd66a4` prints one parent, `46522dcb28021c1a1ffbdf882fd57670449430db`.
- `git diff --numstat 46522dcb 1ddd66a4`: N `4 2`, NT `115 0`. Exactly those two paths.
- GET main = `46522dcb...` (#286). GET branch head = `1ddd66a4...`.
- compare `main...branch`: ahead 1, behind 0, the same 2 files, +4 -2 and +115 -0.
- Open PRs: 0.
- The commit message holds no B-number and no seat id. Its last line is a `Co-Authored-By` trailer (STATUS D5).

### 2. Product change against the FROZEN text (MEASURED)
- N's blob is `b79165317cb1` at e6342f79, dd17b4cf and 46522dcb (`git rev-parse <ref>:N`). So the kit's BASE text holds at the rebased base.
- `scratchpad/b2977a/frozen.py` does the following:
  - asserts BASE `N:67` and `N:33` equal the kit's quotes, each present once;
  - applies the FROZEN edit (`:67` replaced, `:33` replaced by the kit's three lines);
  - compares the result to N at 1ddd66a4: **equal**, and the condition sits at **N:69**.
- Control: a copy of the head with one character changed reads **False**.
- The whole of N at 1ddd66a4 (171 lines) was read. The new condition `N:69` calls the existing `Holds` (`N:123-144`).
  - `Holds` reads only that element's own attribute values. It does not descend, so it adds no walk over the Header.
  - It uses `HasXmlns`, which is OrdinalIgnoreCase (`N:146`).
  - The refusal is `return false` with `payload` still `[]` (`N:39`, `N:71`). That is fail-closed, the same path as every other refusal.
  - The root's own `xmlns:s` value is a SOAP namespace URI and holds no `xmlns`, so a plain envelope passes. K12 to K14 and N02 confirm this.

### 3. Red before, green after (MEASURED by the seat's logs; checked against the code by me; .NET not re-run by me)
- **Red before.** Seat `logs/s2-class.log` (Step 2, product untouched, N blob = BASE):
  - Total 18, Failed 13. The 13 `[FAIL]` lines are exactly the 13 N01 rows.
  - N00 is green. It prints the Body InnerXml `<p-x:ActionTriggered xmlns:p-x="v xmlns="><agentId>EVIL</agentId>"...`, so the premise now holds in .NET, not only in the derivation.
  - Each N01 row printed `true` at BASE.
  - The six hiding rows printed payload `<p-x:ActionTriggered xmlns:p-x="v<agentId>a</agentId></p-x:ActionTriggered>`, with EVIL gone. Those rows are env-dash, env-dot, env-middot, body-dash, env-charref and redeclared-body.
- **Green after.** AGT 340 grows to 358 with Failed 0 (STATUS Step 3, at both bases). Hosted is in section 4.
- **The mutant script was checked against the code.** `scratch/mutants_x419.py` (sha256 `8c51febd...dc3349f7`, equal to the STATUS):
  - Every old text it replaces occurs once in N at 1ddd66a4: COND at N:69, and `text.Contains("xmlns", StringComparison.OrdinalIgnoreCase)` at N:146.
  - mRevert's replacement is BASE's N:67 text verbatim, so mRevert is the pre-change normaliser.
  - Its FAIL regex reads the `(row: "...")` form that the logs carry. A regex that missed would have given "DIFFER", not a false MATCH.
- **Mutant results.** `logs/mutants2.out`, on the rebased head:
  - mRevert reds 13: the N01 set.
  - mBodyOnly reds 9: the 8 env- rows and redeclared-inner.
  - mEnvelopeOnly reds 4: body-dash, body-default, redeclared-body and body-attribute.
  - mOrdinal reds 1: env-upper.
  - Each MATCHes the kit, each build had 0 warnings, each was undone with `git diff --quiet` rc 0.
- **Each expected set agrees with the code (DERIVED).**
  - redeclared-inner carries its bad value only on the Envelope, so only `Holds(root)` catches it.
  - redeclared-body carries its bad value on the Body, so only `Holds(bodies[0])` catches it.
  - env-upper is the only row whose value holds `XMLNS` with no lower-case `xmlns`.

### 4. Existing tests unchanged and green; hosted (MEASURED by GET, 14:31-14:32)
- `git diff --quiet 46522dcb 1ddd66a4 -- T F` gives rc 0, so K12 to K14 and the fakes are untouched.
- The commit has 4 check-runs: windows, linux, secret-scan and rules. All four completed success, in run 48462988882 (ci, push, attempt 1).
- Job logs by `gh api --allow-escape-sequences .../jobs/<id>/logs`:

| Job | Readings |
|---|---|
| linux | `total: 6210` x2, `failed: 0`, `succeeded: 6206`, `skipped: 4`, `GUARD: clean (48 files)` |
| windows | `total: 6210` x2, `failed: 0`, `succeeded: 6189`, `skipped: 21`, `GUARD: clean (49 files)` |
| rules | `RULES: clean (1212 files)`, `UNIT-TEST FLOOR: ran 162, floor 162` |
| secret-scan | `no leaks found` x3 |

- Zero of `failed: [1-9]` in linux and windows, by `/usr/bin/grep -i -c -E`. Positive control: `Datasec` in the linux log gives 279.
- The moved main's hosted run, 48461425419 (46522dcb, push, success), reads linux `total: 6192` and `RULES: clean (1211 files)`. So 6210 = 6192 + 18 and 1212 = 1211 + 1.
- The kit's 6202 is dd17b4cf's figure. The kit's moved-main rule applies, and the STATUS records it at Step 6.
- Non-ASCII bytes on the added lines: 0 (control 1).

### 5. BACKLOG 460 (MEASURED read of `<project>/BACKLOG.md:3632-3639` and VA lines 8-27)
- **The defect:** declarations that InnerXml re-emits from the Envelope or the Body element are never walked, so a non-word prefix hides markup.
- **The fix shape chosen:** the first of 460's three, the Envelope's and Body element's attribute values (Q1 a).
- **The Body child's own declarations** were already walked at BASE (`N:93`, the walk starts at `body.FirstChild` and reaches the child's attributes).
- **No other ancestor can feed a declaration into the Body's InnerXml.** The Envelope is the root, and the Header is a sibling, not an ancestor (DERIVED).
- **The defect is closed.** The six hiding shapes now refuse, MEASURED via mRevert and the green N01.
- **The shape the STATUS says 460's text got wrong (K12 versus N01):** it is placement only. The `inherited-nonword-prefix` case is N01 env-dash, with body-dash, dot, middle-dot and charref beside it. See I2.

### NOT TESTED by this reader
- I did not build or run .NET myself. Red-before rests on the seat's Step 2 and mutant logs, checked against the code above.
- No adversarial inputs beyond the 18 cells: entities, CDATA, BOM, Header, nested declarations and real M577 bodies. Those are B2977B's.
- CodeQL: no analysis exists on the branch (I3).
- The seat's local whole-solution runs, beyond reading the STATUS lines. Hosted stands for them.

## PR TITLE AND BODY DRAFT

Title:
`OXPd 1.x security: the body normaliser refuses xmlns in an attribute value of the Envelope or the Body element`

Body:
```
## What
`Oxpd1SoapBodyNormaliser.TryNormalise` now also refuses (returns false, empty payload) an envelope whose Envelope or Body element holds the text `xmlns`, in any case, in one of its own attribute values, a namespace declaration's value included. It uses the same `Holds` check the walk under the Body already uses. One condition line and the summary comment change.

## Why
When a Body child uses a prefix declared on the Envelope or on the Body element, the Body's `InnerXml` writes that declaration into the Body's text, and HP's namespace pattern (`\s+xmlns(?::\w+)?="[^"]*"`) runs over that text. With a prefix outside `\w` (for example `p-x`, `p.x`) and a value such as `v xmlns=`, the pattern starts inside the value and removes everything up to the next quote, so an element could be hidden from the signed payload. The walk under the Body never read those two elements' own attribute values. This is the request-verification path (`Oxpd1HmacVerifier`); the reply signer uses the same normaliser on our own replies and is unaffected.

## Tests
New `SoapBodyNormaliserNamespaceTests` (18 cases):
- N00: the premise, measured in .NET: the Body's InnerXml writes the declaration the Envelope carries.
- N01 (13 rows): an Envelope or Body attribute value holding `xmlns` refuses closed: dash, dot and middle-dot prefixes, default declarations, a redeclared prefix, a word prefix, upper case, a character reference, a plain attribute. All 13 read true on the previous code; six of them hid the injected element from the payload.
- N02 (2 rows): HP-shaped declarations on the Envelope or Body still give the probe's payload.
- N03 (2 rows): a non-word prefix with a clean value hides nothing.

Existing Security tests are unchanged. CI: linux and windows total 6210, failed 0; rules clean (1212 files).

## Not in this change
- The Security README (lines 40-43) still describes only the Body's own nodes; a sentence on the Envelope and Body attribute values follows separately.
- Header declarations, text outside the root and the implicit `xml` prefix do not reach the Body's InnerXml and are not covered here.

Closes backlog item 460 (Jira OXPD2-114).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

VERDICT B2977A: GO
