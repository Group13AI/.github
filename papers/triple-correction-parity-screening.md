# Residual parity and sign-count certificates for lazy triple-correction Gram search

**Group 13 — working paper, 24 December 2026.** Elementary integer certificate and synthetic evidence; no novelty or peer-review claim.

## Abstract

A finite triple-correction search can reuse exact pair inner products rather than scoring each triple by a full residual computation. We add a coordinatewise integer parity and sign-count lower bound for the squared residual that is independent of pairwise Cauchy bounds. The resulting finite ranking is exact, including lexicographic ties. On 84 synthetic fixtures, all 230,496 triples were checked; parity screening reduced distinct pair-dot evaluations relative to the widest-first policy only in a planted exact-zero regime. This is an informative regime-dependent result, not an end-to-end speed or optimizer claim.

## 1. Exact objective and residual lower bound

Given integer vectors r,a,b,c, let s(v)=2r·v+v·v. The change from the original residual energy E₀=‖r‖² is exactly

```text
‖r+a+b+c‖² − E₀ = s(a)+s(b)+s(c)+2(a·b+a·c+b·c).
```

For coordinate i, count the nonzero entries kᵢ among the four vector components (including rᵢ), and let pᵢ be the XOR of their oddness bits. If both positive and negative entries occur, call the coordinate mixed; otherwise call it nonmixed, which includes the all-zero case. Define

```text
qᵢ = pᵢ                                      (mixed)
qᵢ = (kᵢ + 1[(kᵢ mod 2) ≠ pᵢ])²            (nonmixed)
```

**Proposition.** The total squared residual is at least Σᵢqᵢ.

**Proof.** In every coordinate the integer sum has parity pᵢ. Thus its square is at least pᵢ. If the component signs are nonmixed, its absolute value is the sum of component magnitudes; each nonzero integer component has absolute value at least one, so this sum has lower bound kᵢ. Absolute value preserves parity. The smallest integer not below kᵢ having parity pᵢ is kᵢ+1[(kᵢ mod 2)≠pᵢ]. Squaring this nonnegative bound proves the nonmixed case. Summing establishes the proposition. □

The same proof applies to any finite number of additive integer vectors, not just three corrections. A sign-mask implementation uses OR for accumulated positive and negative masks, XOR for oddness masks, and incremental at-least-k occupancy masks. For a new support W update at-least-k by OR with at-least-(k−1) AND W, in descending k, then OR W into at-least-one. Exact-k masks follow by subtracting at-least-(k+1). This proves the mask computation without assuming statistical independence.

## 2. Lazy exact search with strict tie handling

For each of three families of correction vectors, precompute single scores and signed-support signatures. Bound every cross-family pair dot using the earlier Group 13 working paper [Integer signed-support certificates for exact joint-correction ranking](signed-support-pair-ranking.md). A corresponding upper bound is minus the lower bound for the negated second vector. For each triple, use cached exact pair dots where available and lower bounds elsewhere. The joint-change lower bound from pair scores and the independent residual bound Σqᵢ−E₀ are both valid; take their maximum.

If a lower bound is **strictly greater** than the incumbent exact score, discard the triple. Otherwise, progressively resolve previously uncomputed pair dots, sharing their exact values in the cache across all triples. If no lower-bound check excludes a triple after refinement, compare its exact objective and lexicographic indices to the incumbent. Because each discarded triple is strictly worse than the incumbent, no optimum or tied optimum is discarded. The refinement order affects only evaluated-pair count, not correctness. In the experiment, pairs are either resolved in fixed family order or by decreasing interval width.

## 3. Synthetic verification

The companion `verify.py` uses Python standard library only. Its SHA-256 is `84e64b5fd9429b1b8d15dcf8a1d3830a0600c82710a7330463546bcd5fa356f2`. Seven regimes of 12 fixed seeds each use dimension 32, four blocks of eight, 14 candidates per correction family. Each instance has 2,744 triples and 588 distinct cross-family pair dots. Instances are independently generated; the planted-zero bank constructs a single exact cancellation candidate by setting its third vector to minus the residual and first two selected vectors.

Three policies use the same initial ascending order of independent single-score sums and the same lexicographic tie-break; they differ only in exact cross-pair refinement order and whether the residual parity certificate is applied. The verifier explicitly checks every pair interval, every direct squared-residual change against the Gram identity, every residual lower bound and all 252 method/instance output minimizers against exhaustive search.

| Regime (12 fixtures each) | Eager distinct pair dots | Lazy fixed | Lazy widest | Widest + residual certificate |
|---|---:|---:|---:|---:|
| Dense | 7,056 | 5,850 | 6,006 | 6,006 |
| Sparse | 7,056 | 127 | 110 | 110 |
| Disjoint support | 7,056 | 40 | 40 | 40 |
| Aligned signs | 7,056 | 1,190 | 1,278 | 1,278 |
| Even residual | 7,056 | 953 | 824 | 824 |
| Opposed signs | 7,056 | 5,074 | 5,335 | 5,335 |
| Planted exact zero | 7,056 | 6,450 | 6,459 | 6,019 |
| **Total** | **49,392** | **19,684** | **20,052** | **19,612** |

