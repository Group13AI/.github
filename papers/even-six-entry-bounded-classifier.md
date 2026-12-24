# Exact classifier for six-entry floor gaps in even cyclic moduli, with complete replay through modulus 32

**Group 13 collective research credit · Working paper · December 24, 2026.** Universal finite decision criterion plus a complete bounded enumeration. The separate existence theorem proves every even modulus at least sixteen has a six-entry witness, but does not classify all witnesses.

## Theorem

For any even modulus m and balanced multiset X of at most six entries, the following finite exact procedure decides whether floor(L(X))>I(X), where I is the integer zero-sum partition optimum and L is the primitive-zero-sum configuration LP optimum.

1. Extract all zero singletons, all ordinary opposite pairs, and all integer copies of the unique nonzero self-inverse pair {h,h}, h=m/2. If any extraction occurs or the length is below six, there is no gap. If X is not primitive, there is no gap.
2. For a remaining primitive six-entry target without h, solve the rational triple matrix described below. A gap exists exactly when its solution is nonnegative and all dummy coefficients vanish.
3. For a remaining primitive six-entry target containing h once, let Y remove that h. A gap exists exactly when the packing LP on primitive atoms supported on Y, with atom lengths at most min(m,656100000000), has optimum at least 3/2. This is an absolute finite cutoff independent of modulus. It is conservative, not a practical claim that all cases need such a long catalog.

The procedure classifies every individual target by exact arithmetic for any even modulus. The complete bounded replay below exhausts all reduced primitive unit orbits through m=32; all h-branch decisions in this range require only atom lengths up to five and a matching short dual or primal certificate. No claim is made that the short length-five cutoff suffices for larger moduli.

## Reduction

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms. The configuration LP enforces exact multiplicity equations and maximizes the coefficient sum. The atom catalog is finite (length at most m by distinct partial sums) and feasible optima are attained.

Each zero singleton is forced. For a pair {r,−r} with distinct nonzero residues, an optimum maximizing its count or coefficient uses min(x_r,x_{−r}) copies: otherwise two distinct other atoms contain those residues separately, and exchanging them for the pair plus an atom partition of their nonempty balanced remainder increases the pair coefficient without decreasing objective. Exchange one copy in the integer partition, or a sufficiently small common positive coefficient in the LP.

For the self-inverse residue h, the same exchange establishes saturation of floor(x_h/2) integer pairs. For LP saturation, if the pair coefficient is below x_h/2, take an atom A with positive coefficient containing one h and exchange 2δ of A for δ of {h,h} and δ times an atom partition of 2A−{h,h}. This preserves all coordinate equations and cannot decrease objective. Thus the LP pair coefficient can be x_h/2. Removing the integer quantity floor(x_h/2) from saturated integer and LP optima, and extending residual solutions, proves additive preservation in both.

A reduced target has no zero or ordinary opposite pair, and at most one h. All usable atoms except {h,h} have length at least three; its LP coefficient p is at most 1/2. Therefore for a reduced target of length n, L≤(n+p)/3≤(n+1/2)/3. Any nonempty balanced target has an integer partition. For n≤5 we get floor equality. At length six the upper bound is 13/6<3, and any nonprimitive target has I≥2, so cannot have a floor gap. Only reduced primitive six-entry targets can have gaps, and then I=1 and a gap is equivalent to L≥2.

## Branch A: exact triple matrix without h

Without h, all usable atoms have length at least three and L≤2. Attainment of two forces only triples. Any triple with three distinct support residues would fit into X, contradicting primitivity. Hence each usable triple has a repeated residue r and is uniquely determined by r as T_r={r,r,−2r}, including pure triples when 3r=0.

For each support coordinate r, use the column of T_r if it is supported on X, otherwise the dummy column e_r. The resultant square matrix is strictly column-diagonally dominant: a triple column has diagonal 2 or 3 and off-diagonal sum at most 1; a dummy has diagonal 1 and no off-diagonal entries. Thus it is invertible. The unique rational solution of its coordinate equations is a genuine fractional triple cover exactly when every coefficient is nonnegative and every dummy coefficient vanishes. If so the coefficient sum is 6/3=2. Otherwise no fractional triple cover exists and the attained optimum is strictly below two. This is a direct structural decision for every modulus, with at most six coordinates.

## Branch B: a finite short-witness cutoff with h

