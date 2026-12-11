#!/usr/bin/python3 -B -I
"""QA-ROSTER-NOTES comparer (the check's own; written from <lb> section 6 :163 and the check brief RULED 2,
never from the lane's comparer). Usage: qcmp.py BASE_OUT HEAD_OUT  -> table on stdout, exit 0 iff no failure.
Line form (harness header): kind|case|step|what|tags|result.
Rules:
 R0 the two files hold the same (kind,case,step,what,tags) keys in the same order (else FAIL, both directions).
 R1 roster / sign / admit lines: result equal byte for byte (else FAIL).
 R2 intake / propose / dintake lines: equal -> EQ. Different -> allowed ONLY as
    (i)   base 'Ok', head 'Err(CandidateRemoved)', and MY eligibility evidence holds (below);
    (i')  base refused by a check that runs AFTER the record test (starter: NoFreeSeat, LifetimeFull, VersionBound,
          ProposerHasPending, SessionPendingFull, QuotaUsed, Muted, DuplicateId, IdCarriedByRoster, IdsFull;
          deputy: NoFreeSeat, ProposerHasPending, SessionPendingFull, QuotaUsed, Muted, DuplicateId, IdCarried, IdsFull),
          head 'Err(CandidateRemoved)', same eligibility: COUNTED APART and NOT allowed by <lb> section 6's words
          ("base accepted") -> reported as FAIL-class (i') (a grading question for the coordinator);
    anything else -> FAIL.
    Must-refuse direction: an eligible line (my evidence) where the base reached past the record test (Ok or a later
    check) and the head is NOT Err(CandidateRemoved) -> FAIL.
    Eligibility evidence, from inputs only: the candidate's `what` names a removed device by key id
    (twin_sign(rk) / twin_noise(rk)); the case's roster lines show a 'remove rk' whose starter verdict is Ok at this
    step or earlier; and for the starter's intake the chain is 'full' (started at version 1). A 'late' starter chain
    (started AT the current version) is never eligible (empty record) -> must be EQ. For propose and dintake the
    chain start is not in the line: eligible-possible on the same two input facts, and the harness tag elig=1 must
    also hold (tag used only to NARROW, never to widen; a disagreement where the tag says 1 and my facts say no is
    reported). removed_id(rk) and twin_sign_member(..) and fresh: must be EQ.
 R3 evidence lines: action result (text before ' kept=') and adm equal, else FAIL. MY conflict history per case:
    lines whose `what` is 'fork hN seq S' and whose result is Err(Conflict) (equal at both) -> holder N, in order;
    'move to hN' with Ok result changes nothing in the history. Predicted base (per session, first 4):
    kept=min(n,4), unkept=n-kept; predicted head (per holder, first come, <=4 holders): kept=#distinct holders
    among the first ... (first-come distinct holders, capped 4), unkept=n-kept; head per-map: each kept holder 1.
    Base and head kept/unkept must EQUAL their predictions (else FAIL, either side). A line whose kept/unkept differ
    base vs head is class (ii) if the head keeps a pair about a holder the base does not keep (a second holder after
    the first holder's pairs), (ii-b) if the base keeps a second-or-later pair about one holder the head does not;
    a line may be both (counted in both).
 Any kind not named above -> must be EQ.
"""
import sys, re
from collections import Counter
STARTER_LATE={'NoFreeSeat','LifetimeFull','VersionBound','ProposerHasPending','SessionPendingFull','QuotaUsed','Muted','DuplicateId','IdCarriedByRoster','IdsFull'}
DEP_LATE={'NoFreeSeat','ProposerHasPending','SessionPendingFull','QuotaUsed','Muted','DuplicateId','IdCarried','IdsFull'}
def load(p):
    out=[]
    for l in open(p,encoding='utf-8').read().split('\n'):
        if not l: continue
        parts=l.split('|',5)
        if len(parts)!=6: out.append((('BAD',l),'')); continue
        out.append((tuple(parts[:5]),parts[5]))
    return out
def err(r):
    m=re.match(r'^Err\(([A-Za-z]+)',r); return m.group(1) if m else None
