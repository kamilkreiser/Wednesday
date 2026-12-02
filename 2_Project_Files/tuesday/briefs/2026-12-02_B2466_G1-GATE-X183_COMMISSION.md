# COMMISSION B2466 (Tuesday s362, 2026-12-02): G1 review of OXPd seat X183 (the OXPd 1.x edition release check)

**You are an independent, READ-ONLY reviewer.** Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2466_verify/` (make it). Write two files there plus your scratch:
- `VERDICT.md`. Its LAST line is exactly `GATE B2466: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex of the head>`.
- `landing.txt`. The PR title, base, head and a PR body in the form of the project's recent landings (read PR 126's by `gh api -X GET`). Every CI or deploy sentence in it is taken from workflow lines you read at the head. It ends with the landing command `gh pr merge <n> --squash --match-head-commit <sha40>`.

Fences: no write in the project folder, on GitHub or on Jira (GETs only); no `cd`; quote every path (it holds a `!`); never read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` (every recursive search under the project carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`); no device contact, no Azure call; scratch builds only in your own folder (heavy builds through the project's `heavy.py` if you build; read the kit's HEAVY section first). Every finding carries FOUND, TESTED (its scope, and what you did NOT test) and HOW (the command, a positive control and a negative control). Severity is Blocker, Major, Minor or Info. Time box: about 90 minutes. Model: Opus (project `CLAUDE.md:7`). Tier G1 (`fleet/specs/model-routing.md` row G1: a release and publish guard, a security surface). Round 1 of 2.

- Repo `datasecau/OXPd_2`; `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` for `gh api -X GET` only.
- Head: branch `b2432a/x183-oxpd1-edition-release-check` = `b0ba163fdaa07d032d8c8fd514104939d5bbb325`, one commit on main `bdd6983984ba7f8fc9a8e3820f5e69e3202f1d00` (Tuesday read: ahead 1, behind 0, 9 files). Re-read both yourself.
- **The kit is the acceptance.** Read it whole with its two ANSWER files:
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2432A_SEAT-X183_oxpd2-oxpd1-edition-release-check.md` (THE G1 BRIEF at its line 180 is your question list; answer every item of it);
  - `..._B2432A_ANSWER-1_x183-content-remove-lock-files.md` (Tuesday added ONE csproj ItemGroup `<Content Remove="packages.*.lock.json" />` to D1; judge it by name: does it remove anything the default publish needs, and do the guard counts 40/41 and the editions' counts hold);
  - `..._B2432A_ANSWER-2_x183-lab-r07-red.md` (the Lab R07 red accepted as outside the lane; judge that acceptance).
- The seat's record: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-02_B2432A_X183_STATUS.md` (a claim, not evidence; its DEVIATIONS and FOR TUESDAY list items the kit asks the gate to judge by name, among them the `words.py` hits recorded as the tool's patterns).
- Read what the change protects: can the OXPd 1.x edition's publish carry the OXPd 2 adapter, a file naming it, or an `/oxpd2/` route while the guard reads clean? Is the default build and the default guard unchanged for a customer who does not choose the edition?
- Landing: squash, head-pinned, through CodeQL; one OXPd landing at a time; main's hosted verdict read before the next. A NO GO is told to Tuesday at once in your final message.