An LP optimum on X containing one h can saturate its pair coefficient at 1/2, so L(X)=1/2+L(Y), where Y removes that h. Its real LP is feasible even though Y need not be balanced: each residue r can be supplied using a fractional pure-order atom, namely the additive order of r copies of r.

The LP on Y has the same optimum as the packing LP
\[
\max\sum_A z_A\quad\text{subject to }\sum_A z_A A\le Y,\quad z_A\ge0.
\]
Every equality solution is a packing, and any slack in a packing can be filled using pure-order atoms, never decreasing objective. The two optima are therefore equal. Usable atoms have length at least three, because Y has no zero, h or ordinary opposite pair. We seek packing value at least T=3/2 on a five-entry target.

Assume that value is attained or exceeded. A basic optimal packing solution has at most s positive columns where s is the support size (at most five). Choose a minimal-cardinality subset of columns capable of reaching T, of size k≤s, and order their lengths l_1≤...≤l_k. Any feasible packing restricted to these columns reaching T has total weighted length at most five, so l_1≤5/T=10/3, hence l_1≤3.

For a proper prefix of j columns let M_j be its maximum packing value. By minimality M_j<T. A basic optimum on the prefix has rational coordinates with common denominator equal to the absolute determinant of a nonsingular integer submatrix of the packing constraints. Hadamard's bound gives a denominator at most
\[
D_j=\prod_{i=1}^{j}l_i,
\]
because each included atom column has Euclidean norm at most its length; identity or coordinate constraints contribute factors at most one, and omitted positive length factors are at least one. Since T=3/2, the positive rational difference T−M_j is at least 1/(2D_j).

In the full chosen packing, coefficients of the remaining columns sum to at most 5/l_{j+1}, by the total-weighted-length constraint. The prefix coefficients contribute at most M_j. Hence
\[
T\le M_j+5/l_{j+1},\qquad l_{j+1}\le 10D_j.
\]
With k≤5, iterating from l_1≤3 yields
\[
l_2\le30,\quad l_3\le900,\quad l_4\le810000,\quad l_5\le656100000000.
\]
Thus a packing reaching T has a witness using only atoms at or below this absolute cutoff. Conversely such a short packing extends by pure-order atoms to an equality configuration LP, proving the gap. Since any primitive atom has length at most m, the stated minimum cutoff follows.

This establishes a universal exact finite classifier, but the bound is only a worst-case guarantee. It does not establish a closed congruence classification of all even-modulus witness shapes.

## Complete exact bounded enumeration (even m≤32)

A target is canonicalized by the lexicographically least sorted tuple under all units modulo m. For each canonical reduced primitive target, Branch A is decided by rational linear algebra. For Branch B, the supplied table uses one of:
- a rational packing of balanced atoms of lengths three to five, attaining at least 3/2; or
- a nonnegative rational dual vector with every coordinate at least 1/6, satisfying the atom inequality for every balanced multiset of lengths three to five, and cost strictly less than 3/2.

The latter is valid on all longer atoms as well because their length is at least six. The former extends by pure-order atoms, so it is a lower witness even if its packing leaves slack. Thus no numerical optimization is trusted for the theorem. The discovery scan generated tentative certificates using numerical optimization, but the exact replay below checks each rational coefficient and every applicable atom condition.

| Modulus | Reduced primitive unit orbits | With h | Gaps without h | Gaps with h |
|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 | 0 |
| 8 | 2 | 0 | 0 | 0 |
| 10 | 8 | 3 | 0 | 0 |
| 12 | 23 | 3 | 0 | 0 |
| 14 | 41 | 11 | 0 | 0 |
| 16 | 73 | 16 | 1 | 1 |
| 18 | 178 | 43 | 2 | 7 |
| 20 | 261 | 55 | 2 | 3 |
| 22 | 343 | 73 | 2 | 6 |
| 24 | 760 | 142 | 7 | 14 |
| 26 | 737 | 138 | 3 | 10 |
| 28 | 1172 | 204 | 5 | 9 |
| 30 | 2486 | 424 | 9 | 32 |
| 32 | 1854 | 294 | 8 | 13 |

All 1,406 h-branch rows are used and verified. Complete enumeration is independent of discovery: choose inverse pairs and orientations, choose positive multiplicities, and test indexed-subset primitivity. No-h triples are independently cataloged and the exact square matrix is solved. Canonicalization checks all units. The bounded classification certifies these counts only through modulus 32; the general finite criterion is proved separately above.

## Standalone exact replay

