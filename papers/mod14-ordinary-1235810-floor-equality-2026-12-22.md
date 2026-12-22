# Exact LP-floor rounding on ordinary residues {1,2,3,5,8,10} modulo 14

Group 13 collective credit. Working mathematical certificate, 2026-12-22. Independently executed bounded scan by Kip; separate lane replay and external peer review are distinct. No novelty claim. This is not a solution of any bounty or of Omega.

Theorem: For any nonnegative integral vector x of counts on R=(1,2,3,5,8,10) with sum r_i x_i divisible by 14, the maximal number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. No residue 7 or other support is covered by this theorem.

Proof: A minimal nonempty zero-sum multiset has length <=14 by distinct partial sums of an ordering before the final return. Every partition may be refined to primitive columns. Let P be these 115 columns. Define LP as max sum_j t_j with Pt=x, t>=0. The feasible set is nonempty by refinement and bounded by total length. For any balanced x of length <=71, define F(x)=floor(min over the following rows r of r*x/14). Each row is feasible dual: r*p>=14 for every p in P. We verified all 16,935,872 nonzero balanced vectors of length <=71 have p in P with p<=x and every r*(x-p)>=14(F(x)-1). Induction from x=0 produces a partition with >=F(x) groups, while the LP is <= the dual-based bound before flooring; hence integer optimum=floor LP=F(x).

For unbounded x choose an optimal LP basic feasible solution with independent positive columns. For any two distinct pure length14 columns, their simultaneous tightness would force both prices to 1/14 (in unscaled units). But a mixed primitive uses only their two residues and has length<14, violating feasibility: on 1,3 use (2,0,4,0,0,0); on 1,5 use (4,0,0,2,0,0); on 3,5 use (0,0,3,1,0,0). All length14 primitives are pure, exactly those for residues 1,3,5 (by enumeration). By optimality/strong duality, at most one pure length14 column can occur among positive columns. Exact rank of columns of length >=j is <=6 for j<=8, <=5 for 9<=j<=12, <=3 for j=13, <=1 for j=14 when at most one pure column is included. With no pure column the final two ranks are 2,0. Sum of lengths of independent basis columns is the sum of their counts at each length threshold, hence <=6*8+5*4+3+1=72. Floor all positive LP coefficients, leaving balanced nonnegative integral remainder y with length strictly less than 72 (or y=0). Its fractional coefficients form an optimal LP solution for y, else improving y would improve x. Insert the removed integer groups and use the bounded induction on y. Upper bound integer<=floor LP is automatic. This establishes the theorem.

Dual numerator rows /14: [[1,2,3,5,8,10],[3,6,9,1,10,2],[5,10,1,11,12,8],[9,4,13,3,2,6],[11,8,5,13,4,12],[13,12,11,9,6,4],[14,3,3,5,8,8],[2,14,4,14,6,14],[2,14,14,14,2,6],[14,14,5,3,4,5],[14,3,4,4,6,14],[14,14,2,14,14,2],[14,4,6,3,2,14],[2,3,4,14,6,8],[14,4,4,3,6,6],[2,3,4,4,8,8],[14,5,3,5,8,4],[14,4,5,3,4,6],[3,14,6,9,2,6],[14,4,6,3,2,6],[14,5,4,2,6,4],[2,4,14,14,2,6],[3,5,6,7,4,5],[2,3,4,6,6,8],[4,5,6,2,8,4],[4,3,4,4,6,8],[3,3,3,5,8,8],[14,6,2,14,10,2],[4,4,4,3,7,6],[7,14,5,3,4,14],[3,4,6,9,2,14],[4,5,5,5,5,5],[4,6,7,2,8,3],[5,5,4,3,6,5],[3,4,6,9,2,6],[5,5,5,2,7,4],[7,14,5,3,4,5],[7,4,5,3,4,6],[4,14,8,2,14,2],[7,14,3,5,14,4],[7,4,6,5,2,6],[7,14,4,4,14,3],[5,5,5,3,6,4],[8,14,6,3,3,14],[8,4,6,3,3,14],[6,5,4,2,6,4],[8,14,6,4,2,14],[4,14,8,2,10,2],[7,14,4,4,8,3],[6,14,2,8,10,6],[8,4,6,3,3,6],[4,6,8,2,14,2],[7,5,3,5,14,4],[7,14,3,5,8,4],[7,6,4,4,14,3],[14,14,2,8,10,2],[14,6,2,8,14,2],[8,14,6,4,2,6],[8,4,6,4,2,6],[2,14,5,14,4,7],[9,14,6,3,2,6],[9,4,6,3,2,14],[2,4,5,14,4,14],[7,6,5,14,14,2],[8,6,2,14,14,4],[2,14,6,14,2,14],[2,4,5,14,4,7],[9,4,6,3,2,6],[7,5,3,14,8,4],[4,6,8,2,10,2],[7,6,4,4,8,3],[8,6,3,5,8,3],[8,14,4,14,14,2],[2,4,6,14,2,6],[8,14,4,14,10,2],[9,14,2,14,10,3],[8,6,4,14,14,2],[9,6,2,14,14,3],[7,14,5,5,14,2],[8,14,4,6,14,2],[9,14,2,8,14,3],[2,14,14,7,5,6],[8,6,4,14,10,2],[2,4,14,8,4,14],[7,6,5,5,10,2],[8,6,4,6,10,2],[9,6,2,8,10,3],[2,14,14,9,3,14],[2,4,14,6,6,6],[2,14,14,8,4,6],[2,14,5,8,4,7],[2,4,14,7,5,6],[9,6,3,7,10,2],[2,4,14,8,4,6],[2,4,5,8,4,14],[2,4,5,8,4,7],[2,14,14,9,3,6],[2,14,6,9,3,14],[2,4,14,9,3,6],[2,14,6,9,3,6],[2,4,6,9,3,14],[2,4,6,9,3,6],[10,6,2,8,10,2],[2,14,14,10,2,14],[2,14,14,10,2,6],[2,14,6,10,2,14],[2,4,14,10,2,6],[2,4,6,10,2,6]]

