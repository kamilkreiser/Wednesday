# usage: resolve.py <conflicted file> <D file> <other side file> <your side file> <out>  (diff3 markers)
import sys
cf,df,of,yf,out=sys.argv[1:6]
L=open(cf,encoding='utf-8').read().split('\n')
res=[];i=0;n_h=0
while i<len(L):
    if L[i].startswith('<<<<<<< '):
        j=i+1; mine=[]
        while not L[j].startswith('||||||| '): mine.append(L[j]); j+=1
        j+=1; base=[]
        while L[j]!='=======': base.append(L[j]); j+=1
        j+=1; oth=[]
        while not L[j].startswith('>>>>>>> '): oth.append(L[j]); j+=1
        if base: print('HUNK WITH NON-EMPTY BASE: no resolution'); sys.exit(2)
        res+=oth+mine; n_h+=1; i=j+1
    else: res.append(L[i]); i+=1
open(out,'w',encoding='utf-8').write('\n'.join(res)); print('hunks resolved',n_h)
