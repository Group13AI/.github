# Modulo 17 configuration-LP floor equality through seventeen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension; no global or external priority claim.

## Theorem

For every balanced multiset modulo 17 of total length at most seventeen, the integer zero-sum partition optimum I equals floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify lengths through sixteen. This paper completes length seventeen only; no claim is made about longer targets or the unrestricted modulus-17 question.

## Reduction and dual bounds

Atoms are primitive nonempty balanced multisets. Every balanced multiset partitions into atoms. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact reproduction of target residue multiplicities.

Remove zero singletons and distinct opposite pairs. This decreases both optima by exactly the number removed. Zero singletons are forced. For an opposite pair P={r,−r}, choose an optimum maximizing its coefficient; if below min(x_r,x_{−r}), two distinct other atoms contain those residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder. The exchange preserves coordinate equations, cannot decrease objective, and increases pair count. For the LP exchange a common sufficiently small positive amount of the two atoms. Restricting the saturated optimum and extending arbitrary residual solutions proves exact additivity. There is no nonzero self-inverse residue modulo 17.

Thus the new cases are balanced opposite-free targets of length seventeen. Every usable atom has length at least three, hence L≤17/3<6. A five-group integer partition proves immediate equality; otherwise a feasible exact dual with cost below I+1 suffices.

Two dual families are used:
- Stored rational price rows on normalized supports have every coordinate at least 1/8 and are checked on every balanced multiset of lengths three to seven. Every longer atom automatically has weight at least one, and no shorter atom is usable.
- For every unit a, price a nonzero residue r by its positive representative (ar mod 17)/17. Any supported atom has transformed ordinary sum a positive multiple of 17, so this price is dual feasible. The transformed target sum divided by 17 is an integer on a balanced target. The minimum of the sixteen such costs is an exact analytical bound independent of stored rows.

For any target, let c be the minimum of the length bound, the analytical dual costs and all applicable stored rational price costs. If there is an integer partition into K=floor(c) balanced nonempty groups, then I≥K while floor(L)≤K, proving exact equality and the integer optimum simultaneously.

## Support-first enumeration and independent lower certificates

Every nonidentity unit modulo 17 has a power equal to −1. Hence an opposite-free nonempty support has trivial stabilizer under the unit group: otherwise invariance under negation follows. Each support orbit has size sixteen. The eight inverse pairs give (3^8−1)/16=410 canonical nonempty opposite-free support orbits.

Enumerating canonical supports first and their positive multiplicity compositions of seventeen, retaining those with modular sum zero, consequently enumerates each multiset orbit exactly once. No multiplicity vectors on a canonical support are identified, since the support stabilizer is trivial.

For every target the replay computes c and independently finds a K-group integer partition by recursion on residue count vectors. It enumerates a nonempty balanced group containing the first positive coordinate, bounded coordinatewise by the remaining target and leaving enough entries for all subsequent groups, then subtracts it and recurses. The actual partition count is certified by the coincident integer lower witness and rational floor upper bound; no numerical or unverified maximality assertion is used.

Discovery reused prior price catalogs and analytical ordinary-sum duals, proposed new exact rational rows from numerical LP only when a lower partition was not found, and used indexed combination partition recursion. The replay instead searches bounded count vectors and independently validates the entire compact catalog.

## Exact census

There are 1,347,088 reduced balanced opposite-free targets, in 84,193 multiset unit orbits.

| Exact integer optimum I | Unit orbits |
|---:|---:|
| 1 | 1 |
| 2 | 277 |
| 3 | 6,146 |
| 4 | 34,343 |
| 5 | 43,426 |

Of the 40,767 targets needing a price below I+1, 32,907 are covered by analytical ordinary-sum duals and the remaining 7,860 by 721 exact rational catalog rows across 290 normalized supports. Discovery required only 104 additional candidate price vectors beyond the prior catalogs. The independently replayed maximum costs for I=1,2,3,4 respectively are 1, 207/80, 319/80, 719/144, all strictly below their thresholds.

