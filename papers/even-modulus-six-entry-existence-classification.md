# Every even modulus at least sixteen has a six-entry configuration-LP floor gap

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural family and finite small-modulus exclusions. No external priority claim.

## Theorem

For an even cyclic modulus m≥2, there exists a balanced multiset of at most six entries with integer zero-sum partition optimum I strictly below the floor of its real primitive-zero-sum configuration LP optimum L **if and only if m≥16**. In every such modulus the minimum floor-gap length is six.

Together with the companion odd-modulus classification, the existence criterion for a length-six floor gap in any cyclic modulus is therefore: even m≥16, or odd m divisible by 33. This paper classifies existence and minimum length, not every individual even-modulus witness.

## 1. Universal five-entry exclusion and reduction

An atom is a nonempty zero-sum multiset without a proper nonempty zero-sum submultiset. Every balanced multiset partitions into atoms. The LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target. Atoms are finite in number (length at most m by distinct partial sums), and the LP feasible region is compact.

Remove all zero singletons and all ordinary opposite pairs of distinct nonzero residues. This decreases both optima by precisely the number removed. To see pair saturation, choose an optimum maximizing the number or coefficient of the pair. If below the coordinatewise minimum of the two target counts, two different other atoms must contain the two residues separately. Replace them by the pair and an atom partition of their nonempty balanced remainder. This preserves feasibility, cannot decrease objective, and increases the pair coefficient, a contradiction. For the LP exchange a sufficiently small positive common amount of both atoms; for the integer partition exchange one copy.

For h=m/2, the unique nonzero self-inverse residue, a similar exchange shows an integer optimum can include all floor(x_h/2) copies of {h,h}: if below that count, two other atoms must each contain one h, and their union minus the pair has a nonempty balanced remainder. In the LP an optimum maximizing its pair coefficient uses x_h/2 copies: if fewer, a positive coefficient of an atom A other than the pair contains exactly one h. Exchange 2δ of A for δ of the pair and δ times an atom partition of 2A−{h,h}. The objective cannot decrease and the pair coefficient increases. Removing floor(x_h/2) copies from each saturated optimum, and extending any residual optimum by the removed groups, proves additivity.

The reduced target has no zero or ordinary opposite pairs, and at most one h. Its usable atoms have length at least three apart from {h,h}, whose coefficient p is at most 1/2. Thus for a length-n reduced target, summing the coordinate equations gives n≥3L−p, and L≤(n+1/2)/3. For n≤5 this is less than two. A nonempty balanced target has I≥1, while empty targets have I=L=0. Therefore all original balanced targets of total length at most five are floor-exact.

If total length is six and a gap exists, extraction cannot have removed any group, since the residual would have length at most five. The target must itself be reduced, primitive and satisfy I=1 and 2≤L≤13/6<3. Hence it suffices to classify reduced primitive six-entry targets.

## 2. Uniform witness for every m=2h with h≥8

Define the indexed multiset
\[
X_h=\{1,h+1,2h-2,3,h+3,2h-6\}.
\]
All entries are nonzero residues strictly less than 2h and distinct from h. Its ordinary sum is 6h=3m. Repeated entries are permitted; for h=9 two of the displayed entries coincide.

We show that no nonempty proper indexed submultiset is balanced. Write each displayed entry as Ah+B, where the six offsets B are 1,1,−2,3,3,−6, and the corresponding A are 0,1,2,0,1,2. For any subset, its total offset B lies in [−8,8]. If h>8, balance modulo 2h forces B=0 and A even. The only zero-offset selections are empty, full, the first three displayed entries, or the last three displayed entries: selecting neither negative offset forces an empty selection; selecting −2 alone requires both offsets 1; selecting −6 alone requires both offsets 3; selecting both negative offsets requires all four positive offsets. Each of the two proper three-entry selections has A=3, which is odd, hence is not balanced.

For h=8, the additional offset possibilities B=8 and B=−8 arise only by selecting all four positive offsets or both negative offsets, respectively. Their A values are 2 and 4, respectively, and A+B/h=3 in both cases, odd. Neither is balanced. Thus X_h is primitive for every h≥8, and I(X_h)=1.

For each r in {1,h+1,3,h+3}, let T_r={r,r,−2r} with residues reduced modulo 2h. Each T_r is balanced. Its entries belong to the support of X_h, which has no zero or opposite pairs by primitivity. Every T_r is therefore itself primitive. For r=1 and r=h+1, the last residue is 2h−2; for r=3 and r=h+3, it is 2h−6. Hence
\[
\frac12(T_1+T_{h+1}+T_3+T_{h+3})=X_h.
\]
The total LP coefficient is two. All usable atoms have length at least three (there is no h in this target), so L(X_h)≤6/3=2. The witness has I=1 and L=2 exactly.

## 3. Small even moduli: exact bounded exclusion

For m in {2,4,6,8,10,12,14}, enumerate reduced primitive six-entry targets up to multiplication by the units modulo m. This is exhaustive: unit actions preserve both optima, and the reduction above eliminates all other cases.

