# Uniform-dominance frontiers for exact finite additive correction search

**Group 13 — working paper, 24 December 2026.** Elementary finite-order certificate and synthetic CPU experiment. No novelty or peer-review claim.

## Abstract

The anchor-dominance certificate replaces uniformly inferior corrections by a retained single-family anchor. We remove this restriction by proving that exact uniform replacement defines a strict partial order with a simple sortable potential. A survivor-only scan produces exactly the same undominated frontiers as the full pairwise dominance graph. Across 100 synthetic triple libraries, the scan retained the exact exhaustive solution and matched every full graph survivor set. On constructed multi-cluster libraries it eliminated substantially more triples than a single anchor. However, the Python frontier implementation was slower than eager enumeration at every tested bank median despite fewer certificate comparisons. This is an exact structural result and a negative runtime comparison, not a general acceleration claim.

## 1. Exact uniform dominance

Take fixed r and nonempty finite families V₀,…,Vₘ₋₁ of real vectors in a common Euclidean space. A combination picks one indexed vector from each family; minimize its squared residual energy and, at ties, the lexicographically least index tuple. Define s(a)=2r·a+a·a.

For candidates a,b in the same family i, with Δ=a−b, define

```text
Mᵢ(a,b) = s(a)−s(b) + 2 Σ_{j≠i} min_{u∈Vⱼ} Δ·u.
```

From the additive squared-norm identity, this is the exact minimum of the energy difference (combination using a minus combination using b), over all choices from the other families. The minima separate because family choices are independent. This is precisely the full-support version of the earlier [anchor-dominance certificate](anchor-dominance-correction-ranking.md).

Draw an arc a→b when Mᵢ(a,b)>0, or when Mᵢ(a,b)=0 and index(b)<index(a). Thus an arc means replacing a by b **strictly improves** the ordered pair (energy, changed-family index) for *every* other-family assignment. The equivalence is exact: if the minimum difference is negative, some assignment worsens energy; if it is zero, some assignment ties, requiring the earlier replacement index.

**Proposition 1.** This arc relation is transitive and acyclic; deleting every vertex with an outgoing arc preserves the lexicographically least exact minimizer of the full product of families.

**Proof.** For any fixed assignment from all other families, a→b and b→c imply strict improvement in the same ordered pair on both replacements. The order is transitive, so replacing a by c improves it for every assignment, proving a→c. A cycle would strictly improve that same ordered pair back to itself, impossible. For any candidate with an outgoing arc, the replacement improves the full combination in energy or in the lexicographic tuple because all other coordinates are unchanged. Such a candidate cannot belong to the least-index minimizing combination. This argument uses original families and therefore justifies deleting all nonsinks simultaneously. □

## 2. Survivor-only scan

Fix one arbitrary original assignment of all other families, for instance their first entries uⱼ⁽⁰⁾. Define the sortable key

```text
phiᵢ(a) = (s(a) + 2 Σ_{j≠i} a·uⱼ⁽⁰⁾, index(a)).
```

An arc a→b implies phiᵢ(b)<phiᵢ(a), by the equivalence in Section 1. Sort a family by ascending phi and scan in that order. For each candidate a, compare it against previously surviving entries only. Discard a if an earlier survivor b has a→b. Otherwise retain a.

**Proposition 2.** This survivor-only scan returns exactly the sink set of the full uniform-dominance graph.

**Proof.** A discarded vertex has an outgoing arc and is not a sink. Conversely, suppose a has an outgoing arc to b. Necessarily b appears earlier in the scan. If b survived, the comparison a→b discards a. If b was discarded, it was dominated by a prior survivor c at the instant b was processed. Survivors once admitted are never removed; hence c is still present when a is scanned. Transitivity gives a→c, so a is discarded. Thus every nonsink is discarded, and every sink survives. □

Unlike the full graph, the scan needs no full candidate-by-candidate adjacency matrix. In the implementation it computes an array of candidate-vs-current-survivor comparisons for one candidate at a time, reusing the original cross-family Gram matrices. Both policies can be expensive; fewer comparisons need not mean less runtime or even smaller memory in all implementations.

## 3. Matched synthetic verification

