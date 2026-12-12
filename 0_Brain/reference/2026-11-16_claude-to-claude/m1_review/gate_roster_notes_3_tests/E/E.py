import os,re,time,glob,collections
B='/private/tmp/rn3-bfbcfe/logs'
def t(x): return time.strftime('%H:%M:%S',time.localtime(x))
for f in sorted(os.listdir(B),key=lambda f: os.stat(B+'/'+f).st_birthtime):
  p=B+'/'+f; s=os.stat(p); b=open(p,errors='replace').read(); L=b.split('\n')
  dates=[l for l in L if re.match(r'^2026-12-12 \d\d:\d\d:\d\d',l)]
  sha=[l[:8] for l in L if re.match(r'^[0-9a-f]{40}$',l)]
  por='-'
  if 'porcelain-end' in L:
    i=L.index('porcelain-end'); j=max([k for k in range(i) if re.match(r'^[0-9a-f]{40}$',L[k])] or [-1]); por=repr(L[j+1:i])
  comp=[l for l in L if re.match(r'^\s+Compiling ',l)]; chk=[l for l in L if re.match(r'^\s+Checking ',l)]
  trees=sorted({re.sub(r'.*\((.*)/crates/.*',r'\1',l)[-40:] for l in comp+chk if 'coagent-' in l and '(' in l})
  run=[m for m in re.findall(r'Running [^\n]*\((/[^)]*)\)',b)]
  tg=collections.Counter(re.sub(r'/debug/.*','',r) for r in run)
  born=[(t(os.stat(r).st_birthtime)) for r in run if os.path.exists(r)]
  res=re.findall(r'test result: (\w+)\. (\d+) passed; (\d+) failed; (\d+) ignored',b)
  print(f'{f} | {t(s.st_birthtime)} | {t(s.st_mtime)} | d {dates[0][11:19] if dates else None} {dates[-1][11:19] if dates else None} | sha {sha[:3]} | por {por} | C {len(comp)} K {len(chk)} {trees} | fin {re.findall(r"Finished .* in ([0-9.a-z ]+)",b)[:2]} | run {dict(tg)} born {min(born) if born else None}-{max(born) if born else None} missing {len(run)-len(born)} | res {len(res)} {sum(int(r[1]) for r in res)}/{sum(int(r[2]) for r in res)}/{sum(int(r[3]) for r in res)} | {re.findall(r"^exit=.*",b,re.M)}')
