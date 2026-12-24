# Lock-conditioned dominance certificates for exact finite correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary finite-signature certificate with independently checked synthetic evidence. Not a novelty or peer-review claim.

## Abstract

Uniform candidate dominance can fail to preserve feasibility when choices are coupled by hard constraints. For an additive linear lock, we prove a remedy: only replace candidates within the same lock signature, then calculate the exact minimum replacement difference over compatible completion signatures. The certificate is exact, preserves lexicographic ties, and can dominate a candidate that would be incomparable under unrestricted completion choices. Across 100 synthetic fixtures, all 300 policy outcomes matched independent exhaustive search; all 9,789 conditioned support minima matched explicit completion-vector evaluation. Conditioned screening reduced exact feasible objective scores relative to both a direct signature join and unrestricted same-signature screening, but no reliable runtime improvement was observed.

## 1. Setting and the feasibility issue

Let r be a fixed residual vector and V₀,V₁,V₂ finite nonempty ordered candidate libraries in a common real Euclidean space. Minimize

```text
E(a₀,a₁,a₂) = ‖r+a₀+a₁+a₂‖²
```

over choices aᵢ∈Vᵢ, subject to the additive lock M(a₀+a₁+a₂)=t for fixed linear map M and target t. Resolve exact objective ties by the lexicographically least index tuple. The lock is a mathematical model for finite constrained search; it does not assert that other nonlinear constraints are equivalent to this lock.

The earlier [anchor-dominance certificate](anchor-dominance-correction-ranking.md) and [uniform-dominance frontier](uniform-dominance-frontier.md) assumed independent choices. A replacement that changes the lock signature could be infeasible and invalidate those deletions under this coupled constraint. Restricting replacements to equal signatures repairs feasibility. Conditioning the support bound on compatible signature pairs also strengthens the certificate.

## 2. Exact replacement difference conditioned on lock signatures

Define s(v)=2r·v+v·v and the signature σ(v)=Mv. For each family Vᵢ define its signature-stratum Vᵢ(σ) = {v∈Vᵢ : Mv=σ}. Empty strata are omitted.

For candidate a and proposed retained anchor b in the same family i, require σ(a)=σ(b)=σ. Write δ=a−b, and denote the two other families by j,k. Let

```text
Cᵢ(σ) = {(p,q) : Vⱼ(p), Vₖ(q) nonempty and p+q=t−σ}.
```

If Cᵢ(σ) is empty, no candidate in that stratum can be part of a feasible tuple. Otherwise define

```text
Lᵢ(a,b) =
    s(a)−s(b)
    + 2 min_{(p,q)∈Cᵢ(σ)}
          ( min_{u∈Vⱼ(p)} δ·u + min_{v∈Vₖ(q)} δ·v ).
```

**Proposition.** Lᵢ(a,b) is the exact minimum of the difference between the tuple using a and the tuple using b, over all feasible completions of a. Replacing a by b remains feasible. Therefore a can be safely deleted if Lᵢ(a,b)>0, or if Lᵢ(a,b)=0 and b's index is smaller. If anchors remain retained, all these deletions can be applied simultaneously against bounds from original candidate libraries.

**Proof.** The equal-signature hypothesis implies M(a−b)=0, so every feasible completion using a remains feasible using b and conversely. For fixed u,v the exact squared-error change is s(a)−s(b)+2δ·(u+v), by expanding the squares. The feasible completion set is the disjoint union, over Cᵢ(σ), of products Vⱼ(p)×Vₖ(q). Within each product the minimum of δ·u+δ·v separates into the sum of two per-stratum minima, because there is no remaining coupling inside that signature pair. Taking the minimum over the finite nonempty compatible signature pairs proves exactness. A positive minimum makes every feasible replacement strictly better; a zero minimum guarantees no energy increase and makes any equality lexicographically better when b's index is earlier. Thus no deleted candidate can occur in the lexicographically least minimizing feasible tuple. This proof applies to original libraries, so simultaneous deletion does not invalidate it. □

