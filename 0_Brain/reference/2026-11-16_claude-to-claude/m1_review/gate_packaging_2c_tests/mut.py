import sys
# usage: mut.py file mode(before|after|change) line text
f,mode,n,text=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
L=open(f).read().split('\n')
i=n-1
if mode=='before': L.insert(i,text)
elif mode=='after': L.insert(i+1,text)
elif mode=='change': L[i]=text
open(f,'w').write('\n'.join(L))