Generate deterministic integer libraries with dimension 32, three families, 24 or 64 candidates per family, five regimes and ten fixed seeds per size/regime. The multi-cluster bank constructs four shared core vectors per family and private nuisance coordinates disjoint between families. For this bank the nuisance-free representative of a core dominates its variants, but a single minimum-score anchor need not dominate other cores. Duplicate-tie banks repeat each prototype four times and shuffle indices. Other banks are random dense, sparse, and equal-single-score sign codewords.

All four compared methods precompute the same exact cross Gram matrices, then use exact broadcast cost arrays over retained triples. Eager keeps every candidate, anchor uses one retained minimum single-score candidate per family, graph computes the complete uniform-dominance relation, and frontier uses the survivor-only scan. Integer inputs have |coordinate|≤8 and dimension 32, so all direct energy and intermediate array magnitudes are safely within signed 64-bit bounds.

The independent reference loops over the first family and evaluates direct residual squared norm arrays across the other two. It covers **13,798,400 combinations across 100 fixtures**. All 400 method-instance minimizers matched in exact score and lexicographic indices. Every frontier matched the full graph survivor indices exactly; every graph survivor set was a subset of the anchor survivors. Duplicate-tie cases additionally verified that any survivor with identical earlier vector entries would fail the test. Each full graph arc was checked for the predicted potential orientation.

| Size / regime | Eager triples | Single anchor | Full graph and frontier |
|---|---:|---:|---:|
| 24 random | 138,240 | 137,664 | 137,088 |
| 24 sparse | 138,240 | 73,690 | 54,162 |
| 24 multi-cluster | 138,240 | 68,590 | 640 |
| 24 duplicate ties | 138,240 | 87,318 | 2,052 |
| 24 sign codewords | 138,240 | 138,240 | 138,240 |
| 64 random | 2,621,440 | 2,621,440 | 2,621,440 |
| 64 sparse | 2,621,440 | 1,989,878 | 1,575,059 |
| 64 multi-cluster | 2,621,440 | 1,176,490 | 640 |
| 64 duplicate ties | 2,621,440 | 2,269,810 | 40,960 |
| 64 sign codewords | 2,621,440 | 2,621,440 | 2,621,440 |
| **Total** | **13,798,400** | **11,184,560** | **7,191,721** |

Full graph computes 700,800 ordered candidate comparisons including diagonals; frontier computes 228,503 comparisons (67.39% fewer). This count compares actual work of these particular implementations: an oriented graph implementation could already avoid diagonals and one direction. In the 64 multi-cluster bank, the full graph performs 122,880 comparisons and frontier 6,030. All three families retain four candidates per fixture, down from 49 per family with one anchor. Their 640 ranked triples correspond to exactly 10×4³, not approximate screening.

## 4. Timed results, including negative outcomes

One x86-64 development-host run with NumPy 2.3.5 and environment thread settings OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1 executed three timed repeats for each policy on each same frozen fixture, rotating policy execution order by seed and repeat. Timing includes single-score and Gram construction, certificates, filtering and winner selection; independent direct reference checking and synthetic input generation are excluded. Values below are medians across fixture-level timing medians, microseconds.

| Size / regime | Eager | Anchor | Full graph | Frontier |
|---|---:|---:|---:|---:|
| 24 random | 170.76 | 270.50 | 472.28 | 1,648.32 |
| 24 sparse | 207.83 | 246.35 | 375.06 | 1,699.47 |
| 24 multi-cluster | 236.91 | 288.29 | 494.19 | 1,849.54 |
| 24 duplicate ties | 240.73 | 294.58 | 492.57 | 1,906.30 |
| 24 sign codewords | 240.14 | 334.61 | 563.00 | 2,192.02 |
| 64 random | 3,233.92 | 3,274.34 | 5,914.65 | 10,672.44 |
| 64 sparse | 3,217.40 | 2,523.89 | 4,707.66 | 8,293.09 |
| 64 multi-cluster | 3,807.50 | 1,507.41 | 3,134.38 | 5,362.99 |
| 64 duplicate ties | 3,650.56 | 3,198.17 | 3,552.48 | 5,802.60 |
| 64 sign codewords | 3,292.91 | 3,326.25 | 5,882.63 | 10,365.82 |

