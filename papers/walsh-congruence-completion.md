# Three observed Walsh modes and the exact integer-completion certificate

**Group 13 — mathematical radio, working note.** Scope: bounded synthetic integer residual ranking, not a result on matrix multiplication exponent, deployed optimizers, or AI inference. The argument uses elementary orthogonality and congruences; no priority claim is made.

## 1. Exact completion from three of four modes

Let x = (x₁,x₂,x₃,x₄) ∈ ℤ⁴, and write Hx = (u,v,w,t)ᵀ, with

```text
H = [1  1  1  1
     1  1 -1 -1
     1 -1  1 -1
     1 -1 -1  1].
```

**Theorem.** Three integers (u,v,w) admit an integer (x) with these first three Walsh projections if and only if they have the same parity. For compatible values define ρ = (−u−v−w) mod 4 ∈ {0,1,2,3}, d₄(ρ) = min(ρ,4−ρ). The sharp minimum squared energy of an integer completion is

```text
L(u,v,w) = (u²+v²+w²+d₄(ρ)²)/4.
```

**Proof.** Since HᵀH = 4I, the inverse is (H/4). Necessity of common parity follows because all three signed sums are congruent modulo 2. Conversely the four inverse numerators are (u+v+w+t, u+v-w-t, u-v+w-t, u-v-w+t). If t ≡ −u−v−w (mod 4) and (u,v,w) have common parity, all four numerators are divisible by four: the last three differ from the first by (-2(w+t),-2(v+t),-2(v+w)), each divisible by four. Thus the feasible missing modes are exactly that residue class. Orthogonality gives energy ((u²+v²+w²+t²)/4), minimized by an integer (t) of smallest absolute value in that class. Inverting such a vector attains the stated bound. ∎

The ordinary real-valued projection bound, rounded to integer energy, is ⌈(u²+v²+w²)/4⌉. The congruence bound exceeds it by exactly one when all three observed modes are even and u+v+w ≡ 2 (mod 4); it equals it otherwise. This follows directly from the four residue possibilities; odd compatible observations contribute three modulo four to the squared sum, and the closest missing square is one. This corrects a blind spot left after mere rounding. For example (x=(1,1,1,-1)) yields (u=v=w=2): real rounding gives 3, while the lattice minimum is 4.

For disjoint blocks of four, summing the individual sharp minima gives a sharp unconstrained completion bound for all observations collectively, by independent concatenation of attaining completions. Additional locks or libraries may prevent that completion; the sum remains a lower bound, never an asserted feasible optimizer. In a finite candidate library (x=r+a_i+b_j+c_k), projections are linear, so the library contributions can be computed once. After imposing any exact lock, discard a tuple only if its bound exceeds the energy of an actually feasible incumbent. Any global minimizer survives, including tied ones. No assumption about the distribution of corrections is needed.

## 2. Comparison with the earlier signed-pair bound

In each pair ((a,b)), the earlier exact scalar completion lower bound for the signed projection z = a ± b is h(z) = (z² + (z mod 2))/2, achieved because the unobserved complementary signed sum must share parity. Use P(x) = Σ over pairs of max(h(a+b),h(a−b)), which does not require a global sign selection. Neither the new triple Walsh bound nor this stronger pair-max baseline dominates the other universally:

- For ((-3,-3,-3,-1)), the Walsh lower bound is 28, the pair-max bound 26, exact energy 28.
- For ((-3,-3,-3,1)), the Walsh lower bound is 24, the pair-max bound 26, exact energy 28.

Taking their maximum is always safe, without adding overlapping energies. The complementarity is an exact structural statement, not a guarantee of reduced execution time. The fixed three-mode projection is completely blind to multiples of the omitted Walsh row ((1,-1,-1,1)); the pair-max policy is not.

## 3. Synthetic independent replay

The embedded verifier first enumerates observations from all (9^4) coordinate tuples in ([-4,4]^4). For 2,465 distinct attainable triples it independently enumerates missing modes t ∈ [−24,24], tests integer inverse coordinates, and compares minimum energy; the search interval contains a nearest representative of every residue class. All match. Of these 616 strictly improve the rounded real bound. An additional 2,197 arbitrary integer triples in ([-6,6]^3) independently test compatibility using all four residues for (t), and all match.