There are two branches.

### Branch A: h absent

All usable atoms have length≥3, so an LP value at least two requires an exact fractional cover using triples only. By primitivity, no balanced triple can fit into X. In particular every usable triple must have a repeated residue. A triple is of the form {r,r,−2r} and is uniquely determined by its repeated residue, including the pure triple when 3r=0. No three-distinct triple is usable, since it would be a proper balanced submultiset.

On the support S, form a square matrix with column r equal to the multiplicity vector of this triple if it exists entirely on S; otherwise use the dummy column e_r. Every column is strictly diagonally dominant (diagonal two or three for a triple, one for a dummy; off-diagonal sum at most one), hence the matrix is invertible. Solve the exact rational equations against X. A fractional triple cover exists exactly when all coefficients are nonnegative and all dummy coefficients vanish. Indeed any genuine cover extends with zero dummies, while any solution satisfying these conditions is a genuine triple cover. This check is valid for every even modulus, not merely the bounded range.

### Branch B: h present

An LP optimum saturates the h-pair coefficient at 1/2, as shown above. Removing that coefficient leaves an ordinary target Y of length five, with no h or ordinary opposite pairs. The target Y need not be balanced, but its real configuration LP is feasible because each individual residue can be represented by a fractional pure-order atom. For a gap it would need L(Y)≥3/2.

For every canonical primitive target of this branch in the bounded small moduli, the certificate table below provides rational prices on its ordinary support. Each coordinate is at least 1/6, every balanced multiset of length three to five has price at least one, and the price of Y is strictly below 3/2. Every longer atom automatically has price at least one. Thus the prices are feasible duals for the entire ordinary configuration LP and imply L(X)=1/2+L(Y)<2.

### Exact census

| m | Reduced primitive unit-orbit representatives | With h | Gaps |
|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 |
| 8 | 2 | 0 | 0 |
| 10 | 8 | 3 | 0 |
| 12 | 23 | 3 | 0 |
| 14 | 41 | 11 | 0 |

The following self-contained replay enumerates supports by selecting inverse pairs and their orientations, then positive multiplicities summing to the target length. It independently checks primitivity using indexed subsets, solves the exact rational triple systems, and checks every supplied rational dual row and every relevant short balanced multiset. No numerical optimizer is used for verification. The final spot checks on the infinite witness family are supplementary; the algebraic proof above establishes all h≥8.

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

data="""10:(1, 1, 1, 1, 1, 5):0:5:['1/6']
10:(1, 1, 1, 5, 6, 6):0:5:['1/5', '1/5']
10:(1, 5, 6, 6, 6, 6):0:5:['1/5', '1/5']
12:(1, 1, 1, 1, 2, 6):0:5:['1/6', '1/6']
12:(1, 1, 1, 6, 7, 8):0:5:['1/6', '1/6', '1/3']
12:(1, 1, 2, 6, 7, 7):0:5:['1/6', '1/3', '1/6']
14:(1, 1, 1, 1, 3, 7):0:5:['1/6', '1/6']
14:(1, 1, 1, 2, 2, 7):0:5:['1/6', '1/6']
14:(1, 1, 1, 7, 8, 10):0:5:['1/6', '1/6', '5/12']
14:(1, 1, 1, 7, 9, 9):0:5:['1/6', '5/18']
14:(1, 1, 2, 7, 8, 9):0:5:['1/6', '5/18', '1/6', '5/18']
14:(1, 1, 3, 7, 8, 8):0:5:['1/6', '5/12', '1/6']
14:(1, 1, 4, 4, 7, 11):0:5:['5/18', '1/6', '1/6']
14:(1, 2, 2, 7, 8, 8):0:5:['1/6', '5/18', '1/6']
14:(1, 4, 4, 4, 7, 8):0:5:['5/18', '1/6', '5/18']
14:(1, 7, 8, 8, 8, 10):0:5:['1/6', '1/6', '5/12']
14:(1, 7, 12, 12, 12, 12):0:5:['5/12', '1/6']"""
def read_h(m):
    tab={}
    for line in data.splitlines():
        mm,s,o,k,d=line.split(':',4)
        if int(mm)==m:
            x=lit(s);assert x not in tab
            tab[x]=(bool(int(o)),int(k),lit(d))
    return tab
allrows=[]
for m in range(2,15,2):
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


for h in range(8,201):
    m=2*h
    X=(1,h+1,m-2,3,h+3,m-6)
    assert primitive(m,X)
    atoms=[(r,r,(-2*r)%m) for r in (1,h+1,3,h+3)]
    assert all(primitive(m,a) and sum(a)%m==0 for a in atoms)
    for r in set(X):
        assert sum(F(a.count(r),2) for a in atoms)==X.count(r)
print("exact small-modulus exclusion and witness spot checks passed")
```

The first seven output rows are the modulus, reduced primitive count, count with h, no-h gap count, and h-present gap count. They match the census above with both gap counts zero. This completes the theorem.
