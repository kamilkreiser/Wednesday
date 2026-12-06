# COMMISSION B2717T (Tuesday s453, Sun 2026-12-06, written after the B2717 drafter report landed and a clock read of 14:10): BUILD the deploy tool `vm2717.py` that kit B2717A (seat X307) needs, by re-cutting `vm2659.py`, in scratch only

**You are a read-only TOOL DRAFTER (Opus).** You write one Python tool, its selftest, and a short report in your scratch. You run no az command, no network call, no deploy and no printer call; the tool's az lines are NEVER RUN ON AZURE by you.

## The spec (read whole; it is the spec, not this summary)
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2717A_SEAT-X307_oxpd2-m577-panel-key-enrolment.md`, section **THE TOOLS**, the bullet beginning "`vm2717.py` (NOT BUILT; Q-2)": every change listed there, exactly, and nothing else. Also read THE WORK Steps 2, 4, 5 and 6 of that kit (the entries, judges and their order the seat will call) and the drafter report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2717_DRAFTER-REPORT.md`.
- The source: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/d2660T/seat-tools/vm2659.py` (sha256 `0838a24761cd2049072773d65fe52c624c651cc4f16ae601a9e28aec6da3d86d`, re-hash first and STOP on a difference; never edit it) and `dep2339.py` (find it by the sha256 the kit names; re-hash). The commission that built vm2659 is in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` (grep `2660T`): read it for the house form of a tool re-cut.
- Tuesday's answers at this commission (the seat kit's Qs): Q-1 path (b) YES; Q-2 YES (this commission); Q-3 X307 makes the key; Q-4 `<project>/3_Access_Keys/oxpd2-m577-panel-key.txt`, mode 600; no `sput-entra` entry (refused by the tool).

## Output
- Tool: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s453/d2717T/seat-tools/vm2717.py`. `--selftest` must end `SELFTEST: <n> of <n> PASS` and each mutant the kit lists (a second member added; the hash printed wrong; `sput-entra` accepted; a write before its judge) must make it fail (print each mutant's result). `list` and `plan` as vm2659's. Prove `dryrun fire` and `dryrun refuse` print what vm2659's do for the same shape.
- A unified diff vm2659.py -> vm2717.py at `.../d2717T/vm2659_to_vm2717.diff`, and a count of changed hunks, each hunk mapped to the kit bullet that asks for it (an unmapped hunk is a defect: remove it or name it).
- Report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2717T_TOOL-REPORT.md`: first line `TOOL: READY|NOT READY - <one line>`; the tool's sha256 and line count; selftest and mutant results quoted from the runs; the hunk map; anything in the spec you could not do or that contradicts vm2659's guards (STOP-class Q, with a default).

## Fences
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole). Never cd; quote paths (`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`, it holds `!`); run selftests with `TMPDIR` set to `.../d2717T/tmp`; never write to /tmp or any project folder; never print a secret; never delete. No az, no gh write. Do not touch the kits B2717A/B2717B or the R430 drafter's files (B2718).
Reply under 100 words: TOOL READY or not, sha256 prefix, selftest n of n, mutants failing as required (count), hunks mapped.
