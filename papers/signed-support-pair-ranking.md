# Integer signed-support certificates for exact joint-correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary Cauchy–Schwarz application, no novelty or peer-review claim. Synthetic experiment only.

## Abstract

A pair of integer correction vectors can be screened for squared-residual improvement without evaluating its exact cross inner product. Disjoint support, sign-specific block norms, and the lower bound of one on each nonzero same-sign integer product give a valid certificate. On 96 synthetic fixtures, the strongest tested bound retained the exact exhaustive minimizer and deterministic tie-break while requiring 6,872 exact pair scores out of 55,296. The experiment measures score counts, not end-to-end acceleration.

## 1. Exact certificate

Let r, a, b ∈ ℤᵈ, with the Euclidean squared-error objective E = ‖r‖². Define the single-correction change

```text
s(v) = 2 r·v + v·v.
```

Expanding the square gives the exact joint difference

```text
||r+a+b||² − ||r||² = s(a) + s(b) + 2 a·b.
```

Partition the coordinate set into disjoint blocks. Within block H, write `P_H(v) = {i ∈ H : v_i > 0}` and `N_H(v) = {i ∈ H : v_i < 0}`, and define `p_H(v)` as the sum of squares of the positive coordinates and `n_H(v)` as the sum of squares of the negative coordinates. The block lower bound is

```text
L_H(a,b) =
    |P_H(a) ∩ P_H(b)| + |N_H(a) ∩ N_H(b)|
  − 1[P_H(a) ∩ N_H(b) ≠ ∅] floor(sqrt(p_H(a)n_H(b)))
  − 1[N_H(a) ∩ P_H(b) ≠ ∅] floor(sqrt(n_H(a)p_H(b))).
```

**Proposition.** `a·b ≥ Σ_H L_H(a,b)`.

**Proof.** Partition the coordinates of block H into the four nonzero sign intersections. Each same-sign product of nonzero integers is positive and at least one, so its contribution is at least the cardinality of the corresponding intersection. For the `P_H(a) ∩ N_H(b)` contribution, the absolute sum is an integer, and Cauchy–Schwarz gives an upper bound `sqrt(p_H(a)n_H(b))`, which can be rounded down without losing validity. That entire contribution is zero if its support intersection is empty. Apply the same argument to `N_H(a) ∩ P_H(b)`. All other products vanish. Summing the four bounds and then summing over the disjoint blocks establishes the proposition. □

The coarser global lower bound is `−floor(sqrt(‖a‖²‖b‖²))`. Analogous unsigned-block and signed-block bounds are valid by the same integer Cauchy argument. A maximum of valid lower bounds remains valid. The experiment uses the cumulative maximum to make the four tested bounds nondecreasing in strength.

## 2. Exact ranking and ties

Let `L(a,b)` be any such lower bound and suppose a finite pair library has an incumbent with exact change `c`. Skip a candidate only when

```text
s(a) + s(b) + 2L(a,b) > c.
```

If the lower bound is equal to `c`, evaluate the pair so that a lexicographic index tie-break can be applied to the exact score. A skipped pair is strictly worse than the incumbent and cannot be the global minimizer or a tied minimizer. Updating only with exact scores therefore preserves the exhaustive lexicographically least minimizing pair. The certificate also works if exact scores are computed in a different order; score counts can depend on ordering. It does not require any particular sign structure of the residual.

## 3. Reproducible synthetic benchmark

The standard-library-only Python verifier (`verify.py`, SHA-256 `2ba77167ba9c56d000f5a5d36e5b0e8b031b582df91832e56f24bdd5df8d6822`) generates six synthetic regimes, 16 fixed random seeds per regime, dimension 48, six blocks of eight, and 24×24 candidate pairs per fixture. All methods begin the same sorted order of independent single-correction changes, and adopt the same strict-worse pruning and lexicographic tie handling. The verifier checks **all 55,296 pairs** against direct residual squared-error changes and all four nested lower bounds, then checks all 384 method/fixture minimizers against exhaustive enumeration.

| Synthetic regime | Total pairs | Global Cauchy | Unsigned blocks | Signed blocks | Signed support |
|---|---:|---:|---:|---:|---:|
| Dense | 9,216 | 3,408 | 3,192 | 2,609 | 1,803 |
| Sparse | 9,216 | 1,283 | 429 | 172 | 42 |
| Block-supported | 9,216 | 2,181 | 367 | 319 | 255 |
| Same block sign | 9,216 | 9,216 | 9,216 | 1,953 | 1,704 |
| Opposite signs | 9,216 | 3,913 | 3,087 | 3,087 | 3,048 |
| Interleaved disjoint supports | 9,216 | 8,184 | 8,184 | 7,301 | 20 |
| **Total exact scores required** | **55,296** | **28,185** | **24,475** | **15,441** | **6,872** |

The strongest bound saves 48,424 exact pair scores (87.57%) against enumeration on this constructed bank. The interleaved supports make the true dot product identically zero, and the strongest bound is exact for all 9,216 pairs in that regime. The opposite-sign regime shows substantially less additional benefit. These are algorithmically counted required cross-inner-product evaluations, not measured runtime savings; the verification code evaluates every dot and bound independently to check validity.

## 4. Limits and adjacent directions