For comparison, the unrestricted same-signature bound uses a minimum over all individually feasible candidates of each other family, independently. This is weakly smaller because it minimizes over a superset of actual compatible completions. Conditioning can strictly strengthen the bound even when every candidate has some feasible completion, because the relevant completion set depends on the replaced candidate's signature.

## 3. Exact finite signature join and synthetic verification

The finite signature join computes groups and enumerates signature triples whose vector sum equals t. It does not score infeasible candidate combinations. The three policies are:

1. **Join:** rank every feasible tuple in matching signature groups.
2. **Global:** within each feasible signature stratum choose a retained earliest minimum-single-score anchor. Check unrestricted support over each other family's individually feasible candidates.
3. **Conditioned:** same anchors, but use the exact compatible signature-pair support minimum.

All use exact integer Gram scores for the same additive objective and return lexicographically least indices. Signature tuples are exact integer arrays. Test coordinates have absolute magnitude at most 6, dimension 24, lock matrix entries bounded by 1 and one or two lock rows, so signed 64-bit arithmetic is safe throughout.

The fixture bank has sizes 24 and 64 per family, five regimes, ten fixed seeds each. A random linear regime uses two lock rows involving sums/differences of coordinates, not just coordinate selectors. Other regimes are sparse, duplicate ties, deliberately structured conditioned, and infeasible. In the structured regime a family uses signatures +1 and −1, the other families use {0,+1} and {0,−1}, and the one-row lock target is zero. Thus the two signatures in the first family constrain the other families to different strata. A sign-aligned nuisance term is dominated inside each relevant completion group but can look favorable against incompatible groups. Every candidate in this bank participates in some feasible tuple, so merely removing isolated candidates cannot reproduce the conditioned certificate.

The reference checks all **13,798,400 full-product tuple feasibility conditions** across 100 fixtures, including 1,602,739 feasible tuples using direct squared-residual energy. All 300 policy/fixture outcomes match exact objective and index tuple or infeasibility. Twenty deliberately infeasible fixtures return no feasible tuple under all policies. A separate reference builds actual vector completion sums u+v satisfying the lock for every candidate signature and checks the exact conditioned support minimum directly against the grouped minima. All **9,789** certificate checks match; unrestricted support lower bounds also respect the ordering in this independent check.

| Size / regime | Feasible join scores | Global anchor | Conditioned anchor |
|---|---:|---:|---:|
| 24 random linear | 349 | 349 | 326 |
| 24 sparse | 41,087 | 28,204 | 25,528 |
| 24 conditioned | 34,560 | 240 | 20 |
| 24 duplicate ties | 2,496 | 37 | 37 |
| 24 infeasible | 0 | 0 | 0 |
| 64 random linear | 6,376 | 6,376 | 6,226 |
| 64 sparse | 823,919 | 737,185 | 687,629 |
| 64 conditioned | 655,360 | 640 | 20 |
| 64 duplicate ties | 38,592 | 1,961 | 1,245 |
| 64 infeasible | 0 | 0 | 0 |
| **Total** | **1,602,739** | **774,992** | **721,031** |

The structured 64-candidate bank retains two candidates per family and two feasible signature triples per fixture, hence 20 exact scores over ten fixtures. Global leaves 64 candidates in the first family, yielding 640 scores; condition-specific support therefore matters even without isolated candidates. For overall workload, conditioned screening adds 37,649 candidate-compatible-signature-pair evaluations compared with 9,789 global candidate-aggregate bound evaluations (not identical computational operations). These counts are not equivalent to complete dot-product or runtime counts.

## 4. Measured costs and negative runtime result

One x86-64 development-host run used NumPy 2.3.5 with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. Three timed repeats per policy per matched fixture, rotating policy order across seeds/repeats, include computing signatures, join, single scores, Gram matrices, prescreening, and exact finalist ranking. Independent reference generation and replay are excluded from timed region. Table values are medians of fixture-level timing medians, in microseconds.

