# Exact block-sum lattice bounds for finite locked correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary integer balancing certificate and synthetic verification. No novelty or peer-review claim.

## Abstract

For an integer vector, a block sum determines an attainable sharp lower bound on block squared norm that can exceed rounded real Cauchy–Schwarz. Disjoint block sums therefore yield a hierarchy of exact lower bounds on additive correction energy. We verify the blockwise minima independently, check every lower bound on more than three million feasible synthetic locked tuples, and compare exact candidate scoring against exhaustive controls. The sharper integer certificate reduces intermediate projection work but does not change final 2-coordinate-block survivors under a fixed incumbent. In a pair-opposed fixture bank the chosen projections are entirely blind to the residual. Both screened implementations were slower than direct eager Gram ranking on every matched fixture in our experiment.

## 1. Exact integer block minimum

Let x₁,…,x_b∈ℤ have prescribed sum S∈ℤ, with positive block length b. Write the unique Euclidean division S=bq+m, q∈ℤ, 0≤m<b.

**Proposition 1.** The exact minimum of Σxᵢ² over all such integer vectors is

```text
F_b(S) = bq² + (2q+1)m.
```

It is attained by b−m coordinates equal to q and m coordinates equal to q+1.

**Proof.** Whenever two coordinates differ by at least two, say x≥y+2, replace them by x−1 and y+1. This preserves the sum and changes the squared-norm contribution by (x−1)²+(y+1)²−x²−y²=−2(x−y−1)<0. Since the energy is a nonnegative integer, repeated exchanges terminate at a vector whose coordinates differ by at most one. The prescribed sum then forces exactly the balanced multiset described above. Its squared norm is (b−m)q²+m(q+1)²=bq²+(2q+1)m. Hence this is the global minimum and an explicit integer vector attains it. □

Cauchy–Schwarz over the reals gives Σxᵢ²≥S²/b, and for integer squared norm this yields ceil(S²/b). The difference between the sharp integer bound and this rounded bound is exactly

```text
F_b(S) − ceil(S²/b) = m − ceil(m²/b)
                  = floor(m(b−m)/b) ≥ 0.
```

In particular for b=2 the difference is always zero. This identity is valid for negative S as well, using Euclidean quotient and nonnegative remainder.

## 2. Projection hierarchy and strict pruning

For disjoint blocks H partitioning the coordinate index set, let S_H(z)=Σ_{i∈H}zᵢ. For integer residual z,

```text
||z||² ≥ Σ_H F_|H|(S_H(z)).
```

The sum of block minima is the best possible bound given only these block sums: each independent block can attain its balanced integer minimum. Additional constraints may rule out that residual but cannot invalidate the bound. Refining a partition by splitting blocks weakly increases the bound, since the finer sums constrain a subset of the coarser block-sum fiber. At singleton blocks the bound is exactly the squared norm.

Consider finite additive correction candidates z=r+a+b+c with fixed r, and optionally an additive lock such as a specified sum of the correction coordinates. Block sums of z can be computed from projected candidate vectors before fully scoring the residual. Precompute a fixed exact incumbent energy E, and screen only lock-feasible candidates whose projection lower bound is strictly greater than E. Equality is retained for lexicographic tie handling. Then score all survivors exactly and compare with the exact incumbent. Every screened tuple is strictly worse than a feasible incumbent, so exhaustive optimal energy and the least-index minimizing tuple are preserved.

This certificate does not substitute projection for exact finalist evaluation. It also does not certify feasibility directly beyond the separate lock check.

## 3. Controls and synthetic verification

The test uses three ordered families of integer vectors of dimension 32, 24 or 64 candidates per family, and the additive lock Σ_{i=1}^8(a_i+b_i+c_i)=0. A join on the integer lock signature enumerates feasible triples. The two screens begin with the same exact seed: among feasible tuples choose minimum sum of independent single-correction changes, lexicographically earliest at ties. The fixed incumbent is that seed's exact squared energy. Exclude it from screening so it is not counted twice. Use block sizes 8, then 4, then 2; score all final survivors exactly. The eager control uses the same full Gram candidate identities without projection. Candidate and residual input absolute magnitudes are bounded by five; all intermediate values on dimension 32 fit signed 64-bit integers.

