# Modulo 17 configuration-LP floor equality through nine entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite certificate, not a claim of external priority or global modulus-17 equality.

## Theorem

For every balanced multiset modulo 17 of length at most nine, its integer zero-sum partition optimum equals the floor of its real primitive-zero-sum configuration LP optimum.

The preceding structural paper proves this up to length six without enumeration. This paper extends it by exact rational certificate checks for lengths seven, eight and nine. The global question for larger lengths is not settled here.

## Reduction and classification

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. The configuration LP maximizes the sum of its nonnegative atom coefficients subject to reproducing every residue multiplicity of the target. In modulus 17, remove zero singletons and every possible inverse pair. These extractions preserve both optima additively: in either optimum maximizing a pair's coefficient, two atoms containing the opposite residues separately can be exchanged for the pair and a partition of their nonempty balanced remainder, with objective nondecreasing. The LP exchange acts on a common positive coefficient of each atom. This proves saturation of each inverse-pair coefficient; restriction and extension establish additive equality. Zero singletons are forced. No nonzero self-inverse residue exists in modulus 17.

The remaining balanced multiset X has no zeros or inverse pairs. No usable atom can use absent residues and all usable atoms have length at least three, so L(X) ≤ |X|/3. Only the following cases can yield a floor gap.

1. For lengths seven and eight, if I(X)≥2 then L(X)<3 precludes a gap. Otherwise X is primitive and a feasible rational dual with cost less than two proves no gap.
2. For length nine, a primitive X again requires a dual cost below two. If I(X)=2, then a floor gap can occur only if L(X)=3; equality in the length bound forces every used atom to be a triple. Thus absence of a fractional triple cover proves L(X)<3. If I(X)=3 no gap is possible.

Multiplication by each nonzero residue is a group automorphism, so both optima and primitivity are invariant under all sixteen unit actions. We check canonical lexicographic representatives (sorted residue sequences).

## Rational certificates

For every primitive representative of lengths seven to nine the table provides one rational dual vector y on its support. The verifier checks every coordinate y_r≥1/7 and every balanced multiset of length 3 to 6 on the support has weight at least one. Every longer atom automatically has weight at least one. No atoms of length one or two are usable. Hence y is dual feasible for the entire configuration LP, regardless of which length of atom is chosen. The checked cost y·X is below two.

For each length-nine canonical representative without an integer partition into three triples, a separate table supplies a rational vector d with d·T≥0 for every balanced triple T on the support and d·X<0. If a fractional triple cover existed, nonnegative combination of these inequalities would give d·X≥0, impossible. This is an exact separation certificate. For representatives with a triple partition, the verifier directly finds that partition.

Discovery used numerical linear programming only to propose certificates. The theorem relies on neither numerical feasibility tolerance nor the completeness of a numerical solver: the entire discrete domain, all stored rational coefficients, all applicable short-atom constraints, and the separation inequalities are replayed exactly below.

## Counts

| Reduced length | All balanced opposite-free multisets | Primitive | Primitive unit orbits | Maximum certified primitive dual cost |
|---:|---:|---:|---:|---:|
| 7 | 4,080 | 736 | 46 | 7/4 |
| 8 | 9,312 | 496 | 31 | 45/28 |
| 9 | 19,504 | 352 | 22 | 57/35 |

At length nine there are 1,219 unit-orbit representatives: 301 admit an integer partition into three triples, and the remaining 918 have exact separating vectors. The 99 primitive dual rows and 918 triple separation rows are all checked and used. The complete primitive and triple conditions together cover every reduced length-nine case, including integer optimum one or two.

## Replay

The following self-contained standard-library Python verifier decodes a compressed textual table of rational certificates. The uncompressed SHA-256 is bbe157876e1033e28ea6b5cd4a25a759b858578607f90fa23dc00a9357bd2066. It enumerates every sorted balanced opposite-free multiset by enumerating the first n−1 sorted entries and solving the final residue congruence; primitivity and triple partitions are checked on indexed positions, not inferred from a numerical solver.

```python
import base64,zlib,hashlib
from itertools import combinations_with_replacement as cwr,combinations
from fractions import Fraction as F
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="bbe157876e1033e28ea6b5cd4a25a759b858578607f90fa23dc00a9357bd2066"
P={}; D={}
for line in raw.decode().splitlines():
    kind,xx,yy=line.split(':')
    x=tuple(map(int,xx.split(',')))
    y=tuple(map(F,yy.split(',')))
    T=P if kind=='P' else D
    assert x not in T
    T[x]=y

m=17
def canonical(x):
    return min(tuple(sorted(a*r%m for r in x)) for a in range(1,m))
def reduced(n):
    for prefix in cwr(range(1,m),n-1):
        r=(-sum(prefix))%m
        if r<prefix[-1]:continue
        x=prefix+(r,)
        S=set(x)
        if S & {m-a for a in S}:continue
        yield x
def primitive(x):
    return all(sum(a for i,a in enumerate(x) if mask>>i&1)%m
               for mask in range(1,(1<<len(x))-1))
def triplepartition(x):
    N=set(range(9))
    for p in combinations(range(1,9),2):
        A=(0,)+p
        if sum(x[i] for i in A)%m:continue
        B=sorted(N-set(A))
        for q in combinations(B[1:],2):
            if (x[B[0]]+sum(x[i] for i in q))%m==0:return True
    return False
def score(y,S,x):
    return sum(a*x.count(r) for a,r in zip(y,S))
seenP=set();seenD=set()
for n in (7,8,9):
    total=0;np=0;sc=F(0);orb=0;tp=0;df=0
    for x in reduced(n):
        total+=1
        isp=primitive(x)
        if isp:np+=1
        if x!=canonical(x):continue
        S=tuple(sorted(set(x)))
        if isp:
            orb+=1;seenP.add(x);y=P[x]
            assert len(y)==len(S) and min(y)>=F(1,7)
            for k in range(3,7):
                for t in cwr(S,k):
                    if sum(t)%17==0:assert score(y,S,t)>=1
            c=score(y,S,x)
            assert c<2
            sc=max(sc,c)
        if n==9:
            if triplepartition(x):tp+=1
            else:
                df+=1;seenD.add(x);y=D[x]
                assert len(y)==len(S) and score(y,S,x)<0
                for t in cwr(S,3):
                    if sum(t)%17==0:assert score(y,S,t)>=0
    print(n,total,np,orb,sc,tp,df)
assert seenP==set(P) and seenD==set(D)
print("all certificate rows used; floor equality through length nine")
```

Expected output:

```text
7 4080 736 46 7/4 0 0
8 9312 496 31 45/28 0 0
9 19504 352 22 57/35 301 918
all certificate rows used; floor equality through length nine
```