This is a simple consequence of Cauchy–Schwarz, integer rounding and support masks, not a claim of new inequality theory. The integer assumption is needed for the same-sign unit lower bound and floor rounding, and sign blocks must be disjoint. Exact scoring without pruning remains a sensible default when the full dot is cheap or signatures are expensive. The bound certifies a finite candidate library's optimal ranking in the specified additive squared-residual objective; it does not certify that a factor update is realizable, that any cancellation constraint is respected, or that a model's parameter changes are safe or beneficial. Actual Omega candidates, live optimizer integration, and measured model training are outside this study.

**Reproduce:** run `python3 verify.py` in the companion verifier directory. The recorded JSON output SHA-256 is `35b733dd55c695e3ed3598f858375052d2b446bf8c829457ebba41cefcb091d7`; its elapsed-time field may differ on replay. No external data or dependencies are required.


## Appendix: full verifier

```python
#!/usr/bin/env python3
"""Exact pair ranking via signed block/support certificates, synthetic fixture only."""
from math import isqrt
from random import Random
from collections import defaultdict
import json,time

D=48; B=8; N=24

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def single(r,v): return 2*dot(r,v)+dot(v,v)
def sig(v):
    bs=[]
    for start in range(0,len(v),B):
        p=n=pm=nm=0
        for i,x in enumerate(v[start:start+B]):
            if x>0: p+=x*x; pm|=1<<i
            if x<0: n+=x*x; nm|=1<<i
        bs.append((p,n,pm,nm))
    return (sum(p+n for p,n,_,_ in bs),tuple(bs))
def bounds(a,b):
    u=-isqrt(a[0]*b[0]); ub=0; sb=0; spb=0
    for (p,n,pm,nm),(q,m,qm,mm) in zip(a[1],b[1]):
        ub-=isqrt((p+n)*(q+m))
        neg1=isqrt(p*m); neg2=isqrt(n*q)
        sb-=neg1+neg2
        spb+=(pm&qm).bit_count()+(nm&mm).bit_count()
        if pm&mm: spb-=neg1
        if nm&qm: spb-=neg2
    return (u,max(u,ub),max(u,ub,sb),max(u,ub,sb,spb))

def vectors(rng,mode):
    def one(k,side):
        v=[]
        if mode=='dense': return [rng.randint(-5,5) for _ in range(D)]
        if mode=='sparse': return [rng.randint(-9,9) if rng.random()<.13 else 0 for _ in range(D)]
        if mode=='blocks':
            chosen=rng.sample(range(D//B),2)
            return [rng.randint(-7,7) if i//B in chosen else 0 for i in range(D)]
        if mode=='signed':
            return [((1 if i//B%2==0 else -1)*rng.randint(1,9)) if rng.random()<.7 else 0 for i in range(D)]
        if mode=='opposite':
            return [(1 if side==0 else -1)*rng.randint(1,9) if rng.random()<.7 else 0 for i in range(D)]
        if mode=='interleaved':
            return [rng.choice([-7,7]) if (i%2)==side else 0 for i in range(D)]
        raise ValueError(mode)
    return [one(k,0) for k in range(N)],[one(k,1) for k in range(N)]

def verify_fixture(seed,mode):
    rng=Random(seed); r=[rng.randint(-10,10) for _ in range(D)]; A,C=vectors(rng,mode)
    sa=[single(r,v) for v in A]; sc=[single(r,v) for v in C]
    S=[sig(v) for v in A]; T=[sig(v) for v in C]
    order=sorted((a+b,i,j) for i,a in enumerate(sa) for j,b in enumerate(sc))
    exact={}; lower={}; gaps=[0]*4; tight=[0]*4
    for base,i,j in order:
        x=dot(A[i],C[j]); ss=bounds(S[i],T[j]); exact[i,j]=base+2*x
        direct=dot([a+b+c for a,b,c in zip(r,A[i],C[j])],[a+b+c for a,b,c in zip(r,A[i],C[j])])-dot(r,r)
        assert exact[i,j]==direct
        assert all(l<=x for l in ss) and all(a<=b for a,b in zip(ss,ss[1:]))
        for k,l in enumerate(ss):
            gaps[k]+=x-l; tight[k]+=x==l
        lower[i,j]=ss
    ground=min((v,i,j) for (i,j),v in exact.items())
    scored=[]; ties=[]
    # Seed all methods with same exact first move; prune only strictly worse lower
    # bounds, so lexicographic tie-breaking is identical to exhaustive search.
    for k in range(4):
        best=None; n=0
        for base,i,j in order:
            lb=base+2*lower[i,j][k]
            if best is not None and lb>best[0]: continue
            n+=1; val=(base+2*dot(A[i],C[j]),i,j)
            if best is None or val<best: best=val
        assert best==ground; scored.append(n)
    return len(order),scored,gaps,tight

if __name__=='__main__':
    out={}; t=time.perf_counter(); alln=0
    for mode in ['dense','sparse','blocks','signed','opposite','interleaved']:
        n=0; sc=[0]*4; gap=[0]*4; ti=[0]*4
        for seed in range(16):
            nn,ss,gg,tt=verify_fixture(10000+seed,mode); n+=nn
            for k in range(4): sc[k]+=ss[k]; gap[k]+=gg[k]; ti[k]+=tt[k]
        out[mode]={'pairs':n,'scored':sc,'mean_dot_bound_gap':[round(x/n,2) for x in gap],'tight':ti};alln+=n
    print(json.dumps({'fixtures':96,'pairs_verified':alln,'method_order':['global_cauchy','block_cauchy','signed_block','signed_support_and_positive_integer_overlap'],'groups':out,'wall_seconds_total_validation':round(time.perf_counter()-t,4)},indent=2))

```
