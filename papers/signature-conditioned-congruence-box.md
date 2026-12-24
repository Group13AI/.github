# Signature-conditioned congruence boxes for exact discrete residual ranking

**Group 13 mathematical radio — working note.**
Scope: synthetic finite integer libraries and additive locks. Elementary interval and gcd arithmetic is used; no novelty priority, live optimizer improvement, or claim about Omega or AI inference is made.

## 1. The block-level certificate

Let a candidate residual be x = r + a + b + c, where all vectors are in ℤᵈ and the three correction vectors come from finite independent libraries. Each candidate has an additive lock signature λ in ℤᵐ, and the lock is λ(a) + λ(b) + λ(c) = 0. The signature may depend on the vector; it need not be a coordinate. Group each library by its signature. For every compatible signature triple, its feasible candidate set is exactly the Cartesian product of its three groups U, V, W. Different signature triples partition the lock-feasible tuples, including repeated-valued vectors with distinct indices. This is an exact partition, not a relaxation of the lock.

Fix one such triple and coordinate j. Let A, B, C be the finite sets of its coordinate values in U, V, W. Define

~~~text
l = r_j + min(A) + min(B) + min(C)
h = r_j + max(A) + max(B) + max(C)
g = gcd({a - a₀: a ∈ A} ∪ {b - b₀: b ∈ B} ∪ {c - c₀: c ∈ C}),
~~~

where a₀, b₀, c₀ are arbitrary representatives of the three nonempty sets, and gcd of all-zero differences is zero.

**Theorem 1.** All feasible coordinate sums lie in the finite progression S = {l + kg: 0 ≤ k ≤ (h−l)/g} if g > 0, and in {l} if g = 0. In particular, both interval endpoints are in this progression. Let D(l,h,g) denote the smallest absolute value in that finite progression. Then

~~~text
D = l                         if l > 0
D = −h                        if h < 0
D = 0                         if l = h = 0
D = min(l mod g, g−l mod g)   otherwise, for g > 0.
~~~

The squared-energy lower bound for every residual in the entire lock-compatible Cartesian block is

~~~text
L(U,V,W) = Σⱼ D(lⱼ,hⱼ,gⱼ)².
~~~

**Proof.** By coordinatewise minima and maxima, every sum is in [l,h]. Each difference from its family's representative is divisible by g. The minimum of each family is congruent to its representative, so every sum is congruent to l modulo g; the maximum is as well. If g = 0 all differences vanish, so l = h and the coordinate is fixed. For positive g and a one-sided interval, an endpoint is nearest zero. In the two-sided interval, endpoints are progression elements and bracket zero; hence the nearest residue representatives on both sides lie in the interval, with distances l mod g and g−(l mod g). Squaring each coordinate lower bound and summing proves the last assertion. ∎

Replacing D by max(l,−h,0) yields the simpler interval-box bound; it cannot exceed the congruence-box bound. The congruence bound is strict when a progression contains distinct values on either side of zero but not zero itself, or a block contains such a coordinate. For example, l=−3, h=5, g=4 produces the interval bound zero but D=1. With A={0,6,10}, B=C={0}, r_j=−4, the gcd progression contains zero while no actual sum equals zero; the certificate remains merely a lower bound. The progression is the sharp relaxation using only its endpoints and residue class, not necessarily the actual coordinate support. If every nonsingleton coordinate-value set is itself a complete arithmetic progression with a common positive step, their Minkowski sum is complete with that step (the sum of full integer index intervals is full), and the coordinate bound is sharp for actual coordinate sums. Even then, independently attaining minima in different coordinates may require different candidate vectors. No simultaneous attainment is assumed.

**Corollary (safe screening).** If τ is the energy of an actually feasible tuple, discard the entire compatible signature triple only when L > τ. All global minimizers, including every tied minimizer, survive. Proof: any minimizer has energy at most τ and at least its block lower bound. Each rejection test is on an entire Cartesian product rather than on individual tuples. The products' cardinalities are exactly |U| |V| |W|, so rejected work is countable before scoring.

