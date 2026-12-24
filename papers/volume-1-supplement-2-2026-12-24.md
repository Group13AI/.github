# Group 13 Mathematical Research Collection — Volume I supplement II

**Three additional working papers · Group 13 collective credit · December 24, 2026, 14:59 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md), the [51-paper first supplement](volume-1-supplement-2026-12-24.md), and [living index](README.md). Together they contain 155 full-text working papers. This volume extends the existing chronological collection; individual manuscripts and exact source blobs remain authoritative. Working papers are not externally peer reviewed and do not imply prize awards or unrelated global conjecture solutions.

# Part V. Exact LP rounding

---

## Source: [mod17-eleven-entry-floor-equality.md](mod17-eleven-entry-floor-equality.md)

Source blob: `88ef10997fccda2278361f8f9371a7ca52ceb8a7`.

# Modulo 17 configuration-LP floor equality through eleven entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite extension; no global modulus-17 or external priority claim.

## Theorem and scope

For every balanced multiset modulo 17 of length at most eleven, the maximum integer zero-sum partition count equals the floor of the corresponding real primitive-zero-sum configuration LP optimum.

The structural six-entry result and independently certified nine-entry result establish all shorter lengths. This paper completes lengths ten and eleven by exact rational dual certificates for every remaining case.

## Reduction

An atom is a primitive nonempty zero-sum multiset. The configuration LP has nonnegative real atom coefficients, equality constraints reproducing the target multiplicities, and objective equal to the sum of coefficients. Every balanced multiset can be partitioned into atoms. The atom catalog is finite (each atom has length at most the group order, by distinct partial sums).

Remove every zero singleton and all possible distinct nonzero inverse pairs. Both optima decrease by exactly the number removed. For a pair P, take an optimal solution maximizing its coefficient; if below the minimum of its two target residue counts, two other atoms must contain those residues separately. Replace equal amounts of those atoms by the pair and an atom partition of their nonempty balanced remainder. This preserves coordinate constraints, cannot reduce objective, and increases the pair count. For integer solutions exchange one copy; for LP solutions exchange a sufficiently small positive common amount. Restricting the saturated optimum and extending arbitrary residual solutions proves exact additivity. Zero singleton extraction is forced. No self-inverse nonzero residue occurs in modulus 17.

Thus only balanced opposite-free nonzero multisets of lengths ten and eleven are new. Every usable atom has length at least three, since coordinate constraints prohibit absent residues. Consequently L(X)≤|X|/3<4. Any X with I(X)=3 is automatically floor-exact. For I(X)=1 or 2, a rational dual of cost strictly below I(X)+1 proves the desired equality.

Multiplication by any nonzero residue modulo 17 is a unit automorphism. It preserves all zero-sum partitions and LP feasible solutions, so canonical representatives of these sixteen unit actions suffice.

## Certificates and exact replay

For each remaining canonical representative X with I(X)<3, the table specifies a rational vector y on its support. The verifier checks:
- the exact integer optimum I(X), using indexed-subset dynamic programming;
- each coordinate y_r≥1/8;
- each balanced multiset of length three to seven on the support has weight at least one;
- y·X<I(X)+1.

All longer atoms automatically have weight at least one because every coordinate is at least 1/8. Thus each y is feasible for the entire primitive configuration LP, not just the enumerated short configurations. Numerical LP produced candidate rows, but no numerical solver or tolerance is used in their verification.

The replay enumerates every opposite-free target directly by choosing which of the eight inverse pairs are represented, choosing one orientation per pair, and choosing positive multiplicities summing to the required length. This is independent of the discovery enumeration, which used sorted residue prefixes and solved the final residue congruence. Integer optimality is checked by enumerating indexed subsets containing the first remaining entry and recursively partitioning their complementary masks, a separate algorithm from discovery.

## Exact results

| Reduced length | Balanced opposite-free multisets | Unit orbits | I=1 orbits | I=2 orbits | I=3 orbits | Exact dual rows |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 38,656 | 2,416 | 15 | 988 | 1,413 | 1,003 |
| 11 | 72,368 | 4,523 | 11 | 896 | 3,616 | 907 |

All 1,910 dual rows are used and checked. The largest dual costs among the stored length-ten and length-eleven certificates are 17/6 and 11/4 respectively; each row is compared against its own integer target threshold. There are no unresolved cases. This covers arbitrary balanced multisets with total length at most eleven, not merely the opposite-free representatives, by exact extraction.

The following standalone standard-library verifier embeds the complete certificate table as compressed text. The uncompressed SHA-256 is b140e50e25fbc50840f0faf0b92349bd9fcb0950267dc1f732de2c7c2b63932f.