def main(bp,hp):
    B=load(bp); Hh=load(hp); c=Counter(); fails=[]
    if [k for k,_ in B]!=[k for k,_ in Hh]:
        fails.append(('R0','key lists differ',len(B),len(Hh)))
        print('FAIL R0: key lists differ',len(B),len(Hh)); 
        return report(c,fails)
    removed={}   # case -> {short key: step applied}
    hist={}      # case -> [holder,...]
    # CORRECTION 1 (R2, after the first real run, 2026-12-12): a member the starter invited DIRECTLY as
    # 'direct twin(sign of removed)' or 'direct removed itself' carries a removed entry's signing key, so
    # twin_sign_member(m) shares that key: eligible like twin_sign. Evidence from inputs only: the roster
    # action at step s and the member id first seen in step s's non-roster lines, absent from roster line s.
    carriers={}  # case -> {member short id: step}
    rl={}; seen={}
    for (k,b) in Hh:
        kind,case,step,what,tags=k
        if kind=='roster':
            rl[(case,step)]=(what,set(re.findall(r':([0-9a-f]{8})=',b)))
        elif kind in ('intake','propose','dintake'):
            for x in re.findall(r'(?:twin_sign_member\(|by )([0-9a-f]{8})',what): seen.setdefault((case,step),set()).add(x)
    for (case,step),(what,mem) in rl.items():
        if what in ('direct twin(sign of removed)','direct removed itself'):
            new=seen.get((case,step),set())-mem
            for x in new: carriers.setdefault(case,{})[x]=int(step)
    for (k,b),(_,h) in zip(B,Hh):
        kind,case,step,what,tags=k; step=int(step) if step.isdigit() else -1
        if kind=='roster':
            if b!=h: fails.append(('R1',k,b,h)); continue
            c['EQ roster']+=1
            m=re.match(r'^remove ([0-9a-f]{8})$',what)
            if m and re.search(r'(^| )starter:[0-9a-f]{8}=Ok;',b.split(' ',1)[1] if ' ' in b else ''):
                removed.setdefault(case,{})[m.group(1)]=step
            continue
        if kind in ('sign','admit'):
            if b!=h: fails.append(('R1',k,b,h))
            else: c['EQ '+kind]+=1
            continue
        if kind in ('intake','propose','dintake'):
            m=re.match(r'^(twin_sign|twin_noise)\(([0-9a-f]{8})\)',what)
            facts = bool(m) and m.group(2) in removed.get(case,{}) and removed[case][m.group(2)]<=step
            mc=re.match(r'^twin_sign_member\(([0-9a-f]{8})\)',what)
            if mc and mc.group(1) in carriers.get(case,{}) and carriers[case][mc.group(1)]<=step: facts=True
            tag1 = 'elig=1' in tags
            if kind=='intake':
                late = what.endswith(' late'); elig = facts and not late
            else:
                elig = facts and tag1
                if tag1 and not facts: c['NOTE tag elig=1 without my input facts ('+kind+')']+=1
            if kind=='intake' and what.endswith(' full') and tag1!=elig: c['NOTE tag/mine disagree on full intake']+=1
            later = STARTER_LATE if kind=='intake' else (DEP_LATE if kind=='dintake' else set())
            be,he=err(b),err(h)
            past = (b=='Ok') or (be in later)
            if b==h:
                if elig and past: fails.append(('R2 must-refuse',k,b,h))
                else: c['EQ '+kind]+=1
                continue
            if elig and b=='Ok' and he=='CandidateRemoved': c['(i) '+kind]+=1; continue
            if elig and be in later and he=='CandidateRemoved':
                c["(i') "+kind+' base '+be]+=1; fails.append(("R2 (i') base refused later, head CandidateRemoved",k,b,h)); continue
            fails.append(('R2',k,b,h)); continue
        if kind=='evidence':
            bm=re.match(r'^(.*) kept=(\d+) unkept=(\d+) adm=(\d+) per=(.*)$',b); hm=re.match(r'^(.*) kept=(\d+) unkept=(\d+) adm=(\d+) per=(.*)$',h)
            if not bm or not hm: fails.append(('R3 parse',k,b,h)); continue
            if bm.group(1)!=hm.group(1) or bm.group(4)!=hm.group(4): fails.append(('R3 result/adm',k,b,h)); continue
            mm=re.match(r'^fork h(\d+) seq \d+$',what)
            if mm and bm.group(1)=='Err(Conflict)': hist.setdefault(case,[]).append(int(mm.group(1)))
            H_=hist.get(case,[]); n=len(H_)
            bk=min(n,4); bu=n-bk
            distinct=[]
            for x in H_:
                if x not in distinct and len(distinct)<4: distinct.append(x)
            hk=len(distinct); hu=n-hk
            got_b=(int(bm.group(2)),int(bm.group(3))); got_h=(int(hm.group(2)),int(hm.group(3)))
            if got_b!=(bk,bu): fails.append(('R3 base off its rule',k,b,(bk,bu))); continue
            if got_h!=(hk,hu): fails.append(('R3 head off its rule',k,h,(hk,hu))); continue
            hper=hm.group(5)
            if any(v!='1' for v in re.findall(r':\s*(\d+)',hper)): fails.append(('R3 head per-holder >1',k,h)); continue
            # CORRECTION (instrument, control MK3 missed): the per maps name the holders my history predicts.
            def permap(t): return {int(a):int(b) for a,b in re.findall(r'(\d+):\s*(\d+)',t)}
            pb_={}; 
            for x in H_[:4]: pb_[x]=pb_.get(x,0)+1
            if permap(bm.group(5))!=pb_: fails.append(('R3 base per map off its rule',k,b,pb_)); continue
            if permap(hper)!={x:1 for x in distinct}: fails.append(('R3 head per map off its rule',k,h,distinct)); continue
            if got_b==got_h and bm.group(5)==hm.group(5): c['EQ evidence']+=1; continue
            basekept=set(H_[:4]); 
            ii = any(x not in basekept for x in distinct)
            iib = any(H_[:4].count(x)>1 for x in set(H_[:4]))
            if ii: c['(ii) evidence']+=1
            if iib: c['(ii-b) evidence']+=1
            if not ii and not iib: fails.append(('R3 unexplained',k,b,h))
            continue
        if b!=h: fails.append(('R-other',k,b,h))
        else: c['EQ '+kind]+=1
    return report(c,fails)
def report(c,fails):
    for k in sorted(c): print(f'{c[k]:8d}  {k}')
    fc=Counter(f[0] for f in fails)
    for k in sorted(fc): print(f'{fc[k]:8d}  FAIL {k}')
    for f in fails[:12]: print('   e.g.',f)
    print('FAILURES',len(fails))
    return 1 if fails else 0
if __name__=='__main__': sys.exit(main(sys.argv[1],sys.argv[2]))
