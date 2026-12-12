from math import comb
import sys
def p(a,n1,b,n2):
    k=a+b;N=n1+n2
    return sum(comb(n1,i)*comb(n2,k-i) for i in range(a,min(k,n1)+1) if k-i<=n2)/comb(N,k)
if __name__=='__main__':
    print('control 3/20 vs 1/20 %.4f'%p(3,20,1,20)); print('control 4/10 vs 0/10 %.4f'%p(4,10,0,10))
    if len(sys.argv)==5: print('p %.4f'%p(*map(int,sys.argv[1:])))