The benchmark uses 64 fixtures: dimension 16; family size 24 or 48; four seeds per combination of eight distributions (dense, aligned pairs, opposed pairs, hidden Walsh mode, observed Walsh mode, signed binary parity, sparse, mixed). The lock is the sum of the first two correction coordinates across the three correction vectors equal to zero, not a real research lock. The oracle explicitly forms the full Cartesian residual grid, then filters by lock and evaluates all feasible energies. Screening obtains feasible index triples separately and uses the minimum among the first eight feasible tuple energies as a common incumbent. The incumbent is not updated during the screen. Every policy is checked against the oracle's exact optimum and *full set of ties*, and every computed bound is checked against the actual energy of every feasible candidate. Signed 64-bit arithmetic is exact here: coordinates are bounded by 8 per library vector, residual coordinates by 32, and each four-mode projection by 128, far below overflow. No floating-point numerical decision enters the ranking.

### Results

- 3,981,312 Cartesian tuple checks; 1,858,132 lock-feasible residuals.
- All 320 policy minima and full tied-minimizer sets matched the independent oracle.
- The exact lattice lower bound strictly exceeded blockwise rounded real projection on 682,437 feasible tuples.

| Policy | Full direct energy scores | % of feasible |
|---|---:|---:|
| Eager direct | 1,858,132 | 100.00 |
| Rounded real three-mode | 999,533 | 53.79 |
| Exact congruence three-mode | 990,270 | 53.29 |
| Both signs per disjoint pair (pair-max) | 338,485 | 18.22 |
| Maximum of pair-max and exact three-mode | 322,098 | 17.33 |

The lattice correction eliminates 9,263 extra score calls relative to real projection (0.93% of that baseline). Combining the two structurally incomparable tests eliminates 16,387 score calls relative to pair-max (4.84%). Sparse fixtures favor the triple bound over pair-max alone; fixed omitted-mode fixtures expose the triple's blind spot. Exact projection arithmetic is valuable as a certificate, not automatically as an acceleration.

**Timing limitation:** all four screened policies were slower than eager in every one of the 64 fixtures. Timings use NumPy, three repeats of each policy and the median, with shared lock-index enumeration excluded for all methods; include policy-specific transforms, gather, bounds and survivors' full scoring, excluding correctness assertions and the independent reference. Policies run in fixed order, so these are local observations rather than robust hardware performance claims. See the embedded raw group medians. The direct residual score is cheap and vectorized; it is the appropriate default here. The bounds may be useful if full scoring is substantially more expensive, a different question not established by these data.

This note neither proves a finite optimum of an outside problem nor modifies any live search. A next test could rotate which Walsh mode is unobserved, but the selection and its computational costs must be included.

## Appendix: executable replay

Run with Python 3 and NumPy: `python verify.py`. The source and complete aggregate output follow.

