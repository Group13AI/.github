# Exact lock-conditioned parity-moment matching for signed integer ranking

**Group 13 — working paper, December 24, 2026.** Finite integer-optimal projection selection and bounded synthetic computational verification. No novelty, peer-review, or broader optimizer claim.

## Abstract

For signed-pair projection lower bounds, fixed coordinate pairings can obscure correlation induced by additive locks. We derive an exact conditional-moment formula for choosing a pairing and a sign on every pair so as to maximize total sharp parity-corrected lower-bound capture across a finite feasible correction set. The moments and parity correlations can be computed using signature strata, without enumerating candidate tuples. After an exact weighted perfect matching on the coordinate graph, the resulting projection still gives an admissible lower bound separately for each feasible integer residual. This optimizes average bound capture, **not** the number of surviving candidates nor wall time. Independent direct exhaustive checks on 84 synthetic fixtures validate the conditional moments and all 420 policy minima. The exact matching method's group timing medians were slower than eager ranking in 14/14 groups; no performance improvement claim follows.

## 1. Setting and known elementary projection bound

We extend the preceding signed-pair paper (signed-pair-lattice-projection.md). Let r be a fixed integer vector of even dimension d, and let A,B,C be finite correction libraries of indexed integer vectors. A triple is feasible iff additive integer signatures of its three corrections sum to zero. Write X=r+a+b+c for its residual and N for the number of feasible indexed triples; duplicates in a library remain distinct indices. If N=0, the ranking problem is infeasible and no conditional probability is defined. For N>0 use the uniform distribution on the feasible indexed triples.

For integer coordinates x_i,x_j and chosen sign s in {-1,+1}, put z=x_i+s x_j. The exact attainable minimum x_i²+x_j² among unrestricted integer pairs consistent with z is h(z)=(z²+(z mod 2))/2: the complementary coordinate x_i-s x_j must have the same parity as z, and a complementary value of zero or one achieves the minimum. The formula is valid for negative z with the nonnegative parity remainder. Summing h over any disjoint complete pairing yields a valid energy lower bound on each residual. Attainability is solely with respect to these observables; actual feasible library tuples may not attain it.

## 2. Exact conditional moments without tuple enumeration

Define integer arrays

    M = sum_feasible X X^T
    C = sum_feasible e(X)e(X)^T,   e_i(X)=(-1)^X_i.

For clarity, call the parity matrix P rather than C when C also denotes the third library. Group each library into strata by its original correction signature. Fold r into every vector of the first library for moment computations only; do not alter the original lock labels. For each stratum T let n_T be its size, S_T the vector sum, Q_T=sum_(u in T)uu^T, and H_T=sum_(u in T)e(u)e(u)^T.

Take any compatible stratum triple U,V,W with sizes n_U,n_V,n_W. Expansion of (u+v+w)(u+v+w)^T and distributivity give the contribution

    N_uvw = n_U n_V n_W,
    M_uvw = n_V n_W Q_U + n_U n_W Q_V + n_U n_V Q_W
        + n_W(S_U S_V^T + S_V S_U^T)
        + n_V(S_U S_W^T + S_W S_U^T)
        + n_U(S_V S_W^T + S_W S_V^T).

Parity multiplicativity e(u+v+w)=e(u)⊙e(v)⊙e(w) gives P_uvw=H_U⊙H_V⊙H_W, where ⊙ is elementwise multiplication. Sum these formulas over compatible stratum triples only; their domains partition all feasible indexed triples, proving the identities. There is no approximation, sampling, or independence claim after conditioning. The factorization uses independence *within a stratum triple's Cartesian product*, not independence of feasible corrections overall. The unconditional moment baseline instead puts every entry of each library into a single compatible stratum, ignoring the lock.

## 3. The exact pairing/sign optimum

Let i,j be two distinct coordinates. The total sharp projected energy bound contributed by this pair over feasible residuals is

    sum_feasible h(X_i + s X_j)
       = (2M_ii + 2M_jj + 4s M_ij + N - P_ij)/4.

Proof: the square contributes M_ii+M_jj+2sM_ij. The odd-parity count is (N-P_ij)/2, since x_i+x_j and x_i-x_j have identical parity. Divide their sum by two. Thus the maximizing sign is +1 if M_ij≥0 and -1 otherwise; both signs tie if M_ij=0. Set

    w_ij = 4|M_ij| + N - P_ij.