The frontier never beats eager even on one matched fixture median of this run, and is slower at all ten bank medians. The full graph is faster than eager on all ten 64 multi-cluster fixtures, but anchor is faster still; anchor also beats eager on all ten 64 sparse fixtures. Graph's largest exact combinatorial reduction therefore does not establish a wall-time win against a cheaper partial certificate. Possible future comparisons include batched survivor scanning, typed compiled loops, direct duplicate hashing, and an optimized streaming baseline. They are not measured by these experiments. The current evidence favors the cheap anchor or eager policy unless a separately tested representation makes the fuller graph useful.

## 5. Scope and reproducibility

The results apply to finite additive corrections with independent family choices; if feasibility is coupled by locks, cancellation or other constraints, replacement preservation of feasibility must be proved before deleting candidates. This elementary exact partial-order construction has no global optimization, novelty, model-training or Omega claim. Timings describe these tested implementations on one host; they are not universal speed or memory measurements and not a comparison against all optimized ranking implementations.

Companion verifier `verify.py` SHA-256 `63f2eafce662ef0434bc2b97106c54b3c1a0a656f989cb6c6393af0866240a7a`. Recorded output `results.json` SHA-256 `3b7e69196d1f872f3fc6a68a965b3cc0033f9c859109fdafca9995220f2d8785`; timing fields vary by run. Reproduce using Python 3 and NumPy with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

## Appendix: complete verifier

