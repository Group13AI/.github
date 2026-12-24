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