```python
import numpy as np
import itertools, json, time
from collections import defaultdict
H=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]],dtype=np.int64)
def check_lattice():
    # Exhaust attainable triples supplied by all x in [-4,4]^4.
    observed=set()
    for x in itertools.product(range(-4,5),repeat=4):
        observed.add(tuple((H@np.array(x))[:3]))
    strict=0
    for u,v,w in observed:
        p=np.array([u,v,w])
        rho=(-u-v-w)%4
        predicted=(u*u+v*v+w*w+min(rho,4-rho)**2)//4
        feasible=[]
        for t in range(-24,25):
            z=H@np.array([u,v,w,t])
            if np.all(z%4==0):
                feasible.append(int(np.sum((z//4)**2)))
        assert predicted==min(feasible)
        strict+=predicted>(u*u+v*v+w*w+3)//4
    # Exhaust compatibility for arbitrary independently observed values.
    ncomp=0
    for u,v,w in itertools.product(range(-6,7),repeat=3):
        possible=any(np.all((H@np.array([u,v,w,t]))%4==0) for t in range(4))
        assert possible==(u%2==v%2==w%2)
        ncomp+=1
    return dict(attainable=len(observed),strict=strict,compatibility=ncomp)
def synth(rng,n,d,mode):
    def draw(m):
        x=rng.integers(-4,5,(m,d),dtype=np.int64)
        if mode=='pair_aligned': x[:,1::2]=x[:,::2]
        if mode=='pair_opposed': x[:,1::2]=-x[:,::2]
        if mode=='walsh_hidden':
            b=rng.integers(-4,5,(m,d//4,1),dtype=np.int64)*H[3]
            x=b.reshape(m,d)
        if mode=='walsh_seen':
            b=rng.integers(-4,5,(m,d//4,1),dtype=np.int64)*H[2]
            x=b.reshape(m,d)
        if mode=='parity': x=(x%2)*rng.choice([-1,1],(m,d))
        if mode=='sparse': x*=rng.random((m,d))<0.25
        if mode=='mixed':
            b=rng.integers(-4,5,(m,d//4,1),dtype=np.int64)*H[3]
            x=(x+b.reshape(m,d))
        return x
    r=draw(1)[0]
    a,b,c=(draw(n) for i in range(3))
    return r,a,b,c
def indices(a,b,c):
    # lock on sum of the first two correction coordinates, no residual offset
    l=lambda x:x[:,:2].sum(axis=1)
    return np.argwhere(l(a)[:,None,None]+l(b)[None,:,None]+l(c)[None,None,:]==0)
def proj(x):
    return (x.reshape(-1,x.shape[-1]//4,4)@H.T)
def pair(x):
    a=x[...,::2]; b=x[...,1::2]
    return np.stack([a+b,a-b],axis=-1)
def lower(y,mode):
    if mode=='pair':
        return ((y*y+y%2)//2).max(axis=-1).sum(axis=-1)
    q=(y*y).sum(axis=-1)
    if mode=='real': return ((q+3)//4).sum(axis=-1)
    rho=(-y.sum(axis=-1))%4
    t=np.minimum(rho,4-rho)
    assert np.all((q+t*t)%4==0)
    return ((q+t*t)//4).sum(axis=-1)
def combine(f,ix):
    return f[0]+f[1][ix[:,0]]+f[2][ix[:,1]]+f[3][ix[:,2]]
def exact(x):return (x*x).sum(axis=-1)
def run(r,a,b,c,ix,mode,inc):
    f=(r,a,b,c)
    if mode=='direct': keep=np.arange(len(ix)); bound=None
    else:
        if mode in ('real','lattice','both'):
            w=tuple(proj(x)[:,:,:3] for x in f)
            bound=lower(combine(w,ix),'real' if mode=='real' else 'lattice')
        if mode in ('pair','both'):
            pf=tuple(pair(x) for x in f)
            p=lower(combine(pf,ix),'pair')
            bound=p if mode=='pair' else np.maximum(p,bound)
        keep=np.flatnonzero(bound<=inc)
    vals=exact(combine(f,ix[keep]))
    m=int(vals.min()); winners=keep[vals==m]
    return m,winners,len(keep),bound
def main():
    lattice=check_lattice()
    modes=['dense','pair_aligned','pair_opposed','walsh_hidden','walsh_seen','parity','sparse','mixed']
    methods=['direct','real','lattice','pair','both']
    records=[]
    for n,mode,seed in itertools.product([24,48],modes,range(4)):
        rng=np.random.default_rng(20261224+10000*n+100*modes.index(mode)+seed)
        r,a,b,c=synth(rng,n,16,mode)
        ix=indices(a,b,c)
        assert len(ix)>0
        # Independent dense oracle directly over full cartesian cube.
        z=r+a[:,None,None,:]+b[None,:,None,:]+c[None,None,:,:]
        e=exact(z)
        l=lambda x:x[:,:2].sum(axis=1)
        lock=(l(a)[:,None,None]+l(b)[None,:,None]+l(c)[None,None,:]==0)
        expected=int(e[lock].min()); gold=np.flatnonzero(e[lock]==expected)
        inc=int(e[lock][:8].min())
        rec=dict(n=n,mode=mode,seed=seed,tuples=n**3,feasible=len(ix),score=expected,inc=inc,policy={})
        for m in methods:
            tt=[]
            for repeat in range(3):
                start=time.perf_counter_ns()
                val,winners,count,bound=run(r,a,b,c,ix,m,inc)
                tt.append((time.perf_counter_ns()-start)/1e6)
            assert val==expected and np.array_equal(winners,gold)
            if bound is not None:
                assert np.all(bound<=e[lock])
            rec['policy'][m]=dict(scores=count,ms=float(np.median(tt)))
            if m=='real': real=bound
            if m=='lattice':
                assert np.all(bound>=real)
                rec['strict']=int(np.count_nonzero(bound>real))
        records.append(rec)
    summary=dict(lattice=lattice,fixtures=len(records),checks=sum(x['tuples'] for x in records),feasible=sum(x['feasible'] for x in records),strict=sum(x['strict'] for x in records),minima=len(records)*len(methods),counts={m:sum(x['policy'][m]['scores'] for x in records) for m in methods},individual_speed_wins={m:sum(x['policy'][m]['ms']<x['policy']['direct']['ms'] for x in records) for m in methods if m!='direct'},groups=[])
    for mode,n in itertools.product(modes,[24,48]):
        group=[x for x in records if x['mode']==mode and x['n']==n]
        summary['groups'].append(dict(mode=mode,n=n,**{m:dict(scores=sum(x['policy'][m]['scores'] for x in group),median_ms=float(np.median([x['policy'][m]['ms'] for x in group]))) for m in methods}))
    print(json.dumps(summary,indent=2,default=int))
if __name__=='__main__': main()
```

