# Exact signed-pair lattice projections for locked correction ranking

**Group 13 — working paper, December 24, 2026.** Elementary exact finite certificate with independently checked synthetic evidence. No novelty or peer-review claim.

## Abstract

Ordinary block-sum projections are blind to pair-opposed residuals. We give a signed-pair remedy: the sharp attainable integer energy lower bound conditioned on either a pair sum or a pair difference is the same parity-corrected quadratic. Combining disjoint pairs yields a feasible-tuple screening rule. We additionally choose signs from exact second moments of finite correction libraries and examine the componentwise maximum of both signed bounds. Across 80 synthetic fixtures all 400 policy-instance minima agree with independent direct exhaustive enumeration. Screening costs and limitations are reported; no full optimizer or timing generalization is asserted.

## 1. Sharp pair certificate

Let integer coordinates be a,b, and let s be either +1 or -1. Condition on z=a+s b. Put w=a-s b. Then 2(a²+b²)=z²+w², and w and z have the same parity. Accordingly w² is at least 0 when z is even and at least 1 when z is odd. Conversely, for any integer z take w=0 if z is even and w=1 otherwise, and recover a=(z+w)/2, b=s(z-w)/2. Both are integers. Therefore the exact minimum is

    h(z) = (z² + (z mod 2))/2.

Here mod 2 is the nonnegative parity remainder, valid even for negative z. This attains an integer exactly. An independent bounded enumeration of the pair minima checks both signs for z=-32,...,32 (130 cases). The construction is a statement about unrestricted integer completions, not necessarily a completion within a finite candidate library or an additive lock.

For an even-dimensional integer residual X partitioned into adjacent pairs, any choice of sign s_i yields

    ||X||² >= sum_i h(X_(2i) + s_i X_(2i+1)).

This is sharp with respect to the signed-pair observables alone because the pairs are disjoint. Since both signs are admissible, the per-pair maximum

    ||X||² >= sum_i max(h(X_(2i)+X_(2i+1)), h(X_(2i)-X_(2i+1)))

dominates every single-sign choice. From the Pythagorean identity, both full signed summaries recover exact energy using the sum of squares divided by two; the maximum construction is merely a lower bound. Opposite pairs (a,-a) have zero sum but difference 2a; the difference bound is exact for them. Conversely equal pairs (a,a) are blind under difference alone, so no fixed sign dominates uniformly.

## 2. Deterministic adaptive sign without tuple enumeration

Let residual X=r+V1+V2+V3, where each correction is independently sampled uniformly from its own finite library of common size n. For any particular sign and pair, denote the scalar feature of r by r_s and the feature values in library j by t_jk. Write S_j=sum_k t_jk and Q_j=sum_k t_jk². Expanding the expectation by independence gives

    n² E[(r_s + sum_j t_j)²]
      = (n r_s + sum_j S_j)² + sum_j(n Q_j-S_j²).

Select the sign with the greater expression for each pair, choosing plus on equality. This is exact integer arithmetic. The independent brute-force computation in moment_check.py enumerates every n=3 Cartesian tuple across forty fixtures, and matches all 640 per-pair sign decisions. The sign rule ignores the lock, so it is a heuristic for larger captured squared projections, not a claim of optimal pruning on the feasible set. Once chosen, the sign remains fixed for that fixture; exactness comes only from the valid lower bound above. The componentwise maximum avoids a fixed-sign choice, at the cost of twice as many projected components.

## 3. Locked ranking and independent reference

The test problem is synthetic: three finite integer-vector libraries in dimension 32. A triple is feasible when the sum of its three corrections in the first eight coordinates is zero. Grouping each library by its integer lock signature gives an exact feasible join. The reference independently enumerates every Cartesian tuple by forming direct residual vectors and checking the raw lock, then squares residual coordinates to obtain the exact minimum. Lexicographic ties are resolved by the tuple indices. The tested policies share an independent-term seed (an exact scored feasible incumbent), discard only candidates whose lower bounds strictly exceed that incumbent, and use the same exact Gram expansion for all remaining candidates. The seed is counted exactly once; candidates tied with its objective remain eligible. This preserves the exact optimum and its lexicographic index. No candidate-generation or dominance assumption about arbitrary constraints is needed, since only actually joined feasible tuples are screened.

