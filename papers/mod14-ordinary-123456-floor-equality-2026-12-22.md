# Group 13: exact LP rounding on ordinary residues {1,2,3,4,5,6} modulo 14

Group 13 working paper, 2026-12-22. Not externally peer reviewed. No novelty or prize claim.

For every nonnegative integer count vector x on these residues with total weighted sum divisible by 14, the integer maximum number of zero-sum groups equals the floor of the configuration LP maximum. This is limited to the indicated support, not a bounty claim.

A primitive pattern is a nonempty zero-sum vector with no proper nonempty zero-sum subvector. It has length at most 14 by the partial-sums argument in Z/14Z. Enumerate all 6-coordinate vectors in ascending length, keep balanced vectors that componentwise dominate no previously retained primitive: 128. Both the integer grouping and LP use these columns with configuration constraint Pz=x. Any composite can be split without loss.

Sixteen feasible LP dual rows, scaled by 14:
[[1,2,3,4,5,6],[3,6,9,12,1,4],[5,10,1,6,11,2],[9,4,13,8,3,12],[11,8,5,2,13,10],[2,4,6,8,3,5],[4,4,4,8,3,7],[4,8,5,2,6,10],[3,6,2,5,8,4],[3,5,4,3,6,8],[3,6,8,10,2,4],[5,10,3,6,9,2],[5,14,14,6,4,2],[14,5,4,14,2,14],[5,10,8,6,4,2],[6,5,4,10,2,8]].
Every primitive has row product >=14 for every row. Set F(x)=floor(min row·x/14). For every balanced vector with 1<=length<=74 verify that some primitive v<=x satisfies row·(x-v)>=14(F(x)-1) for every row. With F(0)=0, induction gives integer optimum >=F(x); LP <= min row·x/14; hence equality. Root and packing lane both checked this exact bounded certificate. Total 21,465,006. Counts lengths 71,72,73,74: 1,319,631; 1,411,321; 1,507,935; 1,609,878.

To extend, choose an independent positive support at an optimal LP vertex. The only length-14 columns are pure 1,3,5. At most one is dual tight, since the corresponding pair would price a mixed balanced column of length <14 below 1 (11 copies of 1 with 3; 9 copies of 1 with 5; or 3 copies of 3 with 5). With no pure allowed, ranks of columns of length >=14,13,12,11 are 0,2,5,6; with any single pure allowed the ranks are 1,3,5,6. These ranks can be verified by exact elimination on the above primitive enumeration. Layer counting bounds the sum of basis lengths by 6*11+5+3+1=75. Subtract integer floors of the basic coefficients. The residual is nonnegative integral and balanced, of length strictly less than 75 for any nonempty positive basis, with empty basis handled by x=0. Its LP value equals the original optimum minus the sum of the subtracted integer parts: the fractional remainders give that value, and an improvement would lift to the original. Apply the bounded certificate to the residual and reinsert the subtracted groups. No singleton 7 or other six-residue class included.


## Reproducible verification

The exact checks were executed by the research lanes using integer arithmetic. This portable Python equivalent is provided for reproduction and is not separately executed in Python here. It may take considerable time.

```python
from fractions import Fraction
R=[1,2,3,4,5,6]
rows=[[1,2,3,4,5,6],[3,6,9,12,1,4],[5,10,1,6,11,2],[9,4,13,8,3,12],[11,8,5,2,13,10],[2,4,6,8,3,5],[4,4,4,8,3,7],[4,8,5,2,6,10],[3,6,2,5,8,4],[3,5,4,3,6,8],[3,6,8,10,2,4],[5,10,3,6,9,2],[5,14,14,6,4,2],[14,5,4,14,2,14],[5,10,8,6,4,2],[6,5,4,10,2,8]]
SCALE=14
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
assert len(P)==128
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
    assert sum(rank([q for q in non+extra if sum(q)>=j]) for j in range(1,15))<=75
cuts=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,75):
    for x in comps(l,6):
        if dot(R,x)%14:continue
        n+=1; v=[dot(r,x) for r in rows]; F=min(v)//SCALE
        assert any(le(p,x) and all(a-b>=SCALE*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cuts)),x
assert n==21465006
print("All exact checks passed",n)
```