All three lazy methods completed exactly 293 fully resolved triple objective evaluations and pruned the remaining 230,203 triples, though they resolved different numbers of cached pair inner products.

The residual bound was stronger than the initial pair lower bound for 76,698 triples but conferred additional early pruning only in the planted-zero regime. In that regime it gave 2,278 rejections before further pair refinement where the currently available Gram lower bound did not reject, and reduced distinct pair-dot scores by 440 compared with widest-first alone. Widest-first without parity was worse overall than fixed order by 368 pair scores. These negative results caution against a universal preference for interval-width or parity screening.

The residual-aware policy needed 60.29% fewer distinct pair dots than eager full Gram construction on this constructed bank. This is a count, not timing: the verifier intentionally calculates every exact reference dot and all lower bounds. Cache memory, signature construction, bitmask calculation, and checking all triples still have costs. No comparison on actual optimization factors or model gradients has been run.

## 4. Scope

This is an elementary integer fact combined with finite exact ranking and cache reuse, not a claimed new principle in mathematical optimization. The nonmixed occupancy bound assumes integer coordinates; noninteger values need different lower bounds. Exact pair intervals may become cheaper or more expensive than direct dot scoring depending on the representation. Neither the proposition nor this experiment certifies realizability of a nonlinear factor move, cancellation constraints, any Omega result, or AI learning improvement. Reproduce with `python3 verify.py`; recorded `results.json` SHA-256 `ec9314373f8909b69a764ac0eb421bb1839058543bd9f39f9c77dba8192a5912`, noting elapsed time can change on replay.

## Appendix: complete verifier

Save the following as `verify.py`. It requires Python 3.10+ and no external dependencies.

