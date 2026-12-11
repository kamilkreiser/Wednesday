import sys, os, subprocess
Q = "/private/tmp/qwz2-82617ae"
A = "apps/desktop/src-tauri/src/setup/addon.rs"
W = "apps/desktop/src-tauri/src/setup/words.rs"
T = "apps/desktop/src-tauri/tests/wz_start.rs"
CALL = "    start_step(|| run(Why::AppStart, true));\n"
M = {
 "m5":  (A, CALL, CALL + '    panic!("MW-5: the start step panics");\n'),
 "x1":  (A, CALL, '    start_step(|| {\n        panic!("X-1");\n        run(Why::AppStart, true)\n    });\n'),
 "x2":  (A, CALL, '    panic!("X-2");\n' + CALL),
 "x3":  (A, CALL, "    remember(run(Why::AppStart, true));\n"),
 "x4":  (A, "    remember(catch_unwind(AssertUnwindSafe(step)).unwrap_or_else(|_| start_failed()))\n", "    remember(step())\n"),
 "x5":  (T, "    if body != START_CALL {\n", "    if !body.contains(START_CALL) {\n"),
 "x5b": (T, "    if body != START_CALL {\n", "    if !body.ends_with(START_CALL) {\n"),
 "x7":  (W, '    ("ADDON_START_FAILED", Side::Both, ADDON_START_FAILED),\n', '    ("ADDON_START_FAILED", Side::Mac, ADDON_START_FAILED),\n'),
 "x8a": (A, "pub fn start_failed() -> AddonView {\n", 'pub fn start_failed() -> AddonView {\n    panic!("X-8a");\n'),
 "x8b": (A, "pub fn remember(v: AddonView) -> AddonView {\n", 'pub fn remember(v: AddonView) -> AddonView {\n    panic!("X-8b");\n'),
}
def edit(name, rel, old, new, count_expected=1):
    src = open(os.path.join(Q, "h", rel)).read()
    c = src.count(old)
    print(f"{name}: anchor count in Q/h/{rel} = {c}")
    assert c == count_expected, name
    p = os.path.join(Q, name, rel)
    s = open(p).read()
    open(p, "w").write(s.replace(old, new))
for name in sys.argv[1:]:
    if name == "x6":
        old = "    let _kept = KEPT.lock().unwrap_or_else(|e| e.into_inner());\n"
        edit(name, T, old, "", 2)
    else:
        rel, old, new = M[name]
        edit(name, rel, old, new)
