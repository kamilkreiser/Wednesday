# COMMISSION B2939 (Tuesday s519, Wed 2026-12-09, written after the 20:05:43 `date` read): READ ONLY. Can Kam test signing in with a PASSKEY through OXPd's "phone sign-in by link" route, and what are the exact steps?

## Why (Kam's words, live board 2026-12-09 20:02:57, Datasec/OXPd, verbatim)
"please test it as this would be a step back (doing it on phone not printer) but multiple steps forward (using passkeys).  so a big move forward"
It answers Tuesday's board line bf-9e90f6639fb9: the printer panel's browser cannot do passkeys (the 2026-11-25 evaluation, card passkey-route-1125 = c, parked); the phone link moves Microsoft sign-in onto Kam's phone, where a passkey should work, but this is untested end to end. A test, not a design change.

## What to read (sources, never a handover)
- Repo datasecau/OXPd_2, main by GET (record the sha; Tuesday's last read was 3ab03792). `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' gh api -X GET repos/datasecau/OXPd_2/...` (name the repo; never `:owner/:repo`). GET only.
- PR 242 ("Phone sign-in by link: the four screens as renderers", merged 2026-12-08) and every later PR touching the phone sign-in: find them by GET (search PR titles for phone / link / sign-in), list number, title, merge sha.
- At main: the phone sign-in route code end to end: the panel page that shows the link or QR, the route the phone opens, the Microsoft sign-in redirect (authorize URL, client id source, redirect URI, prompt / login_hint parameters), the callback, and how the panel learns the sign-in finished. Give file:line for each hop. Say plainly which hops exist as live routes on the server and which are renderers only (drawn, held for screen approval, or answering a placeholder such as 503).
- Where can it run TODAY: is there a hosted dev server (Azure, resource group, host name) or only the local lab server; what does the M577 at 192.168.8.157 reach; does the phone need to reach the server (same Wi-Fi, a public host name, a tunnel)? Read the project's README, deploy notes and `1_Project_Definition/` (CLARIFICATIONS.md, BACKLOG) for the hosting facts; cite each.
- The lab tenant side: what does a passkey need from Entra for the test user (Authentication methods policy: passkey / FIDO2 enabled for the user), and does the app registration's flow (auth code + PKCE in the phone's own browser) allow it? Cite Microsoft's documentation pages you open (URL), or write "unmeasured".

## Output
ONE file `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2939_PHONE-SIGNIN-PASSKEY-TEST-READ_REPORT.md`:
1. VERDICT: can the passkey-on-phone test run end to end on main today: YES / NO / PARTLY, in one sentence, with the missing hop named.
2. The route map (each hop, file:line, live or renderer-only).
3. If NO or PARTLY: the smallest build that would make it testable (files, size estimate as a range, what Kam must provide), and whether it touches anything signature-class (production, money, HP-facing, Azure spend).
4. Draft TEST STEPS for Kam (only if YES or PARTLY): one step per block, what he presses on the printer and on his phone, what he should see, and what the agent watches; the agent never holds a passkey.
5. FOUND / TESTED / NOT TESTED / HOW.
LAST LINE exactly `B2939: DONE`.
Rules: read only; no write outside that one report; no `cd`; no build, run, deploy, push, comment, mail or message; never open files under `4_Credentials` or `3_Access_Keys`; never touch the printer or any Azure resource. Reply under 60 words.
Model: Opus (routing: an auth-flow design read that a card to Kam rests on; Tuesday's choice, written as mine).
