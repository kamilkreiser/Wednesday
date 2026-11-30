# pr_checks_newest.py v2 (2026-12-01, drafter B2383 lane G): reads ONE JSON object on stdin,
#   {"checks": <GET commits/<sha>/check-runs?filter=all&per_page=100>, "runs": <GET actions/runs?head_sha=<sha>&per_page=100>}
# and prints, per check name, the run pr_checks_wait.sh gates on, as
#   "status<TAB>conclusion<TAB>name<TAB>suite=<id><TAB>src=<workflow>/<event><TAB>id=<check-run id>"
# (the first three columns are v1's, so v1's grep patterns still hold).
#
# WHY v2 (ledger _ledger_laptop_datasec.md 2026-12-01 s353 row): v1 took the newest run per check NAME across every
# suite on the head. One head carries a PUSH suite and a PULL_REQUEST suite of the same workflow; after a job re-run on
# OXPd #104 v1 printed ALL GREEN by reading the push suite's linux job (141978887663) while the PR suite's re-run
# (141993244152) had not finished. v1 also read check-runs with the default filter=latest, which DROPS a superseded run
# (MEASURED on #104: filter=all 16 runs, latest 12; the PR suite's failed linux 141987881589 is absent from latest), so
# its --mixed guard could not see the failure it existed for.
#
# v2 selection (all from the API, MEASURED on OXPd #100/#103/#104/#105 and NexusAI #220/#281):
#   * a suite is PR-CLASS when its Actions run has event pull_request / pull_request_target, or event "dynamic" with
#     head_branch "refs/pull/<pr>/head" (CodeQL default setup). Push-event and other suites are NEVER selected; they
#     are printed as INFO lines (a red push run beside a green PR suite is OXPd #105's normal state).
#     The check-runs' own pull_requests field and the suites' pull_requests field read EMPTY on every head above, so
#     they are not used.
#   * a suite with no Actions run (another app, e.g. github-advanced-security's "CodeQL") is APP-CLASS: selected, the
#     newest suite of that app only.
#   * per workflow (workflow_id) the NEWEST PR-class suite (largest run id) is the one read; a check name seen in an
#     older suite of that workflow but absent from the newest is MISSING (printed as "missing", i.e. pending), never
#     filled from the older suite. Within the chosen suite the run with the largest check-run id wins (a job re-run
#     makes a new check-run id in the SAME suite and copies the attempt's other jobs with the original started_at, so
#     started_at ties; ids do not).
#   * guard: every printed name comes from exactly one suite, and every name of one workflow from that workflow's one
#     suite; otherwise "REFUSED MIXED-SUITES" and exit 6.
#   * an Actions-app suite that the runs read does not map (runs read raced the check-runs read) -> exit 7 (UNKNOWN:
#     re-read), never a verdict. total_count above the page -> exit 8 (a table we could not read whole).
# Modes:
#   --pr N               (required) the PR number, for the dynamic head_branch match
#   --superseding ID     (repeatable) a check-run id you deliberately replaced by a re-run: its name is PENDING until a
#                        run with a larger id exists in the chosen suite, and that one older failure is not MIXED.
#   --mixed              print "MIXED<TAB>name<TAB>newest=<c><TAB>older-not-green=<c,...>" for a selected green name
#                        with an older completed non-green run in a PR-class suite of the same workflow (same suite's
#                        earlier attempt, or an older suite from a close/reopen) other than a --superseding id.
#   --info               print the INFO lines (non-selected suites' runs) only.
import json, sys

GREEN = ("success", "neutral", "skipped")
PR_EVENTS = ("pull_request", "pull_request_target")


def parse_args(argv):
    a = {"pr": None, "sup": set(), "mode": "rows"}
    i = 0
    while i < len(argv):
        x = argv[i]
        if x == "--pr":
            a["pr"] = argv[i + 1]; i += 2; continue
        if x == "--superseding":
            a["sup"].add(int(argv[i + 1])); i += 2; continue
        if x in ("--mixed", "--info"):
            a["mode"] = x[2:]; i += 1; continue
        print("REFUSED: unknown argument %r" % x); sys.exit(2)
    if not (a["pr"] or "").isdigit():
        print("REFUSED: --pr N required"); sys.exit(2)
    return a


