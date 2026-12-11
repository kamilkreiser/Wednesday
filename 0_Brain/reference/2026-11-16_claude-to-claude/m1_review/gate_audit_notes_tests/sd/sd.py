# usage: sd.py BASEBIN HEADBIN SEED N OUTDIR [what...]   what: strict mine comp head controls
import sys, os, json, collections
sys.path.insert(0,'/private/tmp/qan-190b740/rd'); from sdlib import *
bb,hb,seed,n,od=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; what=sys.argv[6:] or ['strict','mine','comp','head']
os.makedirs(od,exist_ok=True); rc=0
def P(*a): print(*a,flush=True)
def steps(S,sid): return sorted(k for k in S[sid] if k>=0)
def fixed_point(bb,hb,mode):
    H=run(hb,f'{od}/head-{mode}.txt',seed,n,mode)
    passes=[]; removed={}; found_ans={}
    while True:
        k=len(passes)+1
        B=run(bb,f'{od}/{mode}-pass{k}.txt',seed,n,mode,skip=set(removed))
        passes.append(B); new=0
        for sid in B:
            for st in steps(B,sid):
                if (int(sid),st) in removed: continue
                if removable(B[sid],st): removed[(int(sid),st)]=k; found_ans[(int(sid),st)]=B[sid][st]['ans']; new+=1
        P(f'  pass {k}: new removals {new}')
        if new==0: break
    return H,passes,removed,found_ans
def judge(H,passes,removed,found_ans,label):
    last=passes[-1]; C=collections.Counter(); unatt=[]; rb=[]; rc_ans=[]; rc_state=[]; nf=set()
    for sid in H:
        nofail=all(H[sid][s]['fail']==0 for s in steps(H,sid))
        for st in steps(H,sid):
            h=H[sid][st]; b=last[sid][st]
            if any(x==EMPTY for x in b['state']['peers']): rb.append((sid,st))
            if (int(sid),st) in removed:
                if h['ans']!=found_ans[(int(sid),st)]: rc_ans.append((sid,st,found_ans[(int(sid),st)][:90],h['ans'][:90]))
                if h['state']['raw']!=b['state']['raw']: rc_state.append((sid,st,b['state']['raw'][:150],h['state']['raw'][:150]))
                C['removed']+=1; continue
            k=kept_rule(b,h); C[k]+=1
            if k in('UNATTRIBUTED','F1-SHAPE'):
                unatt.append((sid,st,h['op'],h['fail'],b['ans'][:100],h['ans'][:100],b['state']['raw'][:160],h['state']['raw'][:160]))
                if nofail: nf.add(sid)
    tot=sum(len(steps(H,s)) for s in H)
    P(f'{label}: schedules {len(H)} steps {tot} passes {len(passes)} removed {C["removed"]} ({100*C["removed"]/tot:.1f}%)')
    P(f'  kept steps: {dict((k,v) for k,v in C.items() if k!="removed")}')
    P(f'  Rule A (F1 shape at kept steps) {C["F1-SHAPE"]}; UNATTRIBUTED kept {C["UNATTRIBUTED"]}')
    P(f'  Rule B (steps of the last pass holding an EMPTY column) {len(rb)} {rb[:5]}')
    P(f'  Rule C: removed-step answer differs {len(rc_ans)}; removed-step state differs {len(rc_state)}')
    P(f'  point 6: no-failure schedules differing at kept steps {len(nf)} {sorted(nf)[:8]}')
    for u in unatt[:8]: P('   UNATT',json.dumps(u,ensure_ascii=True))
    for u in rc_ans[:4]: P('   RC-ANS',json.dumps(u,ensure_ascii=True))
    for u in rc_state[:4]: P('   RC-STATE',json.dumps(u,ensure_ascii=True))
    bad=C['UNATTRIBUTED']+C['F1-SHAPE']+len(rb)+len(rc_ans)+len(rc_state)+len(nf)
    P('  '+label+(' FAIL' if bad else ' PASS'))
    return bad
