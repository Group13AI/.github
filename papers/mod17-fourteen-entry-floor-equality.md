# Modulo 17 configuration-LP floor equality through fourteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension; no global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most fourteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers prove lengths up to thirteen. This paper certifies length fourteen only; no assertion is made about length fifteen or greater.

## Reduction and rational certificate

An atom is a primitive nonempty balanced multiset. The configuration LP maximizes a sum of nonnegative atom coefficients subject to exact reproduction of each target residue count.

Remove zero singletons and all possible distinct inverse pairs; both optima decrease by exactly the number removed. Zero singletons are forced. For a pair P={r,−r}, in an optimum maximizing its count or coefficient, failure to reach min(x_r,x_{−r}) leaves distinct other atoms containing the two opposite residues separately. Exchange them for the pair and an atom partition of their nonempty balanced remainder, preserving feasibility, not decreasing objective, and increasing pair count. In the real LP exchange a common sufficiently small positive coefficient of the two atoms. Restriction of a saturated optimum and extension by removed pairs give exact additivity. There is no nonzero self-inverse residue modulo 17.

Only the remaining balanced opposite-free multiset of length fourteen is new. Every usable atom has length≥3, so L≤14/3<5. If I=4, floor equality is immediate. Otherwise a rational dual price vector of cost below I+1 suffices.

The supplied catalog rows are nonnegative rational price vectors on supports. The verifier checks each coordinate price≥1/8 and every balanced multiset of lengths 3 through 7 on the support has price≥1. All longer atoms automatically have price≥1, so each row is feasible for the full configuration LP, not just a short restriction. No atom of length one or two can use the reduced support.

Multiplication by a nonzero residue is a group automorphism and preserves both optima. We canonicalize target multisets under the sixteen unit actions and normalize dual supports separately.

## Exact census

There are 361,216 reduced balanced opposite-free multisets of length fourteen, in 22,576 unit orbits. The integer optimum counts are:

| Integer optimum | Unit orbits |
|---:|---:|
| 1 | 3 |
| 2 | 539 |
| 3 | 7,515 |
| 4 | 14,519 |

The first three classes, totaling 8,057 canonical targets, require exact dual certificates. Candidate discovery generated one rational feasible dual per target; maximum costs within I=1,2,3 were respectively 59/32, 37/14, and 23/6, strictly below I+1. The final compact catalog retains 951 rational rows on 405 support orbits. All required targets have a covered price of cost below their threshold.

Discovery used an independent direct support/orientation/count enumeration and numerical LP to propose the rational prices; neither numerical precision nor completeness is trusted in the proof. The replay below checks every catalog row exactly, enumerates the entire discrete target domain via a sorted-prefix inverse-excluding recursion, recomputes integer optima using indexed subset masks, and directly finds a covering rational price for every needed target. This independently verifies all cases and uses only the Python standard library.

## Standalone exact replay

The compressed certificate table's uncompressed SHA-256 is d427d10695e365459a7c0b9e2eac4ace2f42286c88b70067123114ad668a7dc2. All short-atom inequalities are checked using cleared-denominator integer comparisons.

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
assert hashlib.sha256(raw).hexdigest()=="d427d10695e365459a7c0b9e2eac4ace2f42286c88b70067123114ad668a7dc2"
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
assert len(catalog)==405 and sum(map(len,catalog.values()))==951
used=set()
for n in (14,):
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
print("all 951 dual rows validated; every required target covered")
```

The output census must match the table above and the verifier must complete its final validation line. The global modulus-17 floor equality question remains open.