def main():
    a = parse_args(sys.argv[1:])
    doc = json.load(sys.stdin)
    checks, runs_doc = doc["checks"], doc["runs"]
    cr = checks["check_runs"]
    wr = runs_doc["workflow_runs"]
    if checks.get("total_count", len(cr)) > len(cr) or runs_doc.get("total_count", len(wr)) > len(wr):
        print("REFUSED: a read was paged (check-runs %s of %s, runs %s of %s); this tool reads one page"
              % (len(cr), checks.get("total_count"), len(wr), runs_doc.get("total_count")))
        sys.exit(8)
    pr_ref = "refs/pull/%s/head" % a["pr"]
    suite = {}  # suite id -> dict(cls, wf, src, order)
    for r in wr:
        ev = r.get("event")
        pr_class = ev in PR_EVENTS or (ev == "dynamic" and r.get("head_branch") == pr_ref)
        s = suite.setdefault(r["check_suite_id"], {"cls": "PR" if pr_class else "OTHER", "wf": "wf%s" % r["workflow_id"],
                                                   "src": "%s/%s" % (r.get("name"), ev), "order": r["id"]})
        s["order"] = max(s["order"], r["id"])
    unmapped = sorted({c["check_suite"]["id"] for c in cr
                       if (c.get("app") or {}).get("slug") == "github-actions" and c["check_suite"]["id"] not in suite})
    if unmapped:
        print("UNKNOWN: Actions suite(s) %s not in the runs read yet; re-read" % ",".join(map(str, unmapped)))
        sys.exit(7)
    for c in cr:  # app-class suites (no Actions run)
        sid = c["check_suite"]["id"]
        if sid not in suite:
            slug = (c.get("app") or {}).get("slug") or "?"
            suite[sid] = {"cls": "APP", "wf": "app:" + slug, "src": "app:" + slug, "order": sid}
    # newest selectable suite per workflow / app
    chosen = {}
    for sid, s in suite.items():
        if s["cls"] in ("PR", "APP") and (s["wf"] not in chosen or s["order"] > suite[chosen[s["wf"]]]["order"]):
            chosen[s["wf"]] = sid
    chosen_ids = set(chosen.values())
    names_by_wf = {}
    for c in cr:
        s = suite[c["check_suite"]["id"]]
        if s["cls"] in ("PR", "APP"):
            names_by_wf.setdefault(s["wf"], set()).add(c["name"])
    sel = {}  # name -> check run
    for c in cr:
        sid = c["check_suite"]["id"]
        if sid in chosen_ids and (c["name"] not in sel or c["id"] > sel[c["name"]]["id"]):
            sel[c["name"]] = c
    rows, missing = [], []
    for wf, names in names_by_wf.items():
        for n in names:
            if n not in sel:
                missing.append((n, chosen[wf], suite[chosen[wf]]["src"]))
    # guard: one suite per name, one suite per workflow
    per_wf = {}
    for n, c in sel.items():
        s = suite[c["check_suite"]["id"]]
        per_wf.setdefault(s["wf"], set()).add(c["check_suite"]["id"])
        if s["cls"] not in ("PR", "APP"):
            print("REFUSED MIXED-SUITES: %s selected from %s suite %s" % (n, s["src"], c["check_suite"]["id"])); sys.exit(6)
    bad = {wf: ids for wf, ids in per_wf.items() if len(ids) > 1}
    for n in sel:  # one name in two gated suites (two workflows with a job of the same name): refuse, never pick one
        ids = sorted({c["check_suite"]["id"] for c in cr if c["name"] == n and c["check_suite"]["id"] in chosen_ids})
        if len(ids) > 1:
            bad["name:" + n] = ids
    if bad and a["mode"] != "info":
        print("REFUSED MIXED-SUITES: %s" % bad); sys.exit(6)

    if a["mode"] == "info":
        for c in sorted(cr, key=lambda c: (c["name"], c["id"])):
            s = suite[c["check_suite"]["id"]]
            if c["check_suite"]["id"] not in chosen_ids or c["id"] != sel.get(c["name"], {}).get("id"):
                print("INFO not-gated\t%s\t%s\t%s\tsuite=%s\tsrc=%s\tid=%s"
                      % (c["status"], c.get("conclusion") or "-", c["name"], c["check_suite"]["id"], s["src"], c["id"]))
        return
    if a["mode"] == "mixed":
        for n in sorted(sel):
            c = sel[n]
            if (c.get("conclusion") or "-") not in GREEN:
                continue
            wf = suite[c["check_suite"]["id"]]["wf"]
            older_bad = ["%s(id=%s,suite=%s)" % (o.get("conclusion"), o["id"], o["check_suite"]["id"]) for o in cr
                         if o["name"] == n and o["id"] != c["id"] and o["id"] not in a["sup"]
                         and suite[o["check_suite"]["id"]]["cls"] in ("PR", "APP")
                         and suite[o["check_suite"]["id"]]["wf"] == wf
                         and o.get("status") == "completed" and (o.get("conclusion") or "-") not in GREEN]
            if older_bad:
                print("MIXED\t%s\tnewest=%s\tolder-not-green=%s" % (n, c.get("conclusion"), ",".join(older_bad)))
        return
    for n in sorted(sel):
        c = sel[n]
        st, co = c["status"], c.get("conclusion") or "-"
        sup = [x for x in a["sup"] if x >= c["id"] and any(o["id"] == x and o["name"] == n for o in cr)]
        if sup:
            st, co = "awaiting-rerun-of-%s" % sup[0], "-"
        rows.append("%s\t%s\t%s\tsuite=%s\tsrc=%s\tid=%s" % (st, co, n, c["check_suite"]["id"],
                                                             suite[c["check_suite"]["id"]]["src"], c["id"]))
    for n, sid, src in sorted(missing):
        rows.append("missing\t-\t%s\tsuite=%s\tsrc=%s\tid=-" % (n, sid, src))
    for x in sorted(a["sup"]):
        if not any(o["id"] == x and o["check_suite"]["id"] in chosen_ids for o in cr):
            print("REFUSED: --superseding %s is not a check-run of a gated suite on this head" % x); sys.exit(2)
    print("\n".join(sorted(rows, key=lambda r: r.split("\t")[2])))


main()