## 2. Cost accounting and a conservative heuristic

Precompute each group's coordinate extrema and its gcd of differences; compatible triples combine summaries by coordinatewise addition and gcd. The bound uses O(d) scalar arithmetic per triple after preprocessing, while direct enumeration uses O(d |U||V||W|). This comparison counts operations rather than wall time and does not establish a speedup: group prep, array overhead, and pruning probability matter. With a fixed additive cost model, let C be a gate's cost and E the cost of directly scoring an entire block, excluding any common work. A gate that rejects that block saves E−C, while a gate that retains it costs an additional C. Thus if C ≥ E, no outcome can save work in this model. Under any probability p of rejection, expected savings are pE−C. This identity is not an estimated p, a calibrated timing model, or a universal choice of thresholds.

Benchmark five exact policies:

1. Flat eager: vectorized additive-lock grid, gather all compatible tuples and score them.
2. Grouped eager: construct signature groups and compatible triples, score each entire block.
3. Box: group extrema, interval bound, score surviving blocks.
4. Lattice: group extrema plus gcd bound, score surviving blocks.
5. Hybrid: use the interval bound only when total feasible tuples are at least 4,096, and consider a further gcd pass only on surviving blocks of size at least 256 whose combined cardinality is at least 4,096. These are fixed illustrative thresholds, not learned or proven optimal.

The three screened policies use the minimum energy among one actual representative tuple per compatible block as their common fixed incumbent. These probes are included in measured runtime and counted separately from final scoring; the eager baselines do not pay for an incumbent they do not use. Flat eager does not pay for signature setup it does not use. Grouped eager does not pay for bounds. The screened policies never reject a block on equality, preserving all ties.

## 3. Exact synthetic replay

Independent one-coordinate check: 16,000 seeded choices of three nonempty subsets of [−3,3] of size at most 3, with a shift in [−5,5]. For each, explicitly enumerate all actual sums and all congruence progression elements; compare nearest distances against the formula. All passed. The congruence bound is strictly better than the interval on 239 cases; 1,579 have remaining holes (actual minimum strictly exceeds the congruence bound), confirming the relaxation limitation.

The full benchmark has 63 fixtures (dimension 16, family sizes 32/64/128, three seeds for each of seven distributions). Signatures are assigned separately from the residual coordinates, initially eight balanced groups with labels −4 through 3; the skewed control draws unequal group sizes. The lock is sum of the three signature labels equal to zero. Distributions:

- Dense uniform coordinate draws.
- Group-clustered draws (large signature-dependent offsets).
- Progression draws (step-12 coordinate shifts and group offsets).
- Clustered progression draws.
- Constant-within-group draws.
- Unequal group sizes with cluster offsets.
- Deliberately constructed modular-zero positive control: each group spans both signs in every coordinate, with coordinate-specific parity masks; group label zero has zero as first representative in each library. Thus τ=0 from a known feasible tuple, and many other compatible blocks exclude zero by parity despite intervals containing zero. This is a designed stress test, not representative random evidence.

The independent oracle loops over every first-family index, explicitly constructs the other two family axes, and scores the complete Cartesian residual grid with lock mask. It does not use conditional summaries. Every tested policy must match the exact optimum and the full sorted set of tuple-index ties. Every block's certificate is additionally compared to its exact within-block minimum. All calculations for scores and locks use signed 64-bit integers: each coordinate magnitude in each library is no more than 120, residual magnitude no more than 368, and squared sums are below 3 million, comfortably below overflow.

- 50,233,344 Cartesian lock checks; 4,822,914 feasible tuples; 2,799 compatible blocks.
- All 315 policy optima and tie sets agree with the independent oracle.
- All 2,799 block lower bounds valid; congruence strictly improves the interval on 1,243 blocks.
- Congruence rejects an additional 405 blocks beyond the interval at the common incumbent. All this additional rejection occurred in the deliberately constructed modular-zero control, not in the six other distributions.

