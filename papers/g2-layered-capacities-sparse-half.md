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
