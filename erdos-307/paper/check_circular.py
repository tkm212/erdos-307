"""Exact finite checks. No distribution assertions are tested here."""
from math import gcd
M=250
D=[0]*(M+1)
for p in range(2,M+1):
    if not D[p]:
        for n in range(p,M+1,p): D[n]+=n//p
s=[n for n in range(2,M+1) if gcd(n,D[n])==1]
def choices(a,b):
    A,B=D[a],D[b]
    delta=a*b-A*B
    for u in s:
        if gcd(u,a*b)>1: continue
        J,rem=divmod(delta*u-a*B*D[u],b*b)
        if not rem: yield u,J
count=prime=nonunit=0
for a in s:
    for b in s:
        if a==b or max(a,b)>100 or gcd(a,b)>1:continue
        A,B=D[a],D[b]
        delta=a*b-A*B
        if delta<=0:continue
        rev=list(choices(b,a))
        for u,J in choices(a,b):
            for v,I in rev:
                if gcd(u,v)>1:continue
                i,j=D[u],D[v]
                E=a*u*b*v-(A*u+a*i)*(B*v+b*j)
                k,r=divmod(E,(a*b)**2)
                assert not r and I*J-i*j==k*delta
                assert (abs(I*J-i*j)<delta)==(E==0)
                if min(I,J)>0 and u*v*delta<=a*b*A*B:assert E==0
                count+=1
                if gcd(delta,a*b)==1:
                    f=-a*B*pow(b*b,-1,delta)
                    g=-b*A*pow(a*a,-1,delta)
                    assert (f*g-1)%delta==(J-f*i)%delta==(I-g*j)%delta==0
                else:nonunit+=1
                if i==j==1:
                    assert gcd(delta,a*b)==1
                    prime+=1
                if (a,b,u,v) in [(3,22,19,5),(11,10,59,107)]:
                    print(a,b,u,v,'I J delta k',I,J,delta,k)
print('Ordered core-test passes',count,'prime tails',prime,'nonunit cases',nonunit)
