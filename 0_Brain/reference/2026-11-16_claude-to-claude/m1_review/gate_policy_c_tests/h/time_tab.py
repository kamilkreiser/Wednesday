# QA-POLICY-C (T): the time table. Absolute ms (X side, Y side, the smaller of two processes' smallest-of-five) and
# differences, per row and list; A/A spread on the same rows (five head-vs-head runs); spin control.
import sys, json, collections
B = "/private/tmp/qpc-81eead"
ids = [json.loads(l)["id"] for l in open(f"{B}/rows/mine/rows_time_qpc.jsonl")]
def rd(lab):
    d = {}
    for l in open(f"{B}/time/{lab}.tsv"):
        if l.startswith("#"): continue
        i, lst, x, y, df, cx, cy = l.rstrip("\n").split("\t")
        d[(int(i), lst)] = (int(x) / 1000, int(y) / 1000, cx, cy)
    return d
b5m, mh, b5h = rd("b5_main"), rd("main_head"), rd("b5_head")
aa = [rd(f"aa_head_{k}") for k in range(1, 6)]; sp = rd("spin_head")
print("| row | list | 5cab5e4 ms | main ms | head ms | head−main | head−5cab5e4 | main−5cab5e4 | A/A head−head (5 runs, min…max) | head abs over 10 A/A measures (min…max) | answers b5 / main / head |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for (i, lst) in sorted(b5h):
    x5, xm, c5, cm = b5m[(i, lst)]; _, xh, _, ch = mh[(i, lst)]; hb5 = b5h[(i, lst)][1]
    d = [a[(i, lst)][1] - a[(i, lst)][0] for a in aa]; ab = [v for a in aa for v in a[(i, lst)][:2]]
    print(f"| {ids[i]} | {lst} | {x5:.2f} | {xm:.1f} | {xh:.1f} | {xh - xm:+.1f} | {hb5 - b5h[(i, lst)][0]:+.1f} | {xm - x5:+.1f} | {min(d):+.1f} … {max(d):+.1f} | {min(ab):.1f} … {max(ab):.1f} | {c5} / {cm} / {ch} |")
s = [sp[k][1] - sp[k][0] for k in sp]
print(f"spin control (5 ms added to side Y, head vs head): every cell {min(s):+.1f} … {max(s):+.1f} ms over {len(s)} cells")
