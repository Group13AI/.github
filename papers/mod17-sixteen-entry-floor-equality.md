# Modulo 17 configuration-LP floor equality through sixteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension with ordinary-sum duals and an independent count-vector replay. No global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most sixteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify lengths through fifteen. This paper completes length sixteen only; the unrestricted modulus-17 question remains open.

## Reduction and two types of exact dual

Atoms are primitive nonempty balanced multisets. The configuration LP maximizes a sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target. Every balanced multiset partitions into atoms.

Remove zero singletons and all distinct opposite pairs. Both optima decrease by exactly the number extracted. Zero singletons are forced. For a pair P={r,−r}, choose an optimum maximizing its count or coefficient. If it is below min(x_r,x_{−r}), distinct atoms other than P contain those two residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder. This preserves multiplicity constraints, cannot decrease objective and increases pair count. For the real LP exchange a common sufficiently small positive coefficient of the two atoms. Restriction of the saturated optimum and extension by the removed pairs give exact additivity. There is no nonzero self-inverse residue modulo 17.

Thus only balanced opposite-free multisets of length sixteen need examination. Every usable atom has length at least three, so L≤16/3<6. Any partition into five balanced groups proves immediate floor equality. Otherwise an exact feasible dual with cost below I+1 suffices.

We use two types of exact price vectors:
1. Catalog rows have rational coordinates at least 1/8. Each balanced multiset of lengths three through seven on the support is checked to have price at least one; every longer atom satisfies this automatically. No atom of length one or two is usable. These are full configuration LP duals.
2. For any unit a modulo 17, the ordinary-sum price of a nonzero residue r is its positive representative (ar mod 17)/17. Every atom has transformed ordinary positive integer sum a multiple of 17 and hence at least 17, so this is dual feasible. The target cost is the ordinary transformed sum divided by 17, an integer on a balanced target. Minimize over all sixteen units. This analytical family covers many targets without numerical LP or stored rows.

In particular, the reduced target with fifteen copies of 1 and one copy of 2 has ordinary sum 17 and hence exact LP value one (it is nonempty balanced). A discovery system artificially constraining dual coordinates to be at least 1/8 cannot certify it at cost below two; the ordinary-sum dual resolves it without any numerical optimization. The exact theorem uses both types of valid prices, not an assumption that one constrained dual family always suffices.

## Support-first quotient and independent integer check

Every nonidentity unit modulo 17 has a power −1, which is also checked directly by modular powers in the replay. An opposite-free nonempty support cannot be invariant under a nonidentity unit, because invariance under negation would follow. Every support orbit therefore has size sixteen. Each of the eight inverse pairs can be absent or retain one of two orientations; there are (3^8−1)/16=410 canonical nonempty support orbits.

Enumerate a canonical support first and then all positive multiplicity compositions of sixteen on that support; retain those with modular sum zero. Since its stabilizer is trivial, each target orbit appears exactly once.

For each such target X, compute the minimum cost c of the length bound 16/3, the sixteen analytical ordinary-sum duals, and every stored valid price row on that support. Set K=floor(c). The verifier independently finds a partition into K nonempty balanced groups using recursion on bounded residue count vectors. It chooses the first positive coordinate, enumerates every possible balanced group that uses at least one copy there and leaves enough entries for the other groups, subtracts it and recurses. If K groups are found, I≥K while dual feasibility or the length bound gives floor(L)≤K, so I=floor(L)=K exactly.

This replay differs from discovery, which reused prior price catalogs, proposed additional prices using numerical LP only where necessary, and found partitions on indexed masks rather than residue count vectors.

## Exact census and compact certificates

There are 891,664 actual reduced balanced opposite-free targets, in 55,729 multiset unit orbits.

| Exact I | Unit-orbit representatives |
|---:|---:|
| 1 | 1 |
| 2 | 352 |
| 3 | 6,732 |
| 4 | 30,936 |
| 5 | 17,708 |

Among the 38,021 targets needing a price below the next integer threshold, 29,299 are covered by the analytical ordinary-sum dual family. The remaining 8,722 are covered by a catalog of 713 rational rows on 282 normalized support orbits. The replay checks every row and every needed target. Its maximum feasible price costs by I=1,2,3,4 respectively are 1, 31/12, 543/136, and 999/200, all strictly below I+1.

This exact result is not dependent on numerical solver precision or a complete atom catalog: all stored short-atom inequalities and integer partition witnesses are independently validated, and the longer-atom constraints are implied by the per-coordinate lower bound.

## Standalone exact replay

The compressed table's uncompressed SHA-256 is b9576131c3513978b10259b13a39633a096135524b07a7997d68eb1aa8233318. This verifier uses only the Python standard library.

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
D8Rf64nEFCsjIjW1jC77BwgefjJz6u//AbY9Yz0="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="b9576131c3513978b10259b13a39633a096135524b07a7997d68eb1aa8233318"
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
assert len(catalog)==282 and sum(map(len,catalog.values()))==713
verify(16,catalog)
print("all 713 rational rows, ordinary-sum duals and integer partitions validated")
```

Expected output:
```text
16 891664 55729 [(1, 1), (2, 352), (3, 6732), (4, 30936), (5, 17708)] 38021 29299 8722 [(1, Fraction(1, 1)), (2, Fraction(31, 12)), (3, Fraction(543, 136)), (4, Fraction(999, 200))]
all 713 rational rows, ordinary-sum duals and integer partitions validated
```

The support quotient, rational dual checks and exact lower partitions together complete the finite length-sixteen theorem.
