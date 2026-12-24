# Continuous G₂ sparse-half certificate at capacity floor 0.057

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0575 paper](g2-sparse-half-minimum-0575.md). For every real vector $w$ with $w_v ≥ 57/1000 = 0.057$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0575**, whose 16,389,563-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(316/310)^{11} ≈ 1.2348$, roughly 23.5%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 570 and use the upper gates

```
U = (1508,1508,1171,1562,1171,1171,1171,1171,1171,1171,1562,1171).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 570 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,998,990. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[570,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 575, apply the previously proved floor-0.0575 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least seven edges, its saturated edge cost is at least 7 × 570² = 2,274,300, exceeding the threshold; such masks need not be tried. Six edges give only 6 × 570² = 1,949,400, so six-edge masks remain admitted. The code filters by the actual bound, retaining 2,167 candidate masks. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 21,903,579 |
| Directly certified leaves | 8,489,174 |
| Leaves inherited from previous 0.0575 theorem | 2,462,616 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,998,990 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-057.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-057.cpp -o verify-g2-minimum-057
./verify-g2-minimum-057
```

The only logical proof dependency is the prior published floor-0.0575 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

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
const int threshold=2000000,total=10000,half=5000,base=570,previous=575;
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
 W lower,upper={1508,1508,1171,1562,1171,1171,1171,1171,1171,1171,1562,1171}; lower.fill(base);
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
 assert(nodes==21903579&&direct==8489174&&inherited==2462616&&empty==0&&largest==1999999&&max_gate==1998990);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

