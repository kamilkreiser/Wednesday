#!/usr/bin/env python3
"""partition_check.py: this kit's partition against every LIVE lane, by program (design B3059 K15a; B3062).

A BARE CALL (no arguments) prints this usage and exits 2. It never writes anything.
  python3 -I partition_check.py <kit.md> --lanes-root <project>/.tools --status-dir <project>/1_Project_Definition/Briefs
                                 --project <project dir> [--owned <file>] [--stop <file>] [--panes-file <file>]
  python3 -I partition_check.py --list-live --lanes-root ... --status-dir ... --project ...   (for a commission)
--lanes-root and --status-dir repeat. --panes-file (test hook) replaces `tmux list-panes -a -F '#{pane_id}|#{@cockpit_name}'`.

WHY: stamp checklist item 15 runs the other live lanes' paths through this kit's STOP list with a planted control.
Two faults it closes: (1) a lane whose owned file the kit also owns (two writers); (2) the 2026-12-11 R458 false
STOP: kit B3050C stopped on the FINISHED X412 lane's `BACKLOG.md` line (12-09), because "every owned file that
exists" counted a lane that had ended (DRAFTER_RULES, last rule, s550).

LIVENESS (DRAFTER_RULES s550: "a LIVE lane's list: one whose STATUS last line is not READY/DONE/STOPPED-final, or that
has an open pane"): a lane is LIVE when a pane's @cockpit_name names its seat (or kit) id, OR its STATUS file's last
line is not a final marker. The final markers are READ at run time from tools/status_watch.sh's `case` line (one
list, never a copy). Of those, HANDOVER B*, PARTIAL* and BLOCKED:* are printed as RESUMABLE lines for the coordinator
to read (a successor may hold the paths; whether it still binds is a ruling, K9) and are not counted, as status_watch
and s550 treat them. A lane with no STATUS file is LIVE (unknown is never finished).
A lane = `<lanes-root>/<dir>/gate/owned_*.txt`; seat from `owned_<seat>.txt`, kit id from `<dir>`'s first part;
STATUS = `<status-dir>/*_<KIT>_<SEAT>_STATUS.md` (newest by name). Owned entries are normalised: an absolute path
under `<project>/2_Project_Files/` becomes repo-relative, under `<project>/` project-relative; a trailing ` (...)` note
is dropped; a line holding no path is listed as NOT-A-PATH and never compared. The kit's own seat (`SEAT-<id>` in
its file name) is SELF and skipped.
THE CHECK, for every LIVE lane path: OVERLAP when this kit owns it too (two writers); UNFENCED when this kit's STOP
list (the PARTITION paragraph or section, aliases and {a,b} braces expanded, `**` spans folders; or --stop <file>) does
not hold it. Before the real check two PLANTED controls run on synthetic lanes: one owning this kit's first owned
path must read OVERLAP, one owning `zz_b3062_planted/never.cs` must read UNFENCED. A control that does not fire is
NOT-RUN.
VERDICTS: rc 1 FAIL on any OVERLAP or UNFENCED. rc 3 NOT-RUN on: no owned list for the kit, a control that did not
fire, status_watch.sh's markers unreadable, tmux unreadable (and no --panes-file), a pane list of 0 panes (the
caller's own pane must be there). rc 0 PASS otherwise (finished lanes print "finished, not counted"). rc 2 usage.
Arms: tests/partition_check_arms.sh.
"""
import argparse, fnmatch, glob, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import kitparse as kp  # noqa: E402

NAME = "partition_check"
RESUMABLE = ["HANDOVER B*", "PARTIAL*", "BLOCKED:*"]


def final_markers(sw_path):
    txt = kp.read(sw_path)
    for line in txt.split("\n"):
        s = line.strip()
        if s.startswith("VERDICT:*|") and s.endswith(")"):
            alts = s[:-1].split("|")
            return [x.replace('"', "") for x in alts]
    raise RuntimeError(f"no `VERDICT:*|...)` case line in {sw_path}")


