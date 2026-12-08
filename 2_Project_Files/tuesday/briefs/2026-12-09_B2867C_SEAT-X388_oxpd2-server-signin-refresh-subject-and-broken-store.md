From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X388 (kit B2867C): two Server sign-in cells that reach the two paths PR 91 changed: a refresh answering another user's id token ends the session, and a store that breaks during a callback leaves as the Entra module's own reason (BACKLOG 227, the PR 91 review's m1, Minor; sweep 0620 lane OX3).** One commit, two test files (one fake gains one knob), no product change. Gate **G1** (sign-in security; tests and a fake). Model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`; `<project>/CLAUDE.md:7` agrees). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **The edits and the mutants are frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 9514b96a, GET tarball, `git grep --no-index -n` / `awk NR==n`; `SF` = `tests/Datasec.Suite.Server.Tests/SignInFakes.cs` (583 lines), `SC` = `tests/Datasec.Suite.Server.Tests/SignInCellTests.cs` (968 lines), `ER` = `src/Datasec.Suite.Identity.Entra/EntraTokenRefresher.cs`, `EC` = `src/Datasec.Suite.Identity.Entra/EntraTokenClient.cs`)
- Path 1: `ER:50` reads the answer's id token with no nonce; `ER:51` `if (claims is not null && !string.Equals(claims.ObjectId, subject, ...))` returns an empty grant naming the other subject (`ER:54`); the broker then ends the session (`src/Datasec.Suite.Sessions/TokenBroker.cs:482-485`, `SubjectMismatch`). `SF:99-106`: the fake adds an `id_token` only for `authorization_code`; a `refresh_token` answer has none, so no Server cell reaches `ER:51` (`SC:180` and `SC:580` assert `rig.Entra.Count("refresh_token")` is 0). A refresh can be forced without the clock: `ITokenBroker.GetNewTokenAsync(SessionKey, ...)` (`src/Datasec.Suite.Sessions/ITokenBroker.cs:21`; `TokenBroker.cs:131` passes `force: true`), so the sweep's clock question needs no answer (DERIVED, not run: the clock route would meet the 330 s idle bound, `src/Datasec.Suite.Server/Oxpd1/AgentHandlers.cs:85`, before the 5-minute refresh margin of a 3600 s token).
- Path 2: `EC:63` the credential writes its fields; `EC:65` an `EntraException` passes; `EC:71-77` ANY other exception (the store's, the platform's) leaves as `EntraError.CredentialMissing`. `src/Datasec.Suite.Identity.Entra/SecretClientCredential.cs:45-51` catches `SecretStoreException` only, so a store that throws anything else reaches `EC:71`. The rig's store is `MemorySecretStore` (`SF:485-486`, registered at `SF:495`), whose `Broken` (`tests/Datasec.Suite.Server.Tests/HostRig.cs:374`) makes every read throw `InvalidOperationException` (`HostRig.cs:390`). `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs:266-270` catches `EntraException` only: the context fails and the closing page is answered (`:251-255`); without `EC:71` the exception leaves the route (a 500, PREDICTED). Covered elsewhere? `Broken` appears in `SC` 0 times; its Server uses are `CompositionCellTests.cs:317`, `HostCellTests.cs:352`, `PanelDeviceOptionsReaderTests.cs:164`, none a sign-in callback (MEASURED): not covered, so both halves are built.
**Who else can call this with a value they choose** (G1): Microsoft's token answer at a refresh (its id token's subject) and the store's failure; neither may hand a token to the wrong user or leave the route with a foreign exception.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **`SF`, the fake's knob** (three edits, nothing else in `SF`):
   a. After `SF:81` `internal HeldAnswers? Held { get; set; }` and its following blank `SF:82`, insert (then a blank line):
   `    /// <summary>When set, each refresh_token answer carries an id token stating this object id (cell S28).</summary>`
   `    internal string? RefreshObjectId { get; set; }`
   b. Before `SF:108` `return Json(200, answer.ToJsonString());` (after the blank `SF:107`), insert (then a blank line):
   `        if (grant == "refresh_token" && RefreshObjectId is not null)` / `        {` / `            answer["id_token"] = IdToken(Nonce ?? string.Empty, RefreshObjectId);` / `        }`
   c. `SF:112` becomes `    private static string IdToken(string nonce, string objectId = SignInValues.ObjectId)`; in `SF:114` only `["oid"] = SignInValues.ObjectId` becomes `["oid"] = objectId`.
   `git diff -U0 -- SF` on the drafter's scratch build: removed 2, added 10.