Since every pairing uses every coordinate once, the total lower-bound capture over all feasible indexed triples with best signs equals

    (2 tr(M) + sum_(i,j) in pairing w_ij)/4.

Consequently exact maximum total capture among all signed complete disjoint pairings is a maximum-weight perfect matching in the complete graph of d coordinates. The parity term genuinely contributes to pairing weights even when a second-moment-only matching is indifferent. For example take four residuals (±1,±1,0,0) with the first two signs independently enumerated. Every off-diagonal second moment vanishes, so a moment-only matching is indifferent. Yet pairing (1,2),(3,4) in one-based indices gives total capture 4 (either fixed sign on pair 1,2), while pairing (1,3),(2,4) gives capture 8, exactly the total full residual energy. The parity-aware weights select the latter cross pairing. This follows directly by enumerating the four residuals. Divide by N to obtain the conditional expectation. This optimization is only over signed disjoint pair projections; richer observables could be stronger.

A finite exact mask DP proves a globally optimal solution for d=16 in this experiment. For remaining coordinate set S, fix its least element i and compute

    F(S)=max over j in S minus {i} of [w_ij + F(S minus {i,j})],
    F(empty)=0.

Every perfect matching pairs i with exactly one such j, giving the recurrence, and conversely each transition extends a matching of the smaller set. Resolve equal weights by lexicographically smallest ordered pair list. The program also verifies this DP independently against full recursive matching enumeration on 64 symmetric integer-weight dimension-eight fixtures (105 pairings each). No global optimizer or polynomial-time implementation claim is needed; the mask recurrence has exponential worst-case state count. Greedy sorts by the largest available edge weight and is feasible but need not be optimal.

## 4. Exact ranking and independent verification

For an actual fixed incumbent with exact energy c, discard a feasible indexed triple only if its projection lower bound strictly exceeds c. All ties remain. The remaining exact scores use the Gram expansion, and lexicographic tie-breaking is maintained. The initial incumbent is a deterministic feasible candidate selected by the independent-term scores; this seed is scored exactly once. Because the cutoff is fixed across all compared policies, differences in survivor counts arise from projection choices alone, not different incumbent schedules. No dominance claim extends to arbitrary changing cutoffs.

The synthetic benchmark uses dimension 16 integer vectors, 24 or 64 candidates per library, and seven constructed modes (dense, block-aligned, pair-opposed, scrambled-opposed, scrambled-aligned, sparse-unit, mixed). The lock is the sum of the original three corrections in the first four coordinates. Six seeds per size/mode yield 84 fixtures. A direct independent reference forms all Cartesian triples in slices, checks the raw lock from coordinates, accumulates exact direct residual moments M and P, computes every feasible full squared energy, and directly checks every policy's projection lower bound and total capture against its formula. It verifies M and P for every fixture and proves exact agreement of all five policy minima, including infeasible cases. In total 11,590,656 raw lock checks and 2,585,786 feasible residuals were independently checked. Integer magnitudes are bounded: inputs at most 5 in magnitude, residuals at most 20, and total candidate triples at most 64³; displayed moment and score computations fit int64 exactly at these tested bounds.

The five policies are: eager, unconditional adjacent (best signs from unconditional moments), conditional adjacent (best signs from exact feasible moments), conditional greedy (greedy pairing with exact feasible weights), conditional exact matching (mask DP). All use the same score expansion, exact lock join, and common seed. Exact matching captures at least as much total bound as the other three screening policies on every fixture. It strictly improves total capture relative to greedy in 28 fixtures. However total capture is a linear surrogate, not an ordered survivor statistic: larger total capture does not necessarily reduce exact score count under a particular cutoff. No such monotonicity is asserted.

## 5. Measurements and limitations