Across 11,038,720 Cartesian lock checks (including repeated synthetic fixtures), the independently verified feasible tuple count was 3,089,398. Directly evaluated feasible residuals check every proposed bound, and every returned policy minimum matches. Both summary parity and full signed Pythagorean energy are checked on the same residuals. The maxpair candidate survivors are a subset of every other screened policy's survivors.

## 4. Results

The 80 fixtures are eight seeds for each of five synthetic modes and two library sizes. Counts below include the incumbent. Timing is the median of each fixture's three order-rotated repeats, then the group median, in microseconds for the full Python/NumPy solve (join, Gram products, projections and final selection). Host is shared and timing is descriptive only.

| Fixture group | eager | sum | difference | adaptive | maxpair | median wall µs (same order) |
|---|---:|---:|---:|---:|---:|---|
| 24_dense | 2785 | 2371 | 2338 | 2003 | 828 | 434.7 / 603.6 / 607.5 / 734.2 / 697.1 |
| 24_block_aligned | 7507 | 3343 | 7507 | 3343 | 3343 | 696.2 / 1041.4 / 1047.2 / 1199.8 / 1337.0 |
| 24_pair_opposed | 110592 | 110592 | 14837 | 14837 | 14837 | 7946.1 / 13146.5 / 13318.5 / 13786.3 / 18035.9 |
| 24_sparse_unit | 21089 | 7635 | 7314 | 1772 | 524 | 1613.2 / 2303.5 / 2334.6 / 2360.2 / 2861.0 |
| 24_mixed | 12090 | 7528 | 9008 | 7331 | 4579 | 1002.9 / 1448.5 / 1483.9 / 1536.6 / 1794.6 |
| 64_dense | 54907 | 43552 | 42044 | 38312 | 17019 | 5061.3 / 8287.1 / 7562.2 / 6711.5 / 9520.3 |
| 64_block_aligned | 145511 | 40485 | 145511 | 40485 | 40485 | 12160.5 / 22193.7 / 23218.6 / 19361.1 / 25356.8 |
| 64_pair_opposed | 2097152 | 2097152 | 197317 | 197317 | 197317 | 151701.5 / 244907.8 / 244742.0 / 247741.2 / 349803.3 |
| 64_sparse_unit | 407228 | 110629 | 91089 | 19300 | 5915 | 30966.9 / 52939.4 / 57569.1 / 47096.9 / 69321.6 |
| 64_mixed | 230537 | 130911 | 173354 | 125998 | 61886 | 16334.9 / 26750.9 / 24770.3 / 22796.4 / 34582.1 |

Total exact scores, same order: [3089398, 2554198, 690319, 450698, 346733]. Projected component evaluations: [0, 49429088, 49429088, 49429088, 98858176]. Matched fixture timing wins versus eager: [0, 0, 0, 2, 0]. Every screened group median was slower than eager, although adaptive won two individual matched fixtures. Pair-opposed sum screening removed zero candidates; difference and adaptive scores were 14,837/110,592 in the n=24 bank and 197,317/2,097,152 in the n=64 bank. All results are recorded, including unfavorable modes; fewer exact score lookups do not imply runtime acceleration. Adaptive is based on unconditional moments, so it can lose to either fixed sign on the locked set. Maxpair spends more work and does not dominate every algorithm's wall time. Pair-opposed and block-aligned modes are deliberately structured; no typical-distribution claim follows. These are bounded synthetic integer inputs (coordinate magnitudes ≤5; residual ≤20), so all computations fit signed int64. General integer arithmetic would be necessary beyond these explicit sizes.

## 5. Reproduction

