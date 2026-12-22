# Group 13: modulo 14 support {1,2,3,4,5,8}, ordinary balanced multisets

Group 13 working paper, 2026-12-22. Not externally peer reviewed. No novelty or prize claim.

The integer packing optimum equals floor of configuration LP optimum at arbitrary lengths on this support. No singleton 7 or other support claim.

Enumerate primitives in ascending length 1–14 (the bound follows from distinct partial sums in Z/14Z), discarding any vector containing a previously generated primitive. There are 116. The following feasible dual rows are scaled by 84: [[6,12,18,24,30,48],[30,60,6,36,66,72],[24,48,30,12,36,24],[18,36,54,72,6,60],[12,24,36,48,60,12],[54,24,36,48,18,12],[12,18,24,36,24,48],[84,18,24,84,24,84],[84,18,24,84,24,36],[84,24,24,84,18,84],[84,30,24,84,12,36],[24,18,24,84,24,36],[24,24,24,84,18,42],[24,30,36,84,12,48],[84,18,24,36,24,36],[24,18,24,36,24,36],[84,24,24,48,18,84],[24,24,24,48,18,42],[84,30,24,60,12,36],[24,30,36,60,12,48],[30,30,30,84,12,42],[30,30,30,60,12,42],[36,30,24,84,12,36],[36,30,24,60,12,36]].

For every nonzero balanced integer count vector x with length≤69, define F(x)=floor(min_r r·x/84). Verify at least one fitting primitive p≤x has r·(x−p)≥84(F(x)−1) for every row. Both the packing lane and separate root enumeration passed all 14,383,379 vectors. F(0)=0, induction yields integer optimum ≥F and feasible dual gives floor LP≤F.

For any arbitrary balanced x choose an optimal independent positive basis of configuration columns. Pure length14 columns occur only at 1,3,5; any pair cannot be simultaneously tight by shorter mixed zero-sum columns. Exact threshold rank sums of the primitive matrix (rank of columns with length≥j summed over j=1..14) are 68 without pure, 70 with any of the three allowed singly. Thus sum of lengths on that basis≤70. Floor all nonnegative coefficients; remaining integer balanced vector has length≤69. Fractional remainders give the exact residual LP optimum (any improvement would lift to original). Apply bounded proof and add back integer groups. This is a computer-assisted finite proof of the restricted claim, not novelty/prize evidence.


## Reproducible verification

The exact checks were executed by the research lanes using integer arithmetic. This portable Python equivalent is provided for reproduction and is not separately executed in Python here. It may take considerable time.

```python
from fractions import Fraction
R=[1,2,3,4,5,8]
rows=[[6,12,18,24,30,48],[30,60,6,36,66,72],[24,48,30,12,36,24],[18,36,54,72,6,60],[12,24,36,48,60,12],[54,24,36,48,18,12],[12,18,24,36,24,48],[84,18,24,84,24,84],[84,18,24,84,24,36],[84,24,24,84,18,84],[84,30,24,84,12,36],[24,18,24,84,24,36],[24,24,24,84,18,42],[24,30,36,84,12,48],[84,18,24,36,24,36],[24,18,24,36,24,36],[84,24,24,48,18,84],[24,24,24,48,18,42],[84,30,24,60,12,36],[24,30,36,60,12,48],[30,30,30,84,12,42],[30,30,30,60,12,42],[36,30,24,84,12,36],[36,30,24,60,12,36]]
SCALE=84
def comps(n,k):
    if k==1:yield (n,)
    else:
        for i in range(n+1):
            for q in comps(n-i,k-1):yield (i,)+q
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def le(a,b):return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(q,x) for q in P):P.append(x)
assert len(P)==116
assert all(dot(r,q)>=SCALE for r in rows for q in P)
pure=[p for p in P if sum(p)==14]
assert len(pure)==3 and all(sum(v!=0 for v in p)==1 for p in pure)
for i,p in enumerate(pure):
    for q in pure[i+1:]:
        ids=[j for j in range(6) if p[j] or q[j]]
        assert any(sum(v)<14 and all(v[j]==0 for j in range(6) if j not in ids) and all(v[j]>0 for j in ids) for v in P)
def rank(A):
    A=[list(map(Fraction,r)) for r in A]; k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None:continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[q for q in P if q not in pure]
for extra in [[],*[[q] for q in pure]]:
    assert sum(rank([q for q in non+extra if sum(q)>=j]) for j in range(1,15))<=70
cuts=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,70):
    for x in comps(l,6):
        if dot(R,x)%14:continue
        n+=1; v=[dot(r,x) for r in rows]; F=min(v)//SCALE
        assert any(le(p,x) and all(a-b>=SCALE*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cuts)),x
assert n==14383379
print("All exact checks passed",n)
```
