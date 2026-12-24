# Anchor-dominance screening for exact additive correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary finite-support certificate with a synthetic timing study. No novelty or peer-review claim.

## Abstract

An entire candidate vector, rather than individual candidate combinations, can be removed from an exact finite additive correction search when a retained family anchor uniformly dominates it. A coordinate-box bound is cheap; paired or larger coordinate blocks retain correlations and strengthen the certificate. On 100 synthetic triple libraries, all 400 policy/fixture minimizers matched direct exhaustive energy calculations. The measured ranking implementation was substantially faster on two larger deliberately structured banks, moderately faster on one sparse bank, and slower on small or unstructured banks. This is a scoped CPU implementation benchmark, not a claim of general acceleration.

## 1. Uniform replacement certificate

Let r be a fixed real vector and let V₀,…,Vₘ₋₁ be finite nonempty families of candidate vectors of the same dimension. Each combination chooses one entry from each family; the objective is the squared norm of r plus the chosen vectors. Give each family a deterministic index order. Resolve ties between combinations by the lexicographically least index tuple.

Set s(v)=2r·v+v·v. In family i, select a retained anchor bᵢ (in our implementation the minimum s, with earliest index at ties). For any candidate a in that family let δ=a−bᵢ. Partition coordinates into disjoint blocks H. Define

```text
Bᵢ(a) = s(a) − s(bᵢ)
      + 2 Σ_{j≠i} Σ_H min_{u∈Vⱼ} (δ_H · u_H).
```

**Proposition.** A candidate a distinct from bᵢ can be deleted if Bᵢ(a)>0, or if Bᵢ(a)=0 and the anchor's index is earlier than a's. Deleting such candidates simultaneously in all families preserves the exact lexicographically least minimizing tuple.

**Proof.** Holding all other chosen candidates uⱼ fixed, the exact difference between the combination using a and that using bᵢ is

```text
‖r+a+Σ_{j≠i}uⱼ‖² − ‖r+bᵢ+Σ_{j≠i}uⱼ‖²
    = s(a)−s(bᵢ)+2 Σ_{j≠i} δ·uⱼ.
```

In each summand split δ·uⱼ across disjoint blocks. Each block dot is at least its minimum over the *original* family Vⱼ. Therefore the true difference is at least Bᵢ(a), for every other combination. A strictly positive bound produces a strictly better replacement. A zero bound produces either a strictly better replacement, or an equally scored one with an earlier index in the one changed family; the latter tuple is lexicographically earlier. So no deleted candidate can belong to the lexicographically least exact minimizer. Each anchor is retained; the same proof applies to deletions in all families using the original sets. □

For singleton coordinate blocks min δₖuₖ = δₖmin uₖ if δₖ≥0, and δₖmax uₖ otherwise. This is the coordinate-box bound. Merging blocks makes the bound weakly stronger because the minimum of a sum is at least the sum of the separate minima. A single full block per family gives the exact minimum of the replacement difference over all other combinations: each other finite family choice is independent, so minimizing the sum separates over families.

This elementary result follows from pointwise minima and the additive squared-norm identity. It requires neither integer vectors nor special sign patterns; the numerical benchmark below uses bounded integers so every computed certificate is exact.

## 2. Matched synthetic test

Use dimension 32, three families, and 24 or 64 candidates per family. For each size, generate five regimes, ten frozen seeds each. The aligned regime deliberately has nonnegative vectors and residual and a zero anchor in each family. The correlated regime makes first-family vectors constant on coordinate pairs and the other two families opposite on each pair; this makes their cross-family dot products with the first family zero but coordinatewise boxes lose the cancellation. The other regimes are random dense, sparse and equal-single-score sign codewords.

All four methods use the same NumPy integer matrix product and broadcast full cost cube for exact ranking, with candidate indices in ascending order. Eager uses all triples; each prescreen policy bounds every candidate against one retained anchor before ranking the survivors. All certificate arithmetic uses signed 64-bit integers; entries are bounded in magnitude by 8, so the direct residual squared energy is at most 32×32² and all tested intermediate values are far below the signed 64-bit limit.

A **separate direct squared residual evaluation** over every triple supplies the reference; all four methods must return the same exact score and lexicographic indices. All 100 fixtures passed, covering 13,798,400 direct objective evaluations and 400 policy/fixture results. Nested candidate counts also matched the theoretical monotonicity.

| Size / regime | All triples | Box survivors | Paired-block survivors | Full-support survivors |
|---|---:|---:|---:|---:|
| 24 random | 138,240 | 138,240 | 138,240 | 137,088 |
| 24 sparse | 138,240 | 137,088 | 137,088 | 78,727 |
| 24 aligned | 138,240 | 10 | 10 | 10 |
| 24 correlated | 138,240 | 138,240 | 5,760 | 5,520 |
| 24 sign codewords | 138,240 | 138,240 | 138,240 | 138,240 |
| 64 random | 2,621,440 | 2,621,440 | 2,621,440 | 2,621,440 |
| 64 sparse | 2,621,440 | 2,621,440 | 2,621,440 | 1,779,661 |
| 64 aligned | 2,621,440 | 10 | 10 | 10 |
| 64 correlated | 2,621,440 | 2,621,440 | 40,960 | 40,768 |
| 64 sign codewords | 2,621,440 | 2,621,440 | 2,621,440 | 2,621,440 |
| **Total** | **13,798,400** | **11,037,588** | **8,324,628** | **7,422,904** |

