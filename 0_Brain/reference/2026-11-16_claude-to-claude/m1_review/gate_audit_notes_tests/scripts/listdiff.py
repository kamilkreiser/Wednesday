import sys,collections
def L(p): return collections.Counter(l.split(': test')[0] for l in open(p) if l.rstrip().endswith(': test'))
def diff(b,h):
    return sorted((b-h).elements()), sorted((h-b).elements())
b=L(sys.argv[1]); h=L(sys.argv[2])
print('names B',sum(b.values()),'H',sum(h.values()))
rm,ad=diff(b,h); print('removed',rm); print('added',len(ad),ad)
c=b.copy(); c['qan_control_planted_name']+=1; rm2,_=diff(c,h); print('CONTROL (B list + one name) reported as removal:', 'qan_control_planted_name' in rm2)
