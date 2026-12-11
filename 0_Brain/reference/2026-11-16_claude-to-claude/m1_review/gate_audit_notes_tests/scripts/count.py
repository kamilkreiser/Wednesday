# per STEP section of a T1 log: Running lines (test binaries), test result lines summed. Counting rule: a
# "Running <target> (<path>)" line opens a binary; its "test result:" line closes it; Doc-tests count as one.
import re,sys
sec=[];cur=[]
for l in open(sys.argv[1],encoding='utf-8',errors='replace'):
    cur.append(l)
    if l.startswith('STEP '): sec.append((l.strip(),cur)); cur=[]
for name,ls in sec:
    run=[l for l in ls if re.match(r'\s+Running (\S+) \(',l)]
    other=[l for l in ls if re.match(r'\s+Running ',l) and not re.match(r'\s+Running (\S+) \(',l)]
    res=[l for l in ls if l.startswith('test result:')]
    p=sum(int(re.search(r'(\d+) passed',l).group(1)) for l in res); f=sum(int(re.search(r'(\d+) failed',l).group(1)) for l in res); ig=sum(int(re.search(r'(\d+) ignored',l).group(1)) for l in res)
    doc=sum(1 for l in ls if 'Doc-tests' in l)
    oks=sum(1 for l in ls if re.match(r'test .* \.\.\. ok$',l.rstrip())); fails=sum(1 for l in ls if re.match(r'test .* \.\.\. FAILED$',l.rstrip()))
    print(f'{name:28s} binaries {len(run)} doc {doc} results {len(res)} passed {p} failed {f} ignored {ig} | ok-lines {oks} FAILED-lines {fails} | other Running lines {len(other)}')