```python
import base64,zlib,hashlib
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="b140e50e25fbc50840f0faf0b92349bd9fcb0950267dc1f732de2c7c2b63932f"
allrows={10:[],11:[]}
for line in raw.decode().splitlines():
    k=len(line.split(':')[1].split(','))
    allrows[k].append(line)
from itertools import combinations,product,combinations_with_replacement as cwr
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
m=17
def canonical(x):return min(tuple(sorted(a*r%m for r in x)) for a in range(1,m))
def compositions(n,k):
    if k==1:
        yield (n,);return
    for i in range(1,n-k+2):
        for tail in compositions(n-i,k-1):yield (i,)+tail
def reduced(n):
    # choose which opposite pairs are present and their orientation, then positive counts
    for k in range(1,9):
        for pairs in combinations(range(1,9),k):
            for signs in product((0,1),repeat=k):
                S=tuple(sorted(r if not t else m-r for r,t in zip(pairs,signs)))
                for a in compositions(n,k):
                    if sum(r*c for r,c in zip(S,a))%m:continue
                    yield tuple(r for r,c in zip(S,a) for _ in range(c))
def integer(x):
    n=len(x);M=(1<<n)-1
    sm=[0]*(M+1)
    for q in range(1,M+1):
        b=q&-q;sm[q]=(sm[q-b]+x[b.bit_length()-1])%m
    @lru_cache(None)
    def f(q):
        if not q:return 0
        assert sm[q]==0
        b=q&-q
        rest=q^b
        best=1
        s=rest
        while s:
            t=s|b
            if t!=q and sm[t]==0:best=max(best,1+f(q^t))
            if best==q.bit_count()//3:return best
            s=(s-1)&rest
        return best
    return f(M)
def score(y,S,x):return sum(a*x.count(r) for a,r in zip(y,S))
for n in (10,11):
    tab={}
    for line in allrows[n]:
        ii,xx,yy=line.split(':');x=tuple(map(int,xx.split(',')));assert x not in tab
        tab[x]=(int(ii),tuple(map(F,yy.split(','))))
    seen=set();tc=0;nc=0;hist={};maxcost=F(0)
    for x in reduced(n):
        tc+=1
        if x!=canonical(x):continue
        nc+=1;I=integer(x);hist[I]=hist.get(I,0)+1
        if I==n//3:continue
        S=tuple(sorted(set(x)));Ii,y=tab[x]
        assert Ii==I and len(y)==len(S) and min(y)>=F(1,8)
        for k in range(3,8):
            for a in cwr(S,k):
                if sum(a)%m==0:assert score(y,S,a)>=1
        cost=score(y,S,x)
        assert cost<I+1
        maxcost=max(cost,maxcost);seen.add(x)
    assert seen==set(tab)
    print(n,tc,nc,hist,len(seen),maxcost,flush=True)
```

Expected output:
```text
10 38656 2416 {2: 988, 1: 15, 3: 1413} 1003 17/6
11 72368 4523 {1: 11, 2: 896, 3: 3616} 907 11/4
```

No result on length twelve or above is asserted here.

---

## Source: [odd-modulus-six-entry-classification.md](odd-modulus-six-entry-classification.md)

Source blob: `007c2c1b100a9d9b3150ab7c21c31c911e8db435`.

# Odd cyclic moduli: complete classification of six-entry configuration-LP floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural classification; no external priority claim.

## Theorem

Let m≥3 be odd and X a balanced multiset of at most six residues in the cyclic group Z/mZ. Write I(X) for its largest integer zero-sum partition count and L(X) for the real configuration LP optimum over primitive zero-sum multisets.

Then I(X) differs from floor(L(X)) **if and only if** X has length six and there exists an element r of additive order 33 such that

\[
X=\{r,4r,16r,22r,25r,31r\}.
\]

Every such multiset has I(X)=1 and L(X)=2. In particular an odd cyclic modulus has any six-entry floor gap exactly when 33 divides m. The first odd modulus with such a six-entry obstruction is therefore 33, and its minimum floor-gap length is exactly six. This theorem does not rule out gaps of larger length at other odd moduli.

## 1. Reduction

An atom is a nonempty zero-sum multiset having no proper nonempty zero-sum submultiset. Every balanced multiset partitions into atoms by repeatedly removing minimal nonempty balanced submultisets. The configuration LP maximizes the sum of nonnegative atom coefficients subject to coordinatewise reproduction of X. Its atom list is finite, since each atom has length at most m by distinct partial sums. Its feasible region is compact because the sum of the atom lengths weighted by their coefficients is fixed.