All certificate rows and all target partition lower witnesses are checked, with no numerical solver necessary to replay the theorem.

## Standalone exact replay

The compressed certificate table's uncompressed SHA-256 is cdd12e51ae6167b4a4f79789b870ba1fcc5d9a27046dee44418e3c97a6fd8bdf. This verifier uses the Python standard library only; short-atom inequalities are checked by clearing denominators and using integers.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
m=17
def canonical_support(S):return min(tuple(sorted(a*r%m for r in S)) for a in range(1,m))
def supports():
    seen=set()
    for choices in product((0,1,-1),repeat=8):
        S=tuple(sorted((i+1 if t==1 else m-i-1) for i,t in enumerate(choices) if t))
        if S:seen.add(canonical_support(S))
    assert len(seen)==410
    assert all(any(pow(a,k,m)==m-1 for k in range(1,m)) for a in range(2,m))
    return sorted(seen)
def comps(n,k):
    if k==1:
        if n>0:yield (n,)
        return
    for i in range(1,n-k+2):
        for t in comps(n-i,k-1):yield (i,)+t
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
def ordinary(S,b):
    return min(sum((a*r%m)*c for r,c in zip(S,b))//m for a in range(1,m))
def lower_partitioner(S):
    @lru_cache(None)
    def can(b,k):
        if k==1:return sum(b)>0 and sum(r*c for r,c in zip(S,b))%m==0
        N=sum(b);L=N-3*(k-1)
        if L<3:return False
        first=next(i for i,c in enumerate(b) if c)
        def groups(j,remaining,weighted,a):
            if j==len(S):
                if remaining==0 and weighted%m==0:yield a
                return
            lo=1 if j==first else 0
            for v in range(lo,min(b[j],remaining)+1):
                yield from groups(j+1,remaining-v,weighted+v*S[j],a+(v,))
        for length in range(3,L+1):
            for a in groups(0,length,0,()):
                if can(tuple(v-u for v,u in zip(b,a)),k-1):return True
        return False
    return can
def verify(n,catalog):
    hist={};need=0;analytic=0;priced=0;maxcost={};used=set();orbits=0
    for S in supports():
        can=lower_partitioner(S)
        for b in comps(n,len(S)):
            if sum(r*c for r,c in zip(S,b))%m:continue
            orbits+=1
            h=ordinary(S,b)
            cost=min([F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog.get(S,[])]+[F(n,3),F(h)])
            K=cost.numerator//cost.denominator
            assert 1<=K<=n//3
            assert can(b,K),(S,b,K,cost)
            hist[K]=hist.get(K,0)+1
            if K<n//3:
                need+=1
                if h==K:analytic+=1
                else:priced+=1;used.add(S)
                maxcost[K]=max(maxcost.get(K,F(0)),cost)
    assert used==set(catalog)
    print(n,16*orbits,orbits,sorted(hist.items()),need,analytic,priced,sorted(maxcost.items()),flush=True)
import base64,zlib,hashlib
B64="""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
LgtEtud/LRj8XQ=="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="cdd12e51ae6167b4a4f79789b870ba1fcc5d9a27046dee44418e3c97a6fd8bdf"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical_support(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for col in columns(S):assert sum(u*v for u,v in zip(Y,col))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==290 and sum(map(len,catalog.values()))==721
verify(17,catalog)
print("all 721 rational rows, ordinary-sum duals and integer partitions validated")
```

Expected output:
```text
17 1347088 84193 [(1, 1), (2, 277), (3, 6146), (4, 34343), (5, 43426)] 40767 32907 7860 [(1, Fraction(1, 1)), (2, Fraction(207, 80)), (3, Fraction(319, 80)), (4, Fraction(719, 144))]
all 721 rational rows, ordinary-sum duals and integer partitions validated
```

The support quotient, exact dual feasibility and independent integer partitions prove the finite length-seventeen theorem.
