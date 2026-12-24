# Modulo 17 configuration-LP floor equality through thirteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite extension, no global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most thirteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum.

Earlier papers established the structural theorem through six entries and exact finite extensions through nine and eleven entries. This paper certifies the new lengths twelve and thirteen. No claim is made about length fourteen or greater.

## Reduction

An atom is a primitive nonempty balanced multiset. The configuration LP has nonnegative real atom coefficients, exact coordinatewise reproduction of the target, and objective equal to the sum of coefficients. Every balanced multiset partitions into atoms, and the finite atom catalog has length bound 17 by distinct partial sums.

Remove zeros (which obligatorily occur as singleton atoms) and all possible distinct inverse pairs. This decreases both optima by exactly the number of extracted groups. For a pair P={r,−r}, choose an optimum maximizing its count or coefficient. If below min(x_r,x_{−r}), distinct atoms other than P contain r and −r separately; exchange them for P plus an atom partition of their nonempty balanced remainder. The exchange preserves constraints, cannot decrease objective and increases the pair coefficient, a contradiction. For the LP exchange a small common positive amount of the two atoms. Restriction of the saturated optimum and extension by the removed pairs establish exact additivity. There is no nonzero self-inverse residue modulo 17.

The remaining balanced target has no zero or opposite pair, and all usable atoms have length at least three. Thus at lengths twelve and thirteen L≤n/3<5. If I=4 floor equality is automatic; if I≤3 it suffices to certify a dual cost strictly below I+1.

Multiplication by any nonzero residue is a unit automorphism. It preserves balanced partitions and configuration LP constraints, so sorted target representatives under all sixteen units suffice. Dual catalogs can also be normalized under the unit action on the target support, independently of its multiplicities.

## Rational dual criterion and catalog compression

A price vector y on a support S is a feasible configuration-LP dual if every atom supported on S has y-weight at least one. We certify this by checking:
- each coordinate y_r≥1/8;
- every balanced multiset of lengths three to seven on S has y-weight at least one.

All longer atoms then automatically have weight at least one. There are no usable atoms of lengths one or two. Consequently the price cost y·X bounds the entire configuration LP optimum, not just a short-atom restriction.

The discovery procedure enumerated canonical targets by direct inverse-pair support selection, orientation, and positive multiplicity compositions. It computed integer optima by memoized multiset recursion and used numerical LP only to propose rational prices. All candidate prices and costs were independently checked as exact fractions. The resulting certificate rows were compressed: normalize their support under all units, deduplicate price vectors, and retain a finite subcatalog covering every required target. The resulting catalog contains **1,013 rational vectors on 409 support orbits** rather than a separate row for all 14,675 required targets.

The verifier proves validity without trusting the numerical solver, the integer optima used in discovery, or the coverage algorithm. It checks every catalog vector against every relevant short balanced multiset, enumerates all reduced targets through an independent sorted-prefix recursion with inverse exclusion, computes the integer optimum on indexed masks, normalizes the support, and directly finds an exact rational cost below the relevant threshold.

## Complete census

| Reduced length | Balanced opposite-free multisets | Target unit orbits | I=1 | I=2 | I=3 | I=4 | Targets requiring dual |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | 128,704 | 8,044 | 7 | 776 | 5,971 | 1,290 | 6,754 |
| 13 | 219,536 | 13,721 | 5 | 645 | 7,271 | 5,800 | 7,921 |

The original per-target rational dual rows have maximum costs at length twelve of 5/3, 11/4, 19/5 for I=1,2,3 respectively; at length thirteen they have maxima 7/4, 41/16, 23/6 respectively. All are strictly below the respective thresholds. The compressed replay below independently finds a covering price for every target, and reports its own maximum costs, which need not equal the uncompressed maxima.

## Standalone exact replay

The compressed certificate table has uncompressed SHA-256 32d545d6fb7181e7b4ce63d7775986c84bdb751d9c90ef29f75364e11b9b9009. This verifier uses only the Python standard library. All rational checking of atom inequalities is performed by clearing denominators and using integer comparisons.

```python
from itertools import combinations_with_replacement as cwr
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
from pathlib import Path
m=17
def canonical(x):return min(tuple(sorted(a*r%m for r in x)) for a in range(1,m))
def reduced(n):
    # independently enumerate sorted residue prefixes, prohibiting inverse pairs as added.
    def walk(p,total,used,last):
        if len(p)==n-1:
            r=(-total)%m
            if r>=last and not (used>>(m-r)&1):
                yield p+(r,)
            return
        for r in range(last,m):
            if used>>(m-r)&1:continue
            yield from walk(p+(r,),total+r,used|1<<r,r)
    yield from walk((),0,0,1)
def integer(x):
    n=len(x);M=(1<<n)-1
    sm=bytearray(M+1)
    byfirst=[[] for _ in x]
    for q in range(1,M+1):
        b=q&-q;i=b.bit_length()-1
        sm[q]=(sm[q-b]+x[i])%m
        if sm[q]==0:byfirst[i].append(q)
    for rows in byfirst:rows.sort(key=int.bit_count)
    @lru_cache(None)
    def f(q):
        if not q:return 0
        assert sm[q]==0
        lim=q.bit_count()//3
        if lim==1:return 1
        b=q&-q;i=b.bit_length()-1
        best=1
        for t in byfirst[i]:
            if t.bit_count()>q.bit_count()-3:break
            if t&q==t:
                best=max(best,1+f(q^t))
                if best==lim:return best
        return best
    return f(M)
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
import base64,zlib,hashlib
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="32d545d6fb7181e7b4ce63d7775986c84bdb751d9c90ef29f75364e11b9b9009"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for a in columns(S):assert sum(u*v for u,v in zip(Y,a))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==409 and sum(map(len,catalog.values()))==1013
used=set()
for n in (12,13):
    tc=0;nc=0;hist={};need=0;maxcost={}
    for x in reduced(n):
        tc+=1
        if x!=canonical(x):continue
        nc+=1;I=integer(x);hist[I]=hist.get(I,0)+1
        if I==n//3:continue
        need+=1
        S=tuple(sorted(set(x)))
        a=min(range(1,17),key=lambda a:tuple(sorted(a*r%17 for r in S)))
        SB=sorted((a*r%17,x.count(r)) for r in S)
        S=tuple(r for r,c in SB);b=tuple(c for r,c in SB)
        used.add(S)
        cost=min(F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog[S])
        assert cost<I+1
        maxcost[I]=max(maxcost.get(I,F(0)),cost)
    print(n,tc,nc,sorted(hist.items()),need,sorted(maxcost.items()),flush=True)
assert used==set(catalog)
print("all 1013 dual rows validated; every required target covered")
```

The two census rows must match the table, every needed target must have exact dual cost below its integer optimum plus one, and every catalog support must be encountered. The replay then prints its final successful validation line. This completes the finite length-thirteen theorem; the unrestricted modulus-17 equality question remains open.