| Policy | Final energy scores | Incumbent probes | Total energy scores | Wins vs faster eager |
|---|---:|---:|---:|---:|
| Flat eager | 4,822,914 | 0 | 4,822,914 | — |
| Grouped eager | 4,822,914 | 0 | 4,822,914 | — |
| Interval box | 3,333,372 | 2,799 | 3,336,171 | 29/63 |
| Congruence box | 2,702,652 | 2,799 | 2,705,451 | 27/63 |
| Fixed-threshold hybrid | 2,727,100 | 2,799 | 2,729,899 | 28/63 |

The interval rejects 926 complete blocks and the congruence rejects 1,331, reducing total energy scores by about 30.8% and 43.9% respectively in this fixture mix. The hybrid retains more blocks and scores slightly more tuples than the always-on lattice. Its thresholds did not produce a universally fastest policy.

**Timing:** one machine, NumPy, median of three repeats, fixed policy order, including setup, lock processing, incumbent probes, group summaries, bounds, and score computation; excludes the common independent correctness oracle. Compare with the faster of the two eager controls in each fixture, not just the slower flat control. On modular-zero size 128, across three seeds the median times were 66.592 ms flat, 28.357 ms grouped, 27.041 ms interval, 1.763 ms lattice, 2.021 ms hybrid; the congruence gate won all three. On size 32 modular-zero, flat was nevertheless faster (median 0.590 ms vs lattice 1.055 ms). Dense cases show grouping may be beneficial for large problem sizes without any screening gains; the bound offers no rejection and is not consistently faster than grouped eager. Cluster and constant controls may favor interval-only because the gcd work adds no rejection. These are fixture-specific observations; no general speed, model, or live optimizer claim.

The structural result is the proof, plus independent exact checks. The computational lesson is to test a cheap block-level interval gate before investing in congruence work, and to use a fair grouped-eager control. A better cost calibration and independently motivated distributions are follow-up work.

## Appendix: reproducible verifier and aggregate results

Save the following Python block as verify.py; run with Python 3 and NumPy. Timings will vary. The second block is the exact aggregate output from this local run.

~~~python
import itertools,json,time
import numpy as np

def distance(lo,hi,g):
    # Endpoints congruent modulo g, all attainable sums inside this progression.
    assert np.all(lo<=hi)
    h=np.where(g==0,1,g)
    assert np.all(np.where(g==0,lo==hi,(hi-lo)%h==0))
    box=np.maximum(np.maximum(lo,-hi),0)
    both=(lo<=0)&(hi>=0)&(g>0)
    residue=lo%h
    return np.where(both,np.minimum(residue,h-residue),box)

def exhaustive_bound():
    seq=[np.array(u,dtype=np.int64) for k in range(1,4) for u in itertools.combinations(range(-3,4),k)]
    c=0; strict=0; holes=0
    rng=np.random.default_rng(613)
    for _ in range(16000):
        a,b,c0=(seq[int(rng.integers(len(seq)))] for k in range(3))
        r=int(rng.integers(-5,6)); vals=np.array([r+x+y+z for x in a for y in b for z in c0])
        lo=r+a.min()+b.min()+c0.min(); hi=r+a.max()+b.max()+c0.max()
        g=np.gcd.reduce([np.gcd.reduce(u-u[0]) for u in (a,b,c0)])
        d=int(distance(lo,hi,g))
        progression=[v for v in range(int(lo),int(hi)+1) if (g==0 and v==lo) or (g>0 and (v-lo)%g==0)]
        assert d==min(map(abs,progression))<=min(map(abs,vals))
        box=max(lo,-hi,0); strict+=d>box; holes+=d<min(map(abs,vals)); c+=1
    return dict(cases=c,strict=int(strict),holes=int(holes))