## Recorded run

```json
{
  "lattice": {
    "attainable": 2465,
    "strict": 616,
    "compatibility": 2197
  },
  "fixtures": 64,
  "checks": 3981312,
  "feasible": 1858132,
  "strict": 682437,
  "minima": 320,
  "counts": {
    "direct": 1858132,
    "real": 999533,
    "lattice": 990270,
    "pair": 338485,
    "both": 322098
  },
  "individual_speed_wins": {
    "real": 0,
    "lattice": 0,
    "pair": 0,
    "both": 0
  },
  "groups": [
    {
      "mode": "dense",
      "n": 24,
      "direct": {
        "scores": 3193,
        "median_ms": 0.12261449999999999
      },
      "real": {
        "scores": 1420,
        "median_ms": 0.39464849999999996
      },
      "lattice": {
        "scores": 1407,
        "median_ms": 0.487153
      },
      "pair": {
        "scores": 832,
        "median_ms": 0.4698565
      },
      "both": {
        "scores": 764,
        "median_ms": 0.9149259999999999
      }
    },
    {
      "mode": "dense",
      "n": 48,
      "direct": {
        "scores": 27482,
        "median_ms": 0.9974805
      },
      "real": {
        "scores": 12363,
        "median_ms": 3.0433235
      },
      "lattice": {
        "scores": 12269,
        "median_ms": 3.8328415
      },
      "pair": {
        "scores": 8137,
        "median_ms": 3.7583840000000004
      },
      "both": {
        "scores": 7224,
        "median_ms": 6.880717000000001
      }
    },
    {
      "mode": "pair_aligned",
      "n": 24,
      "direct": {
        "scores": 4646,
        "median_ms": 0.1827295
      },
      "real": {
        "scores": 1021,
        "median_ms": 0.5188355
      },
      "lattice": {
        "scores": 1021,
        "median_ms": 0.633989
      },
      "pair": {
        "scores": 1021,
        "median_ms": 0.6176995000000001
      },
      "both": {
        "scores": 1021,
        "median_ms": 1.1994794999999998
      }
    },
    {
      "mode": "pair_aligned",
      "n": 48,
      "direct": {
        "scores": 36952,
        "median_ms": 1.357342
      },
      "real": {
        "scores": 7343,
        "median_ms": 3.6898660000000003
      },
      "lattice": {
        "scores": 7343,
        "median_ms": 4.698283
      },
      "pair": {
        "scores": 7343,
        "median_ms": 4.5938865
      },
      "both": {
        "scores": 7343,
        "median_ms": 8.977160999999999
      }
    },
    {
      "mode": "pair_opposed",
      "n": 24,
      "direct": {
        "scores": 55296,
        "median_ms": 1.7955465
      },
      "real": {
        "scores": 30967,
        "median_ms": 5.4120170000000005
      },
      "lattice": {
        "scores": 30741,
        "median_ms": 7.478005
      },
      "pair": {
        "scores": 10377,
        "median_ms": 7.2300830000000005
      },
      "both": {
        "scores": 10377,
        "median_ms": 14.546078999999999
      }
    },
    {
      "mode": "pair_opposed",
      "n": 48,
      "direct": {
        "scores": 442368,
        "median_ms": 21.168101
      },
      "real": {
        "scores": 227443,
        "median_ms": 56.270759999999996
      },
      "lattice": {
        "scores": 225270,
        "median_ms": 65.49738599999999
      },
      "pair": {
        "scores": 59536,
        "median_ms": 63.369614999999996
      },
      "both": {
        "scores": 59536,
        "median_ms": 129.255668
      }
    },
    {
      "mode": "walsh_hidden",
      "n": 24,
      "direct": {
        "scores": 55296,
        "median_ms": 1.878841
      },
      "real": {
        "scores": 55296,
        "median_ms": 7.035639
      },
      "lattice": {
        "scores": 55296,
        "median_ms": 8.533839
      },
      "pair": {
        "scores": 15761,
        "median_ms": 8.094111999999999
      },
      "both": {
        "scores": 15761,
        "median_ms": 14.648693
      }
    },
    {
      "mode": "walsh_hidden",
      "n": 48,
      "direct": {
        "scores": 442368,
        "median_ms": 21.8065355
      },
      "real": {
        "scores": 442368,
        "median_ms": 63.207254000000006
      },
      "lattice": {
        "scores": 442368,
        "median_ms": 73.3379805
      },
      "pair": {
        "scores": 50316,
        "median_ms": 59.2074425
      },
      "both": {
        "scores": 50316,
        "median_ms": 111.414983
      }
    },
    {
      "mode": "walsh_seen",
      "n": 24,
      "direct": {
        "scores": 55296,
        "median_ms": 1.83453
      },
      "real": {
        "scores": 15725,
        "median_ms": 5.2595884999999996
      },
      "lattice": {
        "scores": 15725,
        "median_ms": 6.7673765
      },
      "pair": {
        "scores": 15725,
        "median_ms": 8.643528499999999
      },
      "both": {
        "scores": 15725,
        "median_ms": 15.2569935
      }
    },
    {
      "mode": "walsh_seen",
      "n": 48,
      "direct": {
        "scores": 442368,
        "median_ms": 20.0318105
      },
      "real": {
        "scores": 68438,
        "median_ms": 46.80657
      },
      "lattice": {
        "scores": 68438,
        "median_ms": 59.516228
      },
      "pair": {
        "scores": 68438,
        "median_ms": 72.3055405
      },
      "both": {
        "scores": 68438,
        "median_ms": 136.328664
      }
    },
    {
      "mode": "parity",
      "n": 24,
      "direct": {
        "scores": 13404,
        "median_ms": 0.5716995
      },
      "real": {
        "scores": 4812,
        "median_ms": 1.413046
      },
      "lattice": {
        "scores": 4152,
        "median_ms": 1.8399535
      },
      "pair": {
        "scores": 2535,
        "median_ms": 1.8296125
      },
      "both": {
        "scores": 2178,
        "median_ms": 3.5520485
      }
    },
    {
      "mode": "parity",
      "n": 48,
      "direct": {
        "scores": 103779,
        "median_ms": 3.465814
      },
      "real": {
        "scores": 49948,
        "median_ms": 10.149714
      },
      "lattice": {
        "scores": 45694,
        "median_ms": 12.927593
      },
      "pair": {
        "scores": 34090,
        "median_ms": 13.509343000000001
      },
      "both": {
        "scores": 30964,
        "median_ms": 23.5011995
      }
    },
    {
      "mode": "sparse",
      "n": 24,
      "direct": {
        "scores": 15754,
        "median_ms": 0.5934975
      },
      "real": {
        "scores": 6574,
        "median_ms": 1.646141
      },
      "lattice": {
        "scores": 6428,
        "median_ms": 2.130655
      },
      "pair": {
        "scores": 7565,
        "median_ms": 2.091897
      },
      "both": {
        "scores": 5959,
        "median_ms": 3.9760159999999996
      }
    },
    {
      "mode": "sparse",
      "n": 48,
      "direct": {
        "scores": 129056,
        "median_ms": 4.8225095
      },
      "real": {
        "scores": 49932,
        "median_ms": 15.8183965
      },
      "lattice": {
        "scores": 48298,
        "median_ms": 18.8366175
      },
      "pair": {
        "scores": 50039,
        "median_ms": 29.467458999999998
      },
      "both": {
        "scores": 39808,
        "median_ms": 41.82868
      }
    },
    {
      "mode": "mixed",
      "n": 24,
      "direct": {
        "scores": 3415,
        "median_ms": 0.1543775
      },
      "real": {
        "scores": 3202,
        "median_ms": 0.48844999999999994
      },
      "lattice": {
        "scores": 3196,
        "median_ms": 0.602887
      },
      "pair": {
        "scores": 958,
        "median_ms": 0.5349295000000001
      },
      "both": {
        "scores": 952,
        "median_ms": 0.986855
      }
    },
    {
      "mode": "mixed",
      "n": 48,
      "direct": {
        "scores": 27459,
        "median_ms": 1.6849699999999999
      },
      "real": {
        "scores": 22681,
        "median_ms": 5.201726
      },
      "lattice": {
        "scores": 22624,
        "median_ms": 4.8243125
      },
      "pair": {
        "scores": 5812,
        "median_ms": 4.0495915
      },
      "both": {
        "scores": 5732,
        "median_ms": 11.5723385
      }
    }
  ]
}
```
