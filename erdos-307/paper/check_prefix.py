"""Finite checks of the lemmas in Prefix.md, independent of any #307 solution."""
from math import gcd
from bisect import bisect_left

D = [0]*10001
sf = [True]*len(D)
for p in range(2,len(D)):
    if D[p]: continue
    for n in range(p,len(D),p): D[n] += n//p
    for n in range(p*p,len(D),p*p): sf[n] = False
bases = [n for n in range(1,len(D)) if sf[n]]
tests = 0
for y in bases[1:]:
    K = (y-1).bit_length()
    divs = [d for d in range(1,y+1) if y%d == 0]
    for B in range(1,21):
        A = B*D[y]//y + 1
        gap = A*y-B*D[y]
        for L in range(2,y//(2*gap)+1):
            assert divs[bisect_left(divs,L)] <= 2*K*B*L
            tests += 1
print('Approximation checks',tests)
pairs = completions = 0
for a in bases:
    if a>1000: break
    for b in bases:
        if b>1000: break
        if gcd(a,b)>1: continue
        A,B = D[a],D[b]
        delta = a*b-A*B
        if delta<=0: continue
        f,g = b*b+a*B,a*a+b*A
        direct = f%delta == g%delta == 0
        sieve = gcd(a,B)==gcd(b,A)==1 and f%delta==0
        assert direct == sieve
        pairs += 1
        if direct:
            p,q = f//delta,g//delta
            assert A*p+a==b*q and B*q+b==a*p
            completions += 1
print('Base pairs with positive determinant',pairs)
print('Positive integer completions including units',completions)
for k in range(2,101):
    assert max((k-j+1)*2**(j-1)+k-j-1 for j in range(1,k))==2**(k-1)
print('Exponent checks passed for k=2 through 100')
