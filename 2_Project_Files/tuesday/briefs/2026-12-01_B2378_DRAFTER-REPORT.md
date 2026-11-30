READY: 5aa6382ad349df88b77a3e5c31b8fe0a0b6cbbc0075d050a53add519e8a3840a

# B2378 DRAFTER REPORT: tun2375.py v2 (the gate takes its beside names from the lane beside.txt)

Drafted 02:18 AEDT Tue 1 Dec 2026 by the in-session drafter (Opus) for Tuesday s353. No az, no azbridge, no network; no write outside d2378/ and this report.

## Files (folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2378/seat-tools/`, 3 files, no __pycache__)

- `tun2375.py` v2 sha256 `5aa6382ad349df88b77a3e5c31b8fe0a0b6cbbc0075d050a53add519e8a3840a` (1245 lines; v1 `3a64ac40d3654d063d09c772c89908d5f825a6c3c42ead936009f4a761276c5f`, 1153 lines)
- `open2363.py` sha256 `92ff96032b5bbe43954a35926e3b88e0bb7e304586f74075cfb995ad4079b82d` (copied unchanged; equal to d2375 and the pin)
- `dep2339.py` sha256 `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40` (copied unchanged; equal to d2375 and the pin)

## The change

- New `point_beside(lane)`: sets `o.BESIDE_ALLOWED` (the same module-constant pointing v1 does at line 112) to the pinned list PLUS the names in `<lane>/beside.txt` (read as the pinned gate reads it: stripped, blank lines dropped), never adding a `NEVER_BESIDE` name (X142 to X146, X149, X150). A banned name in beside.txt therefore stays "never allows beside" and SHUTS the gate whether or not its pane is live; a live banned pane also still SHUTS it through the pinned pane loop.
- New `gate_check(lane, **kw)` = `point_beside` then the pinned `o.gate_check`; the four v1 call sites (do_gate, do_run, do_tunnel, do_anon) call it. `do_login` calls `point_beside` before `o.do_login` (whose own gate_check reads the pointed constant).
- A live OXPd2 pane named in neither list still SHUTS (pinned code, unchanged). An empty beside.txt points exactly the pinned list (v1 behaviour). A missing beside.txt still SHUTS (pinned message).
- CHANGES line 5 added at the header; usage line notes the mutants. Nothing else changed (diff below: 86 lines added, 5 changed).

## Selftest and mutants (`python3 -I -B <d2378>/tun2375.py --selftest`, rc 0, 99.7 s)

    91 PASS lines, 0 FAIL lines (v1: 73 of 73; all 73 v1 cases still PASS; 18 new v2 cases)
    PASS v2: beside.txt naming X157 opens the gate with X157 live
    PASS v2: beside.txt naming X157 opens the gate with X157 not live
    PASS v2: beside.txt naming X157, X158 live (not named): SHUT
    PASS v2: Stamp S3's three names, all three live: OPEN
    PASS v2: the pinned module's list is the pinned list plus S3's three
    PASS v2: X157 live without its name in beside.txt: SHUT
    PASS v2: an empty beside.txt points the pinned list only (as v1)
    PASS v2: X149 named in beside.txt, no X149 pane: SHUT (the name is refused)
    PASS v2: X149 named in beside.txt, X149 live: SHUT
    PASS v2: banned Datasec/OXPd2-X142 named in beside.txt beside X157, both live: SHUT
    PASS v2: banned Datasec/OXPd2-X143 named in beside.txt beside X157, both live: SHUT
    PASS v2: banned Datasec/OXPd2-X144 named in beside.txt beside X157, both live: SHUT
    PASS v2: banned Datasec/OXPd2-X145 named in beside.txt beside X157, both live: SHUT
    PASS v2: banned Datasec/OXPd2-X146 named in beside.txt beside X157, both live: SHUT
    PASS v2: banned Datasec/OXPd2-X150 named in beside.txt beside X157, both live: SHUT
    PASS v2: banned Datasec/OXPd2-X149 named in beside.txt beside X157, both live: SHUT
    PASS v2: the tunnel's gate opens on a beside.txt name (X157 live)
    PASS v2: a missing beside.txt still SHUTS the gate
    SELFTEST-TMP: /var/folders/1x/t0xjkhzs2p706m7dr36bgk840000gn/T/b2375-tun-selftest-p9vnlrja (left in place; never deleted)
    SELFTEST: 91 of 91 PASS
    MUTANT beside-ignored: rc 1, SELFTEST: 85 of 91 PASS, 6 FAIL line(s) -> KILLED
    MUTANT ban-overridden: rc 1, SELFTEST: 82 of 91 PASS, 9 FAIL line(s) -> KILLED
    MUTANTS: 2 of 2 make the selftest FAIL