def fixture(n,mode,seed):
    rng=np.random.default_rng(seed)
    K=8; d=16; r=rng.integers(-8,9,d)
    if mode=='modular_zero': r=np.zeros(d,dtype=np.int64)
    libraries=[]; locks=[]
    for _ in range(3):
        lock=np.resize(np.arange(-4,4),n)
        rng.shuffle(lock)
        x=rng.integers(-5,6,(n,d))
        if mode=='cluster':
            x+=rng.integers(-40,41,(K,d))[lock+4]
        elif mode=='progression':
            x=12*x+rng.integers(0,12,(K,d))[lock+4]
        elif mode=='cluster_progression':
            x=8*x+rng.integers(-80,81,(K,d))[lock+4]
        elif mode=='modular_zero':
            masks=rng.integers(0,2,(K,d));masks[4]=0
            for v in range(-4,4):
                ids=np.flatnonzero(lock==v)
                x[ids]=np.where(np.arange(len(ids))[:,None]%2==0,-4,4)+masks[v+4]
                if v==0: x[ids[0]]=0
        elif mode=='constant':
            x=rng.integers(-10,11,(K,d))[lock+4]
        elif mode=='skew':
            lock=rng.choice(np.arange(-4,4),n,p=[.02,.03,.05,.4,.4,.05,.03,.02])
            x+=rng.integers(-35,36,(K,d))[lock+4]
        libraries.append(x); locks.append(lock)
    return r,libraries,locks

def setup(r,libs,locks,use_inc=True):
    groups=[[np.flatnonzero(z==s) for s in range(-4,4)] for z in locks]
    triples=np.array([q for q in itertools.product(range(8),repeat=3) if sum(q)==12 and all(len(groups[k][q[k]]) for k in range(3))],dtype=np.int64)
    sizes=np.array([np.prod([len(groups[k][q[k]]) for k in range(3)]) for q in triples],dtype=np.int64)
    inc=None
    if use_inc:
        rep=np.array([[groups[k][q[k]][0] for k in range(3)] for q in triples])
        inc=int(np.min(np.sum((r+libs[0][rep[:,0]]+libs[1][rep[:,1]]+libs[2][rep[:,2]])**2,axis=1)))
    return groups,triples,sizes,inc

def bounds(r,libs,groups,triples,use_gcd):
    lo=[];hi=[];gs=[]
    for lib,grp in zip(libs,groups):
        lo.append(np.array([lib[ids].min(axis=0) if len(ids) else np.zeros(lib.shape[1],dtype=np.int64) for ids in grp]))
        hi.append(np.array([lib[ids].max(axis=0) if len(ids) else np.zeros(lib.shape[1],dtype=np.int64) for ids in grp]))
        if use_gcd:
            gs.append(np.array([np.gcd.reduce(lib[ids]-lib[ids[0]],axis=0) if len(ids) else np.zeros(lib.shape[1],dtype=np.int64) for ids in grp]))
    a=r+sum(lo[k][triples[:,k]] for k in range(3)); b=r+sum(hi[k][triples[:,k]] for k in range(3))
    box=np.sum(np.maximum(np.maximum(a,-b),0)**2,axis=1)
    if not use_gcd: return box,None
    gcd=np.gcd(np.gcd(gs[0][triples[:,0]],gs[1][triples[:,1]]),gs[2][triples[:,2]])
    lattice=np.sum(distance(a,b,gcd)**2,axis=1)
    assert np.all(lattice>=box)
    return box,lattice

def ids_for(groups,q):
    return np.meshgrid(*(groups[k][q[k]] for k in range(3)),indexing='ij')

def grouped(r,libs,groups,triples,keep):
    best=None;winners=[]; per=[]
    n=len(libs[0])
    for q in triples[keep]:
        i,j,k=ids_for(groups,q)
        s=r+libs[0][i]+libs[1][j]+libs[2][k]
        e=(s*s).sum(axis=-1); v=int(e.min()); per.append(v)
        if best is None or v<=best:
            if best is None or v<best: winners=[];best=v
            m=e==v; winners.extend(((i[m]*n+j[m])*n+k[m]).tolist())
    return best,sorted(winners),per

