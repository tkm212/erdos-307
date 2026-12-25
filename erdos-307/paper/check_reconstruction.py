"""Check components of Reconstruction.md on synthetic data, not solutions."""
from fractions import Fraction
from math import gcd
from random import Random

rng = Random(307)
primes = [p for p in range(2,501) if all(p%i for i in range(2,p))]
D = [0]*10001
for n in range(2,len(D)):
    p = next(p for p in primes if n%p==0) if n<=500 else next((p for p in primes if n%p==0),n)
    D[n] = n//p+p*D[n//p]
def residue(u,d,r):
    a = r*r*u*d-D[u]*D[d]
    return None if gcd(a,d)>1 else u*D[d]*pow(a,-1,d*d)%(d*d)
passed=failed_units=0
for _ in range(50000):
    u,r=rng.randrange(1,10001),rng.randrange(1,21)
    p,q,t=rng.sample(primes[:8],3)
    if gcd(u,p*q*t)>1: continue
    a,b,c=[residue(u,d,r) for d in (p*q,p*t,p*q*t)]
    assert (a is None or b is None)==(c is None)
    if c is None:
        failed_units+=1
        continue
    assert a==c%(p*q)**2 and b==c%(p*t)**2
    passed+=1
print('Overlapping compatible classes',passed,'unit failures',failed_units)
values={}
for n in range(1,10001):
    s=Fraction(D[n],n)
    rep=1
    for p in primes:
        if p*p>n: break
        if n%(p*p)==0:
            v=n
            while v%p==0:
                rep*=p
                v//=p
    assert rep%(n//s.denominator)==0
    if rep==1: assert s.denominator==n
    values.setdefault(s,[]).append(n)
ordered=sorted(values)
assert all(b-a>=Fraction(1,10000**2) for a,b in zip(ordered,ordered[1:]))
print('Distinct sums through 10000',len(values),'largest multiplicity',max(map(len,values.values())))
for k in range(1,101):
    for L in range(2,501):
        P=128*k**14*L**3+1
        assert (2*k**3*L+1)*4*k**8*L**2<P
        assert 4*k**6*L**2<=P
        assert 2*k**4*L<P
print('Finite-threshold checks passed for 49900 parameter pairs')
