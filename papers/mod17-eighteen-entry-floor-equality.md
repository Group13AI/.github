# Modulo 17 configuration-LP floor equality through eighteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension; no global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most eighteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify all lengths through seventeen. This paper completes length eighteen only; the unrestricted modulus-17 question remains open.

## Reduction and dual bounds

Atoms are primitive nonempty balanced multisets. Every balanced multiset partitions into atoms. The configuration LP maximizes the sum of nonnegative atom coefficients under exact reproduction of target residue counts.

Remove zeros and distinct opposite pairs. This decreases both integer and real optima by precisely the number of groups removed. Zero singletons are forced. For an inverse pair P={r,−r}, choose an optimum maximizing its coefficient. If below min(x_r,x_{−r}), two distinct other atoms contain those residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder, preserving feasibility and not reducing objective while increasing the pair coefficient. For the LP exchange a sufficiently small common positive coefficient. Restriction of a saturated optimum and extension by removed pairs establish exact additivity. There is no nonzero self-inverse residue modulo 17.

Thus the only new cases are balanced opposite-free targets of length eighteen. Every usable atom has length at least three, so L≤6. An integer partition into six triples establishes immediate equality. Otherwise an exact feasible dual with cost below I+1 is sufficient.

Two dual families are used:
- stored rational prices with each coordinate at least 1/8 and weight at least one on every balanced multiset of lengths three through seven on the support; all longer atoms automatically cost at least one;
- for every unit a modulo 17, the analytical ordinary-sum price (ar mod 17)/17 on nonzero residue r. Every transformed atom has ordinary positive sum at least 17, so this is feasible. Its balanced-target cost is integral.

For any target take the minimum c of the length bound 6, every applicable ordinary-sum dual and every applicable stored rational price. An integer partition into K=floor(c) groups gives I≥K while dual feasibility and the length bound give floor(L)≤K, certifying exact equality.

## Support-first quotient and independent exact replay

Every nonidentity unit modulo 17 has a power equal to −1. Therefore a nonempty opposite-free support has trivial unit stabilizer, since invariance under a nonidentity unit would imply invariance under negation. There are precisely (3^8−1)/16=410 canonical nonempty opposite-free support orbits (one orientation or absence for each inverse pair).

Enumerate canonical supports first, then all positive multiplicity compositions of eighteen subject to target balance. This enumerates each reduced target unit orbit exactly once. For every target, the verifier computes the exact dual floor K and independently finds K balanced groups using bounded residue-count recursion (choose a group containing the first positive residue coordinate, subtract it, recurse). Thus each integer lower witness meets its own exact LP floor upper bound.

Discovery used indexed combination partition recursion and prior rational catalogs, proposing additional numerical LP prices only where necessary. The replay uses count-vector recursion instead, checks every stored rational vector exactly, and does not rely on discovery integer optima or numerical solver precision.

## Exact census

There are 1,990,000 actual reduced balanced opposite-free targets, in 124,375 multiset unit orbits.

| Exact I | Unit orbits |
|---:|---:|
| 2 | 221 |
| 3 | 5,460 |
| 4 | 35,659 |
| 5 | 72,050 |
| 6 | 10,985 |

There are no primitive length-eighteen targets, since every atom modulo 17 has length at most 17 by distinct partial sums.

Of the 113,390 targets needing a certificate below the next integer threshold, 85,216 are covered by analytical ordinary-sum duals and the remaining 28,174 by a compact catalog of 875 rational vectors over 295 normalized supports. Discovery required only 131 additional price vectors beyond the prior catalogs. The independently replayed maximum costs for I=2,3,4,5 respectively are 2, 319/80, 719/144, 815/136, each strictly below I+1.

## Standalone exact replay

The compressed certificate table's uncompressed SHA-256 is b1bdca727c136577267e4488c1175923cab6f82724ee94b768a6f6ec64ef385f. The verifier uses only the Python standard library. Every catalog row is checked exactly, clearing rational denominators in short-atom inequalities, and every required target is given a count-vector integer partition matching its certified floor upper bound.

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
yKMbf2ijmi1anp+2h63O/wHD4/Gc"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="b1bdca727c136577267e4488c1175923cab6f82724ee94b768a6f6ec64ef385f"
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
assert len(catalog)==295 and sum(map(len,catalog.values()))==875
verify(18,catalog)
print("all 875 rational rows, ordinary-sum duals and integer partitions validated")
```

Expected output:
```text
18 1990000 124375 [(2, 221), (3, 5460), (4, 35659), (5, 72050), (6, 10985)] 113390 85216 28174 [(2, Fraction(2, 1)), (3, Fraction(319, 80)), (4, Fraction(719, 144)), (5, Fraction(815, 136))]
all 875 rational rows, ordinary-sum duals and integer partitions validated
```

This completes the finite theorem at length eighteen.