| Group | eager exact scores | unconditional adjacent | conditional adjacent | greedy | exact matching | group median full wall µs in same order |
|---|---:|---:|---:|---:|---:|---|
| 24_dense | 2,763 | 2,167 | 2,111 | 1,947 | 1,901 | 490.3 / 877.2 / 5987.9 / 5916.5 / 14558.4 |
| 24_block_aligned | 5,742 | 2,654 | 2,654 | 2,654 | 2,654 | 758.6 / 1191.1 / 4002.0 / 4155.4 / 12637.8 |
| 24_pair_opposed | 82,944 | 12,961 | 12,961 | 12,961 | 12,961 | 8527.9 / 11209.8 / 11986.6 / 12440.4 / 19559.4 |
| 24_scrambled_opposed | 3,525 | 1,782 | 1,694 | 781 | 781 | 473.2 / 844.2 / 5091.8 / 5386.1 / 16511.2 |
| 24_scrambled_aligned | 2,737 | 1,249 | 1,169 | 775 | 775 | 442.3 / 792.5 / 6545.4 / 6486.6 / 14505.1 |
| 24_sparse_unit | 21,165 | 1,749 | 1,662 | 878 | 757 | 2226.4 / 2880.2 / 3487.6 / 3568.9 / 10970.2 |
| 24_mixed | 8,986 | 4,688 | 3,838 | 2,564 | 2,500 | 1129.7 / 1569.7 / 2946.3 / 3266.9 / 11592.8 |
| 64_dense | 56,685 | 39,571 | 38,609 | 36,506 | 36,290 | 8159.6 / 9573.1 / 27873.2 / 24664.6 / 35136.8 |
| 64_block_aligned | 108,530 | 32,982 | 32,982 | 32,982 | 32,982 | 13733.8 / 18310.7 / 22591.6 / 22844.1 / 30626.7 |
| 64_pair_opposed | 1,572,864 | 307,503 | 307,503 | 307,503 | 307,503 | 166557.3 / 218208.6 / 231926.7 / 221385.5 / 227955.3 |
| 64_scrambled_opposed | 65,023 | 38,084 | 36,923 | 16,005 | 16,005 | 6791.0 / 7707.3 / 20921.1 / 21257.3 / 28397.5 |
| 64_scrambled_aligned | 53,310 | 27,182 | 24,604 | 16,946 | 16,946 | 5974.9 / 8347.9 / 22066.6 / 25416.1 / 36264.3 |
| 64_sparse_unit | 436,585 | 40,015 | 38,605 | 24,179 | 23,413 | 44858.8 / 52341.1 / 52449.8 / 54625.8 / 61560.6 |
| 64_mixed | 164,927 | 77,111 | 64,610 | 44,807 | 44,512 | 15804.1 / 19958.0 / 21869.7 / 21549.6 / 30193.0 |

Total exact score counts (same order): [2585786, 589698, 569925, 501488, 499980]. Total lower-bound capture (summed over tested feasible tuples; four screening policies in order): [1043265212, 1050173146, 1078694548, 1078941540]. Mask DP states (same policy order): [0, 0, 0, 0, 134148]. Timing wins versus eager across matched individual fixtures: [0, 8, 5, 4, 1]. Timing measures the full Python/NumPy solve, including signature groups, actual feasible join, moment selection, matching, projection, and final scoring. Three order-rotated repeats per fixture; report medians per fixture and then per group. Shared-host timing is descriptive only.

The conditional moment strategy must enumerate compatible stratum triples and compute matrix contributions; when feasible joins are small or signatures have many groups, this overhead can dominate. The mask DP adds further overhead. Scrambled structured fixtures are deliberate demonstrations; they do not imply typical-workload gains. Greedy can approach exact matching on structured banks. No live optimizer, model, or external system was used. These exact finite synthetic certificates do not demonstrate actual speed, general numerical superiority, or changes to any matrix multiplication exponent.

## 6. Reproduction and evidence

