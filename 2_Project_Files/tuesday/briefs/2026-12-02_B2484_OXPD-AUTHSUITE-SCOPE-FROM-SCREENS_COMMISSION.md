# COMMISSION B2484 (Tuesday s364, 2026-12-02): the AuthSuite Manager scope, from the walkthrough's screens

**You are a read-only analyst.** Write ONLY `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2484_AUTHSUITE-SCOPE.md` (first line a one-sentence ANSWER), a paste-ready file `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2484_QUESTIONS-FOR-STEVE.md`, and scratch (frames included) under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2484/`. No Jira, GitHub, printer, board or message action; nothing written in any project or on the DEV-Working share. Client material: internal. Time box about 75 minutes. Model: Opus.

## The authority
- Kam, live board 2026-12-02 15:44, card `datasec-oxpd-authsuite-manager-deploy-change-1202`: "a — Wait for part 2, then scope it" (read the card whole: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-authsuite-manager-deploy-change-1202`). Part 2 arrived at 18:08 as a Teams transcript. **Scoping is ruled; building is not:** nothing is built, no repository is touched, and the change to Steve's tool stays a proposal.
- Kam's 15:44 line, verbatim: "we should allow the client, through WebjetAdmin or EWS or our tool to define and deploy their CA".

## Read first (whole; cite lines)
1. The part-2 analysis `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2483_ANALYSIS.md` (section 3 is your starting draft; build on it, do not repeat it) and its transcript text `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2483/p2.txt` (P2 line numbers; the walkthrough runs P2:12, at 0:47, to P2:110, at 32:35).
2. The part-1 analysis `..._B2470_ANALYSIS.md` (its AuthSuite lines).
3. The Button Manager analyses `..._B2476_ANALYSIS.md` and `..._B2478_ANALYSIS.md` (heads: the five differences an OXPd 1.x button registration must carry).

## The screens (the transcript is voice only)
The recording, READ ONLY: `/Volumes/DEV-Working/Datasec/WIP/OXPD Questions/Call with Kamil Kreiser-20261202_153232-Meeting Recording.mp4` (1920 x 1080, 4801 s, read by Tuesday with ffprobe). Extract still frames ONLY into your scratch with `/opt/homebrew/bin/ffmpeg` (never write beside the recording): first one frame every 20 s across 0:40 to 33:00, then denser where the transcript says a screen changes. Read them with the Read tool. Keep the frames you cite; name each by its time.

## What the scope answers
1. **What the tool is, from its screens:** each screen shown (time, title, fields, actions), what it stores (printer list, groups, credentials, licence fields, jobs), how a deployment job is built and run, and what it shows of pre-flight checks.
2. **SCOPE v2:** B2483 section 3.3's eleven items, each now marked SEEN (with the frame time) / SAID (with the P2 line) / UNKNOWN, and rewritten where the screens change it. Keep Kam's "as little as possible" (part 1). Mark item 6 (the client's CA) with its route UNMEASURED unless a screen shows one.
3. **The smallest first change** that lets the tool deploy our OXPd server to an OXPd 1.x printer (the button registration, B2478's five differences), as numbered steps with what each needs from Steve's side and from ours.
4. **Hazards:** anything in the tool that could break an OXPd printer (B2483 noted the web-services pre-flight, P2:102).
5. **QUESTIONS-FOR-STEVE.md:** a short, paste-ready list in Kam's voice for him to send Steve (no internal names, no seat or brief numbers, no file paths), numbered, one question per line, at most twelve: the repository and how a pull request reaches his colleague; the web-services pre-flight; whether OXPd printers need HP's essential licence; plus the open list questions B2483 section 5a item 6 names, trimmed to those the scope needs. Under each question, one line saying why it is needed.

## Binding lines
No `cd`; quote every path (it holds spaces). Never type a clock (print `date`). Every "not shown" claim names the frame span searched. A screen you cannot read clearly is UNREADABLE, never guessed.
