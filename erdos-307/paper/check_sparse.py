"""Finite checks for Sparse.md, independent of whether a full solution exists."""
from math import gcd, prod
from itertools import combinations
def D(n):
    a, b, p = 0, n, 2
    while p*p<=b:
        while b%p==0:
            b//=p
            a+=n//p
        p+=1
    if b>1: a+=n//b
    return a

# Compare the single class against the two local equations. Here v denotes
# y/d in the derivation. We need not know an actual opposite side y.
classes = pairs = 0
for d in range(2,29):
    g=D(d)
    if gcd(g,d)>1: continue
    for u in range(2,43):
        if gcd(u,d)>1: continue
        f=D(u)
        for r in (1,2,3):
            if gcd(r,d)>1: continue
            c=r*r*u*d-f*g
            found=[]
            for p in range(1,2*d*d+1):
                # u+p*f = r*d*v locally. Reduce v modulo d.
                if (u+p*f)%d: continue
                v=((u+p*f)//d)*pow(r,-1,d)%d
                if (g*v-r*p*u)%d: continue
                found.append(p)
            if gcd(c,d)!=1:
                assert not found
            else:
                first=(u*g*pow(c,-1,d*d))%(d*d)
                assert found==[first,first+d*d]
                pairs+=1
            classes+=1
print('Local cases:',classes,'with exactly one class:',pairs)
assert pairs>0

# Check gap inequalities for arbitrary truncated pairs using the real
# product D(x)D(y)/(xy) instead of r². No lower bound is assumed here.
P=[2,3,5,7,11,13,17,19]
parts=[(prod(t), D(prod(t))) for k in range(5) for t in combinations(P,k)]
tested=0
for x,dx in parts:
    for y,dy in parts:
        if not dx*dy or gcd(x,y)>1: continue
        for T in P:
            m=prod(p for p in P if p<T and x%p==0)
            n=prod(p for p in P if p<T and y%p==0)
            if m*n==x*y: continue
            K=4
            gap=dx*dy*m*n-D(m)*D(n)*x*y
            assert 0<gap and T*gap<=2*K*K*m*n*x*y
            tested+=1
print('Upper gap checks:',tested)