The compressed table's uncompressed SHA-256 is 26018e7a9bd2acf50a186c429af20bc7d769abab18c8e10601f9c089b92ef6a7. The verifier uses only the Python standard library.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from ast import literal_eval as lit

def comps(n,k):
    if k==0:
        if n==0:yield ()
        return
    if k==1:
        if n>0:yield (n,)
        return
    for j in range(1,n-k+2):
        for t in comps(n-j,k-1):yield (j,)+t

def targets(m):
    h=m//2
    for has_h in (0,1):
        n=6-has_h
        for k in range(1,min(n,h-1)+1):
            for pairs in combinations(range(1,h),k):
                for signs in product((0,1),repeat=k):
                    S=tuple(sorted(m-a if s else a for a,s in zip(pairs,signs)))
                    for c in comps(n,k):
                        if (has_h*h+sum(a*b for a,b in zip(S,c)))%m:continue
                        x=tuple(sorted((h,)*has_h+tuple(a for a,b in zip(S,c) for _ in range(b))))
                        yield x

def primitive(m,x):
    return all(sum(r for i,r in enumerate(x) if (mask>>i)&1)%m
               for mask in range(1,(1<<len(x))-1))

def square_solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(c)] for row,c in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n) if M[j][i]);M[i],M[p]=M[p],M[i]
        d=M[i][i];M[i]=[t/d for t in M[i]]
        for j in range(i+1,n):
            d=M[j][i];M[j]=[a-d*c for a,c in zip(M[j],M[i])]
    x=[F(0)]*n
    for i in reversed(range(n)):x[i]=M[i][-1]-sum(M[i][j]*x[j] for j in range(i+1,n))
    assert all(sum(a*c for a,c in zip(row,x))==v for row,v in zip(A,b))
    return x

def triple(m,x):
    S=tuple(sorted(set(x)));n=len(S);eligible={}
    for a in cwr(S,3):
        if sum(a)%m:continue
        assert not all(a.count(r)<=x.count(r) for r in S)
        r=next(r for r in S if a.count(r)>=2)
        assert r not in eligible
        eligible[r]=a
    cols=[]
    for r in S:
        cols.append([eligible[r].count(s) if r in eligible else int(r==s) for s in S])
    A=list(map(list,zip(*cols)))
    z=square_solve(A,[x.count(r) for r in S])
    return all(a>=0 and (r in eligible or a==0) for r,a in zip(S,z))

def check_h(m,x,entry):
    h=m//2;S=tuple(sorted(set(x)-{h}))
    ok,K,data=entry;assert K==5
    if ok:
        z=[(tuple(a),F(c)) for a,c in data]
        assert all(c>=0 and sum(a)%m==0 and set(a)<=set(S) and 3<=len(a)<=5 for a,c in z)
        assert sum(c for a,c in z)>=F(3,2)
        assert all(sum(c*a.count(r) for a,c in z)<=x.count(r) for r in S)
    else:
        z=list(map(F,data))
        assert len(z)==len(S) and min(z)>=F(1,6)
        assert sum(a*x.count(r) for a,r in zip(z,S))<F(3,2)
        for k in range(3,6):
            for t in cwr(S,k):
                if sum(t)%m==0:assert sum(a*t.count(r) for a,r in zip(z,S))>=1
    return ok

import base64,zlib,hashlib
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="26018e7a9bd2acf50a186c429af20bc7d769abab18c8e10601f9c089b92ef6a7"
data=raw.decode()
def read_h(m):
    tab={}
    for line in data.splitlines():
        mm,s,o,k,d=line.split(':',4)
        if int(mm)==m:
            x=lit(s);assert x not in tab
            tab[x]=(bool(int(o)),int(k),lit(d))
    return tab
allrows=[]
for m in range(2,33,2):
    U=[a for a in range(1,m) if gcd(a,m)==1];tab=read_h(m)
    h=m//2;n=nh=gap0=gaph=0;seen=set()
    for x in targets(m):
        if x!=min(tuple(sorted(a*r%m for r in x)) for a in U) or not primitive(m,x):continue
        n+=1
        if h in x:
            nh+=1;seen.add(x);gaph+=check_h(m,x,tab[x])
        else:gap0+=triple(m,x)
    assert seen==set(tab)
    for x,(o,k,d) in tab.items():allrows.append(f'{m}:{x}:{int(o)}:{k}:{d}')
    print(m,n,nh,gap0,gaph,flush=True)

```

The output rows equal the census table in column order. All certificate rows must be used, or the replay halts with a failed assertion.