The five constructed regimes are dense, block-aligned (constant vectors within each length-8 block), pair-opposed (adjacent pairs x,−x), sparse unit, and mixed block-plus-pair components. There are eight fixed seeds per size/regime: 80 fixtures.

An independent reference computes full correction and residual vectors directly, checks the lock for **11,038,720** tuples and evaluates **3,077,817** feasible squared residuals. It verifies rounded Cauchy ≤ balanced bound ≤ true energy on every feasible residual at every level, tests monotonicity of balanced refinements and exactness at singleton blocks, and checks all **240** policy-instance minimizing score/index outputs. A separate finite dynamic program enumerates bounded entries −8,…,8 for b=1,2,4,8. All 244 attainable block-size/sum minima equal the formula; the range is sufficient for the balanced minimizers under these bounded entries. The mathematical proof covers unbounded integer vectors.

| Size / regime | Eager exact scores | Rounded Cauchy screen | Integer balanced screen |
|---|---:|---:|---:|
| 24 dense | 2,709 | 2,411 | 2,411 |
| 24 block-aligned | 7,676 | 2,291 | 2,291 |
| 24 pair-opposed | 110,592 | 110,592 | 110,592 |
| 24 sparse unit | 21,296 | 7,193 | 7,193 |
| 24 mixed | 12,247 | 7,855 | 7,855 |
| 64 dense | 53,416 | 41,440 | 41,440 |
| 64 block-aligned | 145,024 | 39,854 | 39,854 |
| 64 pair-opposed | 2,097,152 | 2,097,152 | 2,097,152 |
| 64 sparse unit | 403,576 | 124,575 | 124,575 |
| 64 mixed | 224,129 | 136,613 | 136,613 |
| **Total** | **3,077,817** | **2,569,976** | **2,569,976** |

Both screens save 507,841 final exact scores (16.50% of feasible tuples), counting the common seed in each fixture. Equality at final block size 2 explains their identical final survivor counts: with a fixed incumbent, monotonic finer integer bounds imply no candidate discarded earlier can evade that final integer bound, which equals rounded Cauchy there. The sharper bounds act earlier. Excluding seeds, aggregate survivors after the three levels are:

| Metric | Rounded Cauchy | Integer balanced |
|---|---:|---:|
| After size-8 blocks | 2,886,100 | 2,876,159 |
| After size-4 blocks | 2,808,078 | 2,773,734 |
| After size-2 blocks | 2,569,896 | 2,569,896 |
| Total evaluated block-sum bound entries | 80,328,996 | 79,699,964 |

The integer screen reduces intermediate block evaluations by 629,032 (0.78%) but not exact scores at the final level. Pair-opposed vectors are an explicit adversarial regime for the chosen fixed blocks: all even-aligned block sums are zero, the lock is automatically satisfied and no tuple is pruned. Block-aligned residuals, conversely, are fully visible at the coarse blocks. This is a bounded structural explanation of projection suitability, not a universal rule about other bases.

## 4. Measured runtime and negative result

A single x86-64 development-host run uses NumPy 2.3.5 with OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1. Each policy is timed three times per same frozen fixture, rotating execution order by seed and repeat. Timed operations include signature join, single and Gram scores, projected summaries, all pruning and exact finalist ranking; independent direct reference is excluded. Values are medians of fixture-level timing medians in microseconds.

| Size / regime | Eager | Rounded Cauchy | Integer balanced |
|---|---:|---:|---:|
| 24 dense | 439.58 | 786.39 | 879.52 |
| 24 block-aligned | 757.79 | 1,132.42 | 1,206.05 |
| 24 pair-opposed | 7,775.25 | 16,401.58 | 20,027.29 |
| 24 sparse unit | 1,546.69 | 2,718.72 | 3,070.18 |
| 24 mixed | 980.00 | 1,649.36 | 1,830.74 |
| 64 dense | 5,082.00 | 9,021.95 | 11,783.08 |
| 64 block-aligned | 11,494.58 | 15,236.42 | 17,185.17 |
| 64 pair-opposed | 146,540.44 | 302,490.24 | 364,074.30 |
| 64 sparse unit | 29,524.91 | 50,412.98 | 58,664.06 |
| 64 mixed | 17,151.71 | 26,396.46 | 30,045.32 |

