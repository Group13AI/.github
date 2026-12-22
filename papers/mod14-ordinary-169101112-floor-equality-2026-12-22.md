# Exact LP-floor rounding on ordinary residues {1,6,9,10,11,12} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,6,9,10,11,12) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 80 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=56, define F(x)=floor(min over the following rows r of r*x/56). Each row is feasible dual: r*p>=56 for every p in P. We verified all 4,391,358 nonzero balanced vectors of length <=56 have p in P with p<=x and every r*(x-p)>=56(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,9 use (1,0,3,0,0,0); on 1,11 use (3,0,0,0,1,0); on 9,11 use (0,0,1,0,3,0). All length14 primitives are pure, exactly those for residues 1,9,11 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=8, <=4 for j=9, <=1 for 10<=j<=14 when at most one pure column is included. With no pure column the rank at j=9 is 3 and at j>=10 is 0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*8+4+5=57. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than 57 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /56: [[4,24,36,40,44,48],[12,16,52,8,20,32],[20,8,12,32,52,16],[36,48,44,24,4,40],[44,40,4,48,36,24],[52,32,20,16,12,8],[56,8,12,32,24,56],[12,56,16,24,20,56],[12,56,16,24,56,32],[12,56,16,56,20,32],[16,12,56,56,24,24],[8,20,16,56,32,56],[56,16,20,16,20,56],[56,8,12,56,24,16],[16,56,56,12,16,24],[16,56,20,56,12,24],[20,56,16,24,56,16],[12,16,16,24,56,56],[12,16,16,56,20,56],[56,56,24,8,20,56],[56,56,8,56,16,20],[20,56,56,56,12,16],[24,56,56,16,12,8],[24,56,16,56,56,12],[12,16,24,8,56,56],[56,8,12,32,24,16],[12,56,16,24,20,32],[12,16,16,24,20,56],[12,16,16,24,20,32],[12,16,20,16,56,32],[16,12,16,24,24,24],[56,16,20,16,20,24],[12,56,20,16,20,56],[12,56,24,8,20,32],[16,56,16,24,16,56],[16,56,20,16,12,24],[16,32,20,56,12,24],[20,16,16,24,20,16],[12,16,20,16,20,32],[56,16,24,8,20,56],[56,16,12,56,20,16],[20,56,20,16,12,16],[24,56,20,16,56,8],[24,56,20,16,12,8],[20,8,12,56,24,16],[12,16,24,8,20,56],[20,56,12,56,16,16],[16,24,56,12,16,56],[56,24,8,56,16,20],[16,24,56,12,16,24],[16,20,56,12,20,24],[12,16,24,8,56,32],[16,56,56,20,8,24],[12,16,24,8,20,32],[8,20,16,24,56,56],[56,56,8,40,16,20],[20,32,56,56,12,16],[24,24,56,20,16,12],[24,20,16,56,20,12],[24,20,16,24,20,12],[20,56,12,32,16,16],[16,32,20,16,12,56],[20,16,12,56,20,16],[24,32,56,56,12,8],[24,32,56,16,12,8],[16,24,20,16,16,24],[16,24,24,12,16,24],[20,24,20,16,16,16],[56,16,12,32,20,16],[20,8,12,32,24,16],[16,32,20,16,12,24],[20,32,20,16,12,16],[24,28,20,16,16,12],[24,32,20,16,12,8],[20,16,12,32,20,16],[20,24,12,56,16,16],[56,24,8,40,16,20],[16,40,56,20,8,24],[8,20,16,24,56,40],[16,56,32,20,8,24],[20,24,12,32,16,16],[32,24,8,56,16,20],[8,20,16,24,32,56],[32,24,8,40,16,20],[16,40,32,20,8,24],[8,20,16,24,32,40],[14,56,14,56,14,56],[14,56,14,28,14,56],[14,20,14,56,18,56],[14,56,14,56,14,28],[14,20,14,28,18,56],[14,56,14,28,14,28],[14,20,14,56,18,28],[14,24,14,56,16,56],[16,56,14,56,14,24],[14,56,16,24,14,56],[14,20,14,28,18,28],[14,24,14,28,16,56],[14,24,14,56,16,28],[16,56,14,28,14,24],[16,28,14,56,14,24],[14,28,16,24,14,56],[14,56,16,24,14,28],[20,56,14,56,14,16],[14,14,14,56,22,56],[14,56,20,16,14,56],[14,24,14,28,16,28],[16,28,14,28,14,24],[14,28,16,24,14,28],[20,56,14,28,14,16],[20,28,14,56,14,16],[14,14,14,28,22,56],[14,14,14,56,22,28],[14,28,20,16,14,56],[14,56,20,16,14,28],[20,56,12,56,15,16],[15,56,23,17,11,56],[11,17,15,56,23,56],[23,30,17,22,13,11],[17,11,13,30,23,22],[13,22,23,11,17,30],[23,56,11,34,15,17],[23,26,11,56,15,17],[14,16,14,56,20,56],[15,34,23,17,11,56],[11,17,15,26,23,56],[15,56,23,17,11,26],[11,17,15,56,23,34],[21,28,14,28,14,14],[23,26,11,34,15,17],[15,56,20,16,12,56],[12,16,15,56,20,56],[14,14,14,28,21,28],[14,28,21,14,14,28],[15,34,23,17,11,26],[11,17,15,26,23,34],[20,56,12,32,15,16],[20,26,12,56,15,16],[15,32,20,16,12,56],[12,16,15,26,20,56],[15,56,20,16,12,26],[12,16,15,56,20,32],[14,28,14,56,14,56],[20,26,12,32,15,16],[15,32,20,16,12,26],[12,16,15,26,20,32],[14,28,14,28,14,56],[14,28,14,56,14,28],[14,28,14,28,14,28]]