def flat(r,libs,locks):
    l=locks[0][:,None,None]+locks[1][None,:,None]+locks[2][None,None,:]
    i,j,k=np.where(l==0)
    s=r+libs[0][i]+libs[1][j]+libs[2][k]
    e=(s*s).sum(axis=-1);v=int(e.min());m=e==v;n=len(libs[0])
    return v,((i[m]*n+j[m])*n+k[m]).tolist()

def oracle(r,libs,locks):
    n=len(libs[0]); best=None; winners=[]; cnt=0
    for i in range(n):
        x=r+libs[0][i]+libs[1][:,None,:]+libs[2][None,:,:]
        e=np.sum(x*x,axis=-1); ok=locks[0][i]+locks[1][:,None]+locks[2][None,:]==0
        cnt+=int(ok.sum())
        if not ok.any(): continue
        v=int(e[ok].min())
        if best is None or v<=best:
            if best is None or v<best: best=v;winners=[]
            j,k=np.where(ok&(e==v));winners.extend(((i*n+j)*n+k).tolist())
    return best,winners,cnt

def policy(r,libs,locks,groups,triples,sizes,inc,mode):
    if mode=='flat':
        v,w=flat(r,libs,locks);return v,w,int(sizes.sum()),len(sizes)
    keep=np.ones(len(triples),dtype=bool)
    if mode=='box':
        b,_=bounds(r,libs,groups,triples,False);keep=b<=inc
    if mode=='lattice':
        b,l=bounds(r,libs,groups,triples,True);keep=l<=inc
    if mode=='hybrid':
        # Cost heuristic: don't pay for any bound if total work small.
        # If block size small, box is still cheap but skip optional lattice.
        if sizes.sum()>=4096:
            b,_=bounds(r,libs,groups,triples,False);keep=b<=inc
            heavy=keep&(sizes>=256)
            if sizes[heavy].sum()>=4096:
                _,l=bounds(r,libs,groups,triples[heavy],True)
                keep[heavy]=l<=inc
    v,w,_=grouped(r,libs,groups,triples,keep)
    return v,w,int(sizes[keep].sum()),int(keep.sum())