Save these scripts as verify.py and moment_check.py. Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify.py` and `python moment_check.py`. NumPy is required. Wall timings vary; all mathematical counts are exact.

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
def features(x,sign):
    return x[...,::2]+sign*x[...,1::2]
def lb(z):
    return np.sum((z*z+(z%2))//2,axis=-1)
def adaptive(r,vs):
    n=len(vs[0]);assert all(len(v)==n for v in vs)
    def moment(sign):
        ts=[features(v,sign) for v in vs]
        sums=[t.sum(axis=0) for t in ts]
        return (n*features(r,sign)+sum(sums))**2+sum(n*np.sum(t*t,axis=0)-s*s for t,s in zip(ts,sums))
    return np.where(moment(1)>=moment(-1),1,-1)
def independent(r,vs):
    best=None;count=0;W=vs[1][:,None,:]+vs[2][None,:,:];sign=adaptive(r,vs)
    for i,a in enumerate(vs[0]):
        corr=a[None,None,:]+W;mask=corr[:,:,:8].sum(axis=2)==0
        if not mask.any():continue
        x=(r[None,None,:]+corr)[mask];v=np.sum(x*x,axis=1);j,k=np.argwhere(mask)[int(np.argmin(v))]
        rec=(int(v.min()),(i,int(j),int(k)));best=rec if best is None else min(best,rec);count+=len(v)
        plus,minus=features(x,1),features(x,-1)
        assert np.array_equal(np.sum(plus*plus+minus*minus,axis=1)//2,v)
        for s in [1,-1,sign]:
            assert np.all(lb(features(x,s))<=v)
        assert np.all(np.sum(np.maximum(plus*plus+plus%2,minus*minus+minus%2)//2,axis=1)<=v)
    return best,count
def solve(r,vs,policy):
    ids=feasible(vs);n=len(ids)
    if not n:return None,0,0,0
    costs=[2*(v@r)+np.sum(v*v,axis=1) for v in vs];E=int(r@r)
    G={(i,j):vs[i]@vs[j].T for i,j in itertools.combinations(range(3),2)}
    def score(js):return E+sum(costs[i][js[:,i]] for i in range(3))+2*sum(G[i,j][js[:,i],js[:,j]] for i,j in G)
    def best(vals,js):
        p=int(np.argmin(vals));return int(vals[p]),tuple(map(int,js[p]))
    if policy=='eager':return best(score(ids),ids),n,0,0
    p=int(np.argmin(sum(costs[i][ids[:,i]] for i in range(3))));seed=ids[p:p+1];old=best(score(seed),seed);ids=np.delete(ids,p,axis=0)
    def projected(s):
        P=[features(v,s) for v in vs];return features(r,s)+sum(P[i][ids[:,i]] for i in range(3))
    if policy=='maxpair':
        x,y=projected(1),projected(-1);bound=np.sum(np.maximum(x*x+x%2,y*y+y%2)//2,axis=1);work=x.size+y.size
    else:
        s={'sum':1,'difference':-1}.get(policy)
        if s is None:s=adaptive(r,vs)
        x=projected(s);bound=lb(x);work=x.size
    ids=ids[bound<=old[0]]
    return (old if not len(ids) else min(old,best(score(ids),ids))),len(ids)+1,work,int(n-len(ids)-1)
def theorem_check():
    checked=0
    for s in (1,-1):
        for z in range(-32,33):
            vals=[a*a+b*b for a in range(-32,33) for b in range(-32,33) if a+s*b==z]
            assert min(vals)==(z*z+z%2)//2
            checked+=1
    return checked
def main():
    pol=('eager','sum','difference','adaptive','maxpair');out={}
    for n in (24,64):
        for mode in MODES:
            obs=[];timing=[];none=0
            for seed in range(8):
                args=generate(mode,n,31990+seed);ref,count=independent(*args);none+=ref is None
                x=[solve(*args,p) for p in pol]
                assert all(a[0]==ref for a in x) and x[0][1]==count
                assert x[-1][1]<=min(a[1] for a in x[1:-1])
                times={p:[] for p in pol}
                for rep in range(3):
                    rot=(seed+rep)%len(pol)
                    for p in pol[rot:]+pol[:rot]:
                        t=time.perf_counter_ns();o=solve(*args,p);dt=time.perf_counter_ns()-t
                        assert o==x[pol.index(p)];times[p].append(dt)
                obs.append(x);timing.append([statistics.median(times[p])/1000 for p in pol])
            out[f'{n}_{mode}']={'fixtures':len(obs),'infeasible':none,'exact_scores':[sum(x[i][1] for x in obs) for i in range(len(pol))],'projected_components':[sum(x[i][2] for x in obs) for i in range(len(pol))],'median_fixture_wall_us':[round(statistics.median(x[i] for x in timing),2) for i in range(len(pol))],'matched_fixture_wins_vs_eager':[sum(x[i]<x[0] for x in timing) for i in range(len(pol))]}
    print(json.dumps({'numpy':np.__version__,'dimension':D,'policies':pol,'tuples':40*(24**3+64**3),'fixtures':80,'independent_pair_min_checks':theorem_check(),'groups':out},indent=2))
if __name__=='__main__':main()
```

