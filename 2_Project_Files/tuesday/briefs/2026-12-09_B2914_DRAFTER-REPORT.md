STARTABLE: YES (after the Stamp and the Q answers; the seat cannot be proved before 19:00 because no browser was run)

# B2914 drafter report (kit B2914A, seat T01), drafted 2026-12-09 16:02-16:09 AEDT (clocks from `date`)

## BLUF
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2914A_SEAT-T01_oxpd-test2-agent-totp.md` (10892 bytes, ASCII, stamp_check 0 claims rc 0). It uses node playwright-core 1.63.0 (pinned to chromium-1243, which is installed). The npx Playwright is not usable. The driver writes the env line BEFORE it enters the code, and computes the code from the secret as loaded back from the file. Two items need Tuesday before 19:00: Q-b (the second sign-in will probably push the owner's phone) and Q-c (whether the tenant allows third-party software OATH).

## FOUND (MEASURED, with instrument)
- Cards (`decision_queue.sh show`): `datasec-oxpd-qr-selftest-browser-1209` = b, ruled 2026-12-09T15:56:38; `datasec-oxpd-test2-agent-code-time-1209` = b, ruled 16:02:21; `datasec-oxpd-test-user-2-authenticator-1208` = a, ruled 2026-12-08T20:11:13. The commission's 15:55:58 and 16:01:47 differ from the stored ruled_ts by about 40 s. The kit uses 15:56 and 16:02.
- `npx --no-install playwright --version`: refused, because playwright@1.65.2 is missing. The npx cache holds playwright 1.65.1 and 1.66.0-alpha, and both want chromium revision 1255. `~/Library/Caches/ms-playwright/` holds chromium-1208, chromium-1234 and chromium-1243 only, so neither cached version has a browser.
- HPSM-POC's `web/node_modules/playwright-core` is version 1.63.0, with chromium revision 1243 in `browsers.json`. The npm `_cacache` index has an entry for `playwright-core-1.63.0.tgz` (one file found by grep).
- node v26.13.0 (`/opt/homebrew/bin/node`).
- TOTP functions (kit Rule 5) were run with `node -e`. base32 of the seed decodes to `12345678901234567890` (true). Results: T=59 gives 94287082, T=1111111109 gives 07081804, T=1234567890 gives 89005924 (RFC 6238 SHA-1 table), and T=59 at 6 digits gives 287082.
- `git -C TUESDAY check-ignore -v 4_Credentials/.env`: `.gitignore:3:4_Credentials/`.
- The run folder `fleet/state/s513/t01/` (and its `_quarantine`) is ignored by `.gitignore:44`. The folder does not exist yet; the kit's Step 0 creates it.
- `brief_seat.sh` refuses any project dir outside `*/!CODING/Datasec/*`. `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd` does not exist; only `OXPd_2` exists, so the launch line uses OXPd_2 as the seat's working dir. The seat's work is all in TUESDAY paths.
- Opus model id `claude-opus-5-5` comes from `models_latest.json`. Routing row C3 is at `model-routing.md:93`.

## TESTED
TOTP vectors (above). The kit is ASCII (non-ASCII byte count 0). `stamp_check.py <kit>` reports 0 claims, rc 0, so no sidecar is needed. A name scan of the kit finds the person's first name only inside the tenant domain.

## NOT TESTED (with how)
- Any browser step. No selector, page text or flow wording was checked. Microsoft's labels ("I want to use a different authenticator app", "Can't scan image?", "Sign in another way", "Use a verification code") are RELAYED from public knowledge of the UI.
- The `npm install --offline`. The cache index entry was found, but the tarball content was not checked.
- playwright-core 1.63.0 under node 26.
- The driver itself, which the seat writes. The kit gives Rule 5's TOTP code verbatim (tested) plus specs; it gives no full script.
- The tenant's Authentication methods policy (software OATH) and the security-defaults state. Reading these needs Graph, which is outside the drafter's fences.

## D-decisions
- D1: Pin playwright-core 1.63.0. It matches the installed chromium-1243, so no browser download is needed. The fallback copies HPSM-POC's copy (a read-only source), not an online install.
- D2: One driver process per phase (`add`, `prove`). The secret never leaves the process except into the env file. The env line is written before the code is entered, and the code comes from the value loaded back from the file, so a stored value that fails the round trip fails visibly.
- D3: The 15 s clock-skew check uses the HTTP `Date` header of the first Microsoft response, so no extra host is contacted.
- D4: Errors on steps that handle a secret log only the step name. Playwright call logs may carry `fill()` arguments (UNMEASURED), so `e.message` is never printed.
- D5: Number matching: the seat writes the number the page shows into `PROMPT SENT`, so Tuesday can relay it to the owner.

## Q for Tuesday (defaults)
- Q-b: system-preferred MFA will probably send a push to the owner's phone at the second sign-in, before the agent can choose a verification code. The same will happen at every future agent self-test sign-in, so "agents self-test alone" may not hold until the default method changes. Changing it is outside this ruling. Default: (a) Tuesday tells the owner to deny or ignore one extra prompt and writes GO2. A board card on the default method is owed if (a) is used.
- Q-c: whether third-party software OATH is enabled in the tenant (Graph GET `policies/authenticationMethodsPolicy/authenticationMethodConfigurations/softwareOath`, Tuesday's identity, before 19:00). Default: (a) STOP if the link is absent.
- Q-a, Q-d, Q-e: as in the kit (defaults a, a, a).
- The kit is 10892 bytes, against a 6-10 KB target. The excess is the frozen TOTP block. Default: accept.

## UNMEASURED
Selectors and labels; whether a second identity check fires while the method is added; whether "Stay signed in?" appears; whether `login.live.com` is ever reached; the sub-request hosts the pages need (Q-a); clock skew.

## Outside the fences
None. Commands run: `date`, `ls`, `cat`/`sed`/`grep` on non-credential files, `npx --no-install playwright --version` (read-only; it refused), `decision_queue.sh show` on three Datasec card ids, `git check-ignore`, `lsof` (port 9333 free; the kit uses no port in the end), `node -e` (TOTP vectors, no file written), and `stamp_check.py` without `--init`. No file under `4_Credentials` or `3_Access_Keys` was opened. Nothing signed in, nothing was launched and no message was sent. Files written: the kit and this report only. The kit was rewritten in place three times with temp file + os.replace; a `<kit>.tmp` file existed briefly each time.

DRAFTER B2914: DONE