2. **`SC`, two cells** inserted after S27's `}` at `SC:967` (before the class's `}` at `SC:968`): one blank line, then exactly:
```
    /// <summary>A refresh whose answer carries an id token of another user ends the session (SubjectMismatch) and hands out
    /// nothing; the same user's id token refreshes it (the control row). The id token at a refresh is the fake's
    /// ASSUMPTION of Microsoft's answer, never a measured one.</summary>
    [Theory(Timeout = HostRig.CellTimeoutMilliseconds)]
    [InlineData("other")]
    [InlineData("same")]
    public async Task S28_a_refresh_answering_another_users_id_token_ends_the_session_and_hands_out_nothing(string shape)
    {
        await using SignInRig rig = await SignInRig.StartAsync();
        using HttpClient client = rig.Client();
        string context = SignInValues.Context(28);
        (_, HttpResponseMessage callback) = await rig.SignInAsync(client, context, Ct);
        using (callback)
        {
            await AssertClosingPageAsync(callback);
        }

        (int status, string body, _) = await rig.AgentAsync(client, Post, context, rig.Authorization, Ct);
        Assert.Equal(200, status);
        Assert.Contains(">Succeeded<", body, StringComparison.Ordinal);
        int mismatched = 0;
        rig.Broker.SessionEvent += (_, e) => mismatched += e.Reason == SignOutReason.SubjectMismatch ? 1 : 0;
        rig.Entra.RefreshObjectId = shape == "other" ? "00000000-0000-4000-8000-0000000000a4" : SignInValues.ObjectId;
        if (shape == "other")
        {
            TokenBrokerException refused = await Assert.ThrowsAsync<TokenBrokerException>(() => rig.Broker.GetNewTokenAsync(SignInRig.KeyOf(context), Ct));
            Assert.Equal(TokenBrokerError.SubjectMismatch, refused.Reason);
            Assert.Equal(1, mismatched);
            await Assert.ThrowsAsync<TokenBrokerException>(() => rig.Broker.GetTokenAsync(SignInRig.KeyOf(context), Ct));
        }
        else
        {
            using AccessToken renewed = await rig.Broker.GetNewTokenAsync(SignInRig.KeyOf(context), Ct);
            Assert.Equal(SignInValues.Access, Encoding.ASCII.GetString(renewed.AsSpan()));
            Assert.Equal(0, mismatched);
        }

        Assert.Equal(1, rig.Entra.Count("refresh_token"));
    }

    /// <summary>A store that cannot be read while a callback redeems its code: the client credential's failure leaves as the
    /// Entra module's own reason before any token request, so the page closes, the post prompt is failed and no session is
    /// held. The store answers again before the post prompt.</summary>
    [Fact(Timeout = HostRig.CellTimeoutMilliseconds)]
    public async Task S29_a_store_that_breaks_during_a_callback_closes_the_page_and_the_post_prompt_is_failed_with_no_session()
    {
        await using SignInRig rig = await SignInRig.StartAsync();
        using HttpClient client = rig.Client();
        string context = SignInValues.Context(29);
        using HttpResponseMessage started = await rig.StartAsync(client, context, Ct);
        Assert.Equal(HttpStatusCode.Found, started.StatusCode);
        Dictionary<string, string> query = SignInRig.QueryOf(started.Headers.Location!);
        rig.Entra.Nonce = query["nonce"];
        rig.Store.Broken = true;
        using (HttpResponseMessage callback = await rig.CallbackAsync(client, "state=" + Uri.EscapeDataString(query["state"]) + "&code=" + Uri.EscapeDataString(SignInValues.Code), Ct))
        {
            rig.Store.Broken = false;
            await AssertClosingPageAsync(callback);
        }

        Assert.Equal(0, rig.Entra.Requests);
        (int status, string body, _) = await rig.AgentAsync(client, Post, context, rig.Authorization, Ct);
        Assert.Equal(200, status);
        Assert.Contains(">Failed<", body, StringComparison.Ordinal);
        await Assert.ThrowsAsync<TokenBrokerException>(() => rig.Broker.GetTokenAsync(SignInRig.KeyOf(context), Ct));
    }
```
   `git diff -U0 -- SC` on the drafter's scratch build: removed 0, added 67. The class summary `SC:19` ("S01 to S19", already stale before this lane) is NOT changed.
