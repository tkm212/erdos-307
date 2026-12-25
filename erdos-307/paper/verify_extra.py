"""Separate exact checks of Sections 3 and 7 using trial factorization."""
from fractions import Fraction as Q
from math import prod,gcd
from itertools import permutations
from functools import lru_cache

@lru_cache(None)
def factors(n):
    f=[]
    d=2
    while d*d<=n:
        while n%d==0:
            n//=d
            f.append(d)
        d+=1
    if n>1:f.append(n)
    return tuple(f)
def D(n):return sum(n//p for p in factors(n))
def sf(n):return len(factors(n))==len(set(factors(n)))
def local(a,y):
    return all((D(y)-p*y)%(p*p)==0 for p in factors(a))
passed=nonunit=allcases=0
# Use the prime-by-prime definition, not the prediction test, as input.
for a,b,u,v in permutations([i for i in range(2,36) if sf(i)],4):
    if not sf(a*b*u*v):continue
    A,B,i,j=map(D,(a,b,u,v))
    delta=a*b-A*B
    if delta<=0:continue
    x,y=a*u,b*v
    E=x*y-D(x)*D(y)
    J,jr=divmod(delta*u-a*B*i,b*b)
    I,ir=divmod(delta*v-b*A*j,a*a)
    passed_local=local(a,y) and local(b,x)
    assert passed_local==(ir==jr==0)==(E%(a*b)**2==0)
    if passed_local:
        assert (I*J-i*j)*(a*b)**2==E*delta
        nonunit+=gcd(a*b,delta)>1
        passed+=1
    allcases+=1
print('Local equivalence',allcases,'passes',passed,'nonunit',nonunit)
# Maximal admissible rational threshold for each upper approximation.
# Checking each interval endpoint (and its successor) covers all smaller T.
checks=repeated=0
for x in range(2,5001):
    K=len(factors(x))
    divs={1}
    for p in factors(x):divs|={p*d for d in divs}
    divs=sorted(divs)
    for b in range(1,19):
        gap=x-D(x)*b%x
        T=min(Q(x,2*gap),Q(x))
        if T<=1:continue
        for lo,hi in zip(divs,divs[1:]):
            if lo>=T:break
            assert hi<=2*K*b*lo
        checks+=1
        repeated+=not sf(x)
print('Divisor interval checks',checks,'with repeated primes',repeated)