| Size / regime | Join | Global | Conditioned |
|---|---:|---:|---:|
| 24 random linear | 2,101.44 | 4,020.22 | 4,600.67 |
| 24 sparse | 598.25 | 984.44 | 1,178.41 |
| 24 conditioned | 239.39 | 367.42 | 394.29 |
| 24 duplicate ties | 409.30 | 698.86 | 728.54 |
| 24 infeasible | 354.92 | 327.81 | 339.85 |
| 64 random linear | 17,586.10 | 23,953.53 | 39,206.19 |
| 64 sparse | 3,568.28 | 5,413.11 | 6,858.52 |
| 64 conditioned | 947.28 | 1,033.92 | 985.61 |
| 64 duplicate ties | 1,878.82 | 3,107.44 | 3,606.94 |
| 64 infeasible | 614.93 | 569.09 | 602.91 |

Every nonempty feasible-bank median favors the direct join. Even in the most favorable large designed bank, conditioned screening is slower by bank median and wins only four of ten matched fixture medians. The infeasible branches all execute identical join-only operations, so apparent differences are noise. An earlier host run had a small apparent win on the large designed bank that did not persist in this replay. No reliable speed improvement is claimed. Direct signature join is the defensible default for these implementations and tested sizes. Potential future comparisons include cached per-stratum support projections and more expensive exact downstream objectives, without claiming their benefits now.

## 5. Scope and reproducibility

This elementary separation of a finite compatible completion set into signature products addresses the feasibility issue for one specified additive lock. It does not address other coupled inequalities, nonlinear cancellation or tensor-factor realizability, and it does not certify any live Omega or model-training improvement. Extra feasibility conditions must be shown to survive the replacement and remain exactly represented by the completion sets. The signature map need not be injective; equality is sufficient for replacement under the stated linear lock.

Companion `verify.py` SHA-256 `6c3b8b377939cffeaac2e33688404aca53354d039dc0f447b4eb25f628e0c90c`. Recorded output `results.json` SHA-256 `12359b924c85cc208ce6448ae2dec11765431477befca03e156b883d8521ad5f`; timings may vary. Reproduce with Python 3 and NumPy: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

## Appendix: complete verifier