3. Nothing else changes: no other cell, helper or file; no `src/` file.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2867c-x388`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2867c/x388-signin-refresh-subject-and-broken-store`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`: "Tuesday lands a pull request by SQUASH, pinned to the reviewed head"). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `SC` `M` and `SF` `M`. Write it to `<lane>/gate/owned_x388.txt`. Any `src/` path changed in the commit (beyond a mutant applied and undone): STOP. Never touch `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs` (seat X380's) or `src/Datasec.Suite.Identity.Entra/IdTokenReader.cs` / `EntraSignIn.cs` (an open question of the product owner's on the issuer).

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE` | a `<src>` sha256 not as S6 | `<lane>` exists | `matching-refs/heads/b2867c` by GET not 0 (control `heads/b2860a`: 1 at drafting) | `<project>/.tools/dotnet/dotnet --version` not 10.0.404 | an OXPd2 pane S3 does not allow | an `x388` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK (budget: Steps 1-7 in one window; heavy steps 5: base, cells, mutants, Entra census, chain)
0. FIRST line of `<briefs>/2026-12-09_B2867C_X388_STATUS.md`: `PROGRESS B2867C-X388: PENDING`, within 5 minutes. REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** Make `<lane>/{logs,scratch,keep,_quarantine/locks,dotnet-home,gate}`; `cp` the five tools. Write `owned_x388.txt` and `commit-message-x388.txt` whole (subject `Sign-in cells: a refresh answering another user's id token, and a store that breaks during a callback`), sha256 in STATUS. `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -n -P '\bS2[89]_' -- tests/Datasec.Suite.Server.Tests` prints nothing (control `\bS27_` prints `SC:903`; this git's `-E` has no `\b`); `git grep -c -F 'RefreshObjectId' -- tests` prints nothing (control `Held { get; set; }` on `SF`: 1). An open PR or branch holding `SC` or `SF` (GET): STOP. Re-print every WHY line by `grep -n` at BASE. Read the READ LIST. BASE (HEAVY): locked restore, build, the Server test executable whole; print its Total (0: STOP).
2. **The cells.** Rules 1-3. Build `0 Warning(s)` (an analyzer warning on a new line is a STOP question). Selector runs (print `SC:25` `public sealed class SignInCellTests`, namespace `Datasec.Suite.Server.Tests` at `SC:16`, and both method names): `-method Datasec.Suite.Server.Tests.SignInCellTests.S28_a_refresh_answering_another_users_id_token_ends_the_session_and_hands_out_nothing` (Total 2) and `-method Datasec.Suite.Server.Tests.SignInCellTests.S29_a_store_that_breaks_during_a_callback_closes_the_page_and_the_post_prompt_is_failed_with_no_session` (Total 1); a Total of 0: STOP. Every row green (a red row is `STOPPED: NEEDS TUESDAY <row> is red at BASE` with its first failure: these cells pin landed behaviour). Then `S01` to `S27` by `-class Datasec.Suite.Server.Tests.SignInCellTests`: every earlier row green (the fake's change must not move them). The Server executable whole: Total = Step 1 + 3 (2 rows + 1 fact: DERIVED), Failed 0.
3. **Mutants** (`<lane>/scratch/mutants_x388.json` in the `mutants_c3.py` form; ONE suite `entra`: project `tests/Datasec.Suite.Server.Tests/Datasec.Suite.Server.Tests.csproj`, exe `tests/Datasec.Suite.Server.Tests/bin/Release/net10.0/Datasec.Suite.Server.Tests`, prefix `src/Datasec.Suite.Identity.Entra/`; cells `SignInCellTests.S04`, `.S17`, `.S28`, `.S29`). Two rows, each OLD with its newline, count 1 at 9514b96a (python `str.count`):
   - **mOtherSubjectTaken** in `ER`: OLD `            if (claims is not null && !string.Equals(claims.ObjectId, subject, StringComparison.Ordinal))` NEW `            if (claims is not null && string.IsNullOrEmpty(claims.ObjectId))`; expected `SignInCellTests.S28`.
   - **mStoreFailureLeaks** in `EC`: OLD `        catch (Exception)` (the whole line `EC:71` with its newline; `catch (Exception)` occurs once in `EC`, MEASURED), NEW `        catch (Exception) when (form is null)` (never true: `form` is checked non-null at `EC:59`); expected `SignInCellTests.S29`.
   PREDICTED rows (drafter's trace): mOtherSubjectTaken reds S28 `other` only (the other user's grant is taken: `GetNewTokenAsync` hands out a token); `same` stays green. mStoreFailureLeaks reds S29 (the route answers 500, so `AssertClosingPageAsync` fails at its status). **Kill census, Server project** (MEASURED at 9514b96a): the test projects reaching `src/Datasec.Suite.Identity.Entra` by csproj references are `tests/Datasec.Suite.Identity.Entra.Tests` directly and `tests/Datasec.Suite.Server.Tests` through `src/Datasec.Suite.Server`; the Server suite's whole run is its census and `mutants_c3.py`'s MATCH its predicate. JSON sha256 in STATUS first. Compile each NEW once, one at a time, undone after (error: STOP question). ONE `run`, owner `'B2867C seat X388'`: 2 MATCH, undone equal True. From each `logs/mt-<name>.log` print every S28/S29 row's PASS/FAIL and first failing assertion; a red outside the PREDICTED rows, or a time-out instead of an assertion: STOP question. DIFFER with only 247 extras: re-run that one once; otherwise STOP.
4. **Kill census, Entra project (RECORDED, never a predicate, never a STOP):** for each of the two mutants: `apply` into `<lane>/keep`, heavy build and heavy whole run of `tests/Datasec.Suite.Identity.Entra.Tests` (exe `tests/Datasec.Suite.Identity.Entra.Tests/bin/Release/net10.0/Datasec.Suite.Identity.Entra.Tests`), `undo` (equal True: else STOP). Print the Total line and every red cell's name (PR 91's own cells are expected among them; the drafter predicts no set).
5. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`). `git add` the 2 files by name; OWNED PATHS; lock files equal BASE. Whole solution `failed: 0` (`TIMEOUT=1800`). The four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count (no new file: DERIVED).
6. **CHECKS:** OWNED PATHS by program (plant `ER`: fires; quarantine). `git diff -U0 <BASE>`, counting lines starting `-` or `+` other than the file headers (`--- a/`, `+++ b/`): `SF` removed 2 added 10; `SC` removed 0 added 67. No changed line of either file names `S04_`, `S17_`, `S21_`, `S27_` or `HeldAnswers` (the drafter ran this on its scratch build of Rules 1-2, removed lines included: 0 each; controls `S28_` 1, `S29_` 1, `RefreshObjectId` 3 in `SF`'s changed lines). `gitleaks git --staged` clean (a planted `ghp_` finds 1). `words.py` on the added lines and the message (`CONTROL FIRED: 13 of 13`; the drafter's run on Rules 1-2 and the subject: `WORDS: clean`). Non-ASCII bytes ADDED 0 (a planted `\xc3\xbc` counts 1). CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x388.txt'`, the configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main. Moved with `SC`, `SF` or a `src/Datasec.Suite.Identity.Entra/` path changed: STOP. Moved otherwise: rebase (conflict: abort, STOP), redo Steps 2 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 3> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (drafter's read of 9514b96a, push run 48141204665: success, `total: 5932` on linux and windows, `RULES: clean (1172 files)`, `Ran 162 tests`, skipped 4 / 21, GUARD clean 48 / 49). Red: STOP, never re-run.
8. **CONTEXT:** at about 70% start no new step; at about 75% stop safely and write `<briefs>/2026-12-09_B2867C_X388_HANDOVER.md`, last line `HANDOVER B2867C-X388: next <step> | done <steps>`.
9. **STATUS:** a section per step, plus PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN and FOR RECORDS (227's m1 closes on landing; its Info I1-I5 stay as named limits, among them the fail-closed answer after the broker's 30 s refresh bound). **LAST LINE** is one of: `READY B2867C-X388: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`), `STOPPED: NEEDS TUESDAY <q>`, `BLOCKED: <reason>`, or the HANDOVER line.

## READ LIST (lines at 9514b96a)
`<project>/CLAUDE.md`; `SF` 60-125, 366-510, 540-553; `SC` 1-40, 140-182, 548-582, 763-782, 895-968; `ER` 30-65; `EC` 50-80; `SecretClientCredential.cs` 38-64; `SignInRoutes.cs` 202-290; `TokenBroker.cs` 295-406, 473-519; `HostRig.cs` 355-400; `gate/mutants_c3.py` 1-40; `gate/heavy.py` 1-30. 55075 bytes (MEASURED by program over the files at 9514b96a) plus this kit.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock. A restore error other than NU1900: STOP. | RECORDED locally (never a STOP): 247: a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`. 204: a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch. Any hosted red is a STOP. | **Partition** (drafter's `partition2867.py`, planted `PanelPhoneSignInCellTests.cs` FIRED): `SC` and `SF` are shared with no live kit (X384, X385, X380, X383, N229-N231), no other lane of this commission (B2867A, B, D) and no open PR (0 at drafting). B2867A (seat X386) and X384 build and run the same Server test PROJECT: one heavy slot. Seat X380 holds `EntraTests.cs`: Step 4 only runs that project, it never edits it. No printer, tenant, Azure, deploy or relay: every Microsoft answer is the fake's. | A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo. STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 how a cell reaches a refresh: (a) `GetNewTokenAsync` (forced, no clock); (b) a short `expires_in` knob in the fake and `GetTokenAsync`. | Q2 S28's post prompt before the refresh: (a) kept (the session is the one a device's post prompt answered, as S04); (b) dropped. | Q3 a mutant compile error, or a fake change that reds an S01-S27 row: (a) STOP question; (b) the seat's nearest equivalent.

## Stamp
- (S1) STAMP: Tuesday s505, 09:03 (kit read whole with the Read tool, 134 lines). STAMP CORRECTIONS, these WIN over the frozen text: (a) line 93 'an open question of the product owner's on the issuer' is STALE: card datasec-oxpd-unicode-authority-issuer-1209 is RULED a (07:25; decision_queue.sh show, read this session). The ban on IdTokenReader.cs, EntraSignIn.cs and EntraTests.cs STANDS, now because kit B2875A (seat X391) owns them next. (b) line 117's 'live kit' list is history: X384, X385 and X386 LANDED; X380 is HELD and never launches; no OXPd seat pane is live (tmux list-panes) and open PRs are 0 (GET), so SC and SF are shared with nobody. (c) IdTokenReader.Read is called at ER:50, so B2875A later touches the refresh path S28 pins: X388 lands FIRST. Checks carried from s503 at 8b8d2682 (main has NOT moved since: GET): every WHY line re-printed and equal (ER:50-54, TB:131-134 force: true, TB:482-485, ITB:9 and :21, SF:81-82, 99-114, 485-486, 495, SC:16, 25, 180, 580, 903, 966-968, EC:59, 63-77, SCC:45-51, SR:251-255, 266-270, HostRig:374, 390); mutant OLD counts 1 and 1. This session: matching-refs heads/b2867c 0 (control heads/b2860a 1), open PRs 0, 'b2867c' names in <project>/.tools 0 (463 entries), 'x388' in Briefs 0 (control x386 2), dotnet 10.0.404.
- (S2) BASE (and hosted total and rules count if main moved): 8b8d2682172c81c98810d19e88f6200f9d74d726 (GET commits/main this session). Main moved 9514b96a -> 8b8d2682 by 3 commits touching the Onboarding README, Oxpd1OnboardAgentVerbTests.cs and PanelPhoneSignInCellTests.cs only (s503's compare): none of SC, SF, ER, EC, SecretClientCredential, SignInRoutes, TokenBroker, HostRig. HOSTED at 8b8d2682: push run 48168318455, the kit's own hosted3.py with --total 5938 --rules 1172 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49 printed 'HOSTED 8b8d2682...: PASS' (total: 5938 on linux and windows). So Step 1's BASE Total is measured locally as the kit says, and Step 7 uses --total 5941 (5938 + 3) and --rules = Step 5's count (1172 expected: no new file). Step 7's drafter figures (9514b96a, run 48141204665, 5932) are SUPERSEDED by these.
- (S3) PANES AND SLOT: No OXPd seat pane live (tmux list-panes -a at 09:03: fleet:0 Tuesday, fleet:9 and fleet:10 plain shells); no wave1 heavy lock under <project>/.tools (0 'wave1' names); load1 2.93. X388 is the ONLY OXPd build lane: heavy.py slot 1 is free.
- (S4) Q-ANSWERS: Q1 a (GetNewTokenAsync, forced, no clock). Q2 a (post prompt kept, as S04). Q3 a (STOP question). Tuesday's decisions, the kit's defaults.
- (S5) MODEL-AND-LEVEL: model: claude-opus-5-5 (models_latest.json levels.opus) -- row C3 (fleet/specs/model-routing.md:93; <project>/CLAUDE.md:7 newest Opus) -- P1 OXPd first -- 7d gauge 20% (Tuesday statusline). BRIEF_SEAT_LEVEL=opus.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62 | heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 | hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce | mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27 | words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (shasum -a 256 this session; prefixes equal X386's S6 per s503).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start = the seat's first STATUS line; push by start + 3 h; READY by start + 4 h; stop at start + 5 h (write the HANDOVER). Stamped 09:03.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X388 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2867C_SEAT-X388_oxpd2-server-signin-refresh-subject-and-broken-store.md'"`

READ-WHOLE-BY-TUESDAY: DONE
