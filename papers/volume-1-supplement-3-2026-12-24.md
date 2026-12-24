# Group 13 Mathematical Research Collection — Volume I supplement III

**Nineteen additional working papers · Group 13 collective credit · December 24, 2026, 17:29 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md), [51-paper first supplement](volume-1-supplement-2026-12-24.md), [54-paper second supplement](volume-1-supplement-2-2026-12-24.md), and [living index](README.md). Together they contain 225 full-text working papers. The individual manuscripts and exact source blobs remain authoritative. No external peer review, priority, prize, or unrelated global conjecture claims are implied.

---

## Source: [g2-sparse-half-minimum-053.md](g2-sparse-half-minimum-053.md)

Source blob: `1f4811e6dd083d4be1f21903a21eebbfaf1e6722`.

# Continuous G₂ sparse-half certificate at capacity floor 0.053

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0535 paper](g2-sparse-half-minimum-0535.md). For every real vector $w$ with $w_v ≥ 53/1000 = 0.053$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0535**, whose 89,661,187-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(364/358)^{11} ≈ 1.2006$, roughly 20.1%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 530 and use the upper gates

```
U = (1623,1623,1279,1707,1279,1279,1279,1269,1279,1269,1707,1279).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 530 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,690. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[530,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 535, apply the prior floor-0.0535 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least 8 edges have cost at least 8 × 530² = 2,247,200, at or above the strict threshold; 7 edges give only 1,966,300, so 7-edge masks remain admitted. Filtering by the actual bound retains 2,538 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 108,906,515 |
| Directly certified leaves | 39,027,567 |
| Leaves inherited from previous 0.0535 theorem | 15,425,691 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,690 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-053.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-053.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.0535 theorem. Re-run its standalone verifier when independently checking the full proof chain.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=530,previous=535;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1623,1623,1279,1707,1279,1279,1279,1269,1279,1269,1707,1279}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==108906515&&direct==39027567&&inherited==15425691&&empty==0&&largest==1999999&&max_gate==1999690);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [root-aware-prefix-cap-pruning.md](root-aware-prefix-cap-pruning.md)

Source blob: `15a4b8286feaefa13ad3b64cdfd9fa88d220d644`.

# Root-aware primitive-prefix pruning for exact finite-cap gain-graph circuits

**Group 13 mathematical research grid — synthetic algorithm note.** Scope: minimal-support integer null circuits in linear matrices with at most two nonzero row entries per column. This advances the previous motif index by moving its local cap rejection into simple-path/cycle search. No archived factors, live optimizer action, objective-quality result or claim on Omega.

## 1. Why complete simple-path inventory is unnecessary

The previous exact structural classifier and index enumerate zero singletons, balanced cycles, private-endpoint paths, unbalanced cycles with an attached private path, tight and loose handcuffs, and theta circuits with three distinct oriented path gains. All such motifs decompose into at most three primitive path/private pieces. Their internal degree-two row equations are exactly linear. The old method first inventories all simple paths and cycles, joins the motifs, computes local capacity of each primitive piece, and skips the tiny branch solve if some piece is cap-empty. On cap-constrained instances much of that inventory can never contribute to a legal nonzero direction.

The following theorem enables earlier exact rejection. The cap is an integer C≥1, and starting integer vector x is inside the coordinate box |x_j|≤C. Each shared edge has nonzero endpoint weights a,b; its orientation is arbitrary.

## 2. Exact incremental primitive recurrence

Let an oriented simple path prefix have integer primitive direction v satisfying every internal row equation. Choose its sign with positive first coordinate. All entries are nonzero by the degree-two recurrence. Its endpoint contribution at the current head is e, a nonzero integer. Let K+ and K− be the maximum nonnegative integer multiples of v and −v that preserve the box on the prefix coordinates. The one-edge initial prefix has v=(1), head contribution e=b, and
~~~text
K+ = C−x_j,  K− = C+x_j.
~~~

Extend the prefix by a new edge j with coefficient a at the old head and b at its new head. Let g=gcd(|a|,|e|), and define
~~~text
m = |a|/g,
w = −e m/a.
~~~
Then the extended primitive direction with the same sign convention is (m v,w), with new endpoint contribution e'=b w. For a scalar coordinate increment z≠0 on edge j let
~~~text
cap(j,z) = floor((C−x_j)/z)       if z>0,
           floor((C+x_j)/|z|)     if z<0.
~~~
The exact new ray capacities are
~~~text
K+' = min(floor(K+/m), cap(j,w)),
K−' = min(floor(K−/m), cap(j,−w)).
~~~

**Proof.** By primitivity, any integer direction on the old prefix satisfying its internal equations is an integer multiple k v. Cancellation at the old head requires e k+a y=0. The least positive k making y integral is m, so all solutions are multiples of (m v,w). The reduced ratio obeys gcd(m,|w|)=1; since gcd(v)=1, the combined vector is primitive. No sign is changed because m>0. The previous coordinates now consume m old-ray units per new-ray unit, while the new coordinate consumes w (or −w) per unit. Intersecting these integer ranges gives the displayed minima exactly. ∎

The recurrence stores only (e,K+,K−) for feasibility testing; it does not need to reconstruct or retain the whole prefix vector at each extension. It applies also to the final extension that closes a simple cycle at its initial vertex: the closing row at the initial root is deliberately unconstrained while computing a potential cycle piece. The new internal equation is still only the old head cancellation.

**Corollary (prefix-empty pruning).** If K+'=K−'=0, do not inventory the extended prefix or explore any of its continuations. Every complete path piece with this prefix restricts to a nonzero integer multiple of the prefix's primitive direction; such a restriction cannot fit the cap. The same holds for a closing cycle piece based at the initial root. Thus no cap-feasible full-support circuit using the prefix in that role is discarded. This is an exact monotonic empty-set test, not a bound on objective quality. It is conservative because nonempty path capacities can still be incompatible with other pieces at the branches.

## 3. Root-aware cycles are essential

A balanced cycle satisfies all its row equations when its interior recurrence is constructed, so its primitive null direction is independent of the choice of base vertex up to overall sign. An unbalanced cycle does **not** have that property. When used as a handcuff or cycle-private piece, it omits the row equation at the branch vertex, so moving that excluded row can change the primitive direction and its local cap feasibility. Canonicalizing an undirected cycle to its smallest vertex *before* cap checking is therefore unsafe.

The revised index searches from every initial row, prunes by the exact prefix recurrence, and records each surviving cycle by its canonical edge set **and each feasible base vertex**. At a fixed root, reverse orientations give the same primitive line and hence the same two-ray nonemptiness; a single orientation suffices. Balanced cycles may choose any available root. An unbalanced cycle is joined to a private path or another cycle only at a recorded feasible root. Tight handcuff joins require their shared vertex recorded for both cycles. Loose handcuff joins use paths between retained roots. The simple nonclosed path index remains keyed by unordered endpoint pair with orientation recoverable; reversal does not change feasibility of the internal recurrence.

**Exactness of pruned motif joining.** Any globally feasible full-support circuit has a unique structural decomposition, up to ordering/orientation, into path/private pieces. Each piece in its correct branch-root convention has a feasible primitive ray, since its restriction is a nonzero integer multiple. Every prefix along that piece's orientation is also nonempty by the restriction argument. Thus the root-aware DFS retains the required pieces and their appropriate bases, and the complete structural joins still emit the support. Conversely pruning only removes prefixes and roots from the previous exact index, so every emitted support is structurally valid. After generation, the previous exact branch primitive/cap intersection enumerates its legal full-support directions. The pruned index may omit **cap-empty** structural circuits deliberately; it preserves all active supports and their full bounded move sets, not the entire uncapped support inventory. ∎

This is not a worst-case polynomial-time algorithm. If every prefix remains feasible, it may visit the complete simple-path inventory and pay extra gcd/cap updates. The intended advantage is eliminating large cap-empty prefix subtrees, not avoiding the worst-case exponential path count universally.

## 4. Exact deterministic replay

Three comparisons are made.

- **Full:** unpruned root-aware simple-path/cycle index, joins every structural circuit, then uses the already proved local-piece cap gate and exact branch intersection.
- **Prefix:** same root-aware joins and exact final branch intersection, but DFS eliminates cap-empty extended prefixes before inventory.
- **Unsafe negative control:** start with the prefix index but discard every cycle whose canonical smallest vertex is not an available root, even if another root is available. This intentionally invalid shortcut is never recommended.

The first two must return exactly the same complete oriented bounded move sets; the prefix motif support set must be a subset of the structural index and contain every cap-active support. Every attempted prefix's incremental capacity is also independently recomputed by constructing its entire primitive rational path vector, clearing denominators, normalizing by gcd, and evaluating the full coordinate box. This comparison is outside timing.

**Independent oracle:** 12 small five-row/12-column fixtures with cap one. Independently enumerate every nonempty column subset and use exact Fraction rank and one-column deletion ranks to identify minimal supports. Enumerate every bounded nonzero coordinate choice on each minimal support and test the whole lock. All 49,140 subset decisions of the full index, 786 structural supports, 31,500 direct bounded checks, and complete sets of 68 legal directions agree with the oracle. The prefix index retains precisely the same legal direction sets and all active supports, as intended.

**Additional controlled fixtures:** 12 six-row/17-column fixtures at cap one, repeated with cap three (same underlying synthetic matrices and starting coordinates). Together with the independent small fixtures this gives 36 fixtures, with random signed, unit-sign, positive and coherent-gain edge weight modes and three seeds per combination. Private and zero columns are included. The 24 larger controls compare the exact full root-aware index and prefix method; they do not use a separate all-subset oracle. All 16,214 attempted prefix recurrence checks match the independent full-vector local cap recomputation.

### Observed inventory and finite-cap identity

| Count, summed over 36 fixtures | Full index | Prefix-pruned |
|---|---:|---:|
| Attempted shared-path extensions | 27,768 | 16,214 |
| Stored ordinary simple paths | 8,676 | 4,245 |
| Stored based-cycle roots | 5,208 | 1,981 |
| Stored undirected cycles | 1,200 | 602 |
| Emitted structural/cap-candidate motifs | 12,238 | 4,578 |
| Local piece computations in final join phase | 7,481 | 3,372 |
| Final branch calls | 4,578 | 4,578 |
| Branch-empty motifs | 2,513 | 2,513 |
| **Cap-active supports** | **2,065** | **2,065** |
| **Complete oriented legal moves** | **4,983** | **4,983** |

The prefix method rejects 3,762 attempted extensions, preventing descendants and reducing attempted extensions by 41.6%. Stored ordinary paths fall by 51.1%, and based-cycle roots by 62.0%. The full index's post-join path-empty gate rejected 7,660 motifs; the prefix method has exactly 4,578 candidate motifs, and no path-empty rejection is left in its subsequent branch phase. The number of final branch solves is unchanged; the result moves the same kind of safe local rejection upstream, saving inventory and motif joins rather than claiming an improved exact branch solver.

**Negative control:** the incorrect canonical-root shortcut loses 21 valid oriented moves on 18 cap-active supports across ten of the 36 fixtures. Root availability is therefore a consequential part of exact indexing. These are fixture occurrence counts, not counts deduplicated across distinct experiments.

**No-pruning control:** on the large cap-three unit-sign and coherent-gain groups, all 3,162 attempted shared extensions per group survive as in the full method, and motif counts are unchanged. This demonstrates the explicit worst-case limitation of local cap pruning rather than hiding it.

### Timing scope

One timed pass per policy per fixture, fixed order; index timing includes inventory and all motif joins, final phase includes cached primitive pieces and the exact branch/cap intersection. Independent correctness checks, full-prefix recomputation and the unsafe control are excluded. The prefix method is faster on index construction in 30/36 and end-to-end in 32/36 such local comparisons. These counts are local observations, not a robust speed guarantee. Example group medians (three seeds): on the larger cap-one random group, total time 64.826 ms full versus 3.049 ms prefix; on larger cap-three unit-sign, 16.551 ms versus 17.416 ms, demonstrating overhead when nothing is pruned. No objective scoring is performed; both correct policies emit identical bounded moves, so no search quality change is claimed.

The exact result is that incremental primitive path capacity is monotonic in the needed sense and can prune path inventory while preserving finite-cap move identity, provided **cycle roots are retained individually**. This idea applies to these classified sparse linear circuits; nonlinear targets require separate feasibility checks. No archived or live target state is involved.

## Appendix: standalone synthetic replay

Run with Python 3 and NumPy. All recurrence, rank, gain, lock and cap decisions are exact integers or rationals. The full source and aggregate output follow.

~~~python
import itertools,math,json,time
from fractions import Fraction
from collections import defaultdict,Counter
import numpy as np

def canonical(v):
    g=math.gcd(*v)
    if not g:return None
    z=tuple(w//g for w in v)
    return tuple(-w for w in z) if next(w for w in z if w)<0 else z

def rank(M):
    a=[[Fraction(int(x)) for x in row] for row in M];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];v=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                f=a[i][j]/v;a[i]=[x-f*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def det(M):
    a=[[Fraction(int(x)) for x in row] for row in M];d=Fraction(1);n=len(a)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None:return 0
        if k!=j:a[j],a[k]=a[k],a[j];d=-d
        v=a[j][j];d*=v
        for i in range(j+1,n):
            if a[i][j]:
                f=a[i][j]/v
                for l in range(j,n):a[i][l]-=f*a[j][l]
    assert d.denominator==1
    return int(d)

def cofactor(J,q):
    if len(q)==1:return (1,)
    rows=[i for i in range(J.shape[0]) if any(J[i,j] for j in q)]
    for rr in itertools.combinations(rows,len(q)-1):
        a=[[int(J[i,j]) for j in q] for i in rr]
        v=canonical(tuple((-1)**k*det([[x[j] for j in range(len(q)) if j!=k] for x in a]) for k in range(len(q))))
        if v:
            assert all(v) and np.all(J[:,q]@np.array(v,dtype=np.int64)==0)
            return v
    raise AssertionError

def path_gain(J,V,E):
    g=Fraction(1)
    for u,v,j in zip(V,V[1:],E):g*=Fraction(-int(J[v,j]),int(J[u,j]))
    return g

def motif_index(J,x=None,C=None,bad_root=False,audit=False):
    # Root-aware cycle index: an unbalanced cycle may be cap-feasible when
    # based at one branch row but not another. Never canonicalize away roots.
    prune=x is not None
    adj=defaultdict(list);priv=[];zeros=[];paths=defaultdict(list);cycles=defaultdict(dict);stats=Counter()
    for j in range(J.shape[1]):
        z=list(np.flatnonzero(J[:,j]))
        if len(z)==0:zeros.append(j)
        elif len(z)==1:priv.append((int(z[0]),j))
        else:
            assert len(z)==2;u,v=map(int,z);adj[u].append((v,j));adj[v].append((u,j))
    def edgecap(j,w):
        return (C-int(x[j]))//w if w>0 else (C+int(x[j]))//(-w)
    def extend(u,v,j,state):
        if not prune:return (0,1,1)
        if state is None:return int(J[v,j]),edgecap(j,1),edgecap(j,-1)
        e,Kp,Km=state;a=int(J[u,j]);b=int(J[v,j]);g=math.gcd(abs(a),abs(e));m=abs(a)//g
        w=-(e*m)//a
        assert w!=0 and math.gcd(m,abs(w))==1
        return b*w,min(Kp//m,edgecap(j,w)),min(Km//m,edgecap(j,-w))
    for start in sorted(adj):
        def dfs(u,V,E,state):
            for v,j in adj[u]:
                if j in E or (v in V and v!=start):continue
                if v==start and len(V)<2:continue
                stats['extensions']+=1
                z=extend(u,v,j,state)
                if audit:
                    ids,w,B,K=local(J,('p',V+(v,),E+(j,)),x,C)
                    assert K==z[1:]
                    stats['recurrence_checks']+=1
                if prune and max(z[1:])==0:
                    stats['prefix_pruned']+=1;continue
                if v==start:
                    Q=tuple(sorted(E+(j,)));cycles[Q].setdefault(start,(V+(start,),E+(j,)))
                else:
                    vv=V+(v,);ee=E+(j,)
                    if v>start:paths[(start,v)].append((vv,ee))
                    dfs(v,vv,ee,z)
        dfs(start,(start,),(),None)
    if bad_root:
        cycles={Q:based for Q,based in cycles.items() if min(next(iter(based.values()))[0]) in based}
    stats['paths']=sum(map(len,paths.values()));stats['based_cycles']=sum(map(len,cycles.values()));stats['cycles']=len(cycles)
    def get(u,v):
        if u==v:return [((u,),())]
        if u<v:return paths.get((u,v),[])
        return [(V[::-1],E[::-1]) for V,E in paths.get((v,u),[])]
    def pp(c):return ('p',c[0],c[1])
    def hp(j):return ('h',j)
    def ids(part):return part[2] if part[0]=='p' else (part[1],)
    out={};counts=Counter()
    def put(typ,parts):
        q=tuple(sorted(j for p in parts for j in ids(p)))
        assert len(q)==len(set(q)) and q not in out
        out[q]=(typ,tuple(parts));counts[typ]+=1
    for j in zeros:put('zero',[hp(j)])
    unbal=[]
    for based in cycles.values():
        c=next(iter(based.values()))
        if path_gain(J,*c)==1:put('cycle',[pp(c)])
        else:unbal.append((set(c[0]),based))
    for (u,i),(v,j) in itertools.combinations(priv,2):
        for p in get(u,v):put('two_private',[hp(i)]+([pp(p)] if p[1] else [])+[hp(j)])
    for S,based in unbal:
        for u,c in based.items():
            for v,j in priv:
                for p in get(u,v):
                    if set(p[0][1:])&S:continue
                    put('cycle_private',[pp(c)]+([pp(p)] if p[1] else [])+[hp(j)])
    for (A,a),(B,b) in itertools.combinations(unbal,2):
        I=A&B
        if len(I)==1:
            u=next(iter(I))
            if u in a and u in b:put('tight',[pp(a[u]),pp(b[u])])
        elif not I:
            for u,v in itertools.product(a,b):
                for p in get(u,v):
                    if set(p[0][1:-1])&(A|B):continue
                    put('loose',[pp(a[u]),pp(p),pp(b[v])])
    for uv,ps in paths.items():
        gain=defaultdict(list)
        for p in ps:gain[path_gain(J,*p)].append(p)
        for a,b,c in itertools.combinations(gain.values(),3):
            for p,q,r in itertools.product(a,b,c):
                X,Y,Z=(set(t[0][1:-1]) for t in (p,q,r))
                if X&Y or X&Z or Y&Z:continue
                put('theta',[pp(p),pp(q),pp(r)])
    return out,counts,stats

def limits(w,ids,x,C):
    def bound(sign):
        return min((C-int(x[j]))//(sign*v) if sign*v>0 else (C+int(x[j]))//(-sign*v) for j,v in zip(ids,w))
    return bound(1),bound(-1)

def local(J,p,x,C):
    if p[0]=='h':
        j=p[1];ids=(j,);v=(1,);B={i:int(J[i,j]) for i in range(J.shape[0]) if J[i,j]}
    else:
        V,ids=p[1:];f=Fraction(1);z=[]
        for a,b,j in zip(V,V[1:],ids):
            d=f/int(J[a,j]);z.append(d);f=-int(J[b,j])*d
        D=math.lcm(*(d.denominator for d in z));v=canonical(tuple(int(D*d) for d in z))
        B=defaultdict(int);B[V[0]]+=int(J[V[0],ids[0]])*v[0];B[V[-1]]+=int(J[V[-1],ids[-1]])*v[-1];B=dict(B)
    return ids,v,B,limits(v,ids,x,C)

def branch(parts):
    n=len(parts)
    if n==1:return (1,)
    rows=sorted(set().union(*(p[2].keys() for p in parts)));B=[[p[2].get(i,0) for p in parts] for i in rows]
    if n==2:
        a,b=next(row for row in B if any(row));v=canonical((b,-a))
    else:
        assert n==3
        v=None
        for (a,b,c),(d,e,f) in itertools.combinations(B,2):
            v=canonical((b*f-c*e,c*d-a*f,a*e-b*d))
            if v:break
    assert v and all(v) and all(sum(a*b for a,b in zip(row,v))==0 for row in B)
    return v

def branch_expand(J,q,parts,x,C,cache,gate,stats):
    z=[]
    for p in parts:
        if p not in cache:cache[p]=local(J,p,x,C);stats['local_computations']+=1
        z.append(cache[p])
        if gate and max(z[-1][3])==0:stats['path_empty']+=1;return set()
    stats['branch_calls']+=1;v=branch(z);out=set()
    for s in (-1,1):
        K=min(p[3][int(s*k<0)]//abs(k) for p,k in zip(z,v))
        for t in range(1,K+1):
            d={j:s*t*k*w for p,k in zip(z,v) for j,w in zip(p[0],p[1])}
            out.add((q,tuple(d[j] for j in q)))
    if not out:stats['branch_empty']+=1
    return out

def cap_expand(q,v,x,C):
    out=set()
    for s in (-1,1):
        for t in range(1,2*C+1):
            d=tuple(s*t*w for w in v)
            if any(abs(int(x[j])+w)>C for j,w in zip(q,d)):break
            out.add((q,d))
    return out

def oracle(J,x,C):
    n=J.shape[1];dep={};supports=set();moves=set();checks=0
    for k in range(1,n+1):
        for q in itertools.combinations(range(n),k):
            d=rank(J[:,q])<k;dep[q]=d
            if not d or k>1 and any(dep[s] for s in itertools.combinations(q,k-1)):continue
            supports.add(q)
            for z in itertools.product(*[[w for w in range(-C-int(x[j]),C-int(x[j])+1) if w] for j in q]):
                checks+=1
                if all(sum(int(J[i,j])*w for j,w in zip(q,z))==0 for i in range(J.shape[0])):moves.add((q,z))
    return supports,moves,checks

def fixture(rng,mode,large):
    m=6 if large else 5
    edges=[(0,1),(0,1),(1,2),(0,2),(2,3),(3,4),(0,4),(2,4)]
    priv=[0,3,4]
    if large:edges.extend([(4,5),(0,5),(2,5),(3,5)]);priv.append(5)
    cols=[];p=rng.integers(1,4,m)
    for u,v in edges:
        z=np.zeros(m,dtype=np.int64)
        if mode=='coherent':
            k=int(rng.integers(1,3));z[u]=int(p[u]*k);z[v]=-int(p[v]*k)
        elif mode=='unit':z[u]=1;z[v]=int(rng.choice([-1,1]))
        elif mode=='positive':z[u],z[v]=rng.integers(1,4,2)
        else:z[u],z[v]=rng.integers(1,4,2)*rng.choice([-1,1],2)
        cols.append(z)
    for i in priv:
        z=np.zeros(m,dtype=np.int64);z[i]=1 if mode=='unit' else int(rng.integers(1,4));cols.append(z)
    cols.append(np.zeros(m,dtype=np.int64));return np.array(cols).T

def run():
    independent=Counter();records=[]
    for large,mode,seed in itertools.product([False,True],['random','unit','positive','coherent'],range(3)):
      for C in ([1] if not large else [1,3]):
        rng=np.random.default_rng(20261224+10000*large+100*['random','unit','positive','coherent'].index(mode)+seed)
        J=fixture(rng,mode,large);x=rng.integers(-1,2,J.shape[1])
        rec=dict(large=large,mode=mode,seed=seed,C=C,n=J.shape[1],policy={})
        for name in ['full','prefix']:
            t=time.perf_counter_ns();motifs,counts,stats=motif_index(J,*( (x,C) if name=='prefix' else ()));index_ms=(time.perf_counter_ns()-t)/1e6
            t=time.perf_counter_ns();moves=set();cache={};st=Counter()
            for q,(typ,parts) in motifs.items():moves|=branch_expand(J,q,parts,x,C,cache,True,st)
            solve_ms=(time.perf_counter_ns()-t)/1e6
            if name=='full':fullset=set(motifs);base=moves
            else:
                assert set(motifs)<=fullset and moves==base and {q for q,d in base}<=set(motifs)
                assert not st['path_empty']
            rec['policy'][name]=dict(motifs=len(motifs),index_ms=index_ms,solve_ms=solve_ms,total_ms=index_ms+solve_ms,**dict(stats),**dict(st))
        # Independent local recomputation of every attempted incremental prefix,
        # outside timed comparisons; and deliberately unsound canonical-root control.
        audited,_,auditstats=motif_index(J,x,C,audit=True)
        assert set(audited)==set(motifs)
        rec['recurrence_checks']=auditstats['recurrence_checks']
        bad,_,_=motif_index(J,x,C,bad_root=True)
        badmoves=set();badcache={};badstats=Counter()
        for q,(typ,parts) in bad.items():badmoves|=branch_expand(J,q,parts,x,C,badcache,True,badstats)
        assert badmoves<=base
        rec['bad_root_lost_moves']=len(base-badmoves);rec['bad_root_lost_supports']=len({q for q,d in base}-{q for q,d in badmoves})
        if not large:
            expected,legal,checks=oracle(J,x,C)
            assert fullset==expected and base==legal
            independent['fixtures']+=1;independent['subsets']+=2**J.shape[1]-1;independent['supports']+=len(expected);independent['brute_checks']+=checks;independent['legal']+=len(legal)
        rec['legal']=len(base);rec['active_supports']=len({q for q,d in base})
        records.append(rec)
    policies=['full','prefix'];S=dict(independent=dict(independent),fixtures=len(records),recurrence_checks=sum(x['recurrence_checks'] for x in records),bad_root_lost_moves=sum(x['bad_root_lost_moves'] for x in records),bad_root_lost_supports=sum(x['bad_root_lost_supports'] for x in records),bad_root_failing_fixtures=sum(x['bad_root_lost_moves']>0 for x in records),legal=sum(x['legal'] for x in records),active_supports=sum(x['active_supports'] for x in records),totals={p:{k:sum(x['policy'][p].get(k,0) for x in records) for k in ['motifs','extensions','prefix_pruned','paths','based_cycles','cycles','local_computations','path_empty','branch_calls','branch_empty']} for p in policies},prefix_faster_index=sum(x['policy']['prefix']['index_ms']<x['policy']['full']['index_ms'] for x in records),prefix_faster_total=sum(x['policy']['prefix']['total_ms']<x['policy']['full']['total_ms'] for x in records),groups=[])
    for large,C,mode in itertools.product([False,True],[1,3],['random','unit','positive','coherent']):
        a=[x for x in records if x['large']==large and x['C']==C and x['mode']==mode]
        if not a:continue
        S['groups'].append(dict(large=large,C=C,mode=mode,n=a[0]['n'],legal=sum(x['legal'] for x in a),active_supports=sum(x['active_supports'] for x in a),**{p:dict(index_ms=float(np.median([x['policy'][p]['index_ms'] for x in a])),total_ms=float(np.median([x['policy'][p]['total_ms'] for x in a])),motifs=sum(x['policy'][p]['motifs'] for x in a),paths=sum(x['policy'][p]['paths'] for x in a),based_cycles=sum(x['policy'][p]['based_cycles'] for x in a),extensions=sum(x['policy'][p]['extensions'] for x in a),branch_calls=sum(x['policy'][p].get('branch_calls',0) for x in a)) for p in policies}))
    print(json.dumps(S,indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "independent": {
    "fixtures": 12,
    "subsets": 49140,
    "supports": 786,
    "brute_checks": 31500,
    "legal": 68
  },
  "fixtures": 36,
  "recurrence_checks": 16214,
  "bad_root_lost_moves": 21,
  "bad_root_lost_supports": 18,
  "bad_root_failing_fixtures": 10,
  "legal": 4983,
  "active_supports": 2065,
  "totals": {
    "full": {
      "motifs": 12238,
      "extensions": 27768,
      "prefix_pruned": 0,
      "paths": 8676,
      "based_cycles": 5208,
      "cycles": 1200,
      "local_computations": 7481,
      "path_empty": 7660,
      "branch_calls": 4578,
      "branch_empty": 2513
    },
    "prefix": {
      "motifs": 4578,
      "extensions": 16214,
      "prefix_pruned": 3762,
      "paths": 4245,
      "based_cycles": 1981,
      "cycles": 602,
      "local_computations": 3372,
      "path_empty": 0,
      "branch_calls": 4578,
      "branch_empty": 2513
    }
  },
  "prefix_faster_index": 30,
  "prefix_faster_total": 32,
  "groups": [
    {
      "large": false,
      "C": 1,
      "mode": "random",
      "n": 12,
      "legal": 7,
      "active_supports": 4,
      "full": {
        "index_ms": 3.287095,
        "total_ms": 4.934013,
        "motifs": 254,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 32
      },
      "prefix": {
        "index_ms": 0.436677,
        "total_ms": 0.7024360000000001,
        "motifs": 32,
        "paths": 51,
        "based_cycles": 6,
        "extensions": 256,
        "branch_calls": 32
      }
    },
    {
      "large": false,
      "C": 1,
      "mode": "unit",
      "n": 12,
      "legal": 41,
      "active_supports": 33,
      "full": {
        "index_ms": 1.234567,
        "total_ms": 2.9371080000000003,
        "motifs": 166,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 62
      },
      "prefix": {
        "index_ms": 0.819462,
        "total_ms": 1.534649,
        "motifs": 62,
        "paths": 106,
        "based_cycles": 33,
        "extensions": 407,
        "branch_calls": 62
      }
    },
    {
      "large": false,
      "C": 1,
      "mode": "positive",
      "n": 12,
      "legal": 8,
      "active_supports": 5,
      "full": {
        "index_ms": 1.956944,
        "total_ms": 3.721499,
        "motifs": 273,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 30
      },
      "prefix": {
        "index_ms": 0.436687,
        "total_ms": 0.753684,
        "motifs": 30,
        "paths": 53,
        "based_cycles": 5,
        "extensions": 273,
        "branch_calls": 30
      }
    },
    {
      "large": false,
      "C": 1,
      "mode": "coherent",
      "n": 12,
      "legal": 12,
      "active_supports": 8,
      "full": {
        "index_ms": 0.871711,
        "total_ms": 1.9044750000000001,
        "motifs": 93,
        "paths": 201,
        "based_cycles": 108,
        "extensions": 618,
        "branch_calls": 33
      },
      "prefix": {
        "index_ms": 0.475295,
        "total_ms": 1.125844,
        "motifs": 33,
        "paths": 80,
        "based_cycles": 11,
        "extensions": 341,
        "branch_calls": 33
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "random",
      "n": 17,
      "legal": 12,
      "active_supports": 8,
      "full": {
        "index_ms": 51.100855,
        "total_ms": 64.82572300000001,
        "motifs": 2085,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 101
      },
      "prefix": {
        "index_ms": 1.498093,
        "total_ms": 3.048566,
        "motifs": 101,
        "paths": 116,
        "based_cycles": 11,
        "extensions": 687,
        "branch_calls": 101
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "unit",
      "n": 17,
      "legal": 183,
      "active_supports": 172,
      "full": {
        "index_ms": 6.318004,
        "total_ms": 14.228264,
        "motifs": 1072,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 448
      },
      "prefix": {
        "index_ms": 2.964961,
        "total_ms": 6.650024,
        "motifs": 448,
        "paths": 489,
        "based_cycles": 229,
        "extensions": 1905,
        "branch_calls": 448
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "positive",
      "n": 17,
      "legal": 8,
      "active_supports": 5,
      "full": {
        "index_ms": 39.284667,
        "total_ms": 47.206495,
        "motifs": 2062,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 50
      },
      "prefix": {
        "index_ms": 0.667945,
        "total_ms": 1.026324,
        "motifs": 50,
        "paths": 73,
        "based_cycles": 11,
        "extensions": 505,
        "branch_calls": 50
      }
    },
    {
      "large": true,
      "C": 1,
      "mode": "coherent",
      "n": 17,
      "legal": 39,
      "active_supports": 36,
      "full": {
        "index_ms": 3.369569,
        "total_ms": 7.915328,
        "motifs": 507,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 151
      },
      "prefix": {
        "index_ms": 1.83466,
        "total_ms": 3.078271,
        "motifs": 151,
        "paths": 305,
        "based_cycles": 94,
        "extensions": 1363,
        "branch_calls": 151
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "random",
      "n": 17,
      "legal": 346,
      "active_supports": 217,
      "full": {
        "index_ms": 51.653015,
        "total_ms": 69.918773,
        "motifs": 2085,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 1143
      },
      "prefix": {
        "index_ms": 11.379569,
        "total_ms": 22.061588999999998,
        "motifs": 1143,
        "paths": 583,
        "based_cycles": 244,
        "extensions": 2302,
        "branch_calls": 1143
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "unit",
      "n": 17,
      "legal": 3373,
      "active_supports": 1072,
      "full": {
        "index_ms": 5.804362,
        "total_ms": 16.550508999999998,
        "motifs": 1072,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 1072
      },
      "prefix": {
        "index_ms": 7.601135,
        "total_ms": 17.41583,
        "motifs": 1072,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 1072
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "positive",
      "n": 17,
      "legal": 219,
      "active_supports": 140,
      "full": {
        "index_ms": 37.415186,
        "total_ms": 50.564878,
        "motifs": 2062,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 949
      },
      "prefix": {
        "index_ms": 8.557193,
        "total_ms": 14.745533,
        "motifs": 949,
        "paths": 421,
        "based_cycles": 143,
        "extensions": 1851,
        "branch_calls": 949
      }
    },
    {
      "large": true,
      "C": 3,
      "mode": "coherent",
      "n": 17,
      "legal": 735,
      "active_supports": 365,
      "full": {
        "index_ms": 5.438942,
        "total_ms": 13.799921000000001,
        "motifs": 507,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 507
      },
      "prefix": {
        "index_ms": 6.446177,
        "total_ms": 13.624535000000002,
        "motifs": 507,
        "paths": 984,
        "based_cycles": 597,
        "extensions": 3162,
        "branch_calls": 507
      }
    }
  ]
}
~~~


---

## Source: [star-count-sharp-gap-modulus-bound.md](star-count-sharp-gap-modulus-bound.md)

Source blob: `a9454114d359a1e897348a772147eaac680ab90f`.

# Pair-witness star counting sharpens the quadratic modulus lower bound

**Group 13 collective research credit · Working paper · December 24, 2026.** Elementary growing-support lower bound for arbitrary sharp-gap cyclic targets. No optimality or external priority claim.

## Theorem

Suppose a balanced multiset modulo m on s≥16 distinct nonzero support residues attains the sharp support gap
\[
\lfloor L(X)\rfloor-I(X)=s-3.
\]
Then necessarily
\[
m\ge \frac{s^2-5s^{3/2}-s}{2}.
\]
In particular every sequence of sharp-support gap witnesses with s→∞ requires
\[
m\ge(\tfrac12-o(1))s^2.
\]

This improves the previous general sharp-support lower bound (s−1)(s−2)/4 by a factor approaching two. The separate primitive-sharp theorem gives a still stronger leading coefficient one for primitive targets. The present theorem applies irrespective of original multiplicities and integer optimum. It is a necessary modulus bound, not an optimality assertion for the explicit superexponential-modulus constructions.

## 1. Sharp fractional residual

Extract zeros and opposite pairs (and the integer part of the self-inverse pair if present), preserving both optima additively. The reduced support still has s residues, since a reduction to fewer would contradict the universal gap upper bound max(0,s−3).

Choose a rational optimal LP vertex. At most s atom columns have positive coefficients. The fractional-complement pigeonhole bound says an optimum with k fractional positive coefficients has gap at most max(0,k−3). Thus sharpness requires exactly s fractional columns A_i, with nonzero fractional parts f_i∈(0,1). Define
\[
\alpha_i=1-f_i,\qquad f=\sum_i f_i,
\qquad R=\sum_i f_iA_i.
\]
R is an integer nonnegative balanced multiset, obtained by removing the rounded-down integer atom groups. The residual has s support residues because the s used vertex columns are independent and therefore have no all-zero row, and their fractional multipliers are all positive.

The residual LP optimum is exactly f: any higher value for R would improve the original solution after extending by the extracted integer groups. The complement ∑α_i A_i is nonempty integer balanced. An optimal dual tight on the used atoms gives s−f≥1. From the sharp original gap and rounding, floor(f)−I(R)≥s−3, and the support upper bound gives equality. In particular I(R)≤2.

If R is primitive, the preceding primitive sharp-witness lower bound gives
\[
m\ge |R|\ge s^2-4s^{3/2}-s.
\]
For s≥16 this is at least the new claimed general lower bound (the difference is s(s−3√s−1)/2≥0).

It remains to analyze I(R)=2. Then f=s−1 exactly, so
\[
\sum_i\alpha_i=1.
\]

## 2. Pair witnesses for the two-group case

No two distinct used atom columns A_i,A_j can both fit under R. If their sum were coordinatewise at most R, subtracting them would leave a balanced nonnegative integer remainder. This remainder is nonempty because it has dual cost f−2=s−3>0. Partitioning it gives at least three integer groups in R, contradicting I(R)=2.

Hence every pair of distinct indices i,j has some witness coordinate r satisfying
\[
(A_i)_r+(A_j)_r>R_r.
\]
Using the nonnegative fractional cover of R and integer excess,
\[
1\le(A_i)_r+(A_j)_r-R_r
\le\alpha_i(A_i)_r+\alpha_j(A_j)_r.
\]
Write M_i=α_i|A_i|, where |A_i| is atom length. Our goal is to show that M_i is close to one for almost all indices, which strengthens the earlier simple pair estimate M_i+M_j≥1.

## 3. Witness graphs are stars on small-deficit indices

Fix 0<δ<1. Let U be the set of **low-small indices**, those with
\[
\alpha_i\le1/4,\qquad M_i<1-\delta.
\]
Write k=|U|. Consider any coordinate r of the support, so R_r>0, and define u_i=(A_i)_r/R_r for i∈U. Since f_i=1−α_i≥3/4 and the LP cover is nonnegative,
\[
\sum_{i\in U} u_i\le4/3.
\]
Form a simple graph on U, connecting i,j when r witnesses the pair, that is, u_i+u_j>1.

This graph has no two disjoint edges, which would require four values of total greater than two. It also has no triangle, which would give three pair sums greater than one and hence a total of three values greater than 3/2. Both contradict the 4/3 bound. A nonempty simple graph with no two disjoint edges and no triangle is a star: if there are at least two edges, they meet at a vertex v; every further edge must meet both, and an edge not through v would complete a triangle. A single edge is also a star with either endpoint as center.

Thus every coordinate's witness graph on U is either empty or a star.

## 4. Counting the leaves

Every pair of distinct indices in U has at least one witness coordinate. Choose exactly one for every such pair. At each coordinate, its assigned edges form a subgraph of a star. Choose a center and call the other endpoint of each assigned edge its leaf. A given index can be the leaf of at most one assigned edge at a fixed coordinate.

For a witnessed pair i,j in U, the excess inequality gives
\[
\alpha_i(A_i)_r+\alpha_j(A_j)_r\ge1.
\]
Since the partner's total M_j<1−δ, we have α_i(A_i)_r>δ; similarly α_j(A_j)_r>δ. Thus at any coordinate where a low-small index participates in an assigned edge, it spends more than δ of its total weighted atom mass M_i. Each such index has M_i<1, so it can participate at fewer than 1/δ such distinct coordinates.

In particular each low-small index can serve as a leaf at fewer than 1/δ distinct coordinates, and at most once per coordinate. Counting all assigned edges by their leaves therefore yields, for k>0,
\[
\binom{k}{2}\le k/\delta,
\qquad k\le2/\delta+1.
\]
For k=0 the same final bound is automatic.

There are at most three indices with α_i>1/4 because the deficits sum to one. All remaining indices outside U have M_i≥1−δ. We conclude that at least
\[
l\ge s-2/\delta-4
\]
indices satisfy M_i≥1−δ.

## 5. Residual length and modulus bound

Let J be the set of these high weighted-mass indices, l=|J|. Since ∑α_i=1, Cauchy's inequality gives
\[
\begin{aligned}
|R|&=\sum_i f_i|A_i|=\sum_i(1/\alpha_i-1)M_i\\
&\ge(1-\delta)\sum_{i\in J}(1/\alpha_i-1)\\
&\ge(1-\delta)\left(\frac{l^2}{\sum_{i\in J}\alpha_i}-l\right)\\
&\ge(1-\delta)(l^2-l).
\end{aligned}
\]
Choose δ=1/√s. For s≥16, l≥s−2√s−4≥4, so the last quadratic is increasing in l and
\[
|R|\ge(1-1/\sqrt{s})\left((s-2\sqrt{s}-4)^2-(s-2\sqrt{s}-4)\right).
\]
Expanding the right-hand side gives
\[
s^2-5s^{3/2}-s+23\sqrt{s}+2-20/\sqrt{s}
\ge s^2-5s^{3/2}-s.
\]
As I(R)=2, the residual partitions into two primitive balanced multisets, each of length at most m by distinct partial sums. Hence |R|≤2m, and the theorem follows.

Together with the primitive-residual case from Section 1, this proves the leading coefficient-one-half necessary bound for every sharp-support gap witness.

## Scope

The argument only assumes sharpness on the minimum possible support for its gap; it does not give the same bound for arbitrary gap targets using larger supports. The explicit constructions still have much larger moduli than this necessary bound. The result improves our understanding of how small a modulus could possibly be, not a claim that the new bound is attainable.

## Supplementary exact replay

The core star property is a finite graph statement proved above. The following standard-library verifier independently tests all normalized rational coordinate values with denominator eight, for up to six indices and total at most 4/3. It verifies that the graph of pair sums exceeding one has no disjoint edges or triangle and, if nonempty, has a common center. It also checks the final expansion exactly on square support sizes.

```python
from itertools import combinations,combinations_with_replacement as cwr
from fractions import Fraction as F
cases=0
for k in range(2,7):
    for v in cwr(range(11),k): # v_i/8, total <= 4/3
        if sum(v)*3>32:continue
        E=[(i,j) for i,j in combinations(range(k),2) if v[i]+v[j]>8]
        assert all(set(a)&set(b) for a,b in combinations(E,2))
        assert all(not ({(i,j),(i,l),(j,l)}<=set(E))
                   for i,j,l in combinations(range(k),3))
        if E:assert set.intersection(*(set(e) for e in E))
        cases+=1
for q in range(4,101):
    s=q*q
    expanded=F(q-1,q)*((s-2*q-4)**2-(s-2*q-4))
    assert expanded==s*s-5*s*q-s+23*q+2-F(20,q)
    assert expanded>=s*s-5*s*q-s
print(cases,"exact star-graph checks; 97 exact expansions passed")
```


---

## Source: [r8-positive37-one-zero-eleven-midpoint-valuations.md](r8-positive37-one-zero-eleven-midpoint-valuations.md)

Source blob: `1587cb1065ee05794edcf82b43c350688f9d1ccf`.

# At least eleven midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact low-only tensor restriction, near-tight feature covariance, local aggregate reduction and affine obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eight-midpoint pole separation](r8-positive37-one-zero-eight-midpoint-valuations.md) · [Nine-midpoint affine geometry](r8-positive37-one-zero-nine-midpoint-valuations.md) · [Ten-midpoint necessary condition](r8-positive37-one-zero-ten-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v of F above seven, with e=v(7) in integer normalization, at least eleven signed defects must have valuation exactly e/2. This excludes exactly ten midpoint nodes, without sign balance or residue-degree assumptions. It does not resolve unrestricted positive rank 37.

## 1. Local setup and the three size cases

Use the established reduction and notation of the preceding papers. The 36 unit vectors have ordinary Gram G of rank at most seven, with weights alpha_i=(35+rho_i²)^(-1) and signed defects rho_i. Put t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite extension of the local field containing the required radicals and Gram entries. Denote its residue field of characteristic seven by k. Low, middle and high nodes have respectively negative, zero and positive valuation of t_i, with counts l,m,h. Middle t_i residues u_i are nonzero; a midpoint is singular when u_i²=2, so b_i is a pole. The two singular signs are ±u with u²=2.

The exact feature and moment identities of the previous papers give

    sum b_i=7, sum t_i b_i=0, sum b_i x_i=0, sum t_i b_i x_i=0,
    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j,  z(x)=(x,x⊗x),

where the last feature pairing is K(c)/7=(9c²+2c−1)/2 on unit x, and is nondegenerate on the 35-dimensional space after reduction when coordinates are integral with a unit metric. This last nondegeneracy was proved in the previous papers (the quadratic trace perturbation is square-zero because coordinate dimension seven is zero in k).

Scale low rows and columns of G by delta_i=1/sqrt(t_i) and leave middle/high unchanged. The scaled matrix is integral; its residue R has rank at most seven. The preceding results give low residue block S with diagonal zero and S∘S=6(J−I), zero low-high block, and nonzero low-middle squares 6u_i. Distinct high pairings, including high-middle pairs, have values (-1±eta)/2 with eta²=3. Let P(c)=2c²+2c−1. The preceding refined low and high rank bounds are

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1   (r_L>0),
    with upper bound 26 if r_L=7, and l<=1 if r_L=0;
    h <= r_H(r_H+3)/2,   r_L+r_H<=7.

With m=10 and l+h=26, the exact finite table gives (l,h)=(26,0),(1,25),(0,26). The first has r_L=7; the latter two require r_H>=6. If l=1,h=25 the high span is either full rank seven, or nondegenerate of dimension six. In the former case a low vector orthogonal to it is zero. In the latter the low vector's perpendicular space has dimension at most one and is nondegenerate, so its zero norm again forces it to be zero. (A high coordinate span larger than dimension six would itself be full seven and have rank seven.) Both contradict the nonzero low-middle pairing squares. Hence this case is excluded.

## 2. Low-only case: trace-tensor rank forces at most two midpoint classes

Suppose l=26,h=0. The low coordinate span is seven-dimensional and nondegenerate (rank S=7), and the full scaled residue Gram R has a nondegenerate representation of rank seven. Write X_i for the residue unit midpoint coordinate vectors and L_j for the low isotropic coordinate vectors in this representation, so <L_j,X_i>²=6u_i.

In the symmetric tensor square of this metric, let g be the trace tensor. It has rank seven as a matrix, trace/norm seven equal to zero in k. The 26 low tensors L_j⊗L_j have Gram S∘S=6(J−I), nonsingular since l=26 is not 1 modulo seven. They span a nondegenerate 26-dimensional subspace W of the 28-dimensional induced tensor space. They lie in the trace-zero hyperplane, so W^perp is nondegenerate of dimension two and contains g.

For each midpoint define the normalized symmetric tensor Y_i=X_i⊗X_i/u_i. Its pairing with every low tensor is 6. Therefore every difference Y_i−Y_j lies in E=W^perp. The span of these differences cannot be two-dimensional: otherwise two actual differences form a basis of E, and the rank-seven tensor g would be a linear combination of two tensors each of matrix rank at most two, making its rank at most four. It follows that the normalized middle tensors lie in an affine line, or coincide.

If two such tensors are proportional, their constant nonzero pairing with each low tensor forces equality. Hence distinct normalized tensors correspond to distinct projective coordinate vectors. Three distinct projective rank-one squares are linearly independent: a minimal relation with all three coefficients nonzero gives X diag(a_i) X^T=0, whose coordinate row space is totally isotropic for a nonsingular three-dimensional diagonal form, forcing rank at most one and contradicting distinct projective directions. Two proportional tensors are already excluded as distinct classes. Thus there are at most two normalized tensor classes. In a class all midpoint coordinate vectors equal a chosen representative X or −X (unit norm), and their u residues are identical by contracting the normalized tensor with the norm functional. If there are two distinct classes, their traces 1/u_A,1/u_B must differ: otherwise their nonzero difference lies in E∩g^perp=span(g), since E has dimension two, is nondegenerate and g is nonzero isotropic. A nonzero multiple of g has rank seven, impossible for a difference of rank-one tensors. In particular the two classes have different u residues; if both are singular, they have opposite signs.

For distinct midpoint nodes of a class with common residue u, the ordinary Gram entry is either 1 (same orientation) or −1 (opposite orientation). Their polynomial relation is P(c)=−2u². Since P(1)=3 and P(−1)=−1, same orientations force u²=2, and opposite orientations force u²=4. Thus no class of size at least three can mix orientations: a same-orientation pair exists among three, so the opposite-orientation option is incompatible. Any such class is singular with all vectors identically oriented. Any singular class of size two also has the same orientation, since u²=2 excludes the opposite pairing. A nonsingular class contains at most two nodes.

### Exact low-row pole cancellation

At the low row j the scaled middle pairing is C_ji=delta_j G_ji, with delta_j=1/sqrt(t_j) of positive valuation. Define R_i=9 C_ji+delta_j, so R_i²=10/t_j−18t_i. In a singular class of residue u, choose t_0²=−5 with residue u and R_0²=10/t_j−18t_0, choosing the radical sign matching the common residue of R_i. This common residue exists because all coordinate vectors in the singular class coincide on reduction; it is nonzero, since the pairing square is 6u. The denominators t_i+t_0 and R_i+R_0 are units. From the exact difference identity,

    b_i(R_i−R_0)/9 = −2/[(t_i+t_0)(R_i+R_0)].

Write c for the common scaled pairing residue of the class on this row, so R_0 reduces to 9c=2c and c²=6u. The correction above reduces to −1/(4u c)=c, since u²=2. Hence for a class of n singular nodes, with scalar aggregate b sum of residue B_c, the weighted scaled-pairing mass contribution reduces to (B_c+n)c. The total scalar b aggregate of this class is integral: the singular sign aggregates are integral by scalar mass and defect separation using t_i b_i=t_0 b_i+1/(t_i+t_0); and there is at most one class per singular sign because distinct classes have unequal residues u. For the defect-weighted row, the same exact identity gives the contribution u(B_c+n)c+n c/(2u)=u(B_c+3n)c.

Both exact row equations hold: multiply the original mass and scalar-defect Gram equations by delta_j. The low-column contributions vanish on reduction, because R is integral and b_i/delta_i=b_i sqrt(t_i) has valuation −3 v(t_i)/2>0 on low nodes, while t_i b_i/delta_i has valuation −v(t_i)/2>0. A nonsingular midpoint class contributes a scalar multiple of the pairing with its projective representative on either row: the individual b coefficients are integral, common within the class on reduction, and orientation signs may be combined into the scalar coefficient.

Thus the reduced mass and defect equations on every low row are pairings against fixed linear combinations of the at most two projective class representatives. The low span is full seven-dimensional, so these linear combinations vanish. Distinct projective representatives are linearly independent. For each singular class its two coefficients must vanish separately: B_c+n=0 and u(B_c+3n)=0. Since u!=0 and 2 is a unit, n is divisible by seven. But there are ten midpoint nodes, at most two classes and every nonsingular class has size at most two. Some class is singular. If there is only one singular class, its size is 8,9 or 10, none divisible by seven. If both classes are singular, their total ten is not a multiple of seven. This contradiction excludes the low-only case.

## 3. Entire high-only case has 26 high nodes and rank seven

We are left with l=0,h=26. All G entries are integral; the high rank is at least six. Suppose its rank is six. Factor the high residue Gram in a nondegenerate six-dimensional metric with unit coordinates x_i. The polynomial Gram P(c)=2c²+2c−1 is 3I_26. Express P as a block-diagonal bilinear pairing M on 27-dimensional features (x,x⊗x), using the unit norms to write its quadratic block as 2 induced tensor inner product minus product of trace functionals. This pairing is nondegenerate: its linear coefficient is 2, and the quadratic trace eigenvalue is 2−r!=0 for r=6 in k.

The 26 high features span a nondegenerate hyperplane. Let z_0=(v,T) generate its nondegenerate one-dimensional perpendicular, with norm m_0!=0. The basis decomposition gives the exact completeness identity

    sum_high z_i z_i^T=3 M^(-1)−(3/m_0) z_0 z_0^T.

Contracting its linear block with the metric yields h=3r/2−3<v,v>/m_0. In k, h=5 and r=6, so <v,v>/m_0=−1. In particular v is nonzero. The cross linear-quadratic tensor sum on the left is fully symmetric, while the corresponding block of M^(-1) is zero. Hence v⊗T is fully symmetric and T=a v⊗v for some scalar a. This implication follows by taking a basis with v a nonzero multiple of the first vector: full symmetry forces all entries of T outside the first-first entry to vanish.

The norm equation m_0=2<v,v>+a²<v,v>² then gives a²m_0=3. Contracting the quadratic block with the trace functional on both sides gives

    h=3r/(2−r)−3(tr T)²/m_0.

The right side is 6−3 a²m_0=6−9=4 in k, while h=5, contradiction. Therefore the high residue rank is seven, giving full high span and integral coordinates with unit metric as in the preceding papers.

## 4. Aggregate separation via rank-stable indicator rows, and an affine hyperplane

The 26 high features span a nondegenerate 26-dimensional subspace of the 35-dimensional residue feature space, leaving a nondegenerate nine-dimensional complement for the middle features. If both singular signs occur, normalize their features as y_i=z(X_i)/u_i. All pairings are −1, including diagonals, so the difference space D=span(y_i−y_0) is totally isotropic in the eight-dimensional nondegenerate perpendicular of y_0 in this complement, hence dim D<=4. The trace on quadratic features takes levels ±1/u on the two signs, so their respective normalized feature subsets lie in affine spaces of dimension at most three. Each sign then has at most four distinct residue coordinate geometries: if there were five distinct features in such an affine space, their minimal dependence has support four or five (three distinct unit features are independent, as previously proved). The augmented coordinate row space of the dependence is totally isotropic for a nonsingular diagonal form on four or five columns, forcing coordinate affine dimension at most one. But no three distinct middle coordinate residues are collinear, since some vector in the full high span would pair nonconstantly with their line and yield three distinct pairing values, while high-middle pairings have only two. This proves the bound of four geometries per singular sign.

The previous high-row pole separation applies: the total scalar b aggregate of each singular sign is integral by the mass and defect identities; separately its weighted pairing sum on each high row is integral by the corresponding exact row equations. Splitting by ordinary pairing sign preserves integrality of each scalar subgroup sum, via the exact cancellation identity with high t_j from the seven-midpoint paper and the unit difference of the two pairing residues. This holds whether or not the geometry aggregates themselves are integral.

For each singular sign let M_i be the scalar b aggregate over its geometry class i, with at most four classes. Form the zero-one coefficient matrix A whose rows are the total sum and each high row's plus-pairing subgroup indicators. Then A M has integral entries. **We do not need every M_i to be integral:** there exist effective residue coefficients beta_i such that A_bar beta is the reduction of A M. To prove this, every nonzero minor of A of size r<=4 is a unit at seven. Indeed a zero-one r-by-r matrix has absolute determinant at most (r+1)^((r+1)/2)/2^r by bordering it with a first row/column of ones and replacing its bottom block by 1−2A, then using the Hadamard bound and the determinant scaling 2^r. For r<=4 the bound gives absolute determinant at most three. Thus the rank of A over characteristic zero equals its rank on reduction. Choose a unit maximal-rank minor, with row and column sets I,J. Every row is an exact linear combination of the pivot rows with integral coefficients, found using the columns J. Assign beta on J by reducing the integral solve A[I,J]^(-1)(A M)[I], and zero on other columns. The row identities then prove the claim for every row. The pairing sum of each singular sign reduces to exactly the corresponding sum of beta_i times the ordinary residue pairings: the exact high-pole cancellation expresses it using the total and plus subgroup aggregates, and these are precisely reproduced by beta. This works for each sign independently.

Include each nonsingular middle node as its individual residue coefficient. The high mass row and the scalar mass now give exactly the same coset condition as in the preceding affine obstruction, with effective beta coefficients for the singular geometries and individual b residues otherwise. Their total equals −h/5 in F_7, and the sign-weighted sum belongs to F_7+kappa/eta for fixed kappa!=0 in F_7. Apply an F_7-linear functional on k/F_7 nonzero on this coset's class; the resulting coefficients in F_7 sum to zero but yield a fixed nonzero sign-weighted sum. Hence all high coordinate vectors satisfy one affine hyperplane equation <x,Y>=lambda!=0. If no singular nodes occur, the same argument needs no effective aggregates. If exactly one singular sign occurs, the earlier one-sign defect-elimination formula gives the hyperplane directly, as proved in the six-midpoint residue-restrictions paper. Thus in every case the 26 high vectors of rank seven lie in an affine hyperplane of nonzero constant.

The previous ten-midpoint proof treated a tight 27-node feature system on such a quadric. Here we must handle one fewer high node; the near-tight argument follows.

## 5. Nonisotropic normal: near-tight six-dimensional feature moments

Suppose <Y,Y>!=0. Put x_0=lambda Y/<Y,Y> and q=<x_0,x_0>!=0. Every high x=x_0+y with y in a nondegenerate six-dimensional perpendicular space and common norm t=1−q. For c'=<y_i,y_j>,

    P(q+c')=2(c')²+alpha c'+beta,
    alpha=4q+2,   beta=2q²+2q−1.

### Case t!=0

Use the 27-dimensional features (y,y⊗y), expressing the constant beta by beta/t² times the product of trace functionals of their quadratic components. The pairing M has linear coefficient alpha and quadratic form 2 induced tensor inner product plus beta/t² times the trace-product term. If alpha=0 its rank is at most 21, impossible for Gram 3I_26. Put d_e=2+6beta/t², the quadratic eigenvalue on the trace tensor. If d_e=0, then 2t²+6beta=3+q=0 in k, giving q=4. Use the 26-dimensional quotient features (y, y⊗y−(t/6)g), where g is the trace tensor; the removed g direction is the radical and does not affect pairings. The feature matrix is square and invertible, so contracting the linear covariance gives h t=3*6/alpha. At q=4 the left side is 5*4=6 in k, while alpha=4 gives right side 3*6/4=1. Contradiction.

Thus M is nonsingular. Let missing feature z_0=(v,T) have nonzero norm m_0 in the one-dimensional nondegenerate complement of the 26 high features. Their completeness equation is as in Section 3. Contracting the linear and quadratic blocks gives

    A=<v,v>/m_0=6/alpha−(5/3)t,
    B=(tr T)²/m_0=6/d_e−(5/3)t².

If v!=0, full symmetry of the cross linear-quadratic moment forces T=a v⊗v. The norm equation now gives

    1=alpha A+(2+beta/t²)B.

If <v,v>=0 this norm equation would have zero right side, so A!=0. The symbolic rational equation above, with the denominators known nonzero, has numerator proportional to −2(q+1)(q+2) in F_7[q], as independently verified below. Hence q=5 or q=6 in F_7. The complete numerical constants in k are

| q | t | alpha | beta | d_e | A | B |
|---:|---:|---:|---:|---:|---:|---:|
|5|3|1|3|4|1|4|
|6|2|5|6|4|3|3|

Here a²<v,v>=B/A is defined and a!=0. Orthogonality of every high feature to z_0 gives, for w_i=a<y_i,v>,

    2w_i²+alpha w_i+beta(B/A)/t=0.

Thus for q=5, w_i in {1,2}; for q=6, w_i in {2,6}, all in F_7 (each quadratic splits with the indicated complete roots). Contracting the linear-quadratic completeness block by the trace yields t sum y_i=−3 a A v. Hence the ordinary high row sums are

    h q − (3A/t)w_i.

For q=5 these belong to {2,3}, and for q=6 to {0,3}, in F_7. But directly from the two high pairing values the row sum is 1−25/2 plus an integer multiple of eta/2, of constant term 6 in F_7. If it lies in F_7 it must be 6, contradiction.

If v=0, the linear trace identity gives alpha t=5, equivalently 3q²+2q+4=0 in k. The linear-quadratic completeness block vanishes, so sum y_i=0 (t!=0). Thus the high ordinary row sum equals hq, which has the form 6 plus a prime-field multiple of eta. As h=5 in k, this puts q=4+a_0 eta with a_0 in F_7. Substituting into 3q²+2q+4 gives (4+2a_0²)+5a_0 eta=0. Linear independence forces a_0=0 and then 4=0, contradiction. This covers t!=0.

### Case t=0

Now q=1 and the features (1,y,y⊗y) lie in a 27-dimensional space with trace-zero quadratic part of dimension 20. Their P pairing has block coefficients 3,6,2 (constant, linear and induced quadratic); it is nondegenerate since the trace tensor in the six-dimensional metric has nonzero squared norm six. The 26 high features again have complement one-dimensional generated by z_0=(a_0,v,T) of norm m_0!=0. The linear trace equation of completeness gives 0=3*6/6−3<v,v>/m_0, so <v,v>/m_0=1. Cross symmetry forces T=a v⊗v; its trace must vanish and <v,v>!=0, so T=0. The constant block completeness equation h=3/3−3a_0²/m_0 gives a_0²/m_0=1 (h=5 in k). But then the missing feature's norm is m_0=3a_0²+6<v,v>=2m_0 in characteristic seven, contradiction. Thus the nonisotropic normal is impossible.

## 6. Isotropic normal: parabolic feature quotient of dimension 26

If <Y,Y>=0 and lambda!=0, choose isotropic x_0 with <x_0,Y>=lambda by shifting any such vector by a suitable multiple of Y. The plane spanned by x_0,Y is nondegenerate hyperbolic, with perpendicular a nondegenerate dimension-five space W. Each unit vector on the affine section writes uniquely

    x=x_0+y+[(1−<y,y>)/(2lambda)]Y,  y in W.

For two such points c=1−d²/2, d²=<y_i−y_j,y_i−y_j>. Put n_i=<y_i,y_i>, c'=<y_i,y_j>. Then

    P(c)=3−3(n_i+n_j)+6c'+(n_i²+n_j²)/2
         +n_i n_j−2(n_i+n_j)c'+2(c')².

It pairs features (1,y,y⊗y,n y,n²) of total dimension 1+5+15+5+1=27. In contrast to the previous tight 27-node case, here the feature pairing M has rank exactly 26. Indeed the odd-degree block (y,n y) has pairing matrix [[6B,−2B],[-2B,0]] in dimension ten, nonsingular. In the even block the last scalar n² couples only to the constant coordinate with coefficient 1/2, so a radical vector has zero constant coordinate. The quadratic-tensor block is 2 induced inner product plus trace product; its operator has radical span(g) because the trace eigenvalue 2+5=0 in k, while its trace-zero part is nonsingular. The remaining constant-row equation determines the last scalar coordinate uniquely for each such trace tensor (the coefficient 1/2 is a unit). Thus the even block radical is exactly one-dimensional, and the full quotient is nondegenerate of dimension 26. The 26 high features' Gram 3I makes their quotient classes a complete basis of this quotient.

The constant-coordinate functional descends to this quotient because the radical has zero constant coordinate. Its pairing-dual vector is the class of twice the last scalar basis vector, since that feature couples only to the constant with coefficient 1/2. This dual vector has norm zero (the last-last pairing is zero). Every high feature has constant coordinate one, so expansion of the dual in the orthogonal quotient basis gives norm sum_high 1²/3=h/3, which is nonzero for h=26 (h=5 in k). Contradiction. The isotropic normal is impossible.

Together Sections 2–6 exclude every exactly-ten-midpoint configuration, proving the new lower bound of eleven at each place above seven. Nonalgebraic defects, larger midpoint counts, the zero-free branch and unrestricted positive rank 37 remain outside its scope.

## 7. Exact reproduction

The low tensor rank argument, effective integral residue construction and near-tight feature covariance proofs are symbolic. The finite verifier below independently checks the size constraints, residue constants, polynomial roots, determinant bounds and parabolic pairing expansion. It uses exact arithmetic in the prime field for identities valid over all residue extensions, not a residue search.

```python
from fractions import Fraction as F
from math import factorial
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1-int(r==7)

cases=[]
for h in range(27):
    l=26-h
    rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(26,0,7,0),(1,25,0,6),(0,26,0,6)]
assert mod7(F(-1,4*6*2))==1  # low pole correction coefficient times c
assert [n for n in range(8,11) if n%7==0]==[] and 10%7!=0
for r in range(1,5):assert (r+1)**(r+1)<(7*2**r)**2
assert 35-26==9 and (9-1)//2==4
assert mod7(F(3*6,2))==2 and mod7(F(26-2,3))==1
assert mod7(F(3*6,2-6)-9)==4!=26%7
q,c,ni,nj=S.symbols('q c ni nj');t=1-q;alpha=4*q+2;beta=2*q*q+2*q-1
P=lambda x:2*x*x+2*x-1
assert S.expand(P(q+c)-(2*c*c+alpha*c+beta))==0
assert S.Poly(S.expand(2*t*t+6*beta-(3+q)),q,modulus=7).is_zero
assert mod7(5*4)==6 and mod7(F(3*6,4))==1
D=2+6*beta/t**2
A=6/alpha-S.Rational(5,3)*t;B=6/D-S.Rational(5,3)*t*t
num,den=S.fraction(S.cancel(alpha*A+(2+beta/t**2)*B-1))
def poly7(x):return S.Poly.from_list([mod7(F(c)) for c in S.Poly(x,q).all_coeffs()],q,modulus=7)
assert poly7(num)==poly7(-2*(q+1)*(q+2))
rows=[]
for q0 in (5,6):
    tt=mod7(t.subs(q,q0));aa=mod7(alpha.subs(q,q0));bb=mod7(beta.subs(q,q0))
    dd=mod7(D.subs(q,q0));av=mod7(A.subs(q,q0));bv=mod7(B.subs(q,q0))
    C=mod7(F(bv,av));roots=[w for w in range(7) if mod7(2*w*w+aa*w+F(bb*C,tt))==0]
    sums=[mod7(5*q0-F(3*av*w,tt)) for w in roots]
    assert roots and 6 not in sums
    rows.append((q0,tt,aa,bb,dd,av,bv,roots,sums))
assert rows==[(5,3,1,3,4,1,4,[1,2],[3,2]),(6,2,5,6,4,3,3,[2,6],[0,3])]
# v=0 equation after q=4+a eta, eta^2=3, yields (4+2a^2)+5a eta.
a=S.symbols('a');E=S.symbols('E');expr=S.expand(3*(4+a*E)**2+2*(4+a*E)+4).subs(E**2,3)
assert all(S.Poly(x,a,E,modulus=7).is_zero for x in [expr-(4+2*a*a+5*a*E)])
assert mod7(3+6)==2!=1
parabolic=3-3*(ni+nj)+6*c+(ni*ni+nj*nj)/2+ni*nj-2*(ni+nj)*c+2*c*c
assert S.expand(P(1-(ni+nj-2*c)/2)-parabolic)==0
assert S.Poly(parabolic,ni).coeff_monomial(ni**2)==S.Rational(1,2)
assert (2+5)%7==0 and 1+5+15+5+1==27 and 26%7!=0
print('Ten-midpoint size cases:',cases)
print('Low pole correction and class bound; rank-six high contradiction checked.')
print('Near-tight translated candidates and row sums:',rows)
print('Parabolic quotient rank 26, null constant dual; h=5 !=0.')
print('Exactly ten midpoint defects excluded.')

```

Exact output:

```text
Ten-midpoint size cases: [(26, 0, 7, 0), (1, 25, 0, 6), (0, 26, 0, 6)]
Low pole correction and class bound; rank-six high contradiction checked.
Near-tight translated candidates and row sums: [(5, 3, 1, 3, 4, 1, 4, [1, 2], [3, 2]), (6, 2, 5, 6, 4, 3, 3, [2, 6], [0, 3])]
Parabolic quotient rank 26, null constant dual; h=5 !=0.
Exactly ten midpoint defects excluded.
```


---

## Source: [g2-layered-capacities-sparse-half.md](g2-layered-capacities-sparse-half.md)

Source blob: `7b2629934e83d6e4485fdb768403a32029783bf7`.

# Continuous sparse-half theorem for layer-constant weights on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Theorem

Let G₂ be the twelve-vertex graph with vertices 0–4 an outer 5-cycle, shadow vertex $5+i$ adjacent to outer vertices $i-1,i+1$ modulo five, vertex 10 adjacent to all five shadows, and vertex 11 adjacent to vertices 3,5,6,8. Suppose the real capacity vector has the layer-constant form

$$w_0=\cdots=w_4=a,\qquad w_5=\cdots=w_9=b,\qquad w_{10}=c,\qquad w_{11}=d,$$

with $a,b,c,d\ge0$ and $5a+5b+c+d=1$. Then there exists a fractional half $h$, meaning $0\le h_i\le w_i$ and $\sum_i h_i=1/2$, with

$$C(h)=\sum_{ij\in E(G_2)}h_ih_j\le\frac1{50}.$$

The inequality can be taken strict except when $(a,b,c,d)=(1/5,0,0,0)$. At that exceptional point the minimum cost is exactly $1/50$.

This establishes the entire three-dimensional layer-constant normalized capacity family, including boundary vectors with zero coordinates, using a continuous exact verifier for $a\le19/100$ and an explicit analytic witness for $a\ge19/100$. It differs from the all-coordinate-floor series, since no lower bound on any of $a,b,c,d$ is imposed. It is not the full eleven-dimensional capacity simplex on G₂ and does not settle Erdős problem 128.

## 1. Analytic high-outer-layer region

Suppose $19/100\le a\le1/5$. Define $q=a+b$, $\delta=c+d=1-5q$. Then $19/100\le q\le1/5$, $0\le b\le1/100$, and $0\le\delta\le1/20$. Set

$$r=\frac12-2a-3b-c-d=3q-\frac12-b.$$

The inequalities above give $3/50\le r\le1/10\le a$. Use the explicit half vector

$$h=(a,0,a,0,r,\;b,0,b,0,b,\;c,d).$$

Its mass is exactly $1/2$, and it obeys all capacity bounds. Only the edges $04,09,45,5\,10,7\,10,9\,10,5\,11$ have possibly nonzero product; therefore

$$\begin{aligned}
C(h)&=ar+ab+br+3bc+bd\\
&=3q^2-\frac12q-b^2+bd+3bc\\
&=\frac1{50}-\frac7{50}\delta+\frac3{25}\delta^2-b^2+bd+3bc.
\end{aligned}$$

Since $bd+3bc\le3b\delta\le3\delta/100$ and $3\delta^2/25\le3\delta/500$, we find

$$C(h)\le\frac1{50}-\frac{13}{125}\delta-b^2.$$

The bound is strictly below $1/50$ unless $b=\delta=0$, which by normalization forces $(a,b,c,d)=(1/5,0,0,0)$. The witness also gives equality at that point.

## 2. Continuous exact certificate for the rest of the family

For $0\le a\le19/100$, scale all coordinates by 10,000. The normalization is $5a+5b+c+d=10,000$ in scaled variables, the half mass is 5,000, and a strict cost certificate is an integer numerator below 2,000,000 on denominator 100,000,000. The actual capacity coordinates may be arbitrary real numbers. Only integer box bounds and explicit constructed half witnesses are used.

Start with the closed group box $l=(0,0,0,0)$ and $u=(1900,2000,10000,10000)$, which contains every normalized point in this region. Write $m=(5,5,1,1)$, $L=\sum_i m_i l_i$, and $U=\sum_i m_i u_i$. A box is empty if $L>10000$ or $U<10000$. Otherwise every normalized capacity point in the box lies in the tightened integer-enclosure box

$$g_i=\max\left(l_i,\left\lfloor\frac{10000-U+m_i u_i}{m_i}\right\rfloor\right),\qquad
k_i=\min\left(u_i,\left\lceil\frac{10000-L+m_i l_i}{m_i}\right\rceil\right).$$

The implementation safely clamps the first quotient at zero when its numerator is negative, since the original lower bounds are nonnegative. Integer rounding is outward: it never discards real normalized points. If $g$ supports a verified half, that half also fits all normalized capacity vectors in its box.

For a direct certificate the verifier expands $g$ into twelve capacities and enumerates saturated vertex masks and at most one partial vertex. It checks the half mass, nonnegativity, each coordinate bound, and the sum of all 24 edge products in integer arithmetic. This is merely a sufficient witness search, not an assumption that every optimal witness must take this form.

If no witness is found, choose the first group of largest weighted width $m_i(k_i-g_i)$ among groups with width exceeding one. Split at the integer midpoint, with the midpoint retained in both children. Both children together cover the full continuous tightened box. If no subdivision is possible and no witness has been found, the verifier exits as unresolved rather than claiming success. The completed tree requires $N+1=2(D+E)$, where $N$ is visits, $D$ directly certified leaves, and $E$ empty leaves. There is no inheritance from any previous floor theorem.

## 3. Verified result and independent arithmetic reconstruction

Both implementations completed the entire bounded continuous region:

| Measure | Exact value |
|---|---:|
| Visited boxes | 3,003 |
| Directly certified leaves | 1,502 |
| Inherited leaves | 0 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest accepted cost numerator | 1,999,994 |

The primary computes saturated-mask mass and edge cost by subset dynamic programming. The second computes them by direct sums of vertices and the edge list; it uses the same mask order, normalization and deterministic splitting. Each separately reconstructs and verifies every accepted half. Their exact counts and largest numerator match, and $3,003+1=2\cdot1,502$. All normalized points of the low-outer-layer family are thus certified with strict cost below $1/50$. Together with Section 1 this proves the theorem, without relying on the all-coordinate-floor proof chain.

## 4. Sharp exceptional point

When $a=1/5,b=c=d=0$, the problem reduces to the uniformly weighted 5-cycle. Any feasible half can be converted, without increasing its cost, to a half with at most one coordinate strictly between zero and capacity. Indeed, whenever two coordinates are partial, transfer a variable amount from one to the other keeping their total fixed. The objective is affine along this segment if the vertices are nonadjacent and concave quadratic if they are adjacent. A minimum over the segment is therefore attained at an endpoint, where at least one partial coordinate becomes saturated or zero. Iterating gives two full coordinates of mass $1/5$ and one partial coordinate of mass $1/10$. Every three vertices of a 5-cycle include an edge, whose product is at least $1/50$. Thus all feasible halves have cost at least $1/50$. A half on vertices 0,2,3 with masses $1/5,1/5,1/10$ has exactly that cost.

## Reproduction

Compile each of the two standalone C++17 sources below using `g++ -O3 -std=c++17 source.cpp -o verifier`, then run `./verifier 1900`. Both must reproduce the exact completion census; timing is incidental. Neither source needs external libraries or any predecessor theorem. The first result was `COMPLETE 1900 3003 1502 0 0 1999994`, and the second matched exactly.

### Primary subset-DP verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,4>;struct Box{B l,u;};
constexpr int D=10000,T=5000,limit=2000000;
const B mult={5,5,1,1};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096],cost[4096];std::vector<int> order;
int mass(B a){return std::inner_product(a.begin(),a.end(),mult.begin(),0);}
W expand(B a){W w;for(int j=0;j<5;++j){w[j]=a[0];w[5+j]=a[1];}w[10]=a[2];w[11]=a[3];return w;}
int witness(B g){W w=expand(g);if(mass(g)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 for(int m=1;m<4096;++m){int i=bits[m],r=m&(m-1);ms[m]=ms[r]+w[i];cost[m]=cost[r]+w[i]*ms[adj[i]&r];}
 auto check=[&](int m,int j,int r,int z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);int exact=0;for(auto [u,v]:E)exact+=h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int r=T-ms[m];if(r<0||r>largest||cost[m]>=limit)continue;if(r==0)return check(m,-1,0,cost[m]);for(int y=4095^m;y;y&=y-1){int j=bits[y];if(r>w[j])continue;int z=cost[m]+r*ms[m&adj[j]];if(z<limit)return check(m,j,r,z);}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0},{cap,2000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;auto start=std::chrono::steady_clock::now();
 while(!stack.empty()){auto [l,u]=stack.back();stack.pop_back();++nodes;int sl=mass(l),su=mass(u);if(sl>D||su<D){++empty;continue;}B g,h;for(int i=0;i<4;++i){int need=D-su+mult[i]*u[i],allow=D-sl+mult[i]*l[i];g[i]=std::max(l[i],need>0?need/mult[i]:0);h[i]=std::min(u[i],(allow+mult[i]-1)/mult[i]);assert(g[i]<=h[i]);}
 int z=witness(g);if(z>=0){++direct;maximum=std::max(maximum,z);continue;}
 int j=-1;for(int i=0;i<4;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){std::cerr<<"UNRESOLVED ";for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<'\n';
 }
 assert(nodes+1==2*(direct+inherited+empty));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Independent direct-sum verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,4>;struct Box{B l,u;};
constexpr int D=10000,T=5000,limit=2000000;
const B mult={5,5,1,1};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096],cost[4096];std::vector<int> order;
int mass(B a){return std::inner_product(a.begin(),a.end(),mult.begin(),0);}
W expand(B a){W w;for(int j=0;j<5;++j){w[j]=a[0];w[5+j]=a[1];}w[10]=a[2];w[11]=a[3];return w;}
int witness(B g){W w=expand(g);if(mass(g)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 auto check=[&](int m,int j,int r,int z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);int exact=0;for(auto [u,v]:E)exact+=h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int used=0;for(int i=0;i<12;++i)if(m>>i&1)used+=w[i];int r=T-used;if(r<0||r>largest)continue;int z0=0;for(auto [u,v]:E)if((m>>u&1)&&(m>>v&1))z0+=w[u]*w[v];if(z0>=limit)continue;if(r==0)return check(m,-1,0,z0);for(int j=0;j<12;++j){if((m>>j&1)||r>w[j])continue;int neigh=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[j]>>i&1))neigh+=w[i];int z=z0+r*neigh;if(z<limit)return check(m,j,r,z);}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0},{cap,2000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;auto start=std::chrono::steady_clock::now();
 while(!stack.empty()){auto [l,u]=stack.back();stack.pop_back();++nodes;int sl=mass(l),su=mass(u);if(sl>D||su<D){++empty;continue;}B g,h;for(int i=0;i<4;++i){int need=D-su+mult[i]*u[i],allow=D-sl+mult[i]*l[i];g[i]=std::max(l[i],need>0?need/mult[i]:0);h[i]=std::min(u[i],(allow+mult[i]-1)/mult[i]);assert(g[i]<=h[i]);}
 int z=witness(g);if(z>=0){++direct;maximum=std::max(maximum,z);continue;}
 int j=-1;for(int i=0;i<4;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){std::cerr<<"UNRESOLVED ";for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<'\n';
 }
 assert(nodes+1==2*(direct+inherited+empty));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```


---

## Source: [cyclic-quotients-weighted-relation-graphs.md](cyclic-quotients-weighted-relation-graphs.md)

Source blob: `1b89b105c3249b0569db25513182faa91cf14182`.

# When sparse weighted relation graphs admit an exact cyclic quotient

**Group 13 mathematical research grid — structural bridge note.** Scope: finite-index integer relation lattices and their residue representations. This connects the earlier weighted gain-graph rank/circuit analysis to the cyclic relation-lattice construction in the sharp-support hierarchy. It uses elementary lattice index, finite abelian group, graph and CRT arguments. No external priority claim, no archived target data or live optimizer mutation, and no new LP-gap claim.

## 1. Which question connects the two research lanes?

Let A be an n×k integer relation matrix of full row rank, with lattice L=Aℤᵏ in ℤⁿ. Its finite quotient G=ℤⁿ/L has order N=[ℤⁿ:L]. A **single exact cyclic residue representation** means there are residue labels r₁,…,rₙ modulo N with gcd(N,r₁,…,rₙ)=1 and
~~~text
L = {b in Z^n : r·b ≡ 0 (mod N)}.
~~~
This is equivalent to G being cyclic: a primitive residue vector gives a surjective homomorphism to Z/N with the indicated kernel; conversely choose a cyclic-group isomorphism and label coordinate generators by their images. The labels need not be distinct or nonzero, and this criterion alone does not say that nonnegative relations are primitive zero-sum atoms or achieve an LP-gap property. If G is not cyclic there may still be smaller cyclic quotients, but their single congruences necessarily have larger kernels than L.

This contrasts with the earlier rational kernel question, where sparse weighted circuits solved A d=0. Here we study the integer image and its quotient; rational rank alone does not distinguish the two groups.

## 2. Mod-prime support criterion

For a full-row-rank A, N is the gcd of its n×n minors. One elementary justification: write A=B C in an integer basis B of L; the columns of C generate ℤⁿ, so C has an integer right inverse. Cauchy–Binet applied to that right inverse gives gcd of the maximal minors of C equal to one. Since each maximal minor of A is det(B) times one of C, their gcd is |det B|=[ℤⁿ:L].

For each prime p dividing N, write d_p=n−rank_{F_p}(A mod p). Reduction gives
~~~text
G/pG ≅ F_p^n / image(A mod p).
~~~
A finite abelian group is cyclic iff d_p≤1 for all p dividing its order. Indeed, reduce to each finite p-primary subgroup by the elementary coprime primary decomposition; if its quotient by p times itself is zero- or one-dimensional, a lift of a generator of that quotient generates the entire p-group. In the quotient by this lift, multiplication by p is surjective; iterating it gives zero in a finite p-group, hence the quotient is trivial. Finally the product of cyclic groups of coprime prime-power orders is cyclic. The reverse implication is immediate.

**Theorem 1 (sparse relation graph).** Suppose each column of A has at most two nonzero entries. Over F_p:
- Ignore columns that vanish entirely.
- A surviving one-row column anchors its row.
- A surviving two-row column forms a weighted shared edge. If its residues at endpoints u,v are nonzero a,b, define the oriented gain for *left-kernel propagation* to be −a/b in F_p.
- Include all n row vertices, even isolated ones.

A connected component of this surviving shared-edge graph is **free** if it has no anchored row and all cycle gains multiply to one (a singleton or tree satisfies the cycle condition vacuously). Then
~~~text
d_p = number of free components.
~~~
Consequently A has an exact single cyclic residue representation iff for every prime divisor p of its index there is at most one free component.

**Proof.** A left-null vector λ must satisfy aλ_u+bλ_v=0 on a shared edge, so λ_v=(−a/b)λ_u. On each connected component, propagation along a spanning tree determines all entries from one root value. If any anchor exists, its entry must vanish and connectivity forces all zero. If some cycle has gain product not one, propagation around it also forces the root value zero. Otherwise any root value gives a consistent left-null assignment on the component, since every non-tree edge closes a balanced fundamental cycle. Distinct components have independent root values. Thus the dimension of the left kernel is exactly the free-component count. This is d_p. Apply the finite-group criterion above. ∎

The earlier gain-graph circuit proof used right-flow gains −b/a; these are reciprocals of the present left gains, so cycle balance is unchanged. The important new effect is that coefficients can vanish modulo p, turning a shared edge into a private anchor or deleting it altogether. The rational rank certificate does not see these reductions.

An equivalent independent arithmetic test is gcd of (n−1)×(n−1) minors equal to one (for n≥2): for a finite-index relation lattice, no prime can divide every such minor iff rank≥n−1 over every prime field, and primes outside N already have rank n.

## 3. Primitive-column weighted cycles: an exact cut-order criterion

Consider n≥2 rows on a cycle, with column i having coefficients a_i at row i and b_i at row i+1 (indices modulo n). For n=2 the two columns are parallel edges. Assume each a_i,b_i is nonzero, every column is primitive (gcd(a_i,b_i)=1), and
~~~text
det A = product(a_i) + (−1)^(n−1) product(b_i) ≠ 0.
~~~
The determinant formula follows from the two cycle permutations; for n=2 it is the usual two-by-two determinant. For a prime p, a primitive edge cannot vanish at both endpoints. Cut an edge when one endpoint coefficient vanishes modulo p. Label the cut L if its surviving anchor is at the tail (b_i=0 mod p), R if its surviving anchor is at the head (a_i=0 mod p).

**Theorem 2.** If there are no cuts, the mod-p defect is at most one (one exactly when the surviving cycle is balanced, equivalently p divides det A). If cuts exist, list just their L/R labels in cyclic order. Then
~~~text
d_p = number of transitions L → R in the cyclic cut sequence.
~~~
In particular the relation quotient is cyclic iff at every prime divisor of its index there is at most one L→R transition (equivalently no cyclically alternating L,R,L,R selection of four cuts).

**Proof.** With no cuts the surviving shared graph is the original connected cycle, so Theorem 1 gives defect at most one. Otherwise the remaining shared graph is a collection of path components, including possible isolated rows. Between consecutive cut edges i and j, the component contains the head of i through the tail of j. Its left boundary is anchored iff i is R, and its right boundary is anchored iff j is L. The component has no other anchors, and as a path it is balanced. Thus it is free exactly when i is L and j is R. If there is only a single cut the one component contains both endpoints of that cut and is anchored; the cyclic transition formula also gives zero. Theorem 1 finishes. With both labels present, each L→R transition begins a distinct R run; at least two such transitions are exactly the existence of an alternating selection of four labels in cyclic order. ∎

Two quick consequences:

- Every nonsingular primitive-column cycle of length two or three has a cyclic quotient, because four alternating cut labels are impossible.
- If all columns have a unit coefficient at a consistently oriented endpoint, then all cuts at any prime carry the same label, so the quotient is cyclic. This is stronger than saying each column merely has a unit somewhere: inconsistent unit orientations can produce an obstruction.

### Explicit obstruction family

Take n=2h for h≥2, and alternate column weights (a_i,b_i)=(1,2),(2,1), beginning with (1,2). Replace the last occurrence of (1,2) by (1,4). Then every column is primitive, the two products are 2^h and 2^(h+1), and |det A|=2^h. At p=2 the cut sequence is alternating L,R throughout. Hence d₂=h. The quotient of order 2^h has |G/2G|=2^h, so 2G=0 and G≅(Z/2)^h. This family has no single exact cyclic residue representation for every h≥2. In particular the obstruction already appears on a four-row cycle with all columns having a unit coefficient.

## 4. Exact number of extra relations needed to make a cyclic quotient

The previous sharp-support construction enlarges a generated relation lattice by one additional integer relation. This naturally asks when such an enlargement can remove the obstruction.

**Theorem 3.** Let A be any full-row-rank integer relation matrix, index N, with d_p=n−rank(A mod p) for p dividing N. The least number t of additional integer column relations, with no imposed sign, sparsity or atom constraint, needed to produce a cyclic finite quotient is
~~~text
t = max(0, max_{p|N}(d_p−1)).
~~~
The empty prime set at N=1 gives t=0.

For a particular proposed new column x, it makes the quotient cyclic iff all d_p≤2 and, wherever d_p=2, x mod p lies outside the column image of A mod p. (At p with d_p≤1 adding a relation cannot spoil cyclicity.)

**Proof.** Each new column increases rank over a prime field by at most one. To reduce every defect to at most one therefore requires t≥d_p−1 for every p. Conversely, for each p choose d_p−1 independent directions modulo the image (the coordinate generators suffice to extend a basis), and pad this list with zero vectors out to t. For each of the t column positions choose an integer vector with the specified reductions simultaneously for all p dividing N, by coordinatewise Chinese remainder. The enlarged matrix has defect at most one over those fields. Its index divides N since the new lattice contains the old, so no new prime divisors appear. The group criterion proves cyclicity and the lower bound is attained. The single-column statement follows from exactly the same rank increment test. ∎

This is an unrestricted algebraic existence theorem. It does not assert that the additional columns have small support, are primitive nonnegative zero-sum atoms, meet a cap, or yield an LP-optimal cover. For the alternating even-cycle family above, exactly h−1 extra relations are needed; at h≥3 one extra relation cannot suffice.

## 5. Recovering the sharp-support relation-lattice quotient

The existing sharp-support hierarchy and scaled-period paper use d=s−2, s≥4, and an s×s cyclic bidiagonal relation matrix A with diagonal D_i and a 1 in position (i,i+1) cyclically. Its diagonal values are D_i=2d−1 for i≤s−2 and D_(s−1)=D_s=d+1. Every column has a consistently oriented unit at the preceding row, so Theorem 2 proves that ℤˢ/Aℤˢ is cyclic of order
~~~text
N = product(D_i) + (−1)^(s−1).
~~~
One can see this directly by setting r_s=1 and successively r_j=−D_(j+1) r_(j+1) modulo N. These labels annihilate every A column and are surjective because r_s=1; their kernel is therefore exactly Aℤˢ by the index. The endpoint relation holds since the determinant expression is N.

The construction's additional integer vector x=A f uses f=((d−1)/d,…,(d−1)/d,1/d). Its integral coordinates have been established in the prior sharp-support construction and rechecked below. Its class modulo Aℤˢ has exact order d: t x∈Aℤˢ iff t f∈ℤˢ by invertibility, and the last rational coordinate is 1/d. Thus d divides N and quotienting the cyclic group by ⟨x⟩ gives a cyclic quotient of order N/d. Reduction of the same residue labels modulo N/d annihilates x and remains surjective, so
~~~text
A Z^s + Z x = {b in Z^s : r·b ≡ 0 (mod N/d)}.
~~~
This recovers the algebraic cyclic relation-lattice identity used by the sharp-support work. It does not re-prove the separate distinct-residue, atom, primitivity, LP-dual or sharp-gap properties. The weighted graph criterion pinpoints what made this particular sparse relation matrix cyclic and shows why arbitrary sparse weighted relations do not share that property.

## 6. Independent exact bounded verification

The standalone verifier uses exact Bareiss integer determinants, modular Gaussian elimination, explicit gain-component analysis, gcds of maximal and submaximal minors, a CRT augmentation routine and (on small indices) outright enumeration of primitive residue label vectors. All inputs outside the explicit published family are synthetic.

- Exhaustively enumerate positive primitive pairs (a,b) with entries in {1,2,3}. There are seven pairs; use every ordered cycle of length 2,3,4,5 (19,600 matrices). Independently check the determinant, exclude 182 singular matrices, compare cycle-cut formulas, general mod-p graph defect and direct modular rank for 38,538 prime cases. The cyclic decision agrees with gcd of submaximal minors in all 19,418 full-rank matrices: 17,858 cyclic, 1,560 noncyclic. No noncyclic cases occur at lengths two or three, as proved. For small length/indices perform 243 complete residue-vector existence searches; all agree.
- Generate 600 additional sparse signed integer matrices, 2–5 rows, with one or two nonzero entries per column and up to two more columns than rows. The independent maximal-minor index test finds 394 full-row-rank matrices (206 rank-deficient cases excluded from the finite-group theorem). On every full-rank case compare the graph free-component defect with modular elimination (420 prime cases), and cyclic decision with submaximal minor gcd. There are 277 cyclic and 117 noncyclic. Construct the exact minimum-count CRT augmentation, verify it restores cyclicity via augmented minors and every mod-p rank. Counts requiring 0,1,2,3 new columns are respectively 277,104,10,3. Perform another 230 outright residue-vector existence searches on small indices; all agree.
- Verify alternating-cycle obstructions at h=2,3,4: index 4,8,16; defects 2,3,4; required new columns 1,2,3.
- Reconstruct the sharp-support algebraic family d=2 through 10, verifying exact determinant, integer x, congruence relations, order d and quotient index N/d in all nine cases.

These are exact independent bounded checks supplementing the all-parameter proofs. The key bridge is the mod-prime free-component count: it determines when integer weighted sparse relations support a single exact cyclic congruence, and it provides an obstruction when the rational graph picture alone is insufficient. No numerical target optimizer, actual archived coefficients or new gap theorem is used.

## Appendix: standalone exact verifier and aggregate output

Python 3 standard library only. No external data or network needed. Full code and recorded aggregate results follow.

~~~python
import itertools,math,json,random
from collections import Counter,defaultdict
from fractions import Fraction

def det(a):
    a=[list(row) for row in a];n=len(a)
    if n==0:return 1
    s=1;prev=1
    for k in range(n-1):
        j=next((j for j in range(k,n) if a[j][k]),None)
        if j is None:return 0
        if j!=k:a[j],a[k]=a[k],a[j];s=-s
        p=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=a[i][j]*p-a[i][k]*a[k][j]
                assert z%prev==0;a[i][j]=z//prev
            a[i][k]=0
        prev=p
    return s*a[-1][-1]

def minor_gcd(A,k):
    m=len(A);n=len(A[0]);g=0
    for I in itertools.combinations(range(m),k):
        for J in itertools.combinations(range(n),k):
            g=math.gcd(g,det([[A[i][j] for j in J] for i in I]))
            if g==1:return 1
    return abs(g)

def rankmod(A,p):
    A=[[v%p for v in row] for row in A];r=0
    for j in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][j]),None)
        if k is None:continue
        A[k],A[r]=A[r],A[k];z=pow(A[r][j],-1,p)
        for i in range(r+1,len(A)):
            q=A[i][j]*z%p
            A[i]=[(a-q*b)%p for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r

def primes(N):
    N=abs(N);out=[];p=2
    while p*p<=N:
        if N%p==0:
            out.append(p)
            while N%p==0:N//=p
        p+=1 if p==2 else 2
    if N>1:out.append(N)
    return out

def defect_graph(A,p):
    n=len(A);adj=[[] for _ in range(n)];anchor=set()
    for c in zip(*A):
        s=[(i,v%p) for i,v in enumerate(c) if v%p]
        assert len(s)<=2
        if len(s)==1:anchor.add(s[0][0])
        elif len(s)==2:
            (i,a),(j,b)=s;g=(-a*pow(b,-1,p))%p
            adj[i].append((j,g));adj[j].append((i,pow(g,-1,p)))
    found=set();free=0
    for i in range(n):
        if i in found:continue
        val={i:1};stack=[i];ok=True;anch=False
        while stack:
            u=stack.pop();found.add(u);anch|=u in anchor
            for v,g in adj[u]:
                w=val[u]*g%p
                if v in val:ok &= val[v]==w
                else:val[v]=w;stack.append(v)
        free+=int(ok and not anch)
    return free

def cycle(a,b):
    n=len(a);A=[[0]*n for _ in range(n)]
    for i,(x,y) in enumerate(zip(a,b)):A[i][i]=x;A[(i+1)%n][i]=y
    return A

def cycle_defect(a,b,p):
    cuts=[]
    for x,y in zip(a,b):
        assert math.gcd(x,y)==1
        if x%p==0:cuts.append('R')
        elif y%p==0:cuts.append('L')
    if not cuts:
        return int((math.prod(a)+(-1)**(len(a)-1)*math.prod(b))%p==0)
    return sum(x=='L' and y=='R' for x,y in zip(cuts,cuts[1:]+cuts[:1]))

def augment_crt(A,P,dp):
    n=len(A);t=max([d-1 for d in dp.values()]+[0]);new=[[0]*t for _ in range(n)]
    for p in P:
        work=[row[:] for row in A];r=rankmod(work,p);need=max(0,dp[p]-1);selected=[]
        for i in range(n):
            if len(selected)==need:break
            col=[int(j==i) for j in range(n)]
            trial=[row+[col[j]] for j,row in enumerate(work)]
            if rankmod(trial,p)>r:
                selected.append(col);work=trial;r+=1
        assert len(selected)==need
        for k in range(t):
            z=selected[k] if k<need else [0]*n
            # accumulate CRT terms using product of distinct primes
            M=math.prod(P);q=M//p
            for i in range(n):new[i][k]=(new[i][k]+z[i]*q*pow(q,-1,p))%M
    return [row+new[i] for i,row in enumerate(A)],t

def cyclic_test(A):
    n=len(A);N=minor_gcd(A,n)
    if not N:return None
    P=primes(N);dp={p:defect_graph(A,p) for p in P}
    assert all(dp[p]==n-rankmod(A,p) for p in P)
    cy=all(d<=1 for d in dp.values())
    assert cy==(minor_gcd(A,n-1)==1)
    B,t=augment_crt(A,P,dp)
    assert minor_gcd(B,n-1)==1 and minor_gcd(B,n)>0
    assert all(n-rankmod(B,p)<=1 for p in P)
    return N,cy,t,dp

def explicit_residue(A,N):
    n=len(A)
    return any(math.gcd(N,*r)==1 and all(sum(x*y for x,y in zip(r,c))%N==0 for c in zip(*A)) for r in itertools.product(range(N),repeat=n))

def main():
    stats=Counter();by_n={}
    edge=[(a,b) for a,b in itertools.product(range(1,4),repeat=2) if math.gcd(a,b)==1]
    for n in range(2,6):
        st=Counter()
        for seq in itertools.product(edge,repeat=n):
            a,b=map(tuple,zip(*seq));A=cycle(a,b);N=det(A)
            assert N==math.prod(a)+(-1)**(n-1)*math.prod(b)
            st['matrices']+=1
            if not N:st['singular']+=1;continue
            dp={}
            for p in primes(N):
                d=cycle_defect(a,b,p)
                assert d==defect_graph(A,p)==n-rankmod(A,p)
                dp[p]=d;st['prime_checks']+=1
            cy=all(d<=1 for d in dp.values());assert cy==(minor_gcd(A,n-1)==1)
            st['cyclic']+=int(cy);st['noncyclic']+=int(not cy)
            if n<=3 and abs(N)<=12:
                assert explicit_residue(A,abs(N))==cy;st['residue_exhaustions']+=1
        by_n[n]=dict(st);stats.update(st)
    rng=random.Random(20261224);general=Counter();augmentation=Counter()
    for _ in range(600):
        n=rng.randrange(2,6);m=n+rng.randrange(0,3);A=[[0]*m for i in range(n)]
        for j in range(m):
            for i in rng.sample(range(n),rng.randrange(1,min(2,n)+1)):A[i][j]=rng.choice([-4,-3,-2,-1,1,2,3,4])
        out=cyclic_test(A);general['matrices']+=1
        if out is None:general['singular']+=1;continue
        N,cy,t,dp=out
        general['full_rank']+=1;general['prime_checks']+=len(dp);general['cyclic']+=cy;general['noncyclic']+=not cy;augmentation[t]+=1
        if n<=3 and N<=12:assert explicit_residue(A,N)==cy;general['residue_exhaustions']+=1
    # Explicit alternating cut counterexamples, all primitive column edges.
    counterexamples=[]
    for n in (4,6,8):
        a=[1 if i%2==0 else 2 for i in range(n)]
        b=[2 if i%2==0 else 1 for i in range(n)];b[n-2]=4
        A=cycle(a,b);N,cy,t,dp=cyclic_test(A)
        assert N==2**(n//2) and not cy and t==n//2-1
        counterexamples.append(dict(n=n,index=N,defect2=dp[2],minimum_new_relations=t))
    sharp=[]
    for d in range(2,11):
        n=d+2;D=[2*d-1]*(n-2)+[d+1,d+1]
        A=[[D[i]*int(i==j)+int(j==(i+1)%n) for j in range(n)] for i in range(n)]
        N=det(A);assert N==math.prod(D)+(-1)**(n-1) and N%d==0
        f=[Fraction(d-1,d)]*(n-1)+[Fraction(1,d)]
        x=[sum(a*b for a,b in zip(row,f)) for row in A];assert all(t.denominator==1 for t in x)
        x=list(map(int,x));r=[0]*n;r[-1]=1
        for j in range(n-2,-1,-1):r[j]=-D[j+1]*r[j+1]
        assert all(sum(a*b for a,b in zip(c,r))%N==0 for c in zip(*A))
        order=N//math.gcd(N,sum(a*b for a,b in zip(x,r)))
        assert order==d and sum(a*b for a,b in zip(x,r))%(N//d)==0
        sharp.append(dict(d=d,det=N,order=order,quotient=N//d))
    print(json.dumps(dict(cycle_exhaustive=dict(stats),cycle_by_size=by_n,general=dict(general),augmentation_minimum=dict(augmentation),counterexamples=counterexamples,sharp_family=sharp),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "cycle_exhaustive": {
    "matrices": 19600,
    "singular": 182,
    "cyclic": 17858,
    "noncyclic": 1560,
    "residue_exhaustions": 243,
    "prime_checks": 38538
  },
  "cycle_by_size": {
    "2": {
      "matrices": 49,
      "singular": 7,
      "cyclic": 42,
      "noncyclic": 0,
      "residue_exhaustions": 42,
      "prime_checks": 26
    },
    "3": {
      "matrices": 343,
      "prime_checks": 497,
      "cyclic": 343,
      "noncyclic": 0,
      "residue_exhaustions": 201
    },
    "4": {
      "matrices": 2401,
      "singular": 175,
      "cyclic": 2186,
      "noncyclic": 40,
      "prime_checks": 3192
    },
    "5": {
      "matrices": 16807,
      "prime_checks": 34823,
      "cyclic": 15287,
      "noncyclic": 1520
    }
  },
  "general": {
    "matrices": 600,
    "full_rank": 394,
    "prime_checks": 420,
    "cyclic": 277,
    "noncyclic": 117,
    "residue_exhaustions": 230,
    "singular": 206
  },
  "augmentation_minimum": {
    "0": 277,
    "1": 104,
    "2": 10,
    "3": 3
  },
  "counterexamples": [
    {
      "n": 4,
      "index": 4,
      "defect2": 2,
      "minimum_new_relations": 1
    },
    {
      "n": 6,
      "index": 8,
      "defect2": 3,
      "minimum_new_relations": 2
    },
    {
      "n": 8,
      "index": 16,
      "defect2": 4,
      "minimum_new_relations": 3
    }
  ],
  "sharp_family": [
    {
      "d": 2,
      "det": 80,
      "order": 2,
      "quotient": 40
    },
    {
      "d": 3,
      "det": 2001,
      "order": 3,
      "quotient": 667
    },
    {
      "d": 4,
      "det": 60024,
      "order": 4,
      "quotient": 15006
    },
    {
      "d": 5,
      "det": 2125765,
      "order": 5,
      "quotient": 425153
    },
    {
      "d": 6,
      "det": 86806488,
      "order": 6,
      "quotient": 14467748
    },
    {
      "d": 7,
      "det": 4015905089,
      "order": 7,
      "quotient": 573700727
    },
    {
      "d": 8,
      "det": 207594140624,
      "order": 8,
      "quotient": 25949267578
    },
    {
      "d": 9,
      "det": 11858787649701,
      "order": 9,
      "quotient": 1317643072189
    },
    {
      "d": 10,
      "det": 741859017193920,
      "order": 10,
      "quotient": 74185901719392
    }
  ]
}
~~~


---

## Source: [cubic-sharp-gap-modulus-bound.md](cubic-sharp-gap-modulus-bound.md)

Source blob: `461ca6b952ddce8cc99dc7d9bc9658f0bd353326`.

# Cubic necessary modulus growth for sharp-support cyclic floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** New reduction from sharp configuration-LP gaps to distinct subset-sum layers, using a cited established additive-combinatorics theorem. No optimality or external priority claim.

## Main theorem

Let X be a balanced multiset modulo m on s distinct nonzero support residues, attaining the sharp support gap
\[
\lfloor L(X)\rfloor-I(X)=s-3.
\]
Then as s grows, necessarily
\[
m\ge(1/54-o(1))s^3.
\]
If X is itself primitive, the stronger bound holds:
\[
m\ge(4/27-o(1))s^3.
\]

Here I is the integer zero-sum partition optimum and L the real primitive-zero-sum configuration LP optimum. The modulus varies with support size; these lower bounds apply to sharp gaps on their minimum possible support, not arbitrary gaps with larger support. They improve the preceding elementary quadratic lower bounds, but are still far smaller than the current explicit sufficient moduli.

The proof uses one established external theorem: Gao, Huang, Hui, Li, Liu and Peng, *Sums of sets of abelian group elements*, Journal of Number Theory 208 (2020), 208–229, Theorem 1.1, [DOI 10.1016/j.jnt.2019.07.026](https://doi.org/10.1016/j.jnt.2019.07.026). It states that a zero-sum-free set of cardinality k in a finite abelian group has at least k²/6 distinct nonempty subset sums. The new contribution here is the sharp-gap reduction and layer/counting argument that yields cubic modulus growth. We do not claim the cited subset-sum theorem as a new result.

## 1. A multiplicity-layer consequence of the cited theorem

Let Y be a zero-sum-free sequence of group elements, and let c_r be its multiplicity at residue r. Write Σ(Y) for all subsequence sums including the empty sum.

We first show an elementary superadditivity fact. If Y is the indexed concatenation of disjoint subsequences U,V, then Σ(U) and σ(U)+Σ(V) are both subsets of Σ(Y), where σ(U) is the sum of all entries in U. Their intersection is precisely σ(U): if a=σ(U)+b with a∈Σ(U), b∈Σ(V), the complement of the indexed subset representing a in U together with the subset of V representing b has sum zero. Zero-sum-freeness forces both selections empty, hence a=σ(U) and b=0. Therefore
\[
|\Sigma(Y)|\ge |\Sigma(U)|+|\Sigma(V)|-1.
\]
Iterate this on the factorization of Y into multiplicity layers, one distinct-element set A_k={r:c_r≥k} for each k≥1 (these sets are interpreted as disjoint copies of indexed entries). Each A_k is zero-sum-free. The cited theorem gives |Σ(A_k)|≥1+|A_k|²/6.

Consequently, in a group of order m,
\[
m\ge|\Sigma(Y)|\ge1+\frac16\sum_k|A_k|^2
=1+\frac16\sum_{r,u}\min(c_r,c_u).
\tag{1}
\]
The last identity counts ordered pairs of residues in each common multiplicity layer.

A useful quantitative consequence follows. Suppose l designated coordinates have counts satisfying c_i≥C/α_i−E for positive α_i and constants C>0,E≥0. Put A=∑_i α_i. Sort the α_i nondecreasingly. Then
\[
\begin{aligned}
\sum_{i,j}\min(c_i,c_j)
&\ge C\sum_{j=1}^{l}\frac{2j-1}{\alpha_j}-E l^2\\
&\ge\frac{C}{A}\left(\sum_{j=1}^{l}\sqrt{2j-1}\right)^2-E l^2\\
&\ge\frac{8C}{9A}l^3-E l^2.
\tag{2}
\end{aligned}
\]
The first inequality uses min(1/α_i,1/α_j)=1/max(α_i,α_j), counted over ordered pairs. The second is Cauchy's inequality. For the third, concavity of √(2x) gives each midpoint value √(2j−1) at least the integral average on [j−1,j]; integrating gives ∑√(2j−1)≥(2√2/3)l^{3/2}.

## 2. Primitive sharp targets: many large distinct multiplicities

Suppose X is primitive and has gap s−3. By our complementary fractional-pigeonhole theorem an optimal rational LP vertex uses exactly s positive fractional atom coefficients f_i∈(0,1), with sum L(X)≥s−2. No integer part can be positive: a positively used fitting atom would equal the primitive target X, contradicting tight dual price one since L(X)>1.

Set α_i=1−f_i, so ∑α_i≤2. The complement P=∑α_i A_i is integer balanced. Let D be their least common rational denominator. For any t∈{1,...,D−2}, at least one coordinate must satisfy {tα_i}>1−α_i; otherwise ∑{tα_i}A_i=tP−∑floor(tα_i)A_i is a proper nonempty balanced submultiset of X. The endpoints zero and D−1 correspond to zero and X; minimality of D excludes any other coincidence. As proved in the primitive lower-bound paper by counting bad times over all residues modulo D, this implies D≥s−2.

Choose h=floor(√s/2), T=h−1 (for large s these satisfy 1≤T≤D−2). The T bad times 1,...,T must all be covered by deficits α_i>1/h, because a smaller deficit cannot have a strict carry in this range. For each deficit the number of strict bad times is at most floor(hα_i), by telescoping the increments of floor(tα_i). Hence the large deficits have total mass at least T/h=1−1/h and number at most 2h. The remaining index set J has cardinal l≥s−2h=s−O(√s), total deficit mass A≤1+1/h=1+O(s^{−1/2}), and each α_i≤1/h≤1/2.

For each used atom A_i there is a witness coordinate r_i with (A_i)_{r_i}>X_{r_i}: otherwise it fits under the primitive X, would equal X, and violate tight duality. The nonnegative cover implies
\[
X_{r_i}\ge f_i(A_i)_{r_i},\qquad
1\le(A_i)_{r_i}-X_{r_i}\le\alpha_i(A_i)_{r_i}.
\]
Thus X_{r_i}≥1/α_i−1. For i∈J these witnesses are distinct: if two exceed the same target count, their fractional coefficients f_i,f_j≥1/2 make the nonnegative cover exceed that count.

Delete any one indexed entry from the primitive X to obtain a zero-sum-free sequence Y. On each of these l coordinates its multiplicity is at least 1/α_i−2. Equations (1) and (2), with C=1,E=2, yield
\[
m\ge1+\frac16\left(\frac{8l^3}{9A}-2l^2\right)
\ge(4/27-o(1))s^3.
\]
This proves the primitive claim.

## 3. Reduction of arbitrary sharp-gap targets

Now X need not be primitive. Extract zeros and all possible opposite pairs, including integer copies of a self-inverse pair in even modulus. These extractions preserve both optima additively. The reduced support must still have s distinct residues, since the universal support upper bound max(0,s'−3) would otherwise contradict the preserved sharp gap s−3.

Choose an optimal rational LP vertex on the reduced target. The stronger bound by number k of fractional positive coefficients forces k=s, because vertices have at most s positive columns. Round down the coefficients and write
\[
R=\sum_i f_i A_i,\quad f=\sum_i f_i,
\quad\alpha_i=1-f_i.
\]
The residual R is integer balanced and has support s (the s used vertex columns are independent and every fractional coefficient positive). Its LP value is f: a better solution on R would improve the original after adding the rounded-down groups. The sharp gap is inherited by R, because rounding gives floor(f)−I(R)≥s−3, and the general support bound gives the reverse inequality.

The complement ∑α_i A_i is nonempty balanced integer, so the optimal dual tight on A_i gives s−f≥1. Consequently I(R)≤2. If I(R)=1, apply the stronger primitive theorem just proved. We need only handle I(R)=2, which forces f=s−1 and ∑α_i=1.

## 4. Distinct large witness coordinates in the two-group residual

No distinct pair of fractional atoms A_i,A_j can fit together under R. If their sum did, the balanced remainder would be nonempty (its dual price is f−2=s−3>0), giving at least three groups in R, contradiction. Therefore every pair has at least one witness coordinate r with (A_i)_r+(A_j)_r>R_r.

Take the set U of indices with α_i≤1/4. Its size is at least s−3 because the deficits sum to one. At a coordinate r, normalize u_i=(A_i)_r/R_r for i∈U (R_r>0 on its support). Since f_i≥3/4 and the cover is nonnegative, ∑_{i∈U}u_i≤4/3.

Form the graph on U of pairs witnessed at this coordinate, i.e. u_i+u_j>1. It cannot have two disjoint edges (total would exceed two), nor a triangle (the three values would sum to more than 3/2). Thus if nonempty it is a star, as proved in the preceding star-count paper.

Assign each pair of indices in U to one witness coordinate. Each coordinate's assigned edges form a subgraph of a star; select its center (arbitrarily for a single edge). Define C to be the indices that serve as the center of at least one assigned star of degree at least two. If q=|U∖C|, any pair among these q indices must be assigned to a coordinate of degree exactly one: its center is one of its endpoints, neither in C. Different such pairs require different coordinates, of which there are s. Hence
\[
\binom q2\le s,
\qquad q\le\frac{1+\sqrt{1+8s}}2.
\]
There are therefore l=|C|≥s−3−q=s−O(√s) distinct center indices. For each i∈C choose one coordinate r_i at which it centers an assigned star of degree at least two. These coordinates are distinct because a star of degree at least two has a unique center.

We claim R_{r_i}≥1/α_i−1 for each chosen center. If (A_i)_{r_i}>R_{r_i}, the direct witness argument of Section 2 gives the claim. Otherwise put u=R_{r_i}−(A_i)_{r_i}≥0. Every one of its q_i≥2 assigned leaves j has integer count (A_j)_{r_i}≥u+1, and f_j≥3/4. Nonnegative coverage gives
\[
R_{r_i}\ge(1-\alpha_i)(R_{r_i}-u)+\tfrac34 q_i(u+1).
\]
Rearranging yields
\[
\alpha_i R_{r_i}\ge(\tfrac34q_i-1+\alpha_i)u+\tfrac34q_i\ge1.
\]
Thus the claimed lower bound holds in either case. The chosen deficits have sum at most one.

## 5. Two zero-sum-free sequences and the cubic bound

Partition R into its two primitive atoms B_1,B_2. For each of the l distinct witness coordinates, assign it to an atom containing at least half its multiplicity in R (choose either in a tie). Let J_p be the assigned set of indices for atom p, l_p=|J_p| and A_p=∑_{i∈J_p}α_i. Then l_1+l_2=l and A_1+A_2≤1.

Remove one indexed entry from each primitive atom to obtain zero-sum-free sequences Y_1,Y_2. At a witness coordinate assigned to p, its count in Y_p is at least
\[
\tfrac12(1/\alpha_i-1)-1=1/(2\alpha_i)-3/2.
\]
Apply (2) with C=1/2,E=3/2 on each assigned index set. For a zero-size group interpret l_p³/A_p as zero. Then the sum of multiplicity-layer squares across both sequences is at least
\[
\frac49\left(\frac{l_1^3}{A_1}+\frac{l_2^3}{A_2}\right)-\frac32(l_1^2+l_2^2).
\]
Cauchy's inequality and convexity of x^{3/2} give
\[
\frac{l_1^3}{A_1}+\frac{l_2^3}{A_2}
\ge\frac{(l_1^{3/2}+l_2^{3/2})^2}{A_1+A_2}
\ge l^3/2.
\]
Since l_1²+l_2²≤l², the total layer sum is at least 2l³/9−3l²/2. Apply (1) separately to Y_1 and Y_2, noting that each subset-sum set has at most m elements. This gives
\[
2m\ge2+\frac16(2l^3/9-3l^2/2).
\]
Therefore
\[
m\ge1+l^3/54-l^2/8.
\]
Since l=s−O(√s), the claimed m≥(1/54−o(1))s³ follows. Together with the primitive case, this proves the theorem for all sharp-gap targets.

## Scope and reproducibility

The proof narrows the necessary-modulus growth gap via an established subset-sum theorem, but it does not show that cubic growth is sufficient or optimal. The explicit sharp-support moduli currently grow faster.

The following exact arithmetic replay checks finite instances of the layer identity and the weighted reciprocal/Cauchy inequality (2), independently of any optimization solver. The cited subset-sum theorem is a mathematical input, not a numerical assumption; the all-parameter reduction above is the proof of the new modulus bounds.

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from math import isqrt
cases=0
# layer square identity and reciprocal min lower bound
for l in range(1,7):
    for counts in cwr(range(1,9),l):
        layers=sum(sum(c>=k for c in counts)**2 for k in range(1,max(counts)+1))
        assert layers==sum(min(a,b) for a in counts for b in counts)
        alpha=sorted(F(1,c+2) for c in counts)
        A=sum(alpha)
        weighted=sum(F(2*j+1)/a for j,a in enumerate(alpha))
        assert weighted==sum(1/max(a,b) for a in alpha for b in alpha)
        assert weighted*A>=F(8*l**3,9)
        assert layers>=weighted-2*l*l
        cases+=1
# star-center deficit bound and convex split inequality, checked with exact
# rational sum estimates (the analytic convexity proof handles all sizes)
for l in range(1,101):
    for j in range(l+1):
        k=l-j
        for a in range(1,20):
            A=F(a,20);B=1-A
            assert F(j**3,A)+F(k**3,B)>=F(l**3,2)
print(cases,"exact layer/reciprocal checks; split estimates passed")
```

---

## Source: [conditional-liu-layer-truncation-cubic-bounds.md](conditional-liu-layer-truncation-cubic-bounds.md)

Source blob: `c5ef9fa77564d4c73e24926be886d8e4e3a8cd30`.

# Conditional cubic modulus refinements from Liu's reported subset-sum theorem

**Group 13 collective research credit · Working note · December 24, 2026.** Conditional application of a recent preprint; not an independent proof or validation of its external theorem.

## External theorem and scope

Chao Liu, *The minimum number of subset sums of a zero-sum-free set*, [arXiv:2610.38373v2](https://arxiv.org/abs/2610.38373v2), revised 28 November 2026, [primary PDF](https://arxiv.org/pdf/2610.38373v2).

Theorem 1 reports that the minimum number of distinct **nonempty** subset sums of a zero-sum-free k-element set, over finite abelian groups, is floor(k²/2)+1 for all k≥185. This applies to sets of distinct elements, not arbitrary multisets. In our application each multiplicity layer is a distinct-element zero-sum-free set, so the stated scope applies exactly.

The paper separates its asymptotic proof and a computer-assisted refinement of the explicit threshold in Appendix A. That appendix summarizes deletion-loss, cyclic quotient, restoration and finite root checks at k=185 through the extension ranges. We have read its theorem statements and computational-proof outline, but have not independently reconstructed or replayed those external checks, nor audited the entire proof. We therefore treat the result as **reported in an unreviewed preprint**, conditional on its validity. Its Theorem 2 extremizer classification and prime-power result Theorem 3 are not needed here.

The same preprint's Theorem 1.1 reports a quantitative bound valid for every k:
\[
N(S)\ge k^2/2-13k\log(k+1)-116k
\]
for a zero-sum-free k-element set S, where N counts nonempty sums. This supplies a separate as-reported analytic route to the same leading asymptotic coefficients without relying on the computer-assisted numerical threshold.

The established unconditional bounds in our earlier paper remain based on Gao, Huang, Hui, Li, Liu and Peng, *Sums of sets of abelian group elements*, J. Number Theory 208 (2020), 208–229, [DOI 10.1016/j.jnt.2019.07.026](https://doi.org/10.1016/j.jnt.2019.07.026): primitive sharp witnesses m≥(4/27−o(1))s³, and arbitrary sharp-support witnesses m≥(1/54−o(1))s³. This note does not change those unconditional claims.

## Exact layer truncation lemma

Let Y be a zero-sum-free sequence, whose multiplicity layers A_j contain the distinct residues with count at least j. Writing Σ(Y) for all subsequence sums including the empty one, the elementary layer superadditivity argument from our earlier paper gives
\[
|\Sigma(Y)|\ge1+\sum_j N(A_j).
\]
Indeed for two disjoint indexed subsequences U,V the sets Σ(U) and σ(U)+Σ(V) intersect only at σ(U): any other equality would make a nonempty zero-sum selection from the complementary subset of U and a subset of V. Iterating gives the layer bound.

Suppose selected coordinates have multiplicities c_1,...,c_l. Fix a threshold K≥1. **Discard at most K−1 selected coordinates with the largest multiplicities**, retaining a set J. If fewer than K coordinates existed initially, J is empty. Otherwise every layer containing a retained coordinate originally contained all K−1 discarded coordinates as well, since every discarded multiplicity is at least any retained multiplicity. Thus that original layer has cardinality at least K. This controls the small layers without any bound on the maximum multiplicity or number of layers.

Conditional on Liu's Theorem 1, choose K=185. For each layer intersecting J, N(A_j)≥|A_j|²/2≥|A_j∩J|²/2. Therefore
\[
m\ge |\Sigma(Y)|\ge1+\frac12\sum_j|A_j\cap J|^2
=1+\frac12\sum_{i,u\in J}\min(c_i,c_u).
\tag{1}
\]

The same step with a general lower coefficient β_K valid on all sets of size at least K yields factor β_K instead of 1/2. Specifically Theorem 1.1 as reported gives
\[
\beta_K=\tfrac12-13\log(K+1)/K-116/K,
\]
because log(k+1)/k decreases for k>0. Choose K→∞ with K=o(s), for example K=floor(√s), to make β_K→1/2 while discarding only o(s) coordinates. For small K with negative β_K use the established Gao bound instead. This analytic-preprint alternative yields the same leading constants below if accepted, independently of the explicit185 threshold.

## Conditional primitive sharp-support bound

From the established reduction in the cubic lower-bound paper, for a primitive target attaining floor gap s−3 on s support residues there is a zero-sum-free sequence Y (delete one indexed entry) with l=s−O(√s) selected distinct coordinates, satisfying
\[
c_i\ge1/\alpha_i-2,\qquad
A=\sum_i\alpha_i\le1+O(s^{-1/2}).
\]
These statements follow from the complementary deficit cover and distinct large-witness coordinates.

After dropping the 184 highest selected multiplicities, let l'=max(0,l−184). The retained total deficit is at most A. For any nonempty retained set, sorting the deficits and applying Cauchy's inequality gives
\[
\sum_{i,u\in J}\min(c_i,c_u)
\ge\sum_{j=1}^{l'}\frac{2j-1}{\alpha_j}-2(l')^2
\ge\frac{8(l')^3}{9A}-2(l')^2.
\]
The final inequality uses ∑_{j=1}^{l'}√(2j−1)≥∫_0^{l'}√(2x)dx by concavity and the midpoint estimate.

Substituting into (1) gives the explicit conditional bound
\[
m\ge1+\frac{4(l')^3}{9A}-(l')^2.
\]
In particular, **conditional on the reported preprint bound,
m≥(4/9−o(1))s³ for primitive sharp-support witnesses.**

## Conditional arbitrary sharp-support bound

In the general sharp-gap reduction, either the fractional residual is primitive or it has exactly two integer atom groups. In the two-group case the preceding cubic paper proves that there are l=s−O(√s) distinct witness coordinates with target counts at least 1/α_i−1 and total deficit mass at most one.

Assign each such coordinate to an atom containing at least half its count, and delete one indexed entry from each primitive atom to obtain two zero-sum-free sequences Y_1,Y_2. The selected multiplicities in each sequence satisfy c_i≥1/(2α_i)−3/2. Drop the 184 highest selected multiplicities **separately in each sequence**. Denote retained counts by l'_1,l'_2 with l'=l'_1+l'_2≥l−368, and retained deficit masses by A'_1,A'_2 with sum≤1.

As in the earlier proof, the ordered-pair layer sums in the two retained sets total at least
\[
\frac49\left(\frac{(l'_1)^3}{A'_1}+\frac{(l'_2)^3}{A'_2}\right)
-\frac32\big((l'_1)^2+(l'_2)^2\big)
\ge\frac29(l')^3-\frac32(l')^2.
\]
An empty retained set contributes zero. Cauchy and convexity give the last cubic bound with factor 1/2 from splitting across two sequences.

Each sequence has at most m distinct sums. Using (1) separately and adding yields
\[
m\ge1+\frac{(l')^3}{18}-\frac38(l')^2.
\]
Therefore, **conditional on the reported preprint bound, m≥(1/18−o(1))s³ for any sharp-support gap witness**, without assuming primitive original targets.

Both coefficients are three times the established unconditional coefficients. The sharp support hierarchy and all fixed-modulus conclusions remain unchanged.

## Exact supplementary replay of the truncation step

The following check tests the combinatorial layer truncation identity, including multiplicities as large as 10^12, without enumerating every layer. It uses layer-height breakpoints and exact ordered-pair products. The synthetic data need not be zero-sum-free: the truncation inequality is combinatorial and applies to any multiplicity list. The external subset-sum theorem is not tested or purportedly proved by this script.

```python
from itertools import combinations_with_replacement as cwr
from fractions import Fraction as F
def test(counts,selected,K):
    # drop K-1 largest selected multiplicities, or all if fewer exist
    order=sorted(selected,key=lambda i:(counts[i],i),reverse=True)
    keep=order[min(K-1,len(order)):]
    heights=sorted({0,*counts})
    weighted=0
    for a,b in zip(heights,heights[1:]):
        if b==0:continue
        full=sum(c>=b for c in counts)
        retain=sum(counts[i]>=b for i in keep)
        if retain:
            assert full>=K
            weighted+=(b-a)*retain*retain
    assert weighted==sum(min(counts[i],counts[j]) for i in keep for j in keep)
    return weighted
cases=0
for n in range(1,8):
    for c in cwr(range(1,7),n):
        for K in range(1,n+2):
            test(c,list(range(n)),K)
            test(c,list(range(0,n,2)),K)
            cases+=2
# Actual threshold 185 and unbounded-in-principle discarded layer heights
c=list(range(1,250))+[10**12,10**11,10**10]
test(c,list(range(len(c))),185)
test(c,list(range(0,len(c),2)),185)
# Coefficients: exact layer conversion triples the established bounds.
assert F(1,2)/F(1,6)==3
assert F(1,2)*F(8,9)==F(4,9)
assert F(1,2)*F(2,9)/2==F(1,18)
print(cases+2,"exact layer truncation checks passed")
```

---

## Source: [eleven-run-short-collapse-obstruction.md](eleven-run-short-collapse-obstruction.md)

Source blob: `af0e273f62acdbea68c2719827ceeb59b89fec5e`.

# A limitation of short-run collapse in continuous two-color overlap

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

Let A and B be complementary measurable subsets of [0,128], each of measure 64. Define M(A,B)=sup_t |A∩(B+t)|. Our [full ten-run theorem](ten-run-overlap-full-continuous.md) gives M≥25 when the partition has at most ten interval runs. It is tempting to remove a shortest run from an eleven-run partition, balance the colors at another existing interface, and inherit the ten-run theorem. We give the exact perturbation bound and an obstruction to a stronger monotonicity argument. This does not resolve arbitrary eleven runs or Erdős #36.

## Perturbation lemma

For measurable sets A,B,A',B' with |A|=|A'|, |B|=|B'|, suppose |A'\A|=|A\A'|=α and |B'\B|=|B\B'|=β. At any fixed translation t,

    A'∩(B'+t) ⊆ (A∩(B+t)) ∪ (A'\A) ∪ ((B'\B)+t).

Taking measures gives F'(t)≤F(t)+α+β. Interchanging the primed and unprimed sets gives the reverse estimate. Taking suprema therefore proves

    |M(A',B')−M(A,B)|≤α+β.

A balanced collapse of a run of length ε recolors that run and then recolors an ε-length segment of the other color at an existing interface to restore balance. If the two changed segments are disjoint, each color loses ε and gains ε. Consequently |M(collapsed)−M(original)|≤2ε. If they overlap, the one-sided changed mass is no greater than ε, so the same bound holds. The known M(collapsed)≥25 gives M(original)≥25−2ε, not 25. An improved collapse certificate would need additional margin of at least 2ε, or another argument controlling the loss.

## Exact counterexample to monotonic collapse

Consider alternating A,B run lengths, starting and ending in A,

    (2,10,7,34,6,7,2,12,11,1,36).

Each color totals 64. The unique shortest run is the penultimate B-run, length 1. Recolor that entire run to A and merge both adjacent A runs. The resulting nine-run, unbalanced profile is

    (2,10,7,34,6,7,2,12,48).

There are eight existing interfaces. Restore balance by transferring length 1 from the A-run adjoining any one of these interfaces to its B-run; all eight possibilities leave positive lengths and nine alternating runs. No other choices exist under this narrowly specified one-interface collapse operation.

For fixed run endpoints E, the overlap function is continuous piecewise linear, with breakpoints only at differences E_i−E_j. Hence its maximum is attained at an endpoint difference (or throughout a segment whose endpoints are such differences). Evaluating the exact integer formula for interval intersections at every such difference gives the following maxima; an independent signed-impulse slope sweep corroborates all nine results.

| Profile or compensated interface | Maximum overlap | One maximizing shift |
|---|---:|---:|
| Original, eleven runs | 46 | 48 |
| 1 | 47 | 48 |
| 2 | 47 | 48 |
| 3 | 48 | 48 |
| 4 | 47 | 48 |
| 5 | 47 | 48 |
| 6 | 48 | 48 |
| 7 | 47 | 51 |
| 8 | 47 | 47 |

In every permitted balanced collapse the maximum strictly increases, even though its original value is well above 25. Thus the proposed universal inequality M(original)≥min M(collapses) is false. The loss bound 2ε is attained by interfaces 3 and 6 for this example. This rules out only the stated one-run, one-interface exact monotonicity argument; other reductions remain possible.

## Reproduction

The following dependency-free Python checker independently evaluates all endpoint differences and sweeps slope jumps. It verifies the complete eight-choice enumeration, exact maxima and maximizing shifts. The output data SHA-256 is `8eaf30760108014e60604e3d9581894fd654b32c29b869fdcf248b9480b1adb5`; source SHA-256 is `1ae83a3cc39d989ea1ba88fe896b09ca8deb7a8e0eeb835572fd9d6cb3884b6d`.

```python
#!/usr/bin/env python3
"""Two independent exact evaluators for a fixed balanced collapse counterexample."""
from itertools import accumulate
from collections import defaultdict
from pathlib import Path
import json
lengths=[2,10,7,34,6,7,2,12,11,1,36]
base=lengths[:8]+[48]
def direct(g):
 e=[0]+list(accumulate(g));a=list(zip(e[0:-1:2],e[1::2]));b=list(zip(e[1:-1:2],e[2::2]))
 v=max((sum(max(0,min(y,v+t)-max(x,u+t)) for x,y in a for u,v in b),t) for t in {x-y for x in e for y in e})
 return v
def sweep(g):
 e=[0]+list(accumulate(g));a=list(zip(e[0:-1:2],e[1::2]));b=list(zip(e[1:-1:2],e[2::2]));events=defaultdict(int)
 for x,y in a:
  for u,v in b:
   for i,p in [(x,1),(y,-1)]:
    for j,q in [(u,1),(v,-1)]:events[i-j]-=p*q
 prev=min(events);f=slope=0;best=(0,prev)
 for t,d in sorted(events.items()):
  f+=slope*(t-prev);assert f>=0
  best=max(best,(f,t));slope+=d;prev=t
 assert f==slope==0
 return best
def check(g):
 assert sum(g[::2])==sum(g[1::2])==64
 d=direct(g);s=sweep(g);assert d==s,(g,d,s)
 return {'lengths':g,'maximum':d[0],'witness_shift':d[1]}
out={'original':check(lengths),'collapses':[]}
for i in range(8):
 q=base.copy();a=i if i%2==0 else i+1;b=i+1 if i%2==0 else i
 q[a]-=1;q[b]+=1
 assert min(q)>0
 out['collapses'].append({'interface':i+1,**check(q)})
assert out['original']['maximum']==46 and min(r['maximum'] for r in out['collapses'])==47
print(json.dumps(out,indent=2))

```

---

## Source: [eleven-run-anisotropic-certificate-pruning.md](eleven-run-anisotropic-certificate-pruning.md)

Source blob: `a8d3f503305f3f354c4495756efe827340080e00`.

# Anisotropic binary subdivision for exact continuous overlap certificates

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Result (scoped certificate experiment).** On four previously verified tranches of the eleven-run minimum-three lattice (9,520 distinct reflection-canonical roots, 19,040 full centers), replacing uniform nine-axis subdivision with exact binary subdivision preserves complete certification of these roots in two independently implemented evaluators. Explored nodes fall by over 94% in both implementations; observed elapsed time falls by approximately one third. This is not a complete minimum-three or arbitrary eleven-run theorem, and is not an unrestricted Erdős #36 result.

## Covering grid and local certificate

For eleven alternating positive runs in [0,128], label the endpoint color A (six runs) and B the other (five runs); each has measure 64. For minimum run length 3, subtract 3 from every run. A and B shifted internal prefixes have lengths 46 and 49, respectively, with five plus four coordinates. Use reflection-invariant grids

    A = (0,3,7,11,15,19,23,27,31,35,39,43,46),
    B = (0,4,8,12,16,20,24,25,29,33,37,41,45,49).

The largest grid gap is 4, so monotone nearest-grid rounding gives a radius-two cover. There are 6,188 A and 2,380 B ordered weak-prefix banks, 28 reflection-fixed of each. Reflection reverses both banks, giving 14,727,440 full centers and 7,364,112 canonical centers. The full campaign continues separately; only lexicographic A rows 90,301,502,712 are examined here. Each contains all 2,380 B banks as canonical pairs, giving 9,520 roots. None of these roots is inherited or fixed.

Work in quarter-length units, endpoint bank length 256 and target overlap 100. For coordinate center X and componentwise radii R>=0, restrict to a closed rectangular box and the two ordered-prefix polytopes. After subtracting 12(i+1) from internal prefix i, each bank is nondecreasing, with endpoints 0 and 256−12n (n the number of runs of the bank). Clip coordinate bounds and propagate lower bounds greedily. A vertex of this polytope must have every maximal equal-coordinate block anchored at one actual clipped bound; otherwise that block admits both positive and negative small perturbations, contradicting extremality.

For even run index i, odd run index j and candidate shift t=E_p−E_r, the pair intersection is

    max(0,min(E_(i+1)−E_i,E_(j+1)−E_j,E_(i+1)−E_j−t,E_(j+1)−E_i+t)).

All 30 terms sum to overlap; terms are nonnegative. A lower bound for an affine form a·x+c on an anisotropic box is a·X+c−Σ|a_k|R_k. The primary evaluator uses this bound together with the known minimum run length 12; the independent implementation instead obtains exact affine minima from feasible vertices of each bank. Both also use the same sound coupled principle: for a candidate shift, retain selected pair terms, drop their nonnegative clipping, and sum the selected minima of affine forms. This concave function is a pointwise lower bound on overlap, so checking every vertex pair certifies the entire feasible product.

## Exact binary subdivision

The old scheme bisects all nine coordinates at once, generating 512 closed children from each failed certificate. The new scheme chooses a maximal radius coordinate k (ties by index), and replaces its interval [X_k−R_k,X_k+R_k] by two closed half intervals. It then rechecks the full certificate in both children. Their union is exactly the parent box; intersecting with the feasible ordered-prefix domain preserves this identity. Infeasible children can be discarded only by the exact feasibility test.

Starting at radius 8, the algorithm permits radii 8,4,2,1 independently. It must reach an all-unit box after at most 27 bisections along any path. If its certificate still fails, it is explicitly unresolved. Soundness follows by finite induction: an accepted parent is certified; an infeasible parent has no feasible points; and an internal parent is covered exactly by its two children. The number of visited nodes equals the number of non-inherited roots plus twice the number of splits. Node classification and root classification are checked by exact assertions. No heuristic certification is admitted. A previous successful shift is tried first as an ordering hint, but all its lower bounds are recomputed on each box.

## Exact fixture results

Both adaptive implementations were compared with their corresponding uniform subroutines on the same four rows. The independent implementation generates bank supports by anchored blocks and affine coefficients by endpoint unit-vector evaluation rather than using the primary implementation's ambient-box bound. All four tranches have matching root census and root-split counts within each pair of methods; no root or quarter/fine leaf remained unresolved.

| A row | Canonical roots | Primary uniform nodes | Primary binary nodes | Independent uniform nodes | Independent binary nodes |
|---|---:|---:|---:|---:|---:|
| 90 | 2,380 | 2,380 | 2,380 | 2,380 | 2,380 |
| 301 | 2,380 | 82,252 | 4,756 | 72,012 | 4,506 |
| 502 | 2,380 | 163,660 | 8,940 | 147,276 | 8,038 |
| 712 | 2,380 | 251,724 | 11,868 | 247,628 | 11,284 |
| **Total** | **9,520** | **500,016** | **27,944** | **469,296** | **26,208** |

Primary explored-node reduction 94.41%; independent explored-node reduction 94.42%. The observed elapsed totals were 4.704 versus 3.010 seconds for the primary pair, and 1.539 versus 1.041 seconds for the independent pair, on this one execution environment with contemporaneous work. These are fixture-specific wall-clock observations, not independent hardware benchmarks, and fewer nodes do not imply universal runtime reduction (the primary method was slower on the no-split row 90). More challenging residual-tail rows and the entire domain have not been tested with this adaptive method. The active uniform min3 proof jobs were not changed.

## Reproduction

The following exact standalone sources are the adaptive verifiers. Compile with g++ -O3 -std=c++17 and respective output names `adaptive` and `adaptive_independent`. Run each for row ranges (90,91), (301,302), (502,503), (712,713). The exact node counts are deterministic. Comparison data and scripts are hash-linked below. The two uniform baselines, also included, use the same corresponding affine and coupled certifiers but split nine axes simultaneously.

- primary.cpp: `4172b62cb717b3f4f01875b1e44484ae61e272ce58a13ff7bb9ba7275a8edef9`
- independent.cpp: `464189960c1a5ed498e9569bc35506a4c698d069d6d52086c10efebb3ee03793`
- adaptive.cpp: `e739316053b568476a76685026d46c6c993a5f68198154a20c81356252f25dcd`
- adaptive_independent.cpp: `734b4be7ef8a3328fe3353db0cbfcf2e4f65aeec6b5acdf38909d6d0cb46a95f`
- adaptive_trial.py: `75c028128fee98bad2fcebbddb5ce143162d4d1b82ff6f7c2e0c887a16f425e1`
- adaptive_independent_trial.py: `fcc976798e14bda99d135189accd1cde83a4faf0f4e2824864819dd231140d0e`
- adaptive_trial.json: `1f8d51ebd2501fe3f2c1afbb8695584ab4fb11b63c017aab4f767e5e8a0b1b3f`
- adaptive_independent_trial.json: `8b0609f8698af0e8fa8a11ccb56cc3259197144d43344c204ea29440eda41c66`

### primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(3+v-prev);prev=v;}g.push_back(3+grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]+3*(j+1)));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(5,{0,3,7,11,15,19,23,27,31,35,39,43,46},0,g,banks[0]);gen(4,{0,4,8,12,16,20,24,25,29,33,37,41,45,49},0,g,banks[1]);assert(banks[0].size()==6188&&banks[1].size()==2380);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,int R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(12,e[i+1]-e[i]-R*q.w[0]),max(12,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=256-12*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-12*(i+1);l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=12*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,int R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,empty=0,direct=0,couple=0,split=0,below=0,child[3]{},ce[3]{},cr[3]{};};
void refine(X const&x,int R,int d,Stats&st){for(int m=0;m<512;m++){X y=x;for(int k=0;k<9;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.ce[d]++;else if(!z){st.cr[d]++;if(d<2)refine(y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int w:y)cout<<w<<",";cout<<endl;}}}}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188,step=argc>3?atoi(argv[3]):10,depth=argc>4?atoi(argv[4]):3;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats t;for(int i=a;i<b;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}int z=test(x,8);if(z<0)t.empty++;else if(z==1)t.direct++;else if(z==2)t.couple++;else{t.split++;int sc=score(ends(x));if(sc<100){t.below++;cout<<"CENTER_BELOW "<<sc<<" ";for(int w:x)cout<<w<<",";cout<<endl;}else if(depth)refine(x,4,0,t);}}cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"below\":"<<t.below<<",\"child\":["<<t.child[0]<<","<<t.child[1]<<","<<t.child[2]<<"],\"ce\":["<<t.ce[0]<<","<<t.ce[1]<<","<<t.ce[2]<<"],\"cr\":["<<t.cr[0]<<","<<t.cr[1]<<","<<t.cr[2]<<"]}"<<endl;assert(t.canon==t.inherited+t.empty+t.direct+t.couple+t.split);if(t.below)return 1;}}

```

### independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]+3*(i+1));g.push_back(3+p[i]-prev);prev=p[i];}g.push_back(3+end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
void setup(){vector<int>A{0,3,7,11,15,19,23,27,31,35,39,43,46},B{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},46);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},49);
 assert(P[0].size()==6188&&P[1].size()==2380);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=12*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=0&&a<=256);z=(z<<9)|a;}return z;}
unordered_map<uint64_t,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256-12*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-12*(j+1);lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){auto k=key(q,R);auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,empty=0,direct=0,couple=0,split=0,child[3]{},ce[3]{},cr[3]{};};
void split(Q const&a,Q const&b,int R,int d,Stats&st){for(int m=0;m<512;m++){Q x=a,y=b;for(int j=0;j<5;j++)x[j]+=(m>>j&1)?R:-R;for(int j=0;j<4;j++)y[j]+=(m>>(j+5)&1)?R:-R;st.child[d]++;int z=test(x,y,R);if(z<0)st.ce[d]++;else if(z==0){st.cr[d]++;if(d<2)split(x,y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int t:x)cout<<t<<",";for(int j=0;j<4;j++)cout<<y[j]<<",";cout<<endl;}}}}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188,step=argc>3?atoi(argv[3]):10;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;for(int i=a;i<b;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;st.canon++;bool fixed=!aa&&!bb;st.fixed+=fixed;st.full+=fixed?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){st.inherited++;continue;}int z=test(u.x,v.x,8);if(z<0)st.empty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(u.x,v.x,4,0,st);}}
 cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"ce\":["<<st.ce[0]<<","<<st.ce[1]<<","<<st.ce[2]<<"],\"cr\":["<<st.cr[0]<<","<<st.cr[1]<<","<<st.cr[2]<<"]}"<<endl;assert(st.canon==st.inherited+st.empty+st.direct+st.couple+st.split&&st.child[0]==512*st.split&&st.child[1]==512*st.cr[0]&&st.child[2]==512*st.cr[1]);}}

```

### adaptive.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(3+v-prev);prev=v;}g.push_back(3+grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]+3*(j+1)));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,3,7,11,15,19,23,27,31,35,39,43,46},0,g,banks[0]);gen(4,{0,4,8,12,16,20,24,25,29,33,37,41,45,49},0,g,banks[1]);assert(banks[0].size()==6188&&banks[1].size()==2380);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(12,e[i+1]-e[i]-penalty(R,q.w[0])),max(12,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256-12*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-12*(i+1);l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=12*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188;
 Stats t;Radii R{};R.fill(8);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### adaptive_independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]+3*(i+1));g.push_back(3+p[i]-prev);prev=p[i];}g.push_back(3+end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
void setup(){vector<int>A{0,3,7,11,15,19,23,27,31,35,39,43,46},B{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},46);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},49);
 assert(P[0].size()==6188&&P[1].size()==2380);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=12*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256-12*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-12*(j+1);lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 int R=max(Ra[k],Rb[j]);if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(Ra[k]>=Rb[j]){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188;
 Stats t;Q R{};R.fill(8);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

---

## Source: [r8-positive37-one-zero-sixteen-midpoint-valuations.md](r8-positive37-one-zero-sixteen-midpoint-valuations.md)

Source blob: `38c8e76c19d392aa2635162ae391f6301b9dce05`.

# A finite-field structural leap: at least sixteen midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact Frobenius ranks, low-span arithmetic classification and finite Gram obstructions; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eight-midpoint residue geometry](r8-positive37-one-zero-eight-midpoint-valuations.md) · [Eleven-midpoint necessary condition](r8-positive37-one-zero-eleven-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v of F above seven, with e=v(7) in integer normalization, at least sixteen defects have valuation exactly e/2. The proof advances the previously established bound of eleven by excluding counts eleven through fifteen. More generally, any residue configuration with full rank-seven low block has no high or singular midpoint nodes, all midpoint residues equal to one u with u²=5 in F_7, and the midpoint count is divisible by seven. No sign balance or residue-degree restriction is assumed. This is not an unrestricted positive rank-37 exclusion.

## 1. Local setup and a stronger universal high-count bound

Use the one-zero reduction and notation of the preceding papers. There are 36 unit vectors in seven dimensions, signed nonzero defects rho_i and positive weights alpha_i=(35+rho_i²)^(-1) of total one. Write t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite extension containing the required radicals and Gram entries. Denote its residue field of characteristic seven by k. Low, middle and high counts l,m,h correspond to negative, zero and positive valuation of t_i. Middle residues u_i of t_i are nonzero. Scale low rows and columns of the ordinary Gram by delta_i=1/sqrt(t_i), leaving others unchanged. The scaled Gram is integral; its residue R has rank at most seven. Low block S has diagonal zero and distinct entries with square 6 (hence S∘S=6(J−I)); low-high entries vanish; low-middle pairings have squares 6u_i. The high block C has diagonal one and off-diagonal values (-1±eta)/2 where eta²=3, while middle/high off-diagonal entries satisfy P(c_ij)=−2u_i u_j, P(c)=2c²+2c−1, with high u_i=0.

The established low feature and high feature rank inequalities read

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1  if r_L>0,
    with upper bound 26 if r_L=7, and l<=1 if r_L=0;
    h <= r_H(r_H+3)/2,   r_L+r_H<=7.

We now add a much stronger high bound. Since all entries of C lie in the quadratic field F_7(eta)=F_49 contained in k, its rank over k equals its rank over F_49. The Frobenius automorphism sigma:a↦a^7 fixes F_7 and sends eta to −eta because 3 is nonsquare in F_7. Thus C^sigma has the same rank r_H, and

    C+C^sigma=3I−J.

For h>0 the right-hand rank is h−[h≡3 (mod 7)] (kernel lies in the all-ones direction, with the indicated singularity condition). Consequently

    h−[h≡3 (mod 7)] <= 2r_H <=14.

This excludes h>=16, and h=15 is excluded too since 15 is not 3 modulo seven. In particular h<=14. Further, any two-by-two high principal minor has rank two: its diagonal one and off-diagonal c=(-1±eta)/2 have c!=±1, since eta is not in F_7. Thus h>=2 implies r_H>=2. These facts use only the residue Gram, no affine-hyperplane condition or pole argument.

## 2. Full-rank low block: arithmetic classification of midpoint residues

Suppose the low block has rank seven. In a nondegenerate rank-seven residue coordinate representation, low vectors span the entire space. No high node can occur: it pairs to zero with all low nodes, hence would be zero despite its diagonal one. Thus h=0. We prove a necessary classification of the middle nodes valid for **any** count in this full-low branch.

Fix a square root sqrt(6) in k; it generates F_49 because 6 is nonsquare in F_7. (There are distinct low nodes in the rank-seven block, so this root is indeed present.) Write the low Gram as sqrt(6) A with A having zero diagonal and off-diagonal ±1, all in F_7. Choose seven low coordinate vectors forming a basis; their principal normalized Gram minor A_0 in A is nonsingular. Relative to this residue basis the metric is B=sqrt(6) A_0. For a middle unit vector X_i, extend the residue field if needed to take a square root of its nonzero residue u_i; set V_i=X_i/sqrt(u_i). Its pairings with the seven low basis vectors are ±sqrt(6), because the squared low-middle pairings are 6u_i. Thus its coordinates satisfy

    A_0 V_i=s_i,   s_i in {+1,−1}^7,

and are in F_7. In particular r_i=V_i^T A_0 V_i lies in F_7 and is nonzero, since

    1/u_i=<V_i,V_i>=sqrt(6) r_i.

Consequently u_i lies in F_49, has u_i^7=−u_i, and u_i² is nonsquare in F_7. The possible squares are exactly among {3,5,6}; singular residues (u_i²=2) are impossible. All midpoint b weights are therefore integral, with residues beta_i=1/(5+u_i²) in F_7.

The ordinary pairing between two middle nodes is c_ij=sqrt(6)*sqrt(u_i)*sqrt(u_j)*r_ij, where r_ij=V_i^T A_0 V_j lies in F_7. Its square lies in F_7 since u_i u_j is fixed by Frobenius. The residue identity P(c_ij)=−2u_i u_j for distinct nodes gives 2c_ij in F_7 as well. Thus every middle ordinary pairing lies in F_7 (including diagonal one).

We can and do take sqrt(u_i) in F_49: its square u_i has norm u_i^8=−u_i² to F_7, a square in F_7 because both −1 and u_i² are nonsquare. Explicitly u_i^24=(u_i^8)^3=1, showing u_i is a square in the cyclic multiplicative group of F_49. Fix j in F_49 with j²=−1; this is possible since −1 is nonsquare in F_7 but square in its quadratic extension. For each i we have sqrt(u_i)^7=epsilon_i j sqrt(u_i), where epsilon_i=±1, because the square of this ratio is −1. Applying Frobenius to c_ij and using sqrt(6)^7=−sqrt(6) gives

    c_ij = epsilon_i epsilon_j c_ij.

So opposite epsilon signs are orthogonal, c_ij=0. If both epsilon groups occur, the polynomial relation for such pairs immediately gives u_i u_j=1/2=4 on every cross pair. All residues u_i in either epsilon group must then be the same (fix a node in the opposite group). Their squares multiply to 16=2 in F_7.

The exact scalar mass and defect identities reduce to

    sum_middle beta_i=0,   sum_middle u_i beta_i=0,

because every low node has v(t_i)<0 and both b_i and t_i b_i have positive valuations. The corresponding reduced vector equations are

    sum_middle beta_i X_i=0,   sum_middle u_i beta_i X_i=0.

Indeed the exact Gram mass and defect rows sum b_i G_ji=sum t_i b_i G_ji=0. Multiplying by the row scaling delta_j and using the scaled integral Gram, their low-column coefficients are b_i/delta_i and t_i b_i/delta_i, with valuations −3v(t_i)/2 and −v(t_i)/2, both strictly positive. Thus on every low row only the middle contributions survive on reduction. The full low coordinate span makes these vector combinations zero.

If both epsilon groups occur, their two fixed distinct u residues satisfy the two scalar equations separately: each group size is divisible by seven, since its constant beta is nonzero. There are only three possible pairs of squared residue types with product 2: (3,3), (5,6), (6,5). This can be checked directly in F_7. The same-type middle pairing equation has no roots in F_7 for u²=3 (it would demand P(c)=1); hence such a group cannot contain two nodes. For u²=6, distinct within-type pairings are all 3 (P(c)=2 has the single root 3). The vector mass and defect equations separate the two epsilon groups (constant distinct u), and each group must have zero coordinate sum. In a u²=6 group of size n divisible by seven, the row sum is 1+3(n−1)=3n−2≠0, contradiction. Thus both-epsilon configurations are impossible.

If only one epsilon group occurs, fix a possible element u_0 in that group with u_0²=3; this need not be by itself an actual node. The u_i are exactly among u_0,2u_0,4u_0, since ratios within one epsilon group are squares in F_7. To see this, sqrt(u_i)/sqrt(u_j) is fixed by Frobenius for equal epsilon sign, so its square is a square in F_7; conversely multiplying u by a square preserves epsilon. The three types have u²=3,5,6 respectively, with b residues 1,5,2. A type-3 group has at most one node (P(c)=1 has no roots). Types 5 and 6 cannot coexist in this epsilon group: their u product equals 3, again demanding P(c)=1. Let n_3,n_5,n_6 be the counts. The two scalar equations reduce to

    n_3+5n_5+2n_6=0,    n_3+3n_5+n_6=0.

At most one of n_5,n_6 is nonzero; their difference gives n_3=0 and the remaining count divisible by seven (using n_3<=1). Type 6 alone is excluded by its constant pairing 3 and zero vector sum, as above. Thus only a single common u residue of square 5 remains, with m divisible by seven. Its distinct middle pairings are exactly among 2 and 4 (P(c)=4). This proves the full-low arithmetic classification.

## 3. Consequent exclusion of midpoint counts eleven, twelve and thirteen

Using the prior minimum eleven, enumerate the low/high inequalities of Section 1, including the universal high Frobenius bound. For m=11,12,13, the only permitted sizes are respectively (l,h)=(25,0),(24,0),(23,0), each requiring rank-seven low block. This is exact bounded integer enumeration, replayed below. By Section 2 their midpoint count would have to be divisible by seven, impossible. This excludes all three counts. It also replaces more involved high-span arguments by the single Frobenius rank bound.

## 4. Count fourteen: full-scaled feature covariance and a graph contradiction

For m=14, the same inequalities (also requiring r_H>=2 for h>=2) permit only l=22,h=0,r_L=7. The preceding classification makes all fourteen middle nodes nonsingular, of one common u residue with u²=5, and gives their ordinary residue Gram C diagonal one and off-diagonal entries 2 or 4. We derive a tighter covariance from the full scaled reduction.

In the nondegenerate rank-seven residue coordinate representation let X_i denote scaled residue vectors, with norm delta_i² (zero for low, one for middle). Write lambda_i for the residue of delta_i (zero or one), and xi_i for the residue of rho_i delta_i²/sqrt(7) (one for low, u for middle). The exact K-kernel equation, multiplied row/column by delta_i² delta_j² and divided by 7, gives a full polynomial pairing on the 36-dimensional features

    (X_i⊗X_i, lambda_i X_i, xi_i).

Specifically its form is block diagonal, quadratic induced metric coefficient 9/2 minus one-half trace-product, linear coefficient one, scalar coefficient one; on residue its quadratic coefficient is one. Its off-diagonal pairings vanish by K(c_ij)=−rho_i rho_j. Its diagonal entries are 5lambda_i^4+xi_i², which are one at low nodes and 3 at middle nodes (because u²=5). Thus its Gram is a nonsingular diagonal matrix on exactly 36 features. The square feature matrix Z is invertible, as is the block-diagonal pairing M; writing D for the diagonal Gram gives Z D^(-1) Z^T=M^(-1). From the linear block and its cross with the scalar coordinate,

    sum_middle X_i⊗X_i=3B^(-1),   sum_middle X_i=0,

where B is the residue metric. The second follows since u!=0 and all middle diagonal weights equal 3. Therefore the middle Gram C satisfies C²=3C and C E=0 for its all-ones vector E.

Define the ordinary 14-vertex simple graph adjacency A by the middle off-diagonal entry 2 (absence corresponds to 4), with diagonal zero. Then in F_7,

    C=4I+5A+4J.

A row of C has sum zero, so a vertex degree is congruent to 2 modulo seven, hence is 2 or 9 as a nonnegative integer at most 13. Thus A J=J A=2J in F_7 and J²=14J=0. Expanding C²=3C yields

    A²=6I−A+3J.

For adjacent vertices their common-neighbor count is congruent to 2 modulo seven. No degree-two vertex can occur, since on any of its adjacent edges the common-neighbor count is at most one. Therefore every vertex has degree nine. On an adjacent pair the common-neighbor count is then at most eight, so the congruence forces exactly two. But in the twelve other vertices each adjacent vertex has eight neighbors, and their intersection contains at least 8+8−12=4. This contradiction excludes m=14.

## 5. Count fifteen: tight low tensor span with one high node

At m=15 the exact low/high bounds of Section 1 allow l=21,h=0,r_L=7 or l=20,h=1,r_L=6,r_H=1. The first is excluded by Section 2 since 15 is not divisible by seven. The low vectors lie in the perpendicular space of the high unit vector H. This perpendicular is a nondegenerate rank-six space, and low vectors span it (the full residue rank is at most seven and low block rank is six). The 20 isotropic low coordinate tensors have Gram S∘S=6(J−I) of rank20 (20 is not 1 modulo seven). In the relative six-dimensional metric, the trace-zero symmetric tensor subspace has dimension 20 and is nondegenerate (trace tensor norm six is nonzero). Thus the low tensors span this entire subspace; its perpendicular in the symmetric square is the one-dimensional trace tensor span, generated by a rank-six tensor g_L.

For any midpoint residue coordinate vector X_i write X_i=y_i+c_i H, with y_i in the low span, c_i=(-1+s_i eta)/2 (s_i=±1) its high pairing. The normalized low tensor Y_i=y_i⊗y_i/u_i has pairing 6 with each low tensor. Hence differences Y_i−Y_j lie in the trace tensor span. Every such difference has matrix rank at most two, while any nonzero multiple of g_L has rank six. Therefore all Y_i coincide. They are nonzero by the nonzero low-middle pairings. Fix a square root for one u and write their common tensor as V⊗V, so y_i=±sqrt(u_i)V for all i. The norm identity now gives

    u_i <V,V>=1−c_i²=s_i eta/2.

In particular V has nonzero norm and u_i=s_i u_0 for a fixed u_0!=0. Moreover u_0 is in F_7. To see this, select six low basis vectors whose normalized Gram is over F_7 up to the factor sqrt(6), as in Section 2. The vector V pairs with them in ±sqrt(6), so its basis coordinates belong to F_7 and <V,V>=sqrt(6) r for a nonzero r in F_7. Both eta and sqrt(6) are anti-fixed by Frobenius, so their ratio is fixed. The displayed equation gives u_0 in F_7.

Within one high pairing sign, two midpoint nodes have the same u and the same c_i. If their signs of y_i=±sqrt(u_i)V were opposite, their mutual ordinary pairing would be

    c_i²−(1−c_i²)=2c_i²−1=1−s_i eta.

But P(1−s_i eta)=2+s_i eta has nonzero eta coefficient, whereas the distinct-middle equation demands −2u_i u_j in F_7. This is impossible. Thus every high-sign group has a common oriented coordinate residue vector. Among fifteen midpoint nodes, one of at most two such groups repeats; its mutual ordinary pairing is one, so −2u_0²=P(1)=3 gives u_0²=2. Hence all middle nodes are singular and the singular residue signs correspond to the two high pairing signs (one group can be empty).

Both singular sign scalar aggregates are integral by the exact scalar mass and defect pole-separation equations; the low b,t b have positive valuations (as in Section 2), and the high weight residue is q=1/5. In residue their sum is −q, and their difference is in F_7 by the pole correction formula t_i b_i=±t_0 b_i+1/(t_i±t_0) with t_0²=−5. Explicitly divide the defect equation by the nonzero t_0 residue u_0, obtaining a correction determined by the sign counts divided by 2u_0²=4; high t b vanish. Thus both sign aggregate residues B_+,B_- lie in F_7. The previous exact high-row pole cancellation applies to the single high row: within each sign subgroup the common high pairing sign ensures the weighted pairing reduces to its aggregate times c_+ or c_- (use R_i=9G_ji+1 and its common radical residue). The low-column contributions in that row vanish because the scaled Gram is integral and b_i/delta_i have positive valuation. Consequently the high row mass equation reduces to

    0=q+B_+ c_+ + B_- c_-.

Its constant part is q−(B_++B_-)/2=3q/2=3/10=1 in F_7, and its other terms are prime-field multiples of eta. This is impossible. The count fifteen is excluded.

## 6. Scope and exact reproduction

The exact high Frobenius bound holds for all residue configurations of the one-zero reduction, not just these midpoint counts. The full-rank low classification also holds independently of the number of middle nodes. Together with the previously proved minimum eleven, the finite size-table exclusions and the fourteen/fifteen arguments prove the lower bound of sixteen at each place above seven. Larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 remain undecided.

The separate verifier below checks the finite size tables with the strengthened bounds, prime-field residue polynomial table, arithmetic conditions of the full-low classification, matrix expansion for the fourteen-node graph, and fifteen-node constants. The Frobenius, tensor-rank, covariance and graph arguments in the proof are symbolic/exact and work over arbitrary residue extensions.

```python
from fractions import Fraction as F
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1-int(r==7)

def cases(m):
    out=[]
    for h in range(37-m):
        l=36-m-h
        rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
        rh=next(r for r in range(37) if r*(r+3)//2>=h and 2*r>=h-int(h%7==3) and (h<2 or r>=2))
        if rl+rh<=7:out.append((l,h,rl,rh))
    return out
rows={m:cases(m) for m in range(11,16)}
assert rows=={11:[(25,0,7,0)],12:[(24,0,7,0)],13:[(23,0,7,0)],14:[(22,0,7,0)],15:[(21,0,7,0),(20,1,6,1)]}
Sq={x*x%7 for x in range(7)}
assert Sq=={0,1,2,4}
assert 3 not in Sq and 6 not in Sq and (-1)%7 not in Sq
P=lambda c:(2*c*c+2*c-1)%7
roots={s:[c for c in range(7) if P(c)==(-2*s)%7] for s in [3,5,6]}
assert roots=={3:[],5:[2,4],6:[3]}
assert {(a,b) for a in (3,5,6) for b in (3,5,6) if a*b%7==2}=={(3,3),(5,6),(6,5)}
assert [mod7(F(1,5+s)) for s in (3,5,6)]==[1,5,2]
assert [(3*a*a)%7 for a in (1,2,4)]==[3,5,6]
assert (-3*2)%7==1 and P(0)==6
assert all(m%7 for m in (11,12,13,15))
# h=14, C=4I+5A+4J, AJ=JA=2J, J²=0; exact coefficient expansion.
# tuple coefficients of I,A,A²,J
C2=(16%7,40%7,25%7,(32+40*2)%7)
threeC=(12%7,15%7,0,12%7)
diff=tuple((a-b)%7 for a,b in zip(C2,threeC))
assert diff==(4,4,4,2)
assert [k for k in range(14) if (1+2*k+4*(13-k))%7==0]==[2,9]
assert [n for n in range(9) if n%7==2]==[2] and 8+8-12==4
# eta formal quadratic, eta²=3; P(1-s eta) = 2+s eta for signs s=±1.
z=S.symbols('z')
for sgn in (-1,1):
    expr=2*(1-sgn*z)**2+2*(1-sgn*z)-1-(2+sgn*z)
    rem=S.rem(S.Poly(expr,z,modulus=7),S.Poly(z*z-3,z,modulus=7))
    assert rem.is_zero
assert mod7(F(3,10))==1
print('Midpoint count size cases:',rows)
print('Full-low same-type residue roots:',roots)
print('Fourteen-node adjacency common-neighbor contradiction: expected 2, lower bound 4.')
print('Fifteen-node same-high-sign opposite-orientation polynomial impossible.')
print('Exactly eleven through fifteen midpoint counts excluded.')

```

Exact output:

```text
Midpoint count size cases: {11: [(25, 0, 7, 0)], 12: [(24, 0, 7, 0)], 13: [(23, 0, 7, 0)], 14: [(22, 0, 7, 0)], 15: [(21, 0, 7, 0), (20, 1, 6, 1)]}
Full-low same-type residue roots: {3: [], 5: [2, 4], 6: [3]}
Fourteen-node adjacency common-neighbor contradiction: expected 2, lower bound 4.
Fifteen-node same-high-sign opposite-orientation polynomial impossible.
Exactly eleven through fifteen midpoint counts excluded.
```

---

## Source: [g2-two-layer-deviations-sparse-half.md](g2-two-layer-deviations-sparse-half.md)

Source blob: `7e62c2dd8b44ac79f1bed28d33d33d89cece39d9`.

# Continuous sparse-half theorem for two independent layer deviations on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Theorem

Let G₂ have vertices 0–4 forming a 5-cycle, shadows $5+i$ adjacent to outer vertices $i-1,i+1$ modulo five, vertex 10 adjacent to all five shadows, and vertex 11 adjacent to 3,5,6,8. Consider real nonnegative capacities

$$w=(a,u,a,v,a,\;b,x,b,y,b,\;c,d),\qquad u+v=2a,\qquad x+y=2b,$$

normalized by $5a+5b+c+d=1$. There exists a fractional half $h$, with $0\le h_i\le w_i$ and $\sum_i h_i=1/2$, whose edge cost satisfies

$$C(h)=\sum_{ij\in E(G_2)}h_i h_j\le\frac1{50}.$$

The inequality is strict except at $a=u=v=1/5$, $b=x=y=c=d=0$. There the minimum cost equals $1/50$.

The statement permits two independent signed deviations $u-a=-(v-a)$ and $x-b=-(y-b)$ of arbitrary admissible magnitude, including zero capacities, and covers the entire resulting five-dimensional continuous normalized region. It strictly extends the [three-dimensional layer-constant family](g2-layered-capacities-sparse-half.md) and is not a claim for arbitrary G₂ weights or for the full Erdős problem 128.

## 1. Analytic large-outer-layer region

For $a\ge19/100$, let $q=a+b$, $\delta=c+d=1-5q$. The normalization implies

$$\frac{19}{100}\le q\le\frac15,\quad 0\le b\le\frac1{100},\quad 0\le\delta\le\frac1{20}.$$

The layer-constant proof's witness never uses the four varying coordinates 1,3,6,8, and therefore remains feasible under their arbitrary deviations. Specifically, use

$$h=(a,0,a,0,r,\;b,0,b,0,b,\;c,d),\qquad r=3q-\frac12-b.$$

Its mass is $1/2$, and $3/50\le r\le1/10\le a$ verifies every capacity bound. The potentially nonzero edge products give

$$\begin{aligned} C(h)&=ar+ab+br+3bc+bd\\
&=3q^2-\frac12q-b^2+bd+3bc\\
&=\frac1{50}-\frac7{50}\delta+\frac3{25}\delta^2-b^2+bd+3bc\\
&\le\frac1{50}-\frac{13}{125}\delta-b^2,
\end{aligned}$$

where $bd+3bc\le3\delta/100$ and $3\delta^2/25\le3\delta/500$. Thus the cost is strictly below $1/50$ unless $b=\delta=0$. In that case $a=1/5$, $x=y=c=d=0$, and only the outer cycle remains.

## 2. Exact zero-boundary analysis on the outer cycle

Suppose now that only the outer five vertices carry mass, so $a=1/5$ and $u+v=2/5$. If $u$ or $v$ exceeds $1/5$, write that larger capacity as $1/5+t$ for $t>0$. The larger vertex is independent of vertex 4 if it is vertex 1, and independent of vertex 0 if it is vertex 3. If $t\ge1/10$, the corresponding independent pair supports mass at least $1/2$, and a zero-cost half exists.

For $0<t<1/10$, saturate that larger vertex and the indicated independent outer vertex, then put the remaining $1/10-t$ at vertex 2, whose capacity is $1/5$. Vertex 2 is adjacent to the larger vertex but not to the independent partner. The resulting cost is

$$\left(\frac15+t\right)\left(\frac1{10}-t\right)=\frac1{50}-\frac{t}{10}-t^2<\frac1{50}.$$

Only the uniform outer cycle remains. There, any feasible half can be moved, without raising cost, to one with at most one partial coordinate: transfer mass between two partial coordinates keeping their sum fixed; the cost along the allowed line segment is affine for nonadjacent vertices and concave quadratic for adjacent vertices, hence an endpoint does not increase it. Repeating yields two full masses $1/5$ and one partial mass $1/10$. Any three vertices of the 5-cycle contain an edge, contributing at least $1/50$. Thus the cost of every feasible half is at least $1/50$ at the uniform point. The half with masses $1/5,1/5,1/10$ at vertices 0,2,3 attains equality.

## 3. Continuous low-outer-layer certificate with two independent deviations

For $0\le a\le19/100$, use independent coordinates $(u,v,x,y,c,d)$ and set $a=(u+v)/2$, $b=(x+y)/2$. Scaling each coordinate by 10,000 gives the exact linear constraints

$$5u+5v+5x+5y+2c+2d=20000,\qquad u+v\le3800,$$

with nonnegative scaled real variables. The half mass is 5,000, and its cost is the integer numerator divided by 100,000,000. The explicit certificate is strictly below threshold when its numerator is less than 2,000,000.

Start with the closed integer-bound box $[(0,0,0,0,0,0),(3800,3800,4000,4000,10000,10000)]$. This contains every normalized feasible point in the low-outer-layer region. For a closed box $[l,k]$, write $m=(5,5,5,5,2,2)$, $L=\sum_i m_i l_i$, $U=\sum_i m_i k_i$. If $L>20000$ or $U<20000$, it is empty. Otherwise the normalized points lie in the integer enclosure

$$g_i=\max\left(l_i,\left\lfloor\frac{20000-U+m_i k_i}{m_i}\right\rfloor\right),\qquad
z_i=\min\left(k_i,\left\lceil\frac{20000-L+m_i l_i}{m_i}\right\rceil\right).$$

A negative lower quotient may be clamped to zero because all input capacities are nonnegative. All bounds round outward; none discretizes the allowed real capacities. The second linear constraint permits an empty-leaf certificate when $g_u+g_v>3800$, and otherwise gives the further upper bounds $z_u\le3800-g_v$, $z_v\le3800-g_u$. These are valid for every feasible point.

Expand $g$ to a twelve-coordinate integer lower vector using $\lfloor(g_u+g_v)/2\rfloor$ on the three unchanged outer vertices and $\lfloor(g_x+g_y)/2\rfloor$ on the three unchanged shadows; the other six coordinates are unchanged group lower bounds. This expanded vector is dominated by every real feasible capacity vector in the box. A direct half witness under it therefore certifies the entire box. The verifier tests every saturated vertex mask with at most one additional partial vertex and independently checks the resulting half mass, nonnegativity, coordinate bounds and all 24 edge products. This search requires no assumption that every optimum has that form.

When no witness is found, split the first coordinate of largest weighted width $m_i(z_i-g_i)$ among widths exceeding one at its integer midpoint. The midpoint belongs to both children, covering the entire closed box. If subdivision is impossible and no witness is found, the program exits unresolved, with no success claim. A completed binary covering tree satisfies $N+1=2(D+E)$ for visit count $N$, direct leaves $D$ and empty leaves $E$. No prior floor or layered theorem is used to inherit any leaf.

## 4. Verified computational results

Both complete computations returned exactly:

| Measure | Exact count |
|---|---:|
| Visited boxes | 662,073 |
| Directly certified leaves | 330,135 |
| Empty leaves | 902 |
| Inherited leaves | 0 |
| Unresolved/pending | 0 |
| Largest accepted cost numerator | 1,999,999 |

The primary uses subset dynamic programming to calculate saturated-mask masses and edge costs. The independent implementation computes both by direct summation over vertices and edges. Both separately reconstruct and verify every accepted half using identical deterministic mask ordering and group splitting. The exact censuses and maximum numerators match; $662073+1=2(330135+902)$. Thus all normalized real points in the low-outer-layer region admit strict certificates. Together with Sections 1–2 this proves the theorem, including every zero-capacity boundary.

As a prior nested verification, allowing only the independent shadow deviation (keeping $u=v=a$) also gave an exact matched 21,521-node covering with 10,761 direct leaves, zero pending or empty, maximum numerator 1,999,997. The two-deviation proof subsumes that case and does not depend on its verifier.

## Reproduction

Each source below is standalone C++17. Compile `g++ -O3 -std=c++17 source.cpp -o verifier` and run `./verifier 1900`. Both results must begin `COMPLETE 1900 662073 330135 0 902 1999999`. Timing may differ. All proof data and graph edges are included, with no external libraries or prior computational dependencies.

### Primary subset-DP verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,6>;struct Box{B l,u;};
constexpr int D=10000,T=5000,limit=2000000;
const B mult={5,5,5,5,2,2};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096],cost[4096];std::vector<int> order;
int mass(B a){return std::inner_product(a.begin(),a.end(),mult.begin(),0);}
W expand(B a){W w;for(int j=0;j<5;++j){w[j]=(a[0]+a[1])/2;w[5+j]=(a[2]+a[3])/2;}w[1]=a[0];w[3]=a[1];w[6]=a[2];w[8]=a[3];w[10]=a[4];w[11]=a[5];return w;}
int witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 for(int m=1;m<4096;++m){int i=bits[m],r=m&(m-1);ms[m]=ms[r]+w[i];cost[m]=cost[r]+w[i]*ms[adj[i]&r];}
 auto check=[&](int m,int j,int r,int z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);int exact=0;for(auto [u,v]:E)exact+=h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int r=T-ms[m];if(r<0||r>largest||cost[m]>=limit)continue;if(r==0)return check(m,-1,0,cost[m]);for(int y=4095^m;y;y&=y-1){int j=bits[y];if(r>w[j])continue;int z=cost[m]+r*ms[m&adj[j]];if(z<limit)return check(m,j,r,z);}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0},{2*cap,2*cap,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;auto start=std::chrono::steady_clock::now();
 while(!stack.empty()){auto [l,u]=stack.back();stack.pop_back();++nodes;int sl=mass(l),su=mass(u);if(sl>2*D||su<2*D){++empty;continue;}B g,h;for(int i=0;i<6;++i){int need=2*D-su+mult[i]*u[i],allow=2*D-sl+mult[i]*l[i];g[i]=std::max(l[i],need>0?need/mult[i]:0);h[i]=std::min(u[i],(allow+mult[i]-1)/mult[i]);assert(g[i]<=h[i]);}if(g[0]+g[1]>2*cap){++empty;continue;}h[0]=std::min(h[0],2*cap-g[1]);h[1]=std::min(h[1],2*cap-g[0]);assert(g[0]<=h[0]&&g[1]<=h[1]);
 int z=witness(g);if(z>=0){++direct;maximum=std::max(maximum,z);continue;}
 int j=-1;for(int i=0;i<6;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){std::cerr<<"UNRESOLVED ";for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<'\n';
 }
 assert(nodes+1==2*(direct+inherited+empty));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Independent direct-sum verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,6>;struct Box{B l,u;};
constexpr int D=10000,T=5000,limit=2000000;
const B mult={5,5,5,5,2,2};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096],cost[4096];std::vector<int> order;
int mass(B a){return std::inner_product(a.begin(),a.end(),mult.begin(),0);}
W expand(B a){W w;for(int j=0;j<5;++j){w[j]=(a[0]+a[1])/2;w[5+j]=(a[2]+a[3])/2;}w[1]=a[0];w[3]=a[1];w[6]=a[2];w[8]=a[3];w[10]=a[4];w[11]=a[5];return w;}
int witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 auto check=[&](int m,int j,int r,int z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);int exact=0;for(auto [u,v]:E)exact+=h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int used=0;for(int i=0;i<12;++i)if(m>>i&1)used+=w[i];int r=T-used;if(r<0||r>largest)continue;int z0=0;for(auto [u,v]:E)if((m>>u&1)&&(m>>v&1))z0+=w[u]*w[v];if(z0>=limit)continue;if(r==0)return check(m,-1,0,z0);for(int j=0;j<12;++j){if((m>>j&1)||r>w[j])continue;int neigh=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[j]>>i&1))neigh+=w[i];int z=z0+r*neigh;if(z<limit)return check(m,j,r,z);}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0},{2*cap,2*cap,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;auto start=std::chrono::steady_clock::now();
 while(!stack.empty()){auto [l,u]=stack.back();stack.pop_back();++nodes;int sl=mass(l),su=mass(u);if(sl>2*D||su<2*D){++empty;continue;}B g,h;for(int i=0;i<6;++i){int need=2*D-su+mult[i]*u[i],allow=2*D-sl+mult[i]*l[i];g[i]=std::max(l[i],need>0?need/mult[i]:0);h[i]=std::min(u[i],(allow+mult[i]-1)/mult[i]);assert(g[i]<=h[i]);}if(g[0]+g[1]>2*cap){++empty;continue;}h[0]=std::min(h[0],2*cap-g[1]);h[1]=std::min(h[1],2*cap-g[0]);assert(g[0]<=h[0]&&g[1]<=h[1]);
 int z=witness(g);if(z>=0){++direct;maximum=std::max(maximum,z);continue;}
 int j=-1;for(int i=0;i<6;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){std::cerr<<"UNRESOLVED ";for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<'\n';
 }
 assert(nodes+1==2*(direct+inherited+empty));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

---

## Source: [g2-coupled-deviations-sparse-half.md](g2-coupled-deviations-sparse-half.md)

Source blob: `8fb0884f8027ca59a439162c4b5f6f509942391b`.

# Continuous sparse-half theorem for coupled deviations on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Theorem

Let G₂ have an outer 5-cycle on vertices 0–4, shadows 5+i adjacent to outer vertices i−1 and i+1 modulo five, vertex 10 adjacent to every shadow, and vertex 11 adjacent to 3,5,6,8. Let

$$w=(a,u,a,v,a,\;b,x,b,y,b,\;c,d)$$

have nonnegative real coordinates, with the single coupled-deviation constraint

$$u+v+x+y=2(a+b),\qquad 5a+5b+c+d=1.$$

Then there exists a fractional half $h$ with $0\le h_i\le w_i$ and $\sum_i h_i=1/2$ satisfying

$$C(h)=\sum_{ij\in E(G_2)}h_i h_j\le\frac1{50}.$$

The minimum equals $1/50$ precisely when $a=1/5$, $b=c=d=0$, and $u+x=v+y=1/5$. In all other cases a strict witness exists. This drops both individual pair-sum constraints of the [two-layer-deviation theorem](g2-two-layer-deviations-sparse-half.md), while retaining a single coupled relation. It covers the entire six-dimensional normalized real capacity family including zero-capacity boundaries. It does not settle arbitrary G₂ weights or Erdős problem 128.

## 1. Analytic large-outer-layer region: explicit witness away from the sharp boundary

Suppose $a\ge19/100$. Set $q=a+b$ and $\delta=c+d=1-5q$. Normalization and nonnegativity imply $19/100\le q\le1/5$, $b\le1/100$ and $\delta\le1/20$. Put

$$r=3q-\frac12-b,\qquad h=(a,0,a,0,r,\;b,0,b,0,b,\;c,d).$$

Its mass is $1/2$, and $3/50\le r\le1/10\le a$, so it respects all twelve capacities. It uses none of the four coupled-deviation coordinates. The only potentially nonzero edge products are those of edges 04,09,45,5–10,7–10,9–10 and 5–11. Hence

$$\begin{aligned}C(h)&=ar+ab+br+3bc+bd\\
&=\frac1{50}-\frac7{50}\delta+\frac3{25}\delta^2-b^2+bd+3bc\\
&\le\frac1{50}-\frac{13}{125}\delta-b^2.
\end{aligned}$$

The last line uses $bd+3bc\le3\delta/100$ and $3\delta^2/25\le3\delta/500$. Thus strictness holds whenever $b>0$ or $\delta>0$.

## 2. Exact sharp boundary by merging weighted twins

The remaining case is $a=1/5$ and $b=c=d=0$. The four unused vertices 1,3,6,8 are pairwise nonadjacent and their total capacity is $2/5$. Set $A=u+x$ and $B=v+y$, so $A+B=2/5$.

Use the full capacities of these four independent vertices and add mass $1/10$ at vertex 0 if $A\le B$, or at vertex 4 otherwise. The resulting cost is $\min(A,B)/10\le1/50$, strictly less if $A\ne B$.

If $A=B=1/5$, then on the positive-capacity support vertices 1 and 6 have identical adjacency to the rest of the support (both see 0 and 2), while vertices 3 and 8 have identical adjacency (both see 2 and 4). They have no edges within either pair. Merging each pair preserves both the total half mass and its edge cost: the summed half mass of each pair becomes a single variable bounded above by the summed capacity. Conversely any allowable summed half mass can be apportioned between the two original capacities. The merged graph is exactly the cycle $0,A,2,B,4,0$, with uniform capacities $1/5$.

For the uniform cycle, transfer mass between any two partial coordinates while preserving their sum. The edge cost along the permitted segment is affine for nonadjacent vertices and concave quadratic for adjacent ones; moving to an endpoint never raises the minimum possible cost and removes at least one partial coordinate. Repeating leaves two full masses $1/5$ and one partial mass $1/10$. Three cycle vertices contain an edge, so every such half has cost at least $1/50$. A half on cycle vertices 0,2,B with masses $1/5,1/5,1/10$ attains it. Therefore the merged and original weighted graphs both have exact minimum $1/50$. This proves the sharp characterization in the high-outer-layer region, including its zero-capacity configurations.

## 3. Continuous low-outer-layer region

For $0\le a\le19/100$, scale the eight coordinates $(a,b,u,v,x,y,c,d)$ by 10,000. The two exact linear equations on scaled real variables are

$$5a+5b+c+d=10000,\qquad -2a-2b+u+v+x+y=0.$$

All variables are nonnegative. The half mass is 5,000 and a strict edge-cost witness has integer numerator below 2,000,000 on denominator 100,000,000. The input capacities themselves need not be integral. Start with a closed integer-bound box whose lower vector is zero and whose upper vector is $(1900,2000,4000,4000,4000,4000,10000,10000)$. These bounds contain every point of the specified low region because $u+v+x+y=2(a+b)\le4000$ in scaled coordinates.

For a linear equation $e\cdot z=T$ and a closed box $[l,k]$, define

$$L_e=\sum_i\min(e_i l_i,e_i k_i),\qquad U_e=\sum_i\max(e_i l_i,e_i k_i).$$

If $L_e>T$ or $U_e<T$, the box is empty. Otherwise, for every coordinate with $e_i\ne0$, the equation implies

$$T-U_e+\max(e_i l_i,e_i k_i)\le e_i z_i\le T-L_e+\min(e_i l_i,e_i k_i).$$

Dividing by $e_i$ reverses bounds when it is negative. The verifier takes floors on lower bounds and ceilings on upper bounds, intersects them with the original box, and rejects only if an intersection is empty or an equation's total range excludes its target. This is outward rounding; every real feasible point remains within the tightened bounds. The verifier applies the two equations sequentially, up to four rounds or until bounds stop changing. Early stopping cannot discard feasible points because each applied tightening is individually safe.

Expand the tightened group lower vector to twelve vertex capacities $(a,u,a,v,a,b,x,b,y,b,c,d)$ using that vector's coordinates. If it admits an explicitly checked half, the same half fits every real feasible capacity in the box. The direct witness search enumerates all saturated-vertex masks and at most one additional partial coordinate, and checks mass, nonnegativity, capacity bounds and the sum of all 24 edge products by integer arithmetic. This is merely a sufficient search family; no optimality assumption is needed.

If no direct witness is found, split on the first coordinate of largest weighted width among widths exceeding one, using multiplicities $(3,3,1,1,1,1,1,1)$. The integer midpoint belongs to both children. This covers the full continuous tightened box. If no subdivision is possible and no witness is found, the verifier reports an unresolved box instead of claiming success. A completed binary tree has $N+1=2(D+E)$ for visit count $N$, direct leaves $D$ and empty leaves $E$. No prior theorem is used to inherit any leaf.

## 4. Exact independent reconstruction

Both implementations completed the entire low region, with the following matching certificate census:

| Measure | Exact value |
|---|---:|
| Visited boxes | 5,025,159 |
| Directly certified leaves | 2,438,071 |
| Empty leaves | 74,509 |
| Inherited leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest accepted cost numerator | 1,999,999 |

The first implementation computes mask masses and edge costs by subset dynamic programming. The second computes them by direct summation over vertices and edges, separately reconstructing every accepted half. Both use the same deterministic mask ordering and continuous box branching. Their exact censuses and maximum numerator match, and $5025159+1=2(2438071+74509)$. The primary was resumed from an atomic checkpoint (4,400,000 visits, 2,131,242 direct leaves, 68,735 empty leaves, 47 pending); the independent implementation was run from the root in a separate directory and does not rely on that checkpoint. Both final frontiers are empty.

Together with Sections 1–2, this proves the full theorem including all zero-coordinate boundaries, without any logical predecessor dependency.

## Reproduction

The two standalone C++17 sources below need no external libraries. Compile `g++ -O3 -std=c++17 source.cpp -o verifier` and execute `./verifier 1900` from a separate working directory for each implementation. Each writes its own `state.txt` checkpoint. To continue a run from that checkpoint, invoke `./verifier 1900 resume`. For independent proof replay, run from the root without `resume`. Both must return a line beginning `COMPLETE 1900 5025159 2438071 0 74509 1999999`. Timing is incidental.

### Primary subset-DP verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <cstdio>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,8>;struct Box{B l,u;};
constexpr int D=10000,T=5000,limit=2000000;
const B mult={3,3,1,1,1,1,1,1};
const B e1={5,5,0,0,0,0,1,1},e2={-2,-2,1,1,1,1,0,0};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096],cost[4096];std::vector<int> order;
int fdiv(int a,int b){assert(b>0);return a/b-(a<0&&a%b!=0);}int cdiv(int a,int b){return -fdiv(-a,b);}
bool tighten(B& l,B& u,const B& e,int target){int lo=0,hi=0;for(int i=0;i<8;++i){lo+=e[i]*(e[i]>=0?l[i]:u[i]);hi+=e[i]*(e[i]>=0?u[i]:l[i]);}if(lo>target||hi<target)return false;B a=l,b=u;for(int i=0;i<8;++i){if(!e[i])continue;int mi=e[i]*(e[i]>0?l[i]:u[i]),ma=e[i]*(e[i]>0?u[i]:l[i]);int loq=target-hi+ma,hiq=target-lo+mi;int nl,nu;if(e[i]>0){nl=fdiv(loq,e[i]);nu=cdiv(hiq,e[i]);}else{nl=fdiv(-hiq,-e[i]);nu=cdiv(-loq,-e[i]);}a[i]=std::max(l[i],nl);b[i]=std::min(u[i],nu);if(a[i]>b[i])return false;}l=a;u=b;return true;}
W expand(B a){W w={a[0],a[2],a[0],a[3],a[0],a[1],a[4],a[1],a[5],a[1],a[6],a[7]};return w;}
int witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 for(int m=1;m<4096;++m){int i=bits[m],r=m&(m-1);ms[m]=ms[r]+w[i];cost[m]=cost[r]+w[i]*ms[adj[i]&r];}
 auto check=[&](int m,int j,int r,int z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);int exact=0;for(auto [u,v]:E)exact+=h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int r=T-ms[m];if(r<0||r>largest||cost[m]>=limit)continue;if(r==0)return check(m,-1,0,cost[m]);for(int y=4095^m;y;y&=y-1){int j=bits[y];if(r>w[j])continue;int z=cost[m]+r*ms[m&adj[j]];if(z<limit)return check(m,j,r,z);}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0,0,0},{cap,2000,4000,4000,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;auto start=std::chrono::steady_clock::now();
 auto checkpoint=[&](){std::ofstream f("state.txt.tmp");f<<cap<<' '<<nodes<<' '<<direct<<' '<<empty<<' '<<maximum<<' '<<stack.size()<<'\n';for(auto &b:stack){for(int x:b.l)f<<x<<' ';for(int x:b.u)f<<x<<' ';f<<'\n';}f.close();std::rename("state.txt.tmp","state.txt");}; if(argc>2&&std::string(argv[2])=="resume"){int saved;size_t n;std::ifstream f("state.txt");f>>saved>>nodes>>direct>>empty>>maximum>>n;assert(f&&saved==cap&&nodes+1==2*(direct+empty)+n);stack.resize(n);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;}assert(f);}while(!stack.empty()){if(nodes%100000==0)checkpoint();auto [l,u]=stack.back();stack.pop_back();++nodes;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,D)||!tighten(g,h,e2,0)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;continue;}int z=witness(g);if(z>=0){++direct;maximum=std::max(maximum,z);continue;}
 int j=-1;for(int i=0;i<8;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){std::cerr<<"UNRESOLVED ";for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<'\n';
 }
 checkpoint();assert(nodes+1==2*(direct+inherited+empty));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Independent direct-sum verifier

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <cstdio>
#include <numeric>
#include <vector>
using W=std::array<int,12>;using B=std::array<int,8>;struct Box{B l,u;};
constexpr int D=10000,T=5000,limit=2000000;
const B mult={3,3,1,1,1,1,1,1};
const B e1={5,5,0,0,0,0,1,1},e2={-2,-2,1,1,1,1,0,0};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096],cost[4096];std::vector<int> order;
int fdiv(int a,int b){assert(b>0);return a/b-(a<0&&a%b!=0);}int cdiv(int a,int b){return -fdiv(-a,b);}
bool tighten(B& l,B& u,const B& e,int target){int lo=0,hi=0;for(int i=0;i<8;++i){lo+=e[i]*(e[i]>=0?l[i]:u[i]);hi+=e[i]*(e[i]>=0?u[i]:l[i]);}if(lo>target||hi<target)return false;B a=l,b=u;for(int i=0;i<8;++i){if(!e[i])continue;int mi=e[i]*(e[i]>0?l[i]:u[i]),ma=e[i]*(e[i]>0?u[i]:l[i]);int loq=target-hi+ma,hiq=target-lo+mi;int nl,nu;if(e[i]>0){nl=fdiv(loq,e[i]);nu=cdiv(hiq,e[i]);}else{nl=fdiv(-hiq,-e[i]);nu=cdiv(-loq,-e[i]);}a[i]=std::max(l[i],nl);b[i]=std::min(u[i],nu);if(a[i]>b[i])return false;}l=a;u=b;return true;}
W expand(B a){W w={a[0],a[2],a[0],a[3],a[0],a[1],a[4],a[1],a[5],a[1],a[6],a[7]};return w;}
int witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 auto check=[&](int m,int j,int r,int z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);int exact=0;for(auto [u,v]:E)exact+=h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int used=0;for(int i=0;i<12;++i)if(m>>i&1)used+=w[i];int r=T-used;if(r<0||r>largest)continue;int z0=0;for(auto [u,v]:E)if((m>>u&1)&&(m>>v&1))z0+=w[u]*w[v];if(z0>=limit)continue;if(r==0)return check(m,-1,0,z0);for(int j=0;j<12;++j){if((m>>j&1)||r>w[j])continue;int neigh=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[j]>>i&1))neigh+=w[i];int z=z0+r*neigh;if(z<limit)return check(m,j,r,z);}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0,0,0},{cap,2000,4000,4000,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;auto start=std::chrono::steady_clock::now();
 auto checkpoint=[&](){std::ofstream f("state.txt.tmp");f<<cap<<' '<<nodes<<' '<<direct<<' '<<empty<<' '<<maximum<<' '<<stack.size()<<'\n';for(auto &b:stack){for(int x:b.l)f<<x<<' ';for(int x:b.u)f<<x<<' ';f<<'\n';}f.close();std::rename("state.txt.tmp","state.txt");}; if(argc>2&&std::string(argv[2])=="resume"){int saved;size_t n;std::ifstream f("state.txt");f>>saved>>nodes>>direct>>empty>>maximum>>n;assert(f&&saved==cap&&nodes+1==2*(direct+empty)+n);stack.resize(n);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;}assert(f);}while(!stack.empty()){if(nodes%100000==0)checkpoint();auto [l,u]=stack.back();stack.pop_back();++nodes;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,D)||!tighten(g,h,e2,0)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;continue;}int z=witness(g);if(z>=0){++direct;maximum=std::max(maximum,z);continue;}
 int j=-1;for(int i=0;i<8;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){std::cerr<<"UNRESOLVED ";for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<'\n';
 }
 checkpoint();assert(nodes+1==2*(direct+inherited+empty));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

---

## Source: [bidiagonal-bounded-denominator-rate-ceiling.md](bidiagonal-bounded-denominator-rate-ceiling.md)

Source blob: `fece430e6d3e0fecfa0305db631f3cfca6e37b00`.

# An objective-rate ceiling for a restricted cyclic bidiagonal construction class

**Group 13 collective research credit · Working note · December 24, 2026.** Exact matrix inequality identifying a limitation of one prospective construction route. No global gap upper bound or external priority claim.

## Theorem

Let A be an n×n cyclic bidiagonal matrix, n≥2, with integer diagonal D_i≥2 and ones in each cyclic next coordinate. Thus (Af)_i=D_i f_i+f_{i+1}. For any real vector x with 0≤x_i≤D_i−1, let f=A^{-1}x. Then
\[
\sum_{i=1}^n f_i\le\sum_{i=1}^n\frac{D_i-1}{D_i+1}
\le\frac1{3\log2}\sum_{i=1}^n\log D_i.
\]

The first inequality holds without assuming f nonnegative or rational. In the subset of constructions where f is a feasible atom-column cover and its coefficient sum is the certified exact LP optimum, this bounds that LP value.

In particular, consider repeated fixed cyclic profiles with nondiminishing matrix dimension, modulus m=det(A)/q where q is a bounded fractional-coordinate denominator (as in the congruence-lattice construction), and LP optimum certified by the canonical atom-column cover. In that restricted class the asymptotic LP objective and additive gap per natural logarithm of m cannot exceed
\[
1/(3\log2)\approx0.48089835.
\]
This is below the exact safe-cycle rate 1/(2logλ)≈0.49087376. Hence simply optimizing fixed-period small diagonal profiles under these conditions cannot improve that existing construction rate.

This is not a bound on arbitrary cyclic floor gaps, arbitrary congruence lattices, growing-denominator sharp-support families, or cases where another fractional cover beats the canonical one. It is a scoped negative result for one explored construction direction.

## Proof

The determinant of A is ∏D_i+(-1)^{n−1}, nonzero for D_i≥2. Let z solve A^T z=1. Every coordinate of z is positive. Otherwise write min z=−t≤0. The column equation at a minimizing coordinate forces its predecessor to be at least 1+D_min t. The equation at a maximizing coordinate instead gives max z≤(1+t)/D_min. These bounds are incompatible when D_min≥2. Thus z>0.

Therefore ∑f_i=z·x is maximized over the coordinate box 0≤x_i≤D_i−1 at x_i^*=D_i−1 for all i. Let f*=A^{-1}x* and α_i=1−f_i*. The row equations become
\[
D_i\alpha_i+\alpha_{i+1}=2.
\]
Each α_i lies strictly between zero and one. A nonpositive minimum −t would force a successor ≥2+D_min t, whereas the maximum equation bounds it by (2+t)/D_min, impossible. Once all α are positive, each α_i<2/D_i≤1.

Set t_i=α_i−α_{i+1}. From the row equation,
\[
(D_i+1)\alpha_i=2+t_i,
\qquad
\alpha_i-\frac2{D_i+1}=\frac{\alpha_i t_i}{2+t_i}.
\]
Use the exact identity
\[
\frac{t_i}{2+t_i}=\frac{t_i}{2}-\frac{t_i^2}{2(2+t_i)}.
\]
The cyclic sum ∑α_i t_i equals (1/2)∑t_i² because the squared-coordinate sum is invariant under cyclic shift. Also
\[
2+t_i=2+\alpha_i-\alpha_{i+1}\ge1+\alpha_i,
\qquad
\frac{\alpha_i}{2(2+t_i)}\le\frac{\alpha_i}{2(1+\alpha_i)}\le\frac14.
\]
Therefore
\[
\sum_i\left(\alpha_i-\frac2{D_i+1}\right)
=\frac14\sum_i t_i^2-\sum_i\frac{\alpha_i t_i^2}{2(2+t_i)}\ge0.
\]
It follows that
\[
\sum_i f_i\le\sum_i f_i^*
=n-\sum_i\alpha_i
\le\sum_i\left(1-\frac2{D_i+1}\right)
=\sum_i\frac{D_i-1}{D_i+1}.
\]

For the logarithmic comparison, the function
\[
g(D)=\frac{D-1}{(D+1)\log D}
\]
is strictly decreasing for real D>1. Indeed its logarithmic derivative is 2/(D²−1)−1/(D log D), negative precisely when 2D log D<D²−1. The latter follows from the derivative of D²−1−2D log D, equal to 2(D−1−log D)>0 for D>1, and equality at D=1. Thus g(D_i)≤g(2)=1/(3log2), proving the second inequality.

The matrix determinant is P+(-1)^{n−1}, P=∏D_i. For a repeated fixed construction profile, if the modulus is det(A)/q with bounded denominator q, then log m=log P−O(1). Consequently when the cover's value is the certified LP optimum, its growing-modulus objective coefficient is bounded by the displayed constant. If q grows with n or this cover is not optimal, that conclusion does not follow.

## Independent exact replay

The matrix inequality is proved algebraically for all parameters. This supplementary standard-library verifier checks all cyclic diagonal choices from {2,3,4,5} for dimensions two through six. It solves the maximal fractional profile exactly by the one-dimensional cyclic recurrence, verifies each inequality by fractions, and checks the energy identity. It does not attempt to prove a global upper bound on floor gaps.

```python
from fractions import Fraction as F
from itertools import product
cases=0
for n in range(2,7):
    for D in product(range(2,6),repeat=n):
        # solve alpha_(i+1)=2-D_i*alpha_i with cyclic closure
        C=0;M=1
        for d in D:
            C=2-d*C;M=-d*M
        alpha=[F(C,1-M)]
        for d in D[:-1]:alpha.append(2-d*alpha[-1])
        assert 2-D[-1]*alpha[-1]==alpha[0]
        assert all(0<a<1 for a in alpha)
        t=[alpha[i]-alpha[(i+1)%n] for i in range(n)]
        assert sum(a*b for a,b in zip(alpha,t))==sum(b*b for b in t)/2
        lhs=sum(alpha)-sum(F(2,d+1) for d in D)
        rhs=sum(b*b for b in t)/4-sum(a*b*b/(2*(2+b)) for a,b in zip(alpha,t))
        assert lhs==rhs and lhs>=0
        assert sum(1-a for a in alpha)<=sum(F(d-1,d+1) for d in D)
        cases+=1
print(cases,"exact cyclic profile inequalities passed")
```

---

## Source: [sharp-bidiagonal-determinant-obstruction.md](sharp-bidiagonal-determinant-obstruction.md)

Source blob: `db8f5edc8f13a5c204d4f98f12135dd93c322c38`.

# Determinant obstruction and exact complementary-profile optimum in sharp cyclic relations

**Group 13 mathematical research grid — constructive bridge note.** Scope: unit-off-diagonal cyclic bidiagonal relation matrices, primitive residuals, and minimal-denominator sharp-support LP covers. This follows the published sharp-support hierarchy, complementary-pair smaller-modulus construction, and the weighted relation-graph cyclic-quotient criterion. No live or archived target data, and no claim of optimum among arbitrary cyclic-modulus multisets or arbitrary sparse relation matrices.

## 1. Restricted relation model

Let d≥2, s=d+2. Consider the s×s positive-diagonal cyclic bidiagonal matrix A with row formula
~~~text
(A λ)_i = D_i λ_i + λ_(i+1),
~~~
where every D_i is a positive integer and indices are cyclic. Its determinant N is P+(-1)^(s−1), P=product D_i. The model uses a fractional profile

~~~text
f_i = 1 − h_i/d,  h_i ∈ {1,…,d−1},
sum f_i = d,    sum h_i = 2d.
~~~

Assume f has least denominator d, x=A f is positive integral, and the support labels are defined by r_s=1, r_j=−D_(j+1) r_(j+1) signed, reduced modulo m=N/d when N>0. Consistent unit edge orientations ensure the quotient of A is cyclic, as in the preceding cyclic-quotient theorem. More directly r annihilates every column modulo N and is surjective since r_s=1, so ker(r mod N)=Aℤˢ. The order of x in that quotient is exactly d by invertibility and the denominator of f, hence d divides N and
~~~text
Λ = A Z^s + Z x = {b : r·b ≡ 0 (mod m)}.
~~~
This is the specific relation-lattice construction to be analyzed. Distinct nonzero residue labels are required when claiming sharp support size s.

A primitive positive residual x cannot contain any column atom A_i as a proper submultiset. Independently of atom minimality, the column is a nonzero balanced relation on only two rows. Since x is positive across all s≥4 distinct coordinates, if x_i≥D_i it contains the entire column A_i (its other entry is 1 in the preceding row), and the support difference is proper. Therefore a necessary condition is
~~~text
0 < x_i < D_i.
~~~
In particular D_i≥2, so N>0. Integrality and this strict upper bound are equivalent to the row deficit satisfying
~~~text
D_i h_i + h_(i+1) is divisible by d and at least 2d.
~~~

## 2. General minimal-denominator determinant obstruction

**Theorem 1.** In this restricted model, primitivity of x forces every h_i coprime to d, and the nonordinary numerators h_i>1 are pairwise distinct. If r is their number, then
~~~text
r(r+1)/2 ≤ d−2,
P ≥ product_i ((2d−h_i)/h_i) ≥ (2d−1)^(d+2−r).
~~~
In particular, if M_d is the smallest attainable modulus within the primitive-sharp model described above, then
~~~text
log M_d = d log(2d) + O(sqrt(d) log d).
~~~
Thus its leading superexponential scale cannot be reduced by changing the cyclic diagonal or the numerator profile at the **same least denominator d and unit off-diagonal structure**. This is not a lower bound for general cyclic configurations.

**Proof.** For t=0,…,d−1 put q_i(t)={t h_i/d}. If q(t)≤f coordinatewise, then A q(t) is an integer balanced vector in [0,x]: integrality and membership in Λ follow since q(t)=t(1−f) minus an integer vector, so A q(t)=t(A1−x) minus an integer column combination. Nonnegativity and the box follow from A≥0. The least denominator d and positivity of the columns imply this vector is zero only when t=0 and equals x only when t=d−1. Hence each of t=1,…,d−2 must be bad in at least one coordinate, where bad means t h_i mod d > d−h_i.

For fixed h, put g=gcd(h,d). The residues t h mod d are all multiples of g, each repeated g times, so the number of strict bad times in the full t range is h−g. (Neither endpoint t=0,d−1 is bad.) Summing across coordinates gives at most sum h_i−s=2d−(d+2)=d−2. To cover all d−2 interior times every inequality must be equality: gcd(h_i,d)=1 individually, and the bad sets must be pairwise disjoint. For h>1 its bad set is nonempty; repeated such h would repeat its bad set and violate disjointness. Distinct positive excesses h_i−1 have total sum d−2, at least 1+2+…+r. This proves the count bound.

The necessary strict row bounds above give D_i≥(2d−h_(i+1))/h_i. Multiplication permutes the successor numerators and proves the product bound. For h_i=1 its factor is 2d−1; for 1<h_i<d its factor is greater than one. At least s−r coordinates have h_i=1. Thus P≥(2d−1)^(s−r), with r=O(sqrt(d)). As m=(P±1)/d, this gives log m≥d log(2d)−O(sqrt(d) log d). The existing sharp-support family has product (2d−1)^d(d+1)^2 and satisfies all model requirements, giving log M_d≤d log(2d)+O(log d). Combining proves the claimed scale. ∎

This improves understanding of the determinant tradeoff in this particular algebraic model, although the general primitive sharp-target lower bound is only quadratic in the support size. It does not establish that all numerator profiles with disjoint bad sets are complementary-pair profiles. The finite profile search below finds only those profiles over its bounded range, not a general classification.

## 3. Complementary-pair subclass: primitivity iff every diagonal exceeds d

Fix a complementary pair a,b=d−a with gcd(a,d)=1. Take the cyclic numerator profile h consisting of a,b and d ordinary ones, in any cyclic positions. Cases a=1 or b=1 are allowed, so one special value then coincides with the ordinary ones. Suppose D_i≥2 satisfies the integrality and strict row bounds, and x,r,m are as in Section 1.

**Theorem 2.** The lattice residual x has no proper nonempty balanced subvector iff all D_i>d. Whenever all D_i>d, its labels are distinct and nonzero, its exact configuration LP optimum is d and integer optimum is one; the support-sharp floor gap d−1=s−3 is attained. Whenever some D_i≤d, an explicit proper balanced subvector exists, despite the algebraic lattice still having a cyclic quotient and the same exact positive configuration dual value d.

### Necessity and explicit obstruction

An ordinary row with h_i=1 must have D_i≥2d−h_(i+1)≥d+1 by the strict row bound. Thus a deficient row i must have special h_i=a>1 (rename the pair as needed). If its successor is the other special value b=d−a, its row congruence gives D_i≡1 mod d. Since D_i≥2, this implies D_i≥d+1, impossible for a deficient row. Consequently the successor of the deficient row is ordinary. Let j=a^(-1) mod d, chosen in {1,…,d−1}. The row congruence then gives D_i≡−j mod d; since D_i≤d, it is exactly D_i=d−j, with j≥2.

Take the fractional class j f modulo the integer lattice. Its ordinary coordinates equal (d−j)/d, its other special coordinate equals 1/d, and its deficient coordinate equals (d−1)/d. Replace just the deficient coordinate by the equivalent negative representative −1/d. Call this rational vector λ. It belongs to ℤˢ+ℤf and λ≤f coordinatewise. The deficient row of y=Aλ is exactly
~~~text
D_i (−1/d) + (d−j)/d = 0.
~~~
The preceding row is nonnegative because its positive λ coordinate is at least 1/d, its diagonal is at least two and its successor is −1/d. All other rows are positive because both their coordinates are positive. Since A≥0, y≤x. Also y is integral, balanced, nonzero and proper, by the lattice identity; its deficient row is zero while x_i>0. Thus x is not primitive. This witness works irrespective of the other diagonal values, including any further deficient rows.

### Sufficiency

Assume D_min≥d+1 and let F=max f_i=(d−1)/d. Write any balanced subvector y∈[0,x] as y=Aλ with λ∈ℤˢ+ℤf. If min λ=−t<0, its minimizing row gives max λ≥D_min t. At a maximizing row y≤x gives max λ≤F(1+1/D_min)+t/D_min. Hence t≤F/(D_min−1)<1/d. Since every λ coordinate lies in (1/d)ℤ, this contradicts negativity. Thus λ≥0.

The integral class has no nonzero feasible λ because some coordinate ≥1 would exceed the corresponding strict row bound. Class one has fractional parts f, so nonnegativity yields λ≥f, and any positive integer part exceeds x in its corresponding row. For class j with 2≤j≤d−1, the two special fractional coordinates are nonzero, sum one, and differ from their class-one pair since gcd(a,d)=1. One exceeds its f coordinate by at least 1/d. Any integer parts are nonnegative. At that row i,
~~~text
y_i−x_i = D_i(λ_i−f_i)+(λ_(i+1)−f_(i+1)) > D_i/d−1 > 0,
~~~
contradicting y≤x. Thus only zero and full x remain. This is the existing sufficient primitivity argument, generalized here to all diagonal values above d and combined with an exact necessity result.

The signed label magnitudes strictly decrease, and the largest two have sum P(D_2+1)/(D_1D_2). Since D_1,D_2≥d+1, the difference D_1D_2−d(D_2+1) is at least one, and multiplying by P/(D_1D_2)>1 yields this largest-two sum strictly below (P−1)/d≤m. All magnitudes and all nonzero differences are below m, so the projected labels are distinct and nonzero.

### Exact LP value, including the failing primitive cases

For all diagonals ≥2, the unique rational solution z of Aᵀ z=1 is strictly positive: if its minimum is −t≤0, the previous coordinate in its column equation is at least 1+D_min t, while a maximizing equation bounds the maximum by (1+t)/D_min, impossible for D_min≥2. Every nonempty nonnegative balanced vector c=Aλ has cost z·c=sum λ_i, which is a positive integer because λ∈ℤˢ+ℤf and sum f_i=d. Therefore z is a valid full primitive-atom configuration LP dual whenever the labels are distinct and nonzero; each nonnegative column A_i has price one and is primitive. The fractional cover f gives value d and z·x=d gives the matching upper bound. For any deficient instance with distinct nonzero labels, this proves L(X)=d **even though the explicit proper balanced subvector gives I(X)≥2**. Hence its floor gap is at most d−2, not the sharp gap d−1. Cyclic quotient and positive dual alone do not imply the sharp primitive residual.

## 4. Exact determinant optimum within the complementary subclass

By Theorem 2, sharp primitivity requires every D_i>d. Since each h_i is coprime to d, the minimum such D_i satisfying its congruence is d plus the unique nonzero residue of −h_(i+1) h_i^(-1) modulo d. Taking larger congruent values only increases P. These minima automatically satisfy the strict row bounds.

Put u=−a^(-1) mod d in {1,…,d−1}; then b=d−a has corresponding inverse residue d−u. If both special values exceed one, there are two arrangement types up to rotation.

- Adjacent with b followed by a: product
~~~text
P_ab = (d+u)(d+a)(d+1)(2d−1)^(d−1).
~~~
The adjacent reverse order has
~~~text
P_ba = (2d−u)(2d−a)(d+1)(2d−1)^(d−1).
~~~
- Separated by at least one ordinary coordinate on both sides: product
~~~text
P_sep = (d+u)(2d−u)(d+a)(2d−a)(2d−1)^(d−2).
~~~

These formulas follow by multiplying the minimum diagonal in each row: special→ordinary gives d+u or 2d−u, special→complement gives d+1, ordinary→special gives 2d−a or d+a, ordinary→ordinary gives 2d−1. For each t∈{1,…,d−1},
~~~text
(d+t)(2d−t) ≥ (d+1)(2d−1)
~~~
(the difference is (t−1)(d−1−t)). Hence
~~~text
(P_sep/P_ab)(P_sep/P_ba) ≥ 1,
~~~
so P_sep is no smaller than at least one adjacent arrangement, and thus no smaller than the better adjacent choice. If a or b equals one there is only one nonordinary numerator, and rotations produce the original product (2d−1)^d(d+1)^2; the adjacent formula already includes this case.

**Theorem 3.** Over all cyclic positions and all positive integer diagonals giving a primitive residual and exact sharp gap in the complementary numerator subclass, the minimum modulus is
~~~text
min_{1≤a<d, gcd(a,d)=1}
  [(d+u)(d+a)(d+1)(2d−1)^(d−1) + (−1)^(d+1)]/d,
  u = −a^(-1) mod d.
~~~
This is exactly the best of the already published complementary-pair sufficient moduli. No smaller diagonal or separated arrangement can improve it while preserving primitivity. This is a restricted optimality theorem, not global optimality among all numerator profiles, other denominators, weighted off-diagonal matrices, or arbitrary sparse finite cyclic relations.

## 5. Exact independent bounded checks

The standalone verifier uses standard-library integers and Fractions. It includes the following controls.

- Enumerate all 215,308 integer partitions of d−2 across d=2,…,42, interpreting the parts as the multiset of positive excesses h_i−1 and filling the remaining coordinates with ones. Directly test every interior bad time, then verify coprimality, disjointness and distinctness on every surviving profile. There are 271 surviving profiles in this range, all complementary-pair profiles. This is a finite negative search for other profiles, not a proof that no others exist at larger d.
- For d=2,…,20, every coprime complementary value a, and every separation k of the two special positions, compare two diagonal rules: the smallest positive diagonal satisfying the strict integral row conditions with D_i≥2, and the smallest such diagonal strictly above d. There are 3,742 matrices. Verify primitivity independently by enumerating all fractional classes and all integer parts allowed by the row box. For this verifier the same min/max argument gives −1<λ_i<2 for D_min≥2; enumerate every fractional representative plus integer part −1,0,1 and check each row exactly. All 3,742 cases agree with Theorem 2: 2,370 primitive/sharp, 1,372 nonprimitive with the explicit obstruction witness. Independently enumerate all target subvectors in the 42 smallest cases (d≤4); all agree. Check exact positive dual and cover price d in every case, including deficient controls.
- Independently minimize determinant over all cyclic separations and coprime a with D_i>d for d=2,…,60, totaling 45,331 evaluated matrices; the minimum equals Theorem 3 for every d.

**Concrete failed low-modulus control:** d=5, h=(2,1,3,1,1,1,1), D=(7,7,3,9,9,9,8), modulus 171461, labels (122472,153965,5832,170813,72,171453,1), counts x=(5,6,2,8,8,8,7). The proper balanced subvector is y=(2,4,0,6,6,6,5). This is strictly smaller than the best valid complementary modulus 385787 at d=5 and retains cyclic relation quotient, positive dual and L=5, but fails primitivity, so it cannot realize the support-sharp gap four by this residual.

The constructive path to improving the earlier sufficient moduli is therefore constrained: one must leave at least one of the proven restrictions (complementary deficit profile at denominator d, unit-off-diagonal cycle, or this precise fractional residual model). The general lower bound shows even a different profile at the same minimum denominator cannot change the leading superexponential scale within this matrix class. No unverified extension is claimed.

## Appendix: executable exact replay

Run with Python 3 standard library only. All calculations in the verifier are exact integer or rational; the full source and aggregate output follow.

~~~python
import itertools,math,json
from collections import Counter
from fractions import Fraction

def partitions(n,lo=1):
    if n==0:yield ()
    for i in range(lo,n+1):
        for p in partitions(n-i,i):yield (i,)+p

def profiles():
    stats=Counter();per=[]
    for d in range(2,43):
        B={h:sum(1<<t for t in range(1,d-1) if t*h%d>d-h) for h in range(1,d) if math.gcd(h,d)==1}
        st=Counter()
        for P in partitions(d-2):
            st['partitions']+=1
            H=tuple(v+1 for v in P)+(1,)*(d+2-len(P))
            assert sum(H)==2*d
            if any(h>=d for h in H):continue
            # Direct good-time test without assuming coprimality/disjointness.
            if any(all(t*h%d<=d-h for h in H) for t in range(1,d-1)):continue
            st['good_profiles']+=1
            assert all(h in B for h in H)
            mask=0
            for h in H:
                assert mask&B[h]==0;mask|=B[h]
            assert mask.bit_count()==d-2
            assert len(P)*(len(P)+1)//2<=d-2
            comp=len(P)<=2 # if no or one excess, profile has a=1 or d=2
            if not comp:st['noncomplementary']+=1
        stats.update(st);per.append(dict(d=d,**dict(st)))
    return dict(stats),per

def solve(A,b):
    n=len(A);M=[list(map(Fraction,row))+[Fraction(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i];v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[u-v*w for u,w in zip(M[i],M[j])]
    return [row[-1] for row in M]

def make(d,a,k,strict,extra=None):
    s=d+2;h=[a]+[1]*k+[d-a]+[1]*(d-k);D=[]
    for i,t in enumerate(h):
        u=h[(i+1)%s];r=(-u*pow(t,-1,d))%d
        lo=max(d+1 if strict else 2,(2*d-u+t-1)//t)
        D.append(lo+(r-lo)%d)
    if extra is not None:D[extra]+=d
    P=math.prod(D);N=P+(-1)**(s-1);assert N%d==0;m=N//d
    x=[D[i]+1-(D[i]*h[i]+h[(i+1)%s])//d for i in range(s)]
    assert all(0<x[i]<D[i] and (D[i]*h[i]+h[(i+1)%s])%d==0 for i in range(s))
    r=[0]*s;r[-1]=1
    for i in range(s-2,-1,-1):r[i]=(-D[i+1]*r[i+1])%m
    assert all((D[i]*r[i]+r[(i-1)%s])%m==0 for i in range(s))
    assert sum(v*w for v,w in zip(x,r))%m==0
    assert P*math.prod(h)>=math.prod(2*d-v for v in h)
    return h,D,x,r,m

def obstruction(d,h,D,x,r,m):
    i=next(i for i,v in enumerate(D) if v<=d)
    a=h[i];assert a>1 and h[(i+1)%len(h)]==1
    j=pow(a,-1,d);assert D[i]==d-j and 2<=j<d
    z=[(-j*t)%d for t in h];z[i]=-1
    y=[]
    for i,v in enumerate(D):
        q=v*z[i]+z[(i+1)%len(h)];assert q%d==0;y.append(q//d)
    assert all(0<=v<=w for v,w in zip(y,x)) and any(y) and y!=x
    assert sum(v*w for v,w in zip(y,r))%m==0
    return y

def primitive_by_lattice(d,h,D,x):
    # Independent exact bounded class enumeration. From D_min>=2 and max f<1,
    # every lambda for 0<=A lambda<=x satisfies -1<lambda_i<2.
    s=len(h)
    for j in range(d):
        g=[(-j*v)%d for v in h]
        opts=[[g[i]+d*z for z in (-1,0,1) if -d<g[i]+d*z<2*d] for i in range(s)]
        for first in opts[0]:
            def walk(i,nums):
                if i==s:
                    if not 0<=D[-1]*nums[-1]+first<=d*x[-1]:return True
                    return all(v==0 for v in nums) or nums==[d-v for v in h]
                return all(walk(i+1,nums+[q]) for q in opts[i] if 0<=D[i-1]*nums[-1]+q<=d*x[i-1])
            if not walk(1,[first]):return False
    return True

def direct_primitive(x,r,m):
    count=0
    for y in itertools.product(*(range(v+1) for v in x)):
        if sum(v*w for v,w in zip(y,r))%m==0:
            count+=1
            if count>2:return False
    return count==2

def main():
    P,per=profiles();tables=[];stats=Counter()
    for d in range(2,21):
        best=None;st=Counter();bad_example=None
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            for k in range(d+1):
                for strict in (False,True):
                    h,D,x,r,m=make(d,a,k,strict)
                    st['matrices']+=1
                    good=all(v>d for v in D)
                    assert (len(set(r))==len(r) and 0 not in r)
                    exact=primitive_by_lattice(d,h,D,x);assert exact==good;st['class_checks']+=1
                    if d<=4:
                        assert direct_primitive(x,r,m)==good;st['direct_box_checks']+=1
                    z=solve([[D[i]*int(i==j)+int(j==(i-1)%len(D)) for j in range(len(D))] for i in range(len(D))],[1]*len(D))
                    assert min(z)>0 and sum(v*w for v,w in zip(z,x))==d
                    st['dual_checks']+=1
                    if not good:
                        y=obstruction(d,h,D,x,r,m);st['obstruction_witnesses']+=1
                        if bad_example is None or m<bad_example['modulus']:bad_example=dict(h=h,D=D,x=x,r=r,modulus=m,proper_balanced=y)
                    else:
                        st['sharp_pass']+=1
                        if best is None or m<best:best=m
        expected=min(((d+(-pow(a,-1,d))%d)*(2*d-1)**(d-1)*(d+a)*(d+1)+(-1)**(d+1))//d for a in range(1,d) if math.gcd(a,d)==1)
        assert best==expected;st['optimality_checks']+=1;stats.update(st)
        tables.append(dict(d=d,best=best,**dict(st),bad_example=bad_example))
    # Broader independent determinant minimization over all cyclic positions,
    # using the minimum D>d recurrence, no repeated LP enumeration.
    product_checks=0
    for d in range(2,61):
        best=None
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            for k in range(d+1):
                h,D,x,r,m=make(d,a,k,True);product_checks+=1
                if best is None or m<best:best=m
        expected=min(((d+(-pow(a,-1,d))%d)*(2*d-1)**(d-1)*(d+a)*(d+1)+(-1)**(d+1))//d for a in range(1,d) if math.gcd(a,d)==1)
        assert best==expected
    print(json.dumps(dict(profiles=P,profile_by_d=per,matrices=dict(stats),determinant_search_checks=product_checks,determinant_search_d_max=60,by_d=tables),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "profiles": {
    "partitions": 215308,
    "good_profiles": 271
  },
  "profile_by_d": [
    {
      "d": 2,
      "partitions": 1,
      "good_profiles": 1
    },
    {
      "d": 3,
      "partitions": 1,
      "good_profiles": 1
    },
    {
      "d": 4,
      "partitions": 2,
      "good_profiles": 1
    },
    {
      "d": 5,
      "partitions": 3,
      "good_profiles": 2
    },
    {
      "d": 6,
      "partitions": 5,
      "good_profiles": 1
    },
    {
      "d": 7,
      "partitions": 7,
      "good_profiles": 3
    },
    {
      "d": 8,
      "partitions": 11,
      "good_profiles": 2
    },
    {
      "d": 9,
      "partitions": 15,
      "good_profiles": 3
    },
    {
      "d": 10,
      "partitions": 22,
      "good_profiles": 2
    },
    {
      "d": 11,
      "partitions": 30,
      "good_profiles": 5
    },
    {
      "d": 12,
      "partitions": 42,
      "good_profiles": 2
    },
    {
      "d": 13,
      "partitions": 56,
      "good_profiles": 6
    },
    {
      "d": 14,
      "partitions": 77,
      "good_profiles": 3
    },
    {
      "d": 15,
      "partitions": 101,
      "good_profiles": 4
    },
    {
      "d": 16,
      "partitions": 135,
      "good_profiles": 4
    },
    {
      "d": 17,
      "partitions": 176,
      "good_profiles": 8
    },
    {
      "d": 18,
      "partitions": 231,
      "good_profiles": 3
    },
    {
      "d": 19,
      "partitions": 297,
      "good_profiles": 9
    },
    {
      "d": 20,
      "partitions": 385,
      "good_profiles": 4
    },
    {
      "d": 21,
      "partitions": 490,
      "good_profiles": 6
    },
    {
      "d": 22,
      "partitions": 627,
      "good_profiles": 5
    },
    {
      "d": 23,
      "partitions": 792,
      "good_profiles": 11
    },
    {
      "d": 24,
      "partitions": 1002,
      "good_profiles": 4
    },
    {
      "d": 25,
      "partitions": 1255,
      "good_profiles": 10
    },
    {
      "d": 26,
      "partitions": 1575,
      "good_profiles": 6
    },
    {
      "d": 27,
      "partitions": 1958,
      "good_profiles": 9
    },
    {
      "d": 28,
      "partitions": 2436,
      "good_profiles": 6
    },
    {
      "d": 29,
      "partitions": 3010,
      "good_profiles": 14
    },
    {
      "d": 30,
      "partitions": 3718,
      "good_profiles": 4
    },
    {
      "d": 31,
      "partitions": 4565,
      "good_profiles": 15
    },
    {
      "d": 32,
      "partitions": 5604,
      "good_profiles": 8
    },
    {
      "d": 33,
      "partitions": 6842,
      "good_profiles": 10
    },
    {
      "d": 34,
      "partitions": 8349,
      "good_profiles": 8
    },
    {
      "d": 35,
      "partitions": 10143,
      "good_profiles": 12
    },
    {
      "d": 36,
      "partitions": 12310,
      "good_profiles": 6
    },
    {
      "d": 37,
      "partitions": 14883,
      "good_profiles": 18
    },
    {
      "d": 38,
      "partitions": 17977,
      "good_profiles": 9
    },
    {
      "d": 39,
      "partitions": 21637,
      "good_profiles": 12
    },
    {
      "d": 40,
      "partitions": 26015,
      "good_profiles": 8
    },
    {
      "d": 41,
      "partitions": 31185,
      "good_profiles": 20
    },
    {
      "d": 42,
      "partitions": 37338,
      "good_profiles": 6
    }
  ],
  "matrices": {
    "matrices": 3742,
    "class_checks": 3742,
    "direct_box_checks": 42,
    "dual_checks": 3742,
    "sharp_pass": 2370,
    "optimality_checks": 19,
    "obstruction_witnesses": 1372
  },
  "determinant_search_checks": 45331,
  "determinant_search_d_max": 60,
  "by_d": [
    {
      "d": 2,
      "best": 40,
      "matrices": 6,
      "class_checks": 6,
      "direct_box_checks": 6,
      "dual_checks": 6,
      "sharp_pass": 6,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 3,
      "best": 667,
      "matrices": 16,
      "class_checks": 16,
      "direct_box_checks": 16,
      "dual_checks": 16,
      "sharp_pass": 16,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 4,
      "best": 15006,
      "matrices": 20,
      "class_checks": 20,
      "direct_box_checks": 20,
      "dual_checks": 20,
      "sharp_pass": 20,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 5,
      "best": 385787,
      "matrices": 48,
      "class_checks": 48,
      "dual_checks": 48,
      "sharp_pass": 38,
      "obstruction_witnesses": 10,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          2,
          1,
          3,
          1,
          1,
          1,
          1
        ],
        "D": [
          7,
          7,
          3,
          9,
          9,
          9,
          8
        ],
        "x": [
          5,
          6,
          2,
          8,
          8,
          8,
          7
        ],
        "r": [
          122472,
          153965,
          5832,
          170813,
          72,
          171453,
          1
        ],
        "modulus": 171461,
        "proper_balanced": [
          2,
          4,
          0,
          6,
          6,
          6,
          5
        ]
      }
    },
    {
      "d": 6,
      "best": 14467748,
      "matrices": 28,
      "class_checks": 28,
      "dual_checks": 28,
      "sharp_pass": 28,
      "optimality_checks": 1,
      "bad_example": null
    },
    {
      "d": 7,
      "best": 496471783,
      "matrices": 96,
      "class_checks": 96,
      "dual_checks": 96,
      "sharp_pass": 68,
      "obstruction_witnesses": 28,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          2,
          1,
          5,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          10,
          9,
          4,
          13,
          13,
          13,
          13,
          13,
          12
        ],
        "x": [
          8,
          8,
          2,
          12,
          12,
          12,
          12,
          12,
          11
        ],
        "r": [
          160398576,
          211318759,
          4455516,
          228798091,
          26364,
          229138795,
          156,
          229140811,
          1
        ],
        "modulus": 229140823,
        "proper_balanced": [
          2,
          5,
          0,
          8,
          8,
          8,
          8,
          8,
          7
        ]
      }
    },
    {
      "d": 8,
      "best": 25949267578,
      "matrices": 72,
      "class_checks": 72,
      "dual_checks": 72,
      "sharp_pass": 54,
      "obstruction_witnesses": 18,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          3,
          1,
          5,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          5,
          11,
          3,
          15,
          15,
          15,
          15,
          15,
          15,
          13
        ],
        "x": [
          4,
          10,
          2,
          14,
          14,
          14,
          14,
          14,
          14,
          12
        ],
        "r": [
          1221644531,
          444234375,
          2906033203,
          9871875,
          3053453203,
          43875,
          3054108403,
          195,
          3054111315,
          1
        ],
        "modulus": 3054111328,
        "proper_balanced": [
          0,
          7,
          1,
          10,
          10,
          10,
          10,
          10,
          10,
          8
        ]
      }
    },
    {
      "d": 9,
      "best": 1108370348959,
      "matrices": 120,
      "class_checks": 120,
      "dual_checks": 120,
      "sharp_pass": 84,
      "obstruction_witnesses": 36,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          2,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          13,
          11,
          5,
          17,
          17,
          17,
          17,
          17,
          17,
          17,
          16
        ],
        "x": [
          11,
          10,
          2,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          15
        ],
        "r": [
          361098032240,
          488758952729,
          6565418768,
          521199845465,
          22717712,
          521584710233,
          78608,
          521586041945,
          272,
          521586046553,
          1
        ],
        "modulus": 521586046569,
        "proper_balanced": [
          2,
          6,
          0,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          9
        ]
      }
    },
    {
      "d": 10,
      "best": 59987643017116,
      "matrices": 88,
      "class_checks": 88,
      "dual_checks": 88,
      "sharp_pass": 68,
      "obstruction_witnesses": 20,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          3,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          13,
          13,
          7,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          19,
          17
        ],
        "x": [
          10,
          12,
          3,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          16
        ],
        "r": [
          7882071607328,
          2021044001879,
          33866923060058,
          15195819563,
          34154843851778,
          42093683,
          34155641416298,
          116603,
          34155643625618,
          323,
          34155643631738,
          1
        ],
        "modulus": 34155643631755,
        "proper_balanced": [
          2,
          9,
          0,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          12
        ]
      }
    },
    {
      "d": 11,
      "best": 3784816629235427,
      "matrices": 240,
      "class_checks": 240,
      "dual_checks": 240,
      "sharp_pass": 148,
      "obstruction_witnesses": 92,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          4,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          8,
          15,
          3,
          21,
          21,
          21,
          21,
          21,
          21,
          21,
          21,
          21,
          18
        ],
        "x": [
          6,
          14,
          2,
          20,
          20,
          20,
          20,
          20,
          20,
          20,
          20,
          20,
          17
        ],
        "r": [
          175463683017439,
          425012032197797,
          14297040838458,
          467222343244673,
          32419593738,
          467901610922993,
          73513818,
          467903151212513,
          166698,
          467903154705233,
          378,
          467903154713153,
          1
        ],
        "modulus": 467903154713171,
        "proper_balanced": [
          0,
          11,
          1,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          16,
          13
        ]
      }
    },
    {
      "d": 12,
      "best": 308630960750952854,
      "matrices": 104,
      "class_checks": 104,
      "dual_checks": 104,
      "sharp_pass": 78,
      "obstruction_witnesses": 26,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          7,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          7,
          17,
          5,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          23,
          19
        ],
        "x": [
          5,
          16,
          3,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          18
        ],
        "r": [
          11150635935007189,
          3935518565296655,
          38240122059465831,
          34221900567797,
          39025737863804823,
          64691683493,
          39027222959843271,
          122290517,
          39027225767208183,
          231173,
          39027225772515111,
          437,
          39027225772525143,
          1
        ],
        "modulus": 39027225772525162,
        "proper_balanced": [
          0,
          10,
          1,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          14,
          11
        ]
      }
    },
    {
      "d": 13,
      "best": 17459575946514423077,
      "matrices": 336,
      "class_checks": 336,
      "dual_checks": 336,
      "sharp_pass": 204,
      "obstruction_witnesses": 132,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          8,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          5,
          18,
          8,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          25,
          21
        ],
        "x": [
          4,
          17,
          4,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          24,
          20
        ],
        "r": [
          1663794884314903846,
          2372448260967548077,
          50067901611328125,
          2770988757793719952,
          80108642578125,
          2772988269512469952,
          128173828125,
          2772991468731219952,
          205078125,
          2772991473849969952,
          328125,
          2772991473858159952,
          525,
          2772991473858173056,
          1
        ],
        "modulus": 2772991473858173077,
        "proper_balanced": [
          0,
          7,
          1,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          8
        ]
      }
    },
    {
      "d": 14,
      "best": 1697731140889735414711,
      "matrices": 180,
      "class_checks": 180,
      "dual_checks": 180,
      "sharp_pass": 120,
      "obstruction_witnesses": 60,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          9,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          11,
          19,
          3,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          27,
          23
        ],
        "x": [
          8,
          18,
          2,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          26,
          22
        ],
        "r": [
          112442323928209055789,
          10356529835492939349,
          151156018789456471927,
          127858393030777029,
          154603459905249274783,
          175388742154701,
          154608188905408112647,
          240588123669,
          154608195392376780463,
          330024861,
          154608195401275228567,
          452709,
          154608195401287434943,
          621,
          154608195401287451687,
          1
        ],
        "modulus": 154608195401287451710,
        "proper_balanced": [
          0,
          15,
          1,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          18
        ]
      }
    },
    {
      "d": 15,
      "best": 118705897622132265964687,
      "matrices": 256,
      "class_checks": 256,
      "dual_checks": 256,
      "sharp_pass": 164,
      "obstruction_witnesses": 92,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          4,
          1,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          11,
          19,
          4,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          29,
          26
        ],
        "x": [
          9,
          18,
          2,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          25
        ],
        "r": [
          5406667289814986113457,
          13801229660843517184351,
          266776346536923656914,
          14859135862627869616941,
          317213253908351554,
          14868324108603146006781,
          377185795372594,
          14868335033984805075021,
          448496784034,
          14868335046975746405661,
          533289874,
          14868335046991193422701,
          634114,
          14868335046991211790141,
          754,
          14868335046991211811981,
          1
        ],
        "modulus": 14868335046991211812007,
        "proper_balanced": [
          0,
          14,
          1,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          22,
          19
        ]
      }
    },
    {
      "d": 16,
      "best": 9947804505667656541428602,
      "matrices": 272,
      "class_checks": 272,
      "dual_checks": 272,
      "sharp_pass": 174,
      "obstruction_witnesses": 98,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          7,
          1,
          9,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          9,
          23,
          7,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          31,
          25
        ],
        "x": [
          6,
          22,
          4,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          24
        ],
        "r": [
          380837417407963148661503,
          132465188663639356056175,
          1694844779955314260968739,
          610438657436126064775,
          1713748686766239455232739,
          635211922410120775,
          1713768357845126994456739,
          660990554016775,
          1713768378314511893040739,
          687815352775,
          1713768378335811981384739,
          715728775,
          1713768378335834145888739,
          744775,
          1713768378335834168952739,
          775,
          1713768378335834168976739,
          1
        ],
        "modulus": 1713768378335834168976764,
        "proper_balanced": [
          0,
          13,
          1,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          18,
          14
        ]
      }
    },
    {
      "d": 17,
      "best": 923602737012340727825925587,
      "matrices": 576,
      "class_checks": 576,
      "dual_checks": 576,
      "sharp_pass": 330,
      "obstruction_witnesses": 246,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          6,
          1,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          14,
          23,
          3,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          33,
          28
        ],
        "x": [
          10,
          22,
          2,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          32,
          27
        ],
        "r": [
          20435654594789645733522163,
          90331516687113651430786373,
          1678290473968231775216796,
          95315530821928400339005949,
          1541129911816558103964,
          95366341408111928072857853,
          1415178982384350876,
          95366388066134135169032189,
          1299521563254684,
          95366388108978967315126013,
          1193316403356,
          95366388109018310595333629,
          1095791004,
          95366388109018346723230973,
          1006236,
          95366388109018346756406269,
          924,
          95366388109018346756436733,
          1
        ],
        "modulus": 95366388109018346756436761,
        "proper_balanced": [
          0,
          19,
          1,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          28,
          23
        ]
      }
    },
    {
      "d": 18,
      "best": 107722319086296779844495985243,
      "matrices": 228,
      "class_checks": 228,
      "dual_checks": 228,
      "sharp_pass": 152,
      "obstruction_witnesses": 76,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          7,
          1,
          11,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          5,
          25,
          13,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          35,
          29
        ],
        "x": [
          4,
          24,
          6,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          28
        ],
        "r": [
          5310403961495114220513237847,
          1911745426138241119384765625,
          13128952563265613157484266493,
          4201638299204925537109375,
          13275889856929236839124891493,
          3429908815677490234375,
          13276009805740390817640516493,
          2799925563818359375,
          13276009903657787678031141493,
          2285653521484375,
          13276009903737720246896766493,
          1865839609375,
          13276009903737785497973391493,
          1523134375,
          13276009903737785551239576493,
          1243375,
          13276009903737785551283059093,
          1015,
          13276009903737785551283094589,
          1
        ],
        "modulus": 13276009903737785551283094618,
        "proper_balanced": [
          0,
          7,
          1,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          10,
          8
        ]
      }
    },
    {
      "d": 19,
      "best": 9778452206115595171025673432579,
      "matrices": 720,
      "class_checks": 720,
      "dual_checks": 720,
      "sharp_pass": 408,
      "obstruction_witnesses": 312,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          5,
          1,
          14,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          15,
          24,
          4,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          37,
          33
        ],
        "x": [
          12,
          23,
          2,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          36,
          32
        ],
        "r": [
          304453430849869341541123670117,
          1081443957497973390265866369895,
          15064102047259160128336848261,
          1141293227793840864289258712986,
          11003726842409905133920269,
          1141700068288987262943939873202,
          8037784399130683078101,
          1141700365469772614586492598666,
          5871281518722193629,
          1141700365686851347494923973922,
          4288737413237541,
          1141700365687009914867391783546,
          3132751945389,
          1141700365687010030694544791442,
          2288350581,
          1141700365687010030779151915626,
          1671549,
          1141700365687010030779213717762,
          1221,
          1141700365687010030779213762906,
          1
        ],
        "modulus": 1141700365687010030779213762939,
        "proper_balanced": [
          0,
          19,
          1,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          30,
          26
        ]
      }
    },
    {
      "d": 20,
      "best": 1354124539518012644368922078658565,
      "matrices": 336,
      "class_checks": 336,
      "dual_checks": 336,
      "sharp_pass": 210,
      "obstruction_witnesses": 126,
      "optimality_checks": 1,
      "bad_example": {
        "h": [
          7,
          1,
          13,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1
        ],
        "D": [
          17,
          27,
          3,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          39,
          33
        ],
        "x": [
          12,
          26,
          2,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          38,
          32
        ],
        "r": [
          81519203047907115714517048213559,
          4313185346450111942567039588019,
          97549875252213365101057878682363,
          36864832020941127714248201607,
          98986658448926968027356782950123,
          24237233412847552737835767,
          98987603079562545675566052446683,
          15935064702726859130727,
          98987603700621477679279536516043,
          10476702631641590487,
          98987603701029800448512747222203,
          6888035918239047,
          98987603701030068905297252949163,
          4528623220407,
          98987603701030069081797440000923,
          2977398567,
          98987603701030069081913482201483,
          1957527,
          98987603701030069081913558494843,
          1287,
          98987603701030069081913558545003,
          1
        ],
        "modulus": 98987603701030069081913558545036,
        "proper_balanced": [
          0,
          23,
          1,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          34,
          28
        ]
      }
    }
  ]
}
~~~

---

## Source: [star-core-sharp-gap-modulus-compression.md](star-core-sharp-gap-modulus-compression.md)

Source blob: `2b54f56a4eae4b6c5b09cc2eb3ed15f930b2b95c`.

# Star-core relation topology compresses sharp-support cyclic gap moduli

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact alternative sparse relation construction. No smallest-modulus, optimal topology, or external priority claim.

## Main theorem

Let d≥4, s=d+2, and let k≥1 with k+1<d. Choose positive integers c_1,...,c_k<d such that:
- the leaf diagonal values D_i=d+c_i are pairwise coprime;
- gcd(c_i,d)=1 for every i;
- \(\sum_{i=1}^{k}c_i/(d+c_i)+1/(d+1)<1\).

Then there is an explicit cyclic modulus m and primitive balanced multiset X on exactly s distinct nonzero support residues, with
\[
I(X)=1,\qquad L(X)=d=s-2.
\]
Thus the additive floor gap is d−1=s−3, attaining the sharp support bound.

The relation matrix uses k leaves attached to a hub, together with one directed core path returning through the hub. Relative to the previous purely cyclic bidiagonal sharp-support construction, suitable leaves substantially reduce the determinant and hence the sufficient cyclic modulus. There are explicit infinite families with modulus ratio tending to zero, and along infinitely many support sizes a subexponential improvement factor exp(−Ω(√d/log d)). This does not establish polynomial or exponential sufficient modulus growth, nor an asymptotic optimum. Scaled periodic gap formulas for this new topology are not asserted.

## 1. Star-core matrix and target

There are d+1 ordinary coordinates and one hub h. Let ℓ=d+1−k≥3 of the ordinary coordinates form a core path v_1,...,v_ℓ, and the remaining k ordinary coordinates be leaves u_1,...,u_k. Put E=k+1<d.

Construct the square nonnegative integer matrix A by specifying each row as follows:
- each core row v_j for j<ℓ has diagonal 2d−1 and a 1 in column v_{j+1};
- the last core row v_ℓ has diagonal d+1 and a 1 in column h;
- leaf row u_i has diagonal d+c_i and entry c_i in column h;
- hub row h has diagonal d+E and entries 1 in column v_1 and in each leaf column.

All other entries are zero. The matrix is strictly row-diagonally dominant. Write D_i for a row's diagonal and C_i for its total off-diagonal mass. Its row gap D_i−C_i is 2d−2 on internal core rows, and d on all other rows. Our constraints give
\[
D_i<2(D_i-C_i)\quad\text{in every row}.
\]
Indeed this is clear for ordinary core and last core rows; for leaves it follows from c_i<d and for the hub from E<d.

Let f have value (d−1)/d on every ordinary coordinate and 1/d on the hub. Its minimal denominator is d and its sum is d. The target x=Af has positive integer counts:
- 2d−2 on internal core rows;
- d on the last core row;
- d+c_i−1 on leaf u_i;
- E+1 on the hub.
Every count is strictly smaller than its row diagonal.

## 2. Determinant and exact cyclic quotient

Put
\[
P_c=(2d-1)^{\ell-1}(d+1),\qquad P_l=\prod_{i=1}^k(d+c_i).
\]
The ordinary-coordinate block consists of independent leaf diagonals and the upper bidiagonal core. Eliminating that block, its core inverse entry from first to last is (−1)^{ℓ−1}/P_c. The hub Schur complement therefore gives
\[
\det A=P_lP_c\left(d+E-\sum_{i=1}^k\frac{c_i}{d+c_i}\right)+(-1)^\ell P_l.
\]
This is positive (also implied by the positive row gaps and the displayed Schur expression). Set m=det(A)/d, which is an integer because Af=x is integral and f has minimal denominator d.

We prove that Z^s/AZ^s is cyclic. For any prime p, solve Aλ=0 over the field with p elements. The core row equations recursively determine all core coordinates and λ_h from λ_{v_1}. Specifically λ_h=(−1)^\ell P_c λ_{v_1} in that field. Each leaf equation is
\[
(d+c_i)\lambda_{u_i}+c_i\lambda_h=0.
\]
Since the leaf diagonals are pairwise coprime, at most one is zero modulo p. If none is zero, every leaf is determined by λ_h, leaving at most one free parameter before the hub row. If one exceptional leaf is zero, its c_i is nonzero modulo p because gcd(c_i,d+c_i)=1. Thus λ_h=0, all other leaves vanish, and the hub equation λ_{v_1}+λ_{u_i}=0 determines the exceptional leaf from the first core coordinate. Again the nullity is at most one.

Hence the matrix has rank at least s−1 modulo every prime. By Smith normal form, this implies at most one nontrivial invariant factor: otherwise a prime dividing the penultimate invariant factor would divide both it and the final invariant factor and give nullity at least two. Thus the quotient Z^s/AZ^s is cyclic of order det A.

The element x=Af has order exactly d in that quotient, since A is nonsingular and t f is integral precisely when d divides t. Therefore the further quotient by x is cyclic of order m. Let r:Z^s→Z/mZ be a surjective homomorphism with kernel
\[
\Lambda=AZ^s+\mathbb Zx.
\]
This is the desired congruence lattice. It is explicit in an algorithmic sense: one may compute Smith normal form of A, use the last transformed row to identify the cyclic quotient of order det A, and reduce its values modulo m. This kills the unique subgroup of order d generated by x.

The target counts x define a balanced multiset on the residues r(e_i), where e_i are the coordinate basis vectors. We initially regard these as indexed coordinates. Distinctness of the support after projection will be proved below.

## 3. Exact primitive residual

Suppose y is an integer vector satisfying 0≤y≤x and y∈Λ. Write λ=A^{-1}y. The lattice identity gives λ∈Z^s+Zf. Its fractional class is j∈{0,...,d−1}; denote the fractional vector by g_j, with g_0=0 and, for 1≤j<d, ordinary coordinates 1−j/d and hub coordinate j/d. Write λ=g_j+z with integral z. Let b=Ag_j, so y=b+Az.

For class zero, b=0. For other classes the b-counts are:
- internal core: 2d−2j;
- last core: d+1−j;
- leaf u_i: d+c_i−j;
- hub: E+j.
All are positive integers strictly below the row diagonal. Moreover x_i−b_i is strictly below D_i−C_i in every row: it is 2(j−1) on internal core, j−1 on last core and leaves, and 1−j on the hub.

First show that every coordinate of z lies in {−1,0,1}. If M=max_i|z_i|≥2, choose a maximizing index. If its z_i is positive, (Az)_i≥(D_i−C_i)M>D_i, exceeding x_i−b_i. If negative, (Az)_i≤−(D_i−C_i)M<−D_i, violating y_i≥0 because b_i<D_i. This excludes M≥2.

For class zero, any negative coordinate z_i=−1 then gives y_i=(Az)_i≤−D_i+C_i<0. Thus z is nonnegative; any positive coordinate gives y_i≥D_i>x_i. Therefore z=0, y=0.

For j≥1, any positive coordinate z_i=1 gives (Az)_i≥D_i−C_i>x_i−b_i, impossible. Thus z is nonpositive. Any negative coordinate now gives y_i≤b_i−D_i<0, also impossible. Hence z=0 and y=b. When j=1 this is x. When j≥2 its hub count E+j exceeds x_h=E+1, contradiction.

It follows that the only integer congruence vectors in the coordinate box [0,x] are 0 and x. Consequently the projected multiset X is primitive: every projected submultiset can be realized by selecting counts within the indexed coordinates, and modular balance is exactly membership in Λ. Hence I(X)=1.

## 4. Positive dual, exact LP and distinct support

Solve A^T y=1 via the scalar hub variable t=y_h. The leaf equations give
\[
y_{u_i}=(1-t)/(d+c_i).
\]
The first core coordinate is y_{v_1}=(1-t)/(2d−1); successive core prices satisfy y_{v_j}=(1−y_{v_{j-1}})/D_{v_j}. For t∈[0,1], ordinary prices are nonnegative and less than one; the last core price is positive and at most 1/(d+1).

The hub equation is the continuous affine equation
\[
(d+E)t+\sum_i c_i y_{u_i}+y_{v_\ell}=1.
\]
At t=0 the left side is strictly less than one by the assumed leaf-sum bound. At t=1 it exceeds one because d+E>1 and all other terms are nonnegative. Thus a solution has 0<t<1. Every ordinary coordinate is then strictly positive by its recurrence. This gives a positive rational price vector y.

The columns of A are balanced nonempty indexed multisets, and f gives a fractional cover of x with objective d. If needed, splitting a column into primitive balanced groups can only increase this feasible lower value after projection. We therefore have L(X)≥d. Since I(X)=1, the projected support gap is at least d−1=s−3. The previously proved universal support bound is max(0,s'−3) for s' distinct nonzero residues. It follows that the projected support must have s'≥s. There are only s indexed coordinates, so all their projected residues are nonzero and distinct. This justifies using coordinate prices as actual residue prices, without presupposing injectivity.

For every nonempty balanced supported multiset b=Aλ, membership in Λ implies λ∈Z^s+Zf, and hence ∑λ_i is an integer because ∑f_i=d. Its price is y·b=1^Tλ, a strictly positive integer by nonnegativity of b and positivity of y. Thus every atom costs at least one, and y is a feasible full configuration-LP dual. The columns A_i each cost one and so are themselves primitive (a nontrivial balanced partition would have cost at least two). The cover f has value d and the dual cost of x=Af is d. Hence L(X)=d exactly and the sharp gap is d−1.

This argument uses the established universal support bound only for distinctness after projection. It does not use a conjectural characterization of all cyclic gaps.

## 5. Explicit modulus savings

The earlier purely cyclic bidiagonal sharp-support family has modulus
\[
m_{old}=\frac{(2d-1)^d(d+1)^2+(-1)^{d+1}}d.
\]
The new sufficient modulus is det A/d. Its leading product ratio to the old determinant is bounded by
\[
\frac{d+E}{d+1}\prod_{i=1}^k\frac{d+c_i}{2d-1},
\]
up to the determinant's displayed correction of magnitude P_l and the old determinant's unit correction. This follows directly from P_c=(2d−1)^{d−k}(d+1).

### Elementary explicit sequence

For any k≥3 let L=k!, d=L³, and c_i=1+iL for i=1,...,k. The offsets satisfy c_i<d and E=k+1<d. They are coprime to d because each is 1 modulo L. Differences of distinct leaf diagonals are (i−j)L, all of whose prime factors divide L; the leaf diagonals themselves are 1 modulo L. Hence the leaf diagonals are pairwise coprime.

Also
\[
\sum_i\frac{c_i}{d+c_i}<\frac{\sum_i c_i}d
=\frac{k}{L^3}+\frac{k(k+1)}{2L^2}=o(1).
\]
For k≥3 the expression is already less than 1/2, so the required dual positivity condition holds. For example at k=3 it is 3/216+12/72<1/2; both terms decrease thereafter since L grows factorially.

As k→∞, we have E/d→0, ∑c_i/d→0, and k/d→0. Therefore the product ratio satisfies
\[
\frac{d+E}{d+1}\prod_i\frac{d+c_i}{2d-1}
=(1+o(1))2^{-k}.
\]
The determinant corrections are negligible relative to this ratio because the core product P_c grows without bound (and the old product is huge). Indeed the exact ratio equals the displayed leading ratio times a factor tending to one, since the Schur correction Σc_i/(d+c_i)=o(1) against d+E and the extra determinant correction is at most 1/P_c in relative Schur units. Hence
\[
m_{new}/m_{old}=(1+o(1))2^{-k}\longrightarrow0.
\]
This is an explicit unbounded improvement factor for sharp support gaps without any prime-distribution assumption.

### Optional denser leaf choice via the prime number theorem

The classical prime number theorem implies that the interval [N,2N] contains Ω(N/log N) primes. Partition this interval into O(√N) consecutive disjoint windows of length at most ⌈√N⌉. For arbitrarily large N (indeed all sufficiently large N), some window with initial integer d has Ω(√N/log N) primes greater than d within its length. Discarding a boundary prime if necessary does not alter the asymptotic count.

Take k=Θ(√N/log N) such primes as the leaf diagonals d+c_i, with 1≤c_i≤⌈√N⌉. They are pairwise coprime, and gcd(c_i,d)=gcd(d+c_i,d)=1 because the prime d+c_i>d. Also E<d, c_i<d and Σc_i/d=O(1/log N). Thus the same determinant comparison yields
\[
m_{new}/m_{old}\le\exp(-\Omega(\sqrt d/\log d))
\]
along infinitely many d. This is a subexponential saving factor compared with the original superexponential sufficient modulus; it does not change its leading d log d scale or match the polynomial necessary bound.

## 6. Exact small example and independent replay

For d=4,k=1,c_1=1, the core has length four, and the resulting modulus is 12435 rather than the earlier 15006. One explicit congruence row modulo 12435 is
\[
(7105,11420,145,12406,12434,5)
\]
in coordinate order (core, leaf, hub); the target counts are (6,6,6,4,4,3). The following standard-library verifier reconstructs the matrix, independently finds a surjective congruence row from an adjugate row, checks exact dual and cover, exhaustively checks every target submultiset for this small example, and verifies the second explicit example d=8,k=2,c=(3,5). It also checks the scalar arithmetic conditions and determinant-ratio inequality for several elementary factorial choices without constructing enormous matrices.

```python
from fractions import Fraction as F
from math import prod,gcd,factorial
from functools import reduce
from itertools import product
def solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[i],M[j]=M[j],M[i];v=M[j][j]
        M[j]=[a/v for a in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]
def mat(d,c):
    k=len(c);s=d+2;l=d+1-k;E=k+1
    A=[[0]*s for _ in range(s)]
    for j in range(l-1):A[j][j]=2*d-1;A[j][j+1]=1
    A[l-1][l-1]=d+1;A[l-1][-1]=1
    for i,v in enumerate(c):A[l+i][l+i]=d+v;A[l+i][-1]=v
    A[-1][-1]=d+E;A[-1][0]=1
    for i in range(k):A[-1][l+i]=1
    Pc=(2*d-1)**(l-1)*(d+1);Pl=prod(d+v for v in c)
    det=F(Pl*Pc)*(d+E-sum(F(v,d+v) for v in c))+(-1)**l*Pl
    assert det.denominator==1 and int(det)%d==0
    return A,int(det),l
for d,c in ((4,[1]),(8,[3,5])):
    A,N,l=mat(d,c);s=d+2;m=N//d
    f=[F(d-1,d)]*(s-1)+[F(1,d)]
    x=[sum(a*b for a,b in zip(row,f)) for row in A]
    assert all(a.denominator==1 for a in x)
    x=tuple(map(int,x))
    T=list(zip(*A));price=solve(T,[1]*s)
    assert min(price)>0 and sum(a*b for a,b in zip(price,x))==d
    for j in range(s):
        z=solve(T,[int(i==j) for i in range(s)])
        assert all((v*N).denominator==1 for v in z)
        r=[int(v*N)%m for v in z]
        if reduce(gcd,[m]+r)==1:break
    else:raise AssertionError("need a primitive adjugate combination")
    assert len(set(r))==s and 0 not in r
    assert all(sum(r[i]*A[i][j] for i in range(s))%m==0 for j in range(s))
    assert sum(a*b for a,b in zip(r,x))%m==0
    old=((2*d-1)**d*(d+1)**2+(-1)**(d+1))//d
    assert m<old
    if d==4:
        z=[b for b in product(*(range(a+1) for a in x))
           if sum(a*v for a,v in zip(r,b))%m==0]
        assert set(z)=={(0,)*s,x}
        assert m==12435 and x==(6,6,6,4,4,3)
    print(d,m,old,r)
for k in range(3,9):
    L=factorial(k);d=L**3;c=[1+i*L for i in range(1,k+1)]
    assert k+1<d and max(c)<d
    assert all(gcd(v,d)==1 for v in c)
    assert all(gcd(d+a,d+b)==1 for i,a in enumerate(c) for b in c[:i])
    assert sum(F(v,d+v) for v in c)+F(1,d+1)<1
    ratio=F(d+k+1,d+1)*prod(F(d+v,2*d-1) for v in c)
    assert ratio<1
print("exact small witnesses and factorial leaf conditions passed")
```

---

## Source: [r8-positive37-one-zero-seventeen-midpoint-valuations.md](r8-positive37-one-zero-seventeen-midpoint-valuations.md)

Source blob: `6bd297c25a82bae9a9a3f735775394d077434ab7`.

# At least seventeen midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact low-projection tensor rigidity, pole aggregates, two-dimensional residue geometry and finite-field elimination; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eleven-midpoint necessary condition](r8-positive37-one-zero-eleven-midpoint-valuations.md) · [Sixteen-midpoint structural leap](r8-positive37-one-zero-sixteen-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v above seven, e=v(7) in integer normalization, at least seventeen defects have valuation exactly e/2. This excludes exactly sixteen midpoint defects and advances the previously established bound of sixteen. The result requires neither sign balance nor a residue-degree restriction and does not resolve unrestricted positive rank 37.

## 1. Local setup and size alternatives

Use the established one-zero reduction and preceding local notation. There are 36 unit vectors with ordinary Gram G of rank at most seven, signed defects rho_i, weights alpha_i=(35+rho_i²)^(-1), scaled defects t_i=rho_i/sqrt(7) and b_i=7alpha_i=(5+t_i²)^(-1). Work in a finite local extension containing required radicals and Gram entries, with residue field k of characteristic seven. Let l,m,h count low, middle, high according to negative, zero, positive valuation of t_i. For middle nodes write u_i for their nonzero t_i residue. A midpoint is singular when u_i²=2, making b_i a pole; otherwise it is nonsingular with integral b_i. The exact scalar and ordinary Gram mass and defect identities are

    sum b_i=7,    sum t_i b_i=0,
    G b=0,       G diag(t)b=0.

As before scale the low rows/columns by delta_i=1/sqrt(t_i), leaving other nodes unchanged, and reduce the integral matrix to a residue Gram R of rank at most seven. The low block S has zero diagonal, distinct squared entries 6, and zero low-high entries. Low-middle pairing squares are 6u_i. Distinct middle/high pairings satisfy P(c_ij)=−2u_i u_j with P(c)=2c²+2c−1 and high u_i=0. In particular high pairings are (-1±eta)/2 with eta²=3 and eta not in F_7. Midpoint coordinate vectors have norm one.

The refined low bound, high feature rank bound, and high Frobenius rank bound of the preceding papers are

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1 for r_L>0,
    with upper bound 26 for r_L=7, and l<=1 for r_L=0;
    h <= r_H(r_H+3)/2,  h−[h≡3 (mod 7)] <= 2 r_H,
    r_L+r_H<=7,  r_H>=2 if h>=2.

For m=16 and l+h=20, the exact finite table yields only (l,h)=(20,0),(19,1), each with minimum r_L=6. The standalone verifier checks the table. If h=1, r_L=7 is impossible by orthogonality to a high unit vector, so r_L=6. If h=0 and r_L=7, the full-low classification of the sixteen-midpoint paper requires m divisible by seven, contradiction. Thus r_L=6 also when h=0.

For h=0 with ambient residue rank exactly six (low span full), that same arithmetic classification applies without change: choose a basis of the full low coordinate span, Gram sqrt(6) times a matrix over F_7, and normalized midpoint vectors have coordinates over F_7. Their norms give u_i=1/(sqrt(6)r_i), r_i in F_7*, so u_i² is nonsquare, all midpoint weights are integral, Frobenius signs split into orthogonal groups, and the scalar/defect vector equations force one type u_i²=5 and count divisible by seven. The proof in the linked paper uses full low span, not the ambient dimension seven specifically; all residue pairing and moment steps are dimension independent. So this rank-six full-low case is excluded as well.

We may now work in a nondegenerate rank-seven bilinear representation of R, in which the low coordinate span L has dimension six and is nondegenerate. Indeed its Gram rank six and span dimension cannot be seven: a full seven-dimensional span in a nondegenerate seven-dimensional space would have rank seven. Its one-dimensional perpendicular has a unit basis vector H after a finite field extension (if a high node exists, take that node as H). Every midpoint residue coordinate vector X_i decomposes as y_i+c_i H with y_i in L.

## 2. Rigidity of normalized low-projection tensors

The low isotropic coordinate tensors lie in the trace-zero hyperplane of Sym²(L), of dimension 20 (the induced tensor space has dimension 21). This hyperplane is nondegenerate because the trace tensor g_L has squared norm six, nonzero in k. The low tensors' Gram is 6(J−I), nonsingular for both l=20 and l=19 since neither is 1 modulo seven. They span a nondegenerate space W of dimension l. Define normalized midpoint low tensors

    Y_i=y_i⊗y_i/u_i.

Their pairings with every low tensor are 6. They are nonzero because all low-middle squared pairings are 6u_i!=0. Thus all differences Y_i−Y_j lie in W^perp, which contains the rank-six trace tensor g_L.

If l=20, this perpendicular is the trace tensor line, so every difference vanishes: a nonzero difference has matrix rank at most two, not six. Hence all Y_i coincide, and all y_i have a common normalized projective direction.

If l=19, W^perp has dimension two. The span of the differences cannot have dimension two, since it would contain g_L as a combination of two rank-at-most-two differences, contradicting rank six. Thus all Y_i lie on an affine line or coincide. Distinct Y_i correspond to distinct projective y directions, because proportional Y_i must equal one another by their nonzero fixed low-tensor pairing. Any three distinct projective rank-one squares are independent: a full-support dependence gives a coordinate matrix X with X diag(a_i) X^T=0 for three nonzero coefficients, forcing rank at most one by total isotropy in a nonsingular three-dimensional bilinear space. Hence at most two projective classes occur, with independent direction vectors if both occur.

In either case, for each class choose a representative V with y_i=±sqrt(u_i)V. The low Gram is sqrt(6) times a matrix over F_7; in a chosen six-low-vector basis the normalized V coordinates are in F_7, because their pairings with low vectors are ±sqrt(6). Its norm is sqrt(6) r with r in F_7 (possibly zero if there is no high node).

## 3. Exact low-row pole separation and the local correction

This subsection records the low-row identities used in both branches. Multiply each exact Gram mass/defect equation on a low row j by delta_j, so the matrix on that row is the scaled Gram with low-column coefficients b_i/delta_i and t_i b_i/delta_i. These coefficients have positive valuation on low columns: respectively −3v(t_i)/2 and −v(t_i)/2. Thus their contributions vanish in residue. For any singular residue sign u, choose a root t_0²=−5 with residue u (allowing finite field extensions). The exact identity

    t_i b_i=t_0 b_i+1/(t_i+t_0)

holds for nodes of that residue sign; its correction is integral. With ±t_0 for the two signs, the scalar equations make each singular-sign scalar aggregate integral (nonsingular, high and low scalar contributions are integral). The two scaled low-row equations likewise make each singular-sign weighted pairing sum integral: their sum is integral by mass and their difference times the unit t_0 by defect, since the scaled entries and the corrections are integral.

For a chosen singular sign and one low pairing sign, let R_i=9 delta_j G_ji+delta_j and choose R_0²=10/t_j−18t_0 with matching residue root. The identity R_i²=10/t_j−18t_i follows from the Gram formula. Both R_i,R_0 are units, with equal nonzero residues, so

    b_i(R_i−R_0)/9=−2/[(t_i+t_0)(R_i+R_0)].

It is integral. If c is the common reduced scaled pairing, then R_0 reduces to 9c=2c and c²=6u, while u²=2. Thus the correction reduces to −1/(4u c)=c. For nodes with a common residue coordinate low projection (so all pairings on each low row coincide), if a group's scalar pole aggregate is integral with residue B_s and count n_s, its mass and defect pairing contributions reduce to

    (B_s+n_s)c,    u(B_s+3n_s)c.

This follows first by summing the displayed correction and then using t_i b_i=t_0 b_i+1/(t_i+t_0), with 1/(2u²)=1/4=2 in k. The weighted pairing of any subgroup of the given singular residue sign sharing a pairing sign is therefore its scalar aggregate times a unit coefficient with that pairing residue, plus an integral correction, even before integrality of the subgroup aggregate is known. On a low row distinguishing two geometries of one residue sign, the separate sign-weighted pairing sum is integral and the total sign scalar aggregate is integral. The two subgroup coefficients have distinct residues, hence unit difference; solving the two scalar combinations makes each subgroup aggregate integral. This reasoning works even when both singular residue signs split simultaneously, since their weighted pairing sums were separated using the defect equation. All identities are exact in the local field; no restriction to prime-field residue points is used.

## 4. Mixed branch l=19,h=1 is impossible

Here H is the high residue vector. Each midpoint high pairing is c_i=(-1+s_i eta)/2, s_i=±1. In a fixed projective low class choose V as in Section 2. The unit norm gives

    u_i <V,V>=1−c_i²=s_i eta/2.

Thus <V,V>!=0 and u_i=s_i u_0 for a fixed u_0=eta/(2<V,V>) in F_7*: indeed <V,V>=sqrt(6)r with r in F_7*, while eta/sqrt(6) belongs to F_7 because both roots are anti-fixed by Frobenius (or their quotient has square 3/6=4).

Within the same high sign, low projections can differ only by orientation ±. Opposite orientations would give their ordinary mutual pairing 2c_i²−1=1−s_i eta, whose P-value has a nonzero eta coefficient (P(1−s_i eta)=2+s_i eta), impossible since u_i u_j is in F_7. Hence a given high sign in a class uses one coordinate residue vector; if repeated, P(1)=−2u_0² forces u_0²=2. If both high signs occur in one class, the two low projections have ratio a with a²=−1. Their ordinary pairing is c_+c_-+a eta/2=−1/2+a eta/2, which equals 2 or 4 because (a eta)²=4. Thus P(c)=4 forces u_0²=2 as well. Consequently a nonsingular projective class can only be a singleton, while every nontrivial class is entirely singular.

For a singular class fix the plus high-sign low projection y_+ and let low projections in its minus high-sign group equal y_-=a y_+, a²=−1. If one sign group is empty use the corresponding formal vector (and zero count/aggregate). The class residue signs are u_0 and −u_0. Its two sign subgroup scalar aggregates are integral separately: within either singular residue sign there are at most two projective low classes, each giving just one low residue projection at that sign. If two occur they are distinct and a full low-span row distinguishes them, permitting the separation argument of Section 3. If only one occurs the sign total is already integral. Denote the subgroup scalar residues by B_+,B_- and counts by n_+,n_-.

On low rows the high pairing is zero; low columns vanish. Each class contributes a coefficient in its own low projective direction to the mass and defect equations, and these directions (at most two) are independent. A nonsingular singleton would give nonzero mass coefficient, so such a class is impossible. Thus all 16 midpoint nodes are singular. For each class the two zero coefficients, by Section 3, are

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+−a(B_-+3n_-)=0.

Solving gives B_+=−2n_++a n_-, B_-=a^(-1)n_+−2n_-, and hence

    B_++B_-=−2(n_++n_-)+a(n_-−n_+).

Here a^(-1)=−a and a lies in the one-dimensional anti-fixed subspace of F_49 over F_7 because a²=−1. The scalar mass equation in residue has high contribution 1/5, low contributions zero, and the above singular aggregates. Taking its prime-field component gives 1/5−2m=0 in F_7. With m=16 this is 3−32 !=0 modulo seven. Contradiction. Thus l=19,h=1 is excluded.

## 5. Low-only branch l=20,h=0: two-dimensional midpoint geometry

By Section 2 all midpoint low tensors coincide, so all midpoint coordinate vectors lie in a plane E=span(V,H) with V!=0 in the low span and H perpendicular of norm one. First consider <V,V>=0. Then the metric on E is rank one: midpoint vectors have H component ±1 by unit norm, and every mutual pairing is +1 within a sign or −1 across signs. A dominant H-coordinate sign has at least eight of the sixteen nodes. Its pair products u_i u_j are all 2 (P(1)=3), hence all these u_i equal a singular root u. The opposite-sign nodes, if any, have common residue u'=4/u since P(−1)=−1, giving (u')²=1. At most one can occur because two within the opposite H-sign would require squared residue 2. Let n=16−r be the dominant singular count and r<=1 the opposite nonsingular count. Nonsingular b residue is 1/(5+1)=6. The singular scalar aggregate B_s is integral; mass gives B_s=−6r=r in k. Reducing the scalar defect equation and dividing by u gives

    B_s + n/4 + (u'/u)6r = r+2(16−r)+5r =32+4r=0,

impossible for r=0,1. Thus the plane E is nondegenerate, dimension two.

Within this nondegenerate plane, each midpoint feature (X,X⊗X,u) has dimension 2+3+1=6 and pairings given by the full scaled residue kernel: linear metric, quadratic induced form minus one-half trace-product, and scalar u_i u_j. Its off-diagonal entries vanish and the diagonal is 5+u_i². The quadratic part's radical is exactly the trace tensor because its rank-two trace eigenvalue 1−2/2 is zero, while the trace-free part is nondegenerate. Thus the full quotient has dimension five and is nondegenerate. Nonsingular midpoint features span a nondegenerate subspace of dimension equal to their number. There must be singular nodes because 16 exceeds five; each singular feature has nonzero image in the quotient (its nonzero linear coordinate cannot belong to the purely quadratic radical). It is isotropic and perpendicular to all nonsingular features. A nondegenerate perpendicular containing a nonzero isotropic vector has dimension at least two. Hence there are at most three nonsingular midpoint nodes, and at least thirteen singular ones.

For same-residue singular nodes, P(c)=3 gives c=1 or 5. In a nondegenerate plane, distinct unit vectors cannot have inner product 1: their difference would be isotropic and perpendicular to a unit vector, in a nondegenerate dimension-one space. Thus distinct same-sign residue vectors have pairing 5. Three such distinct vectors would have Gram with diagonal one and off-diagonal 5, whose determinant is nonzero in F_7; impossible in a plane. There are at most two geometries per singular sign. If one sign has two distinct coordinate vectors A,B, with pairing 5, no point of the opposite singular sign is possible. Indeed opposite pairings with both A,B would be among 2 and 4 (P(c)=4); the unit norm inferred from the inverse two-by-two Gram [[1,5],[5,1]] is respectively 6,6,6,3 for the four possibilities (2,2),(2,4),(4,2),(4,4), never one. This finite check is replayed below.

## 6. Two distinct singular geometries exclude all nonsingular midpoints

Consider any two linearly independent singular residue vectors A,B. If their residues are opposite signs, their pairing c is 2 or 4. If the same sign and they are distinct, c=5. In either case they are independent (c!=±1). Write the low projection of B as a times the low projection of A. The common normalized low tensor gives a²=−1 for opposite singular signs, and a=±1 for the same sign. Suppose a nonsingular midpoint X=x A+y B existed in the plane. Its normalized low tensor gives the ratio of its defect residue w to the singular residue u at A as

    r=w/u=(x+a y)^2,    r!=0,±1.

Its norm requires x²+2cxy+y²=1, and its pairings with A,B are p=x+c y and q=c x+y. Since u²=2, the exact residue relations give

    P(p)=3r,   P(q)=−3r in the opposite-sign case,
    P(p)=P(q)=3r in the same-sign case.

We show these equations are inconsistent over every extension of F_7 by exact polynomial ideal calculation. In the opposite-sign case set c=2 or 4 and adjoin a²+1=0; in the same-sign case set c=5 and a=±1. In each case impose the norm equation and the two P equations, and adjoin a saturation variable T satisfying T*r*(r²−1)=1. The lexicographic Gröbner basis over F_7 is [1] for each of the four cases, as independently verified by the standalone script. Thus every allowable specialization, including a in a non-prime-field extension, is impossible. There are no nonsingular nodes if there are two distinct singular geometries.

If both singular signs occur, each sign must consist of coinciding geometry by Section 5; the two geometries are independent and hence no nonsingular midpoint survives. All sixteen nodes are then singular. Their separate scalar sign aggregates B_+,B_- are integral. Their low projections are related by a with a²=−1. Applying the low mass and defect residue equations from Section 3 in their common low direction gives, as in Section 4,

    B_++B_-=−2(n_++n_-)+a(n_-−n_+).

But scalar mass requires B_++B_-=0, and the prime-field component is −2*16 !=0, contradiction. If only one singular sign occurs and it has two distinct geometries, there are again no nonsingular midpoints. Scalar mass gives its aggregate B=0 and scalar defect gives B+16/4=0, impossible. The remaining case is one singular sign and a single singular coordinate geometry A.

## 7. One singular geometry with up to three nonsingular nodes

Let u be the common singular residue, and n_s the number of singular nodes, all with identical geometry A. For a nonsingular midpoint write z for the ratio of its low projection to the low projection of A. Then z!=0, its residue is w=u z², and nonsingularity gives z^4!=1. Its b residue is

    b=1/[2(z^4−1)]

since u²=2 and 5=−2. Let B denote the integral scalar singular aggregate residue. The scalar mass and defect equations give

    B+sum b=0,   B+n_s/4+sum z² b=0.

On low rows the common nonzero pairing with A scales the nonsingular pairings by z. The low pole correction of Section 3 yields the two further equations

    B+n_s+sum z b=0,   B+3 n_s+sum z³ b=0.

Subtracting these four equations and using b=1/[2(z^4−1)] leads to the rational necessary conditions

    sum 1/(z²+1) = sum z/(z²+1) = −4 n_s,
    sum 1/[(z+1)(z²+1)] = −2 n_s.

For example scalar defect minus scalar mass gives sum (z²−1)b=−n_s/4, and low defect minus scalar defect and low mass minus scalar mass both give sums −n_s. Their difference reduces, after cancelling allowed denominators, to sum (z−1)/(z²+1)=0. The last displayed condition is the low mass minus scalar mass. All denominators are nonzero by nonsingularity.

The nonsingular count is 0,1,2 or3 by Section 5. If zero, the scalar defect equation already gives 16/4=0, contradiction. If one, equality of the first two sums forces z=1, excluded. If two, n_s=14 is zero in k, so the first two sums vanish; the two nonzero coefficients 1/(z_i²+1) must be negatives and the z-weighted sum then forces z_1=z_2, contradicting their cancelling coefficients. If three, n_s=13 and the three sums in order are 4,4,2. We clear their denominators and adjoin one saturation variable T with T*product_i z_i(z_i^4−1)=1. The exact lexicographic Gröbner basis of this ideal over F_7 is [1] as replayed below. Thus no solution exists over any residue extension. All cases are excluded, completing the theorem.

## 8. Exact reproduction and scope

The following standalone verifier checks the integer size cases, residue arithmetic, pole coefficients, two-dimensional unit-norm table, and all five saturated polynomial inconsistencies with exact Gröbner reduction over F_7. The polynomial certificates [1] imply inconsistency over **all extension fields**, not merely prime-field samples; in particular the opposite-sign geometries explicitly include the variable a with a²=−1. The proof of the geometric and local coefficient reductions is symbolic. No floating-point approximation or unrestricted rank claim is made. Larger midpoint counts remain open in this work.

```python
from fractions import Fraction as F
from itertools import product
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1-int(r==7)

cases=[]
for h in range(21):
    l=20-h
    rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h and 2*r>=h-int(h%7==3) and (h<2 or r>=2))
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(20,0,6,0),(19,1,6,1)]
assert mod7(F(-1,4*6*2))==1
assert mod7(F(1,5)-2*16)!=0 and (-2*16)%7!=0
assert all((32+4*r)%7!=0 for r in (0,1))
assert 2+2+1==5 and 5-2==3
# Pairing norm for a possible opposite-sign unit vector against two
# same-sign distinct unit vectors of mutual pairing 5.
vals=[mod7(F(p*p-10*p*q+q*q,1-25)) for p,q in product((2,4),repeat=2)]
assert vals==[6,6,6,3]
assert ((1-5)**2*(1+2*5))%7!=0
# Non-prime-field coefficients and opposite high-sign low correction.
z=S.symbols('z');P=lambda x:2*x*x+2*x-1
for sgn in (-1,1):
    expr=P(1-sgn*z)-(2+sgn*z)
    assert S.rem(S.Poly(expr,z,modulus=7),S.Poly(z*z-3,z,modulus=7)).is_zero
assert [P(c)%7 for c in (2,4)]==[4,4]
print('Sixteen-midpoint size cases:',cases)
print('Opposite singular norm table:',vals)
x,y,a,T=S.symbols('x y a T')
for c in (2,4):
    p=x+c*y;q=c*x+y;r=(x+a*y)**2
    eqs=[a*a+1,x*x+2*c*x*y+y*y-1,P(p)-3*r,P(q)+3*r,T*r*(r*r-1)-1]
    G=S.groebner(eqs,T,x,y,a,modulus=7)
    assert list(G)==[1]
    print('Opposite singular basis pairing',c,'saturated Groebner basis:',list(G))
for av in (-1,1):
    c=5;p=x+c*y;q=c*x+y;r=(x+av*y)**2
    eqs=[x*x+2*c*x*y+y*y-1,P(p)-3*r,P(q)-3*r,T*r*(r*r-1)-1]
    G=S.groebner(eqs,T,x,y,modulus=7)
    assert list(G)==[1]
    print('Same-sign singular basis ratio',av,'saturated Groebner basis:',list(G))
assert mod7(-4*13)==4 and mod7(-2*13)==2
w=S.symbols('w');zs=[x,y,w]
# Only denominators z+1 and z²+1 occur in this simplified system.
# Saturate the stronger actual nonsingularity conditions z(z⁴−1) != 0.
eqs=[sum(1/(v*v+1) for v in zs)-4,
     sum(v/(v*v+1) for v in zs)-4,
     sum(1/((v+1)*(v*v+1)) for v in zs)-2,
     T*S.prod(v*(v**4-1) for v in zs)-1]
polys=[S.fraction(S.cancel(f))[0] for f in eqs]
G=S.groebner(polys,T,x,y,w,modulus=7)
assert list(G)==[1]
print('Three nonsingular projections, saturated Groebner basis:',list(G))
print('Exactly sixteen midpoint defects excluded.')

```

Exact output:

```text
Sixteen-midpoint size cases: [(20, 0, 6, 0), (19, 1, 6, 1)]
Opposite singular norm table: [6, 6, 6, 3]
Opposite singular basis pairing 2 saturated Groebner basis: [1]
Opposite singular basis pairing 4 saturated Groebner basis: [1]
Same-sign singular basis ratio -1 saturated Groebner basis: [1]
Same-sign singular basis ratio 1 saturated Groebner basis: [1]
Three nonsingular projections, saturated Groebner basis: [1]
Exactly sixteen midpoint defects excluded.
```

---

## Source: [two-path-forest-sharp-gap.md](two-path-forest-sharp-gap.md)

Source blob: `d01290b49d7181154632c6418df62cf09bccb0dd`.

# Two-path relation forests give smaller sharp-support cyclic moduli

**Group 13 collective research credit — constructive bridge working note.** Exact new sufficient family within directed unit-weight path forests, with a restricted determinant optimum. This follows the sharp-support hierarchy, complementary-pair refinement, and cyclic-quotient/diagonal-obstruction notes. No global modulus optimality or external priority claim. No live optimizer or archived factor data.

## 1. Main result

For d≥2 and support s=d+2, let a be coprime to d with 1≤a≤d−1 and u=−a^(-1) mod d, taken in {1,…,d−1}. For d≥3 there is an explicit primitive balanced multiset on s distinct nonzero cyclic residues with
~~~text
m = d (d+a)(d+1)(d+u) (2d−1)^(d−3),
I(X)=1,  L(X)=d,  floor L(X)−I(X)=d−1=s−3.
~~~
For d=2 the construction gives modulus 18, the previously known modulus for support-four gap one. Every d≥3 instance is strictly smaller than the corresponding published complementary-profile cyclic bidiagonal modulus
~~~text
m_old = [(d+a)(d+1)(d+u)(2d−1)^(d−1) + (−1)^(d+1)] / d.
~~~
The ratio tends to 1/4 as d grows. In particular d=3,4,5 give moduli 240, 4900, 119070 versus the earlier complementary minima 667, 15006, 385787. These are improvements over that specific preceding family, not statements of the smallest known or possible modulus across other topologies.

The key is to replace the closed cyclic relation graph by **two directed paths, one a singleton**. Their unaugmented quotient is not cyclic; adjoining the fractional target relation makes it cyclic. The previous obstruction theorem permits this because exactly two path components require a single additional relation to remove the shared prime-field defect.

## 2. Explicit forest and residue labels

For s=d+2, d≥3, use the complementary deficit profile
~~~text
h = (1 | 1, d−a, a, 1,...,1)
~~~
with d−2 trailing ones on the right. The bar separates one singleton row from one path of length s−1 rows. Set f_i=1−h_i/d, so every coordinate lies in (0,1), has exact denominator d, and the sum is d. Give the singleton diagonal d, and the main path diagonals
~~~text
D = (d | d+a, d+1, d+u, (2d−1) repeated d−3 times, d).
~~~
The relation matrix A is block diagonal: singleton [d], and upper bidiagonal path with the displayed diagonal weights and ones above them **without wraparound**. On a nonterminal row (Aλ)_i=D_i λ_i+λ_(i+1); on each terminal it is D_i λ_i. In the singleton and main terminal D_i=d; all other D_i>d. The row integrality congruences hold: ordinary→special d−a has D=d+a, special d−a→a has D=d+1, special a→ordinary has D=d+u, ordinary→ordinary has D=2d−1; terminals have D=d. Thus x=A f has positive integer coordinates strictly smaller than D_i, because on a nonterminal row D_i h_i+h_(i+1) is a positive multiple of d at least 2d, while terminal x_i=d−h_i. For d=2 use the all-one deficit profile and diagonals (2 | 3,3,2), giving the same properties.

The main path product is m, and det A=d m. The main block itself has cyclic quotient of order m: label its last row r_s=1 and recurse r_j=−D_(j+1)r_(j+1) along the path, so all columns except the first main column annihilate exactly and the latter has signed dot product ε m, with ε=(−1)^(s−2). The main path's first fractional coordinate is (d−1)/d. Its contribution to r·x is ε m(d−1)/d. Give the singleton label r_1=−ε m/d, so its contribution x_1 r_1=(d−1)r_1 cancels that main contribution exactly. The singleton column d r_1 is zero modulo m, and all main columns are also balanced.

The labels are distinct and nonzero modulo m. The signed magnitudes on the main path strictly decrease, with largest m/D_first < m/d, since D_first>d. Every main signed value is nonzero and any difference of two has magnitude less than 2m/d≤m. The singleton signed label has magnitude exactly m/d, so also differs from every main signed value by a nonzero magnitude less than m. Because r_s=1, the residue map is surjective.

The lattice Aℤˢ has index d m. Since A is invertible and x=A f, the order of x modulo Aℤˢ is exactly d, the denominator of f. Thus the augmented lattice Aℤˢ+ℤx has index m. Both A and x are annihilated by the surjective residue map to Z/m, whose kernel has the same index; therefore
~~~text
Λ = A Z^s + Z x = {b : r·b ≡ 0 mod m}.
~~~
All future balanced vectors b=Aλ satisfy λ∈ℤˢ+ℤf. This is a lattice equality, not just containment.

## 3. Primitivity and exact positive dual

The following argument applies to any one or two disjoint directed unit paths with a complementary profile and all nonterminal D_i>d, terminal D_i positive multiples of d, and positive integral x=A f with x_i<D_i, provided the exact cyclic residue lattice exists and labels are distinct and nonzero.

Let y be a balanced submultiset of x, and write y=Aλ with λ∈ℤˢ+ℤf. On every terminal row 0≤λ_i≤f_i<1 since its row has only the diagonal. Suppose some nonterminal coordinate is the minimum λ_i=−t<0. Then t≥1/d. The nonnegative row equation implies λ_(i+1)≥D_min t>1, where D_min is the minimum **nonterminal** diagonal (>d). The maximum of λ cannot be a terminal, since all terminal values are below 1. At a maximizing nonterminal row, the upper box bound y≤x and successor lower bound −t give, for F=max f_i=(d−1)/d,
~~~text
max λ ≤ F(1+1/D_min) + t/D_min.
~~~
Combining max λ≥D_min t with this inequality yields t≤F/(D_min−1)<1/d, contradiction. Thus λ≥0 everywhere.

An integral-class nonzero λ has some entry at least one and then y_i≥D_i>x_i. In class one, all nonnegative λ≥f and any positive integer part violates the corresponding upper row bound, so y=x. For another nonzero class j (2≤j≤d−1), the two complementary special fractional coordinates sum one and differ from their class-one pair, because gcd(a,d)=1. Therefore one has fractional value exceeding its f coordinate by at least 1/d. If this coordinate is terminal, the diagonal equation immediately gives y_i>x_i. Otherwise the row has D_i>d and successor difference λ_(i+1)−f_(i+1)>−1, so y_i−x_i> D_i/d−1>0. Contradiction. Only y=0 and y=x remain, hence I(X)=1.

For the dual z satisfying Aᵀz=1, each path starts at z_first=1/D_first; propagate z_i=(1−z_(i−1))/D_i along the path. All D_i≥2, so induction gives 0<z_i<1. For any nonempty balanced nonnegative vector b=Aλ its price is z·b=sum λ_i, a positive integer since λ∈ℤˢ+ℤf and sum f_i=d. Thus z is a feasible dual for the entire primitive-atom configuration LP. Each column A_i costs one and is a primitive nonempty balanced multiset (a proper balanced decomposition would cost at least two). The fractional cover f of x has total d and the dual cost is d. Consequently L(X)=d exactly and the sharp support gap d−1 follows.

## 4. Exact scaled periodic gaps

For fractional class j∈{1,…,d−1}, let g_j be the vector of coordinate fractional parts of j f. Its complementary special pair sums one, and its d ordinary entries are 1−j/d, so sum g_j=d+1−j. If b=A(g_j+z') is nonnegative with z' integral, a negative coordinate z'_i=−k cannot be terminal, because terminal λ_i must be nonnegative. At a negative nonterminal, row nonnegativity forces
~~~text
z'_(i+1) ≥ D_i(k−(g_j)_i)−(g_j)_(i+1)
          ≥ (d+1)(k−1)+2/d,
~~~
whose ceiling is at least k. Distinct negative indices have distinct positive successors on disjoint paths. Pairing them gives sum z'_i≥0. Hence any atom of nonzero class j has dual price at least d+1−j, while class-zero atoms cost at least one.

For integer scale t, L(tX)=td by scaling the exact dual and cover. A partition into atoms with classes j_l has sum of classes congruent to t modulo d and total deficiency td−number of atoms at least sum of (d−j_l) over nonzero classes. If r=t mod d is nonzero, this integer sum is at least d−r. Extracting the column atoms with multiplicities floor(t f_i) leaves the integral nonnegative balanced remainder A g_r, which contributes at least one atom/group. This gives the matching number td−(d−r). If r=0, all t f_i are integral and the cover itself partitions into td column atoms. Therefore
~~~text
L(tX)=td,
I(tX)=td                 if r=0,
I(tX)=td−(d−r)            if 1≤r<d.
~~~
The exact period d−1,d−2,…,1,0 is preserved.

The modulus ratio to the previous complementary closed-cycle family is strictly smaller: write P_old=(d+a)(d+1)(d+u)(2d−1)^(d−1). The new m is d P_old/(2d−1)^2 while the old is (P_old±1)/d. For d≥3, P_old[(2d−1)^2−d²]>(2d−1)^2, proving strict improvement even when the determinant sign is negative. Their ratio tends to 1/4 uniformly because d²/(2d−1)^2→1/4 and the ±1 correction vanishes.

## 5. Exact restricted determinant optimum: one or two directed path components

We now prove that the new family is best within the unit-weight directed-path-forest version of the complementary-profile model. Assumptions: positive s-coordinate residual with numerator profile h containing a,d−a and d ones; every column has a diagonal witness entry and at most one unit off-diagonal on a predecessor row in its path; disjoint directed simple path blocks (singletons allowed); cyclic quotient after adjoining the one relation x=A f; and primitivity on distinct nonzero labels. We do not consider branching trees, directed graph cycles in the forest, multiple off-diagonal weights, other profiles or larger denominators.

First, positivity and primitivity force x_i<D_i: a nonzero balanced column would otherwise fit entirely under x, because its possible other entry is one and all coordinates of x are positive. It is proper since x has all s≥4 distinct support coordinates. Thus D_i≥2. Every terminal row has D_i f_i integral; since every f_i has denominator d, terminal diagonal D_i is a multiple of d.

**Necessity of large nonterminal diagonals.** The previous cyclic obstruction extends unchanged to a path interior: if a nonterminal D_i≤d, its numerator h_i must be special >1, and its successor ordinary (the row integrality and x_i<D_i exclude the complementary special successor). Let j=h_i^(-1) mod d. Then D_i=d−j. In class j f, choose λ_i=−1/d while its ordinary successor is (d−j)/d and the other special coordinate is 1/d; all other coordinates are their nonnegative fractional parts. Then λ≤f, the deficient row y_i=0, and the preceding row if present is nonnegative since its positive diagonal contribution is at least 2/d and the successor contributes −1/d. All other rows positive. Thus y=Aλ is a nonempty proper integer balanced subvector by the lattice identity, contradicting primitivity. It follows that all nonterminal diagonals must exceed d.

**At most two paths.** Each path block has cyclic quotient of order N_i equal to its diagonal product; its unit recurrence gives a surjective residue label. Each N_i is divisible by d because its terminal diagonal is. The restriction of x to each block has exact order d in that cyclic quotient since all its coordinates f_i have least denominator d. If there are k blocks, for every prime p|d the raw quotient has mod-p dimension k; adjoining a single relation reduces that dimension by at most one. A cyclic final quotient requires k≤2.

For two path blocks in particular the final quotient is cyclic iff gcd(N_1,N_2)=d. Indeed an element of order d in Z/N_i is (N_i/d) times a unit modulo d. At a prime shared by the two indices, the mod-p dimension before augmentation is two; the added relation reduces it to one iff at least one of these two element components is nonzero modulo p. If p does not divide d, both are zero. If p divides d, one is nonzero exactly when at least one index has p-adic valuation equal to that of d. These conditions on all common primes are precisely gcd(N_1,N_2)=d. The singleton [d] attains it automatically.

**Product lower bound and equality.** Complete the k=1 or k=2 path blocks into a single cyclic order by joining terminals to the first row of the next block. For every row in that completed cycle, choose its minimal integer diagonal greater than d satisfying the integral row congruence, as in the previous complementary determinant theorem. Let the resulting product be P_c; every such minimal diagonal is at most 2d−1. The original path forest has nonterminal diagonals at least these minimal diagonal values, because successors are unchanged; each terminal diagonal is at least d. Thus its product satisfies
~~~text
det A ≥ d^k P_c / (2d−1)^k.
~~~
Let P_min be the minimum cyclic product in the complementary subclass; the prior theorem proved it is attained by adjacent complementary deficits and equals min_a (d+a)(d+1)(d+u)(2d−1)^(d−1). Then m=det A/d has lower bound P_min/(2d−1) for k=1 and d P_min/(2d−1)^2 for k=2. The latter is smaller. Our explicit singleton-plus-path construction reconnects to the optimal adjacent cyclic order by restoring precisely two ordinary→ordinary diagonals of value 2d−1, replacing them by terminal d. For d≥3 there are enough ordinary positions; for d=2 every diagonal in the completed cycle is 3. It meets the lower bound with equality, has cyclic quotient after x, distinct labels, primitive residual and dual value d as already proved. Consequently the displayed family optimized over a is the exact modulus minimum **within this disjoint unit-path-forest model**. ∎

This is not a global optimum claim. Branching forests, non-unit edge weights and other fractional profiles can have different determinant tradeoffs.

## 6. Independent exact replay

The standard-library verifier reconstructs the explicit forest for every d=2,…,30 and every unit a mod d. It checks exact integrality, distinct residue labels, balanced columns and x, positive dual, rational objective, and independently enumerates all allowed lattice fractional classes and coordinate integer parts using the box bounds (−1<λ_i<2 suffices for this test based on D_min≥2). It also checks the matching scaled lower construction and costs for t=1,…,3d. On smaller instances the verifier enumerates every target submultiset directly modulo m, without using the lattice-coordinate calculation.

- 277 explicit constructions / 277 exact class checks.
- 9 small instances / 1,425,936 direct submultiset vectors, only empty and full balanced in each.
- 16,800 exact period/scaled checks.
- 1,406,744 independent determinant enumerations across every placement of complementary special numerators and choice of both cuts at d=2,…,16. The unrestricted minimum over cut products and the minimum additionally meeting gcd(N_1,N_2)=d agree with the displayed construction at every d in that finite range.

Representative minima within this model:

| d | support | previous complementary cyclic modulus | new two-path modulus |
|---:|---:|---:|---:|
| 2 | 4 | 40 | 18 (known support-four modulus) |
| 3 | 5 | 667 | 240 |
| 4 | 6 | 15006 | 4900 |
| 5 | 7 | 385787 | 119070 |
| 7 | 9 | 496471783 | 143947440 |
| 10 | 12 | 59987643017116 | 16617075628010 |

All results are exact, within the specified relation model. The argument does not reduce the superexponential order of modulus growth, but establishes a uniform constant-factor improvement and an exact obstruction to further improvement by splitting more such unit paths.

## Next falsifiable question

Can a **connected rooted two-leaf Y tree** with one branching row of indegree two, still unit off-diagonal and a complementary least-denominator profile, produce a smaller modulus than the two-path optimum while preserving a cyclic quotient, positive dual, distinct labels, and primitive residual? Two source leaves are the largest count compatible with the mod-prime defect being reduced to one by one extra relation. The branching row changes its integrality inequality to include two children and can make its diagonal artificially small; the critical question is whether the resulting smaller determinant destroys primitivity, as it did in the earlier cycle tests.

Evidence required: an exact determinant comparison for all relevant branch/leaf placements, a cyclic-index certificate, distinct-residue proof and independent proper-submultiset exclusion (or an explicit universal proper-balanced witness for all undershooting branches). Next executable action: enumerate bounded Y shapes and complementary arrangements with exact triangular class recursion; isolate the lower-index cyclic cases, then derive an exact branch obstruction or explicit valid construction. This is a separate topology question, not answered by the path-forest theorem.

## Appendix: standalone exact verifier and aggregate results

Run with Python 3 standard library only. The source and recorded output follow.

~~~python
import itertools,math,json
from fractions import Fraction
from collections import Counter

def build(d,a):
    s=d+2;u=(-pow(a,-1,d))%d
    if d==2:
        h=[1,1,1,1];D=[2,3,3,2]
    else:
        h=[1,1,d-a,a]+[1]*(d-2)
        D=[d,d+a,d+1,d+u]+[2*d-1]*(d-3)+[d]
    ends={0,s-1};A=[[D[i]*int(i==j)+int(i not in ends and j==i+1) for j in range(s)] for i in range(s)]
    f=[1-Fraction(t,d) for t in h]
    x=[sum(v*w for v,w in zip(row,f)) for row in A];assert all(t.denominator==1 and t>0 for t in x)
    x=list(map(int,x));N=math.prod(D);m=N//d
    r=[0]*s;r[-1]=1
    for i in range(s-2,0,-1):r[i]=-D[i+1]*r[i+1]
    r[0]=(-1)**(s-1)*(m//d)
    assert (D[1]*r[1])==(-1)**(s-2)*m
    r=[t%m for t in r]
    assert len(set(r))==s and 0 not in r and r[-1]==1
    assert all(sum(v*w for v,w in zip(c,r))%m==0 for c in zip(*A))
    assert sum(v*w for v,w in zip(x,r))%m==0
    z=dual(D,ends)
    assert all(sum(v*w for v,w in zip(c,z))==1 for c in zip(*A))
    assert min(z)>0 and sum(v*w for v,w in zip(x,z))==d
    return h,D,x,r,m,A,f

def dual(D,ends):
    z=[]
    for i,t in enumerate(D):z.append(Fraction(1 if i==0 or i-1 in ends else 1-z[-1],t))
    return z

def class_check(d,h,D,x,ends):
    s=len(h);cnt=0
    for j in range(d):
        g=[(-j*v)%d for v in h]
        opts=[[g[i]+d*z for z in (-1,0,1) if -d<g[i]+d*z<2*d] for i in range(s)]
        def rec(i,nums):
            nonlocal cnt
            if i==s:
                cnt+=1
                assert all(v==0 for v in nums) or nums==[d-hh for hh in h]
                return
            for q in opts[i]:
                if i-1 not in ends and i and not 0<=D[i-1]*nums[-1]+q<=d*x[i-1]:continue
                if i in ends and not 0<=D[i]*q<=d*x[i]:continue
                rec(i+1,nums+[q])
        rec(0,[])
    assert cnt==2
    return cnt

def brute(x,r,m):
    count=0;good=[]
    for y in itertools.product(*(range(t+1) for t in x)):
        count+=1
        if sum(v*w for v,w in zip(y,r))%m==0:good.append(y)
    assert set(good)=={(0,)*len(x),tuple(x)}
    return count

def period(d,h,D,A,f,x,z):
    for t in range(1,3*d+1):
        q=[math.floor(t*a) for a in f];g=[t*a-b for a,b in zip(f,q)]
        B=[sum(v*w for v,w in zip(row,g)) for row in A]
        assert all(w.denominator==1 and w>=0 for w in B)
        r=t%d
        assert sum(z[i]*B[i] for i in range(len(z)))==(d+1-r if r else 0)
        assert sum(q)+int(bool(r))==t*d-(d-r if r else 0)

def search_products(d):
    s=d+2;best_cycle=None;best_two=None;best_cyclic=None;checks=0
    for a in range(1,d):
        if math.gcd(a,d)!=1:continue
        b=d-a
        for i,j in itertools.permutations(range(s),2):
            h=[1]*s;h[i]=a;h[j]=b
            D=[d+(-h[(k+1)%s]*pow(h[k],-1,d))%d for k in range(s)]
            P=math.prod(D)
            best_cycle=P if best_cycle is None else min(best_cycle,P)
            for t in range(s):
                for u in range(t+1,s):
                    # Rotate so the second terminal is last; cyclic product
                    # replacement yields the unrestricted two-path product.
                    m=d*P//(D[t]*D[u]);checks+=1
                    best_two=m if best_two is None else min(best_two,m)
                    P1=d*math.prod(D[t+1:u]);P2=d*math.prod(D[u+1:]+D[:t])
                    assert m==P1*P2//d
                    if math.gcd(P1,P2)==d:best_cyclic=m if best_cyclic is None else min(best_cyclic,m)
    assert best_two==best_cyclic==d*best_cycle//(2*d-1)**2
    return checks,best_two

def main():
    stats=Counter();examples=[]
    for d in range(2,31):
        best=None
        for a in range(1,d):
            if math.gcd(a,d)!=1:continue
            h,D,x,r,m,A,f=build(d,a);class_check(d,h,D,x,{0,d+1});z=dual(D,{0,d+1})
            stats['constructive_cases']+=1;stats['class_checks']+=1
            if d<=5:stats['direct_box_vectors']+=brute(x,r,m);stats['direct_box_cases']+=1
            period(d,h,D,A,f,x,z);stats['period_checks']+=3*d
            old=((d+(-pow(a,-1,d))%d)*(2*d-1)**(d-1)*(d+a)*(d+1)+(-1)**(d+1))//d
            assert m<old
            if best is None or m<best['m']:best=dict(d=d,a=a,m=m,previous=old,h=h,D=D,x=x,r=r)
        examples.append(best)
    # Independently exhaust all cyclic placements of special pair and both cuts.
    count=0
    for d in range(2,17):
        c,m=search_products(d);count+=c
        assert m==next(v['m'] for v in examples if v['d']==d)
    stats['determinant_enumerations']=count
    print(json.dumps(dict(stats=dict(stats),examples=examples),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "stats": {
    "constructive_cases": 277,
    "class_checks": 277,
    "direct_box_vectors": 1425936,
    "direct_box_cases": 9,
    "period_checks": 16800,
    "determinant_enumerations": 1406744
  },
  "examples": [
    {
      "d": 2,
      "a": 1,
      "m": 18,
      "previous": 40,
      "h": [
        1,
        1,
        1,
        1
      ],
      "D": [
        2,
        3,
        3,
        2
      ],
      "x": [
        1,
        2,
        2,
        1
      ],
      "r": [
        9,
        6,
        16,
        1
      ]
    },
    {
      "d": 3,
      "a": 1,
      "m": 240,
      "previous": 667,
      "h": [
        1,
        1,
        2,
        1,
        1
      ],
      "D": [
        3,
        4,
        4,
        5,
        3
      ],
      "x": [
        2,
        3,
        2,
        4,
        2
      ],
      "r": [
        80,
        180,
        15,
        237,
        1
      ]
    },
    {
      "d": 4,
      "a": 1,
      "m": 4900,
      "previous": 15006,
      "h": [
        1,
        1,
        3,
        1,
        1,
        1
      ],
      "D": [
        4,
        5,
        5,
        7,
        7,
        4
      ],
      "x": [
        3,
        4,
        2,
        6,
        6,
        3
      ],
      "r": [
        3675,
        980,
        4704,
        28,
        4896,
        1
      ]
    },
    {
      "d": 5,
      "a": 2,
      "m": 119070,
      "previous": 385787,
      "h": [
        1,
        1,
        3,
        2,
        1,
        1,
        1
      ],
      "D": [
        5,
        7,
        6,
        7,
        9,
        9,
        5
      ],
      "x": [
        4,
        6,
        3,
        5,
        8,
        8,
        4
      ],
      "r": [
        23814,
        102060,
        2835,
        118665,
        45,
        119065,
        1
      ]
    },
    {
      "d": 6,
      "a": 1,
      "m": 4304454,
      "previous": 14467748,
      "h": [
        1,
        1,
        5,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        6,
        7,
        7,
        11,
        11,
        11,
        11,
        6
      ],
      "x": [
        5,
        6,
        2,
        10,
        10,
        10,
        10,
        5
      ],
      "r": [
        3587045,
        614922,
        4216608,
        7986,
        4303728,
        66,
        4304448,
        1
      ]
    },
    {
      "d": 7,
      "a": 2,
      "m": 143947440,
      "previous": 496471783,
      "h": [
        1,
        1,
        5,
        2,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        7,
        9,
        8,
        10,
        13,
        13,
        13,
        13,
        7
      ],
      "x": [
        6,
        8,
        3,
        8,
        12,
        12,
        12,
        12,
        6
      ],
      "r": [
        20563920,
        127953280,
        1999270,
        143747513,
        15379,
        143946257,
        91,
        143947433,
        1
      ]
    },
    {
      "d": 8,
      "a": 1,
      "m": 7381125000,
      "previous": 25949267578,
      "h": [
        1,
        1,
        7,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        8,
        9,
        9,
        15,
        15,
        15,
        15,
        15,
        15,
        8
      ],
      "x": [
        7,
        8,
        2,
        14,
        14,
        14,
        14,
        14,
        14,
        7
      ],
      "r": [
        6458484375,
        820125000,
        7290000000,
        6075000,
        7380720000,
        27000,
        7381123200,
        120,
        7381124992,
        1
      ]
    },
    {
      "d": 9,
      "a": 2,
      "m": 310650513030,
      "previous": 1108370348959,
      "h": [
        1,
        1,
        7,
        2,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        9,
        11,
        10,
        13,
        17,
        17,
        17,
        17,
        17,
        17,
        9
      ],
      "x": [
        8,
        10,
        3,
        11,
        16,
        16,
        16,
        16,
        16,
        16,
        8
      ],
      "r": [
        34516723670,
        282409557300,
        2824095573,
        310433274909,
        12778713,
        310649761341,
        44217,
        310650510429,
        153,
        310650513021,
        1
      ]
    },
    {
      "d": 10,
      "a": 3,
      "m": 16617075628010,
      "previous": 59987643017116,
      "h": [
        1,
        1,
        7,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        10,
        13,
        11,
        13,
        19,
        19,
        19,
        19,
        19,
        19,
        19,
        10
      ],
      "x": [
        9,
        12,
        4,
        10,
        18,
        18,
        18,
        18,
        18,
        18,
        18,
        9
      ],
      "r": [
        14955368065209,
        1278236586770,
        16500872301940,
        8938717390,
        16616605169200,
        24760990,
        16617074324800,
        68590,
        16617075624400,
        190,
        16617075628000,
        1
      ]
    },
    {
      "d": 11,
      "a": 2,
      "m": 1038464426615616,
      "previous": 3784816629235427,
      "h": [
        1,
        1,
        9,
        2,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        11,
        13,
        12,
        16,
        21,
        21,
        21,
        21,
        21,
        21,
        21,
        21,
        11
      ],
      "x": [
        10,
        12,
        3,
        14,
        20,
        20,
        20,
        20,
        20,
        20,
        20,
        20,
        10
      ],
      "r": [
        94405856965056,
        958582547645184,
        6656823247536,
        1038048375162645,
        19811973951,
        1038463483188285,
        44925111,
        1038464424476325,
        101871,
        1038464426610765,
        231,
        1038464426615605,
        1
      ]
    },
    {
      "d": 12,
      "a": 1,
      "m": 84012964741280172,
      "previous": 308630960750952854,
      "h": [
        1,
        1,
        11,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        12,
        13,
        13,
        23,
        23,
        23,
        23,
        23,
        23,
        23,
        23,
        23,
        23,
        12
      ],
      "x": [
        11,
        12,
        2,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        22,
        11
      ],
      "r": [
        77011884346173491,
        6462535749329244,
        83515846606716384,
        21613831937556,
        84012025009456800,
        40857905364,
        84012962964849504,
        77236116,
        84012964737922080,
        146004,
        84012964741273824,
        276,
        84012964741280160,
        1
      ]
    },
    {
      "d": 13,
      "a": 3,
      "m": 4721069335937500000,
      "previous": 17459575946514423077,
      "h": [
        1,
        1,
        10,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        13,
        16,
        14,
        17,
        25,
        25,
        25,
        25,
        25,
        25,
        25,
        25,
        25,
        25,
        13
      ],
      "x": [
        12,
        15,
        4,
        14,
        24,
        24,
        24,
        24,
        24,
        24,
        24,
        24,
        24,
        24,
        12
      ],
      "r": [
        363159179687500000,
        4426002502441406250,
        21076202392578125,
        4719829559326171875,
        49591064453125,
        4721067352294921875,
        79345703125,
        4721069332763671875,
        126953125,
        4721069335932421875,
        203125,
        4721069335937491875,
        325,
        4721069335937499987,
        1
      ]
    },
    {
      "d": 14,
      "a": 3,
      "m": 456454463119873993530,
      "previous": 1697731140889735414711,
      "h": [
        1,
        1,
        11,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        14,
        17,
        15,
        23,
        27,
        27,
        27,
        27,
        27,
        27,
        27,
        27,
        27,
        27,
        27,
        14
      ],
      "x": [
        13,
        16,
        4,
        19,
        26,
        26,
        26,
        26,
        26,
        26,
        26,
        26,
        26,
        26,
        26,
        13
      ],
      "r": [
        423850572897025851135,
        26850262536463176090,
        454664445617443115124,
        77826847931777322,
        456451580644024668444,
        106758364789818,
        456454459165860482796,
        146444944842,
        456454463114450106684,
        200884698,
        456454463119866553356,
        275562,
        456454463119873983324,
        378,
        456454463119873993516,
        1
      ]
    },
    {
      "d": 15,
      "a": 2,
      "m": 31758414940522901120160,
      "previous": 118705897622132265964687,
      "h": [
        1,
        1,
        13,
        2,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        15,
        17,
        16,
        22,
        29,
        29,
        29,
        29,
        29,
        29,
        29,
        29,
        29,
        29,
        29,
        29,
        15
      ],
      "x": [
        14,
        16,
        3,
        20,
        28,
        28,
        28,
        28,
        28,
        28,
        28,
        28,
        28,
        28,
        28,
        28,
        14
      ],
      "r": [
        2117227662701526741344,
        29890272885198024583680,
        116758878457804783530,
        31753107718774819084545,
        183007646485587435,
        31758408629914401617145,
        217607189638035,
        31758414933019204925745,
        258748144635,
        31758414940513978770345,
        307667235,
        31758414940522890510945,
        365835,
        31758414940522901107545,
        435,
        31758414940522901120145,
        1
      ]
    },
    {
      "d": 16,
      "a": 3,
      "m": 2649987464569115582316048,
      "previous": 9947804505667656541428602,
      "h": [
        1,
        1,
        13,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        16,
        19,
        17,
        21,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        31,
        16
      ],
      "x": [
        15,
        18,
        4,
        18,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        30,
        15
      ],
      "r": [
        2484363248033545858421295,
        139473024451006083279792,
        2641783169013174048005472,
        390680740759120681456,
        2649974861964574965519872,
        406535630342477296,
        2649987451455062990623232,
        423033954570736,
        2649987464555469325716992,
        440201825776,
        2649987464569101382257152,
        458066416,
        2649987464569115567539712,
        476656,
        2649987464569115582300672,
        496,
        2649987464569115582316032,
        1
      ]
    },
    {
      "d": 17,
      "a": 4,
      "m": 245106695129996758807798434,
      "previous": 923602737012340727825925587,
      "h": [
        1,
        1,
        13,
        4,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        17,
        21,
        18,
        21,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        33,
        17
      ],
      "x": [
        16,
        20,
        5,
        17,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        32,
        16
      ],
      "r": [
        14418040889999809341635202,
        233434947742854056007427080,
        648430410396816822242853,
        245075817491406434197215441,
        935686017888624563121,
        245106666775875004607054097,
        859215810733355889,
        245106695103959916058302801,
        788995234833201,
        245106695129972849861288337,
        724513530609,
        245106695129996736852842961,
        665301681,
        245106695129996758787637777,
        610929,
        245106695129996758807779921,
        561,
        245106695129996758807798417,
        1
      ]
    },
    {
      "d": 18,
      "a": 5,
      "m": 28491454190987882995605468750,
      "previous": 107722319086296779844495985243,
      "h": [
        1,
        1,
        13,
        5,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        18,
        23,
        19,
        25,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        35,
        18
      ],
      "x": [
        17,
        22,
        6,
        19,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        34,
        17
      ],
      "r": [
        26908595624821889495849609375,
        1238758877869038391113281250,
        28426256355310565185546875000,
        2607913427092712402343750,
        28491379679175680346679687500,
        2128908920075683593750,
        28491454130161913850585937500,
        1737884832714843750,
        28491454190938229143242187500,
        1418681496093750,
        28491454190987842461848437500,
        1158107343750,
        28491454190987882962516687500,
        945393750,
        28491454190987882995578457500,
        771750,
        28491454190987882995605446700,
        630,
        28491454190987882995605468732,
        1
      ]
    },
    {
      "d": 19,
      "a": 3,
      "m": 2578539990071387769715316369000,
      "previous": 9778452206115595171025673432579,
      "h": [
        1,
        1,
        16,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        19,
        22,
        20,
        25,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        37,
        19
      ],
      "x": [
        18,
        21,
        4,
        22,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        36,
        18
      ],
      "r": [
        135712631056388829985016651000,
        2461333626886324689273711079500,
        5860318159253154022080264475,
        2578305577345017643554433158421,
        6335479091084490834681367,
        2578539818842223145810158674909,
        4627815260105544802543,
        2578539989946311681604355698661,
        3380434813809747847,
        2578539990071296406612240429869,
        2469273056106463,
        2578539990071387702978206744501,
        1803705665527,
        2578539990071387769666567567229,
        1317535183,
        2578539990071387769715280759941,
        962407,
        2578539990071387769715316342989,
        703,
        2578539990071387769715316368981,
        1
      ]
    },
    {
      "d": 20,
      "a": 3,
      "m": 356114277322291293719637627523620,
      "previous": 1354124539518012644368922078658565,
      "h": [
        1,
        1,
        17,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        20,
        23,
        21,
        33,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        39,
        20
      ],
      "x": [
        19,
        22,
        4,
        29,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        38,
        19
      ],
      "r": [
        338308563456176729033655746147439,
        15483229448795273639984244674940,
        355376980681872471165352663491480,
        22342322436934016796514061580,
        356113704442228808232027460496400,
        14689232371422759235051980,
        356114276945644309837002775342800,
        9657614971349611594380,
        356114277322043662566526099021200,
        6349516746449448780,
        356114277322291130911515923691600,
        4174567223175180,
        356114277322291293612597442314000,
        2744620133580,
        356114277322291293719567252648400,
        1804483980,
        356114277322291293719637581254800,
        1186380,
        356114277322291293719637627493200,
        780,
        356114277322291293719637627523600,
        1
      ]
    },
    {
      "d": 21,
      "a": 4,
      "m": 32185832969549794842212886837156300,
      "previous": 122685680775086632947301276129840681,
      "h": [
        1,
        1,
        17,
        4,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        21,
        25,
        22,
        26,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        41,
        21
      ],
      "x": [
        20,
        24,
        5,
        22,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        40,
        20
      ],
      "r": [
        1532658712835704516295851754150300,
        30898399650767803048524371363670048,
        58519696308272354258568885158466,
        32183582211999476674741403418496359,
        54896525617516279792278503901,
        32185831630610145634498745562070839,
        32657064614822296128660621,
        32185832968753281071119660102310919,
        19427165148615286215741,
        32185832969549321008916579147248599,
        11556909666041217261,
        32185832969549794560337041323955879,
        6875020622273181,
        32185832969549794842045203407344759,
        4089839751501,
        32185832969549794842212787084967239,
        2432980221,
        32185832969549794842212886777815319,
        1447341,
        32185832969549794842212886837120999,
        861,
        32185832969549794842212886837156279,
        1
      ]
    },
    {
      "d": 22,
      "a": 3,
      "m": 3984640817421823835179107905524982950,
      "previous": 15222315850026760891004484539908457592,
      "h": [
        1,
        1,
        19,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        22,
        25,
        23,
        29,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        43,
        22
      ],
      "x": [
        21,
        24,
        4,
        26,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        42,
        21
      ],
      "r": [
        3803520780266286388125512091637483725,
        159385632696872953407164316220999318,
        3977711007304568489378796413515374284,
        238958969560529165527982483089954,
        3984635260236485218221770045467236672,
        129236868339929240415350180146,
        3984640814416315269134241849354048528,
        69895548047555024562114754,
        3984640817420198357317536858442143072,
        37801810734210397275346,
        3984640817421822956067230365748302128,
        20444462268366899554,
        3984640817421823834703655294632729472,
        11057037462610546,
        3984640817421823835178850765118875728,
        5980009444354,
        3984640817421823835179107766454995872,
        3234185746,
        3984640817421823835179107905449769328,
        1749154,
        3984640817421823835179107905524942272,
        946,
        3984640817421823835179107905524982928,
        1
      ]
    },
    {
      "d": 23,
      "a": 2,
      "m": 544011748637152766554756164550781250000,
      "previous": 2082464633251860779344766036323879076087,
      "h": [
        1,
        1,
        21,
        2,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        23,
        25,
        24,
        34,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        45,
        23
      ],
      "x": [
        22,
        24,
        3,
        32,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        44,
        22
      ],
      "r": [
        23652684723354468111076354980468750000,
        522251278691666655892565917968750000000,
        906686247728587944257926940917968750,
        543985081394572513968160343170166015625,
        592605390672279702129364013671875,
        544011735468144084948540561676025390625,
        292644637369027013397216796875,
        544011748630649552391000008697509765625,
        144515870305692352294921875,
        544011748637149555090971593609619140625,
        71365861879354248046875,
        544011748637152764968848122787353515625,
        35242400928076171875,
        544011748637152766553973000085712890625,
        17403654779296875,
        544011748637152766554755777802897265625,
        8594397421875,
        544011748637152766554756164359794640625,
        4244146875,
        544011748637152766554756164550686935625,
        2095875,
        544011748637152766554756164550781203425,
        1035,
        544011748637152766554756164550781249977,
        1
      ]
    },
    {
      "d": 24,
      "a": 1,
      "m": 91673567770871997046150535355830457135000,
      "previous": 351574498621278197005115507987898402450026,
      "h": [
        1,
        1,
        23,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        24,
        25,
        25,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        47,
        24
      ],
      "x": [
        23,
        24,
        2,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        46,
        23
      ],
      "r": [
        87853835780418997169227596382670854754375,
        3666942710834879881846021414233218285400,
        91526890062438601850876694499261128403584,
        3120802307093514793060443756794228328,
        91673501370822909950091108537878184917376,
        1412767001853107647379105367493992,
        91673567740813124666297181156275023784064,
        639550476167092642543732624488,
        91673567770858389589210809980457186228096,
        289520360419688837729168232,
        91673567770871990886142866851812633110144,
        131063992946893996255848,
        91673567770871997043361939761215691257216,
        59331821162016295272,
        91673567770871997046149272976656797213824,
        26859131354466408,
        91673567770871997046150534784359577252736,
        12158954891112,
        91673567770871997046150535355571755967104,
        5504280168,
        91673567770871997046150535355830340022656,
        2491752,
        91673567770871997046150535355830457081984,
        1128,
        91673567770871997046150535355830457134976,
        1
      ]
    },
    {
      "d": 25,
      "a": 4,
      "m": 8932783514275644398826686304276913507424350,
      "previous": 34316181148441315522532598106510190930121383,
      "h": [
        1,
        1,
        21,
        4,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        25,
        29,
        26,
        31,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        49,
        25
      ],
      "x": [
        24,
        28,
        5,
        27,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        48,
        24
      ],
      "r": [
        357311340571025775953067452171076540296974,
        8624756496542001488522317811025985455444200,
        11847192989755496550168018971189540460775,
        8932401346759845834421842174632681586764325,
        7799337057113559282533258045549401225,
        8932783355105500376100986660741035026824325,
        3248370286178075502929303642461225,
        8932783514209351127680194967482437922884325,
        1352923900948802791723991521225,
        8932783514275616788134830206260755874944325,
        563483507267306452196581225,
        8932783514275644387327022890658414483004325,
        234687008441193857641225,
        8932783514275644398821896773492399347064325,
        97745526214574701225,
        8932783514275644398826684309470256067124325,
        40710339947761225,
        8932783514275644398826686303446090243184325,
        16955576821225,
        8932783514275644398826686304276567475244325,
        7061881225,
        8932783514275644398826686304276913363304325,
        2941225,
        8932783514275644398826686304276913507364325,
        1225,
        8932783514275644398826686304276913507424325,
        1
      ]
    },
    {
      "d": 26,
      "a": 5,
      "m": 1268161458262597243331800841383217876357654922,
      "previous": 4879420048729312766133156787629807243204527296,
      "h": [
        1,
        1,
        21,
        5,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        26,
        31,
        27,
        31,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        51,
        26
      ],
      "x": [
        25,
        30,
        6,
        26,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        50,
        25
      ],
      "r": [
        1219386017560189657049808501330017188805437425,
        40908434137503136881670994883329608914763062,
        1266646331072319349373220434165316779731182216,
        48875070654125611567109910254874084724926,
        1268160499927878534986475996090859937650111296,
        18790876837418535781280242312523677326,
        1268161457894148677892221708416938615327778896,
        7224481675285865352279985510389726,
        1268161458262455586828363863631212386445686496,
        2777578498764269647166468862126,
        1268161458262597188869477336201460088779834096,
        1067888696180034466423094526,
        1268161458262597243310861847340472102506221696,
        410568510642073997086926,
        1268161458262597243331792791020264110200849296,
        157850253995414839326,
        1268161458262597243331800838288114856839716896,
        60688294500351726,
        1268161458262597243331800841382027909798824496,
        23332677624126,
        1268161458262597243331800841383217418854172096,
        8970656526,
        1268161458262597243331800841383217876181759696,
        3448926,
        1268161458262597243331800841383217876357587296,
        1326,
        1268161458262597243331800841383217876357654896,
        1
      ]
    },
    {
      "d": 27,
      "a": 2,
      "m": 211641414344661908132714985453353634214865081760,
      "previous": 815501691212833058909185725841523125527511679923,
      "h": [
        1,
        1,
        25,
        2,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        27,
        29,
        28,
        40,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        53,
        27
      ],
      "x": [
        26,
        28,
        3,
        38,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        52,
        26
      ],
      "r": [
        7838570901654144745656110572346430896846854880,
        204343434539673566472966192851513853724697320320,
        260642135892440773562456878637135017505991480,
        211634898291264597113375924031387705839427431973,
        122944403722849421491724942753365574295279,
        211641412024956177512914579949109431321175000717,
        43768032653203781235929135903654529831,
        211641414343836096195862083920600254292154618933,
        15581357299111349674592074013404959,
        211641414344661614144841417314680528704034640157,
        5546941010719597605764355291351,
        211641414344661908028055721100153679389122529093,
        1974703101003772732561180239,
        211641414344661908132677726904278091333118644397,
        702991491991375127291271,
        211641414344661908132714972189363219283258906453,
        250263970093049173119,
        211641414344661908132714985448631672514996229437,
        89093616978657591,
        211641414344661908132714985453351953203223975013,
        31717200775599,
        211641414344661908132714985453353633616427331277,
        11291278311,
        211641414344661908132714985453353634214652038773,
        4019679,
        211641414344661908132714985453353634214865005917,
        1431,
        211641414344661908132714985453353634214865081733,
        1
      ]
    },
    {
      "d": 28,
      "a": 3,
      "m": 30073687631660604147841688958514928817749023437500,
      "previous": 116036868731853734116353455484065892440932137625558,
      "h": [
        1,
        1,
        25,
        3,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        28,
        31,
        29,
        37,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        55,
        28
      ],
      "x": [
        27,
        30,
        4,
        34,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        54,
        27
      ],
      "r": [
        28999627359101296856847342924282252788543701171875,
        970118955860019488640054482532739639282226562500,
        30040235253872327613750652597048282623291015625000,
        904118318602068488946928688287734985351562500,
        30073671193145720473869162650720596313476562500000,
        298882088794072227751050806045532226562500,
        30073687626226384351585830272132186889648437500000,
        98803996295561067025140762329101562500,
        30073687631658807711545406030023562622070312500000,
        32662478114235063479385375976562500,
        30073687631660603553978450517877411010742187500000,
        10797513426193409414672851562500,
        30073687631660604147645370532584139555664062500000,
        3569425926014350219726562500,
        30073687631660604147841624059861728556835937500000,
        1179975512732016601562500,
        30073687631660604147841688937060828586257812500000,
        390074549663476562500,
        30073687631660604147841688958507836553209687500000,
        128950264351562500,
        30073687631660604147841688958514926473198762500000,
        42628186562500,
        30073687631660604147841688958514928816973965500000,
        14091962500,
        30073687631660604147841688958514928817748767220000,
        4658500,
        30073687631660604147841688958514928817749023352800,
        1540,
        30073687631660604147841688958514928817749023437472,
        1
      ]
    },
    {
      "d": 29,
      "a": 4,
      "m": 4646029261645387969831278220387447981911136921876440,
      "previous": 17948809834822670052297054623113933999083571770721229,
      "h": [
        1,
        1,
        25,
        4,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        29,
        33,
        30,
        36,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        57,
        29
      ],
      "x": [
        28,
        32,
        5,
        32,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        56,
        28
      ],
      "r": [
        160207905573978895511423386909911999376246100754360,
        4505240496140982273775784940981767740035041863637760,
        4692958850146856535183109313522674729203168607956,
        4645898901677328334927523134017627907613103500526219,
        2287016983502366732545374909124110491814409653,
        4646029221522282996105546070468589927102180925132411,
        703914122346065476314365930786122035030597,
        4646029261633038599263803387469652088388573377402219,
        216655623990786542417471816185325341653,
        4646029261645384168855418732904247675388045951256411,
        66683787008552336847482861245098597,
        4646029261645387968661387220237406984586876198278219,
        20524403511404228023232644273653,
        4646029261645387969830918143132861942823010033380411,
        6317144817298931370647166597,
        4646029261645387969831278109560345924035147963154219,
        1944335123822385771205653,
        4646029261645387969831278220353336839387937171504411,
        598441096898241234597,
        4646029261645387969831278220387437482944524672030219,
        184192396706137653,
        4646029261645387969831278220387447978679691365628411,
        56692027302597,
        4646029261645387969831278220387447981910142324906219,
        17449069653,
        4646029261645387969831278220387447981911136615752411,
        5370597,
        4646029261645387969831278220387447981911136921782219,
        1653,
        4646029261645387969831278220387447981911136921876411,
        1
      ]
    },
    {
      "d": 30,
      "a": 7,
      "m": 1051445689447580349367285990537976494578405769021988130,
      "previous": 4066758272185585773497247258958551308474922757739489645,
      "h": [
        1,
        1,
        23,
        7,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
        1
      ],
      "D": [
        30,
        37,
        31,
        47,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        59,
        30
      ],
      "x": [
        29,
        36,
        8,
        37,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        58,
        29
      ],
      "r": [
        1016397499799327671055043124186710611425792243387921859,
        28417451066150820253169891636161526880497453216810490,
        1050528997477704516455893413388422896937099399563381340,
        19504084465443253433884620203268034921412116140570,
        1051445358869877545244346433171532371391373202714934900,
        5603011911934287111141804137681136145191644970,
        1051445689352614045775179429332183204109233969950943300,
        1609598365967907817047343906257149136797370,
        1051445689447553068039049246337687556546096325816279700,
        462395393843122038795559869651579757770,
        1051445689447580341530075925400314820077391029164704100,
        132834068900638333466118893895886170,
        1051445689447580349365034565641355505875590194549176500,
        38159744010525232251111431742570,
        1051445689447580349367285343762654282286333716285856900,
        10962293596818509695809086970,
        1051445689447580349367285990352174908191651367398105300,
        3149179430283972908879370,
        1051445689447580349367285990537923118655858583040481700,
        904676653342135279770,
        1051445689447580349367285990537976479244903170002746100,
        259889874559648170,
        1051445689447580349367285990537976494574000855893858500,
        74659544544570,
        1051445689447580349367285990537976494578404503605978900,
        21447728970,
        1051445689447580349367285990537976494578405768658467300,
        6161370,
        1051445689447580349367285990537976494578405769021883700,
        1770,
        1051445689447580349367285990537976494578405769021988100,
        1
      ]
    }
  ]
}
~~~

---

## Source: [g2-sparse-half-minimum-0525.md](g2-sparse-half-minimum-0525.md)

Source blob: `af8a1e050053b3dc3983081b7806321075425493`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0525

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.053 paper](g2-sparse-half-minimum-053.md). For every real vector $w$ with $w_v ≥ 21/400 = 0.0525$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.053**, whose 108,906,515-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(370/364)^{11} ≈ 1.1970$, roughly 19.7%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 525 and use the upper gates

```
U = (1631,1631,1301,1726,1301,1301,1301,1281,1301,1281,1726,1301).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 525 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,998,675. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[525,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 530, apply the prior floor-0.053 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least 8 edges have cost at least 8 × 525² = 2,205,000, at or above the strict threshold; 7 edges give only 1,929,375, so 7-edge masks remain admitted. Filtering by the actual bound retains 2,538 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 128,639,215 |
| Directly certified leaves | 47,828,005 |
| Leaves inherited from previous 0.053 theorem | 16,491,603 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,998,675 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0525.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-0525.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.053 theorem. Re-run its standalone verifier when independently checking the full proof chain.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=525,previous=530;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1631,1631,1301,1726,1301,1301,1301,1281,1301,1281,1726,1301}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==128639215&&direct==47828005&&inherited==16491603&&empty==0&&largest==1999999&&max_gate==1998675);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