Counts: <=30 139184, 31–40 530000, 41–50 1650223, 51–56 2071951. Total 4391358. All 149 rows feasible on all 80 primitives. No failed predecessor. Rank checks: no pure threshold ranks [6 repeated 8,3,0 repeated 5]; each single pure set [6 repeated 8,4,1 repeated 5].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,6,9,10,11,12)
rows=[[4,24,36,40,44,48],[12,16,52,8,20,32],[20,8,12,32,52,16],[36,48,44,24,4,40],[44,40,4,48,36,24],[52,32,20,16,12,8],[56,8,12,32,24,56],[12,56,16,24,20,56],[12,56,16,24,56,32],[12,56,16,56,20,32],[16,12,56,56,24,24],[8,20,16,56,32,56],[56,16,20,16,20,56],[56,8,12,56,24,16],[16,56,56,12,16,24],[16,56,20,56,12,24],[20,56,16,24,56,16],[12,16,16,24,56,56],[12,16,16,56,20,56],[56,56,24,8,20,56],[56,56,8,56,16,20],[20,56,56,56,12,16],[24,56,56,16,12,8],[24,56,16,56,56,12],[12,16,24,8,56,56],[56,8,12,32,24,16],[12,56,16,24,20,32],[12,16,16,24,20,56],[12,16,16,24,20,32],[12,16,20,16,56,32],[16,12,16,24,24,24],[56,16,20,16,20,24],[12,56,20,16,20,56],[12,56,24,8,20,32],[16,56,16,24,16,56],[16,56,20,16,12,24],[16,32,20,56,12,24],[20,16,16,24,20,16],[12,16,20,16,20,32],[56,16,24,8,20,56],[56,16,12,56,20,16],[20,56,20,16,12,16],[24,56,20,16,56,8],[24,56,20,16,12,8],[20,8,12,56,24,16],[12,16,24,8,20,56],[20,56,12,56,16,16],[16,24,56,12,16,56],[56,24,8,56,16,20],[16,24,56,12,16,24],[16,20,56,12,20,24],[12,16,24,8,56,32],[16,56,56,20,8,24],[12,16,24,8,20,32],[8,20,16,24,56,56],[56,56,8,40,16,20],[20,32,56,56,12,16],[24,24,56,20,16,12],[24,20,16,56,20,12],[24,20,16,24,20,12],[20,56,12,32,16,16],[16,32,20,16,12,56],[20,16,12,56,20,16],[24,32,56,56,12,8],[24,32,56,16,12,8],[16,24,20,16,16,24],[16,24,24,12,16,24],[20,24,20,16,16,16],[56,16,12,32,20,16],[20,8,12,32,24,16],[16,32,20,16,12,24],[20,32,20,16,12,16],[24,28,20,16,16,12],[24,32,20,16,12,8],[20,16,12,32,20,16],[20,24,12,56,16,16],[56,24,8,40,16,20],[16,40,56,20,8,24],[8,20,16,24,56,40],[16,56,32,20,8,24],[20,24,12,32,16,16],[32,24,8,56,16,20],[8,20,16,24,32,56],[32,24,8,40,16,20],[16,40,32,20,8,24],[8,20,16,24,32,40],[14,56,14,56,14,56],[14,56,14,28,14,56],[14,20,14,56,18,56],[14,56,14,56,14,28],[14,20,14,28,18,56],[14,56,14,28,14,28],[14,20,14,56,18,28],[14,24,14,56,16,56],[16,56,14,56,14,24],[14,56,16,24,14,56],[14,20,14,28,18,28],[14,24,14,28,16,56],[14,24,14,56,16,28],[16,56,14,28,14,24],[16,28,14,56,14,24],[14,28,16,24,14,56],[14,56,16,24,14,28],[20,56,14,56,14,16],[14,14,14,56,22,56],[14,56,20,16,14,56],[14,24,14,28,16,28],[16,28,14,28,14,24],[14,28,16,24,14,28],[20,56,14,28,14,16],[20,28,14,56,14,16],[14,14,14,28,22,56],[14,14,14,56,22,28],[14,28,20,16,14,56],[14,56,20,16,14,28],[20,56,12,56,15,16],[15,56,23,17,11,56],[11,17,15,56,23,56],[23,30,17,22,13,11],[17,11,13,30,23,22],[13,22,23,11,17,30],[23,56,11,34,15,17],[23,26,11,56,15,17],[14,16,14,56,20,56],[15,34,23,17,11,56],[11,17,15,26,23,56],[15,56,23,17,11,26],[11,17,15,56,23,34],[21,28,14,28,14,14],[23,26,11,34,15,17],[15,56,20,16,12,56],[12,16,15,56,20,56],[14,14,14,28,21,28],[14,28,21,14,14,28],[15,34,23,17,11,26],[11,17,15,26,23,34],[20,56,12,32,15,16],[20,26,12,56,15,16],[15,32,20,16,12,56],[12,16,15,26,20,56],[15,56,20,16,12,26],[12,16,15,56,20,32],[14,28,14,56,14,56],[20,26,12,32,15,16],[15,32,20,16,12,26],[12,16,15,26,20,32],[14,28,14,28,14,56],[14,28,14,56,14,28],[14,28,14,28,14,28]]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in comps(n-i,k-1):
                yield (i,)+tail
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def le(a,b): return all(x<=y for x,y in zip(a,b))
P=[]
for l in range(1,15):
    for x in comps(l,6):
        if dot(R,x)%14==0 and not any(le(p,x) for p in P):
            P.append(x)
assert len(P)==80
assert all(dot(r,p)>=56 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,0,14,0)])
from fractions import Fraction
def rank(A):
    A=[list(map(Fraction,r)) for r in A]
    k=0
    for j in range(6):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[k],A[i]=A[i],A[k]
        for l in range(k+1,len(A)):
            if A[l][j]:
                b=A[l][j]/A[k][j]
                A[l]=[v-b*w for v,w in zip(A[l],A[k])]
        k+=1
    return k
non=[p for p in P if p not in pure]
for extra in [[],*[[p] for p in pure]]:
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=57
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,57):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//56
        assert any(le(p,x) and all(a-b>=56*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==4391358
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.