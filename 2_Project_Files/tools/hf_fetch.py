#!/usr/bin/env python3
"""hf_fetch.py - download Hugging Face model repos to a folder, pinned and hash-checked, with curl only.

Built 2026-11-30 by Wednesday for card general-256-mac-models-download-set-to-nas-1130 (Kam ruled a):
models for the 256 GB Mac, to the NAS. No huggingface_hub install: curl + python stdlib.

Usage:
  python3 -I hf_fetch.py PLAN.json            # do the downloads in the plan, in order
  python3 -I hf_fetch.py PLAN.json --dry-run  # list what would be fetched, sizes, totals; writes nothing

PLAN.json: {"dest": "/abs/folder", "items": [{"repo": "org/name", "sha": "<full commit sha>",
            "subdir": "official|abliterated-third-party", "include": ["regex", ...], "exclude": ["regex", ...]}]}
  - include: a file is fetched only if it matches ANY include regex (omit = all files)
  - exclude: a file is skipped if it matches ANY exclude regex (applied after include)

Per file: GET https://huggingface.co/<repo>/resolve/<sha>/<file> with curl (-L, resume -C -, --fail,
--max-time per attempt bounded, 3 attempts), into <dest>/<subdir>/<org>__<name>@<sha12>/<file>.part,
then verify: LFS files by sha256 against the API's lfs.sha256; others by size. Only a verified file is
renamed into place. A file already in place is re-verified by size (sha256 only on --rehash) and skipped.
A verify failure leaves the .part, logs FAIL, and moves on; the run's last line counts OK, SKIP, FAIL.
Never deletes anything. Writes a MANIFEST.tsv (file, bytes, sha256-or-size, status) per repo folder.
Exit: 0 all OK or SKIP; 1 any FAIL; 2 usage or API error.
"""
import hashlib, json, os, re, subprocess, sys, time, urllib.request

API = "https://huggingface.co/api/models/{repo}/revision/{sha}?blobs=true"
URL = "https://huggingface.co/{repo}/resolve/{sha}/{path}"
ATTEMPT_MAX_S = 6 * 3600   # one curl attempt may run at most 6 h (a 50 GB shard at ~3 MB/s); then retried with resume


def log(msg):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), msg, flush=True)


def api_files(repo, sha):
    with urllib.request.urlopen(API.format(repo=repo, sha=sha), timeout=60) as r:
        d = json.load(r)
    if d.get("sha") != sha:
        raise SystemExit(f"API sha {d.get('sha')} != pinned {sha} for {repo}")
    out = []
    for s in d.get("siblings", []):
        lfs = s.get("lfs") or {}
        out.append((s["rfilename"], s.get("size") or lfs.get("size") or 0, lfs.get("sha256")))
    return out


def select(files, inc, exc):
    sel = []
    for f in files:
        name = f[0]
        if inc and not any(re.search(p, name) for p in inc):
            continue
        if exc and any(re.search(p, name) for p in exc):
            continue
        sel.append(f)
    return sel


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(16 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify(path, size, sha):
    if os.path.getsize(path) != size:
        return False, f"size {os.path.getsize(path)} != {size}"
    if sha:
        got = sha256_of(path)
        return (got == sha), (f"sha256 ok" if got == sha else f"sha256 {got[:16]} != {sha[:16]}")
    return True, "size ok (no lfs sha)"


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    plan = json.load(open(sys.argv[1]))
    dry = "--dry-run" in sys.argv
    rehash = "--rehash" in sys.argv
    dest = plan["dest"]
    if not os.path.isabs(dest):
        raise SystemExit("dest must be absolute")
    n_ok = n_skip = n_fail = 0
    grand = 0
    for it in plan["items"]:
        repo, sha = it["repo"], it["sha"]
        files = select(api_files(repo, sha), it.get("include"), it.get("exclude"))
        tot = sum(f[1] for f in files)
        grand += tot
        folder = os.path.join(dest, it["subdir"], f"{repo.replace('/', '__')}@{sha[:12]}")
        log(f"REPO {repo}@{sha[:12]} files={len(files)} bytes={tot} ({tot/1e9:.1f} GB) -> {folder}")
        if dry:
            for f in files:
                print(f"   {f[1]/1e9:8.2f} GB  {'lfs' if f[2] else 'raw'}  {f[0]}")
            continue
        os.makedirs(folder, exist_ok=True)
        man = []
        for name, size, lsha in files:
            target = os.path.join(folder, name)
            os.makedirs(os.path.dirname(target), exist_ok=True)
            if os.path.exists(target):
                ok, why = (verify(target, size, lsha) if rehash else
                           ((os.path.getsize(target) == size), "size ok (present)"))
                if ok:
                    n_skip += 1; man.append((name, size, lsha or "size", "SKIP")); log(f"SKIP {name} ({why})"); continue
                log(f"PRESENT-BUT-BAD {name} ({why}); fetching to .part beside it, the bad file is left in place")
            part = target + ".part"
            url = URL.format(repo=repo, sha=sha, path=urllib.request.quote(name))
            ok = False
            for attempt in range(1, 4):
                rc = subprocess.run(["curl", "-sS", "-L", "--fail", "-C", "-", "--max-time", str(ATTEMPT_MAX_S),
                                     "--retry", "2", "-o", part, url]).returncode
                if rc == 0:
                    ok = True; break
                log(f"curl rc {rc} on {name}, attempt {attempt} of 3")
                time.sleep(30)
            if not ok:
                n_fail += 1; man.append((name, size, lsha or "size", "FAIL-DOWNLOAD")); log(f"FAIL {name} (download)"); continue
            good, why = verify(part, size, lsha)
            if good and not os.path.exists(target):
                os.rename(part, target); n_ok += 1; man.append((name, size, lsha or "size", "OK")); log(f"OK {name} ({why})")
            elif good:
                n_fail += 1; man.append((name, size, lsha or "size", "FAIL-BAD-FILE-IN-PLACE"))
                log(f"FAIL {name}: a verified copy is at {part}, but a bad file is in place; never overwritten, a person moves it")
            else:
                n_fail += 1; man.append((name, size, lsha or "size", "FAIL-VERIFY")); log(f"FAIL {name} ({why}); .part kept")
        with open(os.path.join(folder, "MANIFEST.tsv"), "a") as mf:
            for row in man:
                mf.write("\t".join(str(x) for x in row) + "\n")
    log(f"PLAN TOTAL {grand} bytes ({grand/1e9:.1f} GB)" + (" (dry run, nothing written)" if dry else ""))
    if not dry:
        log(f"DONE ok={n_ok} skip={n_skip} fail={n_fail}")
    sys.exit(1 if n_fail else 0)


if __name__ == "__main__":
    main()
