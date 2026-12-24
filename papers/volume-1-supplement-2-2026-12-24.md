# Group 13 Mathematical Research Collection — Volume I supplement II

**Forty-three additional working papers · Group 13 collective credit · December 24, 2026, 16:17 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md), the [51-paper first supplement](volume-1-supplement-2026-12-24.md), and [living index](README.md). Together they contain 195 full-text working papers. This volume extends the existing chronological collection; individual manuscripts and exact source blobs remain authoritative. Working papers are not externally peer reviewed and do not imply prize awards or unrelated global conjecture solutions.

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

# Part VII. Integral congruence certificates

---

## Source: [walsh-congruence-completion.md](walsh-congruence-completion.md)

Source blob: `1ba2c617a26d8dc6673d199931fc0db59c1ba3dc`.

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

# Part VIII. Local-field tensor obstructions

---

## Source: [r8-positive37-one-zero-seven-adic-obstruction.md](r8-positive37-one-zero-seven-adic-obstruction.md)

Source blob: `5250e3c371f41d65a8b6050f4ad84b051de72d47`.

# A seven-adic obstruction to one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact algebraic and local-field obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Balanced magnitude class bound fourteen](r8-positive37-one-zero-balanced-class-limit14.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, there is no realization in which all signed nonzero defects lie in a real number field F admitting a place above 7 with ramification index 1 and odd residue degree. In particular, there is no such realization with all signed defects rational. The result is independent of the number of distinct magnitudes and makes no assumption of sign balance. It excludes this arithmetic branch for all possible one-zero patterns. It is not an exclusion of arbitrary irrational defect magnitudes and not a resolution of unrestricted positive rank 37.

## 1. Weighted centroid identities

The established one-zero reduction supplies 36 unit vectors x_i in seven dimensions, signed nonzero defects rho_i, and weights alpha_i=(35+rho_i^2)^(-1) with sum one. For every distinct pair, their inner products c satisfy

    K(c)=(63c^2+14c−7)/2=−rho_i rho_j.

Define the feature vector in a 35-dimensional real Euclidean space by

    phi(x)=(1, sqrt(7)x, sqrt(63/2)(xx^T−I/7)),

where the final block lies in the 27-dimensional space of trace-zero symmetric 7×7 matrices with Frobenius inner product. Its Gram is K(c) because the last block has inner product (63/2)(c²−1/7). Let Phi have these feature vectors as columns and W=diag(alpha_i). Thus

    Phi^T Phi = W^(-1)−rho rho^T.

Diagonal entries agree since K(1)=35; off-diagonal entries are the given reduction. Put u=W^(1/2)rho. Then u^Tu=sum alpha_i rho_i²=36−35 sum alpha_i=1, and

    (Phi W^(1/2))^T(Phi W^(1/2))=I−uu^T.

The latter is a rank-35 orthogonal projection. The 35×36 matrix Phi W^(1/2) therefore has all 35 singular values equal to one, implying Phi W Phi^T=I. Its constant-linear off-block yields sum alpha_i x_i=0. Its null vector u gives Phi W rho=0, yielding both sum alpha_i rho_i=0 and sum alpha_i rho_i x_i=0. Equivalently, the ordinary 36×36 Gram matrix G=(x_i^T x_j) annihilates both vectors alpha=(alpha_i) and beta=(alpha_i rho_i).

## 2. Arithmetic parity partition and field trace

Let v be the specified discrete valuation of F above 7, normalized by v(7)=1. Its value group on F* is Z because the ramification index is one. Write O for the valuation ring, and k for its residue field of cardinality 7^f with f odd. The element 3 is nonsquare in F_7 and remains nonsquare in k: its quadratic character is (-1)^(1+7+...+7^(f−1))=−1.

For distinct nodes the Gram entry has the form

    G_ij=−1/9 ± sqrt(D_ij)/63,   D_ij=14(35−9rho_i rho_j).

Partition all nodes into A, where v(rho_i) is even, and B, where it is odd. For two distinct nodes in the same part, the valuation h=v(rho_i rho_j) is even. If h<=0, then v(35−9rho_i rho_j)=h (unequal valuations), so v(D_ij)=1+h is odd. A square in F cannot have odd valuation. If h>=2, then v(D_ij)=2 and D_ij/49 has residue 10=3 in k, nonsquare. Thus D_ij is nonsquare in F in either case. The equality D_ij=0 cannot occur in a same-parity pair because it would require v(rho_i rho_j)=v(35/9)=1.

Adjoin all nonzero square roots sqrt(D_ij) to F, giving a finite extension E in which every entry of G lies. The normalized trace map T=Tr_{E/F}/[E:F] is F-linear, fixes F and annihilates each sqrt(D_ij) nonsquare in F, by trace transitivity over the quadratic subextension. Let P=T(G) entrywise. It is a symmetric F-matrix; no positive semidefiniteness of P is needed. Since alpha and beta lie in F^36 and G annihilates them, so does P. In each parity block, diagonal entries remain 1 and distinct off-diagonal entries have trace −1/9. Thus

    P_AA=(10I−J)/9,     P_BB=(10I−J)/9,

with sizes appropriate to each part; the cross block can be arbitrary.

## 3. Each parity has exactly 18 nodes, equal mass and equal squared mass

For C=A or B, let W_C=sum_{i in C} alpha_i and Q_C=sum_{i in C} alpha_i². Write B_C=sum_{i in C} beta_i. The preceding feature identity gives B_A+B_B=0, regardless of individual sign balance. The two block equations P alpha=0, multiplied respectively by alpha_A^T and alpha_B^T, give equal diagonal quadratic forms by symmetry of the cross block. Therefore

    10(Q_A−Q_B)=W_A²−W_B²=W_A−W_B.

The analogous equations for beta give 10(sum_A beta_i²−sum_B beta_i²)=B_A²−B_B²=0, since the two sums are negatives of one another. Thus sum_A beta_i²=sum_B beta_i². But beta_i²=alpha_i² rho_i²=alpha_i−35alpha_i², so

    W_A−W_B=35(Q_A−Q_B).

Hence Q_A=Q_B and W_A=W_B=1/2. Since every weight is strictly below 1/35 in the actual real embedding, each parity part contains at least 18 nodes. There are exactly 36 nodes, so each contains exactly 18. In particular an empty part is impossible. This argument alone constrains all one-zero realizations over the specified fields; it does not require a bound on the largest magnitude class.

## 4. Local residues contradict equality of squared masses

All congruences below are in O modulo powers of 7O; every displayed denominator other than an explicit factor of 7 is a unit. Separate each parity part according to v(rho)>0, =0, <0. If v(rho)>0, write u=rho/7 in O and observe

    7 alpha=(5+7u²)^(-1) ≡ 1/5 − 7u²/25    (mod 49),
    49 alpha²=(5+7u²)^(-2) ≡ 1/25 − 14u²/125    (mod 49).

If v(rho)=0, alpha is a unit. If v(rho)<0, then v(alpha)=−2v(rho)>=2. Thus for each part, reducing 7W_C=7/2 modulo 7 shows that the number of positive-valuation nodes is a multiple of 7. It is at most 18, hence zero, seven or fourteen.

**Odd parity B.** There are no valuation-zero nodes. If the positive count were zero, all weights in B would have valuation at least two, contradicting W_B=1/2. Thus the count is 7j with j=1 or 2. Define U=sum_{i in B,v(rho_i)>0} (rho_i/7)^2 in O; only valuation-one nodes can contribute modulo 7. All remaining nodes have negative valuation and their contributions to 7W_B and 49Q_B vanish modulo 49. Summing the first expansion gives

    7/2 ≡ 7j/5 − 7U/25 (mod 49).

Dividing by 7 and reducing modulo 7 yields U≡25(j/5−1/2)=5j−25/2. Thus U≡3 or 1 when j=1 or 2, respectively. Summing the second expansion then gives

    49Q_B ≡ 7j/25 − 14U/125 (mod 49).

The right side is divisible by 7, so 7Q_B is integral, and

    7Q_B ≡ j/25 − 2U/125 ≡ 1 or 6 (mod 7),

respectively for j=1 or 2.

**Even parity A.** Its positive count is 7j' with j'=0,1 or 2. Every positive valuation is at least two, so u is divisible by 7 and the u² terms in the expansions vanish modulo 49. All remaining weights are integral and contribute zero to 49Q_A modulo 49. Thus

    49Q_A ≡ 7j'/25 (mod 49),   7Q_A ≡ j'/25 ≡ 0,2 or 4 (mod 7).

The residue sets {1,6} and {0,2,4} are disjoint, contradicting 7Q_A=7Q_B. This completes the obstruction.

## 5. Scope and reproduction

The proof uses local valuation and weighted moment identities, not a search over rational denominators, numerical eigenvalue tests or a limitation on the number of levels. The rational field itself satisfies the place assumption. More generally the result excludes any common real number field for the signed defects with an unramified odd-residue-degree place above 7; it makes no claim about fields failing that local condition, or nonalgebraic defects. In particular any hypothetical one-zero solution must have some nonrational signed defect, and any common real number field for the defects must have no such place above 7.

The following exact arithmetic check reproduces the final residue table and possible positive-valuation counts; the preceding proof handles all extension residue fields, without numerical computation.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

positive_counts=[n for n in range(19) if n%7==0]
assert positive_counts==[0,7,14]
squares={i*i%7 for i in range(7)}
assert squares=={0,1,2,4} and 10%7 not in squares
U=[mod7(25*(F(j,5)-F(1,2))) for j in (1,2)]
odd=[mod7(F(j,25)-F(2,125)*u) for j,u in zip((1,2),U)]
even=[mod7(F(n,7*25)) for n in positive_counts]
assert U==[3,1] and odd==[1,6] and even==[0,2,4]
assert set(odd).isdisjoint(even)
print('Positive counts:',positive_counts)
print('Odd-parity U residues:',U)
print('Squared-mass residues: odd',odd,'even',even)
print('Contradiction verified.')

```

Exact output:

```text
Positive counts: [0, 7, 14]
Odd-parity U residues: [3, 1]
Squared-mass residues: odd [1, 6] even [0, 2, 4]
Contradiction verified.
```

# Part IX. Complete six-entry existence criterion

---

## Source: [even-modulus-six-entry-existence-classification.md](even-modulus-six-entry-existence-classification.md)

Source blob: `24b95356f10c1a3954e842b7c887216d0f9b3f9a`.

# Every even modulus at least sixteen has a six-entry configuration-LP floor gap

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural family and finite small-modulus exclusions. No external priority claim.

## Theorem

For an even cyclic modulus m≥2, there exists a balanced multiset of at most six entries with integer zero-sum partition optimum I strictly below the floor of its real primitive-zero-sum configuration LP optimum L **if and only if m≥16**. In every such modulus the minimum floor-gap length is six.

Together with the companion odd-modulus classification, the existence criterion for a length-six floor gap in any cyclic modulus is therefore: even m≥16, or odd m divisible by 33. This paper classifies existence and minimum length, not every individual even-modulus witness.

## 1. Universal five-entry exclusion and reduction

An atom is a nonempty zero-sum multiset without a proper nonempty zero-sum submultiset. Every balanced multiset partitions into atoms. The LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target. Atoms are finite in number (length at most m by distinct partial sums), and the LP feasible region is compact.

Remove all zero singletons and all ordinary opposite pairs of distinct nonzero residues. This decreases both optima by precisely the number removed. To see pair saturation, choose an optimum maximizing the number or coefficient of the pair. If below the coordinatewise minimum of the two target counts, two different other atoms must contain the two residues separately. Replace them by the pair and an atom partition of their nonempty balanced remainder. This preserves feasibility, cannot decrease objective, and increases the pair coefficient, a contradiction. For the LP exchange a sufficiently small positive common amount of both atoms; for the integer partition exchange one copy.

For h=m/2, the unique nonzero self-inverse residue, a similar exchange shows an integer optimum can include all floor(x_h/2) copies of {h,h}: if below that count, two other atoms must each contain one h, and their union minus the pair has a nonempty balanced remainder. In the LP an optimum maximizing its pair coefficient uses x_h/2 copies: if fewer, a positive coefficient of an atom A other than the pair contains exactly one h. Exchange 2δ of A for δ of the pair and δ times an atom partition of 2A−{h,h}. The objective cannot decrease and the pair coefficient increases. Removing floor(x_h/2) copies from each saturated optimum, and extending any residual optimum by the removed groups, proves additivity.

The reduced target has no zero or ordinary opposite pairs, and at most one h. Its usable atoms have length at least three apart from {h,h}, whose coefficient p is at most 1/2. Thus for a length-n reduced target, summing the coordinate equations gives n≥3L−p, and L≤(n+1/2)/3. For n≤5 this is less than two. A nonempty balanced target has I≥1, while empty targets have I=L=0. Therefore all original balanced targets of total length at most five are floor-exact.

If total length is six and a gap exists, extraction cannot have removed any group, since the residual would have length at most five. The target must itself be reduced, primitive and satisfy I=1 and 2≤L≤13/6<3. Hence it suffices to classify reduced primitive six-entry targets.

## 2. Uniform witness for every m=2h with h≥8

Define the indexed multiset
\[
X_h=\{1,h+1,2h-2,3,h+3,2h-6\}.
\]
All entries are nonzero residues strictly less than 2h and distinct from h. Its ordinary sum is 6h=3m. Repeated entries are permitted; for h=9 two of the displayed entries coincide.

We show that no nonempty proper indexed submultiset is balanced. Write each displayed entry as Ah+B, where the six offsets B are 1,1,−2,3,3,−6, and the corresponding A are 0,1,2,0,1,2. For any subset, its total offset B lies in [−8,8]. If h>8, balance modulo 2h forces B=0 and A even. The only zero-offset selections are empty, full, the first three displayed entries, or the last three displayed entries: selecting neither negative offset forces an empty selection; selecting −2 alone requires both offsets 1; selecting −6 alone requires both offsets 3; selecting both negative offsets requires all four positive offsets. Each of the two proper three-entry selections has A=3, which is odd, hence is not balanced.

For h=8, the additional offset possibilities B=8 and B=−8 arise only by selecting all four positive offsets or both negative offsets, respectively. Their A values are 2 and 4, respectively, and A+B/h=3 in both cases, odd. Neither is balanced. Thus X_h is primitive for every h≥8, and I(X_h)=1.

For each r in {1,h+1,3,h+3}, let T_r={r,r,−2r} with residues reduced modulo 2h. Each T_r is balanced. Its entries belong to the support of X_h, which has no zero or opposite pairs by primitivity. Every T_r is therefore itself primitive. For r=1 and r=h+1, the last residue is 2h−2; for r=3 and r=h+3, it is 2h−6. Hence
\[
\frac12(T_1+T_{h+1}+T_3+T_{h+3})=X_h.
\]
The total LP coefficient is two. All usable atoms have length at least three (there is no h in this target), so L(X_h)≤6/3=2. The witness has I=1 and L=2 exactly.

## 3. Small even moduli: exact bounded exclusion

For m in {2,4,6,8,10,12,14}, enumerate reduced primitive six-entry targets up to multiplication by the units modulo m. This is exhaustive: unit actions preserve both optima, and the reduction above eliminates all other cases.

There are two branches.

### Branch A: h absent

All usable atoms have length≥3, so an LP value at least two requires an exact fractional cover using triples only. By primitivity, no balanced triple can fit into X. In particular every usable triple must have a repeated residue. A triple is of the form {r,r,−2r} and is uniquely determined by its repeated residue, including the pure triple when 3r=0. No three-distinct triple is usable, since it would be a proper balanced submultiset.

On the support S, form a square matrix with column r equal to the multiplicity vector of this triple if it exists entirely on S; otherwise use the dummy column e_r. Every column is strictly diagonally dominant (diagonal two or three for a triple, one for a dummy; off-diagonal sum at most one), hence the matrix is invertible. Solve the exact rational equations against X. A fractional triple cover exists exactly when all coefficients are nonnegative and all dummy coefficients vanish. Indeed any genuine cover extends with zero dummies, while any solution satisfying these conditions is a genuine triple cover. This check is valid for every even modulus, not merely the bounded range.

### Branch B: h present

An LP optimum saturates the h-pair coefficient at 1/2, as shown above. Removing that coefficient leaves an ordinary target Y of length five, with no h or ordinary opposite pairs. The target Y need not be balanced, but its real configuration LP is feasible because each individual residue can be represented by a fractional pure-order atom. For a gap it would need L(Y)≥3/2.

For every canonical primitive target of this branch in the bounded small moduli, the certificate table below provides rational prices on its ordinary support. Each coordinate is at least 1/6, every balanced multiset of length three to five has price at least one, and the price of Y is strictly below 3/2. Every longer atom automatically has price at least one. Thus the prices are feasible duals for the entire ordinary configuration LP and imply L(X)=1/2+L(Y)<2.

### Exact census

| m | Reduced primitive unit-orbit representatives | With h | Gaps |
|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 |
| 8 | 2 | 0 | 0 |
| 10 | 8 | 3 | 0 |
| 12 | 23 | 3 | 0 |
| 14 | 41 | 11 | 0 |

The following self-contained replay enumerates supports by selecting inverse pairs and their orientations, then positive multiplicities summing to the target length. It independently checks primitivity using indexed subsets, solves the exact rational triple systems, and checks every supplied rational dual row and every relevant short balanced multiset. No numerical optimizer is used for verification. The final spot checks on the infinite witness family are supplementary; the algebraic proof above establishes all h≥8.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from ast import literal_eval as lit

def comps(n,k):
    if k==0:
        if n==0:yield ()
        return
    if k==1:
        if n>0:yield (n,)
        return
    for j in range(1,n-k+2):
        for t in comps(n-j,k-1):yield (j,)+t

def targets(m):
    h=m//2
    for has_h in (0,1):
        n=6-has_h
        for k in range(1,min(n,h-1)+1):
            for pairs in combinations(range(1,h),k):
                for signs in product((0,1),repeat=k):
                    S=tuple(sorted(m-a if s else a for a,s in zip(pairs,signs)))
                    for c in comps(n,k):
                        if (has_h*h+sum(a*b for a,b in zip(S,c)))%m:continue
                        x=tuple(sorted((h,)*has_h+tuple(a for a,b in zip(S,c) for _ in range(b))))
                        yield x

def primitive(m,x):
    return all(sum(r for i,r in enumerate(x) if (mask>>i)&1)%m
               for mask in range(1,(1<<len(x))-1))

def square_solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(c)] for row,c in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n) if M[j][i]);M[i],M[p]=M[p],M[i]
        d=M[i][i];M[i]=[t/d for t in M[i]]
        for j in range(i+1,n):
            d=M[j][i];M[j]=[a-d*c for a,c in zip(M[j],M[i])]
    x=[F(0)]*n
    for i in reversed(range(n)):x[i]=M[i][-1]-sum(M[i][j]*x[j] for j in range(i+1,n))
    assert all(sum(a*c for a,c in zip(row,x))==v for row,v in zip(A,b))
    return x

def triple(m,x):
    S=tuple(sorted(set(x)));n=len(S);eligible={}
    for a in cwr(S,3):
        if sum(a)%m:continue
        assert not all(a.count(r)<=x.count(r) for r in S)
        r=next(r for r in S if a.count(r)>=2)
        assert r not in eligible
        eligible[r]=a
    cols=[]
    for r in S:
        cols.append([eligible[r].count(s) if r in eligible else int(r==s) for s in S])
    A=list(map(list,zip(*cols)))
    z=square_solve(A,[x.count(r) for r in S])
    return all(a>=0 and (r in eligible or a==0) for r,a in zip(S,z))

def check_h(m,x,entry):
    h=m//2;S=tuple(sorted(set(x)-{h}))
    ok,K,data=entry;assert K==5
    if ok:
        z=[(tuple(a),F(c)) for a,c in data]
        assert all(c>=0 and sum(a)%m==0 and set(a)<=set(S) and 3<=len(a)<=5 for a,c in z)
        assert sum(c for a,c in z)>=F(3,2)
        assert all(sum(c*a.count(r) for a,c in z)<=x.count(r) for r in S)
    else:
        z=list(map(F,data))
        assert len(z)==len(S) and min(z)>=F(1,6)
        assert sum(a*x.count(r) for a,r in zip(z,S))<F(3,2)
        for k in range(3,6):
            for t in cwr(S,k):
                if sum(t)%m==0:assert sum(a*t.count(r) for a,r in zip(z,S))>=1
    return ok

data="""10:(1, 1, 1, 1, 1, 5):0:5:['1/6']
10:(1, 1, 1, 5, 6, 6):0:5:['1/5', '1/5']
10:(1, 5, 6, 6, 6, 6):0:5:['1/5', '1/5']
12:(1, 1, 1, 1, 2, 6):0:5:['1/6', '1/6']
12:(1, 1, 1, 6, 7, 8):0:5:['1/6', '1/6', '1/3']
12:(1, 1, 2, 6, 7, 7):0:5:['1/6', '1/3', '1/6']
14:(1, 1, 1, 1, 3, 7):0:5:['1/6', '1/6']
14:(1, 1, 1, 2, 2, 7):0:5:['1/6', '1/6']
14:(1, 1, 1, 7, 8, 10):0:5:['1/6', '1/6', '5/12']
14:(1, 1, 1, 7, 9, 9):0:5:['1/6', '5/18']
14:(1, 1, 2, 7, 8, 9):0:5:['1/6', '5/18', '1/6', '5/18']
14:(1, 1, 3, 7, 8, 8):0:5:['1/6', '5/12', '1/6']
14:(1, 1, 4, 4, 7, 11):0:5:['5/18', '1/6', '1/6']
14:(1, 2, 2, 7, 8, 8):0:5:['1/6', '5/18', '1/6']
14:(1, 4, 4, 4, 7, 8):0:5:['5/18', '1/6', '5/18']
14:(1, 7, 8, 8, 8, 10):0:5:['1/6', '1/6', '5/12']
14:(1, 7, 12, 12, 12, 12):0:5:['5/12', '1/6']"""
def read_h(m):
    tab={}
    for line in data.splitlines():
        mm,s,o,k,d=line.split(':',4)
        if int(mm)==m:
            x=lit(s);assert x not in tab
            tab[x]=(bool(int(o)),int(k),lit(d))
    return tab
allrows=[]
for m in range(2,15,2):
    U=[a for a in range(1,m) if gcd(a,m)==1];tab=read_h(m)
    h=m//2;n=nh=gap0=gaph=0;seen=set()
    for x in targets(m):
        if x!=min(tuple(sorted(a*r%m for r in x)) for a in U) or not primitive(m,x):continue
        n+=1
        if h in x:
            nh+=1;seen.add(x);gaph+=check_h(m,x,tab[x])
        else:gap0+=triple(m,x)
    assert seen==set(tab)
    for x,(o,k,d) in tab.items():allrows.append(f'{m}:{x}:{int(o)}:{k}:{d}')
    print(m,n,nh,gap0,gaph,flush=True)


for h in range(8,201):
    m=2*h
    X=(1,h+1,m-2,3,h+3,m-6)
    assert primitive(m,X)
    atoms=[(r,r,(-2*r)%m) for r in (1,h+1,3,h+3)]
    assert all(primitive(m,a) and sum(a)%m==0 for a in atoms)
    for r in set(X):
        assert sum(F(a.count(r),2) for a in atoms)==X.count(r)
print("exact small-modulus exclusion and witness spot checks passed")
```

The first seven output rows are the modulus, reduced primitive count, count with h, no-h gap count, and h-present gap count. They match the census above with both gap counts zero. This completes the theorem.

---

## Source: [even-six-entry-bounded-classifier.md](even-six-entry-bounded-classifier.md)

Source blob: `b417a932836a6c4e2bb942f04a5c19c7f0bc4f4b`.

# Exact classifier for six-entry floor gaps in even cyclic moduli, with complete replay through modulus 32

**Group 13 collective research credit · Working paper · December 24, 2026.** Universal finite decision criterion plus a complete bounded enumeration. The separate existence theorem proves every even modulus at least sixteen has a six-entry witness, but does not classify all witnesses.

## Theorem

For any even modulus m and balanced multiset X of at most six entries, the following finite exact procedure decides whether floor(L(X))>I(X), where I is the integer zero-sum partition optimum and L is the primitive-zero-sum configuration LP optimum.

1. Extract all zero singletons, all ordinary opposite pairs, and all integer copies of the unique nonzero self-inverse pair {h,h}, h=m/2. If any extraction occurs or the length is below six, there is no gap. If X is not primitive, there is no gap.
2. For a remaining primitive six-entry target without h, solve the rational triple matrix described below. A gap exists exactly when its solution is nonnegative and all dummy coefficients vanish.
3. For a remaining primitive six-entry target containing h once, let Y remove that h. A gap exists exactly when the packing LP on primitive atoms supported on Y, with atom lengths at most min(m,656100000000), has optimum at least 3/2. This is an absolute finite cutoff independent of modulus. It is conservative, not a practical claim that all cases need such a long catalog.

The procedure classifies every individual target by exact arithmetic for any even modulus. The complete bounded replay below exhausts all reduced primitive unit orbits through m=32; all h-branch decisions in this range require only atom lengths up to five and a matching short dual or primal certificate. No claim is made that the short length-five cutoff suffices for larger moduli.

## Reduction

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms. The configuration LP enforces exact multiplicity equations and maximizes the coefficient sum. The atom catalog is finite (length at most m by distinct partial sums) and feasible optima are attained.

Each zero singleton is forced. For a pair {r,−r} with distinct nonzero residues, an optimum maximizing its count or coefficient uses min(x_r,x_{−r}) copies: otherwise two distinct other atoms contain those residues separately, and exchanging them for the pair plus an atom partition of their nonempty balanced remainder increases the pair coefficient without decreasing objective. Exchange one copy in the integer partition, or a sufficiently small common positive coefficient in the LP.

For the self-inverse residue h, the same exchange establishes saturation of floor(x_h/2) integer pairs. For LP saturation, if the pair coefficient is below x_h/2, take an atom A with positive coefficient containing one h and exchange 2δ of A for δ of {h,h} and δ times an atom partition of 2A−{h,h}. This preserves all coordinate equations and cannot decrease objective. Thus the LP pair coefficient can be x_h/2. Removing the integer quantity floor(x_h/2) from saturated integer and LP optima, and extending residual solutions, proves additive preservation in both.

A reduced target has no zero or ordinary opposite pair, and at most one h. All usable atoms except {h,h} have length at least three; its LP coefficient p is at most 1/2. Therefore for a reduced target of length n, L≤(n+p)/3≤(n+1/2)/3. Any nonempty balanced target has an integer partition. For n≤5 we get floor equality. At length six the upper bound is 13/6<3, and any nonprimitive target has I≥2, so cannot have a floor gap. Only reduced primitive six-entry targets can have gaps, and then I=1 and a gap is equivalent to L≥2.

## Branch A: exact triple matrix without h

Without h, all usable atoms have length at least three and L≤2. Attainment of two forces only triples. Any triple with three distinct support residues would fit into X, contradicting primitivity. Hence each usable triple has a repeated residue r and is uniquely determined by r as T_r={r,r,−2r}, including pure triples when 3r=0.

For each support coordinate r, use the column of T_r if it is supported on X, otherwise the dummy column e_r. The resultant square matrix is strictly column-diagonally dominant: a triple column has diagonal 2 or 3 and off-diagonal sum at most 1; a dummy has diagonal 1 and no off-diagonal entries. Thus it is invertible. The unique rational solution of its coordinate equations is a genuine fractional triple cover exactly when every coefficient is nonnegative and every dummy coefficient vanishes. If so the coefficient sum is 6/3=2. Otherwise no fractional triple cover exists and the attained optimum is strictly below two. This is a direct structural decision for every modulus, with at most six coordinates.

## Branch B: a finite short-witness cutoff with h

An LP optimum on X containing one h can saturate its pair coefficient at 1/2, so L(X)=1/2+L(Y), where Y removes that h. Its real LP is feasible even though Y need not be balanced: each residue r can be supplied using a fractional pure-order atom, namely the additive order of r copies of r.

The LP on Y has the same optimum as the packing LP
\[
\max\sum_A z_A\quad\text{subject to }\sum_A z_A A\le Y,\quad z_A\ge0.
\]
Every equality solution is a packing, and any slack in a packing can be filled using pure-order atoms, never decreasing objective. The two optima are therefore equal. Usable atoms have length at least three, because Y has no zero, h or ordinary opposite pair. We seek packing value at least T=3/2 on a five-entry target.

Assume that value is attained or exceeded. A basic optimal packing solution has at most s positive columns where s is the support size (at most five). Choose a minimal-cardinality subset of columns capable of reaching T, of size k≤s, and order their lengths l_1≤...≤l_k. Any feasible packing restricted to these columns reaching T has total weighted length at most five, so l_1≤5/T=10/3, hence l_1≤3.

For a proper prefix of j columns let M_j be its maximum packing value. By minimality M_j<T. A basic optimum on the prefix has rational coordinates with common denominator equal to the absolute determinant of a nonsingular integer submatrix of the packing constraints. Hadamard's bound gives a denominator at most
\[
D_j=\prod_{i=1}^{j}l_i,
\]
because each included atom column has Euclidean norm at most its length; identity or coordinate constraints contribute factors at most one, and omitted positive length factors are at least one. Since T=3/2, the positive rational difference T−M_j is at least 1/(2D_j).

In the full chosen packing, coefficients of the remaining columns sum to at most 5/l_{j+1}, by the total-weighted-length constraint. The prefix coefficients contribute at most M_j. Hence
\[
T\le M_j+5/l_{j+1},\qquad l_{j+1}\le 10D_j.
\]
With k≤5, iterating from l_1≤3 yields
\[
l_2\le30,\quad l_3\le900,\quad l_4\le810000,\quad l_5\le656100000000.
\]
Thus a packing reaching T has a witness using only atoms at or below this absolute cutoff. Conversely such a short packing extends by pure-order atoms to an equality configuration LP, proving the gap. Since any primitive atom has length at most m, the stated minimum cutoff follows.

This establishes a universal exact finite classifier, but the bound is only a worst-case guarantee. It does not establish a closed congruence classification of all even-modulus witness shapes.

## Complete exact bounded enumeration (even m≤32)

A target is canonicalized by the lexicographically least sorted tuple under all units modulo m. For each canonical reduced primitive target, Branch A is decided by rational linear algebra. For Branch B, the supplied table uses one of:
- a rational packing of balanced atoms of lengths three to five, attaining at least 3/2; or
- a nonnegative rational dual vector with every coordinate at least 1/6, satisfying the atom inequality for every balanced multiset of lengths three to five, and cost strictly less than 3/2.

The latter is valid on all longer atoms as well because their length is at least six. The former extends by pure-order atoms, so it is a lower witness even if its packing leaves slack. Thus no numerical optimization is trusted for the theorem. The discovery scan generated tentative certificates using numerical optimization, but the exact replay below checks each rational coefficient and every applicable atom condition.

| Modulus | Reduced primitive unit orbits | With h | Gaps without h | Gaps with h |
|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | 1 | 0 | 0 | 0 |
| 8 | 2 | 0 | 0 | 0 |
| 10 | 8 | 3 | 0 | 0 |
| 12 | 23 | 3 | 0 | 0 |
| 14 | 41 | 11 | 0 | 0 |
| 16 | 73 | 16 | 1 | 1 |
| 18 | 178 | 43 | 2 | 7 |
| 20 | 261 | 55 | 2 | 3 |
| 22 | 343 | 73 | 2 | 6 |
| 24 | 760 | 142 | 7 | 14 |
| 26 | 737 | 138 | 3 | 10 |
| 28 | 1172 | 204 | 5 | 9 |
| 30 | 2486 | 424 | 9 | 32 |
| 32 | 1854 | 294 | 8 | 13 |

All 1,406 h-branch rows are used and verified. Complete enumeration is independent of discovery: choose inverse pairs and orientations, choose positive multiplicities, and test indexed-subset primitivity. No-h triples are independently cataloged and the exact square matrix is solved. Canonicalization checks all units. The bounded classification certifies these counts only through modulus 32; the general finite criterion is proved separately above.

## Standalone exact replay

The compressed table's uncompressed SHA-256 is 26018e7a9bd2acf50a186c429af20bc7d769abab18c8e10601f9c089b92ef6a7. The verifier uses only the Python standard library.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from ast import literal_eval as lit

def comps(n,k):
    if k==0:
        if n==0:yield ()
        return
    if k==1:
        if n>0:yield (n,)
        return
    for j in range(1,n-k+2):
        for t in comps(n-j,k-1):yield (j,)+t

def targets(m):
    h=m//2
    for has_h in (0,1):
        n=6-has_h
        for k in range(1,min(n,h-1)+1):
            for pairs in combinations(range(1,h),k):
                for signs in product((0,1),repeat=k):
                    S=tuple(sorted(m-a if s else a for a,s in zip(pairs,signs)))
                    for c in comps(n,k):
                        if (has_h*h+sum(a*b for a,b in zip(S,c)))%m:continue
                        x=tuple(sorted((h,)*has_h+tuple(a for a,b in zip(S,c) for _ in range(b))))
                        yield x

def primitive(m,x):
    return all(sum(r for i,r in enumerate(x) if (mask>>i)&1)%m
               for mask in range(1,(1<<len(x))-1))

def square_solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(c)] for row,c in zip(A,b)]
    for i in range(n):
        p=next(j for j in range(i,n) if M[j][i]);M[i],M[p]=M[p],M[i]
        d=M[i][i];M[i]=[t/d for t in M[i]]
        for j in range(i+1,n):
            d=M[j][i];M[j]=[a-d*c for a,c in zip(M[j],M[i])]
    x=[F(0)]*n
    for i in reversed(range(n)):x[i]=M[i][-1]-sum(M[i][j]*x[j] for j in range(i+1,n))
    assert all(sum(a*c for a,c in zip(row,x))==v for row,v in zip(A,b))
    return x

def triple(m,x):
    S=tuple(sorted(set(x)));n=len(S);eligible={}
    for a in cwr(S,3):
        if sum(a)%m:continue
        assert not all(a.count(r)<=x.count(r) for r in S)
        r=next(r for r in S if a.count(r)>=2)
        assert r not in eligible
        eligible[r]=a
    cols=[]
    for r in S:
        cols.append([eligible[r].count(s) if r in eligible else int(r==s) for s in S])
    A=list(map(list,zip(*cols)))
    z=square_solve(A,[x.count(r) for r in S])
    return all(a>=0 and (r in eligible or a==0) for r,a in zip(S,z))

def check_h(m,x,entry):
    h=m//2;S=tuple(sorted(set(x)-{h}))
    ok,K,data=entry;assert K==5
    if ok:
        z=[(tuple(a),F(c)) for a,c in data]
        assert all(c>=0 and sum(a)%m==0 and set(a)<=set(S) and 3<=len(a)<=5 for a,c in z)
        assert sum(c for a,c in z)>=F(3,2)
        assert all(sum(c*a.count(r) for a,c in z)<=x.count(r) for r in S)
    else:
        z=list(map(F,data))
        assert len(z)==len(S) and min(z)>=F(1,6)
        assert sum(a*x.count(r) for a,r in zip(z,S))<F(3,2)
        for k in range(3,6):
            for t in cwr(S,k):
                if sum(t)%m==0:assert sum(a*t.count(r) for a,r in zip(z,S))>=1
    return ok

import base64,zlib,hashlib
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="26018e7a9bd2acf50a186c429af20bc7d769abab18c8e10601f9c089b92ef6a7"
data=raw.decode()
def read_h(m):
    tab={}
    for line in data.splitlines():
        mm,s,o,k,d=line.split(':',4)
        if int(mm)==m:
            x=lit(s);assert x not in tab
            tab[x]=(bool(int(o)),int(k),lit(d))
    return tab
allrows=[]
for m in range(2,33,2):
    U=[a for a in range(1,m) if gcd(a,m)==1];tab=read_h(m)
    h=m//2;n=nh=gap0=gaph=0;seen=set()
    for x in targets(m):
        if x!=min(tuple(sorted(a*r%m for r in x)) for a in U) or not primitive(m,x):continue
        n+=1
        if h in x:
            nh+=1;seen.add(x);gaph+=check_h(m,x,tab[x])
        else:gap0+=triple(m,x)
    assert seen==set(tab)
    for x,(o,k,d) in tab.items():allrows.append(f'{m}:{x}:{int(o)}:{k}:{d}')
    print(m,n,nh,gap0,gaph,flush=True)

```

The output rows equal the census table in column order. All certificate rows must be used, or the replay halts with a failed assertion.

---

## Source: [scaled-six-entry-periodic-gaps.md](scaled-six-entry-periodic-gaps.md)

Source blob: `07b523e59f9904c596f55a5157a507006e0f6864`.

# Exact periodic floor gaps in scaled six-entry cyclic witnesses

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact infinite families from the six-entry existence/classification theorems. No external priority claim.

## Theorems

Let I(X) be the integer zero-sum partition optimum of a balanced multiset X and L(X) its real configuration LP optimum over primitive balanced atoms.

**Even family.** For every even modulus m=2h≥16, put
\[
X_h=\{1,h+1,2h-2,3,h+3,2h-6\}.
\]
For every positive integer t,
\[
L(tX_h)=2t,\qquad
I(tX_h)=\begin{cases}2t&2\mid t,\\2t-1&2\nmid t.\end{cases}
\]

**Order-33 family.** For any cyclic modulus divisible by 33, let r have additive order 33 and put
\[
W_r=\{r,4r,16r,22r,25r,31r\}.
\]
For every positive integer t,
\[
L(tW_r)=2t,\qquad
I(tW_r)=\begin{cases}2t&3\mid t,\\2t-1&3\nmid t.\end{cases}
\]

Here multiplication of a multiset by t scales multiplicities, not residue values. Both families have exact additive gap one on infinitely many odd or nonmultiple-of-three scales, respectively. No unbounded additive gap is asserted.

## Common facts

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact multiplicity equations. On any support that contains no zero or opposite pair (including no nonzero self-inverse residue), every usable atom has length at least three. Thus a target of total length 6t has L≤2t. Any partition into 2t groups must use triples only.

The explicit fractional triple covers below imply matching LP lower bounds. Partitions into balanced groups suffice for integer lower bounds, because any group can if necessary be refined into atoms.

## 1. Even family: parity obstruction

First, X_h is primitive. Write its six indexed entries in the form Ah+B, with pairs (A,B)=(0,1),(1,1),(2,−2),(0,3),(1,3),(2,−6). A subset has offset B between −8 and 8. For h>8, balance modulo 2h forces B=0 and A even. The zero-offset subsets are empty, full, the first three entries, or the last three entries: selecting −2 alone requires both 1s; selecting −6 alone requires both 3s; selecting both negatives requires all positives. Each proper three-entry selection has A=3, odd. For h=8 the extra B=±8 subsets are all positive offsets or both negative offsets; their A+B/h is 3 in each case, odd. Thus no nonempty proper subset is balanced. This argument permits the coincidence of two displayed residue values at h=9.

There is no zero or h in X_h, and primitivity excludes any opposite pair. Define T_r={r,r,−2r} modulo 2h for r∈{1,h+1,3,h+3}. Each is a primitive triple supported on X_h, and
\[
X_h=\frac12(T_1+T_{h+1}+T_3+T_{h+3}).
\]
Scaling by t gives LP value 2t, matching the length upper bound. For even t the coefficients t/2 are integers, so I(tX_h)=2t.

For any balanced triple supported on X_h, the multiplicity of residue 1 is even. Indeed it cannot consist of three 1s (sum 3), and if it has exactly one 1 the other two entries must sum to 2h−1. They cannot both be at least h+1. Every support residue other than 1 and 3 is at least h+1 when h≥8. If one remaining entry is 3, the other would have to be 2h−4, which is absent from X_h for h≥8; two 3s do not sum to 2h−1. Higher multiples of 2h cannot occur in a triple with exactly one 1, since two other residues each lie strictly below 2h. Thus any occurrence of residue 1 in a triple must be exactly two copies.

For odd t, a partition into 2t triples would use an even total number of residue 1, but tX_h contains exactly t of them. Hence I(tX_h)≤2t−1. The even-scale partition of (t−1)X_h together with the single primitive group X_h attains 2(t−1)+1=2t−1. This proves the even theorem for all t (including t=1, with the empty partition at scale zero).

## 2. Order-33 family: ternary divisibility obstruction

The map k↦kr embeds Z/33Z into the larger cyclic group and preserves every zero-sum relation and atom on this support. It suffices to work in modulus 33 and write W={1,4,16,22,25,31}.

The ordinary sum of W is 99. A proper balanced submultiset must have sum 33 or 66, equivalent by complements. A subset summing to 33 includes at most one of {22,25,31}; choosing one would require a small-subset sum of 11,8, or 2 from {1,4,16}, whose subset sums are {0,1,4,5,16,17,20,21}. None occurs, and the small entries alone total 21. Thus W is primitive, has no zero or opposite pair, and I(W)=1.

Let C=(1,31,4,25,16), the five-cycle under multiplication by −2 modulo 33. For each a∈C, use T_a={a,a,−2a}; also use the pure triple P={22,22,22}. These are balanced primitive triples. One third of each reproduces W: each cycle residue occurs twice in its own triple and once in the predecessor triple, and the pure triple supplies one copy of 22. Therefore L(tW)=2t.

All balanced triples on this support are exactly these six triples. A triple of three distinct support residues would fit into the primitive W, impossible. Every repeated triple is determined by its repeated residue a as {a,a,−2a}, which is one of the six listed. If a triple partition of tW exists, writing u_a for the count of T_a and u_{22} for the count of P, its coordinate equations are 2u_a+u_{pred(a)}=t on the cycle and 3u_{22}=t. In particular integer triple partition requires 3|t. Conversely if 3|t, all coefficients t/3 are integers and give a triple partition. Thus I(tW)=2t precisely on multiples of three; otherwise I(tW)≤2t−1.

For t≡1 mod 3, use the divisible-by-three scale t−1 together with W as one group. For t≡2 mod 3, use the divisible-by-three scale t−2 together with the following partition of 2W into three balanced groups:
\[
\{1,1,31\},\quad
\{4,4,25\},\quad
\{16,16,22,22,25,31\}.
\]
Their sums are 33, 33, and 132 respectively, and they reproduce 2W exactly. Both constructions attain 2t−1, proving the second theorem.

## Supplementary exact replay

The proof is algebraic for all parameters. This independent standard-library check verifies the coverage and structural triple obstruction for the finite spot-check range h=8 to 200, and checks the order-33 partition and triple catalog using exact rational arithmetic.

```python
from itertools import combinations,combinations_with_replacement as cwr
from fractions import Fraction as F
from collections import Counter
def primitive(x,m):
    return sum(x)%m==0 and all(sum(s)%m for k in range(1,len(x)) for s in combinations(x,k))
def check_cover(x,atoms,d):
    c=Counter()
    for a in atoms:
        for r in a:c[r]+=F(1,d)
    assert c==Counter(x)
for h in range(8,201):
    m=2*h
    X=(1,h+1,m-2,3,h+3,m-6)
    assert primitive(X,m)
    A=[(r,r,(-2*r)%m) for r in (1,h+1,3,h+3)]
    assert all(primitive(a,m) for a in A)
    check_cover(X,A,2)
    S=sorted(set(X))
    assert all(a.count(1)%2==0 for a in cwr(S,3) if sum(a)%m==0)
W=(1,4,16,22,25,31)
assert primitive(W,33)
A=[(r,r,(-2*r)%33) for r in W]
assert all(primitive(a,33) for a in A)
check_cover(W,A,3)
assert {tuple(sorted(a)) for a in A}=={a for a in cwr(W,3) if sum(a)%33==0}
P=[(1,1,31),(4,4,25),(16,16,22,22,25,31)]
assert all(sum(a)%33==0 for a in P)
assert Counter(a for p in P for a in p)==Counter(W+W)
print("193 even-base checks and exact order-33 checks passed")
```

# Part X. Continuous sparse-half refinement

---

## Source: [g2-sparse-half-minimum-055.md](g2-sparse-half-minimum-055.md)

Source blob: `781de8a397fed4a905fc70724e0ae31830ca30c0`.

# Continuous G₂ sparse-half certificate at capacity floor 0.055

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0555 paper](g2-sparse-half-minimum-0555.md). For every real vector $w$ with $w_v ≥ 11/200 = 0.055$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0555**, whose 40,926,573-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(340/334)^{11} ≈ 1.2163$, roughly 21.6%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 550 and use the upper gates

```
U = (1588,1588,1222,1633,1222,1222,1222,1222,1222,1222,1633,1222).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 550 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,800. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[550,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 555, apply the prior floor-0.0555 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least seven edges have cost at least 7 × 550² = 2,117,500, above threshold; six edges give only 1,815,000, so six-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 52,341,991 |
| Directly certified leaves | 19,819,340 |
| Leaves inherited from previous 0.0555 theorem | 6,351,656 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,800 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-055.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-055.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.0555 theorem. Re-run its standalone verifier when independently checking the full proof chain.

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
const int threshold=2000000,total=10000,half=5000,base=550,previous=555;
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
 W lower,upper={1588,1588,1222,1633,1222,1222,1222,1222,1222,1222,1633,1222}; lower.fill(base);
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
 assert(nodes==52341991&&direct==19819340&&inherited==6351656&&empty==0&&largest==1999999&&max_gate==1999800);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

# Part XI. Unbounded gaps via graph incidence

---

## Source: [unbounded-floor-gap-cyclic-moduli.md](unbounded-floor-gap-cyclic-moduli.md)

Source blob: `0e172c7a013ab2b03ae9d64a749b8da7ae5d8db0`.

# Unbounded additive configuration-LP floor gaps across cyclic moduli

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact constructions in varying cyclic moduli, with a fixed-support upper bound. No external priority claim.

## Main results

Let I(X) denote the maximum integer zero-sum partition count of a balanced multiset X in Z/mZ, and L(X) the corresponding real configuration LP optimum over primitive zero-sum multisets.

1. **Path construction.** For every integer N≥4 and every modulus m≥3^{N−1}, there is an explicit primitive multiset X of length 2N−1 with I(X)=1 and L(X)≥N/2. In particular floor(L(X))−I(X)≥floor(N/2)−1. This gives a logarithmically growing lower bound as the modulus increases.
2. **Cycle construction with exact LP optimum.** For every N≥4 and m≥7^N, there is an explicit primitive multiset X of length 2N with I(X)=1 and L(X)=N/2 exactly. Hence the additive floor gap is exactly floor(N/2)−1 and is unbounded across cyclic moduli.
3. **Fixed-modulus limitation.** If the target has s distinct nonzero support residues after removing zero singletons, then floor(L(X))−I(X)≤max(0,s−2). In particular for each fixed modulus this gap is bounded by max(0,m−3). The lower bounds above grow with the modulus, not through scaling within any one fixed group.

The constructions use indexed entries, which are projected to residue multisets only after their signed-integer values have been defined. Coincident projected residues are counted with full multiplicity.

## 1. A graph-incidence template

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms. The LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target.

For a connected simple graph G with vertices v and edges e, assign distinct powers w_e=B^e to its edges (e starts at zero). Introduce one indexed entry per edge,
\[
P_e=2w_e,
\]
and one per vertex,
\[
Q_v=-\sum_{e\ni v}w_e.
\]
These are signed integers, later reduced modulo m. Let X consist of one copy of each P_e and Q_v. Its signed sum is zero because each edge has exactly two endpoints. The positive total and the absolute negative total are both
\[
P=2\sum_e w_e.
\]
If m>P, every indexed subset of X has signed sum in [−P,P], strictly between −m and m. Hence a subset has zero residue sum if and only if its signed sum vanishes.

For selected-entry indicators y_e,y_v∈{0,1}, the signed sum is
\[
\sum_{e=uv}(2y_e-y_u-y_v)B^e.
\]
Each digit coefficient belongs to [−2,2]. For B≥3, such an integer sum can vanish only when all coefficients vanish: the highest nonzero digit of magnitude at least B^j dominates the lower absolute sum, at most 2∑_{e<j}B^e≤B^j−1. Thus 2y_e=y_u+y_v for every edge. Binary indicators then force y_e=y_u=y_v. Connectedness forces either all indicators zero or all one. Therefore X is primitive and I(X)=1.

This argument works on indexed entries even if some signed values reduce to the same residue. Any submultiset of the projected target can be realized by an indexed subset of its entries, and the signed-range bound then rules out modular wraparound.

For each vertex v form the multiset
\[
A_v=\{Q_v,Q_v\}\cup\{P_e:e\ni v\}.
\]
Its signed sum is −2∑_{e∋v}w_e+2∑_{e∋v}w_e=0. The absolute positive and negative totals are each 2∑_{e∋v}w_e≤P<m. Consequently every indexed subset, including one using only one of the two identical Q_v entries, has signed magnitude below m. If such a subset is zero mod m, its signed sum vanishes. Let c∈{0,1,2} be its number of Q_v copies and z_e∈{0,1} its incident-edge indicators. The digit equation is 2z_e−c=0 at every incident edge, by the same dominance bound. Since each vertex has an incident edge, c must be even and either all entries are omitted or all entries are used. Thus A_v is an atom even after reduction. Any submultiset of its projected residues can be lifted to indexed entries of this atom, so coincidences do not affect primitivity.

Half of every A_v reproduces X: each vertex entry is supplied twice by its own atom and each edge entry once by each of its two endpoint atoms. Projection to residue counts preserves this equality even if labels coincide. Therefore the configuration LP has a feasible solution of value |V(G)|/2.

## 2. Path construction and explicit modulus-27 witness

Take a path on N vertices with N−1 edges, and B=3. The positive total is
\[
P=2\sum_{e=0}^{N-2}3^e=3^{N-1}-1.
\]
For every m≥3^{N−1}, the template applies: X is primitive, has length (N−1)+N=2N−1, and L(X)≥N/2. The target has no zero or opposite pair, including no pair of the nonzero self-inverse residue, because any such subset would contradict primitivity. Thus each usable atom has length at least three, giving the additional upper bound L(X)≤(2N−1)/3. We do not claim an exact LP value for the general path family.

For N=4 and m=27, the signed edge entries are 2,6,18 and signed vertex entries are −1,−4,−12,−9. Their projected multiset is
\[
X=\{2,6,18,26,23,15,18\}.
\]
The residue 18 occurs twice: the last edge's entry 18 and the last vertex's entry −9 coincide modulo 27. The four vertex atoms after projection are
\[
\{26,26,2\},\quad
\{23,23,2,6\},\quad
\{15,15,6,18\},\quad
\{18,18,18\}.
\]
Every atom is primitive; the last is the pure order-three triple. Half of each reproduces X and gives LP value two. The length upper bound is 7/3<3, so the floor gap is exactly one. The indexed proof above handles the collision without any assumption of distinct support entries.

For any m≥27 take N=1+floor(log_3 m). This gives the explicit lower bound
\[
\max_X\bigl(\lfloor L(X)\rfloor-I(X)\bigr)
\ge \left\lfloor\frac{1+\lfloor\log_3 m\rfloor}{2}\right\rfloor-1.
\]
In particular, it grows without bound as the modulus increases, and the realizing targets themselves have integer optimum one.

## 3. Cycle construction attaining an exact LP value

Take a simple cycle on N≥4 vertices, N edges, base B=7 and m≥7^N. The positive total is
\[
P=2\sum_{e=0}^{N-1}7^e=(7^N-1)/3<m,
\]
so the template proves that X is primitive, of length 2N, and every A_v is a primitive four-entry atom. It gives L(X)≥N/2.

We now show that no nonempty balanced multiset supported on X has length at most three. Every signed entry has absolute value at most 2·7^{N−1}, so the signed sum of at most three entries has absolute value at most 6·7^{N−1}<m. Its signed sum is zero if balanced modulo m. Write its integer multiplicities as y_v,y_e≥0. The digit coefficients 2y_e−y_u−y_v have absolute value at most six. The highest nonzero base-seven digit again dominates all lower digits since 6∑_{e<j}7^e=7^j−1. Thus every edge satisfies 2y_e=y_u+y_v.

These equations give equal parity on adjacent vertex counts; by connectedness, every vertex count has the same parity. If odd, each of the N≥4 vertex counts is at least one, contradicting length at most three. If even and some y_v is nonzero, it is at least two. Both distinct incident edges must have positive counts by the equations, so the length is at least four. If all vertex counts are zero, every edge count is zero. No nonempty balanced multiset of length at most three exists.

Thus every usable atom has length at least four, and summing the LP multiplicity constraints gives L(X)≤2N/4=N/2. The fractional half-cover attains equality. Therefore the exact additive floor gap is floor(N/2)−1. For example N=2k+2 gives exact gap k whenever m≥7^{2k+2}.

## 4. Fixed support bounds the additive gap

Remove all zero singletons, which necessarily contribute equally to both optima. Let s be the number of remaining distinct support residues. In an optimal configuration LP, there is a solution with at most s positive atom coefficients. Indeed, choose an optimum with minimum positive support; if those atom columns are linearly dependent, perturb their coefficients in either direction preserving all coordinate equations. For sufficiently small perturbations both directions are feasible, so the objective derivative along this dependence must vanish (otherwise one direction improves the optimum). Move until a positive coefficient reaches zero, preserving optimality, a contradiction. This uses compactness of the feasible LP: the finite atom list follows from the length bound m, and coefficients are bounded by total target length.

Round each coefficient z_A down to floor(z_A). The remaining multiplicity vector is a nonnegative integer balanced multiset, since an integer sum of balanced atoms has been removed. If all coefficients were integral there is no gap. Otherwise the residual is nonempty (it is a positive combination of nonempty atoms) and hence can be partitioned into at least one atom. If k≤s coefficients have nonzero fractional parts, we obtain
\[
I(X)\ge\sum_A\lfloor z_A\rfloor+1,
\qquad
\lfloor L(X)\rfloor=\sum_A\lfloor z_A\rfloor+
\left\lfloor\sum_A\{z_A\}\right\rfloor.
\]
The fractional sum is strictly less than k, so floor(L(X))−I(X)≤k−2≤s−2. The gap is always nonnegative, and the integral or empty cases give zero. Thus the asserted bound max(0,s−2) holds. After removing zero, s≤m−1, giving max(0,m−3). This rules out unbounded additive gap at any fixed modulus, while the explicit graph constructions prove it across moduli.

## Supplementary exact replay

The following standalone Python check independently enumerates indexed subsets for small paths and cycles and verifies every vertex atom and exact rational cover, including collisions after residue reduction. For cycles it also enumerates all supported multisets of lengths one to three to verify the exact LP upper bound. The finite checks supplement the all-parameter proofs rather than replace them.

```python
from itertools import combinations,combinations_with_replacement as cwr
from collections import Counter
from fractions import Fraction as F
def build(N,B,m,cycle):
    edges=[(i,i+1) for i in range(N-1)]
    if cycle:edges.append((N-1,0))
    w=[B**e for e in range(len(edges))]
    p=[2*a for a in w]
    q=[-sum(w[e] for e,uv in enumerate(edges) if v in uv) for v in range(N)]
    X=tuple(a%m for a in p+q)
    A=[tuple(a%m for a in [q[v],q[v]]+
             [p[e] for e,uv in enumerate(edges) if v in uv]) for v in range(N)]
    assert sum(p)==-sum(q)<m
    return X,A
def primitive(X,m):
    assert sum(X)%m==0
    return all(sum(s)%m for k in range(1,len(X)) for s in combinations(X,k))
def check(N,B,m,cycle):
    X,A=build(N,B,m,cycle)
    assert primitive(X,m)
    cover=Counter()
    for a in A:
        assert primitive(a,m)
        for r in a:cover[r]+=F(1,2)
    assert cover==Counter(X)
    assert F(len(A),2)==F(N,2)
    if cycle:
        S=sorted(set(X))
        assert all(sum(a)%m for k in range(1,4) for a in cwr(S,k))
        assert all(len(a)==4 for a in A)
        assert F(len(X),4)==F(len(A),2)
    return X,A
X,A=check(4,3,27,False)
assert X.count(18)==2 and A[-1]==(18,18,18)
for N in range(4,10):
    for m in (3**(N-1),3**(N-1)+1,3**(N-1)+17):
        check(N,3,m,False)
for N in range(4,9):
    for m in (7**N,7**N+1):
        check(N,7,m,True)
print("18 path checks and 10 cycle checks passed; mod27 collision verified")
```

# Part XII. Local residues and congruence boxes

---

## Source: [signature-conditioned-congruence-box.md](signature-conditioned-congruence-box.md)

Source blob: `77f60be92e694e0d5355360c02d0daaf6b6e260d`.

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

---

## Source: [r8-positive37-one-zero-seven-adic-residue-rank.md](r8-positive37-one-zero-seven-adic-residue-rank.md)

Source blob: `cddf02de8e820cf8ec972f214741d85b8f3507ff`.

# A residue-rank obstruction excludes every unramified place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact algebraic and local-field obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Previous seven-adic obstruction](r8-positive37-one-zero-seven-adic-obstruction.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, there is no realization in which all signed nonzero defects lie in a real number field F admitting a place v above 7 such that every defect valuation belongs to (-infinity,0] or [v(7),infinity). In particular, there is no realization over any common real number field of the signed defects having an unramified place above 7, with no restriction on the residue degree. At every place above 7 of any hypothetical common number field, at least one signed defect must have valuation strictly between 0 and v(7). This strengthens the previous odd-residue-degree unramified obstruction. Neither sign balance nor any limit on the number of defect magnitude levels is required. It does not resolve the unrestricted positive rank-37 question or defects in fields satisfying the remaining local conditions.

## 1. Reduction and valuation split

The established one-zero reduction supplies 36 unit vectors in seven real dimensions, signed nonzero defects rho_i and positive weights alpha_i=(35+rho_i²)^(-1) whose sum is one. Their ordinary Gram matrix G has rank at most seven, diagonal entries one, and distinct entries

    G_ij = (-7 ± sqrt(D_ij))/63,   D_ij=14(35−9rho_i rho_j).

Let v be the specified discrete valuation of F, normalized so its values on F* are integers and e=v(7)>0. Extend it to a finite field extension L containing all the Gram entries, fourth root of 7, and square roots of the rho_i. The extended valuation agrees on F but can have fractional values; 2, 3, 5 remain units. Reductions below are in the residue field k of this extension, a field of characteristic seven. The field L need not be real.

By hypothesis each defect is in one of two groups: low, v(rho_i)<=0, or high, v(rho_i)>=e. Denote their sizes by n_L and n_H. For low defects alpha_i is integral: if v(rho_i)<0 its denominator has valuation 2v(rho_i), and if v(rho_i)=0 the denominator is a unit. For high defects, the denominator has valuation e and 7alpha_i reduces to 1/5 in k. Reducing 7 times the mass equation sum alpha_i=1 gives n_H/5=0 in k. Thus

    n_H in {0,7,14,21,28,35},    n_L=36−n_H.

## 2. Scale and reduce the Gram matrix

For a low node i set delta_i=7^(1/4)/sqrt(rho_i), with either choice of roots in L; for a high node set delta_i=1. Form the scaled Gram matrix G'=diag(delta) G diag(delta). Its rank over L remains at most seven. We establish that all entries of G' are integral and that its reduction is block diagonal.

**Low-low block.** The diagonal entry is delta_i², of valuation e/2−v(rho_i)>0, so its reduction is zero. For distinct low nodes write h=v(rho_i rho_j)<=0. The radicand has valuation e+h, because 35 has valuation e and 9rho_i rho_j has valuation h<e. The square-root term dominates the constant −7 in the numerator, so v(G_ij)=(h−e)/2. Scaling gives v(G'_ij)=0. More precisely, the square of the scaled entry is (7/(rho_i rho_j))G_ij². The ratio G_ij²/(D_ij/63²) is congruent to one modulo the maximal ideal, as the constant term in the numerator has strictly larger valuation than the radical. Consequently its reduction is the reduction of

    7 D_ij/(63² rho_i rho_j) = (7*490)/(63² rho_i rho_j) − 7*126/63².

The first term has valuation e−h>0, and the second equals −2/9, which reduces to 6 in characteristic seven. Thus the low reduction S has zero diagonal and S_ij²=6 for all distinct i,j. Equivalently

    S ∘ S = 6(J−I),

where the circle denotes entrywise multiplication.

**High-high block.** The diagonal remains one. For distinct high nodes, v(rho_i rho_j)>=2e, so D_ij/49 = 10−(18/7)rho_i rho_j reduces to 10=3. In particular the radicand has valuation 2e, G_ij is integral, and its reduction in k is

    C_ij=(-1 ± eta)/2,     eta²=3.

Here (if there are distinct high nodes) eta is one fixed root in k; the two roots differ by sign. Write C for this high reduction, with diagonal entries one.

**Low-high block.** For low i and high j put h=v(rho_i)+v(rho_j). If h<e, the same dominance calculation gives v(G_ij)=(h−e)/2, and

    v(delta_i G_ij)=v(rho_j)/2−e/4 >= e/4>0.

If h>=e, the radicand has valuation at least 2e (including a possible zero radicand), so G_ij is integral, while v(delta_i)=e/4−v(rho_i)/2>0. In either case the scaled cross entry reduces to zero; symmetry gives the other block as well.

Therefore the reduction of G' is diag(S,C). Since matrix rank cannot increase on reduction of an integral matrix over a valuation ring (all minors above the original rank vanish), the ranks r_L=rank_k S and r_H=rank_k C satisfy

    r_L+r_H <= 7.

This argument does not rely on residue degree parity or require positivity after reduction.

## 3. Two rank inequalities and exact count table

For a matrix of rank r over a field, its entrywise square has rank at most r(r+1)/2: factor it as A B with r intermediate columns/rows and expand each squared entry in the r(r+1)/2 index pairs. The rank of J−I at size n_L is n_L−1 here, because n_L>=1 and n_L ≡1 (mod 7); its kernel is exactly the span of the all-ones vector. The low block therefore yields

    n_L−1 <= r_L(r_L+1)/2.

For the high block, every off-diagonal c satisfies (2c+1)^2=3, equivalently 2c²+2c−1=0. On the diagonal c=1 this polynomial equals 3. Hence the entrywise polynomial matrix is

    2(C∘C)+2C−J = 3I.

A symmetric rank-r_H matrix C can be factored as U^T B U with U of size r_H×n_H and B a nonsingular symmetric matrix. One obtains this by quotienting the coordinate space by the radical of the associated bilinear form and choosing a basis of the resulting nondegenerate space. Write u_i for the columns of U. Since C_ii=1, u_i^T B u_i=1. The polynomial 2c²+2c−1 can thus be represented as a bilinear pairing in the feature vectors

    (u_i, V_2(u_i)),

where V_2 lists all r_H(r_H+1)/2 homogeneous quadratic monomials. In fact 2c pairs the linear features, while 2c²−(u_i^T B u_i)(u_j^T B u_j) pairs only quadratic features. The pairing is block diagonal by degree. Therefore, since 3I has full rank in characteristic seven,

    n_H <= r_H+r_H(r_H+1)/2 = r_H(r_H+3)/2.

The following table gives the minimal integer ranks allowed by both inequalities:

| n_H | n_L | min r_L | min r_H | sum |
|---:|---:|---:|---:|---:|
| 0 | 36 | 8 | 0 | 8 |
| 7 | 29 | 7 | 3 | 10 |
| 14 | 22 | 6 | 4 | 10 |
| 21 | 15 | 5 | 6 | 11 |
| 28 | 8 | 4 | 7 | 11 |
| 35 | 1 | 0 | 7 | 7 |

Only n_H=35 and n_L=1 can respect r_L+r_H<=7, with r_H=7. We eliminate this last case without enumerating possible high graphs.

## 4. Tight high-block rank contradicts its row sums

In the remaining case the feature dimension is 7+28=35, exactly the number of high nodes. Let Z be the square matrix whose 35 columns are (u_i,V_2(u_i)). From the preceding homogeneous representation,

    Z^T M Z = 3 I_35,

where M is block diagonal between linear and quadratic coordinates. Because the right side is nonsingular, both Z and M are nonsingular. Multiplication by inverses gives Z Z^T = 3 M^(-1), whose linear-quadratic off-diagonal block is zero. The contraction of the quadratic feature V_2(u_i) with the linear functional representing u_i^T B u_i equals one for every node. Contracting the vanishing cross-block by this functional proves sum_i u_i=0. Consequently C times the all-ones vector is zero.

However every row of C has diagonal 1 and 34 off-diagonal entries of the two values (-1±eta)/2. Its sum must equal

    1−34/2 + a eta/2 = −16+a eta/2,

where a is the integer difference between the counts of the two signs. If this sum were zero in k, then a eta=32=4 in characteristic seven. In particular the residue of a in the prime field F_7 would be nonzero, forcing eta to belong to F_7. But eta²=3, and 3 is nonsquare in F_7. This is a contradiction, valid for any residue field extension in which eta exists. The last size case is impossible, completing the theorem.

## 5. Scope and reproduction

The proof is independent of the number of levels and sign balance, and uses only the one-zero reduced spherical Gram relations and mass equation. At any unramified place v(7)=1, valuations of nonzero F-elements are integers, so the low/high hypothesis is automatic. In a ramified field, the obstruction also applies at any place where all signed defects avoid the intervening positive valuations. A hypothetical solution with algebraic signed defects must therefore have every place above 7 ramified in the common field and at least one signed defect of intermediate valuation at each such place. This is a necessary arithmetic restriction, not a proof that a remaining field supports a solution.

Below is an exact arithmetic verifier for the finite rank table, the low squared-entry residue, high polynomial identity and final prime-field square obstruction. The local matrix proof above is symbolic and does not depend on a computational search.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

assert mod7(F(-7*126,63**2))==6
# Pair arithmetic in F_7[eta]/(eta^2-3), an exact field.
def add(x,y):return tuple((a+b)%7 for a,b in zip(x,y))
def scale(a,x):return tuple(a*b%7 for b in x)
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c+3*b*d)%7,(a*d+b*c)%7)
eta=(0,1);one=(1,0)
assert {i*i%7 for i in range(7)}=={0,1,2,4}
for sign in (-1,1):
    c=scale(pow(2,-1,7),add((-1,0),scale(sign,eta)))
    assert add(add(scale(2,mul(c,c)),scale(2,c)),(-1,0))==(0,0)
assert add(add(scale(2,mul(one,one)),scale(2,one)),(-1,0))==(3,0)
rows=[]
for h in range(0,37,7):
    l=36-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-1)
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    rows.append((h,l,rl,rh,rl+rh))
assert rows==[(0,36,8,0,8),(7,29,7,3,10),(14,22,6,4,10),
              (21,15,5,6,11),(28,8,4,7,11),(35,1,0,7,7)]
assert [row for row in rows if row[-1]<=7]==[(35,1,0,7,7)]
# Every possible high row sign difference is an integer, hence in F_7.
assert all(add((-16,0),scale(a*pow(2,-1,7),eta))!=(0,0)
           for a in range(-34,35,2))
for row in rows:print(row)
print('Tight high row sums cannot vanish; all size cases excluded.')

```

Exact output:

```text
(0, 36, 8, 0, 8)
(7, 29, 7, 3, 10)
(14, 22, 6, 4, 10)
(21, 15, 5, 6, 11)
(28, 8, 4, 7, 11)
(35, 1, 0, 7, 7)
Tight high row sums cannot vanish; all size cases excluded.
```

# Part XIII. Finite Sidon refinement

---

## Source: [sidon-fixed-prefix-span196.md](sidon-fixed-prefix-span196.md)

Source blob: `9d7d3a963fff98d50fee9133db8a6e8a8c8fcf43`.

# Independently verified finite Sidon optimum through appended span 196

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 196. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **263**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263` has 153 distinct positive pairwise differences and appended span 193. The prior [span-195 result](sidon-fixed-prefix-span195.md) proves endpoint 263 is optimal on all smaller spans.

## Exhaustive exact reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 196 at the exact new span; their maximum is 46 since the other twelve sum to at least 150. Enumerate all sorted distinct gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 2637 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=196. Premark all thirteen adjacent gaps as occupied differences. When appending another normalized position, reject if any new nonadjacent difference is already occupied; all new differences from a common endpoint are inherently distinct. This test enumerates exactly all valid internal rulers. Reversal preserves the difference set, and the first independent verifier visits one orientation (last gap larger than first gap), then tests both orientations. It can also reject adjacent pairs whose sum equals an already reserved gap, necessarily a collision. The second verifier performs no reversal pruning; its endpoint-distance and occupied-difference bitsets are shifted exactly using four 64-bit limbs and retain all distances up to 196.

The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 263 with exact appended span 196, test precisely T=13,...,66, i.e. 54 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain. The two independent implementations test every potential shift.

## Independent full census

Both implementations matched all 2637 catalogue row counts and improving-join counts: **1,794,380 oriented rulers, 96,896,520 shift checks, 0 improving joins** below the prior endpoint 263. The optimal value follows by selecting the smallest exact verified endpoint, including the earlier witness. No conclusions follow for bigger spans or the infinite density problem.

SHA256 fingerprints of comma-delimited counts (no final newline): `71340900e1eca45791f3300117ba3820649db2ccf69a15ce8c00d3dce9b3df17`, and count:improvements pairs `8c78214389da5592ea3f60a8d6e820972a48337be7ea39ff824e5f8e0665bcc9`.

## Reproduction

Independent catalogue count and attaining witness check:
```python
D=[[0]*197 for _ in range(14)]; D[0][0]=1
for g in range(7,47):
    for k in range(13,0,-1):
        for s in range(g,197): D[k][s]+=D[k-1][s-g]
assert D[13][196]==2637
W=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=196 and W[-1]==263
```

Independent array reversal verifier (save as verify.cpp, compile C++17 with -O3, run without arguments):
```cpp
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
int L=196,H=263,lo=0,hi=2637;
int g[13], y[14];bool used[512];unsigned adjacency[13];
long long total=0,better=0,sets=0,row_rulers=0,row_better=0;int best=263;
void witness(int t,bool rev){
 int end=t+L;if(end>=best)return;best=end;
 printf("BEST %d T=%d reverse=%d P=",end,t,rev);
 for(int j=0;j<14;j++)printf("%d,",rev?L-y[13-j]:y[j]);puts("");fflush(stdout);
}
void visit(unsigned mask,int k,unsigned lim,int last){
 if(!mask){
  row_rulers+=2;
  for(int t=13;t+L<H;++t){
   bool a=false,b=false;
   for(int j=0;j<14&&!(a&&b);++j){
    int p=t+y[j],q=t+L-y[j];
    a|=used[p]||used[p-1]||used[p-4]||used[p-6];
    b|=used[q]||used[q-1]||used[q-4]||used[q-6];
   }
   row_better+=(!a)+(!b);if(!a)witness(t,false);if(!b)witness(t,true);
  }return;
 }
 if(!(mask&lim))return;
 for(unsigned m=mask&(last<0?8191u:adjacency[last]);m;m&=m-1){
  unsigned b=m&-m;int i=__builtin_ctz(b),p=y[k]+g[i],j=k-1;
  if(k==12&&!(b&lim))continue;
  for(;j>=0;--j)if(used[p-y[j]])break;if(j>=0)continue;
  for(j=0;j<k;j++)used[p-y[j]]=true;
  y[k+1]=p;visit(mask^b,k+1,k?lim:~((b<<1)-1),i);
  for(j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=sets++;if(z<lo||z>=hi)return;
 row_rulers=0;row_better=0;for(int d:g)used[d]=true;
 for(int i=0;i<13;i++){adjacency[i]=0;for(int j=0;j<13;j++)if(i!=j&&!used[g[i]+g[j]])adjacency[i]|=1u<<j;}
 visit(8191,0,~0u,-1);for(int d:g)used[d]=false;total+=row_rulers;better+=row_better;
 printf("ROW %d %lld %lld cumulative=%lld best=%d\n",z,row_rulers,row_better,total,best);fflush(stdout);return;}
 int n=13-k;for(int i=a;n*i+n*(n-1)/2<=rem;i++){g[k]=i;gen(k+1,i+1,rem-i);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);best=H;gen(0,7,L);printf("FINAL spans=%d sets=%lld range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",L,sets,lo,hi-1,total,total*(H-L-13),better,best);}
```

Independent bitset full orientation verifier (same compilation, no arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=196,H=263,lo=0,hi=2637;int best=263;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected final totals: `rulers=1794380 checks=96896520 better=0 best=263`.

Expected canonical row ordered-ruler counts (index 0..2636):
```text
4190,3426,3402,2970,2866,2512,2244,2418,2816,2346,2530,2526,2608,2442,3842,3418,3214,2964,2644,2700
2626,2684,2666,2716,2342,2448,2610,2748,2574,2530,2090,2448,2164,2214,1924,2014,2108,2188,2504,2030
1868,2042,1844,2378,1804,1802,1794,2070,1972,1688,1752,1506,1916,1696,1938,1714,1332,1532,1668,1932
1746,1610,1588,1646,1458,1660,1392,1528,1842,1634,1580,1598,1490,1260,1540,2264,2558,1978,1978,1974
2172,1710,1916,1684,2032,1822,1722,2052,1906,1630,1786,1738,1482,1672,1294,1810,1318,1570,1614,1856
1622,1660,1548,1748,1288,1306,1394,1462,1346,1380,1246,1280,1114,1230,1184,1224,1352,1244,1288,1146
1420,1208,1118,1312,1084,1438,1260,1590,1112,1200,1172,2122,1620,1740,1622,1738,1518,1206,1372,1630
1246,1656,1554,1656,1506,1560,1290,1286,1424,1494,1392,1156,1112,1088,1168,1094,1420,1180,1378,1082
1310,1356,1134,1248,1192,1344,1114,1488,1346,1482,1226,1392,1172,1158,1158,1242,1014,846,1166,1082
782,1002,976,1084,914,986,1092,1156,1070,1092,864,1060,1132,1084,996,1012,1206,950,844,912
952,1150,1238,858,790,1196,1002,1076,908,1084,1028,1034,958,1070,846,998,814,924,1004,840
650,698,708,542,752,2154,2386,2202,2414,2228,2062,1646,1610,1468,1654,1842,1602,2030,1638,1818
1610,1498,1350,1594,1372,1566,1182,1740,1668,1270,1410,1326,1256,1430,1422,1224,1530,1110,1358,1042
1336,1204,1158,1580,1330,1548,1274,1296,1700,1272,1120,956,1030,998,1090,1036,1148,1678,1730,1800
1684,1538,1424,1580,1532,1356,1108,1486,1936,1524,1452,1376,1666,1162,1426,1402,1058,1302,994,1168
1166,1194,1414,1260,1392,1384,1388,1468,922,1036,1190,1134,1362,1172,1132,1170,1054,1128,1068,1086
996,962,998,818,988,876,918,1060,858,1204,1020,1350,1040,1056,924,916,1022,1108,830,676
862,744,894,812,1018,1076,962,1306,938,928,850,852,782,970,910,802,764,584,664,834
738,1342,1036,1218,1266,1086,998,1104,828,942,1436,1232,1218,1092,1124,1018,928,978,1144,976
764,878,904,752,1042,1036,984,1028,1000,1130,996,1068,896,894,890,996,988,806,810,902
786,782,688,592,598,786,716,786,756,746,964,768,900,910,724,674,748,796,694,856
836,918,924,814,934,788,826,858,754,568,512,604,576,894,854,826,602,778,900,864
606,600,704,574,826,744,838,924,986,1054,820,730,712,670,560,702,730,932,1008,774
844,690,754,560,744,554,538,530,548,652,592,740,594,608,596,446,544,378,344,356
986,1350,1292,1166,1134,1032,622,850,846,1192,1160,948,1144,1024,846,874,856,796,934,754
950,1110,1066,918,816,806,944,848,826,1086,796,754,930,1052,872,778,782,622,782,980
934,514,724,786,750,736,698,812,1106,950,1148,770,994,848,908,710,890,1006,938,826
868,806,904,938,754,920,842,1012,890,1170,844,1004,826,886,898,830,898,760,722,756
874,876,754,628,708,692,928,598,718,682,716,842,928,574,566,848,634,650,634,562
606,690,714,578,834,674,614,598,590,516,822,576,532,724,714,586,636,678,568,810
680,712,630,582,788,596,516,490,478,688,704,596,688,546,666,642,638,580,660,518
654,532,604,732,594,612,582,496,616,502,540,510,410,556,502,598,324,458,440,570
492,572,460,508,562,636,532,506,634,542,448,504,452,668,636,460,574,626,602,522
544,616,580,566,478,548,358,490,536,480,464,386,420,532,460,522,604,556,600,448
496,410,442,546,436,650,538,606,472,560,530,538,320,362,588,368,514,432,442,468
358,672,630,778,580,726,570,512,402,856,704,664,624,540,544,418,768,536,826,576
504,718,718,612,674,522,482,512,522,514,590,572,460,358,406,486,564,340,432,488
618,590,620,412,506,416,648,528,604,712,652,486,546,754,538,512,532,432,414,450
554,438,438,492,576,584,610,632,642,458,552,476,578,576,1012,492,564,548,354,492
474,532,398,278,342,262,314,334,278,442,226,264,376,482,430,562,524,400,530,416
608,548,386,330,422,310,324,292,442,238,246,960,1574,1108,1044,1142,792,758,666,1022
1162,1140,1124,968,894,792,662,700,728,746,928,1220,1360,974,808,898,846,972,926,976
610,720,638,654,902,652,596,764,684,944,502,708,852,704,588,1002,878,890,688,866
816,650,736,654,1132,1006,1064,1014,944,1002,818,756,782,782,750,736,742,666,934,644
640,816,684,612,696,962,830,644,644,842,782,692,898,492,764,694,492,552,654,748
564,626,548,626,778,582,870,766,738,672,832,778,712,592,770,788,598,578,606,830
504,482,552,604,410,368,380,880,734,728,834,642,482,594,540,614,812,452,524,650
526,416,482,658,416,500,596,526,426,716,508,478,380,518,468,544,374,420,630,466
470,514,658,456,788,632,652,548,606,502,522,504,498,540,528,444,538,626,386,416
366,580,494,510,586,294,368,436,542,668,476,548,572,712,402,482,536,310,494,342
464,366,466,594,568,740,512,624,540,298,308,676,864,752,818,696,552,642,478,570
482,452,894,750,628,496,470,544,652,482,486,380,404,554,432,402,386,740,638,436
334,576,504,646,420,658,724,478,464,514,478,584,476,520,464,522,360,548,464,576
478,442,694,420,648,672,770,492,508,284,390,468,436,354,336,354,300,470,330,358
272,490,382,532,344,448,640,418,388,372,412,386,330,298,296,308,244,238,194,118
464,496,396,274,218,184,468,384,260,310,420,246,188,154,308,350,282,184,192,312
234,236,270,256,178,138,386,360,334,334,414,386,272,288,186,242,234,322,216,334
246,316,406,298,528,434,522,416,276,274,92,144,134,204,170,192,252,170,292,240
412,272,232,272,86,212,168,202,216,214,424,300,400,300,174,1172,1346,1026,1114,918
676,626,880,906,950,1326,1058,974,840,678,880,892,778,950,1094,1074,684,610,774,922
668,838,732,350,602,792,818,400,474,662,784,410,654,666,450,1470,1012,1030,762,902
972,810,834,890,762,970,706,1124,836,798,712,610,712,658,750,624,604,770,790,568
652,580,1004,938,792,784,736,986,774,628,690,718,816,750,682,762,664,700,676,600
640,682,540,556,694,608,420,552,446,800,616,694,544,706,556,476,444,644,660,714
670,616,556,502,592,428,320,522,508,394,478,546,394,646,746,616,580,682,584,418
448,530,456,498,496,682,508,472,588,344,634,484,520,678,534,394,598,690,634,582
752,298,498,432,396,552,482,472,424,480,378,556,488,408,510,686,472,592,368,698
554,812,688,554,428,454,686,664,522,480,678,398,632,588,368,476,672,582,498,406
610,682,544,524,506,830,542,418,426,488,554,374,848,466,448,536,464,394,514,616
560,344,604,686,558,466,686,620,528,558,378,502,498,688,450,432,282,418,406,324
274,466,256,470,494,564,488,410,288,282,356,382,436,272,238,200,158,376,402,328
258,216,402,266,276,206,350,174,112,404,326,316,224,244,382,332,258,308,294,454
372,330,248,276,288,358,310,292,500,252,350,314,414,338,318,466,346,166,334,212
272,224,158,328,252,258,286,336,144,272,260,332,236,322,328,408,260,246,228,194
112,544,354,428,274,206,266,302,174,168,110,484,372,358,230,350,282,206,178,432
276,196,400,416,278,314,234,240,274,408,378,480,242,240,244,106,242,354,352,158
326,282,308,442,58,100,192,1506,1472,1300,960,906,762,690,910,872,1096,984,812,640
590,600,708,684,618,696,654,628,674,740,764,620,684,470,502,550,804,406,440,658
574,494,414,460,1378,1162,904,986,1042,934,986,912,894,938,854,942,908,786,740,638
862,792,826,588,698,708,688,666,570,538,664,726,628,630,548,534,580,632,470,522
476,616,340,402,528,568,382,726,580,402,438,1010,706,592,650,798,544,728,588,604
586,744,502,576,422,558,676,486,492,450,352,544,456,474,524,664,374,286,532,370
542,352,508,578,290,362,582,460,458,344,706,634,766,710,634,586,554,600,554,636
350,496,554,386,432,380,518,390,864,784,606,652,652,486,398,784,574,586,804,556
646,622,614,508,460,476,554,514,380,526,630,412,356,386,314,262,452,438,422,490
426,366,696,728,748,786,556,570,652,552,584,586,726,302,460,558,392,586,542,354
540,358,356,494,302,412,440,456,392,354,324,194,378,358,306,326,232,454,366,384
292,178,200,198,210,206,276,276,214,160,328,188,174,254,250,390,396,366,320,354
258,428,282,224,258,190,158,370,346,192,256,228,440,280,304,522,354,244,280,192
170,488,316,342,298,300,294,184,190,302,266,288,300,120,146,124,334,206,418,350
538,310,344,530,302,382,220,376,212,420,338,252,266,132,150,538,368,260,214,166
316,296,324,256,260,180,112,334,308,304,278,154,132,556,502,400,346,228,374,368
232,480,358,160,308,1772,1482,1422,1378,980,948,908,1112,1008,1066,1038,1004,772,778,858
902,724,684,846,612,618,572,594,522,556,636,550,686,524,586,606,566,652,784,858
974,730,836,670,732,676,554,652,674,576,580,716,508,756,552,738,680,698,714,430
558,556,574,444,454,448,480,576,430,590,506,318,462,534,402,526,376,826,848,784
758,786,670,582,742,712,600,726,686,604,780,726,584,694,758,816,498,518,410,432
538,502,374,546,492,538,320,378,488,424,380,508,590,368,418,416,408,480,530,486
412,518,362,314,798,730,822,696,760,608,654,570,698,592,552,778,630,692,842,658
444,442,546,534,560,370,518,522,340,320,512,464,538,480,290,768,346,606,398,374
402,518,574,418,502,554,464,358,398,492,498,448,332,296,302,376,296,290,516,488
308,346,144,276,236,188,402,268,278,204,162,196,248,164,342,382,304,158,242,300
280,414,390,176,326,486,474,464,526,274,242,460,408,324,364,424,300,230,290,342
214,352,268,330,172,260,322,416,286,292,380,288,386,280,122,478,502,420,334,338
286,278,240,352,256,422,308,206,288,154,424,294,286,358,340,428,218,586,506,470
446,352,328,382,280,130,210,102,388,350,382,346,1578,1356,1148,990,924,834,862,890
878,1446,1180,1190,872,920,918,1134,1174,1096,766,772,960,886,822,658,744,630,846,610
734,680,798,802,738,542,782,810,512,752,678,674,842,678,482,654,608,592,500,634
610,876,764,434,596,640,640,440,712,500,562,540,524,600,506,576,468,382,402,404
490,294,410,394,432,478,340,342,370,328,440,228,406,504,362,526,328,358,368,360
466,346,360,304,244,224,364,174,226,338,242,248,290,778,600,730,618,512,720,698
798,572,654,584,512,440,666,766,862,790,674,722,520,560,658,510,560,652,432,490
384,560,508,380,348,370,310,400,436,364,486,266,310,298,390,272,396,456,216,314
386,512,318,548,310,452,248,380,212,398,272,106,140,154,282,288,528,282,298,192
300,486,404,450,220,272,552,514,376,302,438,370,332,180,142,152,358,200,526,344
364,326,294,392,306,194,550,502,404,336,408,156,460,442,544,422,404,312,312,344
332,296,350,140,440,454,514,482,512,284,186,1616,1536,1102,1154,1048,1144,896,868,1146
854,736,796,748,760,518,966,818,740,788,768,892,692,564,530,604,594,486,1014,880
890,782,832,664,878,586,728,580,640,748,590,708,630,564,616,508,604,656,498,418
394,330,474,436,468,782,798,614,802,646,706,732,696,698,730,660,724,522,502,736
546,658,576,444,474,404,602,532,716,578,578,526,506,424,406,508,360,562,418,402
402,458,400,320,546,318,432,322,284,342,312,276,310,388,300,306,348,250,296,390
240,434,408,390,354,392,384,474,374,386,474,326,280,350,266,268,332,294,266,346
362,180,510,302,266,364,424,510,518,296,330,368,250,426,372,372,186,392,420,520
492,266,254,400,370,314,410,430,566,384,302,638,466,244,384,450,526,528,412,518
600,408,506,1548,1462,1388,1116,1076,932,886,792,1120,940,958,800,776,590,1088,842,758
718,646,864,606,592,574,572,1012,866,748,714,716,766,830,748,796,758,650,592,598
600,666,682,610,558,612,416,500,444,430,628,338,510,320,450,576,544,402,560,412
340,380,370,478,292,288,296,290,356,424,308,308,272,498,430,398,462,508,476,404
480,332,396,372,332,384,330,280,314,436,312,192,140,374,372,510,418,472,544,452
464,268,430,332,378,384,130,136,370,374,472,408,428,496,524,338,312,312,192,424
350,356,534,588,480,432,500,438,398,490,428,608,552,454,518,552,736
```

All rows had zero improving joins.

# Part XIV. Continuous sparse-half refinement

---

## Source: [g2-sparse-half-minimum-0545.md](g2-sparse-half-minimum-0545.md)

Source blob: `3818e1ed6a4cadebe656c2518a8cf2aa8668cc07`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0545

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.055 paper](g2-sparse-half-minimum-055.md). For every real vector $w$ with $w_v ≥ 109/2000 = 0.0545$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.055**, whose 52,341,991-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(346/340)^{11} ≈ 1.2122$, roughly 21.2%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 545 and use the upper gates

```
U = (1597,1597,1234,1651,1234,1234,1234,1234,1234,1234,1651,1234).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 545 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,605. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[545,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 550, apply the prior floor-0.055 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least seven edges have cost at least 7 × 545² = 2,079,175, above threshold; six edges give only 1,782,150, so six-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 64,151,599 |
| Directly certified leaves | 24,085,116 |
| Leaves inherited from previous 0.055 theorem | 7,990,684 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,605 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0545.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-0545.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.055 theorem. Re-run its standalone verifier when independently checking the full proof chain.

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
const int threshold=2000000,total=10000,half=5000,base=545,previous=550;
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
 W lower,upper={1597,1597,1234,1651,1234,1234,1234,1234,1234,1234,1651,1234}; lower.fill(base);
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
 assert(nodes==64151599&&direct==24085116&&inherited==7990684&&empty==0&&largest==1999999&&max_gate==1999605);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

# Part XV. Refined graph-incidence cyclic gaps

---

## Source: [base3-cycle-exact-gap-sparse-exceptions.md](base3-cycle-exact-gap-sparse-exceptions.md)

Source blob: `b80a63ca2c2daa8de74e07517040da916d929ac5`.

# Base-three cycle encoding: exact cyclic floor gaps with only linearly many short-atom exceptions

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact refinement of the graph-incidence construction. No external priority claim.

## Theorem

For N≥5, construct a cycle with N vertices and N edges. Assign its consecutive edges the powers of three in the exponent order
\[
0,2,4,\ldots,\quad 1,3,5,\ldots
\]
(each exponent from 0 to N−1 occurs once). Assign one signed edge entry P_e=2w_e and one signed vertex entry Q_v=−∑_{e∋v}w_e, where w_e is the edge weight. Let X be the reduction of all 2N indexed entries modulo m.

Then:
- for every m≥3^N, X is primitive, I(X)=1, and L(X)≥N/2;
- for every m>3^N outside an explicit set E_N of precisely 2N+3 integers in (3^N,2·3^N], every usable atom has length at least four and L(X)=N/2 exactly;
- in particular exact equality holds at m=3^N+1 and m=3^N+2, and at every m>2·3^N. For odd N it also holds at all m=3^N+j for 1≤j≤8.

Here L is the real atom-configuration LP optimum and I the integer zero-sum partition optimum. The exact floor gap in the nonexceptional cases is floor(N/2)−1. These are growing-modulus statements, not fixed-modulus unboundedness.

The exceptional set characterizes the presence of a balanced supported multiset of length at most three, not necessarily a strict change in the actual LP optimum. We make no claim that L>N/2 at every exceptional modulus.

## 1. Primitive target and fractional four-atom cover

Adjacent exponents in the prescribed cycle order differ by at least two: within each parity block the difference is two, and the two block transitions have differences at least three for N≥5. Let
\[
a=3^{N-1},\qquad M=3^N=3a.
\]
The positive total of the edge entries and absolute negative total of the vertex entries are both 2∑_{j=0}^{N−1}3^j=M−1. Thus when m≥M every indexed subset of X has signed magnitude below m. Its residue sum vanishes precisely when its signed sum is zero.

For selected-entry indicators y_e,y_v∈{0,1}, the signed sum is
\[
\sum_{e=uv}(2y_e-y_u-y_v)3^{j(e)}.
\]
Each coefficient lies in [−2,2]. The highest nonzero digit of magnitude at least 3^j exceeds the total lower-digit magnitude 2∑_{i<j}3^i=3^j−1, so signed sum zero implies all coefficients zero. The equalities 2y_e=y_u+y_v force the three binary indicators equal at every edge. Connectedness forces all indicators zero or all one. Hence X is primitive and I(X)=1.

For each vertex v, the four-entry multiset A_v consisting of two Q_v copies and its two incident P_e entries is balanced. Its positive and absolute negative totals are 2∑_{e∋v}w_e≤M−1<m, so every indexed submultiset has signed magnitude below m. Its digit equations are 2y_e−c=0 on the incident edges, where c∈{0,1,2} counts the vertex copies. They force either all entries or none. Thus A_v is primitive. Half of every A_v gives precisely X because every edge has two incident vertices. The configuration LP therefore has value at least N/2.

All arguments are on indexed entries before residue projection, and remain valid if residue labels coincide. Every projected submultiset can be lifted to an indexed selection.

## 2. No balanced signed-integer multiset of length at most three

All signed entries are nonzero. A multiset of at most three signed entries summing to zero must contain both signs.

A pair would require a vertex magnitude (sum of two distinct powers of three) to equal an edge magnitude (twice one power). Their ordinary base-three expansions differ, impossible.

For one negative and two positive entries, if the two positive entries use different exponents their sum has two digits equal to two and cannot equal a sum of two distinct powers. If the two positive entries use the same exponent j, their sum is 4·3^j=3^j+3^{j+1}. These are consecutive powers and cannot be the two incident weights of a vertex under our edge ordering.

For two negatives and one positive, the negative magnitude is a sum of four powers, each exponent occurring at most twice (each individual vertex entry contains two distinct weights). There is no base-three carry, so its digit sum is four, whereas a single positive edge entry has digit sum two. They cannot be equal.

Thus no nonempty signed-integer multiset of length at most three sums to zero.

## 3. Complete set of possible short modular wraps

Every signed entry has absolute value at most 2a; hence any selection of at most three entries, allowing repeated entries, has absolute sum at most 6a=2M. For m>M we have 2m>2M. In view of the previous section, a supported balanced multiset of length at most three exists modulo m exactly when m equals an absolute nonzero signed sum of at most three entries. It suffices to classify such absolute sums strictly exceeding M=3a.

Let the two edge weights neighboring the largest weight a in the cycle be p=a/9 and q, where q=1 if N is even and q=3 if N is odd. This follows directly from the prescribed parity-block order. In particular p>q for N≥5. Write b_v=−Q_v for the sum of the two weights incident to vertex v.

### All-positive selections

With at most two positive entries, the only way to exceed 3a is to take the largest edge entry 2a twice, yielding 4a. With three positive entries:
- if at least two are the largest, their sum is 4a+2·3^j for some exponent j∈{0,...,N−1};
- if exactly one is the largest, to exceed 3a both others must be the next largest 2a/3, because if either is smaller it is at most 2a/9 and the sum is at most 2a+2a/3+2a/9<3a; taking both next largest gives 10a/3;
- with no largest entry, the sum is at most 2a.

Hence the positive wrap set is exactly
\[
E_{+}=\{4a,10a/3\}\cup\{4a+2\cdot3^j:0\le j<N\}.
\]
These N+2 integers are distinct.

### All-negative selections

The two vertices incident to edge a have magnitudes a+p and a+q, each at most 10a/9. All other vertex magnitudes are at most a/3+a/9=4a/9. With at most two negative entries, the absolute sum is at most 20a/9<3a. With three, if any comes from a vertex not incident to a, the absolute sum is at most 20a/9+4a/9=8a/3<3a. Therefore every absolute negative sum exceeding 3a uses three vertex entries from the two endpoints of edge a. Repeated entries are allowed. Its value is
\[
E_{-}=\{3a+jp+(3-j)q: j=0,1,2,3\}.
\]
These four integers are distinct and lie strictly above 3a and at most 10a/3. The last one, at j=3, is 10a/3. Hence the intersection with E_+ is exactly that one value.

### Mixed-sign selections

A selection of one positive and one negative has absolute sum below 3a; either side alone is at most 2a. With two negative and one positive, the negative magnitude before subtracting the positive term is at most 20a/9<3a, and the positive magnitude is at most 2a. Thus neither can wrap.

With two positive and one negative, the negative magnitude is less than 3a. The positive sum can exceed 3a only if both positive entries are the largest 2a; otherwise it is at most 2a+2a/3<3a. Subtracting b_v from 4a leaves a value above 3a exactly when b_v<a, that is, when v is not incident to edge a. Hence the mixed wrap set is
\[
E_{\pm}=\{4a-b_v: v\text{ not incident to edge }a\}.
\]
The N−2 values are distinct because each b_v is the sum of a unique pair of distinct powers of three, whose base-three digits identify the pair. They lie strictly below 4a and at least 4a−4a/9=32a/9>10a/3. Hence this set is disjoint from E_+ and E_-.

Combining the three exhaustive signed cases,
\[
E_N=E_+\cup E_-\cup E_{\pm},\qquad |E_N|=(N+2)+4+(N-2)-1=2N+3.
\]
Every listed value is attained by an explicit short multiset, and no other absolute sum above 3a is possible. This is the exact short-wrap set.

The smallest member of E_N is 3a+3q. Indeed the least all-negative value is 3a+3q; the other sets start at 10a/3 and 32a/9, respectively. For N≥5 these exceed 3a+3q because a≥81 and q≤3. Thus M+1 and M+2 always avoid E_N, and for odd N q=3 so M+1 through M+8 all avoid it.

## 4. Exact LP value outside the exceptions

For m>M outside E_N, no balanced multiset supported on X has length one, two or three. Nonnegative LP coefficients cannot use absent support residues, so every usable atom has length at least four. The multiplicity sum gives L(X)≤2N/4=N/2. The fractional four-atom cover attains equality. Together with I(X)=1, this establishes the exact floor gap.

This improves the earlier exact cycle modulus scale from base seven to base three: exact L=N/2 already holds at m=3^N+1, with only 2N+3 possible short-atom exceptions throughout the interval above 3^N and with unconditional exactness for m>2·3^N. For each sufficiently large modulus one may choose an N obeying this unconditional threshold to obtain a logarithmically growing exact gap lower bound. The fixed-modulus upper bound from the earlier graph construction paper is unaffected.

## Supplementary exact replay

The following standalone standard-library verifier independently enumerates all signed short multisets, checks the explicit exceptional-set formulas, verifies primitive targets and atom covers at several moduli, and checks absence/presence of short modular balanced multisets around the exceptional values. The finite checks supplement the complete algebraic proof.

```python
from itertools import combinations,combinations_with_replacement as cwr
from collections import Counter
from fractions import Fraction as F
def data(N):
    exps=list(range(0,N,2))+list(range(1,N,2))
    assert all(abs(exps[i]-exps[(i+1)%N])>=2 for i in range(N))
    w=[3**j for j in exps]
    P=[2*r for r in w]
    b=[w[v-1]+w[v] for v in range(N)]
    S=P+[-r for r in b]
    a=3**(N-1);M=3*a
    j=w.index(a)
    p,q=sorted((w[j-1],w[(j+1)%N]),reverse=True)
    assert p==a//9 and q==(1 if N%2==0 else 3)
    Ep={4*a,10*a//3}|{4*a+2*3**i for i in range(N)}
    En={3*a+j*p+(3-j)*q for j in range(4)}
    Em={4*a-r for r in b if r<a}
    E=Ep|En|Em
    assert len(Ep)==N+2 and len(En)==4 and len(Em)==N-2
    assert Ep&En=={10*a//3} and not Em&(Ep|En)
    assert len(E)==2*N+3 and min(E)==M+3*q
    short=[sum(t) for k in range(1,4) for t in cwr(S,k)]
    assert 0 not in short
    assert {abs(v) for v in short if abs(v)>M}==E
    assert all(abs(v)<=2*M for v in short)
    return w,S,M,E
def primitive(X,m):
    return sum(X)%m==0 and all(sum(s)%m
        for k in range(1,len(X)) for s in combinations(X,k))
def verify_cover(w,S,m):
    N=len(w);X=tuple(r%m for r in S)
    assert primitive(X,m)
    c=Counter()
    for v in range(N):
        Q=S[N+v]
        A=tuple(r%m for r in (Q,Q,2*w[v-1],2*w[v]))
        assert primitive(A,m)
        for r in A:c[r]+=F(1,2)
    assert c==Counter(X)
for N in range(5,13):
    w,S,M,E=data(N)
    for m in {M+1,M+2,2*M+1}|E:
        short=[sum(t) for k in range(1,4) for t in cwr(S,k)]
        assert any(v%m==0 for v in short)==(m in E)
    if N<=8:
        for m in (M,M+1,2*M+1):
            verify_cover(w,S,m)
    print(N,len(E),min(E)-M)
print("exact wrap sets and small primitive/cover checks passed")
```

Expected first three columns for N=5 through 12: (5,13,9), (6,15,3), (7,17,9), (8,19,3), (9,21,9), (10,23,3), (11,25,9), (12,27,3).

# Part XVI. Local midpoint-valuation obstruction

---

## Source: [r8-positive37-one-zero-four-midpoint-valuations.md](r8-positive37-one-zero-four-midpoint-valuations.md)

Source blob: `4f5ca4befe4e718f9e5d68ccd88bb7d2a9abf230`.

# At least four midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field and rank obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Previous seven-adic residue-rank obstruction](r8-positive37-one-zero-seven-adic-residue-rank.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose all signed nonzero defects lie in a common real number field F. At every place v of F above 7, with integer normalization e=v(7)>0, at least four of the 36 defects must have exactly v(rho_i)=e/2. In particular every such place must have even ramification index. The result does not require sign balance, and is a necessary arithmetic condition rather than a construction or a complete rank-37 obstruction. It strengthens the preceding condition of ramification and some intermediate positive valuation.

## 1. Gram and weighted identities

The established reduction supplies 36 unit vectors in seven real dimensions, signed nonzero defects rho_i, and weights alpha_i=(35+rho_i²)^(-1) of total one. The ordinary Gram matrix G has rank at most seven, diagonal one, and distinct entries

    G_ij=(-7 ± sqrt(D_ij))/63,   D_ij=14(35−9rho_i rho_j).

We also need the scalar identity sum alpha_i rho_i=0. For completeness, the feature vector

    phi(x)=(1, sqrt(7)x, sqrt(63/2)(xx^T−I/7))

has Gram K(c)=(63c²+14c−7)/2, as the final block uses the Frobenius inner product. With W=diag(alpha_i) and Phi the feature matrix, the reduction gives Phi^T Phi=W^(-1)−rho rho^T. Since sum alpha_i rho_i²=36−35=1, this matrix annihilates W rho. Its real positive-semidefinite Gram form therefore implies Phi W rho=0. The constant coordinate is precisely sum alpha_i rho_i=0.

Extend the valuation v to a finite extension containing all Gram entries, a fourth root of 7, square roots of the rho_i and (when needed below) a square root of −5. The value on F is unchanged, though extended valuations may be fractional. Write k for the residue field of characteristic seven. Partition nodes into low (v(rho_i)<e/2), middle (v(rho_i)=e/2), and high (v(rho_i)>e/2), with sizes l,m,h. Let t_i=rho_i/sqrt(7) using the square of the selected fourth root of 7, so t_i has negative, zero, or positive valuation in the respective groups. For middle i write u_i for the nonzero residue of t_i.

## 2. Scaled Gram and residue blocks

For low nodes define delta_i=7^(1/4)/sqrt(rho_i), and for middle and high nodes set delta_i=1. All entries of the scaled matrix G'=diag(delta) G diag(delta) are integral, as checked below. Its reduction R over k is symmetric of rank at most seven. This follows because scaling preserves the rank of G, and reduction of integral entries cannot increase rank.

For two low nodes the product valuation p=v(rho_i rho_j) is strictly less than e. The radical has valuation (e+p)/2 and dominates the constant −7 in the numerator, yielding v(G_ij)=(p−e)/2 for distinct nodes. Thus low-low scaled entries have valuation zero off the diagonal; their squares have residue −2/9=6, since

    7D_ij/(63² rho_i rho_j)=7*490/(63² rho_i rho_j)−7*126/63²

has first term of valuation e−p>0. Diagonal scaled entries have valuation e/2−v(rho_i)>0. Hence the low block S satisfies S∘S=6(J−I), where the circle denotes entrywise multiplication.

For low i and middle j, the product valuation p<e again. The single scaling delta_i gives entry valuation zero, and its square has residue 6u_j, which is nonzero. This follows from the low-low calculation with the second scaling factor omitted: in the extended field one may set delta_j^2=7^(1/2)/rho_j=1/t_j for this calculation, and then remove it to multiply the reduced square by u_j.

For low i and high j, if p<e the scaled entry valuation is v(rho_j)/2−e/4>0; if p>=e then G_ij is integral and delta_i has strictly positive valuation. Thus the low-high block reduces to zero.

For two nodes from the middle or high groups the product valuation is at least e; the original G entries are integral. In their residue block C the diagonal is one. Set u_i=0 for high nodes. For distinct i,j in this block,

    (2C_ij+1)²=3−4u_i u_j,
    2C_ij²+2C_ij−1=−2u_i u_j.

Indeed D_ij/49=10−18 t_i t_j has residue 3−4u_i u_j, and G_ij=(-1 ± sqrt(D_ij/49))/9 reduces with denominator 2. In particular, any off-diagonal pair with at least one high node has the two possible values (-1 ± eta)/2, eta²=3. This establishes all claimed residue formulas and integrality.

## 3. External rank constraints for m<=3

Restrict R to low and high nodes only. This principal submatrix is block diagonal, so r_L+r_H<=7, where the ranks are those of the low and high residue blocks. The entrywise square of a rank-r matrix has rank at most r(r+1)/2, by expanding squared entries in pairs of intermediate coordinates of a rank factorization. Thus for l>0,

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2.

For l=0 the left side is zero. For the high block the polynomial 2c²+2c−1 vanishes off-diagonal and equals 3 on the diagonal. Factor a symmetric rank-r_H matrix as U^T B U with B nonsingular symmetric, by quotienting the coordinate space by the radical of its bilinear form. If x_i are its coordinate columns, x_i^T B x_i=1. The polynomial is a block-diagonal bilinear pairing of linear features x_i and homogeneous quadratic monomials V_2(x_i): the linear part is 2c and the quadratic part is 2c²−(x_i^T B x_i)(x_j^T B x_j). Its full rank gives

    h <= r_H(r_H+3)/2.

For m=0,1,2,3, with l+h=36−m, these two inequalities and r_L+r_H<=7 give exactly the following size possibilities, by direct bounded integer enumeration (the embedded verifier checks all cases):

| m | possible (l,h) | r_H |
|---:|---|---:|
| 0 | (1,35) | 7 |
| 1 | (1,34), (0,35) | 7 |
| 2 | (1,33), (0,34) | 7 |
| 3 | (1,32), (0,33) | 7 |

When m>0 and l=1, the low node has zero pairing with every high node, but nonzero pairing with every middle node. This is impossible: R has rank at most seven and its high block has rank seven, so in a nondegenerate rank-seven bilinear representation of R the high vectors span the space. A vector perpendicular to all high vectors must be zero and cannot pair nontrivially with a middle vector. Therefore if 1<=m<=3, necessarily l=0 and h=36−m.

## 4. Tight high feature rank excludes m=0,1,2

Represent R using a nondegenerate symmetric bilinear form B in dimension seven (the high block has rank seven). If x_i are the coordinate vectors, the high and middle vectors have norm one. Their feature vectors z(x_i)=(x_i,V_2(x_i)) live in dimension 7+28=35. There is a degree-block-diagonal pairing M on these features representing 2c²+2c−1, as in Section 3. Any 35 high or middle nodes with at most one middle node have pairwise feature Gram 3I_35: all distinct pairings involve a high node and vanish, while diagonal pairing is 3.

If such a selection exists, its square feature matrix Z satisfies Z^T M Z=3I, so Z and M are nonsingular and Z Z^T=3M^(-1). The linear-quadratic off-diagonal block is zero. Contracting the quadratic block with the linear functional representing x_i^T B x_i=1 gives sum of the 35 coordinate vectors equal to zero. For any selected high row, all its 34 off-diagonal inner products belong to the two values (-1 ± eta)/2, and its total row sum must be

    1−34/2 + a eta/2 = −16+a eta/2,

where a is an integer. Vanishing would require a eta=32=4 in k, with nonzero a in the prime field F_7. This would force eta in F_7, impossible because eta²=3 and 3 is nonsquare there. Thus no such selection of 35 nodes exists.

For m=0 the table already supplies 35 high nodes. For m=1 it gives 35 high nodes after l=0, and for m=2 it gives 34 high plus a selected middle node. Each case is excluded. This proves in particular the stronger midpoint existence condition, with no assumption of unramified residue degree.

## 5. Three midpoint nodes force a repeated singular residue

Suppose m=3. The table and rank argument give l=0,h=33. The 33 high feature vectors span a 33-dimensional subspace on which the pairing M is nondegenerate, since their Gram is 3I_33. Each of the three middle feature vectors is orthogonal to that subspace. Its orthogonal complement has dimension two (the 33 pairing functionals are independent), even without separately assuming M is nonsingular on the full feature space.

We claim three distinct unit coordinate vectors x_1,x_2,x_3 over k cannot have linearly dependent feature vectors z(x_i). Two proportional features give x_1=a x_2 and V_2(x_1)=a V_2(x_2), which imply a²=a and hence a=1 (the quadratic vector of a nonzero coordinate vector is nonzero). Thus a minimal dependence among three distinct features would involve three nonzero coefficients a_i. The quadratic part of their dependence gives X diag(a_i) X^T=0, for X with these three coordinate columns. Its row space is totally isotropic for a nonsingular diagonal bilinear form on k³, and consequently has dimension at most one: it lies in its orthogonal complement, of dimension three minus its dimension. Hence all x_i are proportional; the unit norm allows only two possible proportionality constants, 1 and −1 relative to any one of them. This is impossible for three distinct vectors and proves the claim.

Therefore at least two of the three middle coordinate vectors coincide. Their inner product is one; by the residue polynomial relation, their associated u_i u_j equals −3/2=2 in k. If all three coordinate vectors coincide, every pair of middle u_i has product 2, so all u_i are equal and square to 2. If exactly two coincide, their pairings with the third coincide. Comparing the corresponding residue polynomial equations and using the third u_i!=0 shows the repeated pair have equal u values, again with square 2. Thus at least two midpoint defects have the same residue u with u²=2; both have singular reduced weight denominators 5+u²=0.

## 6. Pole cancellation excludes the last three-node case

Write b_i=7alpha_i=(5+t_i²)^(-1). The exact mass and defect equations are

    sum b_i=7,   sum t_i b_i=0.

All high nodes have b_i integral reducing to 1/5 and t_i b_i reducing to 0. A middle node is nonsingular precisely when its residue w satisfies w²!=2; then its b_i is integral with residue 1/(5+w²). For singular middle nodes, choose t_0 in the finite extension with t_0²=−5 and residue u. A singular node is near one of the two roots ±t_0 and has residue ±u. Its b_i has strictly negative valuation but

    t_i b_i = epsilon t_0 b_i + 1/(t_i+epsilon t_0),    epsilon in {+1,−1},

where the second term is integral with residue 1/(2epsilon u). This identity follows directly by factoring t_i²+5=(t_i−epsilon t_0)(t_i+epsilon t_0).

Let B_+ and B_- be the sums of b_i over these two singular groups. The mass equation shows B_++B_- is integral. The defect equation and displayed identity show t_0(B_+−B_-) is integral, since all other terms are integral. As t_0 and 2 are units, both B_+ and B_- are integral. In particular an isolated singular node of either residue sign is impossible, because its b_i individually has negative valuation.

The repeated pair in Section 5 belongs to the same singular group of residue u. There are 33 high nodes, with total b_i residue 33/5=1 in characteristic seven. The third middle node cannot be singular with opposite residue, since it would be an isolated singular group.

If all three are singular of residue u, their aggregate b sum B has residue −1 by the mass equation. In the defect equation their contribution has residue uB+3/(2u). Setting it to zero would yield −2u²+3=−1=0 in k, impossible.

If the third middle node is nonsingular of residue w, then w!=0 and w²!=2. Let A=1/(5+w²). The repeated-pair aggregate B now has residue −1−A. Reducing the defect equation yields

    −u−u A + 1/u + w A =0,
    (w−u)A = u−1/u = 1/u.

Here u²=2. Also 5=−u² in k, so (w−u)A=1/(w+u), with denominators nonzero since w²!=2. Thus 1/(w+u)=1/u, forcing w=0, again impossible. Both cases contradict m=3, proving the theorem.

## 7. Scope and reproduction

All residue arguments apply in arbitrary characteristic-seven residue extensions; no hypothesis on the residue degree is needed. For every place above 7 of any common number field containing the signed defects, a hypothetical one-zero design must have even ramification index and at least four exact half-valuation defects at that place. This local necessary condition does not address the survival of four or more midpoint nodes, fields not containing algebraic defects, the zero-free branch, or an unrestricted rank-37 impossibility.

The following exact arithmetic verifier checks every size possibility, the prime-field constants, and the terminal residue identities. The symbolic feature and pole cancellation arguments above are independent of a numerical search.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

assert mod7(F(-7*126,63**2))==6
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert 32%7==4 and (-16)%7!=0
assert mod7(F(-3,2))==2
assert mod7(F(33,5))==1
assert (-2*2+3)%7!=0
assert (2-1)%7==1
expected={0:[(1,35)],1:[(1,34),(0,35)],2:[(1,33),(0,34)],3:[(1,32),(0,33)]}
for m in range(4):
    cases=[]
    for h in range(37-m):
        l=36-m-h
        rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
        rh=next(r for r in range(37) if r*(r+3)//2>=h)
        if rl+rh<=7:
            assert rh==7
            cases.append((l,h))
    assert cases==expected[m]
    print('m=',m,'possible low/high sizes:',cases)
# Check the same-sign pole identities symbolically by the quadratic relation t0²=-5;
# (t-t0)(t+t0)=t²+5, so multiplying
# t/(t²+5)=t0/(t²+5)+1/(t+t0)
# by the denominator is exact. In the residue field u²=2, the all-singular
# equation reduces after multiplication by 2u to -2u²+3=-1.
print('Three same-sign poles: multiplied residue',(-2*2+3)%7)
# The nonsingular third-node equation is 1/(w+u)=1/u; clearing its nonzero
# denominators gives w=0, contrary to the defining nonzero midpoint residue.
print('All cases with fewer than four midpoint valuations excluded.')

```

Exact output:

```text
m= 0 possible low/high sizes: [(1, 35)]
m= 1 possible low/high sizes: [(1, 34), (0, 35)]
m= 2 possible low/high sizes: [(1, 33), (0, 34)]
m= 3 possible low/high sizes: [(1, 32), (0, 33)]
Three same-sign poles: multiplied residue 6
All cases with fewer than four midpoint valuations excluded.
```

# Part XVII. Block encoding growth bound

---

## Source: [block69-path-gap-lower-bound.md](block69-path-gap-lower-bound.md)

Source blob: `7eea172ba633f9325caa75e2cf5dbeb66331b50d`.

# A block-69 path encoding improves logarithmic cyclic floor-gap growth

**Group 13 collective research credit · Working paper · December 24, 2026.** Constructive lower bound; no optimality or external priority claim.

## Theorem

For integers r≥1 and 0≤s≤3, every cyclic modulus
\[
m\ge 69^r3^s
\]
admits a primitive balanced multiset X with length 8r+2s+1, integer zero-sum partition optimum I(X)=1, and real atom-configuration LP optimum L(X)≥(4r+s+1)/2. In particular
\[
\lfloor L(X)\rfloor-I(X)\ge
\left\lfloor\frac{4r+s+1}{2}\right\rfloor-1.
\]

Taking s=0 and r=floor(log_69 m) gives an asymptotic lower coefficient 2/log 69 in natural-log units, greater than the earlier base-three path coefficient 1/(2 log 3), since 69<3^4=81. This remains a lower bound across growing moduli and does not assert unbounded gap at any fixed modulus. The exact LP optimum on this new family is not established.

## 1. A four-edge primitive gadget

Consider a path with ordered edge weights (1,8,22,3). For each edge use one positive signed entry P_e=2w_e, and for each vertex use one negative signed entry Q_v=−∑_{e∋v}w_e.

The positive entries have magnitudes (2,16,44,6) and the negative entries magnitudes (1,9,30,25,3). Both totals are 68. The positive subset sums are exactly
\[
0,2,6,8,16,18,22,24,44,46,50,52,60,62,66,68.
\]
The negative-magnitude subset sums are exactly
\[
0,1,3,4,9,10,12,13,25,26,28,29,30,31,33,34,
35,37,38,39,40,42,43,55,56,58,59,64,65,67,68.
\]
Their intersection is {0,68}. Since all magnitudes are positive, only the empty selections and the full selections have equal sums. Thus this signed-indexed multiset is primitive for ordinary signed-integer balance.

Equivalently, if the binary edge and vertex indicators on this four-edge path satisfy
\[
\sum_{e=uv}(2y_e-y_u-y_v)w_e=0,
\]
then all its nine indicators are zero or all one. This is the local implication used in the concatenated construction.

## 2. Concatenating scaled blocks

Form a path with 4r+s edges. For block j=0,...,r−1, assign its four consecutive edges weights
\[
69^j(1,8,22,3).
\]
Consecutive blocks share one boundary vertex. If s>0, append s terminal edges with weights 69^r3^i for i=0,...,s−1. There are 4r+s+1 vertices. Introduce one signed edge entry P_e=2w_e and one signed vertex entry Q_v=−∑_{e∋v}w_e as before, and reduce modulo m.

The positive and absolute negative totals coincide and equal
\[
68\sum_{j=0}^{r-1}69^j+2\cdot69^r\sum_{i=0}^{s-1}3^i
=69^r3^s-1<m.
\]
Every indexed target subset therefore has signed sum of magnitude below m, and balance modulo m is equivalent to signed sum zero.

For binary edge and vertex indicators, write its signed sum as
\[
\sum_{j=0}^{r-1}69^j d_j+69^r\sum_{i=0}^{s-1}3^i c_i,
\]
where d_j is the weighted signed digit of the j-th local four-edge block and |d_j|≤68 (each local edge coefficient lies in [−2,2]); the terminal c_i are integers in [−2,2]. If this total vanishes, reducing modulo 69 gives d_0≡0 mod 69, thus d_0=0. Repeated division by 69 gives d_j=0 for every block. The local primitive implication then forces every indicator in a block equal. Shared vertices force equality between neighboring blocks.

For the terminal segment, the remaining sum ∑3^i c_i=0 implies each coefficient c_i=0, since a highest nonzero digit would dominate all lower magnitudes, at most 2∑_{j<i}3^j=3^i−1. Therefore at each terminal edge 2y_e=y_u+y_v, forcing all three binary indicators equal. The first terminal vertex is shared with the preceding block, tying the entire path together.

Consequently the only indexed balanced subsets are empty and full. The target is primitive and I(X)=1. This proof uses indexed labels, so coincidences after residue projection cannot invalidate it: any submultiset of the projected target has an indexed realization.

## 3. Fractional atom cover

For each vertex v, form A_v from two copies of Q_v and one copy of each incident P_e. Its ordinary signed sum is zero; its positive total and absolute negative total are each 2∑_{e∋v}w_e<m. Thus its modular balance is exact.

We need only that each A_v is a nonempty balanced multiset. If any A_v is nonprimitive, partition it into primitive atoms by recursively removing inclusion-minimal nonempty balanced submultisets. Half of every A_v reproduces the signed-indexed target, because each negative vertex entry is counted twice in its own multiset and every positive edge entry once at each endpoint. The same multiplicity equality holds after projecting to residues. Replacing each A_v by its atom partition with coefficient 1/2 preserves feasible LP constraints and cannot reduce objective. There are 4r+s+1 vertices, so L(X)≥(4r+s+1)/2.

In fact each A_v is primitive: an endpoint atom has two negative copies of magnitude w and one positive 2w, and an interior atom has two negative copies of magnitude w+w' plus positives 2w,2w' with w≠w'. A proper balanced subset with exactly one negative copy would require a positive subset sum w+w', possible only if w=w'; with zero or two negatives only empty or full balances. No wrap occurs because the positive and absolute negative totals are below m. Adjacent weights are distinct in the construction, including each block transition and the terminal segment. This strengthens the description to an explicit half-cover by primitive atoms, though the lower bound above did not require it.

## 4. Asymptotic comparison

For arbitrary sufficiently large m, choose r=floor(log_69 m), and choose the largest s∈{0,1,2,3} satisfying 69^r3^s≤m. The theorem then gives a concrete lower bound on the largest additive floor gap in that modulus. In particular already with s=0 the bound is 2floor(log_69 m)−1, which has leading coefficient 2/log 69. The earlier all-modulus path bound had leading coefficient 1/(2 log 3). The effective weight-base per edge is 69^{1/4}<3.

No assertion is made that the local gadget, the concatenation construction, or this asymptotic coefficient is optimal. The general fixed-modulus bound proved previously still applies.

## Independent exact replay

The following standard-library check regenerates the local subset-sum intersection, constructs the concatenated signed-indexed targets, tests all indexed subsets of the smaller examples, verifies every vertex atom, and checks the exact fractional covers. It also uses independent positive/negative subset-sum bitsets for larger concatenations. The all-parameter proof above does not depend on these finite spot checks.

```python
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
def ss(a):
    return {sum(t) for k in range(len(a)+1) for t in combinations(a,k)}
assert ss((2,16,44,6))&ss((1,9,30,25,3))=={0,68}
def primitive(a,m):
    return sum(a)%m==0 and all(sum(t)%m
        for k in range(1,len(a)) for t in combinations(a,k))
def bitsets(a):
    z=1
    for v in a:z|=z<<v
    return z
def check(r,s,m):
    w=[69**j*v for j in range(r) for v in (1,8,22,3)]
    w += [69**r*3**i for i in range(s)]
    P=[2*v for v in w]
    Q=[w[0]]+[a+b for a,b in zip(w,w[1:])]+[w[-1]]
    assert sum(P)==sum(Q)==69**r*3**s-1<m
    assert bitsets(P)&bitsets(Q)==(1|(1<<sum(P)))
    X=tuple(P)+tuple((-q)%m for q in Q)
    if len(X)<=19:assert primitive(X,m)
    c=Counter()
    for v,q in enumerate(Q):
        A=[(-q)%m]*2
        if v>0:A.append(P[v-1]%m)
        if v<len(P):A.append(P[v]%m)
        assert primitive(A,m)
        for a in A:c[a]+=F(1,2)
    assert c==Counter(a%m for a in X)
    assert len(X)==8*r+2*s+1
    assert F(len(Q),2)==F(4*r+s+1,2)
for r in (1,2):
    for s in range(4):
        for m in (69**r*3**s,69**r*3**s+1):
            check(r,s,m)
for s in range(4):
    check(3,s,69**3*3**s)
print("local gadget and 20 concatenated path cases passed")
```

# Part XVIII. Cross-problem proof-cache and structural refinements

---

## Source: [g2-shared-half-witness-cache.md](g2-shared-half-witness-cache.md)

Source blob: `73d817938367813f9b3ff11ae4698648d146f51c`.

# Shared exact half-witness cache for G₂ continuous certificate search

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Claim and scope

A bounded cache of previously verified half witnesses can be safely shared between overlapping or neighboring boxes in the continuous G₂ sparse-half proof search, provided each reused witness is tested against the coordinatewise lower bound of the candidate box. Five disjoint-interior frontier fixture groups from a single ongoing floor-0.0540 search were completed by both baseline and 16-entry cache variants, with identical exact node and leaf counts in each group. This is a scoped exact fixture computation and performance observation, not a proof of the entire floor 0.0540 theorem, not a universal speedup, and not a solution to Erdős problem 128.

## Certificate rule

Scale capacity mass to 10,000 and half mass to 5,000. Let $[l,u]$ be a capacity box intersected with the normalized simplex. Tighten each lower bound to $g_i=\max(l_i,10000-\sum_j u_j+u_i)$. If a cached integer half vector $h$ has $h_i\ge 0$, $\sum h_i=5000$, $h_i\le g_i$ every coordinate, and $\sum_{ij\in E}h_i h_j<2,000,000$, then it certifies the entire box: every normalized capacity vector in the box dominates $g$, so the same $h$ remains feasible. Its cost is independent of the capacity vector. Failure to find a cached witness is inconclusive; fall through to the ordinary exact witness search and bisection. A valid cache hit cannot invalidate any covering argument. A previously verified half is checked again for mass, edge products and componentwise fit before use; nonnegativity follows from the original checked construction.

The baseline uses subset-mass and edge-cost dynamic programming; the cache adds a first check of up to 16 recent exact witnesses. A newly found direct witness is inserted, evicting the oldest one if necessary. Existing continuous box splitting uses a closed midpoint overlap and previous-floor inheritance from [the floor-0.0545 certificate](g2-sparse-half-minimum-0545.md). Neither the active primary nor independent proof run was modified. The benchmark variants share the same implementation other than the optional cache, so they are matched algorithmic controls, not independent implementations.

## Matched tests

The fixtures were taken from distinct pending boxes in one copied frontier snapshot; their interiors do not overlap. Each group starts with an empty cache and four runs in order baseline/cache/cache/baseline to partially counter timing drift. All completed, and for each group `N + R = 2(D + I + E)` (roots R, direct leaves D, inherited I, empty E). The maximum exact integer cost numerator was below 2,000,000 in every run.

| Fixture | Roots | Visits | Direct | Inherited | Max cost numerator | Cache hits | Baseline seconds | Cache seconds | Relative time saved |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| large-a | 1 | 523,463 | 206,595 | 55,137 | 1,999,998 | 103,873 | 12.9012 | 10.2471 | +20.6% |
| large-b | 1 | 748,035 | 267,504 | 106,514 | 1,999,999 | 166,464 | 12.0734 | 9.6038 | +20.5% |
| mid-a | 1 | 230,937 | 76,206 | 39,263 | 1,999,996 | 40,429 | 3.2052 | 2.8354 | +11.5% |
| mid-b | 1 | 94,581 | 30,218 | 17,073 | 1,999,996 | 15,211 | 1.4185 | 1.1744 | +17.2% |
| small | 9 | 3,391 | 1,294 | 406 | 1,999,974 | 577 | 0.0559 | 0.0577 | -3.3% |

All five fixture groups total **1,600,407 unique visited boxes**, 581,817 direct leaves, 218,393 inherited leaves, zero empty and pending. The cache reuses 326,554 exact witnesses per complete comparison (56.1% of direct leaves). Two-run summed time is 59.308399 s baseline versus 47.836682 s cached (19.3% less). The largest two fixtures showed about 20% lower observed wall time, the smallest was about 3% slower; concurrent proof jobs and system contention mean these timings are not controlled hardware benchmarks. An earlier six-root exploratory fixture also matched 80,910 visits, 30,673 direct leaves, 9,785 inherited leaves and 14,385 hits. No count reduction was observed. Future complete-traversal benchmarks and independent replay are warranted before adoption.

## Reproduction

Save the source below as `h2.cpp` and compile `g++ -O3 -std=c++17 h2.cpp -o h2`. The executable reads a `fixture.txt` listing the number of roots followed by 24 integers per root: 12 lower then 12 upper bounds. For each fixture, execute `h2 540 545 0`, `h2 540 545 16`, `h2 540 545 16`, `h2 540 545 0` with the corresponding working directory. Exact counts and cache hit numbers should reproduce; timings need not. The exact G₂ graph definition and half witness construction appear in the verifier. The proof dependency is the previous floor-0.0545 theorem for inherited leaves.

## Raw outputs

**large-a** (`K=0,16,16,0`, all exit 0)

```text
COMPLETE 523463 206595 55137 0 1999998 cache_hits 0 seconds 17.8202
COMPLETE 523463 206595 55137 0 1999998 cache_hits 103873 seconds 14.2186
COMPLETE 523463 206595 55137 0 1999998 cache_hits 103873 seconds 6.27569
COMPLETE 523463 206595 55137 0 1999998 cache_hits 0 seconds 7.98213
```

**large-b** (`K=0,16,16,0`, all exit 0)

```text
COMPLETE 748035 267504 106514 0 1999999 cache_hits 0 seconds 13.1644
COMPLETE 748035 267504 106514 0 1999999 cache_hits 166464 seconds 8.86971
COMPLETE 748035 267504 106514 0 1999999 cache_hits 166464 seconds 10.3378
COMPLETE 748035 267504 106514 0 1999999 cache_hits 0 seconds 10.9824
```

**mid-a** (`K=0,16,16,0`, all exit 0)

```text
COMPLETE 230937 76206 39263 0 1999996 cache_hits 0 seconds 3.17592
COMPLETE 230937 76206 39263 0 1999996 cache_hits 40429 seconds 2.87439
COMPLETE 230937 76206 39263 0 1999996 cache_hits 40429 seconds 2.79635
COMPLETE 230937 76206 39263 0 1999996 cache_hits 0 seconds 3.23455
```

**mid-b** (`K=0,16,16,0`, all exit 0)

```text
COMPLETE 94581 30218 17073 0 1999996 cache_hits 0 seconds 1.21351
COMPLETE 94581 30218 17073 0 1999996 cache_hits 15211 seconds 1.18707
COMPLETE 94581 30218 17073 0 1999996 cache_hits 15211 seconds 1.16168
COMPLETE 94581 30218 17073 0 1999996 cache_hits 0 seconds 1.62353
```

**small** (`K=0,16,16,0`, all exit 0)

```text
COMPLETE 3391 1294 406 0 1999974 cache_hits 0 seconds 0.0593578
COMPLETE 3391 1294 406 0 1999974 cache_hits 577 seconds 0.0711766
COMPLETE 3391 1294 406 0 1999974 cache_hits 577 seconds 0.0442151
COMPLETE 3391 1294 406 0 1999974 cache_hits 0 seconds 0.0524008
```


## Fixtures

### large-a

Save as `fixture.txt` in a separate working directory.

```text
1
540 540 540 540 540 540 540 540 893 540 1104 540 1073 1073 893 1104 893 893 893 893 1246 1246 1669 1246
```

### large-b

Save as `fixture.txt` in a separate working directory.

```text
1
540 540 540 540 540 540 540 540 540 540 1386 540 1073 1073 893 1104 893 893 893 893 893 893 1669 893
```

### mid-a

Save as `fixture.txt` in a separate working directory.

```text
1
806 806 540 822 540 716 716 540 540 540 1104 540 1073 1073 716 1104 716 893 893 893 893 893 1386 893
```

### mid-b

Save as `fixture.txt` in a separate working directory.

```text
1
806 806 540 822 540 716 540 716 540 540 1104 540 1073 1073 716 1104 716 893 716 893 893 893 1386 893
```

### small

Save as `fixture.txt` in a separate working directory.

```text
9
806 806 540 963 540 716 540 540 716 716 1245 716 1073 1073 716 1104 716 893 716 716 893 893 1386 893 
939 806 540 963 540 716 540 540 716 716 1104 716 1073 1073 716 1104 716 893 716 716 893 893 1245 893 
806 939 540 963 540 716 540 540 716 716 1104 716 939 1073 716 1104 716 893 716 716 893 893 1245 893 
806 806 540 963 540 804 540 540 716 716 1104 716 939 939 716 1104 716 893 716 716 893 893 1245 893 
806 806 540 963 540 716 540 540 804 716 1104 716 939 939 716 1104 716 804 716 716 893 893 1245 893 
806 806 628 963 540 716 540 540 716 804 1104 804 939 939 716 1104 716 804 716 716 804 893 1245 893 
806 806 540 963 628 716 540 540 716 804 1104 804 939 939 628 1104 716 804 716 716 804 893 1245 893 
806 806 540 1033 540 716 628 628 716 804 1104 804 939 939 628 1104 628 804 716 716 804 893 1245 893 
806 806 540 963 540 716 628 628 716 804 1104 804 939 939 628 1033 628 804 716 716 804 893 1245 893
```


## Source

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using A=std::array<int,12>;
struct Box{A l,u;};
const int D=10000,T=5000,limit=2000000;
std::vector<std::pair<int,int>> E;
int adj[12]={},bit[4096]={},sz[4096]={},ec[4096]={},ms[4096]={},cost[4096]={};
std::vector<int> order;
std::vector<std::pair<A,int>> shared;int cacheK=0;uint64_t cacheHits=0;
int sum(const A&a){int s=0;for(auto x:a)s+=x;return s;}
int witness(const A&c){
 if(sum(c)<T)return -1;
 for(auto it=shared.rbegin();it!=shared.rend();++it){const auto &h=it->first;bool fits=true;for(int i=0;i<12;++i)if(h[i]>c[i]){fits=false;break;}if(fits){int z=0;for(auto [u,v]:E)z+=h[u]*h[v];assert(z==it->second&&z<limit&&sum(h)==T);++cacheHits;return z;}}
 auto largest=*std::max_element(c.begin(),c.end());
 for(int m=1;m<4096;++m){
  int i=bit[m],rest=m&(m-1);
  ms[m]=ms[rest]+c[i];cost[m]=cost[rest]+c[i]*ms[adj[i]&rest];
 }
 for(int m:order){
   int r=T-ms[m];if(r<0||r>largest||cost[m]>=limit)continue;
   for(int y=4095^m;y;y&=y-1){int j=bit[y];if(r>c[j])continue;
    int z=cost[m]+r*ms[m&adj[j]];if(z<limit){
     A h{};int check=0;for(int i=0;i<12;++i)h[i]=(m>>i&1)?c[i]:(i==j?r:0);
     for(auto [u,v]:E)check+=h[u]*h[v];
     assert(check==z&&sum(h)==T);
     for(int i=0;i<12;++i)assert(h[i]>=0&&h[i]<=c[i]);
     if(cacheK){if((int)shared.size()==cacheK)shared.erase(shared.begin());shared.push_back({h,z});}return z;
    }
  }
 }
 return -1;
}
int main(int argc,char**argv){
 int base=argc>1?std::stoi(argv[1]):570,prior=argc>2?std::stoi(argv[2]):575;
 if(base<=0||prior<=base||prior>630)return 2;
 auto add=[](int i,int j){assert(i!=j&&!(adj[i]>>j&1));E.emplace_back(i,j);adj[i]|=1<<j;adj[j]|=1<<i;};
 for(int i=0;i<5;++i){add(i,(i+1)%5);add(5+i,(i+1)%5);add(5+i,(i+4)%5);add(10,5+i);}
 for(auto i:{3,5,6,8})add(11,i);
 for(int m=1;m<4096;++m){int rest=m&(m-1),i=__builtin_ctz(m);bit[m]=i;sz[m]=sz[rest]+1;ec[m]=ec[rest]+__builtin_popcount(adj[i]&rest);if(sz[m]>=4&&sz[m]<=9&&ec[m]*base*base<limit)order.push_back(m);}
 std::sort(order.begin(),order.end(),[](int a,int b){return ec[a]!=ec[b]?ec[a]<ec[b]:a<b;});
 A L,U;L.fill(base);
 for(int i=0;i<12;++i){
  int lo=base,hi=D-11*base;A c=L;c[i]=hi;if(witness(c)<0){std::cerr<<"gate fail "<<i<<"\n";return 3;}
  while(lo<hi){int p=(lo+hi)/2;c[i]=p;if(witness(c)>=0)hi=p;else lo=p+1;}
  U[i]=lo;c[i]=lo;assert(witness(c)>=0);
 }
 std::cerr<<"gates";for(auto x:U)std::cerr<<" "<<x;std::cerr<<" mask count "<<order.size()<<"\n";
 cacheK=std::stoi(argv[3]);shared.clear();std::vector<Box> stack;std::ifstream fi("fixture.txt");int count;fi>>count;for(int k=0;k<count;++k){Box b;for(auto&x:b.l)fi>>x;for(auto&x:b.u)fi>>x;stack.push_back(b);}assert(fi);uint64_t nodes=0,direct=0,inherited=0,empty=0;int maximum=0;
 auto start=std::chrono::steady_clock::now();
 auto write=[&](){std::ofstream f("g2-state-"+std::to_string(base)+".txt.tmp");f<<base<<' '<<prior<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<' '<<stack.size()<<"\n";for(const auto&b:stack){for(auto x:b.l)f<<x<<" ";for(auto x:b.u)f<<x<<" ";f<<"\n";}f.close();std::rename(("g2-state-"+std::to_string(base)+".txt.tmp").c_str(),("g2-state-"+std::to_string(base)+".txt").c_str());};
 if(argc>3&&std::string(argv[3])=="resume"){std::ifstream f("g2-state-"+std::to_string(base)+".txt");int b,p;size_t n;f>>b>>p>>nodes>>direct>>inherited>>empty>>maximum>>n;if(!f||b!=base||p!=prior)return 4;stack.resize(n);for(auto&box:stack){for(auto&x:box.l)f>>x;for(auto&x:box.u)f>>x;}if(!f)return 4;}
 while(!stack.empty()){
  if(nodes%10000==0){std::cerr<<"checkpoint "<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<maximum<<" "<<stack.size()<<" elapsed "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";}
  auto [l,u]=stack.back();stack.pop_back();++nodes;
  int sl=sum(l),su=sum(u);if(sl>D||su<D){++empty;continue;}
  A g,h;for(int i=0;i<12;++i){g[i]=std::max(l[i],D-su+u[i]);h[i]=std::min(u[i],D-sl+l[i]);}
  if(*std::min_element(g.begin(),g.end())>=prior){++inherited;continue;}
  int q=witness(g);if(q>=0){++direct;maximum=std::max(maximum,q);continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  if(h[j]-g[j]<=1){std::cerr<<"unresolved box\n";stack.push_back({g,h});write();return 5;}
  int p=(g[j]+h[j])/2;A l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h});stack.push_back({g,u1});
 }
 assert(nodes+count==2*(direct+inherited+empty));
 std::cout<<"COMPLETE "<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<maximum<<" cache_hits "<<cacheHits<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<"\n";
}
```

---

## Source: [verified-path-gadgets-improved-growth.md](verified-path-gadgets-improved-growth.md)

Source blob: `c67895f265beb3b7ebf17126922db082e6356a76`.

# Verified path-gadget blocks improve the logarithmic gap coefficient further

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite gadget certificates and an infinite concatenation theorem. No optimality, extrapolated recurrence or external priority claim.

## Result

For every integer r≥1 and every cyclic modulus m≥75195^r, there is an explicit primitive balanced multiset X of length 22r+1 satisfying
\[
I(X)=1,\qquad L(X)\ge(11r+1)/2.
\]
Here I is the maximum integer zero-sum partition count and L is the real primitive-atom configuration LP optimum. Thus
\[
\lfloor L(X)\rfloor-I(X)\ge
\left\lfloor\frac{11r+1}{2}\right\rfloor-1.
\]
With r=floor(log_75195 m), this improves the asymptotic logarithmic lower coefficient to 11/(2 log 75195)≈0.48985 (natural logarithms), compared with the earlier base-three path coefficient 1/(2 log 3)≈0.45512 and block-69 coefficient 2/log 69≈0.47235. Equivalently the effective radix per edge is 75195^(1/11)≈2.77517<3.

All claims concern increasing moduli, not unbounded gap at any fixed modulus. The exact LP value of these targets is not established.

## 1. General finite gadget criterion

A path gadget with k positive integer edge weights w=(w_1,...,w_k) defines positive entries P_i=2w_i and negative entry magnitudes
\[
Q=(w_1,w_1+w_2,\ldots,w_{k-1}+w_k,w_k).
\]
Their totals are both H=2∑w_i. Suppose their two indexed subset-sum sets intersect exactly at {0,H}. Since all magnitudes are positive, this means the only signed balanced subsets of the local gadget are the empty and full subsets.

Assign such a gadget radix B=H+1. Concatenate any finite sequence of certified gadgets, sharing one vertex at each neighboring path boundary. For gadget j, scale its edge weights by the product of all preceding radices. Let B_1,...,B_r be the corresponding local radices. The global signed edge and vertex entries are P_e=2w_e and Q_v=−∑_{e∋v}w_e.

The positive total and absolute negative total of the whole target are
\[
\sum_{j=1}^r(B_j-1)\prod_{i<j}B_i
=\prod_{j=1}^r B_j-1.
\]
For a modulus m≥∏B_j, every indexed subset has signed magnitude below m, so zero-sum residue balance is equivalent to signed sum zero.

For binary edge and vertex indicators the signed subset sum takes the mixed-radix form
\[
\sum_{j=1}^r d_j\prod_{i<j}B_i,
\]
where each local digit satisfies |d_j|≤B_j−1, because it is a signed subset sum of the local gadget (with its two boundary vertex indicators inherited from the global path). If the total vanishes, reduce modulo B_1: d_1 must be a multiple of B_1 in [−B_1+1,B_1−1], so it is zero. Divide by B_1 and repeat. Every local digit is zero, and the gadget certificate forces all its edge and vertex indicators equal. Shared boundary vertices tie neighboring gadgets. Hence all global indicators are zero or all one. The reduced target is primitive and I=1.

For each vertex v, the balanced multiset consisting of two copies of its negative entry and one of every incident edge entry gives a fractional cover: half of all vertex multisets supplies each target entry exactly once. Any such balanced multiset may be partitioned into primitive atoms without lowering its contribution to the fractional coefficient count. If the path has K edges, its K+1 vertices give L≥(K+1)/2. As throughout the graph construction, indexed-entry projection preserves multiplicities even when residues coincide.

This proves the stated mixed-radix concatenation theorem for any finite list of exactly certified local gadgets. It is a sufficient construction criterion, not a necessary characterization of primitive graph encodings.

## 2. Verified local gadgets

The following weights were found by finite search and successive insertions. Every row has its positive and negative subset-sum intersection exactly {0,B−1}, independently checked below. We do not claim any row is optimal among gadgets of its edge count.

| k | Ordered weights | Radix B=2∑w+1 |
|---:|---|---:|
| 4 | 1, 8, 22, 3 | 69 |
| 5 | 2, 5, 6, 54, 21 | 177 |
| 6 | 2, 5, 6, 54, 147, 21 | 471 |
| 7 | 2, 5, 6, 54, 408, 147, 21 | 1287 |
| 8 | 2, 5, 6, 54, 408, 1131, 147, 21 | 3549 |
| 9 | 2, 5, 6, 54, 408, 3132, 1131, 147, 21 | 9813 |
| 10 | 2, 5, 6, 54, 408, 3132, 8673, 1131, 147, 21 | 27159 |
| 11 | 2, 5, 6, 54, 408, 3132, 24018, 8673, 1131, 147, 21 | 75195 |

Using the 11-edge row r times gives K=11r and modulus threshold B^r=75195^r, proving the main result. Other combinations are permitted by the same theorem; selection of an optimal finite mixture is outside this paper.

## 3. Standalone exact verifier

The verifier uses two independent exact local checks: ordinary subset-sum set enumeration and integer bitset convolution. It checks the complete gadget table without relying on the insertion search. The all-parameter mixed-radix proof above supplies the infinite extension.

```python
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
G={
 4:((1,8,22,3),69),
 5:((2,5,6,54,21),177),
 6:((2,5,6,54,147,21),471),
 7:((2,5,6,54,408,147,21),1287),
 8:((2,5,6,54,408,1131,147,21),3549),
 9:((2,5,6,54,408,3132,1131,147,21),9813),
 10:((2,5,6,54,408,3132,8673,1131,147,21),27159),
 11:((2,5,6,54,408,3132,24018,8673,1131,147,21),75195),
}
def local(w):
    return [2*a for a in w],[w[0]]+[a+b for a,b in zip(w,w[1:])]+[w[-1]]
def subsets(a):
    return {sum(t) for k in range(len(a)+1) for t in combinations(a,k)}
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
for k,(w,B) in G.items():
    P,Q=local(w)
    assert len(w)==k and sum(P)==sum(Q)==B-1
    assert subsets(P)&subsets(Q)=={0,B-1}
    assert bits(P)&bits(Q)==(1|(1<<(B-1)))
    print(k,B,len(subsets(P)),len(subsets(Q)))
def mixed(keys):
    W=[];M=1
    for k in keys:
        w,B=G[k]
        W += [M*a for a in w]
        M*=B
    P,Q=local(W)
    assert sum(P)==sum(Q)==M-1
    X=Counter([a%M for a in P]+[(-a)%M for a in Q])
    cover=Counter()
    for v,q in enumerate(Q):
        a=[-q,-q]
        if v>0:a.append(P[v-1])
        if v<len(P):a.append(P[v])
        assert sum(a)==0
        for t in a:cover[t%M]+=F(1,2)
    assert cover==X and sum(X.values())==2*len(W)+1
    # Independent whole-target subset-sum replay for manageable moduli.
    if M<=2000000:
        assert bits(P)&bits(Q)==(1|(1<<(M-1)))
for ks in ((4,5),(5,4),(4,4,4),(6,7),(11,11),(4,7,11)):
    mixed(ks)
print("all eight local gadgets and six mixed covers passed")
```

---

## Source: [safe-insertion-path-gap-growth.md](safe-insertion-path-gap-growth.md)

Source blob: `1c321340467f457cbb82b08553d9bb74a82aa75e`.

# Safe path insertion: a cubic growth factor for primitive cyclic LP gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact recursive construction and asymptotic lower bound. No optimality or external priority claim.

## Main theorem

Let λ be the unique real root of
\[
\lambda^3-3\lambda^2+\lambda-1=0,
\]
so λ≈2.7692923542. There is an explicit recursively constructed sequence of weighted paths, one for every edge count n≥2, with total edge weight S_n=Θ(λ^n). For every cyclic modulus m≥2S_n+1, the graph-incidence target on this path is a primitive balanced multiset of length 2n+1 with
\[
I(X)=1,\qquad L(X)\ge (n+1)/2.
\]
Thus the largest additive floor gap across targets in modulus m satisfies, as m grows,
\[
\max_X (\lfloor L(X)\rfloor-I(X))
\ge \frac{\log m}{2\log\lambda}-O(1).
\]
The leading coefficient is approximately 0.4908737635 in natural-log units, improving the previous base-three path coefficient and all finite block certificates in the companion papers.

The proof constructs an infinite path family directly, not by extrapolating numerical recurrence fits or assuming finite gadgets extend. It does not determine exact L, nor establish unbounded gaps at a fixed modulus.

## 1. The signed primitive condition on a path

For a path with positive integer edge weights w_e, write S=∑w_e. Use one signed edge entry P_e=2w_e and one signed vertex entry Q_v=−∑_{e∋v}w_e. Their positive and absolute negative totals are 2S. A selected indexed subset with binary edge indicators y_e and vertex indicators x_v has ordinary signed sum
\[
\sum_{e=uv}(2y_e-x_u-x_v)w_e.
\]
Call a weighted path signed-primitive if this sum can vanish only for the empty or full indexed subset, equivalently if the positive and negative-magnitude subset-sum sets meet exactly at {0,2S}.

If such a path is reduced modulo any m≥2S+1, every indexed subset has signed magnitude below m. Hence the projected target is a primitive balanced multiset (any projected submultiset lifts to an indexed selection), and its integer zero-sum partition optimum is one.

For each vertex, the multiset containing two Q_v copies and one copy of each incident P_e is nonempty and balanced. Half of every such multiset reproduces the target: each vertex entry is supplied twice by its own group and each edge entry once by each endpoint group. Any nonprimitive balanced group can be partitioned into primitive atoms, preserving the fractional cover and never reducing its objective. Thus for n edges and n+1 vertices the configuration LP optimum is at least (n+1)/2. This applies even if projected residue labels coincide.

## 2. Safe insertion lemma

Suppose a signed-primitive weighted path has two consecutive edges of weights a,b meeting at a vertex. Replace their common vertex by two vertices joined by a new edge of weight
\[
w=2S-\min(a,b)+1,
\]
where S is the old total edge weight. Keep every old edge. The resulting path is again signed-primitive.

**Proof.** Take any indexed subset of the new path with signed sum zero. Let x_L,x_R∈{0,1} be the two split-vertex indicators, and y∈{0,1} the new edge indicator. Its new-edge digit is d=2y−x_L−x_R∈{−2,−1,0,1,2}. Write the total signed sum as T+dw, where T is the contribution of the old edges using the corresponding new vertex indicators.

If d=0, then x_L=x_R=y, since x_L+x_R=2y and indicators are binary. Merge the split vertices, giving an indexed old-path subset with signed sum T=0. Signed primitivity of the old path forces all its indicators equal, and the new edge and both split vertices have that same value. Thus the new subset is empty or full.

If d=1, then y=1 and exactly one split vertex is selected. The signed contribution from old edges is bounded below by −2S+min(a,b): the all-negative old-edge contribution −2S would require every relevant vertex incidence selected and all old edge entries omitted, but the omitted split vertex removes at least one incident weight, either a or b, from that negative contribution. Every other change from all-negative selection can only increase T. Therefore
\[
T\ge -2S+\min(a,b)>-w.
\]
So T+w cannot vanish.

If d=2, the old contribution satisfies |T|≤2S because each old-edge digit lies in [−2,2]. As w>S (since min(a,b)<S), T+2w>0. Finally complementing the indexed subset replaces every edge digit by its negative, so the d=−1 and d=−2 cases reduce to the two positive cases just excluded.

All possible d have been considered. The only zero signed subsets are empty and full. This proves the lemma. ∎

This insertion bound is sufficient, not claimed minimal. It avoids any need to solve the new subset-sum problem numerically.

## 3. Recursive path and cubic rate

Start with the two-edge path (1,3). Its positive magnitudes (2,6) and negative magnitudes (1,4,3) have subset-sum intersection {0,8}; it is signed-primitive.

At each step insert the new edge between the largest and second-largest edges, which are initially adjacent. If those weights are a_n and a_{n−1}, the safe rule is
\[
a_{n+1}=2S_n-a_{n-1}+1.
\]
The new weight exceeds a_n, since S_n≥a_n+a_{n−1}. It is adjacent to the previous largest edge, so the two largest remain adjacent and the process continues indefinitely. The safe lemma proves every generated path signed-primitive. We have a_1=1, a_2=3, S_2=4, and a_3=8.

Using S_n=S_{n−1}+a_n and the insertion formula for a_n gives, for n≥3,
\[
\begin{aligned}
a_{n+1}&=2S_{n-1}+2a_n-a_{n-1}+1\\
&=3a_n-a_{n-1}+a_{n-2}.
\end{aligned}
\]
Thus its characteristic polynomial is p(z)=z^3−3z^2+z−1.

Writing z=y+1 transforms p into y^3−2y−2, which has only one real root: its local maximum at y=−√(2/3) is (4/3)√(2/3)−2<0 and its local minimum is likewise negative. The real root λ lies between 2.76 and 2.78. The other two roots are nonreal conjugates, and their product with λ is one, so their common magnitude is 1/√λ<1. The roots are distinct. The standard solution of a constant-coefficient recurrence therefore has form a_n=Cλ^n+O(λ^{−n/2}). The coefficient C is positive: if zero then a_n tends to zero, impossible for a strictly increasing positive integer sequence, and if negative it eventually becomes negative. Hence a_n=Θ(λ^n) and S_n=Θ(λ^n).

For each sufficiently large modulus choose the largest n with 2S_n+1≤m. The bounds S_n=Θ(λ^n) and monotonicity imply n=log_λ m+O(1). The signed-primitive target gives I=1 and L≥(n+1)/2 by Section 1, so
\[
\lfloor L\rfloor-I\ge\left\lfloor\frac{n+1}{2}\right\rfloor-1
=\frac{\log m}{2\log\lambda}-O(1).
\]
This proves the theorem.

## 4. Supplementary exact replay

The following standalone standard-library verifier checks the initial path, successive safe insertions, adjacency of the two largest weights, the cubic recurrence, signed primitivity by independent subset-sum bitsets, and the exact fractional atom covers on small generated paths. It does not extrapolate a recurrence from the checks; the recurrence and signed-primitive property were proved above for all n.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
def magnitudes(w):
    return [2*x for x in w],[w[0]]+[a+b for a,b in zip(w,w[1:])]+[w[-1]]
def subsets(a):
    return {sum(t) for k in range(len(a)+1) for t in combinations(a,k)}
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
def primitive(a,m):
    return sum(a)%m==0 and all(sum(t)%m
        for k in range(1,len(a)) for t in combinations(a,k))
def check(w):
    P,Q=magnitudes(w)
    H=sum(P);m=H+1
    assert H==sum(Q)
    assert bits(P)&bits(Q)==(1|(1<<H))
    if len(w)<=8:assert subsets(P)&subsets(Q)=={0,H}
    X=Counter(a%m for a in P+[-q for q in Q])
    c=Counter()
    for v,q in enumerate(Q):
        a=[(-q)%m]*2
        if v>0:a.append(P[v-1]%m)
        if v<len(P):a.append(P[v]%m)
        assert primitive(a,m)
        for z in a:c[z]+=F(1,2)
    assert c==X and sum(c.values())==2*len(w)+1
w=[1,3];a=[1,3]
for n in range(2,14):
    assert len(w)==n and sum(w)==sum(a)
    check(w)
    J=sorted(range(n),key=lambda i:w[i],reverse=True)[:2]
    assert abs(J[0]-J[1])==1
    new=2*sum(w)-min(w[i] for i in J)+1
    assert new>max(w)
    if n>=3:assert new==3*a[-1]-a[-2]+a[-3]
    print(n,max(w),2*sum(w)+1)
    w.insert(max(J),new);a.append(new)
print("12 safe path sizes, primitive bitsets, recurrence and covers passed")
```

---

## Source: [r8-positive37-one-zero-five-midpoint-valuations.md](r8-positive37-one-zero-five-midpoint-valuations.md)

Source blob: `4a2233df7da5901b9f40dc7495e34b45892fe1c6`.

# At least five midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field, feature-rank and pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Four-midpoint necessary condition](r8-positive37-one-zero-four-midpoint-valuations.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose all 36 signed nonzero defects lie in a common real number field F. At every place v of F above 7, normalized by integer values and e=v(7), at least five defects must have valuation exactly e/2. No sign-balance assumption is needed. This advances the prior bound of four midpoint defects. It does not resolve the unrestricted positive rank-37 question.

## 1. Local setup and preceding rank constraints

The established one-zero reduction supplies 36 unit vectors, signed nonzero defects rho_i and weights alpha_i=(35+rho_i²)^(-1) of total one. Their Gram G has rank at most seven, diagonal one, distinct entries (-7 ± sqrt(14(35−9rho_i rho_j)))/63. In addition to the mass equation, we use

    sum alpha_i rho_i=0,  sum alpha_i x_i=0,  sum alpha_i rho_i x_i=0.

These follow from the 35-dimensional real feature map phi(x)=(1,sqrt(7)x,sqrt(63/2)(xx^T−I/7)). Its feature matrix Phi satisfies Phi^T Phi=W^(-1)−rho rho^T, where W=diag(alpha_i). The fact that rho^T W rho=1 gives Phi W rho=0 and makes (Phi W^(1/2))^T(Phi W^(1/2)) a rank-35 orthogonal projection. Therefore Phi W Phi^T=I, whose constant-linear off-block yields the unweighted-by-defect vector identity; the constant and linear coordinates of Phi W rho=0 yield the two defect identities.

Extend v to a finite field containing the Gram entries, chosen fourth root of 7, square roots of the defects and a square root of −5. Write k for the residue field of characteristic seven. As in the preceding four-midpoint paper, classify nodes into low (v(rho_i)<e/2), middle (e/2) and high (>e/2), with sizes l,m,h. Put t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1), and u_i=residue(t_i) for middle nodes, so u_i!=0; high nodes have residue zero. Scale low Gram rows and columns by 7^(1/4)/sqrt(rho_i), leaving other rows and columns unchanged, and reduce the resulting integral matrix to R. The earlier local calculations give rank R<=7, low residue block S with S∘S=6(J−I), zero low-high block, and nonzero low-middle squared entries 6u_i. The middle/high residue block C has diagonal one and distinct entries satisfying

    P(C_ij)=−2u_i u_j,  P(c)=2c²+2c−1.

Here set u_i=0 for high nodes. In particular any distinct pair involving a high node has c=(-1±eta)/2 with eta²=3, and the high feature Gram P(C_high) is 3I. The same low/high rank constraints apply:

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,    r_L+r_H<=7.

The preceding paper excluded m<=3. Now suppose m=4. Enumerating l+h=32 under the rank constraints gives exactly (l,h)=(1,31) or (0,32), in both cases r_H=7. The low vector in the first case is orthogonal to a full rank-seven high span yet has nonzero middle pairings, impossible in a nondegenerate bilinear representation of R. Thus l=0,h=32, and the unscaled ordinary Gram is integral with residue C=R of rank seven.

Choose seven high indices whose residue Gram principal minor is nonsingular. Such a principal minor exists because in a nondegenerate rank-seven representation of the high block, seven coordinate columns forming a basis have nonsingular Gram. The corresponding lifted principal minor B of G is integral with unit determinant. Express each actual vector x_i in this basis using coordinates B^(-1)G[I,i]; they are integral, with pairing B and norm one. We use the same letter x_i for these local coordinates and write their reductions explicitly when needed. In particular all vector moment identities above hold in these coordinates. They imply

    sum b_i=7,  sum t_i b_i=0,
    sum b_i x_i=0,  sum t_i b_i x_i=0.

## 2. Feature complement and repeated residue geometry

Use feature vectors z(x)=(x,x⊗x), of dimension 7+28=35, with the quadratic block represented as a symmetric tensor. Their bilinear form M_0 is block diagonal by degree and pairs unit vectors by

    M_0(z(x_i),z(x_j)) = (9 c_ij²+2 c_ij−1)/2 = K(c_ij)/7.

The coefficients of the quadratic form are integral in the chosen coordinates (2 is a unit); the expression −1 means the product of their norm functionals. More explicitly the quadratic block pairs tensor products by (9/2) times the induced tensor inner product minus (1/2) times the product of the traces relative to B. Consequently the exact feature Gram is

    M_0(z_i,z_j)= [i=j]/b_i − t_i t_j.

On reduction its unit-vector pairing is P(c)/2. The 32 high residue features are orthogonal to one another and have norm 3/2=5, nonzero, so span a nondegenerate 32-dimensional subspace. Each middle residue feature belongs to its three-dimensional orthogonal complement. No separate assumption on the nonsingularity of the full feature form is required for this complement dimension: the 32 corresponding pairing functionals are independent.

We first exclude four distinct middle coordinate vectors in k. As in the preceding paper, any three distinct unit coordinate vectors have linearly independent z-features: a full-support dependence among three would give X diag(a_i) X^T=0 for their coordinate matrix X, with nonzero coefficients a_i, so its row space is totally isotropic in a nonsingular three-dimensional form and has dimension at most one. That admits at most two proportional unit vectors. Two proportional features necessarily have the same coordinate vector since their linear and quadratic scaling factors must agree. Thus if four distinct middle coordinate vectors had dependent features in the three-dimensional complement, their dependence would have all four coefficients nonzero. It would give

    sum a_i x_i=0,  sum a_i x_i⊗x_i=0,  sum a_i=0,

where the last equality follows by contracting the quadratic dependence with the norm functional. For Y with augmented columns (1,x_i), these identities imply Y diag(a_i) Y^T=0. Its row space is totally isotropic in a nonsingular four-dimensional form, hence rank Y<=2. Thus the four coordinate vectors lie on an affine line. Since four distinct points on that line have norm one, the degree-at-most-two norm polynomial along it is identically one. Its direction has zero squared norm and is orthogonal to one base point, so every pair of these coordinate vectors has inner product one.

Whenever distinct middle nodes have the same residue coordinate vector (or otherwise have inner product one), the residue feature equation P(1)=3=−2u_i u_j gives u_i u_j=2. In the four-distinct affine-line case, this holds for every pair, hence all u_i are identical with square 2. All four are then singular middle weights of the same residue sign. We exclude this below. In all other cases at least two coordinate vectors coincide. Comparing their pairings with any different middle coordinate vector forces their associated u_i equal, because that third u is nonzero. If all four coincide then every pair of u_i has product 2 and the same equality follows. Thus there is a repeated pair of middle coordinate vectors whose associated u_i are equal to some u with u²=2. These nodes have poles in their b_i, as 5+u²=0 in k.

## 3. Pole sums and the one-sign case

Call a middle node singular if its residue u_i²=2; its b_i has negative valuation. Choose t_0²=−5 with residue u. Every singular node has residue epsilon*u for epsilon=+1 or −1, and the exact identity

    t_i b_i=epsilon*t_0 b_i + 1/(t_i+epsilon*t_0)

holds by factoring the denominator. The correction term is integral and has residue 1/(2epsilon*u). Non-singular middle nodes have integral b_i with residue A_i=1/(5+w_i²), where w_i is their nonzero residue t_i, and high nodes have b_i residue 1/5 and t_i b_i residue zero.

Apply the four equations in Section 1 to f_i=1 and to f_i=x_i. The singular sign-group sums B_+(f),B_-(f) of b_i f_i have integral sum by the mass or vector-centroid equation; their difference times t_0 is integral by the defect equation and the displayed correction identity. As 2 and t_0 are units, both sign-group sums are integral. In particular a sign group cannot have just one singular node (use f=1). Thus, given the repeated singular pair from Section 2, either all singular nodes have residue u, or there are exactly two singular nodes of each residue sign. The all-singular equal-residue case identified in the four-distinct affine-line argument belongs to the first alternative, even if their coordinate vectors are distinct.

Suppose there is just one singular residue sign u. Let s be the number of singular nodes, so 2<=s<=4. In the following equations f denotes the residues of either 1 or x_i. Reducing the defect equation gives

    u B(f)+ sum_singular f_i/(2u) + sum_nonsingular w_i A_i f_i=0,

where B(f) is the residue of the integral singular aggregate. Substitution into the mass/centroid equation, using u²=2 and 5=−u², gives the identity

    (1/5) sum_high f_i = (1/4) sum_singular f_i
                         + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)].

All denominators here are nonzero. For f=1, the sum of the coefficients on the right is h/5, an element of the prime field F_7. For f=x_i, take the inner product with any high coordinate vector x_j. Every distinct pair involving a high vector has inner product (-1±eta)/2 with eta²=3. If all right-hand coefficients are in F_7, the resulting equality is impossible: its constant-term mismatch between left and right is

    (1/5)(1−(h−1)/2)+(h/5)/2 = 3/10 = 1 in F_7,

where every remaining term is a prime-field multiple of eta. The elements 1 and eta are linearly independent over F_7 because 3 is nonsquare in F_7. This excludes s>=3, since there is at most one non-singular coefficient and the scalar identity forces it into F_7. In particular it excludes the all-singular affine-line case.

If s=2 there are two non-singular nodes with residue coordinate vectors A,B. Their coefficients sum to an element of F_7. For any high node, if its signs in the two pairings with A and B agree, their combined eta coefficient also lies in F_7, producing the same constant-term contradiction. Therefore every high node must have opposite signs in these two pairings. It follows that every high vector x satisfies the affine equation

    <x,A+B>=−1.

For each of the seven independent linear coordinate functionals q on k^7, the polynomial q(x)(<x,A+B>+1) then vanishes at every high node. These are seven independent linear functionals on the 35-dimensional space of linear-plus-quadratic features, because their linear parts q are independent. Consequently the high feature span has dimension at most 28, contradicting its 32 independent features. The one-sign case is fully excluded.

## 4. Opposite singular signs and tangent feature limits

It remains to consider two singular nodes near +t_0 and two near −t_0. From Section 3 the scalar and vector aggregates B_± are integral. In each sign group separately write its two indices as 1,2 for the following local argument. Because b_1,b_2 both have negative valuation and b_1+b_2 is integral, they have the same negative valuation and b_1/b_2 reduces to −1. The integral vector sum gives

    b_1(x_1−x_2)=B_vector−(b_1+b_2)x_2,

an integral vector. Thus x_1−x_2 has strictly positive coordinate valuations; the two residue coordinate vectors coincide. Let A be the resulting vector for the positive sign group and B' for the negative sign group. They are distinct: their cross residue feature pairing is −u(−u)=2 in M_0, while a unit feature has norm 5.

The high scalar mass has residue h/5=32/5=5. Thus the scalar sum of the two sign aggregates is −5=2. Their defect equation gives equal residues of these sums, because the two correction terms in each group cancel across the opposite signs. Each B_±(1) therefore has residue 1.

For a single sign group whose residue of t_i is v_0=±u, define its tangent feature as the residue

    w = reduction of b_1(z(x_1)−z(x_2)).

This is well-defined and integral: the linear difference was shown integral after multiplication, and the quadratic difference factors as a sum of products of it with integral coordinate vectors. If d is the linear component and X the repeated residue coordinate vector, then

    w=(d, X⊗d+d⊗X),    <X,d>=0.

The tangency follows by multiplying the difference of the two unit norms by b_1 and reducing, giving 2<X,d>=0. Also

    b_1(t_1−t_2) = (1−b_1/b_2)/(t_1+t_2)

has residue 1/v_0. Its pairings with all high features vanish on reduction, from the exact feature Gram and the positive valuation of high t_i. Hence both tangent features w_+,w_- lie in the same three-dimensional complement as the middle features.

The exact feature Gram gives all needed residue pairings in this complement. The two repeated features z_A=z(A), z_B=z(B') have norms 5, cross pairing 2. For a tangent feature of either sign, its squared norm is the residue of

    (b_1/b_2)(b_1+b_2) − [b_1(t_1−t_2)]²,

which equals −1−1/u²=2 in k. Its own-group pairing, calculated against z(x_2), is the residue of −b_1(t_1−t_2)t_2−b_1/b_2, which equals zero. Its opposite-group pairing is −(1/v_0)(−v_0)=1. The two tangent cross pairings use four distinct original nodes, so their value is −(1/u)(−1/u)=1/u²=4. Summarized in the order z_A,z_B,w_+,w_-, the symmetric pairing table is

    [[5,2,0,1], [2,5,1,0], [0,1,2,4], [1,0,4,2]]   (mod 7).

The first three have Gram determinant 37=2 in k, thus are a basis of the three-dimensional complement. Solving for w_- using its pairings with them gives

    w_- = 5z_A + 2z_B + w_+ = 2(z_B−z_A)+w_+.

Let d_+,d_- be the linear components of the two tangent features and V=B'−A!=0. The linear part of this equation gives d_-=d_++2V. Its homogeneous quadratic part gives

    B'⊗d_-+d_-⊗B' − A⊗d_+−d_+⊗A = 2(B'⊗B'−A⊗A).

Substituting d_- and simplifying yields

    V⊗(d_++V)+(d_++V)⊗V=0.

Over a field of characteristic not two, for V!=0 this forces d_++V=0: applying a linear functional nonzero on V to one factor first makes the other vector proportional to V, and the remaining factor of 2 forces its coefficient to vanish. Therefore d_+=A−B'. Tangency <A,d_+>=0 implies <A,B'>=1. But two unit vectors with inner product one have M_0 feature pairing 5, contradicting the opposite-residue pairing 2. This excludes the last case and completes the theorem.

## 5. Scope and reproduction

The proof uses local residue ranks, exact pole identities and first-order differences, without numerical approximations or a computational search over real coordinates. It rules out exactly four midpoint defects in addition to the previous exclusion of fewer than four. Every place above seven of a common number field for hypothetical one-zero defects must thus have even ramification index and at least five half-valuation defects. More midpoint defects, nonalgebraic defects, the zero-free branch and unrestricted rank 37 remain outside this result.

The independent finite arithmetic verifier below confirms the size table, all residue constants and the tangent pairing solution over F_7. The argument works unchanged over any extension residue field of characteristic seven.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

m=4;cases=[]
for h in range(37-m):
    l=36-m-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,31,0,7),(0,32,0,7)]
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert mod7(F(3,10))==1
assert mod7(F(-32,5))==2
assert mod7(F(-1)-F(1,2))==2
# Pairings in M_0: feature norms 5, opposite signs 2,
# tangent norms 2, own-group pairing 0, opposite-group 1, cross tangent 4.
T=[[5,2,0,1],[2,5,1,0],[0,1,2,4],[1,0,4,2]]
Q=[row[:3] for row in T[:3]]
det=(Q[0][0]*(Q[1][1]*Q[2][2]-Q[1][2]*Q[2][1])
    -Q[0][1]*(Q[1][0]*Q[2][2]-Q[1][2]*Q[2][0])
    +Q[0][2]*(Q[1][0]*Q[2][1]-Q[1][1]*Q[2][0]))
assert det%7==2
sol=[]
for a in range(7):
 for b in range(7):
  for c in range(7):
   if all(sum(x*y for x,y in zip(row,(a,b,c)))%7==T[i][3] for i,row in enumerate(Q)):
    sol.append((a,b,c))
assert sol==[(5,2,1)]
assert 5%7==(-2)%7 and 5!=2
print('Four-midpoint low/high size cases:',cases)
print('High row constant mismatch:',mod7(F(3,10)))
print('Tangent Gram basis determinant:',det%7)
print('Tangent relation coefficients:',sol[0])
print('Four midpoint defects excluded.')

```

Exact output:

```text
Four-midpoint low/high size cases: [(1, 31, 0, 7), (0, 32, 0, 7)]
High row constant mismatch: 1
Tangent Gram basis determinant: 2
Tangent relation coefficients: (5, 2, 1)
Four midpoint defects excluded.
```

# Part XIX. Exact weighted circuits, LP enumeration and local rank constraints

---

## Source: [weighted-support-local-circuits.md](weighted-support-local-circuits.md)

Source blob: `b9d087243013781a02797b4af89f349f68c74120`.

# Weighted support circuits of size at most three: exact classification and finite matched controls

**Group 13 mathematical research grid — weighted-support follow-up.** Scope: sparse columns in integer linear locks, exact finite synthetic residual ranking. No raw archived factors, live optimizer action, or claim about Omega's exponent. This uses elementary rank, minors and integer divisibility; no priority claim.

## 1. Motivation and separation from the target audit

The grid's prior H1 direct incidence hypothesis was negative on two archived witnesses: the required doubled coefficient magnitude was absent in either native coordinate basis. A separate aggregate observation was that the transformed lock Jacobian has two weighted three-row support components, with private and shared columns. This suggests a distinct question: can weighted support itself generate minimal joint correction directions, regardless of the unweighted graph-incidence motif? This paper answers the finite linear question and tests synthetic non-tiny integer moves. It does not infer that these moves are available at a useful scale in the archived witnesses or preserve the nonlinear live tensor constraints. The archived witnesses' prior denominator-unit pair improvements were negligible. No archived coefficients or witness data are used below.

## 2. Complete classification through support size three

Let J be an integer m×n matrix, each column having at most two nonzero entries. A direction d is a nonzero integer vector such that Jd=0. Its support is minimal if no proper subset supports another nonzero rational (equivalently integer) null direction. A primitive direction has coordinate gcd one, and we choose the sign with first nonzero coordinate positive.

**Theorem.** Every minimal support of size at most three has one of the following forms.

1. **Singleton:** its column is zero. The primitive direction is the unit vector.
2. **Pair:** two nonzero columns are proportional. They necessarily have the same row support; their primitive direction is obtained from any nonzero row's two coefficients (a,b) as (b,−a) divided by gcd(|a|,|b|).
3. **Two-row triple:** three nonzero columns use precisely two rows, have rank two, and no pair is proportional. Let the two rows restricted to the triple be (a,b,c) and (p,q,r). The primitive direction is
~~~text
v = (br−cq, cp−ar, aq−bp) / gcd of its three entries.
~~~
All three entries must be nonzero.
4. **Weighted triangle triple:** the three columns use three rows, and each column connects a distinct pair of those rows; after permutations the three-row submatrix is
~~~text
[a  0  e
 b  c  0
 0  d  f]
~~~
with all six listed entries nonzero. The necessary and sufficient condition for a minimal triple dependence is
~~~text
acf + ebd = 0.
~~~
If true, a cross product of any two independent rows, divided by the gcd of its components, gives the primitive direction. In particular, if all six weights have positive sign, there is no triangle direction.

**Proof.** A minimal dependent support of cardinality k has rank k−1 because every k−1 subset is independent and the whole set dependent. Singleton and pair follow directly. For k=3, the rank is two. Every row touched by the three columns must be touched at least twice: a row with exactly one nonzero coefficient forces the corresponding direction coordinate to zero. The columns have at most six nonzeros in total, so there are at most three touched rows. One row would have rank at most one, contradicting minimality. With two touched rows, rank two is equivalent to some nonzero cross minor; the row cross product spans the nullspace, and all its coordinates nonzero is equivalent to no dependent pair. With three touched rows, every row and every column must have exactly two nonzeros. The three supports must be the three distinct pairs: if two supports coincide, their two touched rows are already saturated and the third column cannot connect the remaining row twice. The determinant is acf+ebd, and any two columns are independent because their supports differ. The determinant condition is therefore exactly minimal dependence. This exhausts the cases. ∎

Each classified support has a one-dimensional rational nullspace. Dividing a nonzero integer generator by its coordinate gcd produces a primitive generator. Every integer vector in that line is an integer multiple of the primitive generator, by Bézout's identity for its coordinates. If current coordinates x satisfy |xᵢ| ≤ C, the exact finite direction family consists of both signs of k v for positive integers k with |xᵢ+kvᵢ| ≤ C. Since some coordinate of v is a nonzero integer and |xᵢ|≤C, no k greater than 2C is feasible. Along either fixed ray, the feasible set in k is an interval containing zero, so after the first cap violation there are no larger feasible multiples.

A useful subcase is one shared column with coefficients a,b and one private column in each endpoint row with weights p,q. Its direction has shared coordinate t and private coordinates (−at/p,−bt/q). The least positive integer t that makes both private coordinates integral is lcm(|p|/gcd(|p|,|a|), |q|/gcd(|q|,|b|)); this directly exhibits the divisibility obstruction. For example p=5, q=7, a=2, b=3 gives t=35 and private changes −14 and −15, too large for a small coordinate cap despite having a rational null direction. This is why the classification alone does not imply usefulness on a finite move grid.

Limits: this theorem covers minimal dependencies through size three, not all legal vectors supported on three columns or all elements of the integer kernel. For example, a sum of an independent zero-column direction and a pair direction may have three nonzeros but is not minimal. Larger circuits and nonminimal combinations may give better corrections. The classification applies to exact linear locks; applying it to a nonlinear tensor's Jacobian alone would not guarantee exact nonlinear lock preservation.

## 3. Exact independent finite replay

The verifier first uses 36 seeded one-component fixtures. Each has three lock rows, two private columns per row, two shared columns on each row pair, and two zero columns (14 columns total). Weights are small signed integers; three structure types are balanced-cycle, all-positive and mixed random. Current integer coordinates lie in [−1,1], cap C=3.

For each fixture an independent exact Fraction Gaussian elimination computes rank for every subset of one, two or three columns. It identifies minimal dependent supports without using the classification, then directly enumerates every nonzero integer coordinate choice on each such support within cap and checks the complete lock equations. The classified support counts and entire bounded direction sets match independently:

- 36 fixtures
- 1,453 minimal dependent supports
- 276,948 direct bounded direction checks
- 2,139 distinct legal bounded moves

This is an exact equality of the *minimal-support* move sets, not just matching optimal energies. The positive-weight triangle obstruction is also checked in the larger fixtures.

## 4. Synthetic residual-scoring experiment

For each of 72 fresh two-component structures (six lock rows, 28 columns, 24 seeds each of balanced-cycle, positive and mixed random), construct two objectives with an independently seeded integer residual scoring matrix A of shape 16×28 and entries in [−3,3]. The objective is ||r+A d||², with unchanged exact synthetic lock Jd=0.

- Random residual: r has uniform integer entries in [−10,10].
- Planted residual: select one feasible three-column direction d* uniformly and form r=−A d*+ small integer noise in [−1,1]. This intentionally favors the expanded neighborhood and is a positive control, not typical evidence.

The balanced-cycle generator gives one coherent weighted cycle per component using row weights (1,2,3) and edge multipliers (1,2,2), besides random shared columns. The positive generator uses positive shared weights, so no triangle circuit can exist. Each row includes a unit-weight private column to permit some non-tiny paired endpoint repair. All directions are integer coordinate steps, not denominator-unit perturbations on real archive data. Factor cap is ±3.

The native synthetic transformed-coordinate baseline enumerates every feasible zero-column singleton and proportional-column pair circuit. The expanded policy keeps that exact baseline and adds every bounded size-three minimal circuit. Neither is a full nullspace optimizer. All 17,566 evaluated energies match both direct residual rescoring and independently evaluated integer Gram scoring
~~~text
||r+A d||² = rᵀr + 2 (Aᵀr)ᵀd + dᵀ(AᵀA)d.
~~~
The integer arithmetic bounds are small: each move touches no more than three coordinates, each magnitude at most six, and A entries have magnitude at most three. No float decision enters the lock checks or scores.

Compare two regimes:

1. **Full neighborhoods:** score all available baseline and all expanded directions. The zero update remains a common incumbent. Expanded cannot lose, but has more score calls.
2. **Matched exact score budget:** set q=min(32, number of baseline moves, number of extra moves). Independently shuffle the two direction lists before constructing either objective. Baseline scores the first q base moves; expanded scores the first floor(q/2) base moves plus the first q−floor(q/2) extras. Both use the same zero-update incumbent. This is a fixed 50/50 allocation, not tuned. It matches score counts, not wall-clock or enumeration work.

### Results

| Structure | Objective | Full baseline scores | Extra scores | Full expanded wins /24 | Matched wins / ties / losses |
|---|---|---:|---:|---:|---:|
| Balanced | Random | 950 | 1506 | 9 | 5 / 12 / 7 |
| Balanced | Planted | 950 | 1506 | 24 | 12 / 6 / 6 |
| Positive | Random | 996 | 2235 | 13 | 3 / 10 / 11 |
| Positive | Planted | 996 | 2235 | 24 | 13 / 4 / 7 |
| Mixed | Random | 959 | 2137 | 13 | 5 / 10 / 9 |
| Mixed | Planted | 959 | 2137 | 24 | 10 / 7 / 7 |
| **Total** | | **5810** | **11756** | **107/144** | **48 / 49 / 47** |

There were 4,602 exactly matched score calls per policy across the 144 objectives. On random objectives the expanded matched allocation won only 13/72, tied 32 and lost 27. On planted objectives it won 35, tied 17 and lost 20. Thus the full-neighborhood improvement is partly a larger-search effect, and the equal-count allocation does not establish a robust advantage. The planted control confirms the new circuit family can reach patterns missed by the restricted baseline, but does not establish their frequency outside constructed data.

Positive fixtures produced zero triangle circuits and zero triangle moves as predicted. Balanced fixtures offered 56 primitive triangle supports and 143 legal triangle moves across the 24 structures; mixed random offered 12 primitive triangle supports, with 28 legal triangle moves. The bulk of extra moves are two-row circuits, not balanced graph cycles.

### Timing and applicability

One local NumPy run, median of three repetitions in fixed policy order. Baseline-only primitive generation, cap filtering, full primitive generation and cap filtering are timed separately. Score timings include direct residual generation and energy computation on already materialized direction arrays. Across the three structure groups, median baseline generation was roughly 0.35–0.36 ms and cap filtering 0.95–0.99 ms; expanded generation 13.79–15.44 ms and cap filtering 7.48–8.52 ms. Direct baseline full scoring took about 0.025–0.028 ms median; extended full scoring about 0.058–0.069 ms. These are local measurements; both enumeration and multiple candidate scoring contribute to overhead. Even a matched number of score calls does not pay for the additional generation, so no wall-time speedup is demonstrated.

The mathematically justified output is the complete small minimal-support classification and exact integer enumeration. The computational evidence suggests two-row weighted repairs as a targeted optional route, only when a structural prior favors them. For generic synthetic objectives, direct singleton/pair search with its cheaper enumeration is a strong default. Returning to archived Omega would require a justified finite correction scale, exact nonlinear lock verification, cap and cancellation checks, and a matched transformed-basis control. None of those real-target claims is made here.

## Appendix: self-contained verifier and recorded aggregate output

Run Python 3 with NumPy. All generated matrices are synthetic. No archive input or network connection is needed.

~~~python
import itertools,math,json,time
from collections import Counter
from fractions import Fraction
import numpy as np

def primitive(v):
    g=math.gcd(*map(int,v))
    if not g:return None
    v=tuple(int(x)//g for x in v)
    return tuple(-x for x in v) if next(x for x in v if x)<0 else v

def kernels(J,include_triples=True):
    """Enumerate all primitive minimal-support integer null directions, support <=3."""
    m,n=J.shape; support=[set(np.flatnonzero(J[:,i])) for i in range(n)]
    ans=[];kind=Counter()
    for i,s in enumerate(support):
        if not s:ans.append(((i,),(1,), 'zero'));kind['zero']+=1
    for q in itertools.combinations(range(n),2):
        i,j=q
        if not support[i] or support[i]!=support[j]:continue
        z=next(iter(support[i]));v=primitive([J[z,j],-J[z,i]])
        if all(v) and np.all(J[:,q]@np.array(v)==0): ans.append((q,v,'pair'));kind['pair']+=1
    if not include_triples:return ans,kind
    for q in itertools.combinations(range(n),3):
        if any(not support[i] for i in q):continue
        rows=set.union(*(support[i] for i in q))
        if len(rows) not in (2,3) or any(sum(r in support[i] for i in q)<2 for r in rows):continue
        a=J[:,q]
        v=None
        for i,j in itertools.combinations(sorted(rows),2):
            x=a[i];y=a[j]
            w=primitive([x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]])
            if w is not None:v=w;break
        if v is None or not all(v) or not np.all(a@np.array(v)==0):continue
        # Rank 2 and all nonzero minors imply every pair independent.
        if len(rows)==3:
            assert all(len(support[i])==2 for i in q) and len(set(tuple(sorted(support[i])) for i in q))==3
        typ='two_row' if len(rows)==2 else 'triangle'
        ans.append((q,v,typ));kind[typ]+=1
    return ans,kind

def bounded(J,cirs,x,cap=3):
    n=len(x); out={}
    for q,v,typ in cirs:
        for orient in (-1,1):
            w=np.array(v,dtype=np.int64)*orient
            # any move is integer multiple of primitive vector; max coefficient
            # change is 2*cap, so enumerate up to 2*cap safely.
            for k in range(1,2*cap+1):
                d=np.zeros(n,dtype=np.int64);d[list(q)]=k*w
                if np.any(np.abs(x+d)>cap):break
                assert np.all(J@d==0)
                t=tuple(map(int,d))
                assert t not in out
                out[t]=typ
    return out

def rank_fraction(M):
    a=[[Fraction(int(x)) for x in row] for row in M]
    r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];z=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                c=a[i][j]/z;a[i]=[v-c*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def independent_brute(J,x,cap):
    n=len(x);out=set();checks=0;mins=0
    dependent={}
    for k in range(1,4):
        for q in itertools.combinations(range(n),k):
            dep=rank_fraction(J[:,q])<k;dependent[q]=dep
            if not dep or (k>1 and any(dependent[sub] for sub in itertools.combinations(q,k-1))):continue
            mins+=1
            vals=[[v for v in range(-cap-int(x[i]),cap-int(x[i])+1) if v] for i in q]
            # Enumerate every bounded move on minimal dependent support directly.
            for v in itertools.product(*vals):
                checks+=1
                if all(sum(int(J[r,i])*d for i,d in zip(q,v))==0 for r in range(J.shape[0])):
                    z=[0]*n
                    for i,d in zip(q,v):z[i]=d
                    out.add(tuple(z))
    return out,checks,mins

def gen(rng,components,mode):
    cols=[]
    def add(rowvals):
        z=np.zeros(3*components,dtype=np.int64)
        for j,v in rowvals:z[j]=v
        cols.append(z)
    for g in range(components):
        off=3*g
        for j in range(3):
            add([(off+j,1)])
            add([(off+j,int(rng.choice([-1,1])*rng.integers(1,5)))])
        for e,(u,v) in enumerate([(0,1),(1,2),(2,0)]):
            if mode=='balanced':
                p=(1,2,3);k=(1,2,2)[e]
                add([(off+u,p[u]*k),(off+v,-p[v]*k)])
            elif mode=='positive':
                add([(off+u,1),(off+v,2)])
            else:
                add([(off+u,int(rng.choice([-1,1]))),(off+v,int(2*rng.choice([-1,1])))])
            a,b=rng.integers(1,5,2);sgn=(1,1) if mode=='positive' else rng.choice([-1,1],2)
            add([(off+u,int(a*sgn[0])),(off+v,int(b*sgn[1]))])
    for _ in range(2*components):add([])
    return np.array(cols,dtype=np.int64).T

def direct(A,r,moves):
    X=np.asarray(moves,dtype=np.int64)
    z=r+X@A.T
    return np.sum(z*z,axis=1)

def gram(A,r,moves):
    X=np.asarray(moves,dtype=np.int64);G=A.T@A;g=A.T@r
    return int(r@r)+2*(X@g)+np.sum((X@G)*X,axis=1)

def run():
    brute=dict(fixtures=0,checks=0,minimal_supports=0,bounded_moves=0)
    for mode,seed in itertools.product(['balanced','positive','random'],range(12)):
        rng=np.random.default_rng(20261224+seed+100*['balanced','positive','random'].index(mode))
        J=gen(rng,1,mode);x=rng.integers(-1,2,J.shape[1]);c,k=kernels(J);actual=bounded(J,c,x)
        expected,ch,mins=independent_brute(J,x,3)
        assert set(actual)==expected and len(c)==mins
        brute['fixtures']+=1;brute['checks']+=ch;brute['minimal_supports']+=mins;brute['bounded_moves']+=len(actual)
    records=[]
    for mode,seed in itertools.product(['balanced','positive','random'],range(24)):
        rng=np.random.default_rng(20261225+seed+100*['balanced','positive','random'].index(mode));J=gen(rng,2,mode);n=J.shape[1];x=rng.integers(-1,2,n)
        gb=[];ge=[];bb=[];be=[]
        for repeat in range(3):
            t=time.perf_counter_ns();cb,kb=kernels(J,False);gb.append((time.perf_counter_ns()-t)/1e6)
            t=time.perf_counter_ns();baseonly=bounded(J,cb,x);bb.append((time.perf_counter_ns()-t)/1e6)
            t=time.perf_counter_ns();c,k=kernels(J);ge.append((time.perf_counter_ns()-t)/1e6)
            t=time.perf_counter_ns();moves=bounded(J,c,x);be.append((time.perf_counter_ns()-t)/1e6)
        gen_ms=float(np.median(ge));bound_ms=float(np.median(be));base_gen_ms=float(np.median(gb));base_bound_ms=float(np.median(bb))
        assert set(baseonly)=={z for z,v in moves.items() if v in ('zero','pair')}
        base=list(z for z,v in moves.items() if v in ('zero','pair'));extra=list(z for z,v in moves.items() if v in ('two_row','triangle'))
        assert base and extra
        if mode=='positive':assert not any(v=='triangle' for v in moves.values()) and not k['triangle']
        A=rng.integers(-3,4,(16,n))
        q=min(len(base),len(extra),32)
        # Same baseline ordering in both policies; allocation fixed before objectives.
        base=[base[i] for i in rng.permutation(len(base))];extra=[extra[i] for i in rng.permutation(len(extra))]
        for objective in ('random','planted'):
            if objective=='random':r=rng.integers(-10,11,16)
            else:r=-(A@np.array(extra[int(rng.integers(len(extra)))]))+rng.integers(-1,2,16)
            b=direct(A,r,base);e=direct(A,r,extra)
            assert np.array_equal(b,gram(A,r,base)) and np.array_equal(e,gram(A,r,extra))
            incumbent=int(r@r)
            # Include the zero update as shared incumbent, not an extra scored candidate.
            full_base=min(incumbent,int(b.min()));full_extended=min(full_base,int(e.min()))
            matched_base=min(incumbent,int(b[:q].min()))
            matched_extended=min(incumbent,int(b[:q//2].min()) if q//2 else incumbent,int(e[:q-q//2].min()))
            # Benchmark actual direct scoring only, with arrays already materialized;
            # generation and bounded enumeration also separately recorded.
            bm=np.array(base,dtype=np.int64);em=np.array(base+extra,dtype=np.int64)
            ts=[];te=[]
            for _ in range(3):
                t=time.perf_counter_ns();direct(A,r,bm);ts.append((time.perf_counter_ns()-t)/1e6)
                t=time.perf_counter_ns();direct(A,r,em);te.append((time.perf_counter_ns()-t)/1e6)
            records.append(dict(mode=mode,objective=objective,seed=seed,circuits=dict(k),base=len(base),extra=len(extra),extra_triangle=sum(v=="triangle" for v in moves.values()),matched=q,full_base=full_base,full_extended=full_extended,matched_base=matched_base,matched_extended=matched_extended,incumbent=incumbent,gen_ms=gen_ms,bound_ms=bound_ms,base_gen_ms=base_gen_ms,base_bound_ms=base_bound_ms,base_score_ms=float(np.median(ts)),extended_score_ms=float(np.median(te))))
    S=dict(brute=brute,structures=72,objectives=len(records),all_score_checks=sum(x['base']+x['extra'] for x in records),groups=[])
    for mode,obj in itertools.product(['balanced','positive','random'],['random','planted']):
        a=[x for x in records if x['mode']==mode and x['objective']==obj]
        S['groups'].append(dict(mode=mode,objective=obj,fixtures=len(a),circuits={k:sum(x['circuits'].get(k,0) for x in a) for k in ['zero','pair','two_row','triangle']},base_scores=sum(x['base'] for x in a),extra_scores=sum(x['extra'] for x in a),triangle_scores=sum(x['extra_triangle'] for x in a),matched_scores=sum(x['matched'] for x in a),full_improvements=sum(x['full_extended']<x['full_base'] for x in a),matched_wins=sum(x['matched_extended']<x['matched_base'] for x in a),matched_ties=sum(x['matched_extended']==x['matched_base'] for x in a),matched_losses=sum(x['matched_extended']>x['matched_base'] for x in a),base_improved_incumbent=sum(x['full_base']<x['incumbent'] for x in a),extended_improved_incumbent=sum(x['full_extended']<x['incumbent'] for x in a),median_base_gen_ms=float(np.median([x['base_gen_ms'] for x in a])),median_base_bound_ms=float(np.median([x['base_bound_ms'] for x in a])),median_gen_ms=float(np.median([x['gen_ms'] for x in a])),median_bound_ms=float(np.median([x['bound_ms'] for x in a])),median_base_score_ms=float(np.median([x['base_score_ms'] for x in a])),median_extended_score_ms=float(np.median([x['extended_score_ms'] for x in a]))))
    print(json.dumps(S,indent=2))
if __name__=='__main__':run()
~~~

~~~json
{
  "brute": {
    "fixtures": 36,
    "checks": 276948,
    "minimal_supports": 1453,
    "bounded_moves": 2139
  },
  "structures": 72,
  "objectives": 144,
  "all_score_checks": 17566,
  "groups": [
    {
      "mode": "balanced",
      "objective": "random",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 148,
        "two_row": 1712,
        "triangle": 56
      },
      "base_scores": 950,
      "extra_scores": 1506,
      "triangle_scores": 143,
      "matched_scores": 765,
      "full_improvements": 9,
      "matched_wins": 5,
      "matched_ties": 12,
      "matched_losses": 7,
      "base_improved_incumbent": 24,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.35225,
      "median_base_bound_ms": 0.9498235,
      "median_gen_ms": 15.439643,
      "median_bound_ms": 8.4851,
      "median_base_score_ms": 0.028012000000000002,
      "median_extended_score_ms": 0.058608
    },
    {
      "mode": "balanced",
      "objective": "planted",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 148,
        "two_row": 1712,
        "triangle": 56
      },
      "base_scores": 950,
      "extra_scores": 1506,
      "triangle_scores": 143,
      "matched_scores": 765,
      "full_improvements": 24,
      "matched_wins": 12,
      "matched_ties": 6,
      "matched_losses": 6,
      "base_improved_incumbent": 22,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.35225,
      "median_base_bound_ms": 0.9498235,
      "median_gen_ms": 15.439643,
      "median_bound_ms": 8.4851,
      "median_base_score_ms": 0.027807,
      "median_extended_score_ms": 0.0580625
    },
    {
      "mode": "positive",
      "objective": "random",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 168,
        "two_row": 1632,
        "triangle": 0
      },
      "base_scores": 996,
      "extra_scores": 2235,
      "triangle_scores": 0,
      "matched_scores": 768,
      "full_improvements": 13,
      "matched_wins": 3,
      "matched_ties": 10,
      "matched_losses": 11,
      "base_improved_incumbent": 24,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.357593,
      "median_base_bound_ms": 0.9564845,
      "median_gen_ms": 13.793556500000001,
      "median_bound_ms": 8.523818,
      "median_base_score_ms": 0.0280825,
      "median_extended_score_ms": 0.06854350000000001
    },
    {
      "mode": "positive",
      "objective": "planted",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 168,
        "two_row": 1632,
        "triangle": 0
      },
      "base_scores": 996,
      "extra_scores": 2235,
      "triangle_scores": 0,
      "matched_scores": 768,
      "full_improvements": 24,
      "matched_wins": 13,
      "matched_ties": 4,
      "matched_losses": 7,
      "base_improved_incumbent": 21,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.357593,
      "median_base_bound_ms": 0.9564845,
      "median_gen_ms": 13.793556500000001,
      "median_bound_ms": 8.523818,
      "median_base_score_ms": 0.027727,
      "median_extended_score_ms": 0.06788749999999999
    },
    {
      "mode": "random",
      "objective": "random",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 153,
        "two_row": 1692,
        "triangle": 12
      },
      "base_scores": 959,
      "extra_scores": 2137,
      "triangle_scores": 28,
      "matched_scores": 768,
      "full_improvements": 13,
      "matched_wins": 5,
      "matched_ties": 10,
      "matched_losses": 9,
      "base_improved_incumbent": 24,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.3618945,
      "median_base_bound_ms": 0.9933095000000001,
      "median_gen_ms": 14.48417,
      "median_bound_ms": 7.482476,
      "median_base_score_ms": 0.0253935,
      "median_extended_score_ms": 0.058077500000000004
    },
    {
      "mode": "random",
      "objective": "planted",
      "fixtures": 24,
      "circuits": {
        "zero": 96,
        "pair": 153,
        "two_row": 1692,
        "triangle": 12
      },
      "base_scores": 959,
      "extra_scores": 2137,
      "triangle_scores": 28,
      "matched_scores": 768,
      "full_improvements": 24,
      "matched_wins": 10,
      "matched_ties": 7,
      "matched_losses": 7,
      "base_improved_incumbent": 22,
      "extended_improved_incumbent": 24,
      "median_base_gen_ms": 0.3618945,
      "median_base_bound_ms": 0.9933095000000001,
      "median_gen_ms": 14.48417,
      "median_bound_ms": 7.482476,
      "median_base_score_ms": 0.0271705,
      "median_extended_score_ms": 0.0620635
    }
  ]
}
~~~

---

## Source: [mod17-thirteen-entry-floor-equality.md](mod17-thirteen-entry-floor-equality.md)

Source blob: `5a8269299d581f0a6152ae3b5b0b301e187de790`.

# Modulo 17 configuration-LP floor equality through thirteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite extension, no global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most thirteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum.

Earlier papers established the structural theorem through six entries and exact finite extensions through nine and eleven entries. This paper certifies the new lengths twelve and thirteen. No claim is made about length fourteen or greater.

## Reduction

An atom is a primitive nonempty balanced multiset. The configuration LP has nonnegative real atom coefficients, exact coordinatewise reproduction of the target, and objective equal to the sum of coefficients. Every balanced multiset partitions into atoms, and the finite atom catalog has length bound 17 by distinct partial sums.

Remove zeros (which obligatorily occur as singleton atoms) and all possible distinct inverse pairs. This decreases both optima by exactly the number of extracted groups. For a pair P={r,−r}, choose an optimum maximizing its count or coefficient. If below min(x_r,x_{−r}), distinct atoms other than P contain r and −r separately; exchange them for P plus an atom partition of their nonempty balanced remainder. The exchange preserves constraints, cannot decrease objective and increases the pair coefficient, a contradiction. For the LP exchange a small common positive amount of the two atoms. Restriction of the saturated optimum and extension by the removed pairs establish exact additivity. There is no nonzero self-inverse residue modulo 17.

The remaining balanced target has no zero or opposite pair, and all usable atoms have length at least three. Thus at lengths twelve and thirteen L≤n/3<5. If I=4 floor equality is automatic; if I≤3 it suffices to certify a dual cost strictly below I+1.

Multiplication by any nonzero residue is a unit automorphism. It preserves balanced partitions and configuration LP constraints, so sorted target representatives under all sixteen units suffice. Dual catalogs can also be normalized under the unit action on the target support, independently of its multiplicities.

## Rational dual criterion and catalog compression

A price vector y on a support S is a feasible configuration-LP dual if every atom supported on S has y-weight at least one. We certify this by checking:
- each coordinate y_r≥1/8;
- every balanced multiset of lengths three to seven on S has y-weight at least one.

All longer atoms then automatically have weight at least one. There are no usable atoms of lengths one or two. Consequently the price cost y·X bounds the entire configuration LP optimum, not just a short-atom restriction.

The discovery procedure enumerated canonical targets by direct inverse-pair support selection, orientation, and positive multiplicity compositions. It computed integer optima by memoized multiset recursion and used numerical LP only to propose rational prices. All candidate prices and costs were independently checked as exact fractions. The resulting certificate rows were compressed: normalize their support under all units, deduplicate price vectors, and retain a finite subcatalog covering every required target. The resulting catalog contains **1,013 rational vectors on 409 support orbits** rather than a separate row for all 14,675 required targets.

The verifier proves validity without trusting the numerical solver, the integer optima used in discovery, or the coverage algorithm. It checks every catalog vector against every relevant short balanced multiset, enumerates all reduced targets through an independent sorted-prefix recursion with inverse exclusion, computes the integer optimum on indexed masks, normalizes the support, and directly finds an exact rational cost below the relevant threshold.

## Complete census

| Reduced length | Balanced opposite-free multisets | Target unit orbits | I=1 | I=2 | I=3 | I=4 | Targets requiring dual |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | 128,704 | 8,044 | 7 | 776 | 5,971 | 1,290 | 6,754 |
| 13 | 219,536 | 13,721 | 5 | 645 | 7,271 | 5,800 | 7,921 |

The original per-target rational dual rows have maximum costs at length twelve of 5/3, 11/4, 19/5 for I=1,2,3 respectively; at length thirteen they have maxima 7/4, 41/16, 23/6 respectively. All are strictly below the respective thresholds. The compressed replay below independently finds a covering price for every target, and reports its own maximum costs, which need not equal the uncompressed maxima.

## Standalone exact replay

The compressed certificate table has uncompressed SHA-256 32d545d6fb7181e7b4ce63d7775986c84bdb751d9c90ef29f75364e11b9b9009. This verifier uses only the Python standard library. All rational checking of atom inequalities is performed by clearing denominators and using integer comparisons.

```python
from itertools import combinations_with_replacement as cwr
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
from pathlib import Path
m=17
def canonical(x):return min(tuple(sorted(a*r%m for r in x)) for a in range(1,m))
def reduced(n):
    # independently enumerate sorted residue prefixes, prohibiting inverse pairs as added.
    def walk(p,total,used,last):
        if len(p)==n-1:
            r=(-total)%m
            if r>=last and not (used>>(m-r)&1):
                yield p+(r,)
            return
        for r in range(last,m):
            if used>>(m-r)&1:continue
            yield from walk(p+(r,),total+r,used|1<<r,r)
    yield from walk((),0,0,1)
def integer(x):
    n=len(x);M=(1<<n)-1
    sm=bytearray(M+1)
    byfirst=[[] for _ in x]
    for q in range(1,M+1):
        b=q&-q;i=b.bit_length()-1
        sm[q]=(sm[q-b]+x[i])%m
        if sm[q]==0:byfirst[i].append(q)
    for rows in byfirst:rows.sort(key=int.bit_count)
    @lru_cache(None)
    def f(q):
        if not q:return 0
        assert sm[q]==0
        lim=q.bit_count()//3
        if lim==1:return 1
        b=q&-q;i=b.bit_length()-1
        best=1
        for t in byfirst[i]:
            if t.bit_count()>q.bit_count()-3:break
            if t&q==t:
                best=max(best,1+f(q^t))
                if best==lim:return best
        return best
    return f(M)
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
import base64,zlib,hashlib
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="32d545d6fb7181e7b4ce63d7775986c84bdb751d9c90ef29f75364e11b9b9009"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for a in columns(S):assert sum(u*v for u,v in zip(Y,a))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==409 and sum(map(len,catalog.values()))==1013
used=set()
for n in (12,13):
    tc=0;nc=0;hist={};need=0;maxcost={}
    for x in reduced(n):
        tc+=1
        if x!=canonical(x):continue
        nc+=1;I=integer(x);hist[I]=hist.get(I,0)+1
        if I==n//3:continue
        need+=1
        S=tuple(sorted(set(x)))
        a=min(range(1,17),key=lambda a:tuple(sorted(a*r%17 for r in S)))
        SB=sorted((a*r%17,x.count(r)) for r in S)
        S=tuple(r for r,c in SB);b=tuple(c for r,c in SB)
        used.add(S)
        cost=min(F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog[S])
        assert cost<I+1
        maxcost[I]=max(maxcost.get(I,F(0)),cost)
    print(n,tc,nc,sorted(hist.items()),need,sorted(maxcost.items()),flush=True)
assert used==set(catalog)
print("all 1013 dual rows validated; every required target covered")
```

The two census rows must match the table, every needed target must have exact dual cost below its integer optimum plus one, and every catalog support must be encountered. The replay then prints its final successful validation line. This completes the finite length-thirteen theorem; the unrestricted modulus-17 equality question remains open.

---

## Source: [r8-positive37-one-zero-six-midpoint-valuations.md](r8-positive37-one-zero-six-midpoint-valuations.md)

Source blob: `acd4d3b597b6c5c2fc54c0e0196fc65089ffe86c`.

# At least six midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field, feature-rank and pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Five-midpoint necessary condition](r8-positive37-one-zero-five-midpoint-valuations.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, then at every place v above 7, with e=v(7) in integer normalization, at least six of the defects have valuation exactly e/2. The theorem advances the preceding bound of five midpoint defects, makes no sign-balance assumption, and does not resolve unrestricted positive rank 37.

## 1. Setup, exact feature pairing and moments

We use the notation and established reduction of the five-midpoint paper. Let x_i be the 36 seven-dimensional unit vectors in their reduced design, rho_i their signed defects, alpha_i=(35+rho_i²)^(-1) their weights of total one, t_i=rho_i/sqrt(7) and b_i=7alpha_i=(5+t_i²)^(-1). Extend the local field as needed to contain all Gram entries, roots used in scaling, and a root of −5. Denote its characteristic-seven residue field by k. Nodes are low, middle or high when v(rho_i) is respectively less than, equal to or greater than e/2, with counts l,m,h. Middle nodes have nonzero t_i residue u_i, while high nodes have t_i residue zero.

The preceding residue-rank argument gives a low/high principal residue matrix with ranks r_L,r_H satisfying

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,
    r_L+r_H<=7.

It also establishes zero low-high pairing and nonzero low-middle pairing after the low-node scaling. Suppose m=5, so l+h=31. The inequalities permit only (l,h)=(1,30),(0,31), each with r_H=7, as verified in Section 6. The low vector in the first case would pair to zero against a full rank-seven high span and nontrivially against middle nodes, impossible. Thus l=0,h=31. The entire ordinary Gram is integral at the place; the residue high block has rank seven. As in the previous paper we can choose seven high vectors whose principal Gram minor B has unit determinant and use them as a basis. All vectors x_i have integral coordinates, since the coordinate column is B^(-1)G[I,i], and their inner product is given by the integral nonsingular symmetric metric B. We retain the letter x for actual local coordinates and denote residue vectors by capital letters as needed.

The real spherical feature identity from the reduction, for phi(x)=(1,sqrt(7)x,sqrt(63/2)(xx^T−I/7)) in Euclidean coordinates, is Phi^T Phi=W^(-1)−rho rho^T with W=diag(alpha_i). Since rho^T W rho=1, this gives Phi W rho=0 and Phi W Phi^T=I. In particular the following local identities hold in our chosen coordinates:

    sum b_i=7,  sum b_i x_i=0,  sum b_i x_i⊗x_i=B^(-1),
    sum t_i b_i=0,  sum t_i b_i x_i=0,  sum t_i b_i x_i⊗x_i=0.

The second-moment identities are obtained from the constant-quadratic off-block of the feature covariance and the quadratic coordinates of Phi W rho=0. The original Euclidean second moment is I/7; expressing in the chosen basis and multiplying by 7 gives B^(-1).

For z(x)=(x,x⊗x) use the exact block-diagonal bilinear form M_0 whose linear form is B and whose quadratic form is (9/2) times the induced tensor inner product minus (1/2) times the product of trace functionals relative to B. On unit vectors the pairing equals

    M_0(z_i,z_j)=K(c_ij)/7=[i=j]/b_i−t_i t_j,
    K(c)=(63c²+14c−7)/2.

In the residue field, the corresponding polynomial on unit vectors is P(c)/2 where P(c)=2c²+2c−1. Thus every distinct pair involving a high node has c=(-1±eta)/2, eta²=3; for distinct middle nodes P(c_ij)=−2u_i u_j. The 31 high features are pairwise orthogonal of norm 5, span a nondegenerate subspace, and all middle features lie in its four-dimensional orthogonal complement.

We will also use nonsingularity of the full feature pairing over k. The induced form on symmetric tensors is nondegenerate because B is nondegenerate and characteristic is not two: the symmetric and alternating subspaces of the tensor square are orthogonal complementary subspaces. The quadratic M_0 form reduces to the induced form minus (1/2) times the product of traces (9/2=1 in k). Its trace functional corresponds to tensor g=B^(-1), of squared norm 7=0 in k. The associated rank-one perturbation of the identity is therefore square-zero and its subtraction leaves an invertible operator. The linear part is nondegenerate as well. Consequently the four-dimensional complement of the high features is itself nondegenerate.

## 2. At least two singular nodes of the same residue sign

A middle node is singular if u_i²=2, equivalently its b_i has negative valuation. First suppose the five middle coordinate residue vectors are all distinct. There is a dependence among their five features in the four-dimensional complement. As shown in the previous paper, any three distinct unit-coordinate features z(X) are independent: a full-support dependence of three yields X diag(a_i)X^T=0 and hence rank X<=1 by the isotropic subspace dimension bound; a rank-one span has at most two unit vectors. Two proportional features have the same coordinates. Thus a minimal dependence among the five features has support q=4 or 5. From the dependence we get sum a_i x_i=0 and sum a_i x_i⊗x_i=0; contracting with the norm gives sum a_i=0. The row space of augmented columns (1,x_i) is totally isotropic for the nonsingular diagonal form diag(a_i) on k^q, of dimension at most floor(q/2)=2. The coordinate vectors in this support therefore lie on an affine line. At least four distinct unit points on it force its degree-two norm polynomial to be identically one. All mutual inner products equal one, so the residue equation P(1)=3=−2u_i u_j yields u_i u_j=2 on every pair of this support. Thus they have a common residue u with u²=2, at least four singular nodes of one sign.

Otherwise two middle coordinate vectors coincide. Comparing their pairings with a different middle coordinate vector forces their u_i equal (the third u is nonzero). If all middle vectors coincide then the pair products 2 again force a common residue. Their mutual inner product is one, hence the repeated pair is singular with the same residue u. In all cases there are at least two singular nodes sharing one residue root u of 2.

## 3. Sign-separated poles and exclusion of the one-sign case

Choose t_0²=−5 with residue u. A singular node has residue epsilon*u for epsilon=+1 or −1. The exact identity

    t_i b_i=epsilon*t_0 b_i+1/(t_i+epsilon*t_0)

has an integral correction term reducing to 1/(2epsilon*u). For nonsingular middle residues w_i, b_i is integral with residue A_i=(5+w_i²)^(-1). For high nodes b_i reduces to 1/5 and t_i b_i to zero.

For f_i successively equal to 1, x_i and x_i⊗x_i, let B_+(f),B_-(f) be the sign-group sums of b_i f_i over the singular nodes. The exact moment identities of Section 1 show their sum is integral. Applying the defect-weighted identities and the displayed pole formula shows their difference times t_0 is integral. Since t_0 and 2 are units, both sums are integral. A singular sign group therefore cannot have just one node (take f_i=1).

Suppose all singular nodes have the same residue u; let their number be s>=2. Apply the scalar and linear moment equations with f_i the corresponding residue coordinate, or 1. Eliminating the aggregate B(f) via the defect equation gives

    (1/5) sum_high f_i = (1/4) sum_singular f_i + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)].

Indeed the singular correction in the defect sum is sum f_i/(2u), and u²=2, 5=−u²; the nonsingular coefficient simplifies from (w_i/u−1)/(5+w_i²). The scalar case shows the total of the right-hand coefficients equals h/5 in F_7.

Taking the inner product of the vector identity with any high vector gives a constant-term mismatch of 3/10=1 in F_7 after inserting the off-diagonal values (-1±eta)/2. More precisely, write s_j=±1 for the signs of its pairings with the nonsingular middle nodes; the identity implies

    sum_nonsingular c_j s_j belongs to F_7 + kappa/eta,
    kappa=3/5 !=0 in F_7.

All contributions from high and singular nodes to the eta coefficient are in F_7. The displayed coset follows by doubling the constant-term mismatch; the eta-independent equality gives the stated shift. Because eta²=3 is nonsquare in F_7, the coset is disjoint from F_7. If there are at most one nonsingular node, each coefficient lies in F_7 by the scalar sum, impossible. If there are two, their coefficients sum to an element of F_7, hence their signs must be opposite on every high row. Their coordinate vectors A,B then satisfy <x,A+B>=−1 for every high x. For each of seven independent linear coordinate functionals q, the polynomial q(x)(<x,A+B>+1) vanishes on all high vectors. The resulting seven independent linear functionals on linear-plus-quadratic features (independent by their linear parts) force high feature rank<=28, contradicting 31.

There can also be three nonsingular nodes, when s=2. Their coefficients c_1,c_2,c_3 have sum c_* in F_7. The signs on a high row cannot all agree. Let j be its unique minority index and epsilon its sign. The weighted sign sum is epsilon*(2c_j−c_*), so the coset above requires

    c_j belongs to F_7 + epsilon*kappa/(2eta).

For fixed j the two sign choices give disjoint cosets. If all three indices could occur, the sum c_* would lie in F_7 plus (epsilon_1+epsilon_2+epsilon_3)kappa/(2eta), impossible because the sum of three signs is ±1 or ±3, nonzero in F_7. Thus at most two sign patterns can occur. They cannot be complementary, since complementing preserves the minority index and switches its uniquely determined sign. Two non-complement patterns in three binary coordinates share at least one fixed sign. Consequently at least one nonsingular middle vector A pairs with every high x at a fixed nonzero value lambda=(-1±eta)/2 (neither is zero). The seven polynomial relations q(x)(<x,A>−lambda)=0 again force high feature rank<=28, contradiction. This excludes all one-sign cases, including the four-distinct affine-line support in Section 2 unless an opposite sign group exists; a singleton opposite pole is already impossible.

## 4. Two opposite singular groups of sizes two and three

If opposite singular groups exist, both contain at least two nodes. With five middle nodes there are only two possibilities: sizes two and three, all singular; or sizes two and two with one nonsingular node. Consider the first, naming the size-two group's residue u and the size-three group's residue −u.

Within a two-node group the scalar and vector aggregates are integral. Both coefficients b_1,b_2 have negative valuation and b_1+b_2 is integral, so b_1/b_2 reduces to −1. Since b_1(x_1−x_2) is integral (subtract (b_1+b_2)x_2 from their vector sum), their residue coordinates coincide, say A. In a three-node group the scalar, linear and quadratic aggregates are integral. If all three residue features were distinct, they would be independent as in Section 2, giving an integral matrix of features with a unit three-column minor; solving its aggregate equation would force each b_i integral, contradiction. If exactly two residue coordinate vectors occur, let x_1,x_2 have common residue X and x_3 distinct residue Y. Divide the integral scalar, linear and quadratic aggregates by b_3, of negative valuation. Their reductions vanish. The scalar gives (b_1+b_2)/b_3 reducing to −1; the linear gives (b_1/b_3)(x_1−x_2) integral with residue X−Y. The quadratic then reduces to

    −X⊗X + X⊗(X−Y)+(X−Y)⊗X + Y⊗Y = (X−Y)⊗(X−Y)=0,

forcing X=Y. Thus all three coincide, say at B. Here A!=B because their opposite-sign feature pairing is 2, not the norm 5.

The scalar mass and defect equations give the residues of the two scalar aggregates B_2=0 and B_3=5. Indeed high mass h/5=31/5=2 in k, so B_2+B_3=5; the correction terms give u(B_2−B_3)+(2−3)/(2u)=0, or B_2−B_3=2. The defect-weighted sum of b_i over the size-three group has residue S_3=−u B_3−3/(2u)=3u.

As in the preceding five-midpoint proof define the tangent feature w as the residue of b_1(z(x_1)−z(x_2)) in the size-two group. Its linear component d is tangent to A, its quadratic component A⊗d+d⊗A, and b_1(t_1−t_2) reduces to 1/u. It is integral, and orthogonal to the high span, by the exact feature Gram. Let Z_3 be the residue of the integral size-three group aggregate sum b_i z(x_i), also orthogonal to the high span since its pairing with a high feature is −t_high times the integral defect-weighted scalar sum for the group.

The exact feature pairing M_0 gives norms 5 for z_A,z_B and cross pairing 2. The tangent norm is −B_2−1/u²=3, with own-pairing zero and opposite-pairing one, by the exact difference calculation from the five-midpoint proof. The aggregate Z_3 has norm B_3−S_3²=1, pairings −u S_3=1 with z_A, 1+u S_3=0 with z_B, and −S_3/u=4 with w. Thus its four-feature pairing matrix in order z_A,z_B,w,Z_3 is

    [[5,2,0,1], [2,5,1,0], [0,1,3,4], [1,0,4,1]]  (mod 7).

The first three have determinant 2, while the full determinant is zero. Since the complement is nondegenerate of dimension four, the four features are dependent. Solving against the first three gives

    Z_3 = 4 z_A + z_B + w.

We need one more consequence of the three-node aggregate, a curvature rank bound. Choose nodes 1,2 with smallest valuations of b_i in that three-node group; these valuations coincide because a uniquely most singular coefficient could not cancel in the integral scalar sum. Use x_3 as reference, y_i=x_i−x_3, and p=b_1 y_1+b_2 y_2. It is integral by the aggregate vector equation; the y_i have strictly positive coordinate valuations. Let lambda=b_1/b_2 be a unit. Then y_2=−lambda y_1+p/b_2. The aggregate curvature matrix E=sum b_i(x_i−x_3)⊗(x_i−x_3) is integral because the scalar, vector and quadratic aggregates are. Expanding gives

    E=(b_1+b_1²/b_2)y_1⊗y_1 − lambda(y_1⊗p+p⊗y_1)+(1/b_2)p⊗p.

The last two terms have zero residue, so the first term is an integral matrix of rank at most one and the residue of E has rank at most one.

On the other hand the relation Z_3=4z_A+z_B+w determines both the linear aggregate Y_3=4A+B+d and the quadratic aggregate 4A⊗A+B⊗B+A⊗d+d⊗A. The scalar aggregate is B_3=5. Subtracting the constant and first-order terms at B gives the curvature residue

    E_bar=4V⊗V+V⊗d+d⊗V,    V=A−B!=0.

If V,d were independent, this matrix would have rank two: in their span the coefficient matrix [[4,1],[1,0]] is nonsingular. Thus d is proportional to V. Tangency <A,d>=0 and <A,V>=1−<A,B>!=0 (otherwise their unit feature pairing would be 5, not 2) force d=0. Then w=0, contradicting its opposite pairing 1. This excludes the two-plus-three singular case.

## 5. Two opposite singular pairs and one nonsingular midpoint

Name the repeated residue coordinate vectors A,B for the groups of sign +u and −u. Their coincidences follow from the two-node pole argument in Section 4, and A!=B by their distinct feature pairing. Write the singleton's coordinate vector as C and its residue as w=k_0 u with k_0!=0,±1 (these conditions express a nonzero nonsingular midpoint). Set W_0=1/[2(k_0²−1)], the singleton b residue. Scalar mass and defect equations give pair aggregate residues

    B_A=(5−(1+k_0)W_0)/2,
    B_B=(5−(1−k_0)W_0)/2.

Define tangent features w_A,w_B with linear components d_A,d_B, exactly as for w in Section 4. They are orthogonal to the high span; they have quadratic components A⊗d_A+d_A⊗A and B⊗d_B+d_B⊗B, and satisfy tangency. Their norms are −B_A−1/u²=4+2/(k_0−1) and −B_B−1/u²=4−2/(k_0+1), respectively. The exact feature Gram gives the other pairings just as in the previous midpoint proof: own pairing zero, opposite pairing one, tangent cross pairing 4. In the order z_A,z_B,w_A,w_B their matrix is

    [[5,2,0,1], [2,5,1,0],
     [0,1,4+2/(k_0−1),4], [1,0,4,4−2/(k_0+1)]].

Its determinant is k_0²/(k_0²−1) in characteristic seven, nonzero. Thus these four vectors form a basis of the complement. The singleton z_C has pairings (−2k_0,2k_0,−k_0,k_0) with them, from the exact cross formula. Solving the resulting linear system gives

    z_C=a z_A+b z_B+gamma(w_A−w_B),
    a=k_0−3+3/k_0, b=−k_0−3−3/k_0, gamma=−2k_0+2/k_0.

Here a+b=1 and gamma!=0. Section 6 verifies the determinant and coefficient identity symbolically in F_7(k_0), with denominators nonzero in every allowed specialization.

Write V=A−B, D=d_A−d_B and T=C−B. The linear part gives T=aV+gamma D. The quadratic part, after subtracting the common constant B⊗B and cancelling B⊗T+T⊗B using the linear equation, gives

    T⊗T=a V⊗V+gamma(V⊗d_A+d_A⊗V).

The left side has rank at most one, and gamma!=0. If V,d_A were independent, the right side would have rank two, since its coefficient matrix [[a,gamma],[gamma,0]] has nonzero determinant. Thus d_A is proportional to V; tangency to A and <A,V>!=0 force d_A=0. Its tangent feature would be zero, contradicting its opposite pairing with z_B of one. This excludes the last case and proves the theorem.

## 6. Exact reproduction and scope

The proof uses only local-field identities, exact residue ranks and finite-dimensional tensor algebra, not a numerical search. It excludes five midpoint valuations, in addition to the earlier exclusions of zero through four. Hypothetical algebraic one-zero defects must therefore exhibit at least six exact half-valuations at every place above seven. It does not decide larger midpoint counts, nonalgebraic defects, the zero-free branch or unrestricted positive rank 37.

The verifier below reproduces the integer size constraint, residue constants, aggregate pairing relations and symbolic rational determinant and solve. For the last symbolic calculation it clears denominators rowwise and checks the resulting polynomial identities in F_7[k_0]; no sampling of k_0 is used.

```python
from fractions import Fraction as F
from itertools import permutations
import sympy as s

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

m=5;cases=[]
for h in range(37-m):
    l=36-m-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,30,0,7),(0,31,0,7)]
assert mod7(F(31,5))==2 and mod7(F(3,10))==1
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert all(sum(t)%7!=0 for t in __import__('itertools').product((-1,1), repeat=3))
# Pole groups of sizes 2 and 3: aggregate sum 5, difference 2.
assert mod7(F(5+2,2))==0 and mod7(F(5-2,2))==5
assert mod7(-F(1,2))==3
assert mod7(-5-F(3,4))==3  # S_3/u
M=s.Matrix([[5,2,0,1],[2,5,1,0],[0,1,3,4],[1,0,4,1]])
Q=M[:3,:3]
assert M.det()%7==0 and Q.det()%7==2
assert all(int(x)%7==0 for x in Q*s.Matrix([4,1,1])-M[:3,3])
# Remaining opposite pairs. Clear row denominators before the determinant.
k=s.symbols('k')
P=s.Matrix([[5,2,0,1],[2,5,1,0],
            [0,k-1,4*(k-1)+2,4*(k-1)],
            [k+1,0,4*(k+1),4*(k+1)-2]])
def zero7(p):return s.Poly(s.expand(p),k,modulus=7).is_zero
assert zero7(P.det()-k*k)
num=s.Matrix([k*k-3*k+3,-k*k-3*k-3,-2*k*k+2,2*k*k-2])
rhs=k*s.Matrix([-2*k,2*k,-k*(k-1),k*(k+1)])
assert all(zero7(x) for x in P*num-rhs)
assert zero7(num[0]+num[1]-k) and zero7(num[2]+num[3])
print('Five-midpoint low/high size cases:',cases)
print('High row constant mismatch:',mod7(F(3,10)))
print('Two-plus-three aggregate basis determinant:',Q.det()%7)
print('Two-plus-three aggregate relation: (4,1,1)')
print('Opposite-pair cleared determinant: k^2; symbolic solve passed.')
print('Five midpoint defects excluded.')

```

Exact output:

```text
Five-midpoint low/high size cases: [(1, 30, 0, 7), (0, 31, 0, 7)]
High row constant mismatch: 1
Two-plus-three aggregate basis determinant: 2
Two-plus-three aggregate relation: (4,1,1)
Opposite-pair cleared determinant: k^2; symbolic solve passed.
Five midpoint defects excluded.
```

# Part XX. Exact cycle rate, finite rounding and sparse-half refinements

---

## Source: [safe-cycle-perturbation-exact-gap.md](safe-cycle-perturbation-exact-gap.md)

Source blob: `350180cd2b06334b23f753cfbb77186812a7029f`.

# Exact cyclic LP gaps at the safe-insertion cubic rate

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact primitive constructions achieving a known LP optimum. No optimality or external priority claim.

## Theorem

Let λ≈2.7692923542 be the unique real root of z³−3z²+z−1=0. For every even n≥4 there is an explicit positive integer weighting of a cycle on n vertices with total weight U_n=Θ(nλ^n), such that for every cyclic modulus m≥6U_n+1 its graph-incidence multiset X has length 2n and
\[
I(X)=1,\qquad L(X)=n/2
\]
exactly. Here I is the integer zero-sum partition optimum and L is the real primitive-zero-sum configuration LP optimum.

Consequently, at every sufficiently large modulus m there is a primitive target with exact additive floor gap at least
\[
\frac{\log m}{2\log\lambda}-O(\log\log m).
\]
This improves the earlier exact base-three cycle coefficient 1/(2 log 3) to 1/(2 log λ)≈0.4908737635. The polynomial n factor in the threshold costs only the indicated lower-order logarithm. These are growing-modulus statements; the fixed-modulus bound remains unchanged.

## 1. Signed-primitive cycles by safe insertion

For a positively weighted graph let each edge contribute the signed entry P_e=2w_e and each vertex the signed entry Q_v=−∑_{e∋v}w_e. With binary edge and vertex indicators y_e,x_v, an indexed subset has signed sum
\[
\sum_{e=uv}(2y_e-x_u-x_v)w_e.
\]
A signed-primitive graph weighting is one for which the sum can vanish only when all indicators are zero or all one.

The four-cycle with consecutive weights (1,3,9,27) is signed-primitive: all digit coefficients lie between −2 and 2; the largest nonzero base-three digit dominates the lower digits, so every coefficient must vanish. Connectedness then forces all binary indicators equal.

The safe insertion lemma applies to the shared vertex of two consecutive edges in a cycle just as on a path. To recall the complete argument, suppose old total weight is S, and the two consecutive edge weights are a,b. Split their common vertex into two vertices joined by a new edge of weight
\[
w=2S-\min(a,b)+1.
\]
For a candidate zero signed subset, write its sum as T+dw, where d=2y−x_L−x_R is the new edge digit and T the old-edge contribution. If d=0, the three binary indicators are equal, so merging the split vertices gives an old signed zero subset and primitivity forces all indicators equal. If d=1, one split vertex is omitted; the most negative old-edge contribution would be −2S, but the omitted incidence removes weight at least min(a,b) from that negative total. Hence T≥−2S+min(a,b)>−w, impossible. If d=2, then |T|≤2S<2w, impossible. The negative d cases are complements of the positive cases. Thus the new cycle is signed-primitive.

Always insert between the largest and second-largest weights. They are adjacent initially and remain adjacent after insertion: the new weight is larger than both and is adjacent to the former largest. Write a_n for the largest weight in the n-edge cycle, S_n for its total, and a_3=9, a_4=27 for the initial two largest. Then
\[
a_{n+1}=2S_n-a_{n-1}+1.
\]
For n≥5 this gives a_{n+1}=3a_n−a_{n−1}+a_{n−2}, as follows by substituting S_n=S_{n−1}+a_n and the preceding insertion formula. Its characteristic polynomial is z³−3z²+z−1. By writing z=y+1 it becomes y³−2y−2, whose local maximum and minimum are both negative and which therefore has exactly one real root. The other two roots are conjugate and have magnitude λ^{−1/2}<1 since the product of all roots is one. The standard recurrence solution has a_n=Cλ^n+O(λ^{−n/2}), with C>0 since the increasing positive sequence cannot decay to zero or eventually become negative. Thus S_n=Θ(λ^n).

These cycles are signed-primitive for all n but need not exclude balanced triples. The next step removes that obstacle.

## 2. An alternating perturbation removes all short balanced atoms

Take any even n≥4 and the signed-primitive cycle derived above, with old edge weights w_e and total S_n. In consecutive cycle order assign perturbations t_e=2,3,2,3,... (alternation is consistent because n is even), and set
\[
K=6n+1,\qquad W_e=Kw_e+t_e.
\]
The new total weight is
\[
U_n=KS_n+5n/2=\Theta(n\lambda^n).
\]
Use the graph-incidence entries from W, namely one positive weight 2W_e per edge and one negative weight −(W_e+W_{e'}) per vertex with its two incident edges.

For a binary indexed subset, the signed sum decomposes as K times its old signed sum plus its perturbation sum ∑_e d_e t_e. Each d_e∈[−2,2], so the magnitude of the perturbation sum is at most 2∑t_e=5n<K. A zero signed sum therefore forces both the integer old signed sum and the perturbation sum to be zero. Old signed primitivity then forces the subset empty or full. So the perturbed weighting is still signed-primitive.

Now consider any multiset of one, two or three signed entries from the perturbed support, allowing repetitions. The perturbation contributions of the positive edge entries are 4 or 6; those of every negative vertex entry are −5, since adjacent perturbations are 2 and 3. Each has magnitude at most six. Their total perturbation magnitude is at most 18<K. If the new signed sum is zero, the old signed sum and the perturbation sum must again vanish separately.

But no nonempty selection of at most three elements from {4,6,−5}, allowing repetitions, has sum zero. With all signs the same the sum cannot vanish; with one positive and one negative they differ in magnitude; with two positives and one negative the sum is strictly positive; with two negatives and one positive it is strictly negative. Hence there is no balanced signed multiset of length at most three on the perturbed support.

## 3. Reduction modulo m and exact configuration optimum

Let m≥6U_n+1. The positive total and the absolute negative total of the entire indexed target are 2U_n<m. Every subset therefore has magnitude below m, so modular balance implies signed balance. From the preceding section the projected target is primitive, and I(X)=1. This uses indexed entries, so any residue coincidences would still be counted correctly.

Every individual signed entry has absolute value at most 2U_n. Consequently a multiset of at most three entries has magnitude at most 6U_n<m. Modular balance again implies signed balance, which was just ruled out. All usable atoms therefore have length at least four and L(X)≤2n/4=n/2.

For each vertex form the four-entry multiset containing its negative entry twice and its two incident positive edge entries once. It is balanced by construction. Because no nonempty supported multiset of length at most three balances modulo m, this four-entry multiset is itself primitive. Half of all n vertex atoms reproduces the target exactly: every edge is incident to two vertices and each vertex is counted twice in its own atom. Thus L(X)≥n/2, attaining the upper bound. This proves exact I=1 and L=n/2.

## 4. Every sufficiently large modulus

The sufficient modulus threshold M_n=6U_n+1 is Θ(nλ^n) for even n, and eventually increasing. For each sufficiently large m choose the largest even n with M_n≤m. Comparing with the next even n+2 gives
\[
\log m=n\log\lambda+O(\log n),
\]
hence n=log m/log λ−O(log log m), with this equality understood up to an additive bound of that order. The exact gap n/2−1 therefore gives the displayed asymptotic lower bound.

This is an improvement in exact LP-gap constructions, not evidence that λ is the optimal growth factor. No claim is made about unrestricted minimization of the required modulus at a given gap.

## Independent exact replay

The following standalone standard-library verifier generates the cycles, tests the safe-insertion recurrence and signed primitive condition by exact subset-sum bitsets, applies the alternating perturbation, and checks all supported multisets of length at most three modulo the stated threshold. Each four-atom cover is verified in exact rational arithmetic.

```python
from itertools import combinations_with_replacement as cwr,combinations
from fractions import Fraction as F
from collections import Counter
def magnitudes(w):
    return [2*a for a in w],[w[i-1]+w[i] for i in range(len(w))]
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
def primitive_signed(w):
    P,Q=magnitudes(w)
    assert sum(P)==sum(Q)
    return bits(P)&bits(Q)==(1|(1<<sum(P)))
def primitive_atom(a,m):
    return sum(a)%m==0 and all(sum(t)%m for k in range(1,len(a)) for t in combinations(a,k))
w=[1,3,9,27];a=[9,27]
for n in range(4,13):
    assert len(w)==n and primitive_signed(w)
    if n%2==0:
        K=6*n+1
        W=[K*v+2+(i%2) for i,v in enumerate(w)]
        assert primitive_signed(W)
        P,Q=magnitudes(W);U=sum(W);m=6*U+1
        X=tuple(v%m for v in P+[-v for v in Q])
        S=sorted(set(X))
        assert all(sum(t)%m for k in range(1,4) for t in cwr(S,k))
        c=Counter()
        for i,q in enumerate(Q):
            A=tuple(v%m for v in (-q,-q,P[i-1],P[i]))
            assert primitive_atom(A,m)
            for v in A:c[v]+=F(1,2)
        assert c==Counter(X) and len(X)==2*n
        assert F(len(Q),2)==F(len(X),4)==F(n,2)
        print(n,m,n//2)
    J=sorted(range(n),key=lambda i:w[i],reverse=True)[:2]
    assert abs(J[0]-J[1])==1
    new=2*sum(w)-min(w[i] for i in J)+1
    if n>=5:assert new==3*a[-1]-a[-2]+a[-3]
    w.insert(max(J),new);a.append(new)
print("safe cycles, perturbations, short-atom exclusions and exact covers passed")
```

---

## Source: [paired-safe-cycle-insertion-exact-rate.md](paired-safe-cycle-insertion-exact-rate.md)

Source blob: `a380bd9249624a883a6ef165a0f4c664effa5e66`.

# Paired modular safe insertion attains exact cyclic floor gaps at the cubic rate

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact recursive cycle construction and asymptotic lower bound. No optimality or external priority claim.

## Theorem

Let λ≈2.7692923542 be the real root of z³−3z²+z−1=0. There exists an explicit sequence of weighted cycles of every even length n≥4, with total edge weight S_n=Θ(λ^n), such that for every cyclic modulus m≥6S_n+1 their graph-incidence target X has length 2n and
\[
I(X)=1,\qquad L(X)=n/2.
\]
Here I is the integer zero-sum partition optimum and L is the real primitive-zero-sum configuration LP optimum.

In particular, for every sufficiently large m there is a primitive target with exact additive floor gap at least
\[
\frac{\log m}{2\log\lambda}-O(1).
\]
This removes the O(log log m) loss of the preceding globally perturbed-cycle construction. It matches the leading rate of the safe-insertion path lower bound with an exact LP optimum, not only a lower bound on L. No claim of optimal rate or fixed-modulus unbounded gap is made.

## 1. Signed-primitive graph-incidence cycles

For a positively weighted cycle, assign signed edge entry P_e=2w_e and signed vertex entry Q_v=−∑_{e∋v}w_e. An indexed subset with binary edge indicators y_e and vertex indicators x_v has signed sum
\[
\sum_{e=uv}(2y_e-x_u-x_v)w_e.
\]
Say a cycle is signed-primitive if only the empty and full indexed subsets have signed sum zero.

The base-three four-cycle with ordered weights (1,3,9,27) is signed-primitive: all digit coefficients in the displayed sum belong to [−2,2], so a highest nonzero ternary digit dominates every lower digit. If all digits vanish, 2y_e=x_u+x_v forces each edge and both endpoint indicators equal, and connectedness forces all indicators equal.

Start instead with the ordered four-cycle
\[
(27,78,227,678)=25(1,3,9,27)+(2,3,2,3).
\]
It remains signed-primitive: any zero signed subset has sum 25 times the original integer signed sum plus a perturbation of magnitude at most 2(2+3+2+3)=20<25. Thus the original signed sum is zero, forcing all indicators equal. The edge weights now alternate between residues 2 and 3 modulo 25. The two largest weights, 678 and 227, are adjacent.

## 2. Safe insertion with a modular constraint

The safe insertion rule applies at any shared vertex of two adjacent edges of weights a,b when the total old weight is S. Insert a new edge of weight
\[
w\ge 2S-\min(a,b)+1
\]
by splitting the common vertex into two and joining them by the new edge. Signed primitivity is preserved for every such w.

Indeed, for a zero signed subset let d=2y−x_L−x_R be the new edge digit and T the old-edge contribution. If d=0 the three split/new-edge indicators agree; merge the split vertices and apply old signed primitivity. If d=1, exactly one split vertex is omitted. The old contribution is at least −2S+min(a,b), since that omitted incidence removes weight at least min(a,b) from the maximally negative old-edge contribution. Therefore T+w>0. If d=2, then |T|≤2S<2w. The negative digit cases are complements of positive cases. Thus only the empty and full subsets are balanced.

Choose any desired residue class modulo 25 for the inserted weight. The least integer at or above the safe lower bound in that class exists and exceeds the lower bound by an integer ε∈[0,24]. This preserves primitivity.

## 3. Paired insertions preserve global alternation

Suppose an even cycle has alternating edge classes 2 and 3 modulo 25 and its two largest weights are adjacent. Denote the larger edge's class by A and the other by B. Their local order around the cycle is A,B or its reverse.

First insert an edge between the largest and second-largest using the safe bound rounded to class A. It is larger than both old weights, since the bound is at least 2·largest+second-largest+1. Second, insert another safe edge between the new largest and the previous largest, this time rounded to class B. It is again larger than every current edge.

The local order after both operations is
\[
A,\ B_{\rm new},\ A_{\rm new},\ B
\]
or its reverse. Therefore global alternation is restored, and the two new largest weights are adjacent. The process repeats indefinitely, giving an alternating signed-primitive cycle of every even length n≥4.

## 4. Bounded rounding preserves the cubic growth factor

Let a_n denote the largest weight after the cycle has n edges, including intermediate odd cycles, and S_n the total weight. Put a_3=227 and a_4=678 for the initial two largest weights. At each insertion,
\[
a_{n+1}=2S_n-a_{n-1}+1+\varepsilon_n,
\qquad 0\le\varepsilon_n\le24.
\]
Since S_n=S_{n−1}+a_n, for n≥5 subtract the prior insertion identity to obtain
\[
a_{n+1}=3a_n-a_{n-1}+a_{n-2}+\varepsilon_n-\varepsilon_{n-1}.
\]
Adding this equation to its preceding-index version and rearranging yields, for n≥6,
\[
a_{n+1}=2a_n+2a_{n-1}+a_{n-3}+f_n,
\qquad f_n=\varepsilon_n-\varepsilon_{n-2}\in[-24,24].
\]

Let b_n=a_n+6 and c_n=a_n−6. Then
\[
b_{n+1}\le2b_n+2b_{n-1}+b_{n-3},
\qquad
c_{n+1}\ge2c_n+2c_{n-1}+c_{n-3}.
\]
All initial c_j for j=3,...,6 are positive. The positive real λ≈2.7692923542 satisfies λ⁴=2λ³+2λ²+1 because (z+1)(z³−3z²+z−1)=z⁴−2z³−2z²−1. Thus λ^{n+1}=2λ^n+2λ^{n-1}+λ^{n-3}.

Choose positive constants C_−, C_+ such that for j=3,...,6,
\[
c_j\ge C_-\lambda^j,\qquad b_j\le C_+\lambda^j.
\]
The inequalities and induction give c_n≥C_−λ^n and b_n≤C_+λ^n for all n≥3. Hence a_n=Θ(λ^n), and summing the increasing weights gives S_n=Θ(λ^n). This comparison proves the growth bound without treating the bounded rounding errors as an empirically fitted recurrence.

## 5. Exact LP optimum via modular short-atom exclusion

For an even cycle in this sequence, each signed edge entry 2w_e has residue 4 or 6 modulo 25. Every signed vertex entry −(w_e+w_{e'}) has residue −5 modulo 25 because adjacent weights have classes 2 and 3. No nonempty collection of one, two or three entries drawn from {4,6,−5}, with repetition, has integer sum zero: mixed-sign pairs differ in magnitude; two positives and one negative sum positively; two negatives and one positive sum negatively; and same-sign collections cannot vanish. Such sums have magnitude at most 18<25, so none is divisible by 25 either.

Consequently no nonempty multiset of length at most three supported on the actual signed entries has signed sum zero. Now take m≥6S_n+1. The positive and absolute negative totals of the target are both 2S_n<m. Every indexed subset has signed magnitude below m, so the projected target is primitive and I=1. Also any multiset of at most three signed entries has magnitude at most 6S_n<m; modular balance would imply signed balance, which was ruled out modulo 25. Thus all usable atoms have length at least four, and L(X)≤2n/4=n/2.

For each of the n vertices, take two copies of its signed negative entry and one copy of each of its two incident positive edge entries. This is a balanced four-entry multiset, primitive because no supported nonempty multiset of length at most three is balanced. Half of every such atom reproduces the target, yielding L(X)≥n/2. Therefore L=n/2 exactly. Indexed entries and projected multiplicities preserve this cover even if some residue values coincide.

For any sufficiently large m choose the largest even n with 6S_n+1≤m. Since S_n=Θ(λ^n), comparison with n+2 implies n=log m/log λ+O(1), and the exact gap n/2−1 gives the stated lower bound.

## Supplementary exact replay

The following standard-library check implements the paired insertion process, verifies safe lower bounds and rounding classes, checks alternating congruences and signed primitivity by exact subset-sum bitsets, and verifies exact LP covers and no supported short balanced multiset in the small even cycles. The all-parameter proof above does not depend on these finite checks.

```python
from itertools import combinations_with_replacement as cwr,combinations
from collections import Counter
from fractions import Fraction as F
def magnitudes(w):
    return [2*a for a in w],[w[i-1]+w[i] for i in range(len(w))]
def bits(a):
    z=1
    for v in a:z|=z<<v
    return z
def signed_primitive(w):
    P,Q=magnitudes(w)
    assert sum(P)==sum(Q)
    return bits(P)&bits(Q)==(1|(1<<sum(P)))
def insert(w,a,b,cls):
    i,j=w.index(a),w.index(b);n=len(w)
    assert (i-j)%n in (1,n-1)
    bound=2*sum(w)-min(a,b)+1
    new=bound+(cls-bound)%25
    assert new%25==cls and 0<=new-bound<=24 and new>max(w)
    if abs(i-j)==1:w.insert(max(i,j),new)
    else:w.append(new)
    return new,new-bound
def check(w):
    n=len(w)
    assert n%2==0
    assert all({w[i-1]%25,w[i]%25}=={2,3} for i in range(n))
    assert signed_primitive(w)
    P,Q=magnitudes(w);m=6*sum(w)+1
    X=tuple(a%m for a in P+[-q for q in Q])
    S=sorted(set(X))
    assert all(sum(t)%m for k in range(1,4) for t in cwr(S,k))
    c=Counter()
    for i,q in enumerate(Q):
        a=tuple(v%m for v in (-q,-q,P[i-1],P[i]))
        assert sum(a)%m==0
        assert all(sum(t)%m for k in range(1,4) for t in combinations(a,k))
        for v in a:c[v]+=F(1,2)
    assert c==Counter(X) and F(n,2)==F(len(X),4)
    print(n,m,n//2)
w=[27,78,227,678]
a=[227,678];eps=[]
for n in range(4,13,2):
    assert len(w)==n
    check(w)
    A,B=sorted(w,reverse=True)[:2]
    a1,e1=insert(w,A,B,A%25)
    a2,e2=insert(w,A,a1,B%25)
    for z,e in ((a1,e1),(a2,e2)):
        if eps:assert z==3*a[-1]-a[-2]+a[-3]+e-eps[-1]
        a.append(z);eps.append(e)
print("paired alternating safe insertions and exact covers passed")
```

---

## Source: [mod17-fourteen-entry-floor-equality.md](mod17-fourteen-entry-floor-equality.md)

Source blob: `4d510eb3362a2c7dffa16d84bf2e8dfbb99b28e2`.

# Modulo 17 configuration-LP floor equality through fourteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension; no global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most fourteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers prove lengths up to thirteen. This paper certifies length fourteen only; no assertion is made about length fifteen or greater.

## Reduction and rational certificate

An atom is a primitive nonempty balanced multiset. The configuration LP maximizes a sum of nonnegative atom coefficients subject to exact reproduction of each target residue count.

Remove zero singletons and all possible distinct inverse pairs; both optima decrease by exactly the number removed. Zero singletons are forced. For a pair P={r,−r}, in an optimum maximizing its count or coefficient, failure to reach min(x_r,x_{−r}) leaves distinct other atoms containing the two opposite residues separately. Exchange them for the pair and an atom partition of their nonempty balanced remainder, preserving feasibility, not decreasing objective, and increasing pair count. In the real LP exchange a common sufficiently small positive coefficient of the two atoms. Restriction of a saturated optimum and extension by removed pairs give exact additivity. There is no nonzero self-inverse residue modulo 17.

Only the remaining balanced opposite-free multiset of length fourteen is new. Every usable atom has length≥3, so L≤14/3<5. If I=4, floor equality is immediate. Otherwise a rational dual price vector of cost below I+1 suffices.

The supplied catalog rows are nonnegative rational price vectors on supports. The verifier checks each coordinate price≥1/8 and every balanced multiset of lengths 3 through 7 on the support has price≥1. All longer atoms automatically have price≥1, so each row is feasible for the full configuration LP, not just a short restriction. No atom of length one or two can use the reduced support.

Multiplication by a nonzero residue is a group automorphism and preserves both optima. We canonicalize target multisets under the sixteen unit actions and normalize dual supports separately.

## Exact census

There are 361,216 reduced balanced opposite-free multisets of length fourteen, in 22,576 unit orbits. The integer optimum counts are:

| Integer optimum | Unit orbits |
|---:|---:|
| 1 | 3 |
| 2 | 539 |
| 3 | 7,515 |
| 4 | 14,519 |

The first three classes, totaling 8,057 canonical targets, require exact dual certificates. Candidate discovery generated one rational feasible dual per target; maximum costs within I=1,2,3 were respectively 59/32, 37/14, and 23/6, strictly below I+1. The final compact catalog retains 951 rational rows on 405 support orbits. All required targets have a covered price of cost below their threshold.

Discovery used an independent direct support/orientation/count enumeration and numerical LP to propose the rational prices; neither numerical precision nor completeness is trusted in the proof. The replay below checks every catalog row exactly, enumerates the entire discrete target domain via a sorted-prefix inverse-excluding recursion, recomputes integer optima using indexed subset masks, and directly finds a covering rational price for every needed target. This independently verifies all cases and uses only the Python standard library.

## Standalone exact replay

The compressed certificate table's uncompressed SHA-256 is d427d10695e365459a7c0b9e2eac4ace2f42286c88b70067123114ad668a7dc2. All short-atom inequalities are checked using cleared-denominator integer comparisons.

```python
from itertools import combinations_with_replacement as cwr
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
from pathlib import Path
m=17
def canonical(x):return min(tuple(sorted(a*r%m for r in x)) for a in range(1,m))
def reduced(n):
    # independently enumerate sorted residue prefixes, prohibiting inverse pairs as added.
    def walk(p,total,used,last):
        if len(p)==n-1:
            r=(-total)%m
            if r>=last and not (used>>(m-r)&1):
                yield p+(r,)
            return
        for r in range(last,m):
            if used>>(m-r)&1:continue
            yield from walk(p+(r,),total+r,used|1<<r,r)
    yield from walk((),0,0,1)
def integer(x):
    n=len(x);M=(1<<n)-1
    sm=bytearray(M+1)
    byfirst=[[] for _ in x]
    for q in range(1,M+1):
        b=q&-q;i=b.bit_length()-1
        sm[q]=(sm[q-b]+x[i])%m
        if sm[q]==0:byfirst[i].append(q)
    for rows in byfirst:rows.sort(key=int.bit_count)
    @lru_cache(None)
    def f(q):
        if not q:return 0
        assert sm[q]==0
        lim=q.bit_count()//3
        if lim==1:return 1
        b=q&-q;i=b.bit_length()-1
        best=1
        for t in byfirst[i]:
            if t.bit_count()>q.bit_count()-3:break
            if t&q==t:
                best=max(best,1+f(q^t))
                if best==lim:return best
        return best
    return f(M)
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
import base64,zlib,hashlib
B64="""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"""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="d427d10695e365459a7c0b9e2eac4ace2f42286c88b70067123114ad668a7dc2"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for a in columns(S):assert sum(u*v for u,v in zip(Y,a))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==405 and sum(map(len,catalog.values()))==951
used=set()
for n in (14,):
    tc=0;nc=0;hist={};need=0;maxcost={}
    for x in reduced(n):
        tc+=1
        if x!=canonical(x):continue
        nc+=1;I=integer(x);hist[I]=hist.get(I,0)+1
        if I==n//3:continue
        need+=1
        S=tuple(sorted(set(x)))
        a=min(range(1,17),key=lambda a:tuple(sorted(a*r%17 for r in S)))
        SB=sorted((a*r%17,x.count(r)) for r in S)
        S=tuple(r for r,c in SB);b=tuple(c for r,c in SB)
        used.add(S)
        cost=min(F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog[S])
        assert cost<I+1
        maxcost[I]=max(maxcost.get(I,F(0)),cost)
    print(n,tc,nc,sorted(hist.items()),need,sorted(maxcost.items()),flush=True)
assert used==set(catalog)
print("all 951 dual rows validated; every required target covered")
```

The output census must match the table above and the verifier must complete its final validation line. The global modulus-17 floor equality question remains open.

---

## Source: [g2-sparse-half-minimum-054.md](g2-sparse-half-minimum-054.md)

Source blob: `7c35655aeb6ded13d2c7be3adbc1052e1ea558b1`.

# Continuous G₂ sparse-half certificate at capacity floor 0.054

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0545 paper](g2-sparse-half-minimum-0545.md). For every real vector $w$ with $w_v ≥ 27/500 = 0.054$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0545**, whose 64,151,599-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(352/346)^{11} ≈ 1.2082$, roughly 20.8%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 540 and use the upper gates

```
U = (1606,1606,1246,1669,1246,1246,1246,1246,1246,1246,1669,1246).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 540 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,759. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[540,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 545, apply the prior floor-0.0545 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least seven edges have cost at least 7 × 540² = 2,041,200, above threshold; six edges give only 1,749,600, so six-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 75,622,091 |
| Directly certified leaves | 27,523,844 |
| Leaves inherited from previous 0.0545 theorem | 10,287,202 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,759 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-054.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-054.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.0545 theorem. Re-run its standalone verifier when independently checking the full proof chain.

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
const int threshold=2000000,total=10000,half=5000,base=540,previous=545;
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
 W lower,upper={1606,1606,1246,1669,1246,1246,1246,1246,1246,1246,1669,1246}; lower.fill(base);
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
 assert(nodes==75622091&&direct==27523844&&inherited==10287202&&empty==0&&largest==1999999&&max_gate==1999759);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

# Part XXI. Finite Sidon, cyclic rounding and local residue restrictions

---

## Source: [sidon-fixed-prefix-span197.md](sidon-fixed-prefix-span197.md)

Source blob: `91310c7c2b3078ba36a3badc6dad42ba59e4c5a0`.

# Independently verified finite Sidon optimum through appended span 197

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 197. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **263**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263` has 153 distinct positive pairwise differences and appended span 193. The prior [span-196 result](sidon-fixed-prefix-span196.md) proves endpoint 263 is optimal on all smaller spans.

## Exhaustive exact reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 197 at the exact new span; their maximum is 47 since the other twelve sum to at least 150. Enumerate all sorted distinct gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 3210 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=197. Premark all thirteen adjacent gaps as occupied differences. When appending another normalized position, reject if any new nonadjacent difference is already occupied; all new differences from a common endpoint are inherently distinct. This test enumerates exactly all valid internal rulers. Reversal preserves the difference set, and the first independent verifier visits one orientation (last gap larger than first gap), then tests both orientations. It can also reject adjacent pairs whose sum equals an already reserved gap, necessarily a collision. The second verifier performs no reversal pruning; its endpoint-distance and occupied-difference bitsets are shifted exactly using four 64-bit limbs and retain all distances up to 197.

The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 263 with exact appended span 197, test precisely T=13,...,65, i.e. 53 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain. The two independent implementations test every potential shift.

## Independent full census

Both implementations matched all 3210 catalogue row counts and improving-join counts: **2,671,266 oriented rulers, 141,577,098 shift checks, 0 improving joins** below the prior endpoint 263. The optimal value follows by selecting the smallest exact verified endpoint, including the earlier witness. No conclusions follow for bigger spans or the infinite density problem.

SHA256 fingerprints of comma-delimited counts (no final newline): `86b123397adf7e7d39cded4d31990508b40e2c036b0613e02cca1df101b945c1`, and count:improvements pairs `31fced73ef3c0ab5e2da59b5e488e49db7235b4c250e7ebb94036b457e4449fc`.

## Reproduction

Independent catalogue count and attaining witness check:
```python
D=[[0]*198 for _ in range(14)]; D[0][0]=1
for g in range(7,48):
    for k in range(13,0,-1):
        for s in range(g,198): D[k][s]+=D[k-1][s-g]
assert D[13][197]==3210
W=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=197 and W[-1]==263
```

Independent array reversal verifier (save as verify.cpp, compile C++17 with -O3, run without arguments):
```cpp
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
int L=197,H=263,lo=0,hi=3210;
int g[13], y[14];bool used[512];unsigned adjacency[13];
long long total=0,better=0,sets=0,row_rulers=0,row_better=0;int best=263;
void witness(int t,bool rev){
 int end=t+L;if(end>=best)return;best=end;
 printf("BEST %d T=%d reverse=%d P=",end,t,rev);
 for(int j=0;j<14;j++)printf("%d,",rev?L-y[13-j]:y[j]);puts("");fflush(stdout);
}
void visit(unsigned mask,int k,unsigned lim,int last){
 if(!mask){
  row_rulers+=2;
  for(int t=13;t+L<H;++t){
   bool a=false,b=false;
   for(int j=0;j<14&&!(a&&b);++j){
    int p=t+y[j],q=t+L-y[j];
    a|=used[p]||used[p-1]||used[p-4]||used[p-6];
    b|=used[q]||used[q-1]||used[q-4]||used[q-6];
   }
   row_better+=(!a)+(!b);if(!a)witness(t,false);if(!b)witness(t,true);
  }return;
 }
 if(!(mask&lim))return;
 for(unsigned m=mask&(last<0?8191u:adjacency[last]);m;m&=m-1){
  unsigned b=m&-m;int i=__builtin_ctz(b),p=y[k]+g[i],j=k-1;
  if(k==12&&!(b&lim))continue;
  for(;j>=0;--j)if(used[p-y[j]])break;if(j>=0)continue;
  for(j=0;j<k;j++)used[p-y[j]]=true;
  y[k+1]=p;visit(mask^b,k+1,k?lim:~((b<<1)-1),i);
  for(j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=sets++;if(z<lo||z>=hi)return;
 row_rulers=0;row_better=0;for(int d:g)used[d]=true;
 for(int i=0;i<13;i++){adjacency[i]=0;for(int j=0;j<13;j++)if(i!=j&&!used[g[i]+g[j]])adjacency[i]|=1u<<j;}
 visit(8191,0,~0u,-1);for(int d:g)used[d]=false;total+=row_rulers;better+=row_better;
 printf("ROW %d %lld %lld cumulative=%lld best=%d\n",z,row_rulers,row_better,total,best);fflush(stdout);return;}
 int n=13-k;for(int i=a;n*i+n*(n-1)/2<=rem;i++){g[k]=i;gen(k+1,i+1,rem-i);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);best=H;gen(0,7,L);printf("FINAL spans=%d sets=%lld range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",L,sets,lo,hi-1,total,total*(H-L-13),better,best);}
```

Independent bitset full orientation verifier (same compilation, no arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=197,H=263,lo=0,hi=3210;int best=263;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected final totals: `rulers=2671266 checks=141577098 better=0 best=263`.

Expected canonical row ordered-ruler counts (index 0..3209):
```text
5238,4486,3872,3750,3524,3156,2924,3188,3228,2890,3312,3022,3216,3192,3368,4416,4308,3552,3618,3186
3468,3048,3294,3094,3566,2862,3192,2908,3296,3136,2758,2638,2858,2974,2770,2534,2400,2538,2632,2338
2808,2764,2362,3084,2662,2778,2124,2550,2234,2956,2500,2092,2080,1980,2154,1918,2250,2168,2290,1880
2210,1930,2170,2176,2450,1952,2020,1652,2030,1762,1900,1982,2128,2628,1932,2226,2162,1788,1858,1842
2984,2918,2680,2480,2620,2544,2018,2360,2244,2096,2506,2380,2360,2624,2504,2212,2316,2266,2094,1960
1744,2202,1830,1912,2334,2000,2234,2020,2228,2136,1848,1908,1860,1910,1824,1796,1716,1544,1804,1540
1794,1498,1584,1746,1752,1788,1388,1540,1384,1612,1802,1634,1380,1916,1434,1800,1478,1630,1604,1260
1596,2246,1992,2112,2256,2136,1970,1800,1876,2104,1696,1766,1942,2188,2020,2368,1894,1756,1636,1588
1726,1698,1660,1474,1508,1228,1486,1454,1520,1360,1688,1340,1316,1748,1652,1454,1706,1400,1794,1498
1614,1934,1674,1448,1562,1892,1860,1632,1486,1548,1552,1128,1394,1684,1418,1292,1288,1262,1372,1172
1530,1166,1282,1274,1454,1228,1372,1270,1230,1508,1142,1748,1432,1358,1430,1142,1114,1172,1248,1256
1412,1170,1124,1204,1436,1388,1122,1226,1582,1118,1228,1426,1358,1238,1036,1226,1238,1012,1194,1368
890,1198,1206,950,1058,910,936,958,720,2780,3086,2548,3004,2454,2446,1998,2394,1718,2388,2024
2186,2498,2090,2076,1984,2060,1788,1614,1904,1826,2006,1762,2034,2320,1598,1930,1864,1800,1616,2004
1630,1864,1618,1662,1520,1330,1612,1676,1316,1584,1694,1430,1994,1482,1888,1358,1408,1516,1250,1580
1382,1380,1444,1254,1442,2674,1986,2452,1860,2388,1830,1986,1942,2014,1602,2090,2300,1890,1892,1380
2034,1532,1692,1568,2020,1466,1444,1504,1752,1438,1244,1566,2050,1548,1830,1480,1916,1756,1358,1454
1300,1464,1686,1632,1508,1452,1680,1380,1518,1200,1522,1332,1262,1444,1260,1364,1220,1314,1120,1232
1154,1540,1126,1396,1398,1452,1026,1196,1162,1288,1522,1132,1074,1000,1126,1060,1040,1156,1198,1376
1230,1276,1432,1046,1060,1244,1208,1144,970,1206,1024,1484,1022,938,960,860,1210,832,994,1542
1546,1666,1714,1424,1612,1544,1140,1324,1006,1614,1648,1704,1492,1504,1408,1202,1250,1244,1370,1286
1158,1152,1144,942,1402,1170,1254,1206,1252,1164,1248,1296,1160,968,1304,1058,1286,1294,1332,1110
1008,1140,1014,932,978,922,796,846,1022,812,968,782,1032,1014,1076,1054,934,1254,1166,950
826,982,870,882,1020,1206,1006,1020,1012,1362,1254,1344,1132,1064,860,910,1174,786,1046,794
852,736,792,1218,1076,1082,900,938,1038,1108,828,886,804,818,840,1012,928,970,1036,1264
1082,1196,1318,1056,752,716,754,796,1050,882,1120,1192,1060,1082,1044,982,1072,994,878,870
818,856,634,576,758,854,844,828,884,782,800,766,826,618,684,620,428,536,500,416
1288,1508,1634,1574,1270,1396,1146,1078,1098,1120,1474,1534,1460,1338,1412,1064,1036,1074,960,1098
1146,1134,1262,1236,1034,1036,1138,1140,1126,1124,1142,1432,1092,1068,1000,1238,1224,1042,1170,924
980,1084,1260,1050,830,1036,1104,1070,964,1054,996,1068,1198,1448,1330,1200,1116,956,964,1178
936,1018,1340,1446,1008,1224,900,1258,820,998,1316,1038,1172,1174,986,1318,886,962,1488,942
1294,1086,994,1062,872,840,1112,1020,936,888,926,774,872,742,916,920,774,908,852,1014
872,1132,1010,836,792,986,858,794,906,780,774,826,922,806,780,922,992,876,666,796
990,766,880,842,598,762,754,932,914,748,1140,724,726,1030,900,776,868,834,1004,792
922,674,754,708,668,758,876,956,936,650,848,644,618,880,842,832,678,816,804,838
1032,724,848,730,944,732,744,642,772,724,772,702,608,634,856,550,690,634,834,582
742,564,624,818,670,832,674,698,736,770,594,662,818,554,700,676,750,702,762,684
632,698,710,774,690,702,688,824,712,804,652,560,684,560,494,572,472,776,568,474
596,790,756,680,830,758,678,568,528,598,440,716,714,634,830,648,644,600,854,632
564,778,506,546,496,504,580,580,684,588,510,776,512,624,592,734,808,926,808,808
896,720,550,520,998,1222,690,894,808,696,484,952,768,790,758,738,612,946,1042,862
946,766,688,640,666,724,900,768,782,666,490,488,670,696,790,536,432,714,816,736
654,604,584,510,536,598,526,540,544,646,742,758,692,578,780,902,728,688,784,550
696,514,574,458,636,480,554,620,526,762,722,704,732,792,638,644,560,560,528,828
880,832,778,734,958,664,382,486,622,596,604,806,528,666,570,304,380,518,404,416
410,432,358,422,362,410,512,550,864,620,486,452,532,504,774,654,590,640,756,254
406,432,708,500,304,350,524,468,268,462,284,1288,1964,1440,1384,1284,1132,864,884,1066
1498,1344,1602,1320,1102,1190,866,924,658,1070,1024,1150,1504,1496,1154,1156,1144,1164,1142,1534
1144,1212,686,990,900,1044,1212,892,738,872,912,970,566,834,880,1034,804,936,804,1532
1268,1210,916,1034,968,840,850,966,1618,1482,1228,1500,1282,1200,1142,1172,1090,824,1046,1052
950,976,934,988,824,852,1066,944,760,788,1016,818,1200,994,950,1150,1008,958,912,798
812,846,904,946,764,598,890,842,830,878,796,592,922,1004,886,1118,1064,1072,852,1004
1034,866,958,894,856,696,1056,874,820,712,698,840,770,684,776,758,608,578,548,554
1066,868,1002,1060,886,960,782,754,682,718,754,724,676,720,698,498,644,840,700,616
614,1042,738,616,652,910,640,584,598,606,726,634,724,636,592,752,522,856,612,604
830,894,770,978,760,636,894,688,748,622,872,554,596,640,602,760,656,552,798,612
642,510,506,550,704,416,522,772,670,714,460,596,600,880,860,618,786,570,720,710
518,608,512,718,684,746,436,606,722,448,536,622,1000,594,996,744,940,630,582,456
1076,1184,882,862,872,680,690,842,752,728,676,440,902,868,800,688,724,602,548,626
884,662,844,580,458,550,476,706,496,376,696,780,722,760,410,726,576,640,642,918
838,668,666,716,586,554,742,810,460,730,680,546,566,514,594,636,726,750,740,664
860,654,694,764,756,934,778,690,646,516,504,566,498,666,518,606,406,450,488,418
580,428,476,410,590,608,506,688,504,632,598,608,656,702,590,414,532,540,486,438
474,414,350,506,372,340,274,268,248,210,630,644,338,506,314,270,574,548,504,312
388,496,370,304,274,172,470,434,400,346,296,224,430,478,264,430,396,330,238,210
486,446,460,482,370,404,282,502,460,296,466,312,380,262,382,288,470,290,230,316
384,550,336,650,396,606,454,384,304,488,434,472,160,214,140,218,164,204,244,316
240,222,338,284,468,386,452,254,294,446,358,256,108,236,164,214,240,208,290,424
388,386,678,238,354,366,86,1406,1582,1490,1236,1162,906,926,768,1212,1178,1332,1868,1450
1292,1148,896,1040,1192,940,1290,1400,1092,1080,670,1016,1044,930,1168,1176,938,662,782,1102
920,742,466,836,946,1022,548,620,980,694,716,1702,1406,1394,1080,1146,1272,1192,1244,1094
1200,1298,876,1094,888,1398,770,1050,902,712,918,898,1010,698,938,802,1030,790,856,932
822,1284,1030,1058,854,1044,1120,960,988,988,992,842,1212,680,820,1038,970,802,804,862
814,760,744,880,1148,558,658,756,636,830,642,644,788,726,562,1180,884,1026,822,722
778,788,598,800,924,964,686,846,926,792,630,528,634,468,574,750,616,582,752,598
718,480,818,822,808,722,836,690,754,792,638,672,664,644,578,706,590,784,728,816
598,754,726,576,788,792,496,692,414,796,942,972,712,720,720,520,518,514,656,734
674,536,444,598,514,550,698,750,578,674,522,478,672,686,872,842,610,562,522,914
760,956,802,744,842,558,452,796,962,684,628,614,796,746,626,564,558,596,816,718
694,494,704,1018,758,654,698,714,594,542,638,764,524,810,576,604,540,698,970,450
664,508,600,514,614,552,624,770,708,630,540,770,838,412,704,840,966,570,946,542
590,914,636,644,676,696,544,572,528,398,592,666,346,796,468,336,344,730,526,648
690,330,844,406,726,540,432,614,378,466,482,520,414,276,274,188,516,336,322,308
310,268,514,440,258,354,340,352,260,246,524,418,454,296,334,514,368,342,314,464
280,256,360,434,426,356,254,486,518,394,404,414,364,498,374,400,412,504,470,380
426,386,360,554,520,458,198,284,352,244,302,166,228,340,398,238,424,452,370,246
134,252,266,260,294,366,458,564,316,402,434,472,392,424,242,290,218,202,522,598
508,434,314,320,344,284,160,292,190,138,648,564,382,304,314,488,392,248,292,228
540,552,296,352,148,460,606,406,328,510,350,296,306,620,516,390,544,538,240,270
290,306,224,226,260,292,410,478,472,190,344,208,332,298,524,594,58,110,76,196
340,1848,1980,1558,1262,1262,900,782,1262,1124,1314,1446,902,866,934,734,888,764,942,920
1078,848,834,800,928,1090,782,806,694,512,730,802,962,486,482,706,872,538,814,656
614,1982,1462,1204,1256,1458,1160,1456,1186,1216,1066,1296,1366,1016,1348,1108,1030,1034,1070,934
1064,690,854,752,870,956,954,960,724,732,850,1190,792,920,592,580,704,606,874,538
658,476,832,726,602,488,692,516,632,582,678,852,372,636,608,1094,1032,810,778,902
844,862,692,826,664,800,856,710,768,648,788,706,686,658,680,678,408,716,654,484
598,622,684,750,598,436,470,778,626,570,514,564,662,362,450,614,586,482,658,626
424,638,760,638,1056,1088,678,594,846,742,822,692,696,868,400,636,714,524,710,570
294,590,632,466,490,1176,904,872,710,928,826,518,900,866,724,864,812,732,628,904
808,722,690,642,582,772,718,670,526,862,608,430,458,580,414,528,388,530,694,592
704,652,536,402,878,738,948,1104,852,484,710,902,554,764,676,886,662,734,624,496
398,540,546,558,624,626,354,660,632,594,450,740,580,306,486,526,630,784,386,398
434,310,286,586,438,472,426,360,568,444,430,386,406,316,180,344,252,316,262,256
248,488,272,262,248,322,410,248,262,222,554,398,424,638,556,476,516,340,480,326
440,200,392,218,206,348,336,376,276,400,254,420,262,324,344,274,386,210,588,438
206,652,368,498,356,310,290,730,574,516,338,354,484,412,264,238,160,360,396,398
292,276,150,252,214,380,390,214,514,426,488,578,300,396,318,500,566,426,386,268
380,252,366,406,262,334,492,492,332,530,142,130,214,834,622,456,294,264,202,472
476,306,376,366,312,168,172,534,428,328,394,282,312,160,268,210,718,638,624,510
412,398,318,532,422,466,364,288,590,468,362,258,218,338,2400,1738,1890,1532,1416,1136
1214,1290,1400,1436,1336,1194,1302,1130,882,1008,1240,1150,964,968,886,756,828,924,846,1074
776,708,682,770,566,676,836,848,654,758,680,1068,1038,1024,1054,1002,812,762,862,872
898,720,894,656,966,766,702,848,858,876,700,880,646,798,692,680,580,610,842,724
548,688,614,588,706,590,722,784,746,438,432,530,668,494,670,644,538,592,1168,1020
1070,914,980,824,812,846,844,1006,836,796,752,800,796,920,834,840,980,726,936,630
664,600,620,504,572,658,574,596,574,698,766,442,590,478,522,602,472,614,606,772
528,470,812,592,574,498,742,594,612,580,608,622,388,362,434,980,1008,1014,824,914
692,874,910,974,654,900,460,802,900,820,728,838,958,710,602,682,542,820,554,642
664,614,698,732,484,460,518,518,570,666,940,378,560,832,510,566,620,712,314,604
478,498,648,788,670,518,686,712,860,540,576,450,572,500,840,622,510,406,484,562
396,442,302,400,592,620,462,556,418,308,348,260,322,562,452,278,460,342,214,280
260,282,216,338,470,448,324,364,358,256,324,354,328,520,500,334,314,344,386,296
582,484,528,700,510,480,386,358,496,704,364,410,700,414,398,336,336,362,328,268
406,346,244,398,334,258,228,268,330,364,558,246,290,300,420,460,390,280,604,438
170,140,730,658,594,504,360,560,334,430,260,560,378,288,448,500,398,430,324,232
428,384,412,478,202,488,376,460,466,508,248,342,832,636,648,604,516,508,522,412
348,406,196,256,198,148,96,332,614,370,618,528,532,222,2136,1946,1414,1640,1052,1318
1200,1464,1122,1992,1812,1556,1314,1178,1272,1104,1180,1406,1328,1080,1204,1128,1340,1050,1048,886
1012,970,894,1096,932,778,874,1184,1058,1112,730,1008,838,720,984,984,978,898,726,798
750,596,826,842,742,866,672,690,816,842,802,846,748,714,726,828,828,526,708,722
616,670,846,690,740,558,640,532,570,516,552,462,474,492,504,668,494,390,328,402
316,392,448,532,396,678,420,676,470,580,604,450,564,500,466,426,596,416,396,394
308,416,354,434,336,282,404,318,348,300,390,288,424,1144,718,994,700,710,714,962
1170,850,662,882,732,622,558,892,660,964,1200,840,816,872,682,656,832,970,734,780
744,816,732,616,738,610,740,726,564,676,400,510,436,350,372,388,404,550,680,520
380,492,322,596,462,458,492,522,378,490,334,490,428,478,484,614,482,444,626,408
366,328,362,508,306,464,338,162,118,192,250,190,450,490,364,658,334,372,338,258
560,502,496,500,322,416,298,670,504,622,384,474,592,398,366,322,302,380,154,212
140,494,474,224,762,438,564,354,364,344,692,358,340,190,764,926,572,432,410,478
502,228,164,366,406,326,716,732,510,570,524,350,470,404,518,276,378,590,356,324
488,528,574,486,434,544,604,638,438,452,194,244,2364,1842,1650,1460,1414,1318,1120,1154
1164,1586,1164,974,960,1006,982,798,1224,1046,876,970,1090,896,918,872,906,776,864,804
714,688,1300,1042,968,816,1052,714,1020,994,1152,688,1182,602,786,724,904,752,756,984
580,796,766,672,860,742,550,534,672,572,520,654,564,598,534,560,1166,934,1008,898
870,1004,970,914,1050,770,938,720,730,716,822,752,710,864,748,752,488,606,584,558
626,712,592,910,834,824,756,610,670,650,702,592,500,670,424,582,456,664,500,548
746,308,546,658,482,448,404,410,492,366,468,302,346,362,412,296,410,568,304,330
332,486,216,476,592,444,474,404,650,634,402,472,514,486,400,616,396,642,508,494
498,330,442,304,436,414,554,312,450,418,458,578,354,404,232,214,662,392,538,384
410,462,686,532,348,358,338,562,512,234,494,388,644,336,504,632,104,214,684,730
600,468,538,356,320,374,522,456,556,490,432,552,364,646,474,342,546,716,624,542
252,222,538,530,664,628,672,518,514,512,270,712,636,600,556,630,2002,2134,1684,1628
1342,1354,1120,1232,1534,1220,1098,1100,964,868,914,1230,1326,816,1002,788,974,900,768,684
782,824,668,1450,978,1052,792,904,946,1242,1178,1014,898,1064,924,848,764,718,752,812
1042,752,782,602,708,514,624,742,584,494,858,622,688,596,592,622,636,774,618,634
550,530,586,452,516,486,482,498,450,416,350,440,334,528,640,564,430,384,328,252
634,562,594,526,598,674,628,732,650,412,636,534,484,558,384,326,410,368,476,482
494,388,400,188,298,198,662,492,576,482,512,620,748,552,572,534,466,512,438,506
456,508,554,420,236,256,222,478,512,482,504,496,618,596,642,490,528,500,470,566
208,170,636,510,504,370,670,738,578,506,500,490,318,758,616,498,590,504,652,628
712,834,730,570,410,766,556,704,844,770
```

All rows had zero improving joins.

---

## Source: [mod17-fifteen-entry-floor-equality.md](mod17-fifteen-entry-floor-equality.md)

Source blob: `90980b8caba0da45790a3059ba0db92aae98df65`.

# Modulo 17 configuration-LP floor equality through fifteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension with support-first replay, no global or external priority claim.

## Theorem

For every balanced multiset modulo 17 of total length at most fifteen, the maximum integer zero-sum partition count I equals floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify all lengths through fourteen. This paper completes length fifteen. The global modulus-17 floor equality question remains open.

## Exact reductions

An atom is a primitive nonempty balanced multiset. Every balanced multiset can be partitioned into atoms, and every atom has length at most 17 by distinct partial sums. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target.

Remove all zeros (forced singleton groups) and all distinct inverse pairs. Both optima decrease by precisely the number removed. In an optimum maximizing the coefficient of an inverse pair P={r,−r}, failure to reach min(x_r,x_{−r}) implies that distinct other atoms contain the two residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder. This preserves feasibility, cannot reduce objective and increases pair count. For the LP use a sufficiently small common positive amount of the two atoms. Restricting a saturated optimum and extending any residual solution proves exact additivity. No nonzero self-inverse residue occurs modulo 17.

Thus only balanced opposite-free nonzero multisets of length fifteen need examination. Every usable atom has length at least three, so L≤5. An integer partition into five triples proves immediate equality; otherwise an exact feasible rational dual with cost below I+1 certifies floor equality.

## Support-first orbit reduction

Every nonidentity unit modulo 17 has a positive power equal to −1. This follows from the cyclic unit group of order sixteen; the verifier also checks it directly by modular powers. A nonempty opposite-free support S cannot have a nonidentity unit stabilizer, since invariance under such a unit would imply invariance under negation, contradicting opposite-freeness.

There are eight inverse pairs. Each can be absent or contribute one of its two residues, so the number of nonempty opposite-free supports is 3^8−1=6,560. All unit orbits have size sixteen by the trivial stabilizer just proved. Thus there are precisely 410 canonical support representatives.

Choosing a canonical support first and then enumerating all positive multiplicities on that support produces exactly one representative of every reduced multiset unit orbit. This avoids canonicalizing every individual target. For any normalized support with fixed positive multiplicities, multiplication by a unit preserving that support is necessarily the identity, so no distinct multiplicities on that support are identified.

This orbit reduction is exact for all lengths, not peculiar to length fifteen.

## Dual certificate and independent lower witnesses

The price catalog is normalized by support under all units. Every rational price vector y is checked to satisfy:
- every coordinate y_r≥1/8;
- every balanced multiset of lengths three through seven on its support has weight at least one.

All longer atoms automatically weigh at least one, and no usable atom has length below three. Thus y is feasible for the complete configuration LP, and y·X is a valid upper bound.

For each canonical support and positive multiplicity target X, let c be the minimum of the length bound 5 and the costs of all valid catalog rows on that support. Set K=floor(c). The verifier directly searches for an indexed partition into exactly K nonempty balanced groups. It selects the first remaining index, enumerates candidate groups containing that index of length at least three and leaving enough entries for the other groups, tests the modular sum, and recursively partitions the complement. Equal indexed value patterns may be deduplicated, since their complements have identical multiplicities.

Once the verifier finds this K-group partition, I≥K; the exact dual or the length bound gives floor(L)≤K. Since I≤floor(L), this proves I=floor(L)=K. In particular the verifier need not trust numerical integer optimization or enumerate impossible larger partitions: the certified upper and independently found integer lower witnesses coincide at the floor.

## Complete census

There are 35,975 reduced multiset unit orbits, hence 575,600 actual reduced balanced opposite-free multisets. Their exact integer optimum histogram is:

| I | Canonical targets |
|---:|---:|
| 1 | 2 |
| 2 | 434 |
| 3 | 7,285 |
| 4 | 24,112 |
| 5 | 4,142 |

There are 31,833 targets needing a dual price below their next integer threshold. Discovery proposed one exact rational price per target, with maximum costs by I=1,2,3,4 respectively 19/10, 65/24, 15/4, 24/5, all strictly below I+1. The final compact catalog retains 1,358 rational vectors across 408 normalized supports. Support normalization and exact coverage compression produce a much smaller certificate without changing proof scope.

Discovery enumerated all inverse-pair support choices and canonicalized targets, computed integer optima using a separate memoized multiset recursion, and used numerical linear optimization only for candidate dual prices. The verifier below independently enumerates support orbits first, validates all rational price rows and short-atom conditions, and finds indexed integer partitions. No numerical optimization or discovery integer classification is trusted in the proof.

## Exact standalone replay

The compressed certificate table's uncompressed SHA-256 is 96ede15a14f369a4cff76ef3ff486079288f0d4fa61201423f986e0118123fd8. The verifier uses only the Python standard library; dual assertions use exact denominators and integer comparisons.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
m=17
def canonical_support(S):return min(tuple(sorted(a*r%m for r in S)) for a in range(1,m))
def supports():
    # each inverse pair is absent or oriented in one of two ways
    seen=set()
    for choices in product((0,1,-1),repeat=8):
        S=tuple(sorted((i+1 if t==1 else m-i-1) for i,t in enumerate(choices) if t))
        if S:seen.add(canonical_support(S))
    assert len(seen)==410
    assert all(any(pow(a,k,m)==m-1 for k in range(1,m)) for a in range(2,m))
    return sorted(seen)
def comps(n,k):
    if k==1:
        if n>0:yield (n,)
        return
    for i in range(1,n-k+2):
        for t in comps(n-i,k-1):yield (i,)+t
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
def partition(x,K):
    # directly find an indexed balanced partition of the requested size;
    # the dual independently bounds any larger partition.
    n=len(x);M=(1<<n)-1
    @lru_cache(None)
    def can(q,k):
        if k==1:return q!=0 and sum(x[i] for i in range(n) if q>>i&1)%m==0
        if q.bit_count()<3*k:return False
        first=(q&-q).bit_length()-1
        R=[i for i in range(first+1,n) if q>>i&1]
        for length in range(3,q.bit_count()-3*(k-1)+1):
            used=set()
            for p in combinations(R,length-1):
                a=tuple(x[i] for i in p)
                if a in used:continue
                used.add(a) # equal indexed values yield identical residual multiset feasibility
                if (x[first]+sum(a))%m:continue
                mask=(1<<first)+sum(1<<i for i in p)
                if can(q^mask,k-1):return True
        return False
    return can(M,K)
def verify(n,catalog):
    hist={};need=0;maxcost={};used=set();orbits=0
    for S in supports():
        for b in comps(n,len(S)):
            if sum(r*c for r,c in zip(S,b))%m:continue
            orbits+=1
            x=tuple(r for r,c in zip(S,b) for _ in range(c))
            cost=min([F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog.get(S,[])]+[F(n,3)])
            K=cost.numerator//cost.denominator
            assert 1<=K<=n//3
            assert partition(x,K),(x,K,cost)
            hist[K]=hist.get(K,0)+1
            if K<n//3:
                need+=1;used.add(S)
                maxcost[K]=max(maxcost.get(K,F(0)),cost)
    assert used==set(catalog)
    print(n,16*orbits,orbits,sorted(hist.items()),need,sorted(maxcost.items()),flush=True)
import base64,zlib,hashlib
B64="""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
21xV7x10zb1NezW7W/wf8cicgw=="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="96ede15a14f369a4cff76ef3ff486079288f0d4fa61201423f986e0118123fd8"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical_support(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for col in columns(S):assert sum(u*v for u,v in zip(Y,col))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==408 and sum(map(len,catalog.values()))==1358
verify(15,catalog)
print("all 1358 price rows validated and every integer optimum certified")
```

The printed histogram must equal the table above, every found partition must meet its own rational floor upper bound, and every catalog support must be encountered. A final validation line completes the proof of length fifteen.

---

## Source: [r8-positive37-one-zero-six-midpoint-residue-restrictions.md](r8-positive37-one-zero-six-midpoint-residue-restrictions.md)

Source blob: `51cba63a3e86011ff02bf755d8dab57b8d46e953`.

# Further residue restrictions when exactly six midpoint defects remain in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local algebra and finite-field elimination; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint necessary condition](r8-positive37-one-zero-six-midpoint-valuations.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the signed defects of a hypothetical one-zero positive R8 representation, suppose exactly six defects have valuation e/2, e=v(7). Then there must be zero low and thirty high nodes, at least one repeated singular middle residue coordinate, and both signs of singular reduced weight denominators must occur. The positive and negative singular group sizes, together with the number of nonsingular middle nodes, must be one of (2,2,2), (2,4,0), (3,3,0), up to swapping the two signs. In particular (2,3,1) is excluded. The result is a necessary restriction; it neither excludes all six-midpoint cases nor resolves unrestricted positive rank 37.

## 1. Setup and inherited exact identities

Use the notation of the six-midpoint paper: e=v(7); low, middle and high count l,m,h according as v(rho_i) is below, equal to or above e/2; t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1); u_i is the residue of middle t_i, nonzero, while high residues are zero. Work in a finite local extension containing required radicals, with residue field k of characteristic seven. The previous scaled residue-rank bounds are

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,    r_L+r_H<=7.

For m=6, hence l+h=30, exact enumeration allows only (l,h)=(1,29),(0,30), with r_H=7. The low vector in the first case pairs to zero with the full rank-seven high span but nontrivially with middle vectors, impossible. Thus l=0,h=30. As before the ordinary Gram is integral, and seven high indices with a unit principal Gram minor give integral coordinates x_i for all vectors in a nonsingular integral metric B. Their norm is one.

The exact feature and moment identities established in the preceding papers hold in these coordinates:

    sum b_i=7,   sum b_i x_i=0,   sum b_i x_i⊗x_i=B^(-1),
    sum t_i b_i=0,   sum t_i b_i x_i=0,   sum t_i b_i x_i⊗x_i=0.

For z(x)=(x,x⊗x), the block-diagonal feature pairing M_0 is K(c)/7=(9c²+2c−1)/2 on unit vectors, so

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

Its residue on unit vectors is P(c)/2 where P(c)=2c²+2c−1. The high features are orthogonal of norm 5 and thus span a nondegenerate 30-dimensional subspace in the feature dimension 35. The pairing is nondegenerate on the full feature space: in residue its quadratic block is the nondegenerate induced tensor form minus (1/2) times the product of trace functionals, a square-zero rank-one perturbation since the trace tensor has norm 7=0. Thus the high orthogonal complement is nondegenerate of dimension five. Each middle feature lies in this complement. Distinct residue pairs obey P(c_ij)=−2u_i u_j; any pair with at least one high node has c=(-1±eta)/2 for eta²=3, not in F_7.

A middle node is singular if u_i²=2, making b_i have negative valuation. For a selected singular residue root u, choose t_0²=−5 with residue u. In each singular sign group (residue epsilon*u), the exact identity

    t_i b_i=epsilon*t_0 b_i + 1/(t_i+epsilon*t_0)

has integral correction with residue 1/(2epsilon*u). The scalar, linear and quadratic aggregates of b_i over either sign group are integral by separating the sum and difference in the exact moment identities. In particular a sign group cannot contain only one singular node. A size-two group has coinciding residue coordinate vectors by integral scalar and vector sums: b_1/b_2 reduces to −1 and b_1(x_1−x_2) is integral. A size-three group must also have coinciding residue coordinate vectors. If all three are distinct, their linear-plus-quadratic features are independent (as shown in the preceding papers), so their integral feature aggregate forces the b_i integral, a contradiction. If exactly two coordinate residues coincide at A and the singleton has residue B, divide the integral scalar, vector and quadratic sums by the singleton pole b_3: (b_1+b_2)/b_3 reduces to −1, (b_1/b_3)(x_1−x_2) is integral with residue A−B, and the quadratic sum reduces to (A−B)⊗(A−B)=0. This also forces A=B.

## 2. A general one-sign obstruction for h>28 and l=0

The following extends the sign-pattern argument of the preceding five-midpoint paper to an arbitrary number of nonsingular middle nodes, provided at least one singular node exists, all singular nodes have the same residue u, and h>28,l=0. Reducing the scalar and linear moment identities and eliminating the singular aggregate through the pole identity gives, for f_i=1 or residue coordinate x_i,

    (1/5) sum_high f_i = (1/4) sum_singular f_i + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)],

where w_i is the nonsingular t_i residue. As before the scalar case gives the sum of coefficients on the right equal to h/5 in F_7. Taking the linear identity's inner product with each high vector, all eta terms from high and singular nodes have coefficients in F_7, and the constant-term mismatch is 3/10. Thus if s_j=±1 denotes each pairing sign with a nonsingular middle node, then

    sum_j c_j in F_7,   sum_j c_j s_j belongs to F_7+kappa/eta,
    kappa=3/5 !=0 in F_7.

Since eta is not in F_7, the class of kappa/eta in k/F_7 is nonzero. Choose an F_7-linear functional L on this quotient which is nonzero on that class (extend a nonzero vector to a basis). Put a_j=L([c_j]) in F_7. Then sum_j a_j=0 and for every high vector the sum of a_j s_j equals the same nonzero scalar A=L([kappa/eta]). Hence every high x satisfies

    <x,sum_j a_j X_j> = eta*A/2 !=0,

where X_j are the nonsingular residue coordinate vectors. This affine hyperplane produces seven independent linear equations on the linear-plus-quadratic features of x: for each independent linear coordinate functional q, multiply the hyperplane equation by q(x). Their linear parts are independent because the constant is nonzero. This forces high feature rank<=28, contradiction. The argument also covers no nonsingular nodes (then the nonzero coset condition is already impossible). Thus any surviving case with singular nodes, l=0 and h>28 must have both singular residue signs.

## 3. Exclusion of six distinct middle coordinate residues

Suppose the six middle coordinate residue vectors are all distinct and their features lie in the five-dimensional complement. A minimal dependence of their features has support size q=4,5 or 6 (three distinct unit-coordinate features are independent, as in the preceding papers). For such a dependence, quadratic contraction also gives zero sum of coefficients, so the augmented columns (1,x_i) have totally isotropic row space for the nonsingular diagonal coefficient form. Its rank is at most floor(q/2). If q<=5, the corresponding middle coordinate vectors lie on an affine line. At least four distinct unit points there make the degree-two norm polynomial on the line identically one, implying all their mutual inner products are one. Hence P(1)=3=−2u_i u_j makes those points all singular with the same residue sign. By Section 2 opposite singular nodes must occur, at least two. With m=6 the opposite group would have size two and its coordinate residues coincide by Section 1, contradicting distinctness (a support of five leaves no room even for two opposite poles).

For q=6 the six distinct coordinate vectors lie in an affine plane, or line. The line case was just excluded; take a plane. Some high vector gives nonconstant pairing on this affine plane restricted to the six points: if every high vector paired equally with them, their differences would be orthogonal to the full rank-seven high span and therefore zero. For the chosen high vector, the two distinct permissible inner products define two parallel lines in the affine plane, splitting the six points into sizes (1,5), (2,4), or (3,3). Every line containing at least three distinct unit points is a line of constant unit norm, so all of its associated residues are singular of the same sign. Section 2 requires both signs. For (1,5) the opposite group could have at most one node, impossible. For (2,4) the opposite sign would require the two-node group, which must coincide geometrically. For (3,3) the opposite three-node groups likewise must each coincide. Both contradict distinctness. Thus at least two middle coordinate vectors coincide in any surviving six-midpoint case.

As in the preceding papers, comparing their pairings with any different middle coordinate vector forces their associated u residues equal, and mutual inner product one then forces u²=2. If all middle coordinate vectors coincide, every pair of u_i has product 2 and they all equal a singular root. Consequently at least one same-residue singular pair exists. Section 2 excludes a single singular sign and Section 1 prohibits singleton sign groups. Up to sign exchange the possible sign-group counts and nonsingular count are (2,2,2), (2,3,1), (2,4,0), and (3,3,0).

## 4. Exclusion of the two-plus-three singular groups with one nonsingular node

Suppose there are two singular poles of residue u, three of residue −u, and a nonsingular singleton whose residue is k_0 u, with k_0!=0,±1. Name their respective residue coordinate vectors A,B,C; each sign group's coordinate residues coincide by Section 1, and A!=B because their M_0 feature pairing is 2 rather than the norm 5. The singleton b residue is W_0=1/[2(k_0²−1)]. The high mass residue is h/5=30/5=6. Solving mass and defect equations for the two scalar aggregate residues gives

    B_2=(3−(1+k_0)W_0)/2,
    B_3=(−1−(1−k_0)W_0)/2,
    S_3=u Q_0,   Q_0=−B_3−3/4,

where S_3 is the size-three group's defect-weighted b aggregate residue. The difference of the first two equations reflects the correction terms (2−3)/(2u) in the defect equation.

As before let w be the two-node group's tangent feature, the residue of b_1(z(x_1)−z(x_2)). Its linear part d satisfies <A,d>=0 and its quadratic part is A⊗d+d⊗A. It lies in the high complement, and b_1(t_1−t_2) reduces to 1/u. Define Z_3 as the residue of the integral size-three feature aggregate sum b_i z(x_i). Its high pairings vanish because the high t_i vanish in residue and its defect-weighted scalar aggregate is integral.

The exact M_0 pairing gives norms 5 for z_A,z_B,z_C; their off-diagonal pairings are 2,−2k_0,2k_0 for AB, AC, BC respectively. Tangent pairings with z_A,z_B,z_C are 0,1,−k_0 and its norm is N=−B_2−1/2. The aggregate Z_3 pairs with z_A,z_B,w,z_C in values −2Q_0,1+2Q_0,−Q_0,−2k_0 Q_0, and has norm B_3−2Q_0². For example the norm identity is the residue of sum b_i minus the square of the defect-weighted sum; all other pairings follow directly from the same feature formula. Thus the pairing matrix in order z_A,z_B,w,Z_3,z_C is

    [[5,2,0,-2Q_0,-2k_0],
     [2,5,1,1+2Q_0,2k_0],
     [0,1,N,-Q_0,-k_0],
     [-2Q_0,1+2Q_0,-Q_0,B_3−2Q_0²,-2k_0 Q_0],
     [-2k_0,2k_0,-k_0,-2k_0 Q_0,5]].

Its determinant is zero in F_7(k_0), whereas the leading four-by-four determinant is k_0²/(k_0²−1)!=0. It follows that the five features in the nondegenerate dimension-five complement are dependent, with the first four independent. Solving against them gives the exact relation

    z_C=a z_A+b z_B+b w−b Z_3,
    a=(2k_0²−2k_0+3)/(3k_0),   b=(k_0²−1)/(3k_0)!=0.

These rational identities are verified symbolically below after checking nonzero denominators in every allowed specialization.

Let V=A−B, T=C−B. From the constant/trace functional in this relation, B_3=(a+b−1)/b. Subtracting the base and first-order terms of the size-three aggregate at B, its curvature residue E satisfies

    b E=a V⊗V+b(V⊗d+d⊗V)−T⊗T.

This curvature has the additional property E B=0, where contraction is with the residue metric. To see this, choose a reference x_3 from the size-three group and relabel the other two so both b_1,b_2 have smallest valuation, which must coincide for the scalar pole sum to be integral. Set y_i=x_i−x_3 and p_*=b_1 y_1+b_2 y_2, integral by the vector aggregate. With lambda=b_1/b_2 a unit, the exact curvature matrix is

    sum b_i y_i⊗y_i=(b_1+b_1²/b_2)y_1⊗y_1
                   −lambda(y_1⊗p_*+p_*⊗y_1)+(1/b_2)p_*⊗p_*.

The last two terms reduce to zero, so only the integral rank-one term can contribute. Its contraction with x_3 reduces to zero: write mu>0 for the minimum coordinate valuation of nonzero y_1 (if zero, the assertion is immediate). Its coefficient c_* has v(c_*)+2mu>=0 by integrality. The unit norms give <x_3,y_1>=−<y_1,y_1>/2, of valuation at least 2mu. Thus v(c_* y_1<x_3,y_1>)>=mu>0. This proves E B=0. All the aggregate manipulations use exact equations in a finite local extension and no approximation beyond reduction.

Now use c=<A,B>, p=<A,C>, q=<B,C>. Opposite singular residues give P(c)=4, so c in {2,4}; in particular c!=1. Let s_0=c−1, r=q−1. The tangent M_0 pairing on w=(d,A⊗d+d⊗A) and a unit feature z(Y) reduces to (1+2<A,Y>)<d,Y>, since <A,d>=0. Therefore

    d0=<d,B>=1/(1+2c),   dC=<d,C>=−k_0/(1+2p),   dn=<d,d>=N/3.

The denominator 1+2p is nonzero because the pairing is −k_0!=0. Contracting bE with B gives the vector equation

    lambda_0 V + mu_0 d − r T=0,
    lambda_0=a s_0+b d0,   mu_0=b s_0.

Here r!=0: if it were zero then mu_0!=0 would force d proportional to V, so tangency to A and <A,V>=1−c!=0 would force d=0, contradicting <d,B>=d0!=0. Dotting the vector equation with B,A,d,T, respectively, gives the four scalar equations

    lambda_0 s_0 + mu_0 d0 − r² = 0,
    −lambda_0 s_0 − r(p−c) = 0,
    −lambda_0 d0 + mu_0 dn − r(dC−d0) = 0,
    lambda_0(p−c−r)+mu_0(dC−d0)+2r² = 0.

The singleton pairings also require

    2p²+2p−1+4k_0=0,    2q²+2q−1−4k_0=0.

We verify exact inconsistency of these equations over every extension field of F_7, for each of c=2,4, by adjoining a saturation variable t with

    t*k_0*(k_0²−1)*(1+2p)*(q−1)=1.

All factors are nonzero as proved above. Clear denominators in the six displayed scalar equations (their remaining constant denominators are units) and compute the polynomial ideal's Gröbner basis over F_7 in variables (t,p,q,k_0), lexicographic order. In both cases this basis is [1], hence there is no common zero over any extension field. The standalone exact verifier below performs the symbolic calculation. This excludes the two-plus-three groups with a nonsingular singleton.

## 5. Exact reproduction and scope

The symbolic proof and exact polynomial calculation establish the stated necessary restrictions on six-midpoint local configurations, not the existence or nonexistence of the remaining three triples. The arithmetic reductions work over arbitrary residue extensions of F_7. In particular no sampling over only the prime field is used in the inconsistency certificate, and no numerical inference about rank 37 is made.

```python
import sympy as S
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7
cases=[]
for h in range(31):
    l=30-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,29,0,7),(0,30,0,7)]
assert mod7(F(3,5))!=0 and {i*i%7 for i in range(7)}=={0,1,2,4}
assert [c for c in range(7) if (2*c*c+2*c-1-4)%7==0]==[2,4]
k,p,q,t=S.symbols('k p q t')
W=1/(2*(k*k-1));B2=(3-(1+k)*W)/2;B3=(-1-(1-k)*W)/2
Q=-B3-S.Rational(3,4);N=-B2-S.Rational(1,2)
M=S.Matrix([[5,2,0,-2*Q,-2*k],[2,5,1,1+2*Q,2*k],
            [0,1,N,-Q,-k],[-2*Q,1+2*Q,-Q,B3-2*Q*Q,-2*k*Q],
            [-2*k,2*k,-k,-2*k*Q,5]])
def zero7(x):
    n,d=S.fraction(S.cancel(x))
    assert any(mod7(F(x)) for x in S.Poly(d,k).all_coeffs())
    return all(mod7(F(x))==0 for x in S.Poly(n,k).all_coeffs())
assert zero7(M.det(method='domain-ge'))
assert zero7(M[:4,:4].det(method='domain-ge')-k*k/(k*k-1))
a=(2*k*k-2*k+3)/(3*k);b=(k*k-1)/(3*k)
assert all(zero7(x) for x in M[:4,:4]*S.Matrix([a,b,b,-b])-M[:4,4])
print('Six-midpoint low/high size cases:',cases)
print('Aggregate determinant and coefficient solve: exact GF(7)(k) identities passed.')
for c in (2,4):
    ss=c-1;r=q-1;d0=S.Rational(1,1+2*c);dc=-k/(1+2*p);dn=N/3
    lam=a*ss+b*d0;mu=b*ss
    eqs=[2*p*p+2*p-1+4*k,2*q*q+2*q-1-4*k,
         lam*ss+mu*d0-r*r,-lam*ss-r*(p-c),
         -lam*d0+mu*dn-r*(dc-d0),lam*(p-c-r)+mu*(dc-d0)+2*r*r,
         t*k*(k*k-1)*(1+2*p)*r-1]
    polys=[S.fraction(S.cancel(x))[0] for x in eqs]
    G=S.groebner(polys,t,p,q,k,modulus=7)
    assert list(G)==[1]
    print('c=',c,'saturated Groebner basis:',list(G))
print('Remaining singular-sign/non-singular size triples: (2,2,2), (2,4,0), (3,3,0).')

```

Exact output:

```text
Six-midpoint low/high size cases: [(1, 29, 0, 7), (0, 30, 0, 7)]
Aggregate determinant and coefficient solve: exact GF(7)(k) identities passed.
c= 2 saturated Groebner basis: [1]
c= 4 saturated Groebner basis: [1]
Remaining singular-sign/non-singular size triples: (2,2,2), (2,4,0), (3,3,0).
```

---

## Source: [mod17-sixteen-entry-floor-equality.md](mod17-sixteen-entry-floor-equality.md)

Source blob: `3a98c9c63d9586cab7fe3a067e97d93e41a227b1`.

# Modulo 17 configuration-LP floor equality through sixteen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension with ordinary-sum duals and an independent count-vector replay. No global or external priority claim.

## Theorem

Every balanced multiset modulo 17 of total length at most sixteen has integer zero-sum partition optimum I equal to floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify lengths through fifteen. This paper completes length sixteen only; the unrestricted modulus-17 question remains open.

## Reduction and two types of exact dual

Atoms are primitive nonempty balanced multisets. The configuration LP maximizes a sum of nonnegative atom coefficients subject to exact coordinatewise reproduction of the target. Every balanced multiset partitions into atoms.

Remove zero singletons and all distinct opposite pairs. Both optima decrease by exactly the number extracted. Zero singletons are forced. For a pair P={r,−r}, choose an optimum maximizing its count or coefficient. If it is below min(x_r,x_{−r}), distinct atoms other than P contain those two residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder. This preserves multiplicity constraints, cannot decrease objective and increases pair count. For the real LP exchange a common sufficiently small positive coefficient of the two atoms. Restriction of the saturated optimum and extension by the removed pairs give exact additivity. There is no nonzero self-inverse residue modulo 17.

Thus only balanced opposite-free multisets of length sixteen need examination. Every usable atom has length at least three, so L≤16/3<6. Any partition into five balanced groups proves immediate floor equality. Otherwise an exact feasible dual with cost below I+1 suffices.

We use two types of exact price vectors:
1. Catalog rows have rational coordinates at least 1/8. Each balanced multiset of lengths three through seven on the support is checked to have price at least one; every longer atom satisfies this automatically. No atom of length one or two is usable. These are full configuration LP duals.
2. For any unit a modulo 17, the ordinary-sum price of a nonzero residue r is its positive representative (ar mod 17)/17. Every atom has transformed ordinary positive integer sum a multiple of 17 and hence at least 17, so this is dual feasible. The target cost is the ordinary transformed sum divided by 17, an integer on a balanced target. Minimize over all sixteen units. This analytical family covers many targets without numerical LP or stored rows.

In particular, the reduced target with fifteen copies of 1 and one copy of 2 has ordinary sum 17 and hence exact LP value one (it is nonempty balanced). A discovery system artificially constraining dual coordinates to be at least 1/8 cannot certify it at cost below two; the ordinary-sum dual resolves it without any numerical optimization. The exact theorem uses both types of valid prices, not an assumption that one constrained dual family always suffices.

## Support-first quotient and independent integer check

Every nonidentity unit modulo 17 has a power −1, which is also checked directly by modular powers in the replay. An opposite-free nonempty support cannot be invariant under a nonidentity unit, because invariance under negation would follow. Every support orbit therefore has size sixteen. Each of the eight inverse pairs can be absent or retain one of two orientations; there are (3^8−1)/16=410 canonical nonempty support orbits.

Enumerate a canonical support first and then all positive multiplicity compositions of sixteen on that support; retain those with modular sum zero. Since its stabilizer is trivial, each target orbit appears exactly once.

For each such target X, compute the minimum cost c of the length bound 16/3, the sixteen analytical ordinary-sum duals, and every stored valid price row on that support. Set K=floor(c). The verifier independently finds a partition into K nonempty balanced groups using recursion on bounded residue count vectors. It chooses the first positive coordinate, enumerates every possible balanced group that uses at least one copy there and leaves enough entries for the other groups, subtracts it and recurses. If K groups are found, I≥K while dual feasibility or the length bound gives floor(L)≤K, so I=floor(L)=K exactly.

This replay differs from discovery, which reused prior price catalogs, proposed additional prices using numerical LP only where necessary, and found partitions on indexed masks rather than residue count vectors.

## Exact census and compact certificates

There are 891,664 actual reduced balanced opposite-free targets, in 55,729 multiset unit orbits.

| Exact I | Unit-orbit representatives |
|---:|---:|
| 1 | 1 |
| 2 | 352 |
| 3 | 6,732 |
| 4 | 30,936 |
| 5 | 17,708 |

Among the 38,021 targets needing a price below the next integer threshold, 29,299 are covered by the analytical ordinary-sum dual family. The remaining 8,722 are covered by a catalog of 713 rational rows on 282 normalized support orbits. The replay checks every row and every needed target. Its maximum feasible price costs by I=1,2,3,4 respectively are 1, 31/12, 543/136, and 999/200, all strictly below I+1.

This exact result is not dependent on numerical solver precision or a complete atom catalog: all stored short-atom inequalities and integer partition witnesses are independently validated, and the longer-atom constraints are implied by the per-coordinate lower bound.

## Standalone exact replay

The compressed table's uncompressed SHA-256 is b9576131c3513978b10259b13a39633a096135524b07a7997d68eb1aa8233318. This verifier uses only the Python standard library.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
m=17
def canonical_support(S):return min(tuple(sorted(a*r%m for r in S)) for a in range(1,m))
def supports():
    seen=set()
    for choices in product((0,1,-1),repeat=8):
        S=tuple(sorted((i+1 if t==1 else m-i-1) for i,t in enumerate(choices) if t))
        if S:seen.add(canonical_support(S))
    assert len(seen)==410
    assert all(any(pow(a,k,m)==m-1 for k in range(1,m)) for a in range(2,m))
    return sorted(seen)
def comps(n,k):
    if k==1:
        if n>0:yield (n,)
        return
    for i in range(1,n-k+2):
        for t in comps(n-i,k-1):yield (i,)+t
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
def ordinary(S,b):
    return min(sum((a*r%m)*c for r,c in zip(S,b))//m for a in range(1,m))
def lower_partitioner(S):
    @lru_cache(None)
    def can(b,k):
        if k==1:return sum(b)>0 and sum(r*c for r,c in zip(S,b))%m==0
        N=sum(b);L=N-3*(k-1)
        if L<3:return False
        first=next(i for i,c in enumerate(b) if c)
        def groups(j,remaining,weighted,a):
            if j==len(S):
                if remaining==0 and weighted%m==0:yield a
                return
            lo=1 if j==first else 0
            for v in range(lo,min(b[j],remaining)+1):
                yield from groups(j+1,remaining-v,weighted+v*S[j],a+(v,))
        for length in range(3,L+1):
            for a in groups(0,length,0,()):
                if can(tuple(v-u for v,u in zip(b,a)),k-1):return True
        return False
    return can
def verify(n,catalog):
    hist={};need=0;analytic=0;priced=0;maxcost={};used=set();orbits=0
    for S in supports():
        can=lower_partitioner(S)
        for b in comps(n,len(S)):
            if sum(r*c for r,c in zip(S,b))%m:continue
            orbits+=1
            h=ordinary(S,b)
            cost=min([F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog.get(S,[])]+[F(n,3),F(h)])
            K=cost.numerator//cost.denominator
            assert 1<=K<=n//3
            assert can(b,K),(S,b,K,cost)
            hist[K]=hist.get(K,0)+1
            if K<n//3:
                need+=1
                if h==K:analytic+=1
                else:priced+=1;used.add(S)
                maxcost[K]=max(maxcost.get(K,F(0)),cost)
    assert used==set(catalog)
    print(n,16*orbits,orbits,sorted(hist.items()),need,analytic,priced,sorted(maxcost.items()),flush=True)
import base64,zlib,hashlib
B64="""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
D8Rf64nEFCsjIjW1jC77BwgefjJz6u//AbY9Yz0="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="b9576131c3513978b10259b13a39633a096135524b07a7997d68eb1aa8233318"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical_support(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for col in columns(S):assert sum(u*v for u,v in zip(Y,col))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==282 and sum(map(len,catalog.values()))==713
verify(16,catalog)
print("all 713 rational rows, ordinary-sum duals and integer partitions validated")
```

Expected output:
```text
16 891664 55729 [(1, 1), (2, 352), (3, 6732), (4, 30936), (5, 17708)] 38021 29299 8722 [(1, Fraction(1, 1)), (2, Fraction(31, 12)), (3, Fraction(543, 136)), (4, Fraction(999, 200))]
all 713 rational rows, ordinary-sum duals and integer partitions validated
```

The support quotient, rational dual checks and exact lower partitions together complete the finite length-sixteen theorem.

# Part XXII. Universal low-fractional-support theorem

---

## Source: [three-fractional-atoms-floor-equality.md](three-fractional-atoms-floor-equality.md)

Source blob: `61ede35345b0d757f163890ecfae27a2a2158901`.

# Three fractional atoms suffice for configuration-LP floor equality

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural theorem in arbitrary cyclic moduli. No external priority claim.

## Theorem

Let X be any balanced multiset in a cyclic group Z/mZ, and write I(X) for the maximum number of atoms in an integer partition and L(X) for the real atom-configuration LP optimum.

If an optimal configuration LP solution has at most three nonintegral positive coefficients, then I(X)=floor(L(X)).

In particular, for every cyclic modulus, every balanced multiset with at most three distinct nonzero support residues is floor-exact, irrespective of their multiplicities or the total length. Zero residues can be present arbitrarily, since zero singleton extraction is forced and additive.

This strengthens the earlier general fixed-support rounding bound, which gave immediate equality on support size at most two. It also applies to arbitrarily large supports whenever an optimum has at most three fractional coefficients.

## 1. Fractional remainder and its complement

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms by repeated removal of a minimal nonempty balanced submultiset. Every atom has length at most m by distinct partial sums, so the atom catalog is finite. The configuration LP maximizes ∑_A z_A subject to z_A≥0 and ∑_A z_A A=X. Its feasible region is compact because the total length is fixed and every atom has positive length.

Choose an optimal LP solution z with k≤3 fractional positive coefficients. If k=0, it is itself an integer partition, immediately giving equality. Otherwise let A_1,...,A_k denote the atoms with nonzero fractional parts f_i=z_{A_i}−floor(z_{A_i}), with 0<f_i<1. Put
\[
G=\sum_A\lfloor z_A\rfloor,\qquad
f=\sum_{i=1}^k f_i,\qquad
R=\sum_{i=1}^k f_i A_i.
\]
R is an integer nonnegative multiset, since it equals X minus an integer sum of atoms. It is balanced and nonempty. Consequently
\[
I(X)\ge G+I(R)\ge G+1,
\qquad \lfloor L(X)\rfloor=G+\lfloor f\rfloor.
\]

The complementary fractional multiset
\[
R'=\sum_{i=1}^k(1-f_i)A_i
=\sum_{i=1}^k A_i-R
\]
is also a nonnegative integer balanced multiset, and nonempty since every coefficient 1−f_i is positive.

By finite LP duality an optimal dual price vector y exists, with y·A≥1 for every atom and y·A=1 whenever its primal coefficient z_A is positive (complementary slackness). The latter applies to A_1,...,A_k. Since any nonempty balanced integer multiset partitions into at least one atom, dual feasibility gives
\[
1\le y\cdot R'=\sum_{i=1}^k(1-f_i)=k-f.
\]
Thus f≤k−1.

If a floor gap existed, the lower bound I(X)≥G+1 would require floor(f)≥2, so f≥2. With k≤3 and f≤k−1, the only possible case is
\[
k=3,\qquad f=2.
\]
It remains to prove that this case also admits at least two integer balanced groups in R.

## 2. Elementary lattice triangle decomposition

We use the following elementary fact.

**Lemma.** Let P be a lattice polytope of dimension at most two in an affine translate v+Γ of a full lattice Γ on its difference space. Suppose x∈tP, where t is a positive integer, and x−tv∈Γ. Then x is a sum of t points of P∩(v+Γ).

**Proof.** Translate by v and identify the full lattice with Z^d, d≤2. In dimension zero the statement is immediate. In dimension one each lattice segment is a union of segments of unit lattice length, and a point of a dilated unit segment has integer barycentric counts. In dimension two, first triangulate a polygon by its lattice vertices. Every lattice triangle admits subdivision into unimodular lattice triangles: after translation write its two edges as integer vectors u,v. The normalized area D=|det(u,v)| is a positive integer. If D=1 the edges form a lattice basis. If D>1, the sublattice generated by u and v has index D, so its half-open fundamental parallelogram contains a nonzero representative p=αu+βv of a lattice coset with 0≤α,β<1. If α+β≤1 then p is a nonvertex lattice point of the triangle. Otherwise u+v−p is such a point, with nonnegative coefficients summing to less than one. Subdivide the triangle at that point into two triangles if on its boundary, or three if interior. Every nondegenerate piece has smaller positive integer normalized area. Recursing terminates in unimodular triangles.

Now x/t belongs to one of these unimodular pieces with vertices V_0,...,V_d. In its lattice edge basis V_1−V_0,...,V_d−V_0, the vector x−tV_0 has integer coordinates b_1,...,b_d. Membership of x/t in the simplex gives b_i≥0 and ∑b_i≤t. Consequently
\[
x=(t-\sum_i b_i)V_0+\sum_i b_i V_i
\]
is a sum of exactly t lattice points in P. ∎

This is the elementary integer decomposition property in dimension at most two. It is not asserted for general higher-dimensional lattice polytopes.

## 3. Applying the lemma to the three fractional atoms

Let S be the support of the target (zero residues may first be extracted). The ambient congruence lattice is
\[
\Lambda=\{b\in\mathbb Z^S:\ \sum_{r\in S}r b_r\equiv0\pmod m\}.
\]
All atom vectors lie in Λ. In the only remaining case k=3, f=2, let
\[
P=\operatorname{conv}(A_1,A_2,A_3).
\]
Its dimension is at most two. Let W be the real span of the differences A_i−A_1, and Γ=Λ∩W. This is a full lattice in W: it is discrete as a subgroup of integer coordinate vectors and contains independent differences spanning W. Equivalently, after choosing independent integer differences as coordinates, it contains the corresponding full-rank integer sublattice with finite index. The dimension-zero case is immediate as well.

We have R∈2P since R=∑f_i A_i, all coefficients are nonnegative and sum to two. Furthermore
\[
R-2A_1=\sum_i f_i(A_i-A_1)\in W\cap\Lambda=\Gamma.
\]
The lemma applied with t=2 yields
\[
R=B_1+B_2,\qquad B_j\in P\cap(A_1+\Gamma).
\]
Both B_j are integer nonnegative multiset vectors, since they lie in the convex hull of nonnegative atom vectors. They belong to Λ, so they are balanced. They are nonzero: every A_i has dual weight one and hence every point of P has dual weight one. Thus R partitions into at least two nonempty balanced groups, each of which can be refined into atoms. We obtain I(R)≥2.

Now I(X)≥G+2=floor(L(X)). The reverse inequality always holds because integer feasible solutions are feasible LP solutions. This eliminates the only possible gap and proves the theorem.

## 4. Support-size corollary

Let s be the number of distinct nonzero support residues after extracting zeros. There exists an optimal LP using at most s positive atom columns. A short proof: take an optimum of minimal positive support; if its used columns are linearly dependent, perturb their positive coefficients in either direction along a nonzero dependence, preserving the multiplicity equations. Small perturbations in either direction remain feasible. Their objective derivative must vanish, since otherwise one direction improves the optimum. Move in either direction until some positive coefficient reaches zero, preserving optimality and contradicting minimal support. Thus the columns are linearly independent and there are at most s of them.

If s≤3, this optimum certainly has at most three fractional positive coefficients. The main theorem applies, establishing floor equality for all such multisets.

The same conclusion holds after exact inverse-pair extraction if the reduced target has at most three distinct residues: opposite-pair extraction preserves both optima additively, including the integer portion of the self-inverse pair in an even modulus. This reduction is established in the preceding cyclic-modulus papers.

## Supplementary exact replay

The structural proof is complete without computation. As an independent finite check of the lattice-decomposition ingredient, the following standard-library verifier enumerates every nondegenerate triangle with one vertex at the origin and the other vertices in the integer square [−3,3]². For each integer point of its twofold dilation, it checks that the point is a sum of two integer points in the original triangle. Membership uses exact determinant signs and integer comparisons.

```python
from itertools import product
def det(a,b):return a[0]*b[1]-a[1]*b[0]
def inside(p,u,v,t):
    d=det(u,v)
    if d<0:u,v=v,u;d=-d
    a=det(p,v);b=det(u,p)
    return a>=0 and b>=0 and a+b<=t*d
G=list(product(range(-3,4),repeat=2))
triangles=points=0
for u in G:
    for v in G:
        if det(u,v)==0:continue
        P=[p for p in G if inside(p,u,v,1)]
        sums={(a[0]+b[0],a[1]+b[1]) for a in P for b in P}
        Q=[p for p in product(range(-6,7),repeat=2) if inside(p,u,v,2)]
        assert set(Q)==sums
        triangles+=1;points+=len(Q)
print(triangles,points,"exact lattice-triangle checks passed")
```

---

## Source: [mod17-seventeen-entry-floor-equality.md](mod17-seventeen-entry-floor-equality.md)

Source blob: `7ab0de955ae4ad82b25782773238c4d18350ef9a`.

# Modulo 17 configuration-LP floor equality through seventeen entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact bounded extension; no global or external priority claim.

## Theorem

For every balanced multiset modulo 17 of total length at most seventeen, the integer zero-sum partition optimum I equals floor(L), where L is the real primitive-zero-sum configuration LP optimum. Earlier papers certify lengths through sixteen. This paper completes length seventeen only; no claim is made about longer targets or the unrestricted modulus-17 question.

## Reduction and dual bounds

Atoms are primitive nonempty balanced multisets. Every balanced multiset partitions into atoms. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact reproduction of target residue multiplicities.

Remove zero singletons and distinct opposite pairs. This decreases both optima by exactly the number removed. Zero singletons are forced. For an opposite pair P={r,−r}, choose an optimum maximizing its coefficient; if below min(x_r,x_{−r}), two distinct other atoms contain those residues separately. Exchange them for P and an atom partition of their nonempty balanced remainder. The exchange preserves coordinate equations, cannot decrease objective, and increases pair count. For the LP exchange a common sufficiently small positive amount of the two atoms. Restricting the saturated optimum and extending arbitrary residual solutions proves exact additivity. There is no nonzero self-inverse residue modulo 17.

Thus the new cases are balanced opposite-free targets of length seventeen. Every usable atom has length at least three, hence L≤17/3<6. A five-group integer partition proves immediate equality; otherwise a feasible exact dual with cost below I+1 suffices.

Two dual families are used:
- Stored rational price rows on normalized supports have every coordinate at least 1/8 and are checked on every balanced multiset of lengths three to seven. Every longer atom automatically has weight at least one, and no shorter atom is usable.
- For every unit a, price a nonzero residue r by its positive representative (ar mod 17)/17. Any supported atom has transformed ordinary sum a positive multiple of 17, so this price is dual feasible. The transformed target sum divided by 17 is an integer on a balanced target. The minimum of the sixteen such costs is an exact analytical bound independent of stored rows.

For any target, let c be the minimum of the length bound, the analytical dual costs and all applicable stored rational price costs. If there is an integer partition into K=floor(c) balanced nonempty groups, then I≥K while floor(L)≤K, proving exact equality and the integer optimum simultaneously.

## Support-first enumeration and independent lower certificates

Every nonidentity unit modulo 17 has a power equal to −1. Hence an opposite-free nonempty support has trivial stabilizer under the unit group: otherwise invariance under negation follows. Each support orbit has size sixteen. The eight inverse pairs give (3^8−1)/16=410 canonical nonempty opposite-free support orbits.

Enumerating canonical supports first and their positive multiplicity compositions of seventeen, retaining those with modular sum zero, consequently enumerates each multiset orbit exactly once. No multiplicity vectors on a canonical support are identified, since the support stabilizer is trivial.

For every target the replay computes c and independently finds a K-group integer partition by recursion on residue count vectors. It enumerates a nonempty balanced group containing the first positive coordinate, bounded coordinatewise by the remaining target and leaving enough entries for all subsequent groups, then subtracts it and recurses. The actual partition count is certified by the coincident integer lower witness and rational floor upper bound; no numerical or unverified maximality assertion is used.

Discovery reused prior price catalogs and analytical ordinary-sum duals, proposed new exact rational rows from numerical LP only when a lower partition was not found, and used indexed combination partition recursion. The replay instead searches bounded count vectors and independently validates the entire compact catalog.

## Exact census

There are 1,347,088 reduced balanced opposite-free targets, in 84,193 multiset unit orbits.

| Exact integer optimum I | Unit orbits |
|---:|---:|
| 1 | 1 |
| 2 | 277 |
| 3 | 6,146 |
| 4 | 34,343 |
| 5 | 43,426 |

Of the 40,767 targets needing a price below I+1, 32,907 are covered by analytical ordinary-sum duals and the remaining 7,860 by 721 exact rational catalog rows across 290 normalized supports. Discovery required only 104 additional candidate price vectors beyond the prior catalogs. The independently replayed maximum costs for I=1,2,3,4 respectively are 1, 207/80, 319/80, 719/144, all strictly below their thresholds.

All certificate rows and all target partition lower witnesses are checked, with no numerical solver necessary to replay the theorem.

## Standalone exact replay

The compressed certificate table's uncompressed SHA-256 is cdd12e51ae6167b4a4f79789b870ba1fcc5d9a27046dee44418e3c97a6fd8bdf. This verifier uses the Python standard library only; short-atom inequalities are checked by clearing denominators and using integers.

```python
from itertools import combinations,combinations_with_replacement as cwr,product
from functools import lru_cache
from fractions import Fraction as F
from math import lcm
m=17
def canonical_support(S):return min(tuple(sorted(a*r%m for r in S)) for a in range(1,m))
def supports():
    seen=set()
    for choices in product((0,1,-1),repeat=8):
        S=tuple(sorted((i+1 if t==1 else m-i-1) for i,t in enumerate(choices) if t))
        if S:seen.add(canonical_support(S))
    assert len(seen)==410
    assert all(any(pow(a,k,m)==m-1 for k in range(1,m)) for a in range(2,m))
    return sorted(seen)
def comps(n,k):
    if k==1:
        if n>0:yield (n,)
        return
    for i in range(1,n-k+2):
        for t in comps(n-i,k-1):yield (i,)+t
@lru_cache(None)
def columns(S):
    return [tuple(a.count(r) for r in S) for k in range(3,8)
            for a in cwr(S,k) if sum(a)%m==0]
def ordinary(S,b):
    return min(sum((a*r%m)*c for r,c in zip(S,b))//m for a in range(1,m))
def lower_partitioner(S):
    @lru_cache(None)
    def can(b,k):
        if k==1:return sum(b)>0 and sum(r*c for r,c in zip(S,b))%m==0
        N=sum(b);L=N-3*(k-1)
        if L<3:return False
        first=next(i for i,c in enumerate(b) if c)
        def groups(j,remaining,weighted,a):
            if j==len(S):
                if remaining==0 and weighted%m==0:yield a
                return
            lo=1 if j==first else 0
            for v in range(lo,min(b[j],remaining)+1):
                yield from groups(j+1,remaining-v,weighted+v*S[j],a+(v,))
        for length in range(3,L+1):
            for a in groups(0,length,0,()):
                if can(tuple(v-u for v,u in zip(b,a)),k-1):return True
        return False
    return can
def verify(n,catalog):
    hist={};need=0;analytic=0;priced=0;maxcost={};used=set();orbits=0
    for S in supports():
        can=lower_partitioner(S)
        for b in comps(n,len(S)):
            if sum(r*c for r,c in zip(S,b))%m:continue
            orbits+=1
            h=ordinary(S,b)
            cost=min([F(sum(u*v for u,v in zip(Y,b)),D) for D,Y in catalog.get(S,[])]+[F(n,3),F(h)])
            K=cost.numerator//cost.denominator
            assert 1<=K<=n//3
            assert can(b,K),(S,b,K,cost)
            hist[K]=hist.get(K,0)+1
            if K<n//3:
                need+=1
                if h==K:analytic+=1
                else:priced+=1;used.add(S)
                maxcost[K]=max(maxcost.get(K,F(0)),cost)
    assert used==set(catalog)
    print(n,16*orbits,orbits,sorted(hist.items()),need,analytic,priced,sorted(maxcost.items()),flush=True)
import base64,zlib,hashlib
B64="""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
LgtEtud/LRj8XQ=="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="cdd12e51ae6167b4a4f79789b870ba1fcc5d9a27046dee44418e3c97a6fd8bdf"
catalog={}
for line in raw.decode().splitlines():
    ss,yy=line.split(':')
    S=tuple(map(int,ss.split(','))); y=tuple(map(F,yy.split(',')))
    assert len(y)==len(S) and S==canonical_support(S)
    D=lcm(*(a.denominator for a in y));Y=tuple(int(a*D) for a in y)
    assert min(Y)*8>=D
    for col in columns(S):assert sum(u*v for u,v in zip(Y,col))>=D
    row=(D,Y)
    assert row not in catalog.setdefault(S,[])
    catalog[S].append(row)
assert len(catalog)==290 and sum(map(len,catalog.values()))==721
verify(17,catalog)
print("all 721 rational rows, ordinary-sum duals and integer partitions validated")
```

Expected output:
```text
17 1347088 84193 [(1, 1), (2, 277), (3, 6146), (4, 34343), (5, 43426)] 40767 32907 7860 [(1, Fraction(1, 1)), (2, Fraction(207, 80)), (3, Fraction(319, 80)), (4, Fraction(719, 144))]
all 721 rational rows, ordinary-sum duals and integer partitions validated
```

The support quotient, exact dual feasibility and independent integer partitions prove the finite length-seventeen theorem.


---

## Source: [minimum-four-support-periodic-gap.md](minimum-four-support-periodic-gap.md)

Source blob: `2baf7803abaa64f4fbedfdd4c137e7aacfdeae76`.

# Four support residues are necessary and sufficient for cyclic configuration-LP floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact sharpness example and infinite scaled family. No external priority claim.

## Theorem

The minimum number of distinct nonzero residues in the support of a balanced multiset exhibiting a cyclic configuration-LP floor gap is exactly four.

Moreover in modulus 18, let
\[
X=\{1,6,6,9,16,16\}.
\]
For every positive integer t,
\[
L(tX)=2t,\qquad
I(tX)=\begin{cases}
2t,&t\text{ even},\\
2t-1,&t\text{ odd}.
\end{cases}
\]
Thus the universal three-support floor equality theorem is sharp, and the minimum support size remains four for arbitrarily large target lengths. The same family embeds in every cyclic modulus divisible by 18 by scaling residue values by m/18.

Here I is the integer zero-sum partition optimum and L is the real primitive-zero-sum configuration LP optimum. The lower bound of four support residues follows from the companion theorem that every target with at most three distinct nonzero support residues is floor-exact. This paper supplies the matching exact witness and its scaled classification.

## 1. Primitive six-entry witness

X has ordinary sum 54, so is balanced modulo 18. A proper nonempty balanced submultiset would have ordinary sum 18 or 36. By taking complements it suffices to exclude 18.

Any subset containing a 16 and summing to 18 would require small entries summing to 2, which are unavailable; two 16s are already too large. Without a 16, the available entries are {1,6,6,9}, with possible sums
\[
0,1,6,7,9,10,12,13,15,16,21,22,
\]
not 18. Hence X is primitive and I(X)=1.

The four balanced atoms
\[
A=\{9,9\},\quad B=\{1,1,16\},\quad C=\{6,6,6\},\quad D=\{6,16,16,16\}
\]
give the exact multiplicity identity (A+B+C+D)/2=X. Each is primitive (their proper nonempty subset sums are nonzero modulo18; for D this follows by direct small check, shown in the replay). Their total LP coefficient is two, and scaling coefficients by t gives L(tX)≥2t.

## 2. Exact matching rational dual

On the support S={1,6,9,16}, choose prices
\[
y_1=7/18,\qquad y_6=1/3,\qquad y_9=1/2,\qquad y_{16}=2/9.
\]
Every price is at least 2/9, so every atom of length at least five has price at least 10/9>1.

There are no supported zero singleton atoms. The complete balanced multisets of lengths two, three and four on S are:
- (9,9), price 1;
- (1,1,16), price 1;
- (6,6,6), price 1;
- (6,16,16,16), price 1;
- (9,9,9,9), price 2 (nonprimitive).

This short list is checked exhaustively in the standalone replay below, including all multiplicity possibilities. Hence y is dual feasible for every supported atom. At X its cost is
\[
7/18+2/3+1/2+4/9=2.
\]
Thus L(tX)≤2t and the earlier fractional cover attains equality. In particular the original gap is exactly one, with minimum support cardinality four.

## 3. Scaled integer optimum

If t is even, t/2 copies of each A,B,C,D give an integer partition into 2t atoms. Hence I(tX)=2t.

For odd t suppose an integer partition into 2t atoms were possible. Its total dual cost is 2t and each atom costs at least one, so every used atom must have dual cost exactly one. The exact short list and strict bound for length≥5 show that the only supported atoms of cost one are A, B, C, D. Of these, residue 1 occurs only in B and then with multiplicity two. Consequently every integer partition using only cost-one atoms has an even total number of copies of residue 1, whereas tX contains exactly t copies. Contradiction.

Thus for odd t, I(tX)≤2t−1. The even-scale partition of (t−1)X followed by the primitive group X attains 2(t−1)+1=2t−1. This proves the exact scaled formulas.

For any modulus m divisible by18, the injective group homomorphism r↦(m/18)r preserves all zero-sum submultisets on the embedded support and hence the entire atom set usable for these targets. Both optima and the formulas are preserved.

## Independent exact replay

The following standalone standard-library verifier checks the primitive witness, exact fractional cover, complete short configuration list, full dual feasibility via the length bound, and tight-atom parity obstruction.

```python
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement as cwr
from collections import Counter
m=18;X=(1,6,6,9,16,16);S=tuple(sorted(set(X)))
def primitive(a):
    return sum(a)%m==0 and all(sum(t)%m for k in range(1,len(a)) for t in combinations(a,k))
assert primitive(X) and len(S)==4
A=[(9,9),(1,1,16),(6,6,6),(6,16,16,16)]
c=Counter()
for a in A:
    assert primitive(a)
    for r in a:c[r]+=F(1,2)
assert c==Counter(X)
y=dict(zip(S,[F(7,18),F(1,3),F(1,2),F(2,9)]))
assert min(y.values())*5>1 and sum(y[r] for r in X)==2
tight=set()
for k in range(1,5):
    for a in cwr(S,k):
        if sum(a)%m:continue
        cost=sum(y[r] for r in a)
        assert cost>=1
        if cost==1:tight.add(a)
assert tight==set(A)
assert all(a.count(1)%2==0 for a in tight)
print("minimum-support witness, exact LP and scaled parity certificate passed")
```


---

## Source: [fractional-complement-pigeonhole-gap-bound.md](fractional-complement-pigeonhole-gap-bound.md)

Source blob: `e70b28602dbc952477e8dec909b82e8c775c8723`.

# A fractional-complement pigeonhole theorem improves the configuration-LP gap bound

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact rounding theorem for balanced multisets. No external priority claim.

## Main theorem

Let X be a balanced multiset in any finite abelian group, with integer zero-sum partition optimum I(X) and real primitive-atom configuration LP optimum L(X). Suppose a rational optimal LP solution has k positive nonintegral coefficients. Then
\[
0\le\lfloor L(X)\rfloor-I(X)\le\max(0,k-3).
\]
In particular every target admitting a rational optimum with at most three fractional positive coefficients is floor-exact, and every target with at most four such coefficients has gap at most one.

For a target on s distinct nonzero support residues, a rational optimal solution can use at most s positive columns, so the gap is at most max(0,s−3). This improves the preceding bound max(0,s−2). In cyclic groups, exact zero and inverse-pair extraction reduces the support to at most floor(m/2) residues, giving the fixed-modulus upper bound
\[
\lfloor L(X)\rfloor-I(X)\le\max(0,\lfloor m/2\rfloor-3).
\]
For even m with no self-inverse residue remaining after extraction, the bound is max(0,m/2−4). These are fixed-modulus upper bounds, consistent with the previously established unbounded growth across increasing moduli.

The proof uses only elementary rational arithmetic, a cyclic counting argument, and exact LP duality; it does not rely on lattice polytope decomposition in higher dimensions.

## 1. Fractional residual and complement

An atom is a nonempty balanced multiset without a proper nonempty balanced submultiset. Every balanced multiset partitions into atoms by repeatedly removing inclusion-minimal nonempty balanced submultisets. In a finite abelian group the atom catalog is finite, since distinct partial sums along an ordering bound atom length by the group order.

The configuration LP maximizes the sum of nonnegative atom coefficients under exact reproduction of every target multiplicity. Its feasible set is nonempty and compact. As the constraints are rational, a rational optimal vertex exists. For the theorem let z be a rational optimal solution with k nonzero fractional parts. If k=0, it is an integer partition and equality holds.

Let A_1,...,A_k be the atoms with nonzero fractional parts f_i∈(0,1), and put
\[
G=\sum_A\lfloor z_A\rfloor,\qquad f=\sum_{i=1}^k f_i,\qquad
R=\sum_{i=1}^k f_i A_i.
\]
R is a nonempty nonnegative integer balanced multiset, since it equals X minus the rounded-down integer atom contributions. Define its fractional complement
\[
R'=\sum_{i=1}^k(1-f_i)A_i=\sum_i A_i-R.
\]
This too is nonnegative, integer, balanced and nonempty.

By LP duality choose an optimal dual price vector y. Every atom satisfies y·A≥1, and complementary slackness gives y·A_i=1 for each fractionally used atom. Since R' partitions into at least one atom,
\[
1\le y\cdot R'=k-f.
\]
Thus f≤k−1. On the other hand, rounding down the original coefficients and partitioning R yields
\[
I(X)\ge G+I(R)\ge G+1,\qquad
\lfloor L(X)\rfloor=G+\lfloor f\rfloor.
\]
This already gives the earlier estimate gap≤k−2 if fractions occur. In particular k≤2 is floor-exact (a hypothetical k=1 fractional optimum would contradict the same inequalities).

For k≥3, to improve the estimate by one it suffices to treat the only remaining extremal possibility f=k−1. We will show that R then partitions into at least two nonempty balanced multisets.

## 2. Elementary fraction-counting lemma

**Lemma.** Let α_1,...,α_k be positive rational numbers strictly below one, with ∑α_i=1 and k≥3. Let D be their least common denominator. There exists an integer t with 1≤t≤D−2 such that
\[
\{t\alpha_i\}\le1-\alpha_i\quad\text{for all }i,
\]
where braces denote fractional part. The vector of fractional parts is neither identically zero nor equal to (1−α_i)_i.

**Proof.** Write α_i=a_i/D, where a_i are positive integers summing to D, and put g_i=gcd(a_i,D). As t varies over 0,...,D−1, its residue ta_i modulo D runs over 0,g_i,2g_i,...,D−g_i, each g_i times. The coordinate condition fails exactly when
\[
ta_i\bmod D>D-a_i.
\]
Since D−a_i is a multiple of g_i, the number of failing t at coordinate i is exactly a_i−g_i. By the union bound, the number failing at any coordinate is at most
\[
\sum_i(a_i-g_i)=D-\sum_i g_i.
\]
Thus at least ∑g_i≥k≥3 choices of t satisfy all inequalities.

The choices t=0 and t=D−1 are always good, giving respectively the zero vector and the vector (1−α_i)_i. Minimality of the common denominator implies that all fractional parts vanish only for t≡0 mod D, since every individual reduced denominator must divide t. Similarly the complement vector occurs only if (t+1)α_i is integral for every i, that is, t≡−1 mod D. There is therefore another good t, necessarily between 1 and D−2, and its vector is neither extreme. ∎

## 3. Splitting the residual at the extremal deficit

Suppose k≥3 and f=k−1. Set α_i=1−f_i; their sum is one. The complement R'=∑α_i A_i is integer and balanced, as established in Section 1.

Apply the counting lemma and form
\[
Q=\sum_i\{t\alpha_i\}A_i
=tR'-\sum_i\lfloor t\alpha_i\rfloor A_i.
\]
The right-hand expression proves that Q is an integer multiset vector and is balanced, since it is an integer linear combination of balanced multiset vectors. The left-hand expression proves nonnegativity. Likewise
\[
R-Q=\sum_i\bigl(1-\alpha_i-\{t\alpha_i\}\bigr)A_i
\]
is nonnegative, integer and balanced; all displayed coefficients are nonnegative by the lemma.

Neither Q nor R−Q is empty. The coefficient vector of Q is not identically zero, and the coefficient vector of R−Q is not identically zero, by the two excluded choices of t. Every atom has positive length, so a nonnegative combination with a positive coefficient has positive total length. Hence R splits into two nonempty balanced multisets, giving I(R)≥2.

If f=k−1, this shows
\[
\lfloor L(X)\rfloor-I(X)
\le (k-1)-2=k-3.
\]
If instead f<k−1, then floor(f)≤k−2 and I(R)≥1, giving the same bound k−3. Together with the integral and k≤2 cases this proves the theorem.

## 4. Support and cyclic-modulus corollaries

An optimal rational LP can be chosen with at most s positive atom columns, where s is the number of distinct support residues in the target. Indeed a vertex of the rational feasible polytope has linearly independent positive columns: if dependent, sufficiently small opposite perturbations along a dependence preserve all equality constraints and nonnegativity, contradicting extremality. Its positive coefficients are rational by linear algebra. Zero singleton contributions can first be extracted exactly. Consequently the main theorem gives gap≤max(0,s−3) for the nonzero support count.

For cyclic groups, distinct inverse-pair extraction and extraction of floor(x_h/2) copies of the nonzero self-inverse pair {h,h} in even modulus preserve both optima additively, as proved in the preceding reduction papers. The reduced support has at most one residue per ordinary inverse pair and at most one self-inverse residue. Thus s≤(m−1)/2 for odd m and s≤m/2 for even m, yielding the stated fixed-modulus bound. If an even reduced target has no h, then s≤m/2−1, giving the slightly stronger bound.

The support-three equality corollary recovers the preceding lattice-triangle theorem by an entirely arithmetic proof. The four-support modulus-18 witness from the sharpness paper has gap one, attaining the improved support bound at s=4. No optimality is asserted for larger support sizes.

## Supplementary exact replay

The following standalone verifier independently checks the fraction-counting lemma by enumerating all positive numerator compositions of denominators D≤16 with between three and seven parts, reducing to the least common denominator, counting every coordinate's failures and the good choices, and verifying a proper nonzero fractional subvector. The algebraic proof above covers all rational inputs, not only this finite test range.

```python
from math import gcd
from functools import reduce
def comps(n,k):
    if k==1:
        if n>0:yield (n,)
        return
    for a in range(1,n-k+2):
        for b in comps(n-a,k-1):yield (a,)+b
cases=0;good_total=0
for D in range(3,17):
    for k in range(3,min(7,D)+1):
        for a in comps(D,k):
            if reduce(gcd,(D,)+a)!=1:continue # minimal common denominator
            g=[gcd(x,D) for x in a]
            bad=[sum(t*x%D>D-x for t in range(D)) for x in a]
            assert bad==[x-d for x,d in zip(a,g)]
            good=[t for t in range(D) if all(t*x%D<=D-x for x in a)]
            assert len(good)>=sum(g)>=k
            zero=[t for t in good if all(t*x%D==0 for x in a)]
            comp=[t for t in good if all(t*x%D==D-x for x in a)]
            assert zero==[0] and comp==[D-1]
            t=next(t for t in good if t not in (0,D-1))
            q=[t*x%D for x in a]
            assert all(0<=u<=D-x for u,x in zip(q,a))
            assert sum(q)>0 and sum(D-x-u for x,u in zip(a,q))>0
            cases+=1;good_total+=len(good)
print(cases,good_total,"exact fractional-complement counting checks passed")
```


---

## Source: [indexed-weighted-support-circuits.md](indexed-weighted-support-circuits.md)

Source blob: `1fcf9ffe7d963cd97855b88c773b3b4e9b84b245`.

# Indexed weighted-support circuit generation with exact matched-budget replay

**Group 13 mathematical research grid — synthetic computation note.** Scope: primitive integer null directions of minimal support size at most three for linear locks whose columns touch at most two rows. This follows the prior weighted-support classification. It contains no archived factor data, performs no live search, and establishes no result about Omega's exponent or nonlinear optimizer.

## 1. The exact indexed generator

Let J be an integer m×n lock matrix, each column having at most two nonzero entries. A minimal support is a nonempty column set admitting a nonzero rational null vector but with every proper subset independent. On any minimal support, all integer null directions are integer multiples of a primitive vector, unique up to sign. The preceding weighted-support result characterized supports of size at most three: zero singleton, proportional nonzero pair, rank-two two-row triple, or a three-edge weighted triangle with vanishing determinant.

The following indexed generator enumerates *exactly the same* circuits without inspecting every triple of columns.

### Singleton and pair

Group columns by their row support. Zero columns give singleton circuits. For nonzero columns, form the primitive projective signature by dividing all coefficients by their gcd and choosing the sign making the first nonzero positive. Two nonzero integer columns are rationally proportional iff these canonical signatures coincide: dividing by the gcd produces the unique primitive line representative. Enumerate every pair within each signature class. For a nonzero row with values a,b on a proportional pair, a primitive null vector is (b,−a) divided by its gcd. No invalid pairs are emitted.

### Two-row triple

For each actual shared row-pair support {u,v} in the input, form a pool consisting of columns supported exactly on {u}, {v}, or {u,v}. Group that pool by its canonical projective signature restricted to the two rows. Choose any three **distinct** signature classes, then one actual column from each. Their signed 2D directions are pairwise nonproportional, so any two are independent and the three columns have rank exactly two. The cross product of the two restricted rows is nonzero in all three coordinates, so it gives a primitive minimal circuit after gcd normalization.

Conversely, a minimal two-row triple must include at least one column supported on both rows: with only singleton columns there are at most two projective lines, so two columns would be dependent. Its shared pair is therefore present in the support graph, and the triple lies in the corresponding pool. Minimality demands three distinct signatures, so it is generated. It cannot be emitted from a second row-pair pool, because it touches both rows and contains a shared column that belongs to this pair alone. Thus this generator emits exactly the two-row triples, once each, with no failed cross-minor checks.

### Weighted triangle

Build the simple graph on lock rows whose edges are row-pair supports with at least one shared column. Every three-row minimal triple must use exactly one column from each edge of a row triangle. Fix an ordered row triangle u<v<w. For a column c supported on rows i,j with i<j, define its nonzero rational gain
~~~text
g(c;i,j) = −c_j/c_i.
~~~
If the columns on edges uv, vw, uw are (a,b), (c,d), (e,f) respectively, the three-row submatrix is
~~~text
[a  0  e
 b  c  0
 0  d  f].
~~~
Its determinant vanishes iff acf+ebd=0, equivalently
~~~text
g_uv · g_vw = g_uw.
~~~
All involved pairs are independent since their supports differ. Every satisfying triple is therefore minimal.

For each edge, hash all columns by their exact rational gain (Python Fraction in the verifier). Iterate over gain pairs from the first two maps and look up their product in the third. For every hit, enumerate the Cartesian product of the three associated column lists. Compute and gcd-normalize a row cross product; the determinant identity guarantees that the third row vanishes. This emits precisely the triangle circuits without testing every raw product of edge columns. Each actual three-edge triple has a unique row triangle and gain triple, so no duplicates occur.

### Cost-aware gain join selection

The gain condition is symmetric in the sense that any two nonzero gains determine the third. Write K₁,K₂,K₃ for the counts of distinct gains on uv,vw,uw. The three exact counterpart joins have lookup counts
~~~text
K₁K₂ : g₁ g₂ -> g₃
K₁K₃ : g₃/g₁ -> g₂
K₂K₃ : g₃/g₂ -> g₁.
~~~
Choose the smallest of these products, with a fixed tie rule. This is provably the minimum number of pairwise hash lookups among these three straightforward joins, not a guarantee of minimum wall-clock or an optimal algorithm among all possible joins. It incurs one exact rational multiplication or division per lookup. The triangle enumerator still emits the same satisfying column triples in every route.

The indexed generator's candidate work consists of grouping and the two-row pool construction, output-producing distinct slope triples, graph triangle enumeration, and the selected gain-pair lookups plus output expansion. Every cross-minor call for a triple corresponds to an actual minimal circuit. This operation count excludes integer bit complexity, graph construction, private-column reuse across different incident row pairs, and costs of candidate scoring. It is not a universal asymptotic wall-time comparison.

## 2. Finite cap and exactly identical search budget

For a primitive direction v on a minimal support, with current integer coefficients x satisfying |xᵢ|≤C, enumerate both orientations and k=1,…,2C subject to |xᵢ+kvᵢ|≤C. Once a cap fails along that ray, all larger positive steps fail, since the feasible ray is an interval containing the current point. Every integer direction on a minimal support is a multiple of its primitive generator. This covers the entire bounded minimal-support family through size three, not arbitrary larger or nonminimal kernel directions.

Compare three exact implementations using the same pair routine, cross-minor routine, cap expansion and scoring:

- **Generic:** enumerate all column triples, reject those with invalid row support, then test exact minor/null conditions.
- **Support-only:** restrict triples to each edge pool and to the three edge groups of each row triangle; still test raw column triples by minors.
- **Indexed:** use projective slope classes and the cost-selected exact gain join above.

All three must return the same dictionary from sorted column support to sign-canonical primitive vector, and the same complete ordered list of cap-feasible directions. To enforce exactly matched downstream candidate selection, give each compact support/value tuple a deterministic SHA-256 priority derived from the seed and its canonical tuple representation, and score the first 64 (or all if fewer). Ties use tuple order. This is not an objective-dependent proposal ranking or a claim that the chosen subset is optimal. It does ensure the candidate identities and score counts are identical regardless of generator enumeration order; in the actual run all fixtures have at least 64 moves.

For a fixed integer residual r and scoring matrix A, evaluate ||r+A d||² directly, and independently cross-check the integer Gram identity rᵀr + 2(Aᵀr)ᵀd + dᵀ(AᵀA)d. All comparisons are exact. The same candidate set is being scored, so no improvement in quality is expected or claimed; the question is whether generation costs decrease. All scores and locks are comfortably within signed 64-bit range for these synthetic fixtures (cap 3, matrix coefficients bounded by 8 in locks and 3 in scoring, at most 3 nonzero increments of magnitude ≤6). No raw historical data enters the simulation.

## 3. Independent exact checks

First run 24 small synthetic fixtures with one three-row component (two private columns per row, two shared columns per edge, two zero columns), varied sign structures. An independent oracle calculates the exact Fraction Gaussian-elimination rank of every subset of one, two and three columns; identifies minimal dependent supports without the indexed classification; and directly enumerates all bounded signed integer values on each minimal support, testing the full lock equations.

- 24/24 fixture support and bounded-direction sets matched.
- 972 minimal dependent supports.
- 182,052 directly enumerated bounded integer direction checks.
- 1,401 legal bounded directions.

A second control uses 60 fresh fixtures: ten graph topology/size choices (disjoint triangles, paths, cliques and repeated-gain cliques), three coefficient modes (coherent signed gains, positive weights and random signed weights), two seeds per structure. Each includes private, shared and zero columns. The number of lock rows ranges from 4 to 36, columns 26 to 146. Cap is 3, starting integer coordinates in [−1,1]. Each scoring matrix has 16 rows and independently generated small integer entries, with a random residual. The generator takes no objective information.

Across the 60 fixtures all three policies produce exactly the same 33,441 primitive circuits (31,132 triples), 65,007 bounded directions, and 3,840 exactly matched score calls per policy. All 180 policy outputs, selected candidate identities, and score arrays agree. Every selected direction also passes direct full integer lock and cap tests; all scores independently match Gram evaluation.

### Work counts

| Policy | Raw triple visits | Exact triple minor calls |
|---|---:|---:|
| Generic | 6,107,910 | 56,166 |
| Support-only | 65,154 | 56,166 |
| Indexed | 0 | 31,132 |

The indexed generator uses 3,942 distinct slope-class triples and 3,115 gain-pair lookups plus actual output expansion. Raw triple visits, slope triples and gain lookups are different work units; zero raw scans does **not** mean zero triple work. The common comparable minor-call count falls by 25,034 (44.57%), and indexed makes exactly one minor call for each emitted triple. The fixed uv×vw gain join would require 3,389 lookups over these same triangles. Selecting the cheapest of the three joins reduces that count by 274 (8.08%). Routes 0/1/2 are chosen 581/79/24 times, respectively. This isolates the benefit of the exact join-count criterion without asserting that Fraction division has identical timing cost to multiplication.

## 4. Local timing (exact same search budget)

Two timed repeats of each policy in fixed order, median reported. Generation includes support and signature indices; move expansion includes sorting canonical circuits and cap checks; final timing includes hashing and sorting all bounded directions, selecting the same 64, and direct scoring. Timing excludes independent verification, common fixture creation and Gram checks. This is an end-to-end test of the chosen exact generator plus the same selection procedure; it is not a streaming 64-candidate method, since each policy first generates the complete minimal-support family.

| Topology | Columns | Generic total median ms | Support-only total median ms | Indexed total median ms |
|---|---:|---:|---:|---:|
| 2 disjoint triangles | 26 | 8.725 | 2.055 | 2.076 |
| 6 disjoint triangles | 74 | 161.044 | 5.493 | 4.943 |
| 12 disjoint triangles | 146 | 1102.160 | 10.755 | 8.973 |
| 12-row path | 48 | 38.428 | 2.819 | 2.597 |
| 24-row path | 96 | 320.977 | 5.739 | 5.543 |
| 4-row clique | 28 | 11.262 | 3.709 | 2.876 |
| 6-row clique | 59 | 79.454 | 11.186 | 7.968 |
| 8-row clique | 102 | 379.822 | 28.639 | 20.457 |
| 4-row repeated-gain clique | 46 | 59.166 | 22.376 | 19.816 |
| 5-row repeated-gain clique | 72 | 186.480 | 44.791 | 29.370 |

Each row is the median of six fixtures' per-fixture medians. Indexed generation was faster than generic in 60/60 and support-only in 53/60. With move expansion and identical scoring included, indexed was faster than generic in 60/60 and support-only in 51/60. In the smallest disjoint triangles, indexed total median was slightly worse than support-only despite fewer rejected triples. The stronger baseline is clearly support-only, not the all-triple scan. Timing is local, subject to hardware and run-order effects. No general acceleration guarantee is made, but this establishes favorable exact matched-budget performance in this synthetic topology bank.

The practical recommendation is to use support indexing as the general starting point for sparse weighted linear locks; additional slope/gain indexing is most compelling when many shared columns have repeated directions or the raw triple space is large. The result preserves exactly the same restricted circuit neighborhood and cannot improve its quality by itself. For nonlinear target applications, the circuit family and step cap require independent exact feasibility and meaningful-scale validation. No real target optimizer was touched.

## Appendix: reproducible synthetic verifier and aggregate output

Run with Python 3 and NumPy. The following code and results are self-contained; no archive or network access is needed.

~~~python
import itertools,math,time,json,hashlib
from collections import defaultdict,Counter
from fractions import Fraction
import numpy as np

def canonical(v):
    g=math.gcd(*v)
    if not g:return None
    w=tuple(x//g for x in v)
    return tuple(-x for x in w) if next(x for x in w if x)<0 else w

def prepare(J):
    cols=[tuple(map(int,c)) for c in J.T]
    supp=[tuple(i for i,x in enumerate(c) if x) for c in cols]
    groups=defaultdict(list);slopes=defaultdict(list)
    for j,s in enumerate(supp):
        groups[s].append(j)
        if s:slopes[canonical(cols[j])].append(j)
    return cols,supp,groups,slopes

def common(J):
    cols,supp,groups,slopes=prepare(J);out={}
    for j in groups.get((),[]):out[(j,)]=(1,)
    # Exact proportionality classes; directly generate pairs.
    for ids in slopes.values():
        for i,j in itertools.combinations(ids,2):
            k=supp[i][0];out[(i,j)]=canonical((cols[j][k],-cols[i][k]))
    return cols,supp,groups,out

def triple(cols,q,rows):
    q=tuple(sorted(q))
    # Row cross product. Find any two independent rows.
    for u,v in itertools.combinations(rows,2):
        a,b,c=(cols[i][u] for i in q);p,r,s=(cols[i][v] for i in q)
        z=canonical((b*s-c*r,c*p-a*s,a*r-b*p))
        if z is None:continue
        if all(z) and all(sum(cols[i][h]*z[k] for k,i in enumerate(q))==0 for h in rows):return q,z
        return None
    return None

def graph_triangles(groups):
    nbr=defaultdict(set)
    for s in groups:
        if len(s)==2:
            a,b=s;nbr[a].add(b);nbr[b].add(a)
    for u in sorted(nbr):
        for v in sorted(x for x in nbr[u] if x>u):
            for w in sorted(x for x in nbr[u]&nbr[v] if x>v):yield u,v,w

def generate(J,policy):
    cols,supp,groups,out=common(J);counts=Counter()
    def attempt(q,rows):
        counts['minor_calls']+=1
        z=triple(cols,q,rows)
        if z:
            key,v=z
            assert key not in out
            out[key]=v
    if policy=='generic':
        for q in itertools.combinations(range(len(cols)),3):
            counts['raw_triples']+=1
            if any(not supp[i] for i in q):continue
            rows=tuple(sorted(set().union(*(supp[i] for i in q))))
            if len(rows) not in (2,3) or any(sum(r in supp[i] for i in q)<2 for r in rows):continue
            attempt(q,rows)
        return out,counts
    for rows,shared in groups.items():
        if len(rows)!=2:continue
        u,v=rows;left=groups.get((u,),[]);right=groups.get((v,),[])
        pool=shared+left+right
        if policy=='support':
            for q in itertools.combinations(pool,3):
                counts['raw_triples']+=1
                if any(sum(r in supp[i] for i in q)<2 for r in rows):continue
                attempt(q,rows)
        else:
            by=defaultdict(list)
            for i in pool:by[canonical(tuple(cols[i][r] for r in rows))].append(i)
            # Distinct projective directions in a 2D row plane.
            for xs in itertools.combinations(by.values(),3):
                counts['slope_triples']+=1
                for q in itertools.product(*xs):
                    attempt(q,rows)
    for u,v,w in graph_triangles(groups):
        ab,bc,ac=(groups[(u,v)],groups[(v,w)],groups[(u,w)])
        if policy=='support':
            for q in itertools.product(ab,bc,ac):
                counts['raw_triples']+=1;attempt(q,(u,v,w))
        else:
            def gain(ids,i,j):
                d=defaultdict(list)
                for k in ids:d[Fraction(-cols[k][j],cols[k][i])].append(k)
                return d
            ga,gb,gc=gain(ab,u,v),gain(bc,v,w),gain(ac,u,w)
            costs=[len(ga)*len(gb),len(ga)*len(gc),len(gb)*len(gc)]
            route=min(range(3),key=lambda k:(costs[k],k))
            counts['fixed_gain_lookups']+=costs[0]
            counts['adaptive_route_'+str(route)]+=1
            if route==0:
                for x,y in itertools.product(ga,gb):
                    counts['gain_lookups']+=1
                    for q in itertools.product(ga[x],gb[y],gc.get(x*y,[])):attempt(q,(u,v,w))
            elif route==1:
                for x,z in itertools.product(ga,gc):
                    counts['gain_lookups']+=1
                    for q in itertools.product(ga[x],gb.get(z/x,[]),gc[z]):attempt(q,(u,v,w))
            else:
                for y,z in itertools.product(gb,gc):
                    counts['gain_lookups']+=1
                    for q in itertools.product(ga.get(z/y,[]),gb[y],gc[z]):attempt(q,(u,v,w))
    return out,counts

def legal_moves(circuits,x,cap=3):
    out=[]
    for q,v in sorted(circuits.items()):
        for orient in (-1,1):
            for k in range(1,2*cap+1):
                z=tuple(orient*k*w for w in v)
                if any(abs(int(x[i])+w)>cap for i,w in zip(q,z)):break
                out.append((q,z))
    # Compact support/value tuples exact; no dense generation until scoring.
    assert len(out)==len(set(out))
    return out

def rank_fraction(M):
    a=[[Fraction(int(x)) for x in row] for row in M];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];z=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                f=a[i][j]/z;a[i]=[v-f*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def oracle(J,x,cap):
    dep={};legal=set();support=set();checks=0
    for k in (1,2,3):
        for q in itertools.combinations(range(J.shape[1]),k):
            d=rank_fraction(J[:,q])<k;dep[q]=d
            if not d or k>1 and any(dep[s] for s in itertools.combinations(q,k-1)):continue
            support.add(q)
            for v in itertools.product(*[[z for z in range(-cap-int(x[i]),cap-int(x[i])+1) if z] for i in q]):
                checks+=1
                if all(sum(int(J[r,i])*a for i,a in zip(q,v))==0 for r in range(J.shape[0])):legal.add((q,v))
    return support,legal,checks

def gen(rng,shape,size,mode):
    if shape=='triangles':
        m=3*size;edges=[(3*g+i,3*g+j) for g in range(size) for i,j in ((0,1),(0,2),(1,2))];copies=2
    elif shape=='path':
        m=size;edges=[(j,j+1) for j in range(m-1)];copies=2
    elif shape=='clique':
        m=size;edges=list(itertools.combinations(range(m),2));copies=3
    else:
        m=size;edges=list(itertools.combinations(range(m),2));copies=6
    cols=[]
    def add(q):
        z=[0]*m
        for i,w in q:z[i]=int(w)
        cols.append(z)
    p=rng.integers(1,5,m)
    for i in range(m):
        add([(i,1)]);add([(i,int(rng.integers(1,5)))])
    for i,j in edges:
        for k in range(copies):
            if mode=='coherent' or shape=='repeated' and k<4:
                a,b=int(p[i]*(1+k%2)),int(-p[j]*(1+k%2))
            elif mode=='positive':a,b=map(int,rng.integers(1,5,2))
            else:a,b=map(int,rng.integers(1,5,2)*rng.choice([-1,1],2))
            add([(i,a),(j,b)])
    add([]);add([])
    return np.array(cols,dtype=np.int64).T

def matched(moves,n,A,r,seed):
    # Hash-based canonical priority; no policy-specific ordering or extra score calls.
    def key(z):return hashlib.sha256((str(seed)+repr(z)).encode()).digest()
    selected=sorted(moves,key=lambda z:(key(z),z))[:64]
    X=np.zeros((len(selected),n),dtype=np.int64)
    for i,(q,v) in enumerate(selected):X[i,list(q)]=v
    y=r+X@A.T;e=np.sum(y*y,axis=1)
    return selected,e,X

def main():
    exact=dict(fixtures=0,checks=0,supports=0,legal=0)
    for mode,seed in itertools.product(['coherent','positive','random'],range(8)):
        rng=np.random.default_rng(500+seed+100*['coherent','positive','random'].index(mode));J=gen(rng,'triangles',1,mode);x=rng.integers(-1,2,J.shape[1])
        c,_=generate(J,'indexed');S,M,k=oracle(J,x,3);assert set(c)==S and set(legal_moves(c,x))==M
        exact['fixtures']+=1;exact['checks']+=k;exact['supports']+=len(S);exact['legal']+=len(M)
    rec=[]
    cases=[('triangles',2),('triangles',6),('triangles',12),('path',12),('path',24),('clique',4),('clique',6),('clique',8),('repeated',4),('repeated',5)]
    for (shape,size),mode,seed in itertools.product(cases,['coherent','positive','random'],range(2)):
        rng=np.random.default_rng(20261224+1000*cases.index((shape,size))+100*['coherent','positive','random'].index(mode)+seed);J=gen(rng,shape,size,mode);m,n=J.shape;x=rng.integers(-1,2,n);A=rng.integers(-3,4,(16,n));r=rng.integers(-10,11,16)
        row=dict(shape=shape,size=size,mode=mode,seed=seed,m=m,n=n,policy={})
        for method in ['generic','support','indexed']:
            times=[];mt=[];st=[];total=[]
            for _ in range(2):
                t=time.perf_counter_ns();c,counts=generate(J,method);times.append((time.perf_counter_ns()-t)/1e6)
                t=time.perf_counter_ns();moves=legal_moves(c,x);mt.append((time.perf_counter_ns()-t)/1e6)
                t=time.perf_counter_ns();sel,e,X=matched(moves,n,A,r,seed);st.append((time.perf_counter_ns()-t)/1e6)
                total.append(times[-1]+mt[-1]+st[-1])
            if method=='generic':gold=c;goldmoves=moves;goldsel=sel;golde=e
            else:assert c==gold and moves==goldmoves and sel==goldsel and np.array_equal(e,golde)
            assert np.all(X@J.T==0) and np.all(np.abs(X+x)<=3)
            G=A.T@A;g=A.T@r
            assert np.array_equal(e,int(r@r)+2*(X@g)+np.sum((X@G)*X,axis=1))
            row['policy'][method]=dict(gen_ms=float(np.median(times)),move_ms=float(np.median(mt)),select_score_ms=float(np.median(st)),total_ms=float(np.median(total)),**dict(counts))
        row.update(circuits=len(gold),triple_circuits=sum(len(q)==3 for q in gold),moves=len(goldmoves),matched=len(goldsel),min_score=int(golde.min()))
        rec.append(row)
    methods=['generic','support','indexed']
    S=dict(independent=exact,fixtures=len(rec),circuits=sum(x['circuits'] for x in rec),triple_circuits=sum(x['triple_circuits'] for x in rec),legal_moves=sum(x['moves'] for x in rec),matched_scores_per_policy=sum(x['matched'] for x in rec),all_policies_exact=len(rec)*3,totals={m:{k:sum(x['policy'][m].get(k,0) for x in rec) for k in ['raw_triples','minor_calls','slope_triples','gain_lookups','fixed_gain_lookups','adaptive_route_0','adaptive_route_1','adaptive_route_2']} for m in methods},indexed_faster_generic=sum(x['policy']['indexed']['gen_ms']<x['policy']['generic']['gen_ms'] for x in rec),indexed_faster_support=sum(x['policy']['indexed']['gen_ms']<x['policy']['support']['gen_ms'] for x in rec),indexed_total_faster_generic=sum(x['policy']['indexed']['total_ms']<x['policy']['generic']['total_ms'] for x in rec),indexed_total_faster_support=sum(x['policy']['indexed']['total_ms']<x['policy']['support']['total_ms'] for x in rec),groups=[])
    for shape,size in cases:
        a=[x for x in rec if x['shape']==shape and x['size']==size]
        S['groups'].append(dict(shape=shape,size=size,columns=a[0]['n'],median_circuits=float(np.median([x['circuits'] for x in a])),matched=sum(x['matched'] for x in a),**{m:{k:float(np.median([x['policy'][m][k] for x in a])) for k in ['gen_ms','move_ms','select_score_ms','total_ms']} for m in methods}))
    print(json.dumps(S,indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "independent": {
    "fixtures": 24,
    "checks": 182052,
    "supports": 972,
    "legal": 1401
  },
  "fixtures": 60,
  "circuits": 33441,
  "triple_circuits": 31132,
  "legal_moves": 65007,
  "matched_scores_per_policy": 3840,
  "all_policies_exact": 180,
  "totals": {
    "generic": {
      "raw_triples": 6107910,
      "minor_calls": 56166,
      "slope_triples": 0,
      "gain_lookups": 0,
      "fixed_gain_lookups": 0,
      "adaptive_route_0": 0,
      "adaptive_route_1": 0,
      "adaptive_route_2": 0
    },
    "support": {
      "raw_triples": 65154,
      "minor_calls": 56166,
      "slope_triples": 0,
      "gain_lookups": 0,
      "fixed_gain_lookups": 0,
      "adaptive_route_0": 0,
      "adaptive_route_1": 0,
      "adaptive_route_2": 0
    },
    "indexed": {
      "raw_triples": 0,
      "minor_calls": 31132,
      "slope_triples": 3942,
      "gain_lookups": 3115,
      "fixed_gain_lookups": 3389,
      "adaptive_route_0": 581,
      "adaptive_route_1": 79,
      "adaptive_route_2": 24
    }
  },
  "indexed_faster_generic": 60,
  "indexed_faster_support": 53,
  "indexed_total_faster_generic": 60,
  "indexed_total_faster_support": 51,
  "groups": [
    {
      "shape": "triangles",
      "size": 2,
      "columns": 26,
      "median_circuits": 79.0,
      "matched": 384,
      "generic": {
        "gen_ms": 7.6007995,
        "move_ms": 0.52147975,
        "select_score_ms": 0.5420005,
        "total_ms": 8.725038249999999
      },
      "support": {
        "gen_ms": 0.97534225,
        "move_ms": 0.52652725,
        "select_score_ms": 0.5013242499999999,
        "total_ms": 2.0545885
      },
      "indexed": {
        "gen_ms": 0.9135592499999999,
        "move_ms": 0.479391,
        "select_score_ms": 0.581019,
        "total_ms": 2.0761657500000004
      }
    },
    {
      "shape": "triangles",
      "size": 6,
      "columns": 74,
      "median_circuits": 231.5,
      "matched": 384,
      "generic": {
        "gen_ms": 158.5046605,
        "move_ms": 1.52083825,
        "select_score_ms": 1.092138,
        "total_ms": 161.043625
      },
      "support": {
        "gen_ms": 2.9688915,
        "move_ms": 1.54793875,
        "select_score_ms": 0.9707410000000001,
        "total_ms": 5.4927935
      },
      "indexed": {
        "gen_ms": 2.5045775,
        "move_ms": 1.48855725,
        "select_score_ms": 0.99925325,
        "total_ms": 4.9432244999999995
      }
    },
    {
      "shape": "triangles",
      "size": 12,
      "columns": 146,
      "median_circuits": 458.0,
      "matched": 384,
      "generic": {
        "gen_ms": 1097.15320625,
        "move_ms": 3.13738275,
        "select_score_ms": 1.9307575,
        "total_ms": 1102.1595335000002
      },
      "support": {
        "gen_ms": 6.51802925,
        "move_ms": 2.7377917500000004,
        "select_score_ms": 1.48520925,
        "total_ms": 10.754630500000001
      },
      "indexed": {
        "gen_ms": 4.955268,
        "move_ms": 2.592679,
        "select_score_ms": 1.341601,
        "total_ms": 8.972992999999999
      }
    },
    {
      "shape": "path",
      "size": 12,
      "columns": 48,
      "median_circuits": 143.0,
      "matched": 384,
      "generic": {
        "gen_ms": 36.80895625,
        "move_ms": 0.82863425,
        "select_score_ms": 0.71661075,
        "total_ms": 38.42808
      },
      "support": {
        "gen_ms": 1.43071975,
        "move_ms": 0.7687492499999999,
        "select_score_ms": 0.572589,
        "total_ms": 2.81912125
      },
      "indexed": {
        "gen_ms": 1.22678325,
        "move_ms": 0.8265935,
        "select_score_ms": 0.55659025,
        "total_ms": 2.597423
      }
    },
    {
      "shape": "path",
      "size": 24,
      "columns": 96,
      "median_circuits": 290.0,
      "matched": 384,
      "generic": {
        "gen_ms": 318.21832025000003,
        "move_ms": 1.8038137499999998,
        "select_score_ms": 1.1333525,
        "total_ms": 320.977486
      },
      "support": {
        "gen_ms": 3.2668445,
        "move_ms": 1.5225305,
        "select_score_ms": 0.9631945,
        "total_ms": 5.739207
      },
      "indexed": {
        "gen_ms": 2.8719135,
        "move_ms": 1.6671729999999998,
        "select_score_ms": 1.24501825,
        "total_ms": 5.542892
      }
    },
    {
      "shape": "clique",
      "size": 4,
      "columns": 28,
      "median_circuits": 153.5,
      "matched": 384,
      "generic": {
        "gen_ms": 9.55078475,
        "move_ms": 0.9505174999999999,
        "select_score_ms": 0.73040175,
        "total_ms": 11.2623675
      },
      "support": {
        "gen_ms": 2.10276875,
        "move_ms": 0.9363312500000001,
        "select_score_ms": 0.6701757500000001,
        "total_ms": 3.70927575
      },
      "indexed": {
        "gen_ms": 1.3500592500000002,
        "move_ms": 0.94866975,
        "select_score_ms": 0.65768475,
        "total_ms": 2.87560675
      }
    },
    {
      "shape": "clique",
      "size": 6,
      "columns": 59,
      "median_circuits": 387.0,
      "matched": 384,
      "generic": {
        "gen_ms": 75.25883125,
        "move_ms": 2.3192095,
        "select_score_ms": 1.32722175,
        "total_ms": 79.45430125
      },
      "support": {
        "gen_ms": 6.84745,
        "move_ms": 2.58347425,
        "select_score_ms": 1.22810025,
        "total_ms": 11.18602975
      },
      "indexed": {
        "gen_ms": 4.21758025,
        "move_ms": 2.38995575,
        "select_score_ms": 1.3607575,
        "total_ms": 7.9682935
      }
    },
    {
      "shape": "clique",
      "size": 8,
      "columns": 102,
      "median_circuits": 748.5,
      "matched": 384,
      "generic": {
        "gen_ms": 366.72710075,
        "move_ms": 5.1065595,
        "select_score_ms": 5.24798,
        "total_ms": 379.82221275
      },
      "support": {
        "gen_ms": 15.69489175,
        "move_ms": 5.58590875,
        "select_score_ms": 2.6503695,
        "total_ms": 28.639254750000003
      },
      "indexed": {
        "gen_ms": 11.07179625,
        "move_ms": 5.055371,
        "select_score_ms": 2.52180125,
        "total_ms": 20.45678075
      }
    },
    {
      "shape": "repeated",
      "size": 4,
      "columns": 46,
      "median_circuits": 687.5,
      "matched": 384,
      "generic": {
        "gen_ms": 49.745420249999995,
        "move_ms": 5.3544687500000006,
        "select_score_ms": 2.99279075,
        "total_ms": 59.165556
      },
      "support": {
        "gen_ms": 10.56562175,
        "move_ms": 5.99483925,
        "select_score_ms": 3.5832787500000003,
        "total_ms": 22.376409
      },
      "indexed": {
        "gen_ms": 6.06084875,
        "move_ms": 8.50877975,
        "select_score_ms": 5.21622775,
        "total_ms": 19.816254750000002
      }
    },
    {
      "shape": "repeated",
      "size": 5,
      "columns": 72,
      "median_circuits": 1398.5,
      "matched": 384,
      "generic": {
        "gen_ms": 160.27143175,
        "move_ms": 12.488917749999999,
        "select_score_ms": 6.8774175,
        "total_ms": 186.47962775000002
      },
      "support": {
        "gen_ms": 21.42844575,
        "move_ms": 16.2717065,
        "select_score_ms": 8.26609375,
        "total_ms": 44.791471
      },
      "indexed": {
        "gen_ms": 11.34365175,
        "move_ms": 11.90602625,
        "select_score_ms": 5.769826,
        "total_ms": 29.370424
      }
    }
  ]
}
~~~


---

## Source: [r8-positive37-one-zero-six-midpoint-two-pairs-exclusion.md](r8-positive37-one-zero-six-midpoint-two-pairs-exclusion.md)

Source blob: `1de3da2ccf2630c39aa406424edb7fedfa323a29`.

# Exclusion of two opposite singular pairs and two nonsingular midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local feature relation and affine-plane obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the signed defects of a hypothetical one-zero positive R8 representation, suppose exactly six defects have valuation e/2, e=v(7). The case of two singular midpoint nodes of each opposite residue sign and two nonsingular midpoint nodes is impossible. Combined with the preceding six-midpoint restrictions, only the singular sign-count patterns (2,4) and (3,3), with all six midpoint nodes singular, remain, up to sign exchange. This is a partial local exclusion; the lower bound remains six midpoint defects and unrestricted positive rank 37 remains open.

## 1. Local setup and repeated pole pairs

Use the previous six-midpoint residue-restriction paper's setup and exact feature equations. There are zero low, six middle and thirty high nodes. Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1). Work in the residue field k of an appropriate finite local extension, of characteristic seven. The ordinary Gram is integral and the high residue span has rank seven, permitting integral coordinates with metric B (chosen using a unit seven-by-seven high principal Gram minor). We use capital letters for residue coordinate vectors, all of unit norm. The feature vectors z(x)=(x,x⊗x) have the block-diagonal pairing M_0 satisfying exactly

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

Its reduced value on unit features is P(c)/2, where P(c)=2c²+2c−1. Thus middle pairings satisfy P(c_ij)=−2u_i u_j, where u_i is the residue of t_i, and every distinct pair involving a high node has c=(-1±eta)/2, eta²=3. The thirty high features span a nondegenerate subspace (Gram 5I) of the nondegenerate 35-dimensional feature space. The middle features lie in its five-dimensional orthogonal complement. The exact scalar, linear and quadratic mass and defect-weighted moments are as in the preceding paper.

Label the singular sign groups by residues +u and −u where u²=2. Each has two nodes, whose coordinate residues coincide by integral separate scalar and vector pole sums. Name these repeated vectors A and B, respectively. They are distinct since their feature norm is 5 but cross pairing is 2. Name the nonsingular residue coordinate vectors C,D, with defect residues k_0 u and l_0 u where k_0,l_0!=0,±1. Their b residues are W_k=1/[2(k_0²−1)], W_l=1/[2(l_0²−1)].

The singular scalar aggregates B_A,B_B are integral. Since the high mass residue is 30/5=6, and the opposite-sign pole correction terms cancel in the defect sum (two of each), their scalar residues satisfy

    B_A+B_B=1−W_k−W_l,
    B_A−B_B=−k_0 W_k−l_0 W_l.

For each singular pair define tangent features w_A,w_B using the integral feature difference b_1(z(x_1)−z(x_2)) reduced at the place. This is integral because the pair scalar and vector sums are integral and the quadratic difference factors. Their linear components d_A,d_B are tangent (<A,d_A>=<B,d_B>=0) and quadratic components A⊗d_A+d_A⊗A and B⊗d_B+d_B⊗B. Their pairings with high features vanish since b_1(t_1−t_2) reduces to the reciprocal of the pair's residue ±u, and high t_i have positive valuation. Thus these tangents also lie in the five-dimensional complement.

## 2. Exact dependence in the five-dimensional feature complement

The exact feature pairing gives the tangent norms as −B_A−1/u² and −B_B−1/u². Using the scalar sums and u²=2, they equal

    n_A=6+2/(k_0−1)+2/(l_0−1),
    n_B=6−2/(k_0+1)−2/(l_0+1).

Own-group tangent pairings with z_A,z_B are zero, opposite-group pairings one, and tangent cross pairing 4. This follows from the exact differences of M_0 and the residues b_1/b_2=−1 and b_1(t_1−t_2)=1/(±u). Their pairings with z_C,z_D are −k_0,−l_0 for w_A and k_0,l_0 for w_B. In the order z_A,z_B,w_A,w_B,z_C,z_D the six-feature Gram is therefore

    [[5,2,0,1,-2k_0,-2l_0],
     [2,5,1,0,2k_0,2l_0],
     [0,1,n_A,4,-k_0,-l_0],
     [1,0,4,n_B,k_0,l_0],
     [-2k_0,2k_0,-k_0,k_0,5,-2k_0*l_0],
     [-2l_0,2l_0,-l_0,l_0,-2k_0*l_0,5]].

These features belong to a nondegenerate five-dimensional complement. Its principal minor omitting z_C is nonzero: after clearing the two tangent-row denominators (k_0−1)(l_0−1) and (k_0+1)(l_0+1), this minor is 2 k_0²(l_0²−1)², a nonzero quantity for all allowed specializations. Thus the other five features form a basis of the complement. The exact dependence expressing z_C against them can be written

    a z_A + b z_B + gamma(w_A−w_B) + z_C + f z_D=0,
    a=−(k_0+1)(3k_0 l_0−2k_0−2l_0+1)/(2 k_0(l_0−1)),
    b=(k_0−1)(3k_0 l_0+2k_0+2l_0+1)/(2 k_0(l_0+1)),
    gamma=−3(k_0²−1)/(2 k_0),
    f=l_0(k_0²−1)/(k_0(l_0²−1)).

These formulas are verified below symbolically over F_7(k_0,l_0) by polynomial clearing, not by specializing to numerical residues. All denominators are nonzero by hypothesis, and f,gamma!=0. The verified dependence follows from the pairing equations and the other five features' nondegenerate span. Contract its quadratic coordinates with the norm functional: the norm of every residue coordinate vector is one, while the tangent trace is zero. Therefore a+b+1+f=0, also verified polynomially.

## 3. Four distinct unit vectors lie in one affine plane

Let V=A−B, T=C−B and U=D−B. The linear part of the feature dependence gives

    a V + gamma(d_A−d_B) + T+f U=0.

Using a+b+1+f=0, expand its quadratic part about B and cancel the common linear terms via this identity. The result is

    a V⊗V+gamma(V⊗d_A+d_A⊗V)+T⊗T+f U⊗U=0.

Passing to the quotient of the seven-dimensional residue coordinate space by the nonzero vector V gives T_bar⊗T_bar+f U_bar⊗U_bar=0. Since f!=0, T_bar and U_bar are proportional (if independent, the left has rank two). Hence A,B,C,D lie in an affine space of dimension at most two.

They are four distinct points. A and B are distinct as above. If C or D coincided with either A or B, their inner product one would imply their product of u residues equals 2, forcing k_0 or l_0 to be ±1, impossible. If C=D, comparison of their pairings with A gives k_0=l_0, while mutual inner product one gives k_0*l_0=1, the same contradiction. Furthermore no three of these four unit vectors are collinear: if three distinct unit vectors lie on an affine line, the norm polynomial on that line equals one identically and all their mutual inner products equal one. The corresponding three pair products u_i u_j would all equal 2, forcing every one of their u residues to have square 2. Every triple contains at least one nonsingular node, which contradicts this consequence. Thus the four distinct points lie in exactly one affine plane, with no three collinear.

## 4. Parallel pairings, parallelograms and high-span contradiction

For every high residue coordinate vector x, its four inner products with A,B,C,D are among the two nonzero values (-1±eta)/2. If they are not all equal, the affine functional <x,·> is nonconstant on the middle affine plane, and the two value levels are parallel affine lines. Since no three middle points are collinear, these levels split the four nodes into two pairs. Hence this sign pattern must correspond to a partition of the four points into two pairs whose joining lines are parallel.

At most one such pair partition is possible for our four points. Indeed if two distinct partitions have parallel joining lines, use affine coordinates on the plane starting from three noncollinear points. The two parallelism equations force the fourth point to complete a parallelogram (for example, if AB is parallel CD and AC parallel BD, set A=0,B=e_1,C=e_2, obtaining D=e_1+e_2; the other pairings give a relabeling). In any parallelogram of unit vectors under the residue metric, write opposite pairs as O±p and O±q. Unit norms imply <O,p>=<O,q>=0 and p²=q². Consequently each pair of opposite edges has equal inner product and the two diagonal inner products are equal. For each of the three partitions into two unordered pairs, the two associated inner products are therefore equal. Applying the residue equation P(c_ij)=−2u_i u_j yields equality of their defect products. In particular AB versus CD gives k_0 l_0=−1, and AC versus BD gives k_0=−l_0. Together these imply k_0²=1, impossible for a nonsingular node. Thus there cannot be two parallel pair partitions.

Let L be the linear map sending any residue vector x to the four pairings (<x,A>,<x,B>,<x,C>,<x,D>). Its image rank equals the linear span dimension of the four vectors because the residue metric is nondegenerate. Their affine span is a plane, so the rank is either two or three. As the high vectors span the full seven-dimensional coordinate space, their images must span the image of L.

If the rank is three, there is at most one permitted nonconstant partition sign vector p in {±1}^4, up to overall sign. All constant-pattern images are multiples of the all-ones vector E, and all nonconstant ones equal −E/2±eta*p/2. They span a space of dimension at most two. This contradicts rank three.

If the rank is two, the middle affine plane equals its linear span and contains zero. Then E is not in the image of L: an affine combination of A,B,C,D equal to zero has coefficients of sum one; paired with a hypothetical preimage of E it would give 0=1. Thus constant-pattern images, all nonzero multiples of E, cannot occur. If a nonconstant pair partition exists, its two opposite sign images cannot both occur, because their sum is −E. There is at most one such partition, so the high images span dimension at most one, contradicting rank two. If no partition exists the contradiction is immediate. This completes the local exclusion.

## 5. Exact reproduction and scope

The proof rests on an exact rational-polynomial relation and affine geometry over the residue field, not on a finite enumeration of real directions or a numerical rank conjecture. The verifier below checks the relation, principal minor and norm constants symbolically using polynomial clearing over F_7. Factors in the allowed denominators are invertible over every residue extension in question. The result excludes (2,2,2) among the exactly-six-midpoint configurations, leaving (2,4,0) and (3,3,0) as singular-sign/non-singular count triples from the previous restrictions; neither remaining case is decided here.

```python
from fractions import Fraction as F
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

k,l=S.symbols('k l');ak=6+2/(k-1)+2/(l-1);bl=6-2/(k+1)-2/(l+1)
M=S.Matrix([[5,2,0,1,-2*k,-2*l],[2,5,1,0,2*k,2*l],
            [0,1,ak,4,-k,-l],[1,0,4,bl,k,l],
            [-2*k,2*k,-k,k,5,-2*k*l],[-2*l,2*l,-l,l,-2*k*l,5]])
D=S.diag(1,1,(k-1)*(l-1),(k+1)*(l+1),1,1)
Q=(D*M).applyfunc(S.cancel)
def zero7(x):
    n,d=S.fraction(S.cancel(x))
    assert any(mod7(F(c)) for c in S.Poly(d,k,l).coeffs())
    return all(mod7(F(c))==0 for c in S.Poly(n,k,l).coeffs())
assert zero7(Q.minor_submatrix(4,4).det(method='domain-ge')-2*k*k*(l*l-1)**2)
a=-(k+1)*(3*k*l-2*k-2*l+1)/(2*k*(l-1))
b=(k-1)*(3*k*l+2*k+2*l+1)/(2*k*(l+1))
g=-3*(k*k-1)/(2*k);f=l*(k*k-1)/(k*(l*l-1))
assert all(zero7(x) for x in Q*S.Matrix([a,b,g,-g,1,f]))
assert zero7(a+b+1+f)
assert {i*i%7 for i in range(7)}=={0,1,2,4}
print('Cleared principal minor:',2*k*k*(l*l-1)**2)
print('Symbolic null relation and trace sum passed over GF(7)(k,l).')
print('Two opposite singular pairs plus two nonsingular midpoints excluded.')

```

Exact output:

```text
Cleared principal minor: 2*k**2*(l**2 - 1)**2
Symbolic null relation and trace sum passed over GF(7)(k,l).
Two opposite singular pairs plus two nonsingular midpoints excluded.
```


---

## Source: [r8-positive37-one-zero-seven-midpoint-valuations.md](r8-positive37-one-zero-seven-midpoint-valuations.md)

Source blob: `407c3f861a6b8a88bbff2a815a3e8abf08988b1a`.

# At least seven midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field pole cancellation and residue geometry; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint necessary condition](r8-positive37-one-zero-six-midpoint-valuations.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md) · [Two opposite pairs plus two nonsingular midpoints exclusion](r8-positive37-one-zero-six-midpoint-two-pairs-exclusion.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, then at every place v above 7, with e=v(7) in integer normalization, at least seven defects have valuation exactly e/2. This advances the proved lower bound from six, by excluding the remaining two all-singular six-midpoint cases. It makes no sign-balance assumption and does not resolve unrestricted positive rank 37.

## 1. Setup and previously proved reductions

Use the preceding papers' one-zero reduction and local notation. The 36 defects rho_i are nonzero; the ordinary Gram G of unit vectors in dimension seven has rank at most seven, diagonal one and distinct entries

    G_ij = (-7 ± sqrt(14(35−9rho_i rho_j)))/63.

Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1), where alpha_i=(35+rho_i²)^(-1). Work in a finite extension of the local field containing all required radicals, with residue field k of characteristic seven. Node types low, middle, high correspond to negative, zero, positive valuation of t_i. A middle node of residue u_i is singular when u_i²=2, so b_i has negative valuation. The scalar, vector and quadratic mass and defect identities established in the earlier papers include

    sum b_i=7,   sum t_i b_i=0,
    sum b_i x_i=0,   sum t_i b_i x_i=0,
    sum b_i x_i⊗x_i=B^(-1),   sum t_i b_i x_i⊗x_i=0,

in integral coordinates with unit metric B when the high residue span has rank seven and there are no low nodes.

The prior six-midpoint theorem excludes fewer than six midpoint nodes. For exactly six midpoint nodes, the two subsequent linked papers prove that there must be zero low and thirty high nodes, high rank seven, and that the only remaining middle count patterns are (2,4) or (3,3) opposite-sign singular nodes, with all six middle nodes singular. In particular all six t_i residues are either u or −u, where u²=2, and each sign occurs at least twice. We exclude precisely these last two cases.

As in the preceding reductions, choose seven high nodes with a unit principal Gram minor B and express all vectors in that basis. Their coordinate entries are integral, and their residue high span is the full seven-dimensional coordinate space. Let z(x)=(x,x⊗x) be the 35-dimensional linear-plus-quadratic feature. Its block-diagonal pairing M_0 has exact Gram

    M_0(z(x_i),z(x_j))=[i=j]/b_i−t_i t_j.

Its residue pairing is nondegenerate (the quadratic trace perturbation is square-zero in ambient coordinate dimension seven, as proved in the six-midpoint paper). The 30 high residue features are pairwise orthogonal of norm 5, leaving a nondegenerate orthogonal complement of dimension five which contains every middle feature. For any distinct pair involving a high node the ordinary residue inner product is one of (-1±eta)/2, eta²=3. Since 3 is nonsquare in F_7, eta does not belong to its prime field.

Choose t_0²=−5 with residue u. All middle nodes partition into the two singular groups of residue epsilon*u, epsilon=±1. The exact identity

    t_i b_i=epsilon*t_0 b_i+1/(t_i+epsilon*t_0)

has integral correction of residue 1/(2epsilon*u). Applying the scalar, linear and quadratic mass and defect moment identities shows that each singular sign group's separate aggregates of b_i, b_i x_i and b_i x_i⊗x_i are integral: their sum is integral and their difference times the unit t_0 is integral, hence both are integral. In particular solving the two scalar residue equations shows that the two sign-group scalar aggregate residues B_+,B_- lie in the prime field F_7. Explicitly, if the group sizes are n_+,n_-, then

    B_++B_-=−30/5,
    B_+−B_-=−(n_+−n_-)/(2u²)=−(n_+−n_-)/4.

These equations have prime-field right sides and 2 is invertible.

## 2. Exact cancellation of the pairing correction for high rows

Fix a high node j, so v(t_j)>0. For any singular residue sign epsilon*u and any ordinary pairing sign with this high node, choose in a finite field extension a root R_0 of

    R_0²=10−18 t_j epsilon*t_0,

whose residue is the desired eta or −eta. This choice is possible: the expression is a unit of residue 3 and its two roots have opposite nonzero residues. For each singular node i in that sign subgroup, put R_i=9G_ji+1. From the Gram equation,

    R_i²=10−18 t_j t_i.

If R_i has the selected residue R_0, then R_i+R_0 is a unit (their equal nonzero residues sum to twice that residue). Likewise t_i+epsilon*t_0 is a unit. Consequently the following identity is exact:

    b_i(R_i−R_0)
      =−18 t_j b_i(t_i−epsilon*t_0)/(R_i+R_0)
      =−18 t_j/[(t_i+epsilon*t_0)(R_i+R_0)].

The right side has strictly positive valuation. It follows that

    b_i G_ji = ((R_0−1)/9)b_i + a term of strictly positive valuation.

This applies termwise even when b_i has negative valuation. For any subset of a given singular residue sign sharing the same high pairing sign, its weighted pairing sum differs from c_0 times its scalar pole aggregate by a sum of positive-valuation terms, where c_0=(R_0−1)/9 is integral and reduces to (-1±eta)/2. In particular if its scalar aggregate is integral, its reduced weighted pairing is the product of that aggregate residue with the common reduced pairing. This is an exact local cancellation, not a linearization or assumption about pole orders.

### High-row mass contradiction when all relevant coefficients are prime-field

The exact vector identity sum b_i x_i=0 gives sum_i b_i G_ji=0 on every high row. High coefficients reduce to q=1/5, and their diagonal ordinary pairing is one, with all other pairings of the stated two values. Suppose the singular nodes on the row can be grouped into integral scalar aggregates whose residues are in F_7, each sharing one pairing sign (or can be merged into such aggregates when several have the same pairing). By Section 2 the reduced row equation has the form

    0 = q [1−(h−1)/2 + a eta/2] + sum_g B_g[-1/2+s_g eta/2],

where h=30, a is an integer sign difference, s_g=±1, and B_g are prime-field aggregate residues. The scalar mass equation gives sum_g B_g=−q h. The coefficient of 1 in the displayed row is therefore

    q(1−(h−1)/2)+q h/2=3q/2=3/10=1 in F_7.

All remaining terms are in F_7 times eta. Since 1 and eta are linearly independent over F_7, this is impossible.

## 3. Three singular nodes of each residue sign

Each size-three sign group consists of three coinciding residue coordinate vectors, as shown in the linked six-midpoint residue-restrictions paper. For clarity, the separate scalar, linear and quadratic pole aggregates are integral. Three distinct unit features are linearly independent (if a minimal three-term dependence existed, its coordinate row space would be totally isotropic for a nonsingular diagonal form on a three-dimensional space, hence rank at most one, allowing at most two proportional unit coordinate vectors). Therefore three distinct residues would force the individual pole coefficients integral. If exactly two coordinate residues coincide at A and the third is B, divide the integral scalar, vector and quadratic group sums by the singleton pole b_3; their reductions vanish. As in the earlier proof, (b_1+b_2)/b_3 reduces to −1, the scaled coordinate difference reduces to A−B, and the quadratic identity yields (A−B)⊗(A−B)=0, forcing A=B. Thus all three coincide.

Each sign group therefore shares a single pairing sign with any high row. Its scalar aggregate is integral with prime-field residue by Section 1 (here both residues are 4). The high-row contradiction of Section 2 applies immediately, excluding the (3,3) pattern.

## 4. The sign-group geometry in the two-plus-four case

The size-two sign group has coinciding coordinate residues by its integral scalar and vector sums: its two pole coefficients have equal negative valuation, and the vector equation makes b_1(x_1−x_2) integral, forcing the difference's residue zero. We show the size-four sign group has at most two distinct coordinate residues.

Normalize the six singular residue features by their signed t_i residues, writing y_i=z(X_i)/u_i in the nondegenerate five-dimensional high complement. Their pairings are all −1, including the diagonal: indeed 1/b_i vanishes in residue and M_0(z_i,z_j)=−u_i u_j. Fix any one y_0. Its norm is nonzero. The difference space D=span{y_i−y_0} is totally isotropic and perpendicular to y_0, because all normalized pairings are equal. Within the high complement, y_0^perp is a nondegenerate four-dimensional space. Thus dim D<=2 by the dimension bound for a totally isotropic subspace. All y_i lie in y_0+D.

Let tau denote the linear functional which contracts the quadratic feature component with the unit-norm metric. Then tau(y_i)=1/u_i, and the two distinct values ±1/u occur. The restriction of tau to D is nonzero. Each fixed-sign intersection of the affine space y_0+D with a tau level has dimension at most one. Three distinct y_i in any such sign group would therefore be linearly dependent. Upon their common scaling by u_i this would give three dependent distinct unit features z(X_i), impossible by the preceding independence fact. Each sign group has at most two distinct residue coordinate vectors.

If the size-four group's residue coordinate vectors all coincide, both groups share a single pairing sign on every high row; their scalar aggregate residues are prime-field, and Section 2 already contradicts the row mass.

Otherwise denote its two distinct residue coordinate vectors A and B. Some high vector must pair differently with A and B, because the high vectors span all seven coordinate dimensions. For this row the two possibilities (-1±eta)/2 are therefore distinct, corresponding to the two geometry classes within the size-four sign group. Let M_A,M_B denote their scalar pole aggregates (over the actual nodes with corresponding coordinate residues). The sum M_A+M_B is integral by sign-group integrality. The size-two group shares one pairing sign and has integral aggregate. All high coefficients are integral. Section 2's exact correction identity, applied separately to the two distinct geometry classes, shows that c_A M_A+c_B M_B is integral, where c_A,c_B are integral units with distinct residues. Their difference is a unit because its residue is ±eta!=0. Together the two integral linear combinations imply each of M_A and M_B is integral: subtract c_B(M_A+M_B), then divide by c_A−c_B. Neither class can contain just one node of negative-valuation coefficient; hence the classes each have two nodes.

Let mu,nu be the residues of M_A,M_B. They are independent of which high row is used, since the geometry classes are fixed and these are now established integral aggregates. Their sum is the scalar residue of the size-four sign group and belongs to F_7. For any high row on which the pairings with A and B coincide, the two geometry-class aggregates can be merged into a single prime-field coefficient with common pairing sign. The size-two sign aggregate also has prime-field residue, so Section 2 again gives the impossible constant-term mismatch. Therefore for every high vector x its pairings with A and B have opposite signs. This gives the affine equation

    <x,A+B>=−1

for all thirty high residue vectors. For each of seven independent linear coordinate functionals q, the polynomial q(x)(<x,A+B>+1) vanishes at them. These are seven independent linear constraints on their linear-plus-quadratic feature vectors, because the linear parts q are independent. This forces their feature span to have dimension at most 35−7=28, contradicting the thirty mutually orthogonal nonzero high features. Thus (2,4) is also impossible.

Together with the previously proved exclusions, this rules out all exactly-six-midpoint configurations and raises the lower bound to seven at every place above seven. No condition of sign balance was used.

## 5. Scope and exact reproduction

The important high-row identity above uses only local valuations and the existing Gram formula; it avoids any truncation of a pole expansion. The prime-field residue obstruction is valid in arbitrary residue extensions. The following exact arithmetic check records the scalar residues for the two cases, the nonzero row mismatch and the dimension counts. The cancellation and affine-geometry arguments themselves are symbolic.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert mod7(F(3,10))==1
q=F(1,5);h=30
rows=[]
for plus,minus in ((3,3),(2,4)):
    total=-h*q
    diff=-F(plus-minus,4)
    bp,bm=(total+diff)/2,(total-diff)/2
    assert mod7(q*h+bp+bm)==0
    rows.append((plus,minus,mod7(bp),mod7(bm)))
assert rows==[(3,3,4,4),(2,4,6,2)]
assert 35-30==5 and (5-1)//2==2 and 35-7==28<30
# In the high-row equation all common-sign group residues lie in F_7.
# Eliminate their sum using the scalar mass identity.
assert mod7(q*(1-F(h-1,2))+q*h/2)==1
for row in rows:print('Singular counts and aggregate residues:',row)
print('High-row mismatch: 1 in F_7; eta is not in F_7.')
print('Normalized singular difference dimension at most 2; affine high span at most 28.')
print('Both remaining six-midpoint cases excluded.')

```

Exact output:

```text
Singular counts and aggregate residues: (3, 3, 4, 4)
Singular counts and aggregate residues: (2, 4, 6, 2)
High-row mismatch: 1 in F_7; eta is not in F_7.
Normalized singular difference dimension at most 2; affine high span at most 28.
Both remaining six-midpoint cases excluded.
```


---

## Source: [r8-positive37-one-zero-eight-midpoint-valuations.md](r8-positive37-one-zero-eight-midpoint-valuations.md)

Source blob: `a1840f8fc1e5870d03ced33cfb63747ccf8d23ad`.

# At least eight midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact isotropic feature rank, local pole separation and residue affine-hyperplane obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md) · [Seven-midpoint necessary condition](r8-positive37-one-zero-seven-midpoint-valuations.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, then at every place v above 7, with e=v(7) in integer normalization, at least eight defects have valuation exactly e/2. This excludes exactly seven midpoint nodes and advances the proved lower bound from seven. The statement has no sign-balance hypothesis and does not decide unrestricted positive rank 37.

## 1. Local setup and a stronger low-block rank bound

Use the established one-zero reduction and previous papers' notation. There are 36 unit vectors with Gram G (rank at most seven), signed defects rho_i and weights alpha_i=(35+rho_i²)^(-1). Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite local extension containing the Gram entries and the required radicals; write k for its residue field of characteristic seven. Count nodes as low, middle or high when v(t_i)<0, =0 or >0, with sizes l,m,h. A middle node is singular if its residue u_i has square 2, making b_i have negative valuation; otherwise its b_i is integral. The two singular residue signs are roots ±u of 2. Nonsingular high nodes have b_i residue 1/5 and t_i residue zero.

The preceding residue calculation uses low-node scaling delta_i=7^(1/4)/sqrt(rho_i) and no scaling on middle/high nodes. It gives an integral scaled Gram whose reduction R has rank at most seven, low block S with diagonal zero and S∘S=6(J−I), zero low-high block, and nonzero low-middle pairing squares 6u_i. The high block satisfies the degree-two polynomial feature constraint P(c)=2c²+2c−1, giving the exact rank bounds

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,    r_L+r_H<=7.

We improve the low bound when r_L>0. Factor the symmetric rank-r_L matrix S as U^T B_L U with B_L a nondegenerate symmetric form of dimension r_L. Its coordinate columns have norm zero because S_ii=0. Thus all homogeneous quadratic feature tensors u_i⊗u_i lie in the kernel of the nonzero norm/trace functional on Sym²(k^{r_L}), a hyperplane of dimension r_L(r_L+1)/2−1. Their induced tensor Gram is S∘S, whose rank cannot exceed the span of the features. Consequently

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1    (r_L>0).

The trace functional is nonzero for any nondegenerate form in characteristic not two (if x^TB_Lx were identically zero, polarization would give B_L=0). The tensor span bound does not assume positivity after reduction. For r_L=0, S=0 allows l<=1, since every distinct low-entry square is nonzero.

The prior paper excludes m<=6. Suppose m=7. For l+h=29 the original bounds permit (l,h)=(29,0),(1,28),(0,29), with r_L=7 in the first, r_H=7 in the other two. The strengthened low bound excludes (29,0): rank(S∘S)=28 while the trace-zero feature dimension is at most 27. The case (1,28) is impossible because the low vector pairs to zero with all high vectors, which span a nondegenerate rank-seven space, but has nonzero middle pairings. Thus necessarily l=0,h=29,r_H=7.

## 2. Integral coordinates and the singular feature geometry

As there are no low nodes, G is integral. Choose a nonsingular seven-node high residue principal Gram minor and lift it to a unit-determinant minor B of G. All x_i can be expressed with integral coordinates relative to this basis (x_i=B^(-1)G[I,i]), with metric B and unit norm. Their residue high span is the entire seven-dimensional coordinate space. The exact mass and defect moment identities of the preceding papers include

    sum b_i=7,   sum b_i x_i=0,
    sum t_i b_i=0,   sum t_i b_i x_i=0.

They follow from the constant and linear coordinates of the 35-dimensional spherical feature identities. We also retain the exact linear-plus-quadratic feature z(x)=(x,x⊗x) and its block-diagonal pairing M_0, with

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

This pairing reduces to a nondegenerate form on the 35-dimensional feature space, as shown previously: its quadratic part is the induced tensor form minus a square-zero trace rank-one perturbation because the trace tensor has norm seven, hence zero in k. On unit vectors its residue pairing equals P(c)/2=(2c²+2c−1)/2. The 29 high features have Gram 5I and span a nondegenerate 29-dimensional subspace, leaving a nondegenerate orthogonal complement of dimension six which contains every middle feature. For every distinct pair involving a high node, the ordinary residue pairing is (-1±eta)/2 where eta²=3; eta is not in the prime field F_7.

Suppose both singular residue signs occur. For every singular middle node let y_i=z(X_i)/u_i, where X_i is its residue coordinate vector. Their mutual M_0 pairings are all −1, including diagonals, because 1/b_i vanishes in residue. Fix y_0 among them. The difference space D=span{y_i−y_0} is totally isotropic and perpendicular to y_0. Since y_0 has nonzero norm, its perpendicular space within the six-dimensional nondegenerate high complement is nondegenerate of dimension five. Thus dim D<=2. The normalized features lie in the affine space y_0+D. The norm/trace functional on the quadratic component gives tau(y_i)=1/u_i, taking two distinct values ±1/u on the two singular signs. Its restriction to D is nonzero, so each fixed-sign subset of these normalized features lies in an affine space of dimension at most one.

Any three distinct unit-coordinate features z(X) are linearly independent, as proved in the earlier midpoint papers. Briefly, two proportional such features have equal coordinates (the linear and quadratic scaling factors agree only at one). A minimal dependence of three distinct features has all coefficients nonzero, and the quadratic relation X diag(a_i) X^T=0 makes its coordinate row space totally isotropic in a nonsingular three-dimensional diagonal form, hence rank at most one. This permits at most two proportional unit vectors. Therefore three distinct normalized features of the same singular sign cannot lie on an affine line, as their unnormalized features all have the same nonzero scale u_i. Each singular sign group has at most two distinct residue coordinate vectors.

## 3. Scalar pole aggregates separate by each residue geometry

Choose a square root t_0 of −5 with residue u, extending the local field if necessary. For a singular node of sign epsilon=±1, the exact pole identity is

    t_i b_i=epsilon*t_0 b_i + 1/(t_i+epsilon*t_0),

with integral correction (denominator a unit). The scalar mass and defect identities show that the total scalar b aggregate for each singular sign group is integral: their sum and their difference times the unit t_0 are integral, so each is integral. We now show that for each sign group with at most two residue geometries, the separate geometry-class scalar aggregates are integral as well, even if both singular signs split geometrically on a high row.

Fix a high row j. Let P_+ and P_- be the sums of b_i G_ji over the two singular signs. Since the high and nonsingular-middle b_i are integral, the exact mass row equation sum_i b_i G_ji=0 gives P_++P_- integral. The defect row sum_i t_i b_i G_ji=0 gives t_0(P_+−P_-) integral by the displayed pole identity, since each correction is integral and the whole ordinary Gram is integral. Thus P_+ and P_- are separately integral.

For each singular sign epsilon and each selected ordinary pairing sign on the high row, take a root R_0 of 10−18 t_j epsilon*t_0 with the corresponding residue eta or −eta. This is a unit root because t_j has positive valuation. For any node i in that subgroup set R_i=9G_ji+1. The Gram equation gives R_i²=10−18 t_j t_i, and the shared nonzero residue gives R_i+R_0 a unit. Then the exact identity proved in the seven-midpoint paper is

    b_i(R_i−R_0) = −18 t_j /[(t_i+epsilon*t_0)(R_i+R_0)],

which has strictly positive valuation. Therefore its weighted pairing b_i G_ji differs from [(R_0−1)/9] b_i by a positive-valuation term, even if b_i is a pole.

If a sign group has just one residue geometry, its geometry aggregate is the integral total sign aggregate. If it has two distinct residue coordinate vectors A,B, some high row distinguishes their pairings, because otherwise A−B would be orthogonal to the full high span and hence zero. On this row the two pairings reduce to opposite values (-1±eta)/2. Let their respective scalar aggregates be M_A,M_B over the actual nodes having these geometries. The sum M_A+M_B is the integral sign aggregate. The sign-specific weighted pairing P_epsilon is integral by the first paragraph, and the exact cancellation identity expresses it as c_A M_A+c_B M_B plus positive-valuation error, with integral c_A,c_B reducing to the two distinct pairings. Thus this linear combination is integral. Since c_A−c_B is a unit, solving the two combinations gives M_A and M_B individually integral. This holds independently for each sign group even when the other sign group has a distinct split on the selected high row.

Consequently, whenever both singular signs occur, the scalar aggregates by their residue coordinate geometries are all integral, since Section 2 guarantees at most two geometries per sign. This integrality allows the next uniform high-span obstruction.

## 4. A general high-row affine obstruction for integral geometry aggregates

We state the obstruction without imposing a bound on the number of nonsingular middle nodes. Suppose l=0,h>28 and the high residue span has rank seven, and suppose each singular sign-and-residue-geometry class has integral scalar b aggregate. If no singular nodes occur, the latter condition is vacuous. Include each nonsingular middle node as its own class, with integral b coefficient. Let X_g be the residue coordinate vector of each class and B_g its aggregate coefficient residue (singular aggregate or individual nonsingular b). By the scalar mass equation,

    sum_g B_g=−h/5 in F_7.

Fix any high residue vector x. For every singular class all its coordinate pairings with x have the same residue, and Section 3's cancellation identity reduces its weighted high-row pairing to B_g times that pairing. For nonsingular classes this is immediate by integrality. Thus the high row of the exact mass vector identity reduces to

    0 = q[1−(h−1)/2 + a eta/2] + sum_g B_g[-1/2+s_g eta/2],
    q=1/5,   s_g in {+1,−1},

where a is an integer sign difference across the other high nodes. Using the scalar sum, the constant-term mismatch is 3q/2=3/10 in the prime field. Equivalently,

    sum_g B_g s_g belongs to F_7 + kappa/eta,
    kappa=−3/5 !=0 in F_7.

The sign of kappa is immaterial for the argument; it follows here by moving the constant term to the other side of the displayed row equality. Since eta is not in F_7, its class in the F_7-vector space k/F_7 is nonzero. Choose an F_7-linear functional L on k/F_7 with L([kappa/eta])!=0; this exists by extending the nonzero class to a vector space basis. Put a_g=L([B_g]) in F_7. The scalar coefficient sum gives sum_g a_g=0, and the coset equation gives sum_g a_g s_g=L([kappa/eta]) for every high row. Consequently every high vector x satisfies

    <x,sum_g a_g X_g> = (eta/2)L([kappa/eta]) !=0,

an affine hyperplane equation with fixed nonzero constant. For each of seven independent linear coordinate functionals q_*, its product with the hyperplane equation minus the constant is a linear constraint on the linear-plus-quadratic features of x. These seven constraints are independent, because their linear components are nonzero constant multiples of the independent q_*; hence the high features span dimension at most 35−7=28. This contradicts h>28 independent high features. The obstruction covers arbitrary residue-field extension degrees and does not require the aggregate residues to be individually in the prime field.

## 5. Complete seven-midpoint exclusion

We have l=0,h=29 by Section 1. If no singular middle nodes occur, all midpoint coefficients b_i are integral and the obstruction of Section 4 applies directly. If singular nodes of both signs occur, Sections 2–3 establish the integral aggregate hypothesis, so Section 4 again applies. Finally, if singular nodes occur but all have one residue sign, the general one-sign affine obstruction proved in Section 2 of the six-midpoint residue-restrictions paper applies whenever l=0,h>28: eliminating the singular aggregate via the defect moment gives the same type of fixed nonzero coset condition on the nonsingular coefficients, yielding an affine hyperplane containing all high nodes. Thus this last alternative is impossible too.

Every possibility for exactly seven midpoint defects is excluded. Together with the preceding bound of seven, this proves the asserted minimum of eight exact half-valuation defects at every place above seven. Larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 are not decided.

## 6. Exact reproduction

The local pole identities, rank inequalities and affine-span arguments are symbolic. The following exact finite arithmetic verifier independently checks the initial size table, trace-zero quadratic bound and high-row constants/dimension inequalities. In particular the argument does not sample only the prime field; the quotient-linear-functional step applies to any residue-field extension.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def old_low_bound(r):return r*(r+1)//2

def new_low_bound(r):return 0 if r==0 else r*(r+1)//2-1

def cases(m,lb):
    out=[]
    for h in range(37-m):
        l=36-m-h
        need=l-int(l%7==1)
        rl=next(r for r in range(37) if lb(r)>=need)
        rh=next(r for r in range(37) if r*(r+3)//2>=h)
        if rl+rh<=7:out.append((l,h,rl,rh))
    return out
old=cases(7,old_low_bound);new=cases(7,new_low_bound)
assert old==[(29,0,7,0),(1,28,0,7),(0,29,0,7)]
assert new==[(1,28,0,7),(0,29,0,7)]
assert new_low_bound(7)==27<28
assert 35-29==6 and (6-1)//2==2 and 35-7==28<29
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert mod7(F(3,10))==1 and mod7(F(-3,5))!=0
print('Old low/high size cases:',old)
print('Trace-zero refined cases:',new)
print('Low trace-zero bound:',new_low_bound(7))
print('Normalized-isotropic bound: 2; high affine rank bound: 28<29.')
print('Exact high-row constant mismatch:',mod7(F(3,10)))
print('Exactly seven midpoint defects excluded.')

```

Exact output:

```text
Old low/high size cases: [(29, 0, 7, 0), (1, 28, 0, 7), (0, 29, 0, 7)]
Trace-zero refined cases: [(1, 28, 0, 7), (0, 29, 0, 7)]
Low trace-zero bound: 27
Normalized-isotropic bound: 2; high affine rank bound: 28<29.
Exact high-row constant mismatch: 1
Exactly seven midpoint defects excluded.
```


---

## Source: [four-column-weighted-circuits.md](four-column-weighted-circuits.md)

Source blob: `3d54e50320ac84615f3f3b5e9cf5543347281783`.

# Four-column minimal integer null circuits in two-row-supported matrices

**Group 13 mathematical research grid — structural synthetic proof.** Scope: exact finite linear lock matrices with at most two nonzero entries in each column. This extends the grid's previous size-three classification. It uses elementary graph support, gain identities and determinants. No raw Omega artifacts, live solver changes, nonlinear feasibility or priority claim.

## 1. Definitions and elementary facts

Let J be an integer matrix. Each column has at most two nonzeros. A column subset is a minimal dependent support if it supports a nonzero rational null vector, but no proper subset does. Rational and integer dependence are equivalent, by clearing denominators. A minimal support of k columns has rank k−1, because all proper subsets are independent and the whole set dependent; its nullspace is one-dimensional and every nonzero vector in it uses every column.

Represent a column with two nonzeros as a weighted edge between its two row indices, allowing parallel edges. A column with one nonzero is a private column at that row (a half-edge, with no second row). A zero column cannot appear in a minimal support of size greater than one. The support graph is on the touched lock rows, joining only the shared columns. All shared-edge coefficients and private coefficients are assumed nonzero by their definition.

Three facts are useful.

1. Every touched row in a minimal dependent support must contain at least two nonzero coefficients, since a row with exactly one would force that direction coordinate to vanish. Its shared-edge support graph must be connected: otherwise each separate component receives disjoint column variables, and restricting a full-support null vector to any one component gives a nonzero proper null direction.
2. Columns of a weighted tree with nonzero endpoint weights are independent: repeatedly eliminate leaf rows. If exactly one private column is added at any tree vertex, the resulting square matrix is invertible by removing leaves other than the private root; the last coefficient is the nonzero private weight. The same argument works componentwise for a forest with one private root per component.
3. For a weighted cycle, orient its edges consecutively. If edge j has coefficient a_j at its tail and b_j at its head, let g_j=−b_j/a_j. The cycle columns are dependent exactly when the product of gains is one. Indeed, at each vertex the incoming and outgoing contributions cancel, so d_j=−b_(j−1)/a_j times d_(j−1). Propagating around the cycle gives the product condition. Any proper subset of a simple cycle is a forest, so a balanced cycle is a minimal dependence. A nonzero pair of parallel columns is independent exactly when its two-by-two determinant is nonzero (equivalently its oriented gains differ).

Call a cycle **balanced** when its gain product is one, **unbalanced** otherwise. Reversing orientation replaces gains by their reciprocals and leaves balance unchanged. For nonzero coefficients this terminology refers solely to rational dependence, not to coefficient magnitude or objective improvement.

## 2. Complete support-four classifier

**Theorem.** A minimal dependent support consisting of four columns, all with at most two nonzero row entries, must have one of the following six support motifs. Conversely each motif, with the listed exact coefficient criterion, is a minimal dependent support.

| Touched rows | Shared support and private columns | Necessary and sufficient condition |
|---|---|---|
| 3 | Two-edge path; one private column at each endpoint | Always |
| 3 | Simple triangle; one private column at any vertex | Triangle unbalanced |
| 3 | Two-edge path with one edge doubled; one private column at the terminal vertex of the undoubled edge | Doubled pair independent |
| 3 | Two-edge path with both edges doubled, no private columns | Both doubled pairs independent |
| 3 | Triangle with one edge doubled, no private columns | Doubled pair independent and both constituent triangles unbalanced |
| 4 | Simple four-cycle, no private columns | Cycle balanced |

### Exhaustion of support motifs

A minimal support of four has rank three and at least three touched rows. Every touched row has at least two nonzero entries and there are at most eight nonzeros in the four columns, so at most four touched rows exist. Connectivity is necessary by Fact 1.

**Four touched rows.** All four columns have size two, and all four rows have degree two. A connected degree-two multigraph on four distinct vertices is a simple four-cycle: any parallel pair would saturate its two endpoints and separate them from the other rows. Fact 3 is precisely the balance condition. Deletion of any column leaves an independent three-edge path.

**Three touched rows.** Let s be the number of shared columns. Total nonzeros are 4+s, at least six, so s≥2.

- If s=2, connectivity forces two distinct edges forming a path. Both terminal vertices have degree one from shared edges and must receive a private column. There are exactly two private columns, giving the first motif.
- If s=3, one private column is present. The connected edge multiplicities are either (1,1,1), a triangle, or (2,1,0), a path with one edge doubled. In the doubled path, only the terminal vertex of the undoubled edge has shared degree one; the private must be there.
- If s=4, no private columns are present. Every row must have shared degree at least two. The connected edge multiplicities can only be (2,2,0) or (2,1,1), up to relabeling. The alternative (3,1,0) leaves a terminal row of degree one. Other multiplicities either disconnect the row graph or touch fewer rows. This gives the last two three-row motifs.

This exhausts the possible supports without using coefficient values.

### Coefficient criteria

With three touched rows, a four-column matrix is minimal dependent exactly when every three-column deletion is independent. Rank is then three and the four-column set is dependent automatically.

- **Path with two private endpoints.** Deleting a private leaves a spanning tree with one private root. Deleting a shared edge splits the path into two tree components, each containing exactly one private root. All deletions are independent by Fact 2.
- **Triangle with one private.** Deleting the private leaves the triangle; its independence is equivalent to unbalance. Deleting a shared edge leaves a tree with a root private, independent by Fact 2.
- **Doubled path with terminal private.** Deleting either doubled edge leaves a tree with one rooted private. Deleting the single edge leaves the doubled pair on two rows and a separate private on the third, independent exactly when the doubled pair is independent. Deleting the private leaves the doubled pair and a bridge to the third row; expanding the resulting determinant at the terminal row gives a nonzero endpoint weight times the pair determinant. The same condition is therefore necessary and sufficient.
- **Double-double path.** Every deletion leaves a doubled edge plus a bridge to the remaining row. Each pair occurs as the doubled edge in one of these deletions. Terminal-row expansion makes each determinant nonzero exactly when the remaining doubled pair is independent. Both must be so.
- **Doubled triangle.** Deleting one doubled edge leaves one constituent triangle; both must be unbalanced. Deleting either other edge leaves the doubled pair and a bridge, independent exactly when the doubled pair is independent. Together these are precisely the stated conditions.

The four-row condition was established by Fact 3. This proves necessity and sufficiency in all cases. ∎

### General cycle subcase

The same count gives a useful restricted statement beyond four: if any minimal support of k≥3 columns touches exactly k rows, every column and row degree must be two, and connectivity forces a simple k-cycle. Its coefficient condition is exactly gain balance. This is not a full classification for larger circuits with fewer touched rows.

## 3. The unit-sign consequence

For coefficients all of magnitude one, each gain is +1 or −1. If the doubled pair in a doubled triangle is independent, its two gains must differ, hence are the two values +1 and −1. The other two edge gains fix exactly one required gain (also +1 or −1) for a balanced triangle. Therefore **exactly one** of the two constituent triangles balances, contradicting the requirement that both be unbalanced. A doubled triangle is impossible as a minimal four-column support over the unit-sign alphabet.

This does not hold for arbitrary integer weights, because more than two gains are then available. Also note the contrast between all-positive triangles and four-cycles: a triangle of positive endpoint weights has three negative gains and is necessarily unbalanced, whereas a four-cycle has four negative gains and can balance (all endpoint weights one is a simple example, with an alternating null vector).

## 4. Primitive generator and finite cap

On any classified support, choose any three independent rows of its four-column restriction M. The vector with coordinates
~~~text
v_j = (−1)^j det(M with column j deleted),   j=0,…,3
~~~
is nonzero and spans its rational kernel by determinant expansion. Because the full restriction has rank three, the other rows annihilate this vector too. Minimality makes all four coordinates nonzero. Divide by the gcd of their absolute values and choose a fixed overall sign; the primitive generator is then unique. By Bézout's identity every integer vector in its line is an integer multiple of the primitive generator.

For integer current coordinates x with |x_i|≤C, every bounded direction on this support is ±k v for positive integer k≤2C, provided all updated coordinates remain within the cap. Each ray's feasible interval contains zero, so no k after its first cap violation can be feasible. This is an exact finite enumeration, not merely a necessary divisibility check. It covers the classified **minimal** support family; larger or nonminimal kernel moves are not classified. A valid rational circuit can have primitive magnitudes too large for any finite cap move.

## 5. Independent synthetic verification

All verifier inputs are generated synthetically and contain no archive data.

**Exhaustive unit signs.** On four labeled rows there are ten nonempty row supports of size one or two. Enumerate all 715 multisets of four such supports (with repetitions), and every ±1 coefficient assignment after normalizing the first nonzero coefficient of each column to +1. Independent column sign flips preserve minimal dependence, so this exhausts normalized unit-sign assignments on these support representatives. Assignments to repeated support positions are included, not further quotiented by permutations. Independent Fraction Gaussian elimination checks whether the whole restriction is dependent and every three-column deletion independent. The classifier agrees for all 4,923 matrices. Counts of minimal supports in this enumerated family:

| Motif | Unit-sign minimal matrices |
|---|---:|
| Path, two private endpoints | 48 |
| Triangle, private | 48 |
| Doubled path, private | 96 |
| Double-double path | 48 |
| Doubled triangle | 0 |
| Balanced four-cycle | 24 |
| Total | 264 |

The zero doubled-triangle count is consistent with the exact alphabet proof, not the basis of the proof.

**Weighted motif microcases.** For each of the six motifs, test 16 seeds in each of four weight modes (random signs and magnitudes, all-positive, coherent edge gains, forced proportional repeated supports). Of 384 microcases, 199 are minimal by the independent rank oracle, all matching the theorem. On every minimal support, independently enumerate every cap-feasible nonzero coefficient choice on its four variables and test the full lock. All 50,944 direction checks match the primitive enumeration, with 47 legal directions.

**Mixed sparse fixtures.** On each of 36 additional five-row matrices, include five private columns, a ring of four rows with diagonal, repeated edges and a connection to the fifth row, plus a zero column. There are 15 columns, 1,365 four-column subsets per fixture. Twelve seeds each for random signed, positive and coherent weight modes. The independent exact rank oracle checks every triple subset and every four-column set as needed. On every minimal support, directly enumerate the four signed increments within cap 2 and verify the full lock, independently of the primitive generator.

| Motif | Structural candidates | Minimal supports | Legal oriented moves |
|---|---:|---:|---:|
| Path, two private endpoints | 684 | 684 | 146 |
| Triangle, private | 540 | 351 | 47 |
| Doubled path, private | 360 | 192 | 39 |
| Double-double path | 36 | 15 | 1 |
| Doubled triangle | 144 | 70 | 3 |
| Four-cycle | 144 | 62 | 67 |
| Total of six valid topology classes | 1908 | 1374 | 303 |

Of the remaining 47,232 subsets, 47,160 fail row-degree/touched-row/zero-column criteria and 72 fail connectivity. Across all 49,140 mixed subsets, the classifier matches the independent oracle exactly. There are 351,744 direct bounded increment checks, with the complete sets of 303 legal moves matching exactly. **1,146 of the 1,374 genuine minimal supports have no feasible cap-2 oriented direction from the tested starting coordinates**; only 228 have at least one. This is an important finite-scale obstruction. The total mixed-signed, positive and coherent mode results are recorded in the appendix.

These counts are about synthetic sparse matrices. No objective improvement was tested and no timing advantage is claimed. The mathematical classifier gives a targeted exact enumerator; a future performance study could index the six support motifs by edge groups and cycle gains, but finite meaningful moves must be tested before extrapolating to any real correction search. No live or archived optimizer state is modified.

## Appendix: complete synthetic replay

Run with Python 3 and NumPy. Fraction ranks and determinant/cap decisions are exact integers or rationals. The full source and recorded aggregate output are below.

~~~python
import itertools,math,json
from fractions import Fraction
from collections import Counter
import numpy as np

def det3(a):
    x,y,z=a
    return x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0])

def canon(v):
    g=math.gcd(*v)
    if not g:return None
    v=tuple(x//g for x in v)
    return tuple(-x for x in v) if next(x for x in v if x)<0 else v

def classify4(cols,q):
    # cols is a list of integer column tuples, each support size <=2.
    supp=[tuple(i for i,x in enumerate(cols[j]) if x) for j in q]
    if any(not s for s in supp):return None,'invalid'
    rows=set().union(*supp)
    if len(rows) not in (3,4) or any(sum(i in s for s in supp)<2 for i in rows):return None,'invalid'
    edge=Counter(s for s in supp if len(s)==2)
    private=[s[0] for s in supp if len(s)==1]
    adj={r:set() for r in rows}
    for a,b in edge:adj[a].add(b);adj[b].add(a)
    reached={next(iter(rows))}
    while True:
        new=reached|set().union(*(adj[x] for x in reached))
        if new==reached:break
        reached=new
    if reached!=rows:return None,'disconnected'
    def subset(s):return [q[i] for i,t in enumerate(supp) if t==s]
    def indep(s):
        a,b=subset(s);u,v=s
        return cols[a][u]*cols[b][v]!=cols[a][v]*cols[b][u]
    def triangle(indices):
        return det3([[cols[j][r] for j in indices] for r in sorted(rows)])!=0
    if len(rows)==4:
        assert not private and len(edge)==4 and all(len(adj[r])==2 for r in rows)
        start=min(rows);v0=start;v1=min(adj[start]);verts=[v0,v1]
        while len(verts)<4:
            nextv=next(x for x in adj[verts[-1]] if x!=verts[-2]);assert nextv not in verts;verts.append(nextv)
        gain=Fraction(1)
        for u,v in zip(verts,verts[1:]+verts[:1]):
            j=subset(tuple(sorted((u,v))))[0]
            gain*=Fraction(-cols[j][v],cols[j][u])
        typ='cycle4';ok=gain==1
    else:
        s=sorted(edge.values())
        if len(private)==2:
            assert s==[1,1]
            typ='path_two_private';ok=True
        elif len(private)==1:
            if s==[1,1,1]:
                typ='triangle_private';ok=triangle([q[i] for i,t in enumerate(supp) if len(t)==2])
            else:
                assert s==[1,2];typ='doubled_path_private'
                ok=indep(next(e for e,n in edge.items() if n==2))
        else:
            if s==[2,2]:
                typ='double_double_path';ok=all(indep(e) for e in edge)
            else:
                assert s==[1,1,2];typ='double_triangle'
                double=next(e for e,n in edge.items() if n==2)
                unique=[q[i] for i,t in enumerate(supp) if t!=double]
                ok=indep(double) and all(triangle(unique+[j]) for j in subset(double))
    if not ok:return None,typ
    # Cofactors of any three independent rows. Every primitive direction entry
    # is nonzero, because support is minimal.
    for rr in itertools.combinations(sorted(rows),3):
        M=[[cols[j][i] for j in q] for i in rr]
        v=canon(tuple((-1)**k*det3([[x[j] for j in range(4) if j!=k] for x in M]) for k in range(4)))
        if v:
            assert all(v) and all(sum(cols[j][i]*a for j,a in zip(q,v))==0 for i in rows)
            return v,typ
    raise AssertionError('classified circuit lacks rank 3')

def rank(M):
    a=[[Fraction(int(x)) for x in row] for row in M];r=0
    for j in range(len(a[0])):
        k=next((i for i in range(r,len(a)) if a[i][j]),None)
        if k is None:continue
        a[k],a[r]=a[r],a[k];z=a[r][j]
        for i in range(r+1,len(a)):
            if a[i][j]:
                f=a[i][j]/z;a[i]=[v-f*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def legal(q,v,x,cap):
    out=set()
    for sign in (-1,1):
        for k in range(1,2*cap+1):
            a=tuple(sign*k*d for d in v)
            if any(abs(int(x[j])+d)>cap for j,d in zip(q,a)):break
            out.add((q,a))
    return out

def brute_legal(J,q,x,cap):
    out=set();checks=0
    for v in itertools.product(*[[a for a in range(-cap-int(x[j]),cap-int(x[j])+1) if a] for j in q]):
        checks+=1
        if all(sum(int(J[r,j])*a for j,a in zip(q,v))==0 for r in range(J.shape[0])):out.add((q,v))
    return out,checks

shapes={
    'path_two_private':[(0,),(0,1),(1,2),(2,)],
    'triangle_private':[(0,1),(1,2),(0,2),(1,)],
    'doubled_path_private':[(0,1),(0,1),(1,2),(2,)],
    'double_double_path':[(0,1),(0,1),(1,2),(1,2)],
    'double_triangle':[(0,1),(0,1),(1,2),(0,2)],
    'cycle4':[(0,1),(1,2),(2,3),(0,3)]
}
def micro(rng,typ,mode):
    supp=shapes[typ];m=4 if typ=='cycle4' else 3
    J=np.zeros((m,4),dtype=np.int64)
    for j,s in enumerate(supp):
        for i in s:J[i,j]=int(rng.integers(1,4)*rng.choice([-1,1]))
    if mode=='positive':J=np.abs(J)
    if mode=='coherent':
        p=rng.integers(1,3,m)
        for j,s in enumerate(supp):
            if len(s)==2:
                u,v=s;w=int(rng.integers(1,3));J[u,j]=p[u]*w;J[v,j]=-p[v]*w
    if mode=='degenerate_pairs':
        for s in set(supp):
            ids=[j for j,t in enumerate(supp) if s==t]
            for j in ids[1:]:J[:,j]=J[:,ids[0]]*int(rng.choice([-1,1]))
    return J

def fixture(rng,mode):
    m=5;cols=[]
    for i in range(m):
        z=np.zeros(m,dtype=np.int64);z[i]=int(rng.choice([-1,1])*rng.integers(1,4));cols.append(z)
    p=rng.integers(1,3,m)
    # Ring of four plus diagonal, connecting path to fifth row and parallel edges.
    for u,v in [(0,1),(0,1),(1,2),(1,2),(2,3),(0,3),(0,2),(3,4),(3,4)]:
        z=np.zeros(m,dtype=np.int64)
        if mode=='coherent':
            w=int(rng.integers(1,3));z[u]=int(p[u]*w);z[v]=-int(p[v]*w)
        elif mode=='positive':z[u],z[v]=rng.integers(1,4,2)
        else:z[u],z[v]=rng.integers(1,4,2)*rng.choice([-1,1],2)
        cols.append(z)
    cols.append(np.zeros(m,dtype=np.int64))
    return np.array(cols).T

def exhaustive_signed_patterns():
    # All unordered 4-column support multisets on four labeled rows,
    # nonzero supports size 1 or 2. Each nonzero magnitude is 1.
    # Normalize first nonzero coefficient positive (column sign flips).
    supports=[(i,) for i in range(4)]+list(itertools.combinations(range(4),2))
    stats=Counter();types=Counter()
    for S in itertools.combinations_with_replacement(supports,4):
        stats['support_patterns']+=1
        shared=[j for j,q in enumerate(S) if len(q)==2]
        for signs in itertools.product([-1,1],repeat=len(shared)):
            J=np.zeros((4,4),dtype=np.int64)
            for j,q in enumerate(S):J[q[0],j]=1
            for j,sg in zip(shared,signs):J[S[j][1],j]=sg
            q=tuple(range(4));cols=[tuple(map(int,v)) for v in J.T]
            v,t=classify4(cols,q)
            expected=rank(J)<4 and all(rank(J[:,r])==3 for r in itertools.combinations(q,3))
            assert bool(v)==expected
            stats['sign_normalized_matrices']+=1
            if v:stats['minimal']+=1;types[t]+=1
    return dict(stats),dict(types)

def main():
    signed_patterns,signed_types=exhaustive_signed_patterns()
    modes=['random','positive','coherent','degenerate_pairs']
    micro_stats={}
    for typ,mode in itertools.product(shapes,modes):
        valid=0;legal_count=0;checks=0
        for seed in range(16):
            rng=np.random.default_rng(20261224+1000*list(shapes).index(typ)+100*modes.index(mode)+seed)
            J=micro(rng,typ,mode);q=tuple(range(4));cols=[tuple(map(int,v)) for v in J.T]
            v,t=classify4(cols,q);assert t==typ
            expected=rank(J)<4 and all(rank(J[:,s])==3 for s in itertools.combinations(q,3))
            assert bool(v)==expected
            if v:
                valid+=1;x=rng.integers(-1,2,4);a=legal(q,v,x,2);b,c=brute_legal(J,q,x,2)
                assert a==b;checks+=c;legal_count+=len(a)
        micro_stats[typ+':'+mode]=dict(tests=16,valid=valid,legal=legal_count,checks=checks)
    stats=Counter();types=Counter();valid_types=Counter();legal_types=Counter();shape_modes={}
    for mode,seed in itertools.product(['random','positive','coherent'],range(12)):
        rng=np.random.default_rng(7024+seed+100*['random','positive','coherent'].index(mode));J=fixture(rng,mode);n=J.shape[1];x=rng.integers(-1,2,n);cols=[tuple(map(int,v)) for v in J.T]
        dep={q:rank(J[:,q])<3 for q in itertools.combinations(range(n),3)}
        mode_stats=Counter()
        for q in itertools.combinations(range(n),4):
            v,t=classify4(cols,q);types[t]+=1
            # A minimal support size four requires all triple subsets independent
            # and the full four columns dependent.
            expected=not any(dep[s] for s in itertools.combinations(q,3)) and rank(J[:,q])<4
            assert bool(v)==expected
            stats['subsets']+=1;mode_stats['subsets']+=1
            if v:
                valid_types[t]+=1;stats['supports']+=1;mode_stats['supports']+=1
                a=legal(q,v,x,2);b,c=brute_legal(J,q,x,2)
                assert a==b
                stats['brute_checks']+=c;mode_stats['brute_checks']+=c
                stats['legal_moves']+=len(a);mode_stats['legal_moves']+=len(a);legal_types[t]+=len(a)
                if not a:stats['cap_empty_supports']+=1
        d=shape_modes.setdefault(mode,Counter());d.update(mode_stats)
    print(json.dumps(dict(exhaustive_unit_sign_patterns=signed_patterns,exhaustive_unit_sign_valid_types=signed_types,micro_tests=sum(x['tests'] for x in micro_stats.values()),micro_valid=sum(x['valid'] for x in micro_stats.values()),micro_legal=sum(x['legal'] for x in micro_stats.values()),micro_brute_checks=sum(x['checks'] for x in micro_stats.values()),micro=micro_stats,fixtures=36,full=dict(stats),topology_tests=dict(types),valid_types=dict(valid_types),legal_types=dict(legal_types),modes=shape_modes),indent=2))
if __name__=='__main__':main()
~~~

~~~json
{
  "exhaustive_unit_sign_patterns": {
    "support_patterns": 715,
    "sign_normalized_matrices": 4923,
    "minimal": 264
  },
  "exhaustive_unit_sign_valid_types": {
    "path_two_private": 48,
    "triangle_private": 48,
    "doubled_path_private": 96,
    "double_double_path": 48,
    "cycle4": 24
  },
  "micro_tests": 384,
  "micro_valid": 199,
  "micro_legal": 47,
  "micro_brute_checks": 50944,
  "micro": {
    "path_two_private:random": {
      "tests": 16,
      "valid": 16,
      "legal": 2,
      "checks": 4096
    },
    "path_two_private:positive": {
      "tests": 16,
      "valid": 16,
      "legal": 5,
      "checks": 4096
    },
    "path_two_private:coherent": {
      "tests": 16,
      "valid": 16,
      "legal": 7,
      "checks": 4096
    },
    "path_two_private:degenerate_pairs": {
      "tests": 16,
      "valid": 16,
      "legal": 2,
      "checks": 4096
    },
    "triangle_private:random": {
      "tests": 16,
      "valid": 15,
      "legal": 0,
      "checks": 3840
    },
    "triangle_private:positive": {
      "tests": 16,
      "valid": 16,
      "legal": 0,
      "checks": 4096
    },
    "triangle_private:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "triangle_private:degenerate_pairs": {
      "tests": 16,
      "valid": 15,
      "legal": 1,
      "checks": 3840
    },
    "doubled_path_private:random": {
      "tests": 16,
      "valid": 14,
      "legal": 2,
      "checks": 3584
    },
    "doubled_path_private:positive": {
      "tests": 16,
      "valid": 12,
      "legal": 2,
      "checks": 3072
    },
    "doubled_path_private:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "doubled_path_private:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_double_path:random": {
      "tests": 16,
      "valid": 9,
      "legal": 0,
      "checks": 2304
    },
    "double_double_path:positive": {
      "tests": 16,
      "valid": 12,
      "legal": 1,
      "checks": 3072
    },
    "double_double_path:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_double_path:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_triangle:random": {
      "tests": 16,
      "valid": 11,
      "legal": 0,
      "checks": 2816
    },
    "double_triangle:positive": {
      "tests": 16,
      "valid": 12,
      "legal": 0,
      "checks": 3072
    },
    "double_triangle:coherent": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "double_triangle:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "cycle4:random": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    },
    "cycle4:positive": {
      "tests": 16,
      "valid": 3,
      "legal": 6,
      "checks": 768
    },
    "cycle4:coherent": {
      "tests": 16,
      "valid": 16,
      "legal": 19,
      "checks": 4096
    },
    "cycle4:degenerate_pairs": {
      "tests": 16,
      "valid": 0,
      "legal": 0,
      "checks": 0
    }
  },
  "fixtures": 36,
  "full": {
    "subsets": 49140,
    "supports": 1374,
    "brute_checks": 351744,
    "legal_moves": 303,
    "cap_empty_supports": 1146
  },
  "topology_tests": {
    "invalid": 47160,
    "path_two_private": 684,
    "doubled_path_private": 360,
    "triangle_private": 540,
    "double_double_path": 36,
    "double_triangle": 144,
    "disconnected": 72,
    "cycle4": 144
  },
  "valid_types": {
    "path_two_private": 684,
    "doubled_path_private": 192,
    "triangle_private": 351,
    "double_double_path": 15,
    "double_triangle": 70,
    "cycle4": 62
  },
  "legal_types": {
    "path_two_private": 146,
    "doubled_path_private": 39,
    "triangle_private": 47,
    "double_double_path": 1,
    "double_triangle": 3,
    "cycle4": 67
  },
  "modes": {
    "random": {
      "subsets": 16380,
      "supports": 552,
      "brute_checks": 141312,
      "legal_moves": 93
    },
    "positive": {
      "subsets": 16380,
      "supports": 546,
      "brute_checks": 139776,
      "legal_moves": 103
    },
    "coherent": {
      "subsets": 16380,
      "supports": 276,
      "brute_checks": 70656,
      "legal_moves": 107
    }
  }
}
~~~


---

## Source: [g2-sparse-half-minimum-0535.md](g2-sparse-half-minimum-0535.md)

Source blob: `9f78a12bdb98f69fcd93399cee3607edd2f16a6a`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0535

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.054 paper](g2-sparse-half-minimum-054.md). For every real vector $w$ with $w_v ≥ 107/2000 = 0.0535$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.054**, whose 75,622,091-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(358/352)^{11} ≈ 1.2043$, roughly 20.4%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 535 and use the upper gates

```
U = (1614,1614,1258,1688,1258,1258,1258,1258,1258,1258,1688,1258).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 535 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,830. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[535,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 540, apply the prior floor-0.054 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least 7 edges have cost at least 7 × 535² = 2,003,575, at or above the strict threshold; 6 edges give only 1,717,350, so 6-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 89,661,187 |
| Directly certified leaves | 32,232,316 |
| Leaves inherited from previous 0.054 theorem | 12,598,278 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,830 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0535.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-0535.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.054 theorem. Re-run its standalone verifier when independently checking the full proof chain.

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
const int threshold=2000000,total=10000,half=5000,base=535,previous=540;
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
 W lower,upper={1614,1614,1258,1688,1258,1258,1258,1258,1258,1258,1688,1258}; lower.fill(base);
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
 assert(nodes==89661187&&direct==32232316&&inherited==12598278&&empty==0&&largest==1999999&&max_gate==1999830);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [sharp-support-gap-hierarchy.md](sharp-support-gap-hierarchy.md)

Source blob: `a16d8922baa3e071ccbe70a0f558a94eb08302a6`.

# Sharp support hierarchy for cyclic configuration-LP floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact general construction and matching upper bound. No external priority claim.

## Main theorem

For each integer s≥4, there is an explicit cyclic modulus m and a balanced multiset X with exactly s distinct nonzero support residues such that
\[
I(X)=1,\qquad L(X)=s-2,
\qquad \lfloor L(X)\rfloor-I(X)=s-3.
\]

Together with the complementary fractional-pigeonhole upper bound max(0,s−3) for targets on s distinct nonzero support residues, this proves that **the smallest possible support size for a floor gap of at least g is exactly g+3, for every positive integer g**. Indeed the construction attains gap g exactly on g+3 support residues.

Here I is the maximum integer partition count into primitive zero-sum multisets, and L is the corresponding real atom-configuration LP optimum. The modulus varies with s. There is no claim of unbounded gap at any fixed modulus.

For s=5 this gives an explicit primitive gap-two witness in modulus 667:
- support residues (400,587,16,663,1);
- corresponding counts (4,4,4,3,2);
- I=1, L=3.

Thus five support residues do suffice for gap two, and the general support upper bound is sharp.

## 1. Explicit matrix, modulus and target

Write d=s−2≥2. Set
\[
D_1=\cdots=D_{s-2}=2d-1,\qquad D_{s-1}=D_s=d+1.
\]
Let A be the s×s integer matrix having diagonal entries D_i, entries 1 immediately above the diagonal cyclically (including A_{s,1}=1), and zeros elsewhere. Its row equations have the form
\[
(A\lambda)_i=D_i\lambda_i+\lambda_{i+1},
\]
where subscripts are taken cyclically.

Put P=∏_i D_i. The only nonzero determinant permutation terms are the identity and the full cyclic shift, so
\[
\det A=P+(-1)^{s-1}>0.
\]
Since the first s−2 diagonal entries are −1 modulo d and the final two are 1 modulo d, this determinant is divisible by d. Define
\[
m=\frac{P+(-1)^{s-1}}{d}.
\]

Let r_s=1 and recursively r_j=−D_{j+1}r_{j+1} for j=s−1,...,1 as signed integers, then reduce all r_j modulo m. For every j≥2 we have r·A_j=D_jr_j+r_{j-1}=0, where A_j is column j of A. At j=1,
\[
r\cdot A_1=D_1r_1+r_s=(-1)^{s-1}P+1=(-1)^{s-1}\det A.
\]
Thus every column is balanced modulo m.

The residue values r_j are distinct and nonzero. Their signed magnitudes are strictly decreasing products, and the largest two satisfy
\[
|r_1|+|r_2|
=\frac{2dP}{(2d-1)^2}
<m.
\]
For the last inequality, note (2d−1)^2−2d^2=2d^2−4d+1≥1 for d≥2. Moreover P>(2d−1)^2 because the remaining factors are larger than one. Hence P[1−2d²/(2d−1)²]>1, which proves the inequality even when m=(P−1)/d. In particular each magnitude is below m, and every nonzero difference of distinct signed r_j has magnitude below m as well. Reduction yields exactly s distinct nonzero support residues.

Define the rational vector f by
\[
f_1=\cdots=f_{s-1}=\frac{d-1}{d},\qquad
f_s=\frac1d.
\]
Its coefficient sum is s−2=d. Let x=Af. A direct row calculation gives the positive integer multiplicities
\[
x=(\underbrace{2d-2,\ldots,2d-2}_{d\text{ entries}},\ d,\ 2).
\]
The total length is 2d²−d+2. It is balanced: using the signed dot products above, r·x=f_1(-1)^{s-1}\det A=(-1)^{s-1}(d−1)m.

Let X denote the multiset with counts x on residues r modulo m.

## 2. Exact description of the congruence lattice

Define the full congruence lattice
\[
\Lambda=\{b\in\mathbb Z^s:r\cdot b\equiv0\pmod m\}.
\]
Since r_s=1, the map to Z/mZ is surjective, so Λ has index m in Z^s.

Every integer column of A is in Λ, as is x. The lattice AZ^s has index det A=dm. The order of x modulo AZ^s is exactly d, since A is invertible over the rationals and x=Af, and t f is integral precisely when d divides t. In particular the augmented lattice AZ^s+Zx has index (dm)/d=m. It is contained in Λ and has the same finite index, so
\[
\Lambda=AZ^s+\mathbb Zx.
\]

Consequently, for any balanced integer vector y on our support, its unique rational coordinate vector λ=A^{-1}y satisfies
\[
\lambda\in\mathbb Z^s+\mathbb Z f.
\]
Thus every coordinate is an integer multiple of 1/d. Modulo the integer coordinate lattice there are exactly d possible fractional classes, indexed by t=0,...,d−1.

This lattice identity is obtained from the explicit congruence map, not from a heuristic assumption that the selected columns generate all relations.

## 3. Primitivity of X

Suppose y is a balanced integer submultiset of X:
\[
0\le y_i\le x_i\quad(1\le i\le s),
\]
and write λ=A^{-1}y. We first prove λ≥0 coordinatewise.

Let D_min=min_i D_i>d, and F=(d−1)/d, the largest coordinate of f. If min_i λ_i=−t<0, then at an index i minimizing λ, the row inequality y_i=D_iλ_i+λ_{i+1}≥0 gives λ_{i+1}≥D_min t. Thus the maximum coordinate of λ is at least D_min t.

At an index j maximizing λ, we have
\[
D_j\lambda_j+\lambda_{j+1}=y_j\le x_j
=D_j f_j+f_{j+1}\le F(D_j+1).
\]
Since λ_{j+1}≥−t,
\[
\max_i\lambda_i\le F(1+1/D_{min})+t/D_{min}.
\]
Combining the lower and upper bounds gives
\[
t\le\frac{F}{D_{min}-1}<\frac1d.
\]
But every coordinate of λ is an integer multiple of 1/d, so no negative coordinate can have magnitude strictly below 1/d. Contradiction. Hence λ≥0.

We now examine its d fractional classes.

- **Class t=0.** Here λ is a nonnegative integer vector. If nonzero, some λ_i≥1 and y_i≥D_i>x_i, because x_i=D_if_i+f_{i+1} and D_i>d≥2. Thus this class permits only λ=0 and y=0.
- **Class t=1.** Here λ has fractional parts f. Since it is nonnegative, λ≥f coordinatewise. If any integer part is positive, then by the corresponding positive diagonal entry of A we obtain y_i>x_i. Thus λ=f and y=x.
- **Classes 2≤t≤d−1.** The fractional parts are 1−t/d on coordinates i<s and t/d on the final coordinate. Nonnegativity implies λ is at least this fractional vector coordinatewise. The last row therefore satisfies
  \[
  y_s\ge D_s(t/d)+(1-t/d)=1+(D_s-1)t/d
  >1+(D_s-1)/d =x_s,
  \]
  contradiction. For d=2 there are no classes in this range.

Only y=0 and y=x are possible. Hence X is primitive and I(X)=1.

## 4. Exact LP value by a positive integer-valued dual

Choose the rational vector z uniquely solving
\[
A^Tz=\mathbf1.
\]
Its coordinates are strictly positive. If min_j z_j=−t≤0, the equation at that index gives z_{j−1}=1+D_jt≥1+D_min t, so the maximum coordinate is at least 1+D_min t. At a maximizing index, the equation D_i z_i+z_{i−1}=1 and z_{i−1}≥−t imply max z≤(1+t)/D_min. Combining would force
\[
D_{min}+D_{min}^2t\le1+t,
\]
impossible since D_min>1 and t≥0. Thus every z_i>0.

For any nonempty balanced integer multiset b supported on the chosen residues, write b=Aλ. By the exact lattice identity, λ∈Z^s+Zf, so the coordinate sum of λ is an integer because ∑f_i=d is integer. Then
\[
z\cdot b=z^T A\lambda=\mathbf1^T\lambda
\]
is a positive integer: positivity follows from b nonnegative, nonzero and z strictly positive. Hence z·b≥1. In particular z is feasible for the full primitive-atom configuration LP.

Each column A_j is balanced, nonnegative and has price exactly one. It is primitive, since a decomposition into two or more nonempty balanced multisets would have price at least two. The vector f is nonnegative and x=Af, so it is a legitimate configuration LP solution over these primitive columns, of value ∑f_i=d. The matching dual cost is z·x=d. Consequently L(X)=d=s−2 exactly.

Together with I(X)=1, the additive floor gap is s−3.

## 5. Sharpness and support-five example

The complementary fractional-pigeonhole theorem proves that on any target with s distinct nonzero support residues the floor gap is at most max(0,s−3). This uses a rational optimum with at most s positive columns; its fractional remainder and complement, together with a modular fractional-part counting argument, eliminate the formerly possible extremal gap s−2. The construction here attains s−3 for every s≥4. Hence the claimed minimum-support hierarchy follows.

For s=5,d=3:
\[
A=\begin{pmatrix}
5&1&0&0&0\\
0&5&1&0&0\\
0&0&5&1&0\\
0&0&0&4&1\\
1&0&0&0&4
\end{pmatrix},\quad
\det A=2001,\quad m=667.
\]
The signed residues (400,−80,16,−4,1) reduce to (400,587,16,663,1). The target counts are (4,4,4,3,2). Its exact rational cover has coefficients (2/3,2/3,2/3,2/3,1/3), total three. The theorem certifies integer optimum one, exact LP optimum three, and support size five. This settles the previously open sharpness question for gap two as part of the general hierarchy.

## Supplementary independent replay

The following standalone Python verifier uses only exact integers and fractions. It checks the explicit matrix, modulus, residue congruences, cover and positive dual for sizes s=4 through 12; for the three smallest sizes it independently enumerates every bounded integer submultiset of the target and verifies that only the empty and full multisets are balanced. The general proof above handles all sizes without enumeration.

```python
from math import prod
from itertools import product
from fractions import Fraction as F
def solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[i],M[j]=M[j],M[i]
        v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i==j:continue
            v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]
for s in range(4,13):
    d=s-2;D=[2*d-1]*(s-2)+[d+1,d+1]
    A=[[D[i]*(i==j)+int(j==(i+1)%s) for j in range(s)] for i in range(s)]
    det=prod(D)+(-1)**(s-1)
    assert det%d==0
    m=det//d
    r=[0]*s;r[-1]=1
    for j in range(s-2,-1,-1):r[j]=-D[j+1]*r[j+1]
    r=[a%m for a in r]
    assert len(set(r))==s and 0 not in r and r[-1]==1
    assert all(sum(r[i]*A[i][j] for i in range(s))%m==0 for j in range(s))
    f=[F(d-1,d)]*(s-1)+[F(1,d)]
    x=[sum(a*b for a,b in zip(row,f)) for row in A]
    assert all(a.denominator==1 for a in x)
    x=tuple(map(int,x))
    assert x==(2*d-2,)*d+(d,2)
    assert sum(a*b for a,b in zip(r,x))%m==0
    assert sum(f)==d
    z=solve(list(zip(*A)),[1]*s)
    assert min(z)>0
    assert all(sum(z[i]*A[i][j] for i in range(s))==1 for j in range(s))
    assert sum(a*b for a,b in zip(z,x))==d
    if s<=6:
        zero=[b for b in product(*(range(a+1) for a in x))
              if sum(a*c for a,c in zip(r,b))%m==0]
        assert set(zero)=={(0,)*s,x}
    if s==5:
        assert m==667 and r==[400,587,16,663,1] and x==(4,4,4,3,2)
    print(s,m,sum(x),d,d-1)
print("sharp support hierarchy witnesses verified")
```

