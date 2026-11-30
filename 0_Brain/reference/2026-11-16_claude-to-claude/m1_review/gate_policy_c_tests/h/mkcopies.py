# QA-POLICY-C: plant / mutant copies: `git archive 827cc93` + ONE edit each (exact-once replace), diff kept in W/diffs/.
import subprocess, sys, os, difflib
W = "/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/tmp/qpc/81eead"; B = "/private/tmp/qpc-81eead"
SH, AC = "crates/coagent-policy/src/shell/mod.rs", "crates/coagent-policy/src/action.rs"
E = {
 "PL1": (SH, "        scan_window(window, *escapes_blanked, &mut scan, &mut sink);\n    }\n    FreeTextScan {",
              "        sink.max_work = None; // QPC PL-1: every new piece of the second reading uncounted (A1)\n        scan_window(window, *escapes_blanked, &mut scan, &mut sink);\n    }\n    FreeTextScan {"),
 "PL2": (AC, "    let unbracketed = fetch_prompt_unbracketed\n        .filter(|_| !cfg!(feature = \"red_free_text_b_off\"))\n        .map(|p| (p, ESCAPES_BLANKED));",
              "    let unbracketed: Option<(String, bool)> = fetch_prompt_unbracketed.and(None); // QPC PL-2: the second reading dropped (cd7b6fd's reading)"),
 "PL3": (AC, "    let oversize = oversize.or(b.over.then_some(FREE_TEXT_TOO_LARGE));",
              "    let oversize = oversize.or(b.over.then_some(FREE_TEXT_TOO_LARGE).filter(|_| false)); // QPC PL-3: the guard never denies"),
 "PL4": (AC, "            a_pieces.push(piece.clone());\n            targets.push(Target::Path {\n                role: PathRole::InText,\n                path: lexical_only(&piece, cwd_path, env),\n            });",
              "            a_pieces.push(piece.clone()); // QPC PL-4: scan A's InText targets not pushed"),
 "M1": (SH, "        last_window = scan.pieces.len();\n", "        // QPC M-1: last_window never updated\n"),
 "M2": (SH, "if seen.max_work.is_some() && !seen.respelled.contains(p) {", "if seen.max_work.is_some() && !seen.respelled.iter().any(|r| r.contains(p)) { // QPC M-2"),
 "M3": (SH, "                .map(|p| p.replace(['[', ']'], \"\"))", "                .map(|p| p.clone()) // QPC M-3"),
 "M4": (SH, "                .map(|p| p.replace(['[', ']'], \"\"))", "                .map(|p| p.replace('[', \"\")) // QPC M-4"),
 "M5": (SH, "                .map(|p| p.replace(['[', ']'], \"\"))", "                .map(|p| p.replace(']', \"\")) // QPC M-5"),
 "M6": (SH, "            sink.respelled = scan.pieces[last_window..]\n                .iter()", "            sink.respelled = already // QPC M-6\n                .iter()\n                .chain(scan.pieces[last_window..].iter())"),
 "M7": (SH, "    if let (true, Some((window, escapes_blanked))) = (collecting, unbracketed) {", "    if let Some((window, escapes_blanked)) = unbracketed { let _ = collecting; // QPC M-7"),
 "M8": (AC, "    let unbracketed = fetch_prompt_unbracketed\n        .filter(|_| !cfg!(feature = \"red_free_text_b_off\"))\n        .map(|p| (p, ESCAPES_BLANKED));",
             "    let unbracketed = fetch_prompt_unbracketed // QPC M-8: the red_free_text_b_off filter dropped\n        .map(|p| (p, ESCAPES_BLANKED));"),
 "M9": (AC, "    windows.extend(fetch_prompt.map(|p| (p, ESCAPES_BLANKED)));\n", "    windows.extend(fetch_prompt.map(|p| (p, ESCAPES_BLANKED)));\n    windows.extend(fetch_prompt_unbracketed.clone().map(|p| (p, ESCAPES_BLANKED))); // QPC M-9: main's wiring back\n"),
}
for id in sys.argv[1:]:
    f, old, new = E[id]
    d = f"{B}/trees/{id}"
    assert not os.path.exists(d), d
    os.makedirs(d)
    subprocess.run(f"git -C {B}/gho archive 827cc93 | tar -x -C {d}", shell=True, check=True)
    src = open(f"{d}/{f}").read(); assert src.count(old) == 1, (id, src.count(old))
    if id == "M9":
        # main's wiring: the second reading appended AND not passed apart
        new2 = src.replace(old, new)
        o2 = "    let b = shell::scan_free_text_unbracketed(\n        &windows,\n        unbracketed.as_ref(),"
        assert new2.count(o2) == 1; out = new2.replace(o2, "    let _ = unbracketed;\n    let b = shell::scan_free_text_unbracketed(\n        &windows,\n        None,")
    else:
        out = src.replace(old, new)
    open(f"{d}/{f}", "w").write(out)
    diff = "".join(difflib.unified_diff(src.splitlines(True), out.splitlines(True), f"a/{f}", f"b/{f}"))
    os.makedirs(f"{W}/diffs", exist_ok=True); open(f"{W}/diffs/{id}.diff", "w").write(diff)
    print(id, "edited", f, "diff lines", len(diff.splitlines()))