The paired-block method exposes the expected correlated cancellation: it deletes all but one first-family candidate there, while the singleton box deletes none.

## 3. Actual runtime measurement

In one x86-64 development-host run using NumPy 2.3.5 and environment thread settings OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, each policy was timed three times on each matched frozen fixture, rotating policy execution order across seeds and repetitions. Timing starts before single scores, includes anchor selection, bounds, filtering, pair products, cost-array construction and minimizer selection, and excludes fixture generation and independent reference verification. Per-policy fixture medians were computed first; the following are medians across the ten fixtures in each bank, in microseconds.

| Size / regime | Eager | Box | Paired blocks | Full support |
|---|---:|---:|---:|---:|
| 24 random | 163.48 | 329.44 | 963.10 | 360.87 |
| 24 sparse | 162.42 | 321.99 | 967.43 | 311.22 |
| 24 aligned | 170.43 | 208.16 | 865.60 | 245.54 |
| 24 correlated | 167.01 | 329.42 | 893.01 | 288.14 |
| 24 sign codewords | 164.35 | 310.09 | 967.11 | 369.90 |
| 64 random | 2,922.32 | 3,220.20 | 5,381.31 | 3,904.40 |
| 64 sparse | 3,186.35 | 3,006.31 | 5,353.56 | 2,605.74 |
| 64 aligned | 3,082.34 | 358.11 | 2,322.57 | 919.63 |
| 64 correlated | 3,145.39 | 3,161.23 | 2,550.77 | 1,125.26 |
| 64 sign codewords | 3,192.59 | 3,421.58 | 5,634.49 | 4,171.37 |

For 64 aligned, the ratio of eager to box bank medians is 8.61 and box wins against eager on all ten matched fixture medians. For 64 correlated, full support has an eager-to-method median ratio of 2.80, again wins 10/10. For 64 sparse, full support's median ratio is 1.22, wins 7/10. In contrast, all size-24 bank medians favor eager regardless of drastic pruning; random and sign-codeword banks also favor eager at size 64. This is a measured scoped comparison of these implementations on these constructed fixtures, not a speed guarantee or a comparison against an optimized streamed ranking baseline. The modest sparse effect is particularly uncertain on a shared host. No timing is extrapolated to a phone or production setting. The data do not support unconditional use of prescreening; indicate it only when structure and sufficient library size justify the overhead.

## 4. Limits and reproducibility

The certificate proves a finite ranking over additive correction vectors but not realizability of a nonlinear parameter move, satisfaction of additional constraints (unless replacement is proved feasible), actual Omega improvement or model-training acceleration. If other candidate choices are coupled by hard constraints, uniform dominance alone cannot justify deletion when the anchor replacement is infeasible. Separately testing feasibility or proving it invariant is required.

Companion verifier `verify.py`, SHA-256 `37da7cf30f76196a0f6f1e4c1074d09fa842cff57a89ddc6b5f41f0575865503`. Recorded output `results.json`, SHA-256 `f5b85b1d66192f2b4965d1b078567412bf72669303a50d341011d775d16bd3a6`; timing fields need not reproduce exactly. Run with Python 3 and NumPy, e.g. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

This experiment extends finite correction-ranking comparisons in [Integer signed-support certificates for exact joint-correction ranking](signed-support-pair-ranking.md) and [Residual parity and sign-count certificates for lazy triple-correction Gram search](triple-correction-parity-screening.md), without requiring any change to an existing optimizer.

## Appendix: complete verifier

Save the following as `verify.py`.