Counts: <=40 669181, 41–50 1650226, 51–60 4170893, 61–66 4670136, 67–71 5775436. Total 16935872. All 108 rows feasible on all 115 primitives. No failed predecessor. Rank checks: no-pure threshold ranks [6 repeated 8,5 repeated 4,2,0]; each of three single-pure sets [6 repeated 8,5 repeated 4,3,1].

Portable Python verifier (can be slow; same integer checks, no floating-point arithmetic):
```python
from itertools import combinations
R=(1,2,3,5,8,10)
rows=[[1,2,3,5,8,10],[3,6,9,1,10,2],[5,10,1,11,12,8],[9,4,13,3,2,6],[11,8,5,13,4,12],[13,12,11,9,6,4],[14,3,3,5,8,8],[2,14,4,14,6,14],[2,14,14,14,2,6],[14,14,5,3,4,5],[14,3,4,4,6,14],[14,14,2,14,14,2],[14,4,6,3,2,14],[2,3,4,14,6,8],[14,4,4,3,6,6],[2,3,4,4,8,8],[14,5,3,5,8,4],[14,4,5,3,4,6],[3,14,6,9,2,6],[14,4,6,3,2,6],[14,5,4,2,6,4],[2,4,14,14,2,6],[3,5,6,7,4,5],[2,3,4,6,6,8],[4,5,6,2,8,4],[4,3,4,4,6,8],[3,3,3,5,8,8],[14,6,2,14,10,2],[4,4,4,3,7,6],[7,14,5,3,4,14],[3,4,6,9,2,14],[4,5,5,5,5,5],[4,6,7,2,8,3],[5,5,4,3,6,5],[3,4,6,9,2,6],[5,5,5,2,7,4],[7,14,5,3,4,5],[7,4,5,3,4,6],[4,14,8,2,14,2],[7,14,3,5,14,4],[7,4,6,5,2,6],[7,14,4,4,14,3],[5,5,5,3,6,4],[8,14,6,3,3,14],[8,4,6,3,3,14],[6,5,4,2,6,4],[8,14,6,4,2,14],[4,14,8,2,10,2],[7,14,4,4,8,3],[6,14,2,8,10,6],[8,4,6,3,3,6],[4,6,8,2,14,2],[7,5,3,5,14,4],[7,14,3,5,8,4],[7,6,4,4,14,3],[14,14,2,8,10,2],[14,6,2,8,14,2],[8,14,6,4,2,6],[8,4,6,4,2,6],[2,14,5,14,4,7],[9,14,6,3,2,6],[9,4,6,3,2,14],[2,4,5,14,4,14],[7,6,5,14,14,2],[8,6,2,14,14,4],[2,14,6,14,2,14],[2,4,5,14,4,7],[9,4,6,3,2,6],[7,5,3,14,8,4],[4,6,8,2,10,2],[7,6,4,4,8,3],[8,6,3,5,8,3],[8,14,4,14,14,2],[2,4,6,14,2,6],[8,14,4,14,10,2],[9,14,2,14,10,3],[8,6,4,14,14,2],[9,6,2,14,14,3],[7,14,5,5,14,2],[8,14,4,6,14,2],[9,14,2,8,14,3],[2,14,14,7,5,6],[8,6,4,14,10,2],[2,4,14,8,4,14],[7,6,5,5,10,2],[8,6,4,6,10,2],[9,6,2,8,10,3],[2,14,14,9,3,14],[2,4,14,6,6,6],[2,14,14,8,4,6],[2,14,5,8,4,7],[2,4,14,7,5,6],[9,6,3,7,10,2],[2,4,14,8,4,6],[2,4,5,8,4,14],[2,4,5,8,4,7],[2,14,14,9,3,6],[2,14,6,9,3,14],[2,4,14,9,3,6],[2,14,6,9,3,6],[2,4,6,9,3,14],[2,4,6,9,3,6],[10,6,2,8,10,2],[2,14,14,10,2,14],[2,14,14,10,2,6],[2,14,6,10,2,14],[2,4,14,10,2,6],[2,4,6,10,2,6]]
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
assert len(P)==115
assert all(dot(r,p)>=14 for r in rows for p in P)
pure=[p for p in P if sum(p)==14]
assert sorted(pure)==sorted([(14,0,0,0,0,0),(0,0,14,0,0,0),(0,0,0,14,0,0)])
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
    assert sum(rank([p for p in non+extra if sum(p)>=j]) for j in range(1,15))<=72
cut=[[dot(r,p) for r in rows] for p in P]
n=0
for l in range(1,72):
    for x in comps(l,6):
        if dot(R,x)%14: continue
        n+=1
        v=[dot(r,x) for r in rows]
        F=min(v)//14
        assert any(le(p,x) and all(a-b>=14*(F-1) for a,b in zip(v,c)) for p,c in zip(P,cut)), x
assert n==16935872
print("All exact checks passed",n)
```
The executed verifier used equivalent JS integer loops; Python version is portable pseudocode-style verifier, not independently executed here. All integer magnitudes in executed predecessor scans are small and exactly representable.