```python
"""Independent exact brute-force check of adaptive sign decisions."""
import verify, numpy as np, itertools
count=0
for mode in verify.MODES:
 for seed in range(8):
  r,vs=verify.generate(mode,3,490+seed)
  x=np.array([r+vs[0][i]+vs[1][j]+vs[2][k] for i,j,k in itertools.product(range(3),repeat=3)])
  z=x[:,::2];w=x[:,1::2]
  signs=np.where(np.sum((z+w)**2,axis=0)>=np.sum((z-w)**2,axis=0),1,-1)
  assert np.array_equal(signs,verify.adaptive(r,vs))
  count+=16
print('Independent exact moment sign comparisons',count)
```

Exact results and measured timings:

```json
{
  "numpy": "2.3.5",
  "dimension": 32,
  "policies": [
    "eager",
    "sum",
    "difference",
    "adaptive",
    "maxpair"
  ],
  "tuples": 11038720,
  "fixtures": 80,
  "independent_pair_min_checks": 130,
  "groups": {
    "24_dense": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        2785,
        2371,
        2338,
        2003,
        828
      ],
      "projected_components": [
        0,
        44432,
        44432,
        44432,
        88864
      ],
      "median_fixture_wall_us": [
        434.66,
        603.63,
        607.47,
        734.17,
        697.11
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_block_aligned": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        7507,
        3343,
        7507,
        3343,
        3343
      ],
      "projected_components": [
        0,
        119984,
        119984,
        119984,
        239968
      ],
      "median_fixture_wall_us": [
        696.18,
        1041.37,
        1047.16,
        1199.75,
        1337.02
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_pair_opposed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        110592,
        110592,
        14837,
        14837,
        14837
      ],
      "projected_components": [
        0,
        1769344,
        1769344,
        1769344,
        3538688
      ],
      "median_fixture_wall_us": [
        7946.1,
        13146.53,
        13318.46,
        13786.34,
        18035.91
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_sparse_unit": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        21089,
        7635,
        7314,
        1772,
        524
      ],
      "projected_components": [
        0,
        337296,
        337296,
        337296,
        674592
      ],
      "median_fixture_wall_us": [
        1613.2,
        2303.52,
        2334.59,
        2360.24,
        2860.98
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_mixed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        12090,
        7528,
        9008,
        7331,
        4579
      ],
      "projected_components": [
        0,
        193312,
        193312,
        193312,
        386624
      ],
      "median_fixture_wall_us": [
        1002.88,
        1448.46,
        1483.94,
        1536.57,
        1794.62
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "64_dense": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        54907,
        43552,
        42044,
        38312,
        17019
      ],
      "projected_components": [
        0,
        878384,
        878384,
        878384,
        1756768
      ],
      "median_fixture_wall_us": [
        5061.32,
        8287.08,
        7562.25,
        6711.51,
        9520.34
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        1,
        0
      ]
    },
    "64_block_aligned": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        145511,
        40485,
        145511,
        40485,
        40485
      ],
      "projected_components": [
        0,
        2328048,
        2328048,
        2328048,
        4656096
      ],
      "median_fixture_wall_us": [
        12160.53,
        22193.66,
        23218.56,
        19361.11,
        25356.75
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "64_pair_opposed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        2097152,
        2097152,
        197317,
        197317,
        197317
      ],
      "projected_components": [
        0,
        33554304,
        33554304,
        33554304,
        67108608
      ],
      "median_fixture_wall_us": [
        151701.53,
        244907.82,
        244742.02,
        247741.18,
        349803.26
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "64_sparse_unit": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        407228,
        110629,
        91089,
        19300,
        5915
      ],
      "projected_components": [
        0,
        6515520,
        6515520,
        6515520,
        13031040
      ],
      "median_fixture_wall_us": [
        30966.91,
        52939.38,
        57569.09,
        47096.9,
        69321.58
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        1,
        0
      ]
    },
    "64_mixed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        230537,
        130911,
        173354,
        125998,
        61886
      ],
      "projected_components": [
        0,
        3688464,
        3688464,
        3688464,
        7376928
      ],
      "median_fixture_wall_us": [
        16334.9,
        26750.87,
        24770.28,
        22796.44,
        34582.07
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    }
  }
}
```
