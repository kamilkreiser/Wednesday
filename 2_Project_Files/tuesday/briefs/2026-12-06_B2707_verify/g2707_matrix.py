import importlib.util, sys, re
S = '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/g2707/mx/'
spec = importlib.util.spec_from_file_location('b2432b_copy', S + 'b2432b_copy.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
for v in ['pre-1206', 'pre-1206b', 'live']:
    t = open(S + 'matrix.%s.md' % v, 'rb').read().decode('utf-8')
    probs, nr, nt, nd = m.check_matrix(t, None, None)
    dr = m.table_rows(t, m.DCOLS)
    st = [r[8] for r in dr]
    inpart = sum(1 for s in st if s.startswith('ruled in part'))
    ruled = sum(1 for s in st if s.startswith('ruled (') )
    opn = sum(1 for s in st if s == 'open')
    other = len(st) - inpart - ruled - opn
    line280 = t.split('\n')[279]
    print(v, 'problems', len(probs), [p[:40] for p in probs], 'rows', nr, 'trace', nt, 'DR', nd,
          '| recount ruled', ruled, 'in part', inpart, 'open', opn, 'other', other, '| line280 says', re.search(r'decision records: .*', line280).group(0))
    print('   in-part ids', [r[0] for r in dr if r[8].startswith('ruled in part')], '| DR-12', dr[11][8][:60], '| row97 disp', [r[10][:60] for r in m.table_rows(t, m.MCOLS) if r[0]=='97'])
# negative control: plant a bad status
t = open(S + 'matrix.live.md', 'rb').read().decode('utf-8').replace('| ruled (C-143 answer 8) |', '| ruled (C-143 answer 8) x |', 1)
print('NEG CONTROL planted DR-12 status:', m.check_matrix(t, None, None)[0])