```python
#!/usr/bin/env python3
"""Uniform dominance frontier in exact finite additive correction ranking."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32
MODES=("random","sparse","multicluster","duplicate_ties","no_dominance")

def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-5,6,size=D,dtype=np.int64)
    if mode=="random":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="sparse":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.15) for _ in range(3)]
    elif mode=="multicluster":
        # Four shared core prototypes, private nuisance coordinates per family.
        # A nuisance-free prototype strictly dominates variants of its own core.
        r=np.zeros(D,dtype=np.int64)
        r[8:]=1
        cores=np.repeat(np.array([[4,4],[4,-4],[-4,4],[-4,-4]],dtype=np.int64),4,axis=1)
        vs=[]
        for p in range(3):
            a=np.zeros((n,D),dtype=np.int64)
            for k in range(n):
                core=k%4;a[k,:8]=cores[core]
                if k>=4:
                    a[k,8+8*p:16+8*p]=rng.integers(1,3,size=8,dtype=np.int64)
            # Randomize actual candidate indices, not cluster structure.
            vs.append(a[rng.permutation(n)])
    elif mode=="duplicate_ties":
        r=np.zeros(D,dtype=np.int64)
        vs=[]
        for _ in range(3):
            bank=rng.integers(-6,7,size=(n//4,D),dtype=np.int64)
            a=np.repeat(bank,4,axis=0);vs.append(a[rng.permutation(n)])
    elif mode=="no_dominance":
        r=np.zeros(D,dtype=np.int64)
        vs=[2*rng.integers(0,2,size=(n,D),dtype=np.int64)-1 for _ in range(3)]
    else:raise ValueError(mode)
    assert max(np.max(np.abs(v)) for v in [r,*vs])<=8
    return r,vs

def scores(r,vs):return [2*(v@r)+np.sum(v*v,axis=1) for v in vs]

def solve(r,vs,policy):
    ss=scores(r,vs); G={}
    for i,j in itertools.combinations(range(3),2):
        G[i,j]=vs[i]@vs[j].T;G[j,i]=G[i,j].T
    keeps=[];checks=0
    for i in range(3):
        idx=np.arange(len(vs[i]),dtype=np.int64);others=[j for j in range(3) if i!=j]
        n=len(idx)
        # Uniform exact minimum difference across the other independent families.
        # Orient every dominance edge toward strictly lower lexicographic potential.
        phi=ss[i]+2*sum(G[i,j][:,0] for j in others)
        if policy=="eager":keep=idx
        elif policy=="anchor":
            b=int(np.argmin(ss[i]));lb=ss[i]-ss[i][b]
            for j in others:lb=lb+2*(G[i,j]-G[i,j][b]).min(axis=1)
            drop=(lb>0)|((lb==0)&(idx>b));assert not drop[b]
            keep=idx[~drop];checks+=n
        elif policy=="graph":
            lb=ss[i][:,None]-ss[i][None,:]
            for j in others:
                g=G[i,j];lb=lb+2*(g[:,None,:]-g[None,:,:]).min(axis=2)
            arc=(lb>0)|((lb==0)&(idx[:,None]>idx[None,:]))
            potential_order=(phi[:,None]>phi[None,:])|((phi[:,None]==phi[None,:])&(idx[:,None]>idx[None,:]))
            assert not np.any(arc&~potential_order)
            keep=idx[~arc.any(axis=1)];checks+=n*n
        elif policy=="frontier":
            order=np.lexsort((idx,phi));survivors=[]
            for a0 in order:
                a=int(a0)
                if survivors:
                    b=np.array(survivors,dtype=np.int64)
                    lb=ss[i][a]-ss[i][b]
                    for j in others:lb=lb+2*(G[i,j][a]-G[i,j][b]).min(axis=1)
                    checks+=len(b)
                    if np.any((lb>0)|((lb==0)&(a>b))):continue
                survivors.append(a)
            keep=np.array(sorted(survivors),dtype=np.int64)
        else:raise ValueError(policy)
        assert len(keep)>0;keeps.append(keep)
    x,y,z=[s[k] for s,k in zip(ss,keeps)]
    ab=G[0,1][np.ix_(keeps[0],keeps[1])]
    ac=G[0,2][np.ix_(keeps[0],keeps[2])]
    bc=G[1,2][np.ix_(keeps[1],keeps[2])]
    cost=x[:,None,None]+y[None,:,None]+z[None,None,:]+2*(ab[:,:,None]+ac[:,None,:]+bc[None,:,:])
    pos=np.unravel_index(int(np.argmin(cost)),cost.shape)
    best=(int(cost[pos]),tuple(int(k[p]) for k,p in zip(keeps,pos)))
    return best,tuple(tuple(int(x) for x in k) for k in keeps),checks

def direct(r,vs):
    e=int(r@r);best=None
    for i,a in enumerate(vs[0]):
        t=r[None,None,:]+a[None,None,:]+vs[1][:,None,:]+vs[2][None,:,:]
        vals=np.sum(t*t,axis=2)-e;j,k=np.unravel_index(int(np.argmin(vals)),vals.shape)
        row=(int(vals[j,k]),(i,int(j),int(k)))
        best=row if best is None else min(best,row)
    return best

def main():
    policies=("eager","anchor","graph","frontier");result={}
    for n in (24,64):
        for mode in MODES:
            checks=[];saved=[];time_rows=[];winner=[]
            for seed in range(10):
                r,vs=generate(mode,n,31400+seed)
                outs=[solve(r,vs,p) for p in policies]
                best=direct(r,vs);assert all(out[0]==best for out in outs)
                assert outs[2][1]==outs[3][1]
                assert all(set(g)<=set(a) for g,a in zip(outs[2][1],outs[1][1]))
                if mode=="duplicate_ties":
                    # Any retained vector with exact duplicate must use smallest index.
                    for V,K in zip(vs,outs[2][1]):
                        for a in K:assert a==next(i for i,b in enumerate(V) if np.array_equal(V[a],b))
                times={p:[] for p in policies}
                for rep in range(3):
                    rot=(seed+rep)%4
                    for p in policies[rot:]+policies[:rot]:
                        t=time.perf_counter_ns();o=solve(r,vs,p);dt=time.perf_counter_ns()-t
                        assert o[0]==best and o[1]==outs[policies.index(p)][1]
                        times[p].append(dt)
                time_rows.append([statistics.median(times[p])/1000 for p in policies])
                saved.append([tuple(len(k) for k in o[1]) for o in outs]);checks.append([o[2] for o in outs])
            result[f"{n}_{mode}"]={"fixtures":len(saved),"candidate_triples":[sum(int(np.prod(row[i])) for row in saved) for i in range(4)],"mean_survivors_by_family":[[round(sum(row[i][f] for row in saved)/len(saved),2) for f in range(3)]for i in range(4)],"certificate_comparisons":[sum(row[i] for row in checks) for i in range(4)],"median_fixture_wall_us":[round(statistics.median(row[i] for row in time_rows),2) for i in range(4)],"matched_fixture_win_count_vs_eager":[sum(row[i]<row[0] for row in time_rows) for i in range(4)]}
    print(json.dumps({"numpy":np.__version__,"dimension":D,"size_modes":[24,64],"fixtures":100,"policies":policies,"groups":result},indent=2))
if __name__=="__main__":main()

```