def is_final(last, markers):
    return any(fnmatch.fnmatchcase(last, m) for m in markers)


def is_resumable(last):
    return any(fnmatch.fnmatchcase(last, c) for c in RESUMABLE)


def norm(entry, project):
    e = entry.strip()
    if not e or e.startswith("#"):
        return None
    if "\t" in e:  # `path<TAB>M`, `M<TAB>path`, `path<TAB>A<TAB>note`: keep the one field holding `/` (kit B3050C Step 2)
        fields = [f.strip() for f in e.split("\t") if "/" in f]
        if len(fields) != 1:
            return "NOT-A-PATH:" + e
        e = fields[0]
    e = re.sub(r"\s+\(.*\)\s*$", "", e).strip()
    repo = os.path.join(project, "2_Project_Files") + "/"
    if e.startswith(repo):
        return e[len(repo):]
    if e.startswith(project.rstrip("/") + "/"):
        return e[len(project.rstrip("/")) + 1:]
    if " " in e or "/" not in e and not re.search(r"\.\w+$", e):
        return "NOT-A-PATH:" + e
    return e


def lanes(roots, status_dirs, project):
    """One lane per `<root>/<dir>` holding gate/owned_*.txt (every owned file of the dir is unioned).
    Seat: the `[a-z]+<digits>` after the dir's first `-` (b3050a-x466 -> X466), else the same shape at the start of
    an owned file's name (owned_x336_split.txt -> X336). STATUS: `*_<SEAT>_STATUS.md` (seat ids are unique; the kit
    letter in a STATUS name can differ from the dir, b2817-x356 -> B2817A_X356), newest by name; a lane with no
    seat matches `*_<KIT>_STATUS.md` / `*_<KIT>A_STATUS.md`."""
    out = []
    for root in roots:
        dirs = sorted({os.path.dirname(os.path.dirname(f)) for f in glob.glob(os.path.join(root, "*", "gate", "owned_*.txt"))})
        for ld in dirs:
            d = os.path.basename(ld)
            kit = d.split("-")[0].upper()
            files = sorted(glob.glob(os.path.join(ld, "gate", "owned_*.txt")))
            m = re.match(r"^[^-]+-([a-z]+\d+)", d, re.I)
            seat = m.group(1).upper() if m else None
            if not seat:
                for f in files:
                    m = re.match(r"^owned_([a-z]+\d+)", os.path.basename(f), re.I)
                    if m:
                        seat = m.group(1).upper()
                        break
            sts = []
            for sd in status_dirs:
                for f in os.listdir(sd):
                    U = f.upper()
                    if not U.endswith("_STATUS.MD"):
                        continue
                    if (seat and f"_{seat}_STATUS.MD" in U) or (not seat and (f"_{kit}_STATUS.MD" in U or f"_{kit}A_STATUS.MD" in U)):
                        sts.append(os.path.join(sd, f))
            sts.sort()
            entries = []
            for f in files:
                for l in kp.read(f).split("\n"):
                    e = norm(l, project)
                    if e and e not in entries:
                        entries.append(e)
            out.append({"dir": d, "seat": seat or kit, "kit": kit, "owned_file": ",".join(os.path.basename(f) for f in files),
                         "status": sts[-1] if sts else None,
                         "paths": [e for e in entries if not e.startswith("NOT-A-PATH:")],
                         "nonpaths": [e[len("NOT-A-PATH:"):] for e in entries if e.startswith("NOT-A-PATH:")]})
    return out