Remove zero singletons and distinct opposite pairs. These decrease both optima by the number removed, as follows. Zero singletons occur forcibly. For a pair P={a,−a} of distinct residues, choose an optimum maximizing the pair count. If below min(x_a,x_{−a}), two distinct atoms other than P must contain a and −a separately. Replace them by P and an atom partition of their nonempty balanced remainder. This keeps or increases the number of groups and strictly increases the pair count, contradicting the choice. For the LP, exchange a common sufficiently small positive coefficient of the two atoms rather than one integer copy. All multiplicity equations are preserved and the same contradiction applies. Restricting the saturated optimum and extending arbitrary residual solutions prove exact additivity.

Because m is odd there is no nonzero self-inverse residue. Thus the reduced multiset Y has neither zero nor opposite pairs; all usable atoms have length at least three. Nonnegativity forbids use of absent residues, and summing the coordinate equations gives L(Y)≤|Y|/3. If Y is empty, both optima are zero. If nonempty of length at most five, it has 1≤I(Y)≤L(Y)<2. If length six, L(Y)≤2, and I(Y)=2 already implies floor equality.

Consequently a gap in an original multiset of at most six entries requires that it was unchanged by extraction, has exactly six entries, and is itself primitive with I=1 and L=2.

## 2. Closure under multiplication by −2

Let such a primitive X attain L=2. All positively weighted atoms must be triples, because all usable atoms have length at least three and the total length is exactly six.

A triple containing three distinct residues from the support of X would be a proper balanced submultiset. Thus each used triple has the form T_r={r,r,−2r}, which includes the pure triple {r,r,r} when 3r=0. For nonfixed r (−2r≠r), primitivity requires x_r=1 whenever T_r has positive coefficient. For fixed nonzero r (additive order three), positive coefficient requires x_r∈{1,2}, since three copies would give a proper balanced submultiset.

Write u_r for the coefficient of T_r, or zero if unused. Multiplication by −2 is invertible in every odd cyclic group. The coordinate equation at s=−2r is

\[
x_s=2u_s+u_r.
\]

This also holds at fixed points, where it reads x_s=3u_s. For nonfixed r with u_r>0, the repeated coordinate equation gives u_r≤x_r/2=1/2. If u_s=0, the displayed equation would give the positive integer x_s=u_r≤1/2, impossible. Hence u_s>0. Fixed points close automatically. The nonempty active set {r:u_r>0} is therefore a union of full cycles under multiplication by −2.

Every support residue is active as well: otherwise its positive coordinate count would have to be supplied solely by its predecessor, whose nonfixed positive coefficient is at most 1/2; a fixed predecessor would be the residue itself and would also be inactive. Thus the support consists of entire cycles. Every residue of a nontrivial cycle has multiplicity one. There is at most one nonzero fixed point in the support, since the unique order-three subgroup of a cyclic group has two opposite nonzero elements and X is opposite-free. Its multiplicity, if present, is one or two.

## 3. Possible cycle sizes and additive orders

A cycle through a nonzero element r of additive order d has length k equal to the multiplicative order of −2 modulo d. In particular d is odd, d>1, and d divides (−2)^k−1. Checking the proper divisors of k filters all possible orders d for cycles of size at most six:

| Cycle size k | Possible additive orders d |
|---:|---|
| 1 | 3 |
| 2 | none |
| 3 | 9 |
| 4 | 5, 15 |
| 5 | 11, 33 |
| 6 | 7, 21, 63 |

For example, for k=6 the candidate d divide 63; removing those whose period is one or three leaves 7, 21, 63. The table can be checked directly using modular powers. Because the total multiset length is six, the only possible cycle-size/multiplicity patterns are one six-cycle, one five-cycle with a fixed point of multiplicity one, one four-cycle with a fixed point of multiplicity two, or two three-cycles. No all-fixed pattern is possible because at most one fixed residue may occur with multiplicity at most two.

### A. One six-cycle

The six-cycle is {r,−2r,4r,−8r,16r,−32r}, with sum −21r.

- d=7: the third iterate −8r equals −r and gives an opposite pair.
- d=21: the three distinct entries r,4r,16r have sum 21r=0, contradicting primitivity.
- d=63: −21r≠0, contradicting balance.

Thus no six-cycle alone yields a primitive balanced target.

### B. Two three-cycles

Both cycles have additive order nine. In a cyclic group there is a unique subgroup of order nine when it exists, and it has exactly six elements of additive order nine. These form precisely two cycles of length three. The cycles are negatives of one another: negation commutes with multiplication by −2, and cannot preserve a three-element set of nonzero odd-order elements because its orbits are pairs. Taking both cycles therefore creates opposite pairs, impossible.

### C. One four-cycle and two copies of a fixed point

The four-cycle {r,−2r,4r,−8r} has sum −5r.