- `list`: `LIST: 17 entries (agent 17), 0 write entries, 9 refused entries, 0 write verbs in a read entry, 0 key verbs in any entry, 1 run-command script (vm-l14 sha256 963ea9107546...)` (same as v1).
- `azprocs`: `AZPROCS: 0 running az CLI processes of 1092 processes read`.
- Mutant beside-ignored: beside.txt names not added (= v1). Mutant ban-overridden: beside.txt names added even when banned and removed from NEVER_BESIDE. Each runs the whole selftest in a child process; each exits 1.

## For ANSWER-2

- Seat re-runs Step 1(b) on a copy of this folder: three sha256 as above, `--selftest` expects `SELFTEST: 91 of 91 PASS` and `MUTANTS: 2 of 2 make the selftest FAIL` (about 100 s; it leaves three SELFTEST-TMP folders, never deleted), `list` and `azprocs` as above.
- With beside.txt = Stamp S3 three names and panes X157, X158, X160 live, the gate is expected OPEN (tested with fake pane listings only; not run on the real lane).

## Diff v1 to v2 (`diff -u`, 176 lines)

```diff
--- /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2375/seat-tools/tun2375.py	2026-12-01 01:49:58
+++ /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2378/seat-tools/tun2375.py	2026-12-01 02:16:20
@@ -9,6 +9,12 @@
 #      empty AZURE_CONFIG_DIR and PATH=/usr/bin:/bin (no CLI sign-in reachable, L3); ONE TLS ClientHello through it;
 #      the reply's first bytes judged; azbridge stopped by SIGINT; its output masked IN MEMORY before any file.
 #   4. Judges `pre`, `l1`, `l14`, `state`, `result`; `envcheck`, `egress`, `anon`.
+# CHANGES v2 (B2378, drafter for Tuesday s353; from v1 sha256 3a64ac40...; open2363.py and dep2339.py unchanged, same pins):
+#   5. Before every call of the pinned gate, open2363's BESIDE_ALLOWED is pointed at the pinned list PLUS the names in the
+#      lane's beside.txt (Stamp S3's names), except any name on NEVER_BESIDE (X142 to X146, X149, X150): such a name stays
+#      refused, so the gate SHUTS on it even when beside.txt names it. A live OXPd2 pane named in neither still SHUTS the
+#      gate; an empty beside.txt gives v1's behaviour. Selftest adds the beside cases and two mutants (`--selftest`
+#      runs each mutant's whole selftest in a child process; each must FAIL).
 """tun2375.py (kit B2375, seat X159) -- OXPd mock client: prove L1 (the lab, at its one listed address, signs in to the
 Relay namespace oxpd2-mock-relay as the lab principal and reaches the server through the hybrid connection
 lab-to-server) with the smallest real round trip, and probe L14 (the namespace refuses an address that is not the lab's).
@@ -31,7 +37,7 @@
 stays DERIVED) -- never a PASS by assumption.
 
 Usage (absolute paths; the project path holds '!', so single-quote it):
-  tun2375.py --selftest | list | azprocs
+  tun2375.py --selftest | list | azprocs   (v2: --selftest also runs the two mutants)
   tun2375.py ids|gate|login|envcheck|egress|result <lane>
   tun2375.py run agent <lane> <label> <entry>
   tun2375.py tunnel <lane> <label> pos|nocred|scope
@@ -111,6 +117,33 @@
 # open2363's gate, save, login and address reader are used as they are; only their module constants are pointed here.
 o.LANE, o.OWN_PANE, o.BESIDE_ALLOWED, o.NEVER_BESIDE = LANE, OWN_PANE, BESIDE_ALLOWED, NEVER_BESIDE
 
+MUTANT = None  # selftest only: "beside-ignored" or "ban-overridden" (set by --selftest-mutant in a child process)
+
+
+def beside_names(lane):
+    """the lane's beside.txt names, read as the pinned gate reads them (stripped, blank lines dropped); () when absent"""
+    try:
+        return tuple(l.strip() for l in open(os.path.join(lane, "beside.txt"), encoding="utf-8") if l.strip())
+    except OSError:
+        return ()  # the pinned gate itself then shuts: beside.txt is missing
+
+
+def point_beside(lane):
+    """v2: point open2363's BESIDE_ALLOWED at the pinned list plus beside.txt's names; a NEVER_BESIDE name is never added"""
+    names = beside_names(lane)
+    if MUTANT == "beside-ignored":
+        names = ()
+    add = tuple(n for n in names if n not in BESIDE_ALLOWED and (MUTANT == "ban-overridden" or n not in NEVER_BESIDE))
+    o.BESIDE_ALLOWED = BESIDE_ALLOWED + tuple(dict.fromkeys(add))
+    if MUTANT == "ban-overridden":
+        o.NEVER_BESIDE = tuple(n for n in NEVER_BESIDE if n not in names)
+    return o.BESIDE_ALLOWED
+
+
+def gate_check(lane, **kw):
+    point_beside(lane)
+    return o.gate_check(lane, **kw)
+
 TOKENISH = re.compile(r"(?i)(sb-hc-token=[^&\s\"']+|SharedAccessSignature\s+[^\s\"']+|SharedAccessKey=[^;\s\"']+|"
                       r"client_assertion=[^&\s\"']+|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
 
@@ -209,7 +242,7 @@
 
 def do_gate(lane, real=True, gate_kw=None):
     lane = check_lane(lane, real)
-    ok, why = o.gate_check(lane, **(gate_kw or GK))
+    ok, why = gate_check(lane, **(gate_kw or GK))
     if not ok:
         die(7, "GATE: SHUT " + why)
     dep.atomic_write(os.path.join(lane, "gate.json"), json.dumps({"open": why}) + "\n")
@@ -224,6 +257,7 @@
 
 def do_login(lane, real=True, az=dep.AZ, cfgs=dep.CFG, spfile=dep.SPFILE, gate_kw=None):
     lane = check_lane(lane, real)
+    point_beside(lane)  # v2: open2363.do_login calls its own gate_check, which reads the pointed constant
     return o.do_login(lane, real=False, az=az, cfgs=cfgs, spfile=spfile, gate_kw=gate_kw or GK)
 
 
@@ -262,7 +296,7 @@
     app, _, pw = dep.read_sp(spfile)
     cfg = cfgs["agent"]
     if e["kind"] != "after":
-        ok, why = o.gate_check(lane, **(gate_kw or GK))
+        ok, why = gate_check(lane, **(gate_kw or GK))
         if not ok:
             die(7, "GATE: SHUT " + why)
         print("GATE: OPEN (%s)" % why)
@@ -495,7 +529,7 @@
     why, rows = env_facts(azb=azb, azb_sha=azb_sha, keyfile=keyfile, **(env_kw or {}))
     if why:
         die(4, "REFUSED: " + "; ".join(why) + "; nothing started")
-    ok, gwhy = o.gate_check(lane, **(gate_kw or GK))
+    ok, gwhy = gate_check(lane, **(gate_kw or GK))
     if not ok:
         die(7, "GATE: SHUT " + gwhy)
     print("GATE: OPEN (%s)" % gwhy)
@@ -633,7 +667,7 @@
     if not eg or not eg.get("same"):
         die(3, "REFUSED: `egress` has not shown this Mac at the lab address; nothing sent")
     ip = o.load_ip(**(ip_kw or {}))
-    ok, gwhy = o.gate_check(lane, **(gate_kw or GK))
+    ok, gwhy = gate_check(lane, **(gate_kw or GK))
     if not ok:
         die(7, "GATE: SHUT " + gwhy)
     c = conn or http.client.HTTPSConnection(HOST, 443, timeout=30, context=ssl.create_default_context())
@@ -857,6 +891,39 @@
     open(ended[1][0], "w").write("x\nWORKING: step 2\n")
     case("control: gate SHUT while a listed seat works", code(do_gate, lane, real=False, gate_kw=GKs) == 7)
     open(ended[1][0], "w").write("x\nREADY B1: x\n")
+    # v2 (B2378): beside.txt's names are allowed beside, the ban list is not
+    bes = os.path.join(lane, "beside.txt")
+    X157 = panes_ok + "%5 Datasec/OXPd2-X157\n"
+    open(bes, "w").write("Datasec/OXPd2-X157\n")
+    case("v2: beside.txt naming X157 opens the gate with X157 live", code(do_gate, lane, real=False, gate_kw=dict(GKs, panes_out=X157)) == 0)
+    case("v2: beside.txt naming X157 opens the gate with X157 not live", code(do_gate, lane, real=False, gate_kw=GKs) == 0)
+    case("v2: beside.txt naming X157, X158 live (not named): SHUT", code(do_gate, lane, real=False, gate_kw=dict(
+        GKs, panes_out=X157 + "%6 Datasec/OXPd2-X158\n")) == 7 and "Datasec/OXPd2-X158" in code.last)
+    open(bes, "w").write("Datasec/OXPd2-X157\nDatasec/OXPd2-X158\n\nDatasec/OXPd2-X160\n")
+    case("v2: Stamp S3's three names, all three live: OPEN", code(do_gate, lane, real=False, gate_kw=dict(
+        GKs, panes_out=X157 + "%6 Datasec/OXPd2-X158\n%7 Datasec/OXPd2-X160\n")) == 0)
+    case("v2: the pinned module's list is the pinned list plus S3's three", tuple(o.BESIDE_ALLOWED) == BESIDE_ALLOWED + (
+        "Datasec/OXPd2-X157", "Datasec/OXPd2-X158", "Datasec/OXPd2-X160") and tuple(o.NEVER_BESIDE) == NEVER_BESIDE)
+    open(bes, "w").write("")
+    case("v2: X157 live without its name in beside.txt: SHUT", code(do_gate, lane, real=False, gate_kw=dict(GKs, panes_out=X157)) == 7
+         and "Datasec/OXPd2-X157" in code.last)
+    case("v2: an empty beside.txt points the pinned list only (as v1)", code(do_gate, lane, real=False, gate_kw=GKs) == 0
+         and tuple(o.BESIDE_ALLOWED) == BESIDE_ALLOWED)
+    open(bes, "w").write("Datasec/OXPd2-X149\n")
+    case("v2: X149 named in beside.txt, no X149 pane: SHUT (the name is refused)", code(do_gate, lane, real=False, gate_kw=GKs) == 7
+         and "never allows beside: Datasec/OXPd2-X149" in code.last)
+    case("v2: X149 named in beside.txt, X149 live: SHUT", code(do_gate, lane, real=False, gate_kw=dict(
+        GKs, panes_out=panes_ok + "%3 Datasec/OXPd2-X149\n")) == 7)
+    for nb in NEVER_BESIDE:
+        open(bes, "w").write("Datasec/OXPd2-X157\n" + nb + "\n")
+        case("v2: banned %s named in beside.txt beside X157, both live: SHUT" % nb, code(do_gate, lane, real=False, gate_kw=dict(
+            GKs, panes_out=X157 + "%3 " + nb + "\n")) == 7)
+    open(bes, "w").write("Datasec/OXPd2-X157\n")
+    case("v2: the tunnel's gate opens on a beside.txt name (X157 live)", gate_check(lane, **dict(GKs, panes_out=X157))[0])
+    os.replace(bes, bes + ".v2moved")
+    case("v2: a missing beside.txt still SHUTS the gate", code(do_gate, lane, real=False, gate_kw=GKs) == 7 and "missing" in code.last)
+    os.replace(bes + ".v2moved", bes)
+    open(bes, "w").write("")
     for nm in ("nrs-put", "open", "rollback", "ns-keys", "kv-ca", "ra-create", "vm-restart", "deploy"):
         case("control: %s is refused (exit 3)" % nm, code(do_run, "agent", lane, "r-" + nm, nm, real=False) == 3)
     case("entry_ok: a changed run-command script is refused", not entry_ok("vm-l14", dict(ENTRIES["agent"]["vm-l14"], args=VM_ARGS[:-3] + ["x"] + VM_ARGS[-2:]))[0])
@@ -1123,8 +1190,33 @@
     return 0 if all(res) else 1
 
 
+MUTANTS = ("beside-ignored", "ban-overridden")
+
+
+def run_mutants():
+    """v2: each mutant runs the whole selftest in a child process (python3 -I -B); each must exit 1 (a FAIL)"""
+    killed = []
+    for m in MUTANTS:
+        p = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "--selftest-mutant", m],
+                           capture_output=True, text=True)
+        last = [l for l in p.stdout.splitlines() if l.startswith("SELFTEST:")]
+        fails = [l for l in p.stdout.splitlines() if l.startswith("FAIL ")]
+        ok = p.returncode == 1 and bool(fails)
+        killed.append(ok)
+        print("MUTANT %s: rc %d, %s, %d FAIL line(s) -> %s" % (m, p.returncode, last[-1] if last else "no SELFTEST line",
+                                                             len(fails), "KILLED" if ok else "SURVIVED"))
+    print("MUTANTS: %d of %d make the selftest FAIL" % (sum(killed), len(killed)))
+    return all(killed)
+
+
 def main(a):
+    global MUTANT
     if a == ["--selftest"]:
+        rc = selftest()
+        killed = run_mutants()
+        return 0 if (rc == 0 and killed) else 1
+    if len(a) == 2 and a[0] == "--selftest-mutant" and a[1] in MUTANTS:
+        MUTANT = a[1]
         return selftest()
     if a == ["list"]:
         return do_list()
```
