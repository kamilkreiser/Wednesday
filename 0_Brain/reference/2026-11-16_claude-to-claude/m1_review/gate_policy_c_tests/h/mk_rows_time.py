# QA-POLICY-C (T): timing rows. Mine from words first (T-1..T-3, two character orders), the two heaviest generated
# admitted rows recovered from my head outputs (their canonical window), the F-1 rows and their control (the second
# check's files), K1max rows (the second check's rows_time_r2), then the seat's own rows (copied, sha256 in STATUS).
import json, sys, unicodedata
B = "/private/tmp/qpc-81eead"; out = []
fold = [chr(c) for c in range(0x80, 0x30000) if not (0xD800 <= c < 0xE000) and len(unicodedata.normalize("NFKC", chr(c))) >= 3 and not chr(c).isspace()]
heavy = sorted(fold, key=lambda c: -len(unicodedata.normalize("NFKC", c)))
def fetch(p): return {"url": "https://example.com/", "prompt": p}
for nm, L in (("cp", fold), ("long", heavy)):
    s190 = "@".join(L[:190]); s90 = "@".join(L[:90]); s120 = "@".join(L[:120])
    out += [{"id": f"T1:{nm}:str190", "tool": "WebFetch", "text": s190},
            {"id": f"T2:{nm}:arrbr90", "tool": "WebFetch", "input": fetch([f"[{s90}]"])},
            {"id": f"T3:{nm}:arrbr120", "tool": "WebFetch", "input": fetch([f"[{s120}]"])}]
for fn, ids in ((f"{B}/out/s1_head.jsonl", {"c4:1136"}), (f"{B}/out/s2_head.jsonl", {"c4:831"})):
    F = open(fn); next(F)
    for l in F:
        if not any(f'"{i}"' in l for i in ids): continue
        r = json.loads(l)
        if r["id"] in ids:
            w = [x for x in r["windows"] if x[0] == "promptjson"][0][1]
            out.append({"id": f"GEN:{fn.split('/')[-1][:2]}:{r['id']}", "tool": "WebFetch", "input": fetch(json.loads(w))})
for fn in ("rows_w5ord.jsonl", "rows_w5b.jsonl", "rows_time_r2.jsonl"):
    for l in open(f"{B}/rows/qpb2/{fn}"):
        r = json.loads(l)
        if r["id"] in ("C:w5ord:arrs:obj", "C:w5ord:numarr", "C:w5b:arr_brdot236", "C:w5b:str_brdot236") or fn == "rows_time_r2.jsonl":
            out.append(r)
for l in open(f"{B}/rows/seat/rows_fold.jsonl"):
    r = json.loads(l)
    if r["id"] in ("F:str:190", "F:arrbr:90", "F:arrbr:120", "F:str:90"): r = dict(r, id="SEAT:" + r["id"]); out.append(r)
open(f"{B}/rows/mine/rows_time_qpc.jsonl", "w").write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in out))
for i, r in enumerate(out): print(i, r["id"])