```python
#!/usr/bin/env python3
"""Exact integer triple-correction anchor dominance and matched timing study."""
import os, time, json, statistics, itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32
MODES=("random","sparse","aligned","correlated_pairs","no_dominance")

def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-6,7,size=D,dtype=np.int64)
    if mode=="random":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="sparse":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.15) for _ in range(3)]
    elif mode=="aligned":
        # All positive coordinates with positive residual; an all-zero candidate
        # dominates every nonzero candidate in all families.
        r=rng.integers(1,7,size=D,dtype=np.int64)
        vs=[rng.integers(1,9,size=(n,D),dtype=np.int64) for _ in range(3)]
        for v in vs:v[0]=0
    elif mode=="correlated_pairs":
        # First family pair-equal vectors; other two pair-opposed vectors.
        # Independent coordinate boxes lose the cancellation correlation.
        r=np.zeros(D,dtype=np.int64)
        a=rng.integers(-2,3,size=(n,D//2),dtype=np.int64)
        va=np.repeat(a,2,axis=1);va[0]=0
        vs=[va]
        for _ in range(2):
            b=rng.integers(-8,9,size=(n,D//2),dtype=np.int64)
            v=np.empty((n,D),dtype=np.int64);v[:,::2]=b;v[:,1::2]=-b;vs.append(v)
    elif mode=="no_dominance":
        r=np.zeros(D,dtype=np.int64)
        # Different sign codewords, equal single scores, nontrivial interactions.
        vs=[2*rng.integers(0,2,size=(n,D),dtype=np.int64)-1 for _ in range(3)]
    else:raise ValueError(mode)
    assert max(np.max(np.abs(x)) for x in [r,*vs])<=8
    return r,vs

def scores(r,vs):
    return [2*(v@r)+np.sum(v*v,axis=1) for v in vs]

def solve(r,vs,policy="eager"):
    ss=scores(r,vs)
    keeps=[np.arange(len(v),dtype=np.int64) for v in vs]
    if policy!="eager":
        for i in range(3):
            b=int(np.argmin(ss[i]));delta=vs[i]-vs[i][b]
            lb=ss[i]-ss[i][b]
            for j in range(3):
                if i==j:continue
                u=vs[j]
                if policy=="box":
                    lo=u.min(axis=0);hi=u.max(axis=0)
                    support=(np.where(delta>=0,delta*lo,delta*hi)).sum(axis=1)
                elif policy=="pair_blocks":
                    support=np.zeros(len(delta),dtype=np.int64)
                    for k in range(0,D,2):
                        support+=(delta[:,k:k+2]@u[:,k:k+2].T).min(axis=1)
                elif policy=="full_support":
                    support=(delta @ u.T).min(axis=1)
                else:raise ValueError(policy)
                lb=lb+2*support
            idx=keeps[i]
            # If replacement index b is earlier, an exact tie cannot harm lexicographic optimum.
            drop=(lb>0)|((lb==0)&(idx>b))
            assert not drop[b]
            keeps[i]=idx[~drop]
    u,v,w=[V[k] for V,k in zip(vs,keeps)]
    x,y,z=[s[k] for s,k in zip(ss,keeps)]
    ab=u@v.T;ac=u@w.T;bc=v@w.T
    # Exact signed 64-bit arithmetic, no overflow: |r|,|a|,|b|,|c|<=8,
    # D=32, so residual energy <= 32*32^2 and intermediate magnitude far lower than 2^63.
    cost=x[:,None,None]+y[None,:,None]+z[None,None,:]+2*(ab[:,:,None]+ac[:,None,:]+bc[None,:,:])
    flat=int(np.argmin(cost)); pos=np.unravel_index(flat,cost.shape)
    res=(int(cost[pos]),tuple(int(k[p]) for k,p in zip(keeps,pos)))
    return res,tuple(len(k) for k in keeps)

def check_direct(r,vs,ground):
    # Direct residual energy enumeration on the same fixture, with one family at a time.
    e=int(r@r);best=None
    for i,a in enumerate(vs[0]):
        t=r[None,None,:]+a[None,None,:]+vs[1][:,None,:]+vs[2][None,:,:]
        vals=np.sum(t*t,axis=2)-e; j,k=np.unravel_index(int(np.argmin(vals)),vals.shape)
        row=(int(vals[j,k]),(i,int(j),int(k)))
        best=row if best is None else min(row,best)
    assert best==ground

def main():
    policies=("eager","box","pair_blocks","full_support")
    result={}
    # All tests, timing and preprocessing operate on identical frozen arrays.
    # Fixed number of fixtures, rotate execution order, median over three repetitions.
    for n in (24,64):
        for mode in MODES:
            saved=[];time_rows=[];counts=[]
            for seed in range(10):
                r,vs=generate(mode,n,31300+seed)
                outs=[solve(r,vs,p) for p in policies]
                ground=outs[0][0];check_direct(r,vs,ground)
                assert all(out[0]==ground for out in outs)
                assert all(x>=y for i in range(4) for j in range(4) if i<j for x,y in zip(outs[i][1],outs[j][1]))
                times={p:[] for p in policies}
                for rep in range(3):
                    order=policies[(seed+rep)%4:]+policies[:(seed+rep)%4]
                    for p in order:
                        t=time.perf_counter_ns();o=solve(r,vs,p);dt=time.perf_counter_ns()-t
                        assert o[0]==ground
                        times[p].append(dt)
                time_rows.append([statistics.median(times[p])/1000 for p in policies])
                counts.append([int(np.prod(out[1])) for out in outs])
                saved.append([list(out[1]) for out in outs])
            result[f"{n}_{mode}"]={"fixtures":len(saved),"candidate_triples":[sum(row[i] for row in counts) for i in range(4)],"mean_survivors_by_family":[[round(sum(row[i][f] for row in saved)/len(saved),2) for f in range(3)]for i in range(4)],"median_fixture_wall_us":[round(statistics.median(row[i] for row in time_rows),2) for i in range(4)],"matched_fixture_win_count_vs_eager":[sum(row[i]<row[0] for row in time_rows) for i in range(4)]}
    print(json.dumps({"numpy":np.__version__,"size_modes":[24,64],"dimension":D,"fixtures":100,"policies":policies,"groups":result},indent=2))
if __name__=="__main__":main()

```
