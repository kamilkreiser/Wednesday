From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X393 (kit B2882A): one test cell pins that the id token's issuer is compared AS RECEIVED (gate B2880 F1 on X391). Tests only.** One commit. Gate **G1**. Model `claude-opus-5-5` (row C3). **The drafter compiled and ran nothing here.**

## WHY (MEASURED by GET at X391's head 26c7230c, PR 269; `ET` = `tests/Datasec.Suite.Identity.Entra.Tests`, `EN` = `src/Datasec.Suite.Identity.Entra`)
- `EN/IdTokenReader.cs:81` compares `iss` with `"https://" + IdnHost.ToLowerInvariant() + "/" + tenant + "/v2.0"`, ordinal. Every issuer refusal cell (E06 `iss` `:193`, U04 `other-issuer`, E27) differs in host or tenant, so `OrdinalIgnoreCase`, or mapping `iss` through `IdnHost`, survives them all (PREDICTED, verdict F1).
- Next free number: E29 (`E\d+_` over `ET`: E01-E28).

## THE RULES TO BUILD (CLOSED; else a STOP question). `ET/EntraTests.cs` ONLY.
1. **`:18`** `issuer cells E26 to E28` becomes `issuer cells E26 to E29`.
2. **Verdict F4:** ONE empty line between E25's closing `    }` (`:653`) and E26's `    /// <summary>` (`:654`).
3. **E29** after the empty line that follows E28's brace (`:699`), ending with one empty line before E20's `[Fact]`. Exactly these 28 lines; each `\u` escape stays six ASCII characters (tools turn them into UTF-8, MEASURED): non-ASCII ADDED must be 0, else repair by Python.
```
    /// <summary>
    /// The issuer is compared as received: the expected issuer in upper case, or with the host's first label in full-width
    /// letters (a form IDNA maps to the host), is refused, on an ASCII authority and on E26's Unicode form of a listed host.
    /// </summary>
    [Theory]
    [InlineData("upper", "https://login.example.test/", "login.example.test")]
    [InlineData("upper", "https://\uFF4C\uFF4F\uFF47\uFF49\uFF4E.microsoftonline.com/", "login.microsoftonline.com")]
    [InlineData("fullwidth", "https://login.example.test/", "login.example.test")]
    [InlineData("fullwidth", "https://\uFF4C\uFF4F\uFF47\uFF49\uFF4E.microsoftonline.com/", "login.microsoftonline.com")]
    public void E29_an_issuer_in_another_case_or_a_unicode_form_is_refused(string form, string authority, string host)
    {
        EntraOptions options = new(new Uri(authority), Synthetic.Tenant, Synthetic.Client);
        string expected = "https://" + host + "/" + Synthetic.Tenant + "/v2.0";
        string given = form == "upper" ? expected.ToUpperInvariant() : expected.Replace("login.", "\uFF4C\uFF4F\uFF47\uFF49\uFF4E.", StringComparison.Ordinal);
        Dictionary<string, string?> claims = IdTokens.Good(null);
        claims["iss"] = expected;

        Assert.Equal(Synthetic.ObjectId, IdTokenReader.Read(IdTokens.Make(claims), options, null).ObjectId); // the control: the expected issuer reads
        Assert.NotEqual(expected, given);
        bool sameButForm = form == "upper"
            ? string.Equals(expected, given, StringComparison.OrdinalIgnoreCase)
            : string.Equals(host, new Uri(given).IdnHost, StringComparison.Ordinal);
        Assert.True(sameButForm, "the form differs from the expected issuer only by case, or maps to the same host");
        claims["iss"] = given;
        EntraException failure = Assert.Throws<EntraException>(() => IdTokenReader.Read(IdTokens.Make(claims), options, null));
        Assert.Equal(EntraError.IdTokenRefused, failure.Reason);
    }

```
4. Nothing else; `EN` untouched. Verdict F3 (X391's STATUS wording, no repo file): left. **CLARIFICATIONS.md: this seat adds NOTHING.**

## PLACES
**BASE** = S2's main, which MUST contain X391. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2882a-x393`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2882a/x393-issuer-compared-as-received`, push only it; Tuesday squash-lands. Never `cd`.

## OWNED PATHS AND PARTITION
`git diff --name-status --no-renames <BASE>` lists exactly `ET/EntraTests.cs` `M` (`<lane>/gate/owned_x393.txt`); any other path: STOP. Kit B2882B (X394) owns `contracts/oxpd2/**`, `src/Datasec.Suite.Adapters.Oxpd2/Generated/**`, `tests/Datasec.Suite.Contracts.Tests/**`: disjoint; touching one: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled; the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not as S6; `<lane>` exists; `matching-refs/heads/b2882a` by GET not 0 (control `heads/b2875a`: 1 at drafting); dotnet not 10.0.404; a pane S3 does not allow; an `x393` name in `<briefs>` (STATUS and kit copy aside).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2882A_X393_STATUS.md`: `PROGRESS B2882A-X393: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <clock>`.
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; `cp` the tools; `gate/owned_x393.txt`, `gate/commit-message-x393.txt` (subject `Entra: a cell pins that the id token's issuer is compared as received`; one body line naming E29 and its 4 rows), sha256 in STATUS; `clone.py '<clone>' seat`; `switch -c` at S2. **X391 present:** `git grep -n -E 'E2[6-8]_' -- ET` lists E26, E27, E28 and `EN/IdTokenReader.cs:81` holds `IdnHost.ToLowerInvariant()`; else STOP. PRIOR WORK: `git grep -n 'E29_' -- ET` empty (control `E28_`); an open PR (GET, with files) on an owned path: STOP. READ LIST. BASE (HEAVY): locked restore, build, `ET` whole; its Total (0: STOP; RELAYED 147 at 26c7230c).
2. **Rules 1-3.** Build `0 Warning(s)`; E29 and E26-E28 by a selector (method names, Total): all green, E29 4 rows. A red row: STOP question.
3. **Whole.** `ET` whole: Total = Step 1 + 4, Failed 0. `git diff --numstat <BASE>`: ET `30 1`, nothing else.
4. **Mutants** (`<lane>/scratch/mutants_x393.json`, sha256 in STATUS first; suite `entra`: project `ET/Datasec.Suite.Identity.Entra.Tests.csproj`, exe `ET/bin/Release/net10.0/Datasec.Suite.Identity.Entra.Tests`, prefix `EN/`, cells `EntraTests.E29`, `.E26`, `.E27`, `.E28`, `.E06`, `DeviceCodeUserTests.U04`; path `EN/IdTokenReader.cs`; each OLD once; a NEW compile error is a STOP question).
   - **mIssuerIgnoreCase**: `+ "/v2.0", StringComparison.Ordinal))` -> `+ "/v2.0", StringComparison.OrdinalIgnoreCase))`; red `EntraTests.E29`, rows `upper` only.
   - **mIssuerMapped**: `string.Equals(issuer, "https://"` -> `string.Equals(Uri.TryCreate(issuer, UriKind.Absolute, out Uri? given) ? "https://" + given.IdnHost.ToLowerInvariant() + given.AbsolutePath : issuer, "https://"`; red `EntraTests.E29`, rows `fullwidth` only (`upper` keeps `/V2.0`).
   Reds PREDICTED. ONE `run` into `<lane>/keep`, owner `'B2882A seat X393'`: 2 of 2 MATCH, undone equal True. The tool counts a theory once, so ALSO read `<lane>/logs/mt-<name>.log`: exactly 2 E29 `[FAIL]` lines, each `form: "upper"` (mIssuerIgnoreCase) or `form: "fullwidth"` (mIssuerMapped). A DIFFER or another row set: STOP question.
5. **Chain** (`CI=true`, `-p:NuGetAudit=false` on every restore/build/publish; restore `--locked-mode`): `git add` the 1 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count.
6. **CHECKS and CENSUS:** OWNED PATHS by program (plant `EN/EntraSignIn.cs`: fires; quarantine). Green by name: E06 (9 rows), E19, E24, E25, E26, E27, E28 (byte-unchanged but the blank line) and `DeviceCodeUserTests.U04` in Step 3's log; `SignInCellTests.S28` and `PanelPhoneSignInCellTests` C01-C22, PD01-PD04 in Step 5's log. `gitleaks git --staged` clean (planted `ghp_` finds 1); `words.py` (`--control`: `CONTROL FIRED: 13 of 13`); non-ASCII ADDED 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F` the message file, the repo's configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Main moved (GET): STOP question `main moved to <sha40>: rebase?`. Push, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 4> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% stop, `<briefs>/2026-12-09_B2882A_X393_HANDOVER.md`, last line `HANDOVER B2882A-X393: next <step> | done <steps>`.
9. STATUS: a section per step, PRIOR WORK, CENSUS, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS. **LAST LINE:** `READY B2882A-X393: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (at BASE)
`<project>/CLAUDE.md`; `ET/EntraTests.cs` 1-40, 170-212, 638-700; `EN/IdTokenReader.cs`; `ET/EntraFakes.cs` 18-35, 186-215; `<src>/mutants_c3.py` 1-40.

## HEAVY, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; never move another lane's lock; a restore error but NU1900: STOP. RECORDED, never a STOP: 247 (a Server cell at its 120 s bound) and 204 (a lone red of `ContextTests.N08`/`.N14`, `ScanTests.S08`/`.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`); any hosted red: STOP. No printer, Azure, deploy, relay, human message or Jira; never delete (quarantine); no B-number, seat id or name in the repo. A READY without `## PRIOR WORK` is returned. **No history.md entry.**

## Questions with defaults
Q1 `upper` upper-cases the WHOLE issuer: (a) yes (rows split cleanly per mutant); (b) host only. Q2 `:18` names E29: (a) yes; (b) no. Q3 a mutant compile error: (a) STOP question; (b) nearest equivalent. Q4 PR 269 still open at launch: (a) REFUSE; (b) base on `26c7230c`.

## Stamp
- (S1) STAMP: Tuesday s507, 10:49. Kit read whole (Read tool, 85 lines). Who-decided: no product-owner or Kam ruling is cited; the kit's reason is gate B2880 F1 (verdict read whole by Tuesday). Re-printed at main bc33a0fb by GET: EntraTests.cs:18 (Rule 1 OLD 'issuer cells E26 to E28'), :653 '}' then :654 '/// <summary>' (Rule 2), :698 '}' :699 blank :700 '[Fact]' of E20 (Rule 3 place); E names in the file are E01 to E28 (E29 free); IdTokenReader.cs:81 holds both mutant OLD strings ('+ "/v2.0", StringComparison.Ordinal))' and 'string.Equals(issuer, "https://"'). Diff shape ET '30 1' = Rule 1 (+1 -1) + Rule 2 (+1) + Rule 3 (+28): DERIVED by Tuesday from the kit text, the seat measures it. OUTSIDE THE FRAME (item 11): an issuer with a trailing slash, surrounding whitespace, or percent-encoded host is not a tested shape here; each is a named LIMIT of this kit, not a STOP. The drafter ran no check (item 12): every STOP-severity check is never run on a real output, so a failure traceable to the kit's own wording is a STOPPED: NEEDS TUESDAY question, not the seat's to amend. A mutant compile error (e.g. a name clash for 'given' in mIssuerMapped) is Q3 a. Sidecar 11 of 11 (stamp_check).
- (S2) BASE (main with X391; hosted total; rules count): main bc33a0fb5c27ff5744dc1c5ca3d07c7fcd708ab1 (GET by Tuesday s507; PR 269 merged, squash of X391). Its tree 464bf343b979ef8f32f159b831272e00ce417fac equals X391's head 26c7230c's tree (GET), whose hosted run 48183919210 read total 5945 linux and windows, RULES clean (1172 files) (gate B2880 verdict section 5). So hosted3 --total 5949 (5945 + 4), --rules 1172 unless Step 5 prints otherwise. ET Total at BASE RELAYED 147.
- (S3) PANES AND SLOT: tmux list-panes by Tuesday s507: tuesday %0 and NexusAI N229 %2004 (NexusAI, its own lock, not OXPd); plain shells fleet:9 (%1519), :10 (%1520), :13 (%2005), :14 (%2006), title the host name: allowed. No OXPd seat live (X391 %2007 closed after PR 269 landed). Kit X394 (B2882B) may launch beside this one: disjoint paths per OWNED PATHS; one OXPd heavy slot via heavy.py. load1 3.15.
- (S4) Q-ANSWERS: Q1 a. Q2 a. Q3 a (a mutant compile error is a STOP question). Q4: moot, PR 269 merged (GET); BASE is S2.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5, level opus (row C3, as in X391's stamp of 2026-12-09 by s506).
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (shasum -a 256 by Tuesday s507 at the stamp).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start at launch; push within 75 minutes of launch; READY within 105 minutes; stop at 150 minutes (HANDOVER per Step 8 if not READY).

READ-WHOLE-BY-TUESDAY: DONE