if 'strict' in what or 'controls' in what:
    P(f'== (2) ruled fixed-point strict procedure, seed {seed}, {n} schedules')
    H,passes,removed,fa=fixed_point(bb,hb,'strict')
    # refusal classes reached by removed steps
    rcl=collections.Counter((passes[0][str(s)][st]['op'].split()[0],re.sub(r'\W.*','',fa[(s,st)].replace('Err(','',2)) if fa[(s,st)].startswith('Err(') else fa[(s,st)][:12]) for (s,st) in removed)
    P('  removed by (step kind, refusal):',dict(rcl))
    if 'strict' in what: rc|=judge(H,passes,removed,fa,'STRICT')
    if 'controls' in what:
        import copy
        def withfail(S): return [sid for sid in S if any(S[sid][s]['fail'] for s in steps(S,sid))]
        fsch=withfail(H)
        # (B) a column set EMPTY in a copy of the last pass at a kept step equal at both
        Lc=copy.deepcopy(passes); T=None
        for sid in fsch:
            for st in steps(H,sid):
                if (int(sid),st) not in removed and kept_rule(passes[-1][sid][st],H[sid][st])=='EQUAL' and H[sid][st]['state']['peers'][1]=='None': T=(sid,st); break
            if T: break
        Lc[-1][T[0]][T[1]]['state']['peers'][1]=EMPTY
        P(f'  CONTROL Rule B plant at {T}:'); b=judge(H,Lc,removed,fa,'CTL-B'); P('   fired' if b else '   DID NOT FIRE')
        rm=[k for k in removed if str(k[0]) in fsch][0]
        Hc=copy.deepcopy(H); Hc[str(rm[0])][rm[1]]['state']['raw']+='+1'
        P(f'  CONTROL (ii) state +1 at removed step {rm}:'); b=judge(Hc,passes,removed,fa,'CTL-ii'); P('   fired' if b else '   DID NOT FIRE')
        Hc=copy.deepcopy(H); Hc[str(rm[0])][rm[1]]['ans']='Err(Duplicate)'
        P(f'  CONTROL (iii) answer at removed step {rm}:'); b=judge(Hc,passes,removed,fa,'CTL-iii-rm'); P('   fired' if b else '   DID NOT FIRE')
        Hc=copy.deepcopy(H); ks=(T[0],T[1]); Hc[ks[0]][ks[1]]['ans']='Err(Duplicate)'
        P(f'  CONTROL (iii) answer at kept step {ks}:'); b=judge(Hc,passes,removed,fa,'CTL-iii-kept'); P('   fired' if b else '   DID NOT FIRE')
        J=None
        for sid in fsch:
            for st in steps(H,sid):
                if (int(sid),st) not in removed and H[sid][st]['op'].startswith('join') and H[sid][st]['ans'].startswith('Err(Receive(Replay') and kept_rule(passes[-1][sid][st],H[sid][st])=='EQUAL': J=(sid,st); break
            if J: break
        if J:
            Hc=copy.deepcopy(H); Hc[J[0]][J[1]]['ans']='Ok(())'; Hc[J[0]][J[1]]['state']['raw']+='+joined'
            P(f'  CONTROL point 5 join plant at kept join {J}:'); b=judge(Hc,passes,removed,fa,'CTL-join'); P('   fired' if b else '   DID NOT FIRE')
        else: P('  CONTROL join plant: no kept join answered Replay at both in a schedule with a failure')
if 'mine' in what:
    P(f'== (1) my rule (BL-13), seed {seed}')
    H=run(hb,f'{od}/head-strict.txt',seed,n,'strict')
    skip=set(); pos={sid:0 for sid in H}; done={}; C=collections.Counter(); rounds=0
    while True:
        rounds+=1; B=run(bb,f'{od}/mine-round{rounds}.txt',seed,n,'strict',skip=skip); added=0
        for sid in H:
            if sid in done: continue
            for st in steps(H,sid):
                if st<pos[sid]: continue
                b=B[sid][st]; h=H[sid][st]
                if (int(sid),st) in skip: continue
                if b['ans']==h['ans'] and b['state']['raw']==h['state']['raw']: continue
                k=kept_rule(b,h)
                if k in('F2','F3'): C['ALLOWED-'+k]+=1; continue
                if k=='F1-SHAPE' and h['ans'].startswith('Err'):
                    C['ALLOWED-F1']+=1; skip.add((int(sid),st)); pos[sid]=st+1; added+=1; break
                C['UNATTRIBUTED']+=1; done[sid]=(st,h['op'],b['ans'][:90],h['ans'][:90],b['state']['raw'][:150],h['state']['raw'][:150]); break
            else:
                done[sid]='clean'
        if added==0: break
    P(f'  rounds {rounds}; classes {dict(C)}; steps removed from the base {len(skip)}')
    for sid,v in list((s,v) for s,v in done.items() if v!='clean')[:8]: P('   UNATT',sid,json.dumps(v,ensure_ascii=True))
    P('  MINE', 'FAIL' if C['UNATTRIBUTED'] else 'PASS'); rc|=bool(C['UNATTRIBUTED'])