Both projection implementations lose to eager on every matched fixture median. Exact-score count savings do not offset projection and filtering overhead for this cheap objective and representation. Direct Gram ranking is the supported default for this fixture bank. Selective projection under expensive downstream scoring, appropriately chosen structure, or a different implementation remains a hypothesis. The results do not support a generalized runtime improvement, model-training gain, or optimizer change.

## 5. Scope and reproduction

The exact lattice minimum is an elementary exchange argument. It applies to integer additive residuals, with any additional feasibility constraints handled separately. It neither certifies tensor factor realizability nor modifies a live optimizer. See earlier [lock-conditioned dominance](lock-conditioned-dominance.md) for a different additive-lock certificate. This study instead screens feasible combinations by block sums, without deleting individual candidate vectors.

Companion `verify.py` SHA-256 `d2049b09172e47da205949de230b509e8bd14aec1bdacb034dd33bb0a625a808`. Recorded output `results.json` SHA-256 `690810362eab8dcbd0453dab80bba973ef28574542c646ff8ab316cb8813f744`; timing can vary. Reproduce using Python 3 and NumPy with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

## Appendix: complete verifier

```python
#!/usr/bin/env python3
"""Exact integer block-sum projection hierarchy for finite locked ranking."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32; LEVELS=(8,4,2)
MODES=("dense","block_aligned","pair_opposed","sparse_unit","mixed")
def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-3,4,size=D,dtype=np.int64)
    if mode=="dense":
        vs=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="block_aligned":
        r=np.repeat(rng.integers(-3,4,size=D//8,dtype=np.int64),8)
        vs=[np.repeat(rng.integers(-5,6,size=(n,D//8),dtype=np.int64),8,axis=1) for _ in range(3)]
    elif mode=="pair_opposed":
        q=rng.integers(-3,4,size=D//2,dtype=np.int64);r=np.stack((q,-q),axis=1).ravel()
        vs=[]
        for _ in range(3):
            q=rng.integers(-5,6,size=(n,D//2),dtype=np.int64)
            vs.append(np.stack((q,-q),axis=2).reshape(n,D))
    elif mode=="sparse_unit":
        r=rng.integers(-1,2,size=D,dtype=np.int64)
        vs=[rng.integers(-1,2,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.3) for _ in range(3)]
    elif mode=="mixed":
        vs=[]
        for _ in range(3):
            q=np.repeat(rng.integers(-3,4,size=(n,D//8),dtype=np.int64),8,axis=1)
            z=rng.integers(-2,3,size=(n,D//2),dtype=np.int64)
            vs.append(q+np.stack((z,-z),axis=2).reshape(n,D))
    else:raise ValueError(mode)
    assert max(np.max(np.abs(v)) for v in [r,*vs])<=5
    return r,vs
def lock_groups(a):
    out={}
    for i,x in enumerate(a[:,:8].sum(axis=1)):out.setdefault(int(x),[]).append(i)
    return out
def feasible(vs):
    a,b,c=map(lock_groups,vs)
    out=[(i,j,k) for sa,A in a.items() for sb,B in b.items() for i in A for j in B for k in c.get(-sa-sb,[])]
    if not out:return np.empty((0,3),dtype=np.int64)
    # lex order retained across filtering, irrespective of dictionary order.
    x=np.array(out,dtype=np.int64);return x[np.lexsort((x[:,2],x[:,1],x[:,0]))]
def blocksum(x,b):return x.reshape(*x.shape[:-1],D//b,b).sum(axis=-1)
def summaries(r,vs,ids,b):
    R=blocksum(r,b);Q=[blocksum(v,b) for v in vs]
    return R+sum(Q[i][ids[:,i]] for i in range(3))
def lower(S,b,integer):
    if integer:
        q,m=np.divmod(S,b)
        return np.sum(b*q*q+(2*q+1)*m,axis=-1)
    return np.sum((S*S+b-1)//b,axis=-1)
def lex_best(vals,ids):
    pos=int(np.argmin(vals));return int(vals[pos]),tuple(int(x) for x in ids[pos])
def solve(r,vs,policy):
    ids=feasible(vs);n=len(ids)
    if not n:return None,0,[],0
    s=[2*(v@r)+np.sum(v*v,axis=1) for v in vs];E=int(r@r)
    G={(i,j):vs[i]@vs[j].T for i,j in itertools.combinations(range(3),2)}
    def score(js):
        return E+sum(s[i][js[:,i]] for i in range(3))+2*sum(G[i,j][js[:,i],js[:,j]] for i,j in G)
    if policy=="eager":return lex_best(score(ids),ids),n,[],0
    # Same exact seed for both projection screens: least independent sum, lex tie.
    seedpos=int(np.argmin(sum(s[i][ids[:,i]] for i in range(3))))
    seed=ids[seedpos:seedpos+1]
    incumbent=int(score(seed)[0])
    # Do not count seed twice in final objective scoring.
    ids=np.delete(ids,seedpos,axis=0);counts=[];projwork=0
    for b in LEVELS:
        S=summaries(r,vs,ids,b);lb=lower(S,b,policy=="balanced")
        projwork+=int(S.size);ids=ids[lb<=incumbent];counts.append(len(ids))
    if len(ids):best=min((incumbent,tuple(map(int,seed[0]))),lex_best(score(ids),ids))
    else:best=(incumbent,tuple(map(int,seed[0])))
    return best,len(ids)+1,counts,projwork

def direct(r,vs):
    # Check *all* tuple locks independently via direct residual vectors.
    best=None;count=0;prev=None
    W=vs[1][:,None,:]+vs[2][None,:,:]
    for i,a in enumerate(vs[0]):
        corr=a[None,None,:]+W;mask=corr[:,:,:8].sum(axis=2)==0
        if not mask.any():continue
        residual=(r[None,None,:]+corr)[mask]
        val=np.sum(residual*residual,axis=1);choices=np.argwhere(mask)
        j,k=choices[int(np.argmin(val))];rec=(int(val.min()),(i,int(j),int(k)))
        best=rec if best is None else min(best,rec);count+=len(val)
        p=None
        for b in LEVELS:
            S=blocksum(residual,b);cr=lower(S,b,False);bal=lower(S,b,True)
            assert np.all(cr<=bal) and np.all(bal<=val)
            if p is not None:assert np.all(p<=bal)
            p=bal
        assert np.array_equal(lower(blocksum(residual,1),1,True),val)
    return best,count
def theorem_check():
    # Independent finite dynamic program over bounded integer vectors, no formula.
    count=0
    for b in (1,2,4,8):
        dp={0:0}
        for _ in range(b):
            nxt={}
            for s,e in dp.items():
                for x in range(-8,9):
                    q=s+x;v=e+x*x
                    if q not in nxt or v<nxt[q]:nxt[q]=v
            dp=nxt
        for S,v in dp.items():
            q,m=divmod(S,b);assert v==b*q*q+(2*q+1)*m;count+=1
    return count
def main():
    pol=("eager","cauchy","balanced");out={}
    for n in (24,64):
        for mode in MODES:
            obs=[];timing=[];none=0
            for seed in range(8):
                args=generate(mode,n,31600+seed)
                best,count=direct(*args);none+=best is None
                x=[solve(*args,p) for p in pol]
                assert all(y[0]==best for y in x) and x[0][1]==count
                assert x[0][1]>=x[1][1]>=x[2][1]
                if count:assert all(a>=b for a,b in zip(x[1][2],x[2][2]))
                times={p:[] for p in pol}
                for rep in range(3):
                    rot=(seed+rep)%3
                    for p in pol[rot:]+pol[:rot]:
                        t=time.perf_counter_ns();o=solve(*args,p);dt=time.perf_counter_ns()-t
                        assert o==x[pol.index(p)];times[p].append(dt)
                obs.append(x);timing.append([statistics.median(times[p])/1000 for p in pol])
            out[f"{n}_{mode}"]={"fixtures":len(obs),"infeasible":none,"exact_scores":[sum(x[i][1] for x in obs) for i in range(3)],"level_survivors":[[sum(x[i][2][k] for x in obs if x[i][2]) for k in range(3)]for i in (1,2)],"projection_block_evaluations":[sum(x[i][3] for x in obs) for i in range(3)],"median_fixture_wall_us":[round(statistics.median(x[i] for x in timing),2) for i in range(3)],"matched_fixture_win_count_vs_eager":[sum(x[i]<x[0] for x in timing) for i in range(3)]}
    print(json.dumps({"numpy":np.__version__,"dimension":D,"sizes":[24,64],"fixtures":80,"policies":pol,"levels":LEVELS,"finite_dp_checks":theorem_check(),"groups":out},indent=2))
if __name__=="__main__":main()

```