def last_line(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = [l.rstrip("\n") for l in f]
    while lines and not lines[-1].strip():
        lines.pop()
    return lines[-1] if lines else ""


def stop_list(text, al):
    lines = [l for l in text.split("\n") if re.match(r"^\s*(?:-\s*)?\*\*PARTITION", l)]
    for sec in kp.sections(text, r"^## .*PARTITION"):
        lines.extend(sec[1:])
    pats = []
    for line in lines:
        for m in kp.BACKTICK.finditer(line):
            tok = m.group(1).strip()
            res = kp.resolve(tok, al)
            if not res and re.match(r"^[\w.-]+\.\w+$", tok):
                res = [tok]
            for r in res:
                if r not in pats:
                    pats.append(r)
    return pats


def check(lane_paths, owned, stops):
    found = []
    for p in lane_paths:
        if p in owned:
            found.append(("OVERLAP", p))
        elif not any(kp.glob_match(p, s) or p == s for s in stops):
            found.append(("UNFENCED", p))
    return found


def main():
    if len(sys.argv) == 1:
        print(__doc__.split("WHY:")[0].strip(), file=sys.stderr)
        return 2
    ap = argparse.ArgumentParser()
    ap.add_argument("kit", nargs="?")
    ap.add_argument("--list-live", action="store_true")
    ap.add_argument("--lanes-root", action="append", default=[])
    ap.add_argument("--status-dir", action="append", default=[])
    ap.add_argument("--project", required=True)
    ap.add_argument("--owned")
    ap.add_argument("--stop")
    ap.add_argument("--panes-file")
    ap.add_argument("--status-watch", default=os.path.join(os.path.dirname(os.path.realpath(__file__)), "status_watch.sh"))
    a = ap.parse_args()
    if not a.lanes_root or not a.status_dir or (not a.kit and not a.list_live):
        print("usage: partition_check.py <kit> | --list-live, with --lanes-root, --status-dir, --project", file=sys.stderr)
        return 2
    print(kp.lib_line())
    try:
        markers = final_markers(a.status_watch)
    except Exception as e:
        print(f"NOT-RUN: final markers unreadable: {e}")
        return kp.result(NAME, "NOT-RUN")
    print(f"final markers: {len(markers)} read from {a.status_watch} (sha256 {kp.sha256_file(a.status_watch)[:16]}); "
          f"final but RESUMABLE (listed for the coordinator, not counted): {' '.join(RESUMABLE)}")
    if a.panes_file:
        ptxt, psrc = kp.read(a.panes_file), f"--panes-file {a.panes_file}"
    else:
        r = subprocess.run(["tmux", "list-panes", "-a", "-F", "#{pane_id}|#{@cockpit_name}"], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"NOT-RUN: tmux list-panes rc {r.returncode}: {r.stderr.strip()}")
            return kp.result(NAME, "NOT-RUN")
        ptxt, psrc = r.stdout, "tmux list-panes -a"
    panes = [l.split("|", 1) for l in ptxt.split("\n") if l.strip()]
    print(f"panes: {len(panes)} from {psrc} (control: the caller's own pane makes it > 0)")
    if not panes:
        print("NOT-RUN: 0 panes read; the reader cannot see even its own pane")
        return kp.result(NAME, "NOT-RUN")

    self_seat = None
    if a.kit:
        m = re.search(r"_SEAT-([A-Za-z]+\d+)_", os.path.basename(a.kit))
        self_seat = m.group(1).upper() if m else None
    all_lanes = lanes(a.lanes_root, a.status_dir, a.project.rstrip("/"))
    rows = []
    for L in all_lanes:
        idrx = re.compile(r"(?<![A-Za-z0-9])(%s)(?![0-9])" % "|".join(sorted({re.escape(L["seat"]), re.escape(L["kit"])})), re.I)
        pane = [p[0] for p in panes if len(p) > 1 and idrx.search(p[1])]
        tail = last_line(L["status"]) if L["status"] else None
        if L["seat"] == self_seat:
            state = "SELF"
        elif pane:
            state = "LIVE (pane " + ",".join(pane) + ")"
        elif tail is None:
            state = "LIVE (no STATUS file)"
        elif is_final(tail, markers) and is_resumable(tail):
            state = "ended RESUMABLE, not counted (coordinator reads)"
        elif is_final(tail, markers):
            state = "finished, not counted"
        else:
            state = "LIVE (STATUS tail not final)"
        rows.append((L, tail, state))
    live = [(L, t, s) for L, t, s in rows if s.startswith("LIVE")]
    for L, t, s in rows:
        if s.startswith("ended RESUMABLE"):
            print(f"RESUMABLE (not counted; a successor may hold these paths): {L['dir']} {L['seat']} {len(L['paths'])} paths; tail: {t[:90]}")
    print(f"lanes: {len(rows)} owned lists; LIVE {len(live)}; self {sum(1 for r in rows if r[2] == 'SELF')}")
    print("\n| lane | seat | owned | STATUS tail (first 70) | state |")
    print("|---|---|---|---|---|")
    for L, t, s in rows:
        print(f"| {L['dir']} | {L['seat']} | {len(L['paths'])} | {(t or '-')[:70]} | {s} |")
    if a.list_live:
        print("\nLIVE LANES (for a commission):")
        for L, t, s in live:
            print(f"  {L['dir']} {L['seat']} {s}: " + "; ".join(L["paths"]))
        return kp.result(NAME, "PASS")

    kit = kp.read(a.kit)
    print(f"\nKIT {a.kit} sha256 {kp.sha256_file(a.kit)}  self seat {self_seat}")
    al = kp.aliases(kit)
    if a.owned:
        owned = [x for x in (norm(l, a.project.rstrip("/")) for l in kp.read(a.owned).split("\n")) if x and not x.startswith("NOT-A-PATH:")]
        print(f"kit owned: {len(owned)} from --owned {a.owned}")
    else:
        owned, toks = kp.owned_paths(kit, al)
        print(f"kit owned: {len(owned)} from the kit's OWNED PATHS ({len(toks)} tokens)")
    if not owned:
        print("NOT-RUN: no owned list for this kit (an empty list would hide every overlap)")
        return kp.result(NAME, "NOT-RUN")
    if a.stop:
        stops = [l.strip() for l in kp.read(a.stop).split("\n") if l.strip() and not l.startswith("#")]
        print(f"kit STOP list: {len(stops)} patterns from --stop {a.stop}")
    else:
        stops = stop_list(kit, al)
        print(f"kit STOP list: {len(stops)} patterns from the kit's PARTITION")
    # planted controls
    c1 = check([owned[0]], owned, stops)
    c2 = check(["zz_b3062_planted/never.cs"], owned, stops)
    ok1 = c1 == [("OVERLAP", owned[0])]
    ok2 = c2 == [("UNFENCED", "zz_b3062_planted/never.cs")]
    print(f"CONTROL planted lane owning {owned[0]}: {c1[0][0] if c1 else 'nothing'} ({'FIRED' if ok1 else 'DID NOT FIRE'})")
    print(f"CONTROL planted lane owning zz_b3062_planted/never.cs: {c2[0][0] if c2 else 'nothing'} ({'FIRED' if ok2 else 'DID NOT FIRE'})")
    if not (ok1 and ok2):
        print("NOT-RUN: a planted control did not fire, so a 0 below would mean nothing")
        return kp.result(NAME, "NOT-RUN")
    bad = []
    for L, t, s in live:
        for kind, p in check(L["paths"], owned, stops):
            bad.append(f"{kind}: {L['dir']} ({L['seat']}, {s}) owns {p}")
        for npth in L["nonpaths"]:
            print(f"INFO {L['dir']} lists a non-path entry (not compared): {npth}")
    print(f"\nlive-lane paths checked: {sum(len(L['paths']) for L, _, _ in live)}; findings {len(bad)}")
    for b in bad:
        print(b)
    return kp.result(NAME, "FAIL" if bad else "PASS")


if __name__ == "__main__":
    sys.exit(main())