if 'comp' in what:
    P(f'== (3) compounding set (first difference per schedule), seed {seed}')
    H=run(hb,f'{od}/head-comp.txt',seed,n,'comp'); B=run(bb,f'{od}/base-comp.txt',seed,n,'comp')
    C=collections.Counter(); later=collections.Counter(); ex=[]
    for sid in H:
        first=None
        for st in steps(H,sid):
            b=B[sid][st]; h=H[sid][st]
            if b['ans']==h['ans'] and b['state']['raw']==h['state']['raw']: continue
            if first is None:
                k=kept_rule(b,h); first=k; C['first '+('F1' if k=='F1-SHAPE' else k)]+=1
                if k=='UNATTRIBUTED' and len(ex)<5: ex.append((sid,st,h['op'],b['ans'][:90],h['ans'][:90]))
            else: later[(h['op'].split()[0],b['ans'][:28],h['ans'][:28])]+=1
    P(f'  schedules {len(H)}; with a difference {sum(C.values())}; first difference by class {dict(C)}')
    P(f'  later steps after an attributed divergence (not compared by rule): {sum(later.values())}; top: {later.most_common(8)}')
    for e in ex: P('   FIRST-UNATT',json.dumps(e,ensure_ascii=True))
    P('  COMP', 'FAIL' if C['first UNATTRIBUTED'] else 'PASS'); rc|=bool(C['first UNATTRIBUTED'])
if 'head' in what:
    P(f'== (4) head-only property, seed {seed}')
    H=run(hb,f'{od}/head-strict.txt',seed,n,'strict')
    cls=collections.Counter(); bad=[]; jobs=[]
    for sid in H:
        for st in steps(H,sid):
            h=H[sid][st]; p=H[sid][st-1]
            c=col_of(h['op'])
            if (h['op'].startswith('ev ') or h['op'].startswith('head ')) and c is not None and p['state']['peers'][c]=='None' and h['ans'].startswith('Err'):
                k=re.sub(r'[^A-Za-z].*','',h['ans'][4:].replace('Receive(','').replace('Roster(',''))
                cls[(h['op'].split()[0],k)]+=1
                if h['state']['peers'][c]!='None': bad.append((sid,st,h['op'],h['ans'][:90],h['state']['peers'][c]))
            if h['ans'].startswith('Err') and h['state']['raw']==p['state']['raw']: jobs.append((int(sid),st))
    P(f'  (a) first-input refusals by (step kind, class): {dict(cls)}')
    P(f'  (a) such steps leaving a chain: {len(bad)} {bad[:5]}')
    J=run(hb,f'{od}/head-jobs.txt',seed,n,'strict',jobs=jobs); diffs=[]
    for k,(sid,st) in enumerate(jobs):
        R=J[f'J{k}:{sid}']
        for s2 in steps(H,str(sid)):
            if s2<=st: continue
            if R[s2]['ans']!=H[str(sid)][s2]['ans'] or R[s2]['state']['raw']!=H[str(sid)][s2]['state']['raw']:
                diffs.append((sid,st,H[str(sid)][st]['op'],H[str(sid)][st]['ans'][:60],s2,H[str(sid)][s2]['op'],H[str(sid)][s2]['ans'][:60],R[s2]['ans'][:60])); break
    P(f'  (b) Err steps with no recorded change: {len(jobs)}; re-run without each: later differences {len(diffs)}')
    for d in diffs[:8]: P('   (b)',json.dumps(d,ensure_ascii=True))
    rc|=bool(bad)
    P('  HEAD-ONLY (a)', 'FAIL' if bad else 'PASS', '| (b)', 'FAIL' if diffs else 'PASS')
sys.exit(1 if rc else 0)
