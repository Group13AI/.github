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