def main():
    checks=exhaustive_bound(); methods=['flat','grouped','box','lattice','hybrid']
    modes=['dense','cluster','progression','cluster_progression','constant','skew','modular_zero']
    out=[]
    for n,mode,seed in itertools.product([32,64,128],modes,range(3)):
        r,libs,locks=fixture(n,mode,20261224+n*1000+modes.index(mode)*100+seed)
        groups,triples,sizes,inc=setup(r,libs,locks)
        gold,w,feasible=oracle(r,libs,locks)
        assert feasible==int(sizes.sum())
        # Each group bound independently checked against its actual minimum.
        _,_,mins=grouped(r,libs,groups,triples,np.ones(len(triples),dtype=bool))
        b,l=bounds(r,libs,groups,triples,True)
        assert np.all(l<=mins)
        rec=dict(n=n,mode=mode,seed=seed,tuples=n**3,feasible=feasible,blocks=len(triples),strict=int(np.sum(l>b)),gap_prune=int(np.sum((b<=inc)&(l>inc))),policy={})
        for m in methods:
            tt=[]
            for _ in range(3):
                start=time.perf_counter_ns()
                # The flat baseline does not pay for unused group or incumbent setup.
                if m=='flat':
                    val,win=flat(r,libs,locks);sc=feasible;bl=len(triples)
                else:
                    g,t,s,ic=setup(r,libs,locks,use_inc=(m!='grouped'))
                    val,win,sc,bl=policy(r,libs,locks,g,t,s,ic,m)
                tt.append((time.perf_counter_ns()-start)/1e6)
            assert val==gold and win==w
            rec['policy'][m]=dict(scores=sc,blocks=bl,ms=float(np.median(tt)))
        out.append(rec)
    S=dict(relaxation=checks,fixtures=len(out),tuple_checks=sum(x['tuples'] for x in out),feasible=sum(x['feasible'] for x in out),blocks=sum(x['blocks'] for x in out),strict_blocks=sum(x['strict'] for x in out),extra_pruned_blocks=sum(x['gap_prune'] for x in out),policy_minima=len(out)*len(methods),scores={m:sum(x['policy'][m]['scores'] for x in out) for m in methods},scored_blocks={m:sum(x['policy'][m]['blocks'] for x in out) for m in methods},incumbent_scores={m:(sum(x['blocks'] for x in out) if m in ('box','lattice','hybrid') else 0) for m in methods},wins_vs_best_eager={m:sum(x['policy'][m]['ms']<min(x['policy']['flat']['ms'],x['policy']['grouped']['ms']) for x in out) for m in methods},wins_vs_flat={m:sum(x['policy'][m]['ms']<x['policy']['flat']['ms'] for x in out) for m in methods},wins_vs_grouped={m:sum(x['policy'][m]['ms']<x['policy']['grouped']['ms'] for x in out) for m in methods},groups=[])
    for mode,n in itertools.product(modes,[32,64,128]):
        a=[x for x in out if x['mode']==mode and x['n']==n]
        S['groups'].append(dict(mode=mode,n=n,**{m:dict(scores=sum(x['policy'][m]['scores'] for x in a),median_ms=float(np.median([x['policy'][m]['ms'] for x in a])),wins_vs_best_eager=sum(x['policy'][m]['ms']<min(x['policy']['flat']['ms'],x['policy']['grouped']['ms']) for x in a)) for m in methods}))
    print(json.dumps(S,indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "relaxation": {
    "cases": 16000,
    "strict": 239,
    "holes": 1579
  },
  "fixtures": 63,
  "tuple_checks": 50233344,
  "feasible": 4822914,
  "blocks": 2799,
  "strict_blocks": 1243,
  "extra_pruned_blocks": 405,
  "policy_minima": 315,
  "scores": {
    "flat": 4822914,
    "grouped": 4822914,
    "box": 3333372,
    "lattice": 2702652,
    "hybrid": 2727100
  },
  "scored_blocks": {
    "flat": 2799,
    "grouped": 2799,
    "box": 1873,
    "lattice": 1468,
    "hybrid": 1850
  },
  "incumbent_scores": {
    "flat": 0,
    "grouped": 0,
    "box": 2799,
    "lattice": 2799,
    "hybrid": 2799
  },
  "wins_vs_best_eager": {
    "flat": 0,
    "grouped": 0,
    "box": 29,
    "lattice": 27,
    "hybrid": 28
  },
  "wins_vs_flat": {
    "flat": 0,
    "grouped": 42,
    "box": 45,
    "lattice": 42,
    "hybrid": 44
  },
  "wins_vs_grouped": {
    "flat": 21,
    "grouped": 0,
    "box": 37,
    "lattice": 41,
    "hybrid": 36
  },
  "groups": [
    {
      "mode": "dense",
      "n": 32,
      "flat": {
        "scores": 8832,
        "median_ms": 0.885242,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 8832,
        "median_ms": 2.620123,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 8832,
        "median_ms": 2.926964,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 8832,
        "median_ms": 3.254437,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 8832,
        "median_ms": 2.711,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "dense",
      "n": 64,
      "flat": {
        "scores": 70656,
        "median_ms": 8.651008,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 70656,
        "median_ms": 4.97115,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 70656,
        "median_ms": 5.428067,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 70656,
        "median_ms": 5.700448,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 70656,
        "median_ms": 6.095452,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "dense",
      "n": 128,
      "flat": {
        "scores": 565248,
        "median_ms": 57.729257,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 565248,
        "median_ms": 26.380835,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 565248,
        "median_ms": 26.201731,
        "wins_vs_best_eager": 3
      },
      "lattice": {
        "scores": 565248,
        "median_ms": 26.412949,
        "wins_vs_best_eager": 1
      },
      "hybrid": {
        "scores": 565248,
        "median_ms": 26.48688,
        "wins_vs_best_eager": 1
      }
    },
    {
      "mode": "cluster",
      "n": 32,
      "flat": {
        "scores": 8832,
        "median_ms": 0.826063,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 8832,
        "median_ms": 2.41206,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 1920,
        "median_ms": 0.882728,
        "wins_vs_best_eager": 1
      },
      "lattice": {
        "scores": 1920,
        "median_ms": 1.246756,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 8832,
        "median_ms": 2.048212,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "cluster",
      "n": 64,
      "flat": {
        "scores": 70656,
        "median_ms": 7.620917,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 70656,
        "median_ms": 5.40296,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 18432,
        "median_ms": 1.974822,
        "wins_vs_best_eager": 3
      },
      "lattice": {
        "scores": 18432,
        "median_ms": 2.202825,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 18432,
        "median_ms": 2.473642,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "cluster",
      "n": 128,
      "flat": {
        "scores": 565248,
        "median_ms": 54.519016,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 565248,
        "median_ms": 25.336729,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 204800,
        "median_ms": 9.154984,
        "wins_vs_best_eager": 3
      },
      "lattice": {
        "scores": 204800,
        "median_ms": 9.404849,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 204800,
        "median_ms": 9.346653,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "progression",
      "n": 32,
      "flat": {
        "scores": 8832,
        "median_ms": 0.714966,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 8832,
        "median_ms": 2.544168,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 8832,
        "median_ms": 2.427342,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 8832,
        "median_ms": 2.135243,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 8832,
        "median_ms": 2.555596,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "progression",
      "n": 64,
      "flat": {
        "scores": 70656,
        "median_ms": 8.225206,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 70656,
        "median_ms": 5.317151,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 70656,
        "median_ms": 5.470352,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 70656,
        "median_ms": 5.833297,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 70656,
        "median_ms": 6.105978,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "progression",
      "n": 128,
      "flat": {
        "scores": 565248,
        "median_ms": 57.450351,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 565248,
        "median_ms": 25.701148,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 565248,
        "median_ms": 26.002501,
        "wins_vs_best_eager": 2
      },
      "lattice": {
        "scores": 565248,
        "median_ms": 27.253012,
        "wins_vs_best_eager": 1
      },
      "hybrid": {
        "scores": 565248,
        "median_ms": 26.694924,
        "wins_vs_best_eager": 1
      }
    },
    {
      "mode": "cluster_progression",
      "n": 32,
      "flat": {
        "scores": 8832,
        "median_ms": 0.748927,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 8832,
        "median_ms": 2.550498,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 8576,
        "median_ms": 2.304097,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 8576,
        "median_ms": 2.44538,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 8832,
        "median_ms": 1.831385,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "cluster_progression",
      "n": 64,
      "flat": {
        "scores": 70656,
        "median_ms": 7.116279,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 70656,
        "median_ms": 4.700093,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 70656,
        "median_ms": 5.35635,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 70656,
        "median_ms": 5.576471,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 70656,
        "median_ms": 5.590152,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "cluster_progression",
      "n": 128,
      "flat": {
        "scores": 565248,
        "median_ms": 53.838456,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 565248,
        "median_ms": 24.037587,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 565248,
        "median_ms": 24.015353,
        "wins_vs_best_eager": 1
      },
      "lattice": {
        "scores": 565248,
        "median_ms": 24.995849,
        "wins_vs_best_eager": 1
      },
      "hybrid": {
        "scores": 565248,
        "median_ms": 24.98387,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "constant",
      "n": 32,
      "flat": {
        "scores": 8832,
        "median_ms": 0.913104,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 8832,
        "median_ms": 2.526121,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 192,
        "median_ms": 0.88391,
        "wins_vs_best_eager": 2
      },
      "lattice": {
        "scores": 192,
        "median_ms": 1.064101,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 8832,
        "median_ms": 2.626903,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "constant",
      "n": 64,
      "flat": {
        "scores": 70656,
        "median_ms": 8.446048,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 70656,
        "median_ms": 5.72211,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 1536,
        "median_ms": 0.943851,
        "wins_vs_best_eager": 3
      },
      "lattice": {
        "scores": 1536,
        "median_ms": 1.159795,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 1536,
        "median_ms": 0.918943,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "constant",
      "n": 128,
      "flat": {
        "scores": 565248,
        "median_ms": 53.763173,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 565248,
        "median_ms": 20.662216,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 12288,
        "median_ms": 1.527049,
        "wins_vs_best_eager": 3
      },
      "lattice": {
        "scores": 12288,
        "median_ms": 1.723864,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 12288,
        "median_ms": 1.942023,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "skew",
      "n": 32,
      "flat": {
        "scores": 16536,
        "median_ms": 1.420738,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 16536,
        "median_ms": 2.597278,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 5471,
        "median_ms": 2.019078,
        "wins_vs_best_eager": 1
      },
      "lattice": {
        "scores": 5471,
        "median_ms": 1.651826,
        "wins_vs_best_eager": 1
      },
      "hybrid": {
        "scores": 5471,
        "median_ms": 1.337864,
        "wins_vs_best_eager": 2
      }
    },
    {
      "mode": "skew",
      "n": 64,
      "flat": {
        "scores": 89628,
        "median_ms": 9.050001,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 89628,
        "median_ms": 6.156076,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 39339,
        "median_ms": 2.745602,
        "wins_vs_best_eager": 3
      },
      "lattice": {
        "scores": 39339,
        "median_ms": 2.90329,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 39339,
        "median_ms": 3.184123,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "skew",
      "n": 128,
      "flat": {
        "scores": 848334,
        "median_ms": 80.408639,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 848334,
        "median_ms": 43.720439,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 470706,
        "median_ms": 12.670589,
        "wins_vs_best_eager": 2
      },
      "lattice": {
        "scores": 470706,
        "median_ms": 17.108227,
        "wins_vs_best_eager": 2
      },
      "hybrid": {
        "scores": 470706,
        "median_ms": 16.682016,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "modular_zero",
      "n": 32,
      "flat": {
        "scores": 8832,
        "median_ms": 0.589637,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 8832,
        "median_ms": 2.786493,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 8832,
        "median_ms": 2.893684,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 192,
        "median_ms": 1.055458,
        "wins_vs_best_eager": 0
      },
      "hybrid": {
        "scores": 8832,
        "median_ms": 2.627524,
        "wins_vs_best_eager": 0
      }
    },
    {
      "mode": "modular_zero",
      "n": 64,
      "flat": {
        "scores": 70656,
        "median_ms": 7.648731,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 70656,
        "median_ms": 4.934647,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 70656,
        "median_ms": 5.252446,
        "wins_vs_best_eager": 0
      },
      "lattice": {
        "scores": 1536,
        "median_ms": 1.175299,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 1536,
        "median_ms": 1.408039,
        "wins_vs_best_eager": 3
      }
    },
    {
      "mode": "modular_zero",
      "n": 128,
      "flat": {
        "scores": 565248,
        "median_ms": 66.591896,
        "wins_vs_best_eager": 0
      },
      "grouped": {
        "scores": 565248,
        "median_ms": 28.356705,
        "wins_vs_best_eager": 0
      },
      "box": {
        "scores": 565248,
        "median_ms": 27.041186,
        "wins_vs_best_eager": 2
      },
      "lattice": {
        "scores": 12288,
        "median_ms": 1.762673,
        "wins_vs_best_eager": 3
      },
      "hybrid": {
        "scores": 12288,
        "median_ms": 2.021322,
        "wins_vs_best_eager": 3
      }
    }
  ]
}
~~~
