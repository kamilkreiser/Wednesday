import csv,math,sys,os
P='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/'
SRC={'C1_oxpd1-platform-specs-sdk.md':P+'1_Project_Definition/Analysis/C1_oxpd1-platform-specs-sdk.md',
'B1_oxpd2-platform-guides.md':P+'1_Project_Definition/Analysis/B1_oxpd2-platform-guides.md',
'C2_oxpd1-field-experience-js-general.md':P+'1_Project_Definition/Analysis/C2_oxpd1-field-experience-js-general.md',
'REPORT.md':'/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-27_B2158_screen-designs/REPORT.md'}
def line(f,n): return open(SRC[f],encoding='utf-8',errors='replace').read().split('\n')[n-1]
def norm(s): return s.lower().replace(' ','').replace('×','x').replace('*','')
rows=list(csv.DictReader(open(P+'1_Project_Definition/Embedded_Design_System_v1_Real_Size/profiles.tsv'),delimiter='\t'))
def verify(rows,verbose=True):
    bad=[]
    for r in rows:
        w,h=int(r['px_w']),int(r['px_h'])
        if r['diagonal_in']!='UNMEASURED':
            d=float(r['diagonal_in']); ppi=math.hypot(w,h)/d; mm=25.4/ppi
            exp={'ppi':'%.4f'%ppi,'mm_per_px':'%.4f'%mm,'panel_mm_w':'%.1f'%(w*mm),'panel_mm_h':'%.1f'%(h*mm),'target44_mm':'%.2f'%(44*mm)}
            for k,v in exp.items():
                if r[k]!=v: bad.append((r['resolution'],k,r[k],v))
        for col in ('diagonal_source','models_source'):
            for ref in r[col].split():
                if ref=='UNMEASURED': continue
                f,n=ref.rsplit(':',1); L=line(f,int(n))
                ok=norm(r['resolution']) in norm(L)
                if verbose: print(r['resolution'],col,ref,'HOLDS' if ok else 'MISSING','|',L.strip()[:150])
                if not ok: bad.append((r['resolution'],col,ref))
    return bad
print('rows',len(rows),'redrawn yes',sum(r['redrawn']=='yes' for r in rows))
print('BAD',verify(rows))
import copy
r2=copy.deepcopy(rows); r2[0]['ppi']='%.4f'%(float(r2[0]['ppi'])+1); print('NEG ppi+1 BAD',verify(r2,False))
r3=copy.deepcopy(rows); r3[1]['diagonal_source']='C1_oxpd1-platform-specs-sdk.md:297'; print('NEG wrong source line BAD',verify(r3,False))