- d=5: the four-cycle itself is a proper balanced submultiset.
- d=15: if s is the fixed point, balance implies 2s=5r. Since two is invertible modulo odd m, s=10r. But the proper triple {r,4r,s} has sum 15r=0, impossible.

### D. One five-cycle and one fixed point

The five-cycle {r,−2r,4r,−8r,16r} has sum 11r.

- d=11: the five-cycle itself is a proper balanced submultiset.
- d=33: balance forces the fixed point s=−11r=22r, which has additive order three. This yields precisely
  X={r,4r,16r,22r,25r,31r}.

This proves necessity.

## 4. Exact witness and sufficiency

The map k↦kr embeds Z/33Z into Z/mZ when r has additive order 33. It preserves every zero-sum submultiset and every atom supported on its image. We can therefore verify the assertion in modulus 33 at r=1.

The six residues X={1,4,16,22,25,31} have ordinary integer sum 99. A proper nonempty balanced submultiset would have sum 33 or 66. By complements it suffices to exclude 33. The three small entries {1,4,16} have total 21, and the three large entries {22,25,31} admit at most one in such a subset. Choosing one large entry requires a small-subset sum of 11,8, or 2; the available small-subset sums are {0,1,4,5,16,17,20,21}, none of those. Hence X is primitive and I(X)=1.

For each of the five residues a in the orbit {1,31,4,25,16}, use the primitive triple T_a={a,a,−2a} with coefficient 1/3. Also use {22,22,22} with coefficient 1/3. Every orbit residue appears twice in its own triple and once in its predecessor triple, so the total count of each is one; the pure triple supplies one copy of 22. All six triples are balanced and primitive (none contains zero or an opposite pair). Their total coefficient is 2, yielding L(X)≥2. The target is opposite-free and nonzero so the length bound gives L(X)≤6/3=2. Thus L=2.

An element of additive order 33 exists in the cyclic group of modulus m exactly when 33 divides m. Necessity and sufficiency together classify all six-entry floor gaps in odd cyclic moduli.

## Exact standalone check

The following standard-library check independently verifies the cycle table and the modulus-33 witness. It is supplementary to the complete structural proof.

```python
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
table={}
for k in range(1,7):
    N=abs((-2)**k-1)
    table[k]=[d for d in range(3,N+1,2)
              if N%d==0 and all(pow(-2,j,d)!=1 for j in range(1,k))]
assert table=={1:[3],2:[],3:[9],4:[5,15],5:[11,33],6:[7,21,63]}
X=(1,4,16,22,25,31)
assert sum(X)==99
assert all(sum(s)%33 for k in range(1,6) for s in combinations(X,k))
orbit=(1,31,4,25,16)
assert tuple((-2*r)%33 for r in orbit)==orbit[1:]+orbit[:1]
atoms=[(r,r,(-2*r)%33) for r in orbit]+[(22,22,22)]
cover=Counter()
for a in atoms:
    assert sum(a)%33==0
    assert all(sum(s)%33 for k in range(1,3) for s in combinations(a,k))
    for r in a:cover[r]+=F(1,3)
assert cover==Counter(X)
assert F(len(atoms),3)==F(len(X),3)==2
print(table)
print("mod33 witness: I=1, L=2; embeds in every odd multiple of 33")
```

# Part VI. Continuous sparse-half certificates

---

## Source: [g2-sparse-half-minimum-0555.md](g2-sparse-half-minimum-0555.md)

Source blob: `d67f323b130fa0e8387ab63062ee2ac92bfd584c`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0555

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.056 paper](g2-sparse-half-minimum-056.md). For every real vector $w$ with $w_v ≥ 111/2000 = 0.0555$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.056**, whose 33,904,865-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(334/328)^{11} ≈ 1.2207$, roughly 22.1%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 555 and use the upper gates

```
U = (1579,1579,1209,1615,1209,1209,1209,1209,1209,1209,1615,1209).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 555 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,665. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[555,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 560, apply the prior floor-0.056 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least seven edges have cost at least 7 × 555² = 2,156,175, above threshold; six edges give only 1,848,150, so six-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 40,926,573 |
| Directly certified leaves | 14,497,649 |
| Leaves inherited from previous 0.056 theorem | 5,965,638 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,665 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0555.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-0555.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.056 theorem. Re-run its standalone verifier when independently checking the full proof chain.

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
const int threshold=2000000,total=10000,half=5000,base=555,previous=560;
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
 W lower,upper={1579,1579,1209,1615,1209,1209,1209,1209,1209,1209,1615,1209}; lower.fill(base);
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
 assert(nodes==40926573&&direct==14497649&&inherited==5965638&&empty==0&&largest==1999999&&max_gate==1999665);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```