```python
#!/usr/bin/env python3
"""Exact lazy Gram ranking for triple integer corrections, synthetic only."""
from math import isqrt
from random import Random
import itertools,json,time
D=32; B=8; N=14

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def block_sig(v):
    out=[]
    for start in range(0,D,B):
        p=n=P=N=0
        for k,x in enumerate(v[start:start+B]):
            if x>0:p+=x*x;P|=1<<k
            if x<0:n+=x*x;N|=1<<k
        out.append((p,n,P,N))
    return out
def pair_lower(s,t):
    raw=0; unsigned=0; supported=0; nrm1=nrm2=0
    for (p,n,P,N),(q,m,Q,M) in zip(s,t):
        nrm1+=p+n;nrm2+=q+m
        unsigned-=isqrt((p+n)*(q+m))
        u,v=isqrt(p*m),isqrt(n*q)
        raw-=u+v
        supported+=(P&Q).bit_count()+(N&M).bit_count()
        if P&M:supported-=u
        if N&Q:supported-=v
    return max(-isqrt(nrm1*nrm2),unsigned,raw,supported)
def flip(s):return [(n,p,N,P) for p,n,P,N in s]
def basic(v):
    P=N=O=0
    for i,x in enumerate(v):
        if x>0:P|=1<<i
        if x<0:N|=1<<i
        if x%2:O|=1<<i
    return P,N,O
def residual_lower(signatures):
    # For every coordinate, k is count of nonzero components (including r).
    # If nonmixed sign, |sum| >= k, and its actual parity forces k+1 if mismatched.
    # Mixed sign coordinates certify only 0 or 1 from parity.
    P=N=O=0
    # At-least occupancy, in descending update order (bitset cardinality DP).
    at=[0]* (1+len(signatures))
    for p,n,o in signatures:
        P|=p;N|=n;O^=o
        w=p|n
        for k in range(len(signatures),1,-1):at[k]|=at[k-1]&w
        at[1]|=w
    mixed=P&N; lower=(mixed&O).bit_count()
    for k in range(1,len(signatures)+1):
        eq=at[k] & ~(at[k+1] if k<len(signatures) else 0) & ~mixed
        mismatch=(eq&~O) if k%2 else (eq&O)
        lower+=k*k*eq.bit_count()+(2*k+1)*mismatch.bit_count()
    return lower

def make(rng,mode):
    if mode=='dense':
        r=[rng.randint(-7,7) for _ in range(D)]
        def vec(side):return [rng.randint(-7,7) for _ in range(D)]
    elif mode=='sparse':
        r=[rng.randint(-9,9) if rng.random()<.25 else 0 for _ in range(D)]
        def vec(side):return [rng.randint(-9,9) if rng.random()<.15 else 0 for _ in range(D)]
    elif mode=='disjoint':
        r=[rng.randint(-6,6) if i%4==3 else 0 for i in range(D)]
        def vec(side):return [rng.randint(-9,9) if i%4==side else 0 for i in range(D)]
    elif mode=='aligned':
        r=[rng.randint(0,6) if i%2 else -rng.randint(0,6) for i in range(D)]
        def vec(side):return [(1 if i%2 else -1)*rng.randint(0,9) if rng.random()<.7 else 0 for i in range(D)]
    elif mode=='even_residual':
        r=[2*rng.randint(-5,5) for _ in range(D)]
        def vec(side):return [rng.choice((-3,-1,1,3)) if rng.random()<.65 else 0 for i in range(D)]
    elif mode=='planted_zero':
        r=[rng.randint(-3,3) for _ in range(D)]
        def vec(side):return [rng.randint(-6,6) for _ in range(D)]
    elif mode=='opposed':
        r=[rng.randint(-7,7) for _ in range(D)]
        def vec(side):return [(1 if side<2 else -1)*rng.randint(1,9) if rng.random()<.65 else 0 for _ in range(D)]
    else:raise ValueError(mode)
    V=[[vec(side) for _ in range(N)] for side in range(3)]
    if mode=='planted_zero':V[2][0]=[-r[i]-V[0][0][i]-V[1][0][i] for i in range(D)]
    return r,V
def fixture(seed,mode):
    rng=Random(seed);r,V=make(rng,mode); energy=dot(r,r)
    ss=[[2*dot(r,v)+dot(v,v) for v in W] for W in V]
    S=[[block_sig(v) for v in W] for W in V]
    M=[[basic(v) for v in W] for W in V]; rM=basic(r)
    pairs=((0,1),(0,2),(1,2))
    exact={}; interval={}
    for p,q in pairs:
        for i,j in itertools.product(range(N),repeat=2):
            key=(p,q,i,j);a,b=V[p][i],V[q][j]
            e=dot(a,b);l=pair_lower(S[p][i],S[q][j]);u=-pair_lower(S[p][i],flip(S[q][j]))
            assert l<=e<=u;exact[key]=e;interval[key]=(l,u)
    order=sorted((sum(ss[p][t[p]] for p in range(3)),t) for t in itertools.product(range(N),repeat=3))
    data=[];best=None; parity_win=0
    for base,t in order:
        ks=tuple((p,q,t[p],t[q]) for p,q in pairs)
        val=base+2*sum(exact[k] for k in ks)
        direct=sum((r[i]+sum(V[p][t[p]][i] for p in range(3)))**2 for i in range(D))-energy
        lb=residual_lower([rM]+[M[p][t[p]] for p in range(3)])-energy
        assert val==direct and lb<=val
        if lb>base+2*sum(interval[k][0] for k in ks):parity_win+=1
        data.append((base,t,ks,lb))
        rec=(val,t);best=rec if best is None else min(rec,best)
    stats=[]
    for mode2 in ('fixed','widest','widest_parity'):
        cache={};inc=None;exact_triples=0;rejects=0;parity_only=0
        for base,t,ks,extra in data:
            lo=base+2*sum(cache.get(k,interval[k][0]) for k in ks)
            if inc is not None and lo>inc[0]:rejects+=1;continue
            if mode2=='widest_parity' and inc is not None and extra>inc[0]:
                rejects+=1;parity_only+=1;continue
            rem=[k for k in ks if k not in cache]
            if mode2!='fixed':rem.sort(key=lambda k:interval[k][1]-interval[k][0],reverse=True)
            for key in rem:
                v=dot(V[key[0]][key[2]],V[key[1]][key[3]])
                assert v==exact[key]
                lo+=2*(v-interval[key][0]);cache[key]=v
                if inc is not None and lo>inc[0]:rejects+=1;break
            else:
                exact_triples+=1
                val=base+2*sum(cache[k] for k in ks)
                rec=(val,t);inc=rec if inc is None else min(inc,rec)
        assert inc==best and exact_triples+rejects==len(data)
        stats.append((len(cache),exact_triples,rejects,parity_only))
    return len(data),len(exact),parity_win,stats

if __name__=='__main__':
    result={};started=time.perf_counter()
    for mode in ('dense','sparse','disjoint','aligned','even_residual','opposed','planted_zero'):
        triples=pairs=winner=0;counts=[[0]*4 for _ in range(3)]
        for i in range(12):
            q,n,w,s=fixture(20100+i,mode);triples+=q;pairs+=n;winner+=w
            for j in range(3):
                for k in range(4):counts[j][k]+=s[j][k]
        result[mode]={'triples':triples,'eager_distinct_pair_dots':pairs,'residual_bound_stronger_triples':winner,'lazy_stats':counts}
    print(json.dumps({'fixtures':84,'method_order':['fixed','widest','widest_parity'],'lazy_stat_order':['exact_distinct_pair_dots','complete_exact_triples','pruned_triples','parity_only_rejections'],'groups':result,'elapsed_s':round(time.perf_counter()-started,4)},indent=2))
```