Save the following script as verify.py and run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify.py > results.json`. It uses NumPy; timing varies while mathematical counts remain deterministic. The independently grounded direct oracle and full matching check are included.

```python
#!/usr/bin/env python3
"""Exact lock-conditioned parity-moment matching for integer ranking."""
import os,time,json,statistics,itertools,functools
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
D=16
MODES=('dense','block_aligned','pair_opposed','scrambled_opposed','scrambled_aligned','sparse_unit','mixed')
def generate(mode,n,seed):
    rng=np.random.default_rng(seed);r=rng.integers(-3,4,size=D,dtype=np.int64)
    if mode=='dense':vs=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode in ('block_aligned','scrambled_aligned'):
        r=np.repeat(rng.integers(-3,4,size=D//4,dtype=np.int64),4)
        vs=[np.repeat(rng.integers(-5,6,size=(n,D//4),dtype=np.int64),4,axis=1) for _ in range(3)]
    elif mode in ('pair_opposed','scrambled_opposed'):
        q=rng.integers(-3,4,size=D//2,dtype=np.int64);r=np.stack((q,-q),axis=1).ravel()
        vs=[]
        for _ in range(3):
            q=rng.integers(-5,6,size=(n,D//2),dtype=np.int64);vs.append(np.stack((q,-q),axis=2).reshape(n,D))
    elif mode=='sparse_unit':
        r=rng.integers(-1,2,size=D,dtype=np.int64)
        vs=[rng.integers(-1,2,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.3) for _ in range(3)]
    elif mode=='mixed':
        vs=[]
        for _ in range(3):
            q=np.repeat(rng.integers(-3,4,size=(n,D//4),dtype=np.int64),4,axis=1)
            z=rng.integers(-2,3,size=(n,D//2),dtype=np.int64);vs.append(q+np.stack((z,-z),axis=2).reshape(n,D))
    else:raise ValueError(mode)
    if mode.startswith('scrambled'):
        perm=rng.permutation(D);r=r[perm];vs=[v[:,perm] for v in vs]
    return r,vs
def groups(v):
    out={}
    for i,s in enumerate(v[:,:4].sum(axis=1)):out.setdefault(int(s),[]).append(i)
    return out
def compatible(gs):
    a,b,c=gs
    for sa,A in a.items():
        for sb,B in b.items():
            sc=-sa-sb
            if sc in c:yield (sa,sb,sc),(A,B,c[sc])
def join(gs):
    out=[(i,j,k) for _,(A,B,C) in compatible(gs) for i in A for j in B for k in C]
    ids=np.array(out,dtype=np.int64).reshape(-1,3)
    return ids[np.lexsort((ids[:,2],ids[:,1],ids[:,0]))] if len(ids) else ids
def stats(v,gs):
    ans={}
    for s,ids in gs.items():
        x=v[ids];parity=1-2*(x%2)
        ans[s]=(len(ids),x.sum(axis=0),x.T@x,parity.T@parity)
    return ans
def moments(r,vs,gs):
    # Fold r into first family, but keep original correction lock signatures.
    T=[stats(v,g) for v,g in zip([vs[0]+r,vs[1],vs[2]],gs)]
    M=np.zeros((D,D),dtype=np.int64);C=M.copy();N=0;gcount=0
    for signatures,_ in compatible(gs):
        a,b,c=[T[j][s] for j,s in enumerate(signatures)]
        na,sa,qa,pa=a;nb,sb,qb,pb=b;nc,sc,qc,pc=c
        N+=na*nb*nc;gcount+=1
        M+=nb*nc*qa+na*nc*qb+na*nb*qc
        M+=nc*(np.outer(sa,sb)+np.outer(sb,sa))
        M+=nb*(np.outer(sa,sc)+np.outer(sc,sa))
        M+=na*(np.outer(sb,sc)+np.outer(sc,sb))
        C+=pa*pb*pc
    return N,M,C,gcount
def matching(W):
    d=len(W)
    @functools.lru_cache(None)
    def dp(mask):
        if not mask:return (0,())
        a=(mask&-mask).bit_length()-1;rest=mask^(1<<a);best=None
        for b in range(a+1,d):
            if rest>>b&1:
                value,pairs=dp(rest^(1<<b));cand=(value+int(W[a,b]),((a,b),)+pairs)
                if best is None or cand[0]>best[0] or (cand[0]==best[0] and cand[1]<best[1]):best=cand
        return best
    v,p=dp((1<<d)-1);return v,p,dp.cache_info().currsize
def greedy(W):
    remaining=set(range(len(W)));pairs=[]
    while remaining:
        a,b=min(itertools.combinations(sorted(remaining),2),key=lambda t:(-int(W[t]),t))
        remaining.remove(a);remaining.remove(b);pairs.append((a,b))
    return tuple(sorted(pairs))
def plan(M,C,N,policy):
    W=4*np.abs(M)+N-C
    p=tuple((a,a+1) for a in range(0,D,2));states=0
    if policy=='greedy':p=greedy(W)
    if policy=='matched':_,p,states=matching(W)
    a,b=np.array(p).T;sg=np.where(M[a,b]>=0,1,-1)
    return a,b,sg,states,int(sum(W[i,j] for i,j in p))
def projected(x,a,b,sg):return x[...,a]+sg*x[...,b]
def lower(x):return np.sum((x*x+x%2)//2,axis=-1)
def direct(r,vs,plans,M,C,N):
    X=[];best=None;count=0;B=vs[1][:,None,:]+vs[2][None,:,:]
    M2=np.zeros((D,D),dtype=np.int64);C2=M2.copy()
    sums={p:0 for p in plans}
    for i,a in enumerate(vs[0]):
        q=a+B;mask=q[:,:,:4].sum(axis=2)==0
        if not mask.any():continue
        x=(r+q)[mask];vals=np.sum(x*x,axis=1);j,k=np.argwhere(mask)[int(np.argmin(vals))]
        item=(int(vals.min()),(i,int(j),int(k)));best=item if best is None else min(item,best)
        count+=len(x);M2+=x.T@x;P=1-2*(x%2);C2+=P.T@P
        for name,(a,b,sg,_,w) in plans.items():
            L=lower(projected(x,a,b,sg));assert np.all(L<=vals);sums[name]+=int(L.sum())
    assert N==count and np.array_equal(M,M2) and np.array_equal(C,C2)
    for name,(a,b,sg,_,w) in plans.items():
        # Expected bounds exact, use actual sign here (unconditional may differ).
        expected4=2*int(np.trace(M))+sum(4*int(s)*int(M[i,j])+N-int(C[i,j]) for i,j,s in zip(a,b,sg))
        assert 4*sums[name]==expected4
    return best,count,sums
def solve(r,vs,policy):
    gs=list(map(groups,vs));ids=join(gs);n=len(ids)
    if not n:return None,0,0,0,0,0
    costs=[2*(v@r)+np.sum(v*v,axis=1) for v in vs];E=int(r@r)
    G={(i,j):vs[i]@vs[j].T for i,j in itertools.combinations(range(3),2)}
    def score(js):return E+sum(costs[i][js[:,i]] for i in range(3))+2*sum(G[i,j][js[:,i],js[:,j]] for i,j in G)
    def arg(vals,js):
        p=int(np.argmin(vals));return int(vals[p]),tuple(map(int,js[p]))
    if policy=='eager':return arg(score(ids),ids),n,0,0,0,0
    p=int(np.argmin(sum(costs[i][ids[:,i]] for i in range(3))));seed=ids[p:p+1];old=arg(score(seed),seed);ids=np.delete(ids,p,axis=0)
    if policy=='unconditional':
        g=[{0:list(range(len(v)))} for v in vs];N,M,C,gcount=moments(r,vs,g)
    else:N,M,C,gcount=moments(r,vs,gs)
    a,b,sign,states,w=plan(M,C,N,policy)
    P=[projected(v,a,b,sign) for v in vs];z=projected(r,a,b,sign)+sum(P[i][ids[:,i]] for i in range(3))
    work=z.size;ids=ids[lower(z)<=old[0]]
    return (old if not len(ids) else min(old,arg(score(ids),ids))),len(ids)+1,work,gcount,states,w
def brute_match(W,remaining):
    if not remaining:yield 0,();return
    a=remaining[0]
    for b in remaining[1:]:
        for v,p in brute_match(W,tuple(i for i in remaining if i not in (a,b))):
            yield v+int(W[a,b]),((a,b),)+p
def verify_matching():
    for seed in range(64):
        W=np.random.default_rng(seed).integers(-10,11,size=(8,8),dtype=np.int64);W=W+W.T
        v,p,_=matching(W);assert (v,p)==min(brute_match(W,tuple(range(8))),key=lambda t:(-t[0],t[1]))
    return 64
def main():
    pol=('eager','unconditional','adjacent','greedy','matched');out={}
    for n in (24,64):
        for mode in MODES:
            O=[];timing=[];capture=[];gaps=[];none=0
            for seed in range(6):
                r,vs=generate(mode,n,30518+seed);gs=list(map(groups,vs));N,M,C,gcount=moments(r,vs,gs)
                NA,MA,CA,_=moments(r,vs,[{0:list(range(len(v)))} for v in vs])
                pp={p:plan(*( (MA,CA,NA) if p=='unconditional' else (M,C,N)),p)for p in pol[1:]}
                best,count,sums=direct(r,vs,pp,M,C,N);none+=best is None
                assert sums['matched']>=max(sums.values())
                capture.append([sums[p] for p in pol[1:]])
                gaps.append(sums['matched']-sums['greedy'])
                x=[solve(r,vs,p)for p in pol];assert all(a[0]==best for a in x) and x[0][1]==count
                times={p:[] for p in pol}
                for rep in range(3):
                    rot=(seed+rep)%len(pol)
                    for p in pol[rot:]+pol[:rot]:
                        t=time.perf_counter_ns();o=solve(r,vs,p);dt=time.perf_counter_ns()-t
                        assert o==x[pol.index(p)];times[p].append(dt)
                O.append(x);timing.append([statistics.median(times[p])/1000 for p in pol])
            out[f'{n}_{mode}']={'fixtures':len(O),'infeasible':none,'scores':[sum(x[i][1] for x in O) for i in range(len(pol))],'projection_components':[sum(x[i][2] for x in O)for i in range(len(pol))],'compatible_signature_classes':[sum(x[i][3] for x in O)for i in range(len(pol))],'matching_states':[sum(x[i][4] for x in O)for i in range(len(pol))],'total_bound_capture':[sum(x[i] for x in capture)for i in range(len(pol)-1)],'matched_strictly_beats_greedy_capture':sum(g>0 for g in gaps),'median_fixture_wall_us':[round(statistics.median(t[i]for t in timing),2)for i in range(len(pol))],'matched_fixture_wins_vs_eager':[sum(t[i]<t[0] for t in timing)for i in range(len(pol))]}
            with open("checkpoint.json","w") as f:json.dump(out,f,indent=2)
    print(json.dumps({'dimension':D,'numpy':np.__version__,'fixtures':84,'tuple_checks':42*(24**3+64**3),'policies':pol,'matching_brute_checks':verify_matching(),'groups':out},indent=2))
if __name__=='__main__':main()
```

Recorded output:

```json
{
  "dimension": 16,
  "numpy": "2.3.5",
  "fixtures": 84,
  "tuple_checks": 11590656,
  "policies": [
    "eager",
    "unconditional",
    "adjacent",
    "greedy",
    "matched"
  ],
  "matching_brute_checks": 64,
  "groups": {
    "24_dense": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        2763,
        2167,
        2111,
        1947,
        1901
      ],
      "projection_components": [
        0,
        22056,
        22056,
        22056,
        22056
      ],
      "compatible_signature_classes": [
        0,
        6,
        728,
        728,
        728
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        791151,
        817305,
        906893,
        918721
      ],
      "matched_strictly_beats_greedy_capture": 6,
      "median_fixture_wall_us": [
        490.33,
        877.16,
        5987.86,
        5916.5,
        14558.39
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
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        5742,
        2654,
        2654,
        2654,
        2654
      ],
      "projection_components": [
        0,
        45888,
        45888,
        45888,
        45888
      ],
      "compatible_signature_classes": [
        0,
        6,
        397,
        397,
        397
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        2381004,
        2381004,
        2381004,
        2381004
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        758.57,
        1191.11,
        4002.01,
        4155.43,
        12637.83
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
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        82944,
        12961,
        12961,
        12961,
        12961
      ],
      "projection_components": [
        0,
        663504,
        663504,
        663504,
        663504
      ],
      "compatible_signature_classes": [
        0,
        6,
        6,
        6,
        6
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        43904352,
        43904352,
        43904352,
        43904352
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        8527.91,
        11209.77,
        11986.58,
        12440.38,
        19559.39
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        1
      ]
    },
    "24_scrambled_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        3525,
        1782,
        1694,
        781,
        781
      ],
      "projection_components": [
        0,
        28152,
        28152,
        28152,
        28152
      ],
      "compatible_signature_classes": [
        0,
        6,
        621,
        621,
        621
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        1098358,
        1140150,
        1711306,
        1711306
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        473.22,
        844.19,
        5091.81,
        5386.12,
        16511.21
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_scrambled_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        2737,
        1249,
        1169,
        775,
        775
      ],
      "projection_components": [
        0,
        21848,
        21848,
        21848,
        21848
      ],
      "compatible_signature_classes": [
        0,
        6,
        736,
        736,
        736
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        783110,
        822798,
        1166256,
        1166256
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        442.26,
        792.55,
        6545.36,
        6486.57,
        14505.14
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
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        21165,
        1749,
        1662,
        878,
        757
      ],
      "projection_components": [
        0,
        169272,
        169272,
        169272,
        169272
      ],
      "compatible_signature_classes": [
        0,
        6,
        79,
        79,
        79
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        324928,
        330342,
        366780,
        369340
      ],
      "matched_strictly_beats_greedy_capture": 5,
      "median_fixture_wall_us": [
        2226.45,
        2880.22,
        3487.64,
        3568.94,
        10970.17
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
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        8986,
        4688,
        3838,
        2564,
        2500
      ],
      "projection_components": [
        0,
        71840,
        71840,
        71840,
        71840
      ],
      "compatible_signature_classes": [
        0,
        6,
        211,
        211,
        211
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        1549039,
        1774733,
        2127313,
        2145825
      ],
      "matched_strictly_beats_greedy_capture": 3,
      "median_fixture_wall_us": [
        1129.72,
        1569.65,
        2946.34,
        3266.87,
        11592.8
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        0,
        0,
        0
      ]
    },
    "64_dense": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        56685,
        39571,
        38609,
        36506,
        36290
      ],
      "projection_components": [
        0,
        453432,
        453432,
        453432,
        453432
      ],
      "compatible_signature_classes": [
        0,
        6,
        2148,
        2148,
        2148
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        16298083,
        16807257,
        18033025,
        18116487
      ],
      "matched_strictly_beats_greedy_capture": 5,
      "median_fixture_wall_us": [
        8159.58,
        9573.08,
        27873.24,
        24664.61,
        35136.85
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        0
      ]
    },
    "64_block_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        108530,
        32982,
        32982,
        32982,
        32982
      ],
      "projection_components": [
        0,
        868192,
        868192,
        868192,
        868192
      ],
      "compatible_signature_classes": [
        0,
        6,
        546,
        546,
        546
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        45620768,
        45620768,
        45620768,
        45620768
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        13733.82,
        18310.68,
        22591.57,
        22844.14,
        30626.67
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        0
      ]
    },
    "64_pair_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        1572864,
        307503,
        307503,
        307503,
        307503
      ],
      "projection_components": [
        0,
        12582864,
        12582864,
        12582864,
        12582864
      ],
      "compatible_signature_classes": [
        0,
        6,
        6,
        6,
        6
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        859727360,
        859727360,
        859727360,
        859727360
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        166557.34,
        218208.58,
        231926.69,
        221385.54,
        227955.27
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        0
      ]
    },
    "64_scrambled_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        65023,
        38084,
        36923,
        16005,
        16005
      ],
      "projection_components": [
        0,
        520136,
        520136,
        520136,
        520136
      ],
      "compatible_signature_classes": [
        0,
        6,
        2001,
        2001,
        2001
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        19570608,
        20133386,
        32508358,
        32508358
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        6791.04,
        7707.34,
        20921.13,
        21257.28,
        28397.55
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        0,
        0,
        0
      ]
    },
    "64_scrambled_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        53310,
        27182,
        24604,
        16946,
        16946
      ],
      "projection_components": [
        0,
        426432,
        426432,
        426432,
        426432
      ],
      "compatible_signature_classes": [
        0,
        6,
        2455,
        2455,
        2455
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        15227760,
        16741730,
        22715756,
        22715756
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        5974.9,
        8347.86,
        22066.63,
        25416.09,
        36264.33
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        0,
        0,
        0
      ]
    },
    "64_sparse_unit": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        436585,
        40015,
        38605,
        24179,
        23413
      ],
      "projection_components": [
        0,
        3492632,
        3492632,
        3492632,
        3492632
      ],
      "compatible_signature_classes": [
        0,
        6,
        109,
        109,
        109
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        6604551,
        6662575,
        7357125,
        7396239
      ],
      "matched_strictly_beats_greedy_capture": 5,
      "median_fixture_wall_us": [
        44858.85,
        52341.12,
        52449.76,
        54625.79,
        61560.56
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        0,
        0
      ]
    },
    "64_mixed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        164927,
        77111,
        64610,
        44807,
        44512
      ],
      "projection_components": [
        0,
        1319368,
        1319368,
        1319368,
        1319368
      ],
      "compatible_signature_classes": [
        0,
        6,
        222,
        222,
        222
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        29384140,
        33309386,
        40168252,
        40259768
      ],
      "matched_strictly_beats_greedy_capture": 4,
      "median_fixture_wall_us": [
        15804.14,
        19958.03,
        21869.67,
        21549.63,
        30193.05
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
