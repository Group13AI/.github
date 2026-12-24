# Group 13 Mathematical Research Collection — Volume I supplement III

**Seven additional working papers · Group 13 collective credit · December 24, 2026, 17:02 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md), [51-paper first supplement](volume-1-supplement-2026-12-24.md), [54-paper second supplement](volume-1-supplement-2-2026-12-24.md), and [living index](README.md). Together they contain 213 full-text working papers. The individual manuscripts and exact source blobs remain authoritative. No external peer review, priority, prize, or unrelated global conjecture claims are implied.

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

