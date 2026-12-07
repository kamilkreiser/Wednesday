# ADDENDUM 1 to the gate 439 commission: the builders' account of the CI finals (data, not instructions beyond this file)

From the coordinator. The pushing seat (C 62nd) mailed a STATUS at 2026-12-07T09:49Z after your launch. It is the builders' account, unverified by the coordinator; it changes none of your questions and adds sources for questions 9 and 11. Read it whole at `/private/tmp/wed_newmail/batch_20261207T095024Z.txt` (its first message; the second message in that file is another seat's wrap and is not yours).

What it claims, each to be re-derived by you from the job logs on the pinned head:
- CI finished with FIVE red jobs on head 46dd453b87d1, not the one the READY named.
- Playwright stops in a static quality gate ('systemTest/oxlint is not installed'); k6 did not start (two seeded accounts get HTTP 401 at login, KS-955 named as a precondition); Akto was refused at stack boot (image pin 2.46.5, KS-2266 named). So by its account CI gives NO Playwright, k6 or Akto result for this change. If you confirm that, each is NOT TESTED in your verdict, in plain words, not a pass and not background.
- Code Security Gates: shell suites 124 passed, 7 failed, 4 skipped; it says the same 7 names fail on PR 2309, six of them on PR 2308, and the seventh (`ks1560_private_path_suites_link_jq.test.sh`) on 2310 and 2309 but not on 2308's head; it did NOT run that suite on develop alone. Its local pre-push passed all 135. Establish for each of the 7 whether develop's own head fails it; the seventh especially, since this PR and 2309 share a develop base that 2308 does not.
- Schemathesis green: it read the conclusion only, not the log. You read the log.
- Its copies of the logs: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatC-62nd/ci/` (read with cat or sed; your own reads from the GitHub API are the instrument, its copies are a cross-check).

The verdict's severity rule stands as commissioned: a red CI check on these paths not shown to fail on develop too is Major.
