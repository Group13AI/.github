# Modulo 17 configuration-LP floor equality through fifteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension with support-first replay, no global or external priority claim.

## Theorem

For every balanced multiset modulo 17 of total length at most fifteen, the maximum integer zero-sum partition count I equals floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify all lengths through fourteen. This paper completes length fifteen. The global modulus-17 floor equality question remains open.

## Exact reductions

An atom is a primitive nonempty balanced multiset. Every balanced multiset can be partitioned into atoms, and every atom has length at most 17 by distinct partial sums. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target.

Remove all zeros (forced singleton groups) and all distinct inverse pairs. Both optima decrease by precisely the number removed. In an optimum maximizing the coefficient of an inverse pair P={r,−r}, failure to reach min(x_r,x_{−r}) implies that distinct other atoms contain the two residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder. This preserves feasibility, cannot reduce objective and increases pair count. For the LP use a sufficiently small common positive amount of the two atoms. Restricting a saturated optimum and extending any residual solution proves exact additivity. No nonzero self-inverse residue occurs modulo 17.

Thus only balanced opposite-free nonzero multisets of length fifteen need examination. Every usable atom has length at least three, so L≤5. An integer partition into five triples proves immediate equality; otherwise an exact feasible rational dual with cost below I+1 certifies floor equality.

## Support-first orbit reduction

Every nonidentity unit modulo 17 has a positive power equal to −1. This follows from the cyclic unit group of order sixteen; the verifier also checks it directly by modular powers. A nonempty opposite-free support S cannot have a nonidentity unit stabilizer, since invariance under such a unit would imply invariance under negation, contradicting opposite-freeness.

There are eight inverse pairs. Each can be absent or contribute one of its two residues, so the number of nonempty opposite-free supports is 3^8−1=6,560. All unit orbits have size sixteen by the trivial stabilizer just proved. Thus there are precisely 410 canonical support representatives.

Choosing a canonical support first and then enumerating all positive multiplicities on that support produces exactly one representative of every reduced multiset unit orbit. This avoids canonicalizing every individual target. For any normalized support with fixed positive multiplicities, multiplication by a unit preserving that support is necessarily the identity, so no distinct multiplicities on that support are identified.

This orbit reduction is exact for all lengths, not peculiar to length fifteen.

## Dual certificate and independent lower witnesses

The price catalog is normalized by support under all units. Every rational price vector y is checked to satisfy:
- every coordinate y_r≥1/8;
- every balanced multiset of lengths three through seven on its support has weight at least one.

All longer atoms automatically weigh at least one, and no usable atom has length below three. Thus y is feasible for the complete configuration LP, and y·X is a valid upper bound.

For each canonical support and positive multiplicity target X, let c be the minimum of the length bound 5 and the costs of all valid catalog rows on that support. Set K=floor(c). The verifier directly searches for an indexed partition into exactly K nonempty balanced groups. It selects the first remaining index, enumerates candidate groups containing that index of length at least three and leaving enough entries for the other groups, tests the modular sum, and recursively partitions the complement. Equal indexed value patterns may be deduplicated, since their complements have identical multiplicities.

Once the verifier finds this K-group partition, I≥K; the exact dual or the length bound gives floor(L)≤K. Since I≤floor(L), this proves I=floor(L)=K. In particular the verifier need not trust numerical integer optimization or enumerate impossible larger partitions: the certified upper and independently found integer lower witnesses coincide at the floor.

## Complete census

There are 35,975 reduced multiset unit orbits, hence 575,600 actual reduced balanced opposite-free multisets. Their exact integer optimum histogram is:

| I | Canonical targets |
|---:|---:|
| 1 | 2 |
| 2 | 434 |
| 3 | 7,285 |
| 4 | 24,112 |
| 5 | 4,142 |

There are 31,833 targets needing a dual price below their next integer threshold. Discovery proposed one exact rational price per target, with maximum costs by I=1,2,3,4 respectively 19/10, 65/24, 15/4, 24/5, all strictly below I+1. The final compact catalog retains 1,358 rational vectors across 408 normalized supports. Support normalization and exact coverage compression produce a much smaller certificate without changing proof scope.

Discovery enumerated all inverse-pair support choices and canonicalized targets, computed integer optima using a separate memoized multiset recursion, and used numerical linear optimization only for candidate dual prices. The verifier below independently enumerates support orbits first, validates all rational price rows and short-atom conditions, and finds indexed integer partitions. No numerical optimization or discovery integer classification is trusted in the proof.

## Exact standalone replay

The compressed certificate table's uncompressed SHA-256 is 96ede15a14f369a4cff76ef3ff486079288f0d4fa61201423f986e0118123fd8. The verifier uses only the Python standard library; dual assertions use exact denominators and integer comparisons.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
m=17
def canonical_support(S):return min(tuple(sorted(a*r%m for r in S)) for a in range(1,m))
def supports():
    # each inverse pair is absent or oriented in one of two ways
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
def partition(x,K):
    # directly find an indexed balanced partition of the requested size;
    # the dual independently bounds any larger partition.
    n=len(x);M=(1<<n)-1
    @lru_cache(None)
    def can(q,k):
        if k==1:return q!=0 and sum(x[i] for i in range(n) if q>>i&1)%m==0
        if q.bit_count()<3*k:return False
        first=(q&-q).bit_length()-1
        R=[i for i in range(first+1,n) if q>>i&1]
        for length in range(3,q.bit_count()-3*(k-1)+1):
            used=set()
            for p in combinations(R,length-1):
                a=tuple(x[i] for i in p)
                if a in used:continue
                used.add(a) # equal indexed values yield identical residual multiset feasibility
                if (x[first]+sum(a))%m:continue
                mask=(1<<first)+sum(1<<i for i in p)
                if can(q^mask,k-1):return True
        return False
    return can(M,K)
def verify(n,catalog):
    hist={};need=0;maxcost={};used=set();orbits=0
    for S in supports():
        for b in comps(n,len(S)):
            if sum(r*c for r,c in zip(S,b))%m:continue
            orbits+=1
            x=tuple(r for r,c in zip(S,b) for _ in range(c))
            cost=min([F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog.get(S,[])]+[F(n,3)])
            K=cost.numerator//cost.denominator
            assert 1<=K<=n//3
            assert partition(x,K),(x,K,cost)
            hist[K]=hist.get(K,0)+1
            if K<n//3:
                need+=1;used.add(S)
                maxcost[K]=max(maxcost.get(K,F(0)),cost)
    assert used==set(catalog)
    print(n,16*orbits,orbits,sorted(hist.items()),need,sorted(maxcost.items()),flush=True)
import base64,zlib,hashlib
B64="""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
21xV7x10zb1NezW7W/wf8cicgw=="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="96ede15a14f369a4cff76ef3ff486079288f0d4fa61201423f986e0118123fd8"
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
assert len(catalog)==408 and sum(map(len,catalog.values()))==1358
verify(15,catalog)
print("all 1358 price rows validated and every integer optimum certified")
```

The printed histogram must equal the table above, every found partition must meet its own rational floor upper bound, and every catalog support must be encountered. A final validation line completes the proof of length fifteen.