```python
#!/usr/bin/env python3
"""Exact lock-conditioned uniform dominance with finite signature join."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=24
MODES=("random_linear","sparse","conditioned","duplicate_ties","infeasible")

def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-4,5,size=D,dtype=np.int64)
    M=np.zeros((2,D),dtype=np.int64);M[0,0]=1;M[1,1]=1
    target=np.zeros(2,dtype=np.int64)
    if mode=="random_linear":
        M[0,3]=1;M[1,4]=-1
        V=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="sparse":
        V=[rng.integers(-6,7,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.20) for _ in range(3)]
    elif mode=="conditioned":
        r=np.zeros(D,dtype=np.int64);M=M[:1];target=target[:1]
        V=[]
        for i in range(3):
            a=np.zeros((n,D),dtype=np.int64)
            for k in range(n):
                bit=k%2
                if i==0:
                    a[k,0]=1 if bit==0 else -1
                    a[k,2]=(1 if bit==0 else -1)*(0 if k<2 else int(rng.integers(1,4)))
                elif i==1:
                    a[k,0]=bit
                    a[k,2]=6 if bit==0 else -6
                    a[k,8:16]=rng.integers(-1,2,size=8)
                else:
                    a[k,0]=-bit
                    a[k,2]=6 if bit==1 else -6
                    a[k,16:24]=rng.integers(-1,2,size=8)
            V.append(a[rng.permutation(n)])
    elif mode=="duplicate_ties":
        V=[]
        for _ in range(3):
            a=rng.integers(-3,4,size=(n//4,D),dtype=np.int64)
            a[:1,:2]=0
            b=np.repeat(a,4,axis=0);V.append(b[rng.permutation(n)])
    elif mode=="infeasible":
        V=[rng.integers(1,5,size=(n,D),dtype=np.int64) for _ in range(3)]
    else:raise ValueError(mode)
    assert np.max(np.abs(M))<=1 and np.max(np.abs(target))<=1 and max(np.max(np.abs(v)) for v in [r,*V])<=6
    return r,V,M,target

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def groups(sig):
    out={}
    for i,x in enumerate(sig):out.setdefault(tuple(map(int,x)),[]).append(i)
    return {s:np.array(ind,dtype=np.int64) for s,ind in out.items()}

def solve(r,V,M,target,policy):
    t=tuple(map(int,target));tags=[v@M.T for v in V];gr=[groups(s) for s in tags]
    matching=[]
    for a,b in itertools.product(gr[0],gr[1]):
        c=minus(t,plus(a,b))
        if c in gr[2]:matching.append((a,b,c))
    if not matching:return None,[0,0,0],0,0,0
    prior=[set(x[i] for x in matching) for i in range(3)]
    valid=[np.sort(np.concatenate([gr[i][s] for s in prior[i]])) for i in range(3)]
    scores=[2*(v@r)+np.sum(v*v,axis=1) for v in V]
    G={}
    for i,j in itertools.combinations(range(3),2):G[i,j]=V[i]@V[j].T;G[j,i]=G[i,j].T
    keeps=[dict() for _ in range(3)];comparisons=0;signature_pair_checks=0
    for i in range(3):
        other=[j for j in range(3) if j!=i]
        for sigma in sorted(prior[i]):
            q=gr[i][sigma]
            if policy=="join":keep=q
            else:
                a=int(q[np.argmin(scores[i][q])]) # q sorted: exact tie picks early index
                ds=scores[i][q]-scores[i][a]
                diffs=[G[i,j][q]-G[i,j][a] for j in other]
                if policy=="global":
                    lo=ds+2*sum(w[:,valid[j]].min(axis=1) for j,w in zip(other,diffs))
                    signature_pair_checks+=len(q)
                elif policy=="conditional":
                    compat=[(x[other[0]],x[other[1]]) for x in matching if x[i]==sigma]
                    # Full-support minimum over the compatible pair of signature strata;
                    # each pair's inner support separates, then min across pairs.
                    full=[]
                    for j,w in zip(other,diffs):
                        ss={x[other.index(j)] for x in compat}
                        full.append({s:w[:,gr[j][s]].min(axis=1) for s in ss})
                    lo=ds+2*np.minimum.reduce([full[0][s]+full[1][u] for s,u in compat])
                    signature_pair_checks+=len(q)*len(compat)
                else:raise ValueError(policy)
                drop=(lo>0)|((lo==0)&(q>a));assert not np.any(drop[q==a])
                keep=q[~drop];comparisons+=len(q)
            keeps[i][sigma]=keep
    best=None;triples=0
    for a,b,c in matching:
        q,p,w=keeps[0][a],keeps[1][b],keeps[2][c]
        x,y,z=scores[0][q],scores[1][p],scores[2][w]
        ab=G[0,1][np.ix_(q,p)];ac=G[0,2][np.ix_(q,w)];bc=G[1,2][np.ix_(p,w)]
        cost=x[:,None,None]+y[None,:,None]+z[None,None,:]+2*(ab[:,:,None]+ac[:,None,:]+bc[None,:,:])
        pos=np.unravel_index(int(np.argmin(cost)),cost.shape)
        rec=(int(cost[pos]),(int(q[pos[0]]),int(p[pos[1]]),int(w[pos[2]])))
        triples+=cost.size;best=rec if best is None else min(best,rec)
    return best,[sum(map(len,k.values())) for k in keeps],triples,comparisons,signature_pair_checks

def reference(r,V,M,target):
    sig=[v@M.T for v in V];e=int(r@r);best=None;n=0
    for i,a in enumerate(V[0]):
        slack=sig[0][i,None,None,:]+sig[1][:,None,:]+sig[2][None,:,:]
        feasible=np.all(slack==target,axis=-1);n+=int(feasible.sum())
        if not feasible.any():continue
        t=r[None,None,:]+a[None,None,:]+V[1][:,None,:]+V[2][None,:,:]
        vals=np.sum(t*t,axis=2)-e
        vals=np.where(feasible,vals,np.iinfo(np.int64).max)
        j,k=np.unravel_index(int(np.argmin(vals)),vals.shape)
        rec=(int(vals[j,k]),(i,int(j),int(k)))
        best=rec if best is None else min(best,rec)
    return best,n


def independent_certificates(r,V,M,target):
    # For each candidate vs its own-signature anchor, construct actual compatible
    # completion vectors u+v independently of the grouped support formula.
    tags=[v@M.T for v in V]
    count=0
    for i in range(3):
        j,k=[h for h in range(3) if h!=i]
        U,W=V[j],V[k]
        h=tags[j][:,None,:]+tags[k][None,:,:]
        pair_sums=U[:,None,:]+W[None,:,:]
        ss=2*(V[i]@r)+np.sum(V[i]*V[i],axis=1)
        for sigma,q in groups(tags[i]).items():
            bound=target-np.array(sigma,dtype=np.int64)
            mask=np.all(h==bound,axis=-1)
            if not mask.any():continue
            anchor=int(q[np.argmin(ss[q])]);d=V[i][q]-V[i][anchor]
            actual=(d@pair_sums[mask].T).min(axis=1)
            possible=[]
            for st,J in groups(tags[j]).items():
                req=tuple(map(int,bound-np.array(st,dtype=np.int64)))
                K=groups(tags[k]).get(req)
                if K is not None:possible.append((d@U[J].T).min(axis=1)+(d@W[K].T).min(axis=1))
            sep=np.minimum.reduce(possible)
            assert np.array_equal(actual,sep)
            uncon=(d@U.T).min(axis=1)+(d@W.T).min(axis=1)
            assert np.all(uncon<=actual)
            count+=len(q)
    return count

def main():
    policies=("join","global","conditional");out={}
    for n in (24,64):
        for mode in MODES:
            time_rows=[];results=[];none=0;certs=0
            for seed in range(10):
                args=generate(mode,n,31500+seed)
                best,count=reference(*args);none+=best is None;certs+=independent_certificates(*args)
                obs=[solve(*args,p) for p in policies]
                assert all(x[0]==best for x in obs) and obs[0][2]==count
                assert obs[0][2]>=obs[1][2]>=obs[2][2]
                assert all(a>=b>=c for a,b,c in zip(obs[0][1],obs[1][1],obs[2][1]))
                times={p:[] for p in policies}
                for rep in range(3):
                    rot=(seed+rep)%3
                    for p in policies[rot:]+policies[:rot]:
                        start=time.perf_counter_ns();o=solve(*args,p);dt=time.perf_counter_ns()-start
                        assert o==obs[policies.index(p)]
                        times[p].append(dt)
                results.append(obs);time_rows.append([statistics.median(times[p])/1000 for p in policies])
            out[f"{n}_{mode}"]={"fixtures":len(results),"infeasible":none,"independent_certificates":certs,"feasible_triples_scored":[sum(y[i][2] for y in results) for i in range(3)],"mean_candidate_survivors_by_family":[[round(sum(y[i][1][j] for y in results)/len(results),2) for j in range(3)]for i in range(3)],"anchor_comparisons":[sum(y[i][3] for y in results) for i in range(3)],"signature_pair_checks":[sum(y[i][4] for y in results) for i in range(3)],"median_fixture_wall_us":[round(statistics.median(row[i] for row in time_rows),2) for i in range(3)],"matched_fixture_win_count_vs_join":[sum(row[i]<row[0] for row in time_rows) for i in range(3)]}
    print(json.dumps({"numpy":np.__version__,"dimension":D,"sizes":[24,64],"fixtures":100,"policies":policies,"groups":out},indent=2))
if __name__=="__main__":main()

```
