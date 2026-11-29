# QA-POLICY-B-R2: apply ONE mutant or plant to a tree at the head 8051c84 (exact text, each old text found exactly once).
# usage: python3 -B plant_r2.py <tree> <id>     (prints the ids with no argument)
import sys, os
A = "crates/coagent-policy/src/action.rs"
S = "crates/coagent-policy/src/shell/mod.rs"
P = {
 # task D: two of the builder's by-hand reds, re-made from the first check's edit text (its plant.py), applied at 8051c84
 "M13": [(S, "            let snapshot: Vec<String> = scan.exact[e0..]\n                .iter()\n                .chain(scan.pieces[p0..].iter())\n                .cloned()\n                .collect();",
             "            let _ = p0;\n            let snapshot: Vec<String> = scan.exact[e0..].to_vec(); // MUTANT M13: @ pass on exact words only")],
 "M7": [(S, "        over: scan.pieces.len() > max_pieces || sink.work > max_work,", "        over: scan.pieces.len() >= max_pieces || sink.work >= max_work, // MUTANT M7")],
 "L3": [(A, "pub const MAX_FREE_WORK: u64 = 8_000;", "pub const MAX_FREE_WORK: u64 = u64::MAX; // PLANT L-3 (in the constant)")],
 # task D: the five built mutants (RULING 2)
 "MS0": [(S, "pub const SHORT_WORK: u64 = 6;", "pub const SHORT_WORK: u64 = 0; // MUTANT MS0")],
 "MS3": [(S, "pub const SHORT_CHARS: usize = 2;", "pub const SHORT_CHARS: usize = 3; // MUTANT MS3")],
 "MSL": [(S, "    p.chars().count() <= SHORT_CHARS && !p.contains(['.', '/', '\\\\'])", "    p.chars().count() <= SHORT_CHARS && !p.contains(['.', '\\\\']) // MUTANT MSL: `/` dropped")],
 "MB1": [(A, "        Some(_) => fetch_prompt.as_ref().map(|c| c.replace(['[', ']'], \" \")),", "        Some(_) => fetch_prompt.as_ref().map(|c| c.replace(['['], \" \")), // MUTANT MB1: `[` only")],
 "MB2": [(A, "        Some(_) => fetch_prompt.as_ref().map(|c| c.replace(['[', ']'], \" \")),", "        Some(_) => fetch_prompt.as_ref().map(|c| c.replace([']'], \" \")), // MUTANT MB2: `]` only")],
 # task C: the four planted loosenings
 "PLa": [(S, "fn add_piece(p: &str, scan: &mut ExecScan, seen: &mut Sink) {\n",
             "fn add_piece(p: &str, scan: &mut ExecScan, seen: &mut Sink) {\n    if seen.max_work.is_some() && is_short_word(p) {\n        return; // PLANT PL-a: short pieces of scan B not pushed\n    }\n")],
 "PLb": [(S, "pub const SHORT_WORK: u64 = 6;", "pub const SHORT_WORK: u64 = 0; // PLANT PL-b"),
         (A, "pub const MAX_FREE_PIECES: usize = 1024;", "pub const MAX_FREE_PIECES: usize = usize::MAX - 1; // PLANT PL-b")],
 "PLc": [(A, "    windows.extend(fetch_prompt_unbracketed.map(|p| (p, ESCAPES_BLANKED)));", "    let _ = fetch_prompt_unbracketed; // PLANT PL-c: commit 2's window dropped")],
 "PLd": [(A, "            a_pieces.push(piece.clone());\n            targets.push(Target::Path {\n                role: PathRole::InText,\n                path: lexical_only(&piece, cwd_path, env),\n            });",
             "            a_pieces.push(piece.clone()); // PLANT PL-d (the first check's L-1): scan A's InText targets not pushed")],
}
if len(sys.argv) < 3:
    print(" ".join(P)); sys.exit(0)
tree, pid = sys.argv[1], sys.argv[2]
for f, old, new in P[pid]:
    p = os.path.join(tree, f)
    s = open(p, encoding="utf-8").read()
    c = s.count(old)
    assert c == 1, f"{pid}: {f}: old text found {c} times"
    open(p, "w", encoding="utf-8").write(s.replace(old, new))
print(f"applied {pid} to {tree}")
