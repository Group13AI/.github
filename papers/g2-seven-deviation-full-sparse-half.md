# Full continuous sparse-half theorem for a seven-dimensional coupled-deviation family on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Theorem and exact equality classification

Let G₂ have vertices 0–4 forming a five-cycle, shadow vertex $5+i$ adjacent to outer vertices $i-1,i+1$ modulo five, vertex 10 adjacent to all five shadows, and vertex 11 adjacent to vertices 3,5,6,8. Consider real nonnegative capacities

$$w=(a,u,a,v,a,p,x,b,y,q,c,d),\qquad b=(p+q)/2,$$

subject to $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. For every such capacity vector there exists a fractional half $h$, with $0\le h_i\le w_i$ and $\sum_i h_i=1/2$, whose original graph edge cost

$$C(h)=\sum_{ij\in E(G_2)}h_ih_j$$

is at most $1/50$.

Moreover the minimum is exactly $1/50$ if and only if the capacity vector belongs to one of these two closed equality families:

* **High rectangle:** $a=1/5,p=q=c=d=0,u+x=v+y=1/5$.
* **Low segment:** $a=u=0,v=c=d=1/5,p=4/25,q=2/25,x+y=1/25$.

At every other capacity vector in the defined seven-dimensional family, there is a strictly lower-cost half. All zero-coordinate boundaries of this family are included. This strengthens the earlier [six-dimensional coupled-deviation theorem](g2-coupled-deviations-sparse-half.md) and resolves the strictness obstruction identified in [the extra-shadow deviation study](g2-seven-deviation-sharpness-obstruction.md). It does not cover the entire eleven-dimensional capacity simplex of G₂ and does not settle Erdős problem 128.

The proof uses exact analytic neighborhoods and an independent matched continuous certificate tree. The primary and independent runs each visited **3,184,411** boxes, with **zero unresolved**, using 101,734 analytic leaves and 486,800 strict template leaves. This is an independently completed proof, not a claim based on an unfinished larger tree or on sample fixtures.

## 1. Weighted five-cycle lemma

For arbitrary nonnegative weights totaling one on a five-cycle, let $t$ denote the largest weight of an independent pair. The five independent pair masses sum to two, so $t\ge2/5$. If $t\ge1/2$, a zero-cost half is supported by that pair. Otherwise choose a largest pair with weights $\alpha\le\beta$ and $\alpha+\beta=t$. Each chosen vertex has a private neighbor adjacent to it but not to the other chosen vertex. Excluding one such private neighbor, the other two unchosen vertices form an independent pair of mass at most $t$. Thus the private neighbor has mass at least $1-2t=2(1/2-t)$. Saturate the chosen pair and allocate remaining mass $1/2-t$ to the private neighbor of the smaller selected weight. This gives

$$C\le \alpha(1/2-t)\le (t/2)(1/2-t)=1/50-3M/20-M^2/2,\quad M=t-2/5.$$

If $M>0$ the inequality is strict; $M=0$ forces all independent pair masses to equal $2/5$, so all weights equal $1/5$. In that uniform case, moving mass between any two partial coordinates while preserving their sum gives an affine objective if those vertices are nonadjacent and a concave quadratic if adjacent. One can move to an endpoint without raising cost, until at most one partial coordinate remains. Such a half has two full masses $1/5$ and one partial mass $1/10$. Any three vertices of a five-cycle contain an edge, giving cost at least $1/50$. This bound is attained by two independent full vertices and a partial vertex adjacent to just one. The uniform minimum is therefore exactly $1/50$.

Merging nonadjacent weighted twins with identical neighbors in the positive-capacity support preserves the feasible half masses and their costs: assign their summed half mass to the merged class, and conversely divide any admissible class mass within the original capacities. This observation will give sharpness at both equality families.

## 2. Analytic high-region certificate

Assume $3a+2b\ge1/2$. Let $Q=a+b$, $\delta=c+d=1-5Q$, $s=(p-q)/2$, and $r=3a+2b-1/2=3Q-1/2-b$. Then

$$Q\ge1/6,\quad0\le\delta\le1/6,\quad0\le b\le1/10-3\delta/5,\quad0\le r\le a,$$

with $r-a=2Q-1/2\le-1/10$. Take either explicit half

$$h_A=(a,0,a,0,r,p,0,b,0,q,c,d),\qquad h_B=(r,0,a,0,a,p,0,b,0,q,c,d).$$

Both have mass $1/2$ and satisfy the capacity bounds. At $s=0$ their common cost is

$$C_0=1/50-7\delta/50+3\delta^2/25-b^2+bd+3bc.$$

For $s\ge0$, the cost change of $h_A$ is $s(r+d-a)\le s(1/2-3Q)\le0$, since $d\le1-5Q$. For $s\le0$, the cost change of $h_B$ is $s(a+d-r)\le0$. It suffices to bound

$$C_0-1/50\le-7\delta/50+3\delta^2/25+3b\delta-b^2.$$

If $\delta\le1/21$, the maximum over $b\in[0,1/10-3\delta/5]$ occurs at $b=3\delta/2$ and is $\delta(-7/50+237\delta/100)\le-19\delta/700$. If $\delta\ge1/21$, the maximum occurs at the upper bound and is $-1/100+7\delta/25-51\delta^2/25<0$ (negative leading coefficient and discriminant $-2/625$). When $\delta=0$ the available coefficient is simply $-b^2$, strictly negative unless $b=0$.

At $b=\delta=0$, we have $a=1/5$, $p=q=c=d=0$ and $u+v+x+y=2/5$. The four vertices 1,3,6,8 are independent. Take their full capacities, then add mass $1/10$ to vertex 0 or vertex 4, whichever sees the smaller combined mass. This gives cost $\min(u+x,v+y)/10\le1/50$, strictly unless $u+x=v+y=1/5$. In that last case merge twins 1,6 (neighbors 0,2) and 3,8 (neighbors 2,4) on the support. The result is the uniform weighted five-cycle on classes 0, {1,6}, 2, {3,8}, 4. Its minimum is exactly $1/50$ by Section 1. This proves the high guard including its sharp boundary. In particular the guard applies whenever $a\ge19/100$ (indeed whenever $a\ge1/6$).

## 3. Analytic low-region certificates

We present the guards used by the exact tree. They build on [the uniform weighted-cycle classification and first neighborhood theorem](g2-seven-dimensional-twin-classification-neighborhood.md) and [the widened analytic low-boundary criterion](g2-expanded-low-boundary-criterion.md).

### Entire face $a=0$

On this face, partition the positive support into $V=\{3\}$, $B=\{7,9\}$, $C=\{1,10\}$, $A=\{5,6,8\}$, $D=\{11\}$. The support graph is a subgraph of the complete blow-up of cycle $V-B-C-A-D-V$. Lifting a weighted cycle half respects capacities and cannot increase the quotient cost. Section 1 gives a strict half unless all five group masses are $1/5$.

In that uniform group case, $v=d=1/5$, $c+u=1/5$, $b+q=1/5$, $p+x+y=1/5$ and $u+v+x+y=2b$. Solving gives $b=3/25+u/5,p=4/25+3u/5,q=2/25-u/5,x+y=1/25-3u/5$. Thus $u\le1/15$ and $q\ge1/15$. If $u>0$, saturate C and D and put the remaining $1/10$ in B, including a positive amount at vertex 9. The quotient cost is $1/50$ but the edge 1–9 is absent, so the actual cost is strictly smaller. If $u=0$, the equations give the stated low equality segment. In this case the two twin classes A and B each have mass $1/5$ and their cycle with vertices 3,10,11 is uniform. Merging preserves cost, proving the exact equality.

### Two strict transverse guards

For $a>0$, use all-vertex groups $V=\{3\}$, $B=\{7,9\}$, $C=\{0,1,10\}$, $A=\{5,6,8\}$, $D=\{2,4,11\}$ in the same cyclic order. Every original edge lies in the cycle blow-up except edges 01,12,04, whose total product is at most $J=a^2+2au$. Write group names also for their total weights, and let $M=t-2/5$ for the largest independent class-pair mass $t$.

If $t\ge1/2$ and $J<1/50$, lifting its zero-cost quotient half suffices. Otherwise, if $3M/20\ge J$, the weighted-cycle margin bounds the three extra edges (strict whenever $M>0$). In all other cases used below, $M$ is small. Since independent pair masses sum to two, each lies in $[2/5-4M,2/5+M]$. Each group mass lies in $[1/5-2M,1/5+3M]$: express it as one minus the sum of two independent pair masses covering the remaining four groups, and use the remaining three pair deviations (which sum to its deviation from $1/5$) for the upper bound. In particular saturating the independent groups C,D leaves residual $R=1/2-C-D\in[1/10-M,1/10+4M]$.

First assume $0<a\le1/1000,u\le1/1000,b\ge11/100$. Then $J\le3a/1000$, and $M\ge a/50$ suffices by the quotient margin above. When $M<a/50$, put all $R$ at vertex 7 (its capacity $b$ exceeds the upper bound on $R$); the missing edge 0–7 saves $aR$. The cost is at most

$$(1/5+3M)(1/10+4M)+3a/1000-a(1/10-M)\le1/50-3a/40+31a^2/1250<1/50.$$

Second assume $0<a\le1/400,u\le1/20,b\ge11/100,q\ge1/20$. Now $J\le41/160000$; if $M\ge20J/3$ the quotient margin suffices. Otherwise put $1/20$ of the residual at vertex 9 and $R-1/20$ at vertex 7. Both fit because $M<20J/3\le41/24000$. The missing edges 1–9 and 0–7 save $u/20+a(R-1/20)$. The cost is bounded by

$$\begin{aligned}
&(1/5+3M)(1/10+4M)+J-u/20-a(1/20-M)\\
&<1/50+\left(25/3+(1600/3)J+(20/3)a\right)J-(a+u)/20\\
&<1/50+(17/2)J-(a+u)/20\\
&\le1/50+17a/800+17u/400-(a+u)/20<1/50.
\end{aligned}$$

These prove both strict guards. Including $a=0$ uses the first subsection's non-strict/strict characterization. Thus analytic leaves certified by these bounds are strict away from the low equality segment, and high leaves are strict away from the high rectangle.

## 4. Exact continuous certificate tree

It remains to cover $a\le19/100$. Scale the nine independent group coordinates $(a,p,q,u,v,x,y,c,d)$ by $D=10000$ initially. They are real, not restricted to an integer lattice. The normalization constraints are

$$10a+5p+5q+2c+2d=2D,\qquad -2a-p-q+u+v+x+y=0,$$

and their redundant combination is $5(u+v+x+y)+2(c+d)=2D$. The root box has integer lower bounds zero and integer upper vector $(1900,4000,4000,4000,4000,4000,4000,10000,10000)$; every feasible point in the region lies inside it.

For any linear equality $e\cdot z=T$ and closed box $[l,h]$, put $L_e=\sum_i\min(e_i l_i,e_i h_i)$ and $U_e=\sum_i\max(e_i l_i,e_i h_i)$. If $T$ is outside this range, the box is empty. Otherwise

$$T-U_e+\max(e_i l_i,e_i h_i)\le e_i z_i\le T-L_e+\min(e_i l_i,e_i h_i).$$

For each nonzero coefficient divide by it, reversing bounds for negative coefficients, take floor on the lower bound and ceiling on the upper, and intersect with the current box. This is outward enclosure, so no feasible real point is discarded. The program applies the three equations sequentially for at most four rounds or until bounds stabilize. Each tightening is individually safe, so early stopping is harmless. Boxes are not discretizations of the capacity domain.

After tightening, apply any of the analytic guards in Sections 2–3 if every point in the box satisfies its inequalities (using the tightened lower or upper bounds as appropriate). These are exactly checked integer conditions, with no floating-point comparisons. An analytic leaf thus covers its entire continuous feasible box.

### Actual-edge mask templates

The distinct 41 masks from [the complementary quotient-mask experiment](g2-quotient-complementarity-and-analytic-high-region.md) give another finite exact sufficient certificate library. Its selection only affects search order, not validity. The nine compact masks learned on a separate fixture bank are tried first, then all remaining masks (full fallback), and then the ordinary direct witness search if none succeeds.

For the tightened group box, double each scaled vertex capacity to represent the middle shadow average $b=(p+q)/2$ exactly. Denote resulting integer lower/upper vectors $l',h'$, with nominal normalized total $2D$ and half mass $D$. For a mask $S$ set

$$t=\max(\sum_{i\in S}l'_i,\ 2D-\sum_{i\notin S}h'_i),\quad R=\max(0,D-t),\quad J_S=\sum_{ij\in E,\ i,j\in S}h'_i h'_j.$$

If $R=0$, any feasible capacity in the box has mask mass at least $D$, and any half supported in the mask has cost at most $J_S/(2D)^2$. If $R>0$ and an outside vertex $j$ has $l'_j\ge R$, use the same mask-only half when actual mask mass is at least $D$; otherwise saturate the mask and put its remaining mass (at most $R$) at $j$. The worst cost numerator is at most

$$J_S+R\sum_{i\in S:ij\in E}h'_i.$$

Each term bounds a nonnegative product and the constructed half is feasible for every real point, including fractional mass. Accept the leaf only if this exact upper bound is strictly below $(2D)^2/50$. Thus a mask leaf cannot hide an equality case. No assumption about optimal masks or completeness of the finite library is used.

### Direct witness fallback and continuous subdivisions

Expand the tightened lower group vector into twelve integer vertex capacities, taking the floor of the average $(p+q)/2$ at vertex 7. Every real feasible capacity in the box dominates this vector. Enumerate all saturated-vertex masks and at most one additional partial vertex to construct an integer half of mass $D/2$. Verify exact mass, nonnegativity, each capacity bound and all 24 edge products, accepting only when the numerator is strictly below $D^2/50$. Again this is a sufficient direct search, not an assertion that all optima must take this form.

If no analytic, mask or direct leaf applies, split the first coordinate attaining largest weighted width $(6,3,3,2,2,2,2,2,2)_i(h_i-l_i)$ among widths exceeding one. Split at the integer midpoint with the midpoint included in both children, exactly covering the continuous box. If all widths are at most one, the program can upscale the same box by a factor of ten (to scale at most 1000 times the original), preserving its real region and all exact inequalities. If still unresolved, it fails rather than claiming closure. In the actual completed experiment no local upscaling was needed. All bounds and costs use signed 64-bit integers where products require them.

## 5. Independent exact completion

The primary computes mask masses and costs for the direct fallback by subset dynamic programming. The independent implementation computes them by direct summation over precomputed static vertex lists and internal-edge lists, without using subset-mass or subset-cost DP. Every constructed direct half is separately checked against the original graph edges and capacity bounds. Both start from the root in separate directories and use the same deterministic continuous subdivision and exact analytic/template checks. Neither depends on the unfinished older independent replay. Both completed with these exact counts:

| Measure | Exact count |
|---|---:|
| Visited boxes | 3,184,411 |
| Direct strict leaves | 1,003,672 |
| Complementary mask strict leaves | 486,800 |
| Analytic leaves | 101,734 |
| Inherited leaves | 0 |
| Empty leaves | 0 |
| Pending/unresolved boxes | 0 |
| Local integer-scale refinements | 0 |
| Largest standardized direct numerator (denominator $10^{14}$) | 1,999,999,000,000 |
| Largest standardized mask bound (denominator $4\cdot10^{14}$) | 7,999,996,000,000 |

The exact binary tree identity is $3184411+1=2(1003672+486800+101734)$. All direct/template leaves are strict; analytic leaves are strict outside the two known equality families. The high-region proof covers all capacity weights above the root's $a$ range. Together with the two exact equality constructions, this proves the theorem and exhaustive strictness characterization for the specified family. No unresolved corner is omitted.

The older v4 primary tree had 64,939,491 visits with the narrower analytic guards and no complementary mask fallback. The improved proof has 95.10% fewer visits, with the older independent replay left untouched. Observed primary and independent v5 runtimes were 132.16 and 129.44 seconds, respectively; these times are not controlled hardware benchmarks. The exact node-count comparison is independent of timing.

## Next falsifiable question

Can the full seven-dimensional result be extended by allowing one further independent deviation among the three unchanged outer vertices or among the three used shadow vertices? The next evidence must first classify new weighted-twin five-cycle equality supports, check exact witnesses near every such stratum, and independently close any remaining continuous region. New equality cases must be retained rather than mistaken for grid failures or claimed strictness. No implication for arbitrary G₂ weights is assumed.

## Reproduction

The sources below are standalone C++17 implementations; compile `g++ -O3 -std=c++17 source.cpp -o verifier`, then execute `./verifier 1900` in a separate working directory for each. Each writes its own `state.txt`; the optional argument `resume` uses that directory's saved frontier. The independent experiment should be run from the root without `resume`. The expected completion prefix is `COMPLETE 1900 3184411 1003672 0 0 1999999000000 refined 0 analytic 101734 templated 486800 template_max 7999996000000`. Timing is incidental. No external libraries are needed; the analytic guards are proved above.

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
using W=std::array<int,12>;using B=std::array<int,9>;struct Box{B l,u;int scale=1;};
const std::vector<int> masks={3095,363,1035,2709,3221,2197,3093,165,3205,3077,489,361,425,297,1033,481,993,2710,3606,2582,3094,362,874,330,842,1034,594,3602,3090,994,866,3732,2708,3220,3604,3092,488,1000,360,872,992};
const std::vector<int> route={32,20,12,27,16,31,2,17,24,0,1,3,4,5,6,7,8,9,10,11,13,14,15,18,19,21,22,23,25,26,28,29,30,33,34,35,36,37,38,39,40};
constexpr int MAXS=1000;int D=10000,T=5000;long long limit=2000000;
const B mult={6,3,3,2,2,2,2,2,2};
const B e1={10,5,5,0,0,0,0,2,2},e2={-2,-1,-1,1,1,1,1,0,0},e3={0,0,0,5,5,5,5,2,2};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096];long long cost[4096];std::vector<int> order;
int fdiv(int a,int b){assert(b>0);return a/b-(a<0&&a%b!=0);}int cdiv(int a,int b){return -fdiv(-a,b);}
bool tighten(B& l,B& u,const B& e,int target){int lo=0,hi=0;for(int i=0;i<9;++i){lo+=e[i]*(e[i]>=0?l[i]:u[i]);hi+=e[i]*(e[i]>=0?u[i]:l[i]);}if(lo>target||hi<target)return false;B a=l,b=u;for(int i=0;i<9;++i){if(!e[i])continue;int mi=e[i]*(e[i]>0?l[i]:u[i]),ma=e[i]*(e[i]>0?u[i]:l[i]);int loq=target-hi+ma,hiq=target-lo+mi;int nl,nu;if(e[i]>0){nl=fdiv(loq,e[i]);nu=cdiv(hiq,e[i]);}else{nl=fdiv(-hiq,-e[i]);nu=cdiv(-loq,-e[i]);}a[i]=std::max(l[i],nl);b[i]=std::min(u[i],nu);if(a[i]>b[i])return false;}l=a;u=b;return true;}
W expand(B a){W w={a[0],a[3],a[0],a[4],a[0],a[1],a[5],(a[1]+a[2])/2,a[6],a[2],a[7],a[8]};return w;}
long long witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 for(int m=1;m<4096;++m){int i=bits[m],r=m&(m-1);ms[m]=ms[r]+w[i];cost[m]=cost[r]+1LL*w[i]*ms[adj[i]&r];}
 auto check=[&](int m,int j,int r,long long z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);long long exact=0;for(auto [u,v]:E)exact+=1LL*h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int r=T-ms[m];if(r<0||r>largest||cost[m]>=limit)continue;if(r==0)return check(m,-1,0,cost[m]);for(int y=4095^m;y;y&=y-1){int j=bits[y];if(r>w[j])continue;long long z=cost[m]+1LL*r*ms[m&adj[j]];if(z<limit)return check(m,j,r,z);}}return -1;}
W expand2(B a){W w={2*a[0],2*a[3],2*a[0],2*a[4],2*a[0],2*a[1],2*a[5],a[1]+a[2],2*a[6],2*a[2],2*a[7],2*a[8]};return w;}
long long maskcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;for(int index:route){int m=masks[index],l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)continue;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0,0,0,0},{cap,4000,4000,4000,4000,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();
 auto checkpoint=[&](){std::ofstream f("state.txt.tmp");f<<cap<<' '<<nodes<<' '<<direct<<' '<<empty<<' '<<maximum<<' '<<refined<<' '<<analytic<<' '<<templated<<' '<<template_max<<' '<<stack.size()<<'\n';for(auto &b:stack){for(int x:b.l)f<<x<<' ';for(int x:b.u)f<<x<<' ';f<<b.scale<<'\n';}f.close();std::rename("state.txt.tmp","state.txt");}; if(argc>2&&std::string(argv[2])=="resume"){int saved;size_t n;std::ifstream f("state.txt");f>>saved>>nodes>>direct>>empty>>maximum>>refined>>analytic>>templated>>template_max>>n;assert(f&&saved==cap&&nodes+1==2*(direct+empty+analytic+templated)+n);stack.resize(n);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(b.scale==1||b.scale==10||b.scale==100||b.scale==1000);}assert(f);}while(!stack.empty()){if(nodes%100000==0)checkpoint();auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if(3*g[0]+g[1]+g[2]>=D/2||(h[0]<=D/400&&h[3]<=D/20&&g[1]+g[2]>=22*D/100&&g[2]>=D/20)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 checkpoint();assert(nodes+1==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Independent direct-incidence-sum verifier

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
using W=std::array<int,12>;using B=std::array<int,9>;struct Box{B l,u;int scale=1;};
const std::vector<int> masks={3095,363,1035,2709,3221,2197,3093,165,3205,3077,489,361,425,297,1033,481,993,2710,3606,2582,3094,362,874,330,842,1034,594,3602,3090,994,866,3732,2708,3220,3604,3092,488,1000,360,872,992};
const std::vector<int> route={32,20,12,27,16,31,2,17,24,0,1,3,4,5,6,7,8,9,10,11,13,14,15,18,19,21,22,23,25,26,28,29,30,33,34,35,36,37,38,39,40};
constexpr int MAXS=1000;int D=10000,T=5000;long long limit=2000000;
const B mult={6,3,3,2,2,2,2,2,2};
const B e1={10,5,5,0,0,0,0,2,2},e2={-2,-1,-1,1,1,1,1,0,0},e3={0,0,0,5,5,5,5,2,2};
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int adj[12],bits[4096],edgecount[4096],ms[4096];long long cost[4096];std::vector<int> order;
int fdiv(int a,int b){assert(b>0);return a/b-(a<0&&a%b!=0);}int cdiv(int a,int b){return -fdiv(-a,b);}
bool tighten(B& l,B& u,const B& e,int target){int lo=0,hi=0;for(int i=0;i<9;++i){lo+=e[i]*(e[i]>=0?l[i]:u[i]);hi+=e[i]*(e[i]>=0?u[i]:l[i]);}if(lo>target||hi<target)return false;B a=l,b=u;for(int i=0;i<9;++i){if(!e[i])continue;int mi=e[i]*(e[i]>0?l[i]:u[i]),ma=e[i]*(e[i]>0?u[i]:l[i]);int loq=target-hi+ma,hiq=target-lo+mi;int nl,nu;if(e[i]>0){nl=fdiv(loq,e[i]);nu=cdiv(hiq,e[i]);}else{nl=fdiv(-hiq,-e[i]);nu=cdiv(-loq,-e[i]);}a[i]=std::max(l[i],nl);b[i]=std::min(u[i],nu);if(a[i]>b[i])return false;}l=a;u=b;return true;}
W expand(B a){W w={a[0],a[3],a[0],a[4],a[0],a[1],a[5],(a[1]+a[2])/2,a[6],a[2],a[7],a[8]};return w;}
std::array<std::array<unsigned char,12>,4096> vertices;std::array<std::array<unsigned char,24>,4096> internal;int nv[4096],ne[4096];
void init_direct_lists(){for(int m=0;m<4096;++m){for(int j=0;j<12;++j)if(m>>j&1)vertices[m][nv[m]++]=j;for(int e=0;e<(int)E.size();++e){auto [u,v]=E[e];if((m>>u&1)&&(m>>v&1))internal[m][ne[m]++]=e;}}}
long long witness(B g){W w=expand(g);if(std::accumulate(w.begin(),w.end(),0)<T)return -1;int largest=*std::max_element(w.begin(),w.end());
 auto check=[&](int m,int j,int r,long long z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);long long exact=0;for(auto [u,v]:E)exact+=1LL*h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int used=0;for(int k=0;k<nv[m];++k)used+=w[vertices[m][k]];int r=T-used;if(r<0||r>largest)continue;long long z0=0;for(int k=0;k<ne[m];++k){auto [u,v]=E[internal[m][k]];z0+=1LL*w[u]*w[v];}if(z0>=limit)continue;if(r==0)return check(m,-1,0,z0);for(int j=0;j<12;++j){if((m>>j&1)||r>w[j])continue;int neigh=0;for(int t=m&adj[j];t;t&=t-1)neigh+=w[__builtin_ctz(t)];long long z=z0+1LL*r*neigh;if(z<limit)return check(m,j,r,z);}}return -1;}
W expand2(B a){W w={2*a[0],2*a[3],2*a[0],2*a[4],2*a[0],2*a[1],2*a[5],a[1]+a[2],2*a[6],2*a[2],2*a[7],2*a[8]};return w;}
long long maskcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;for(int index:route){int m=masks[index],l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)continue;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}}return -1;}
int main(int argc,char**argv){init_direct_lists();int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 std::vector<Box> stack{{{0,0,0,0,0,0,0,0,0},{cap,4000,4000,4000,4000,4000,4000,10000,10000}}};uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();
 auto checkpoint=[&](){std::ofstream f("state.txt.tmp");f<<cap<<' '<<nodes<<' '<<direct<<' '<<empty<<' '<<maximum<<' '<<refined<<' '<<analytic<<' '<<templated<<' '<<template_max<<' '<<stack.size()<<'\n';for(auto &b:stack){for(int x:b.l)f<<x<<' ';for(int x:b.u)f<<x<<' ';f<<b.scale<<'\n';}f.close();std::rename("state.txt.tmp","state.txt");}; if(argc>2&&std::string(argv[2])=="resume"){int saved;size_t n;std::ifstream f("state.txt");f>>saved>>nodes>>direct>>empty>>maximum>>refined>>analytic>>templated>>template_max>>n;assert(f&&saved==cap&&nodes+1==2*(direct+empty+analytic+templated)+n);stack.resize(n);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(b.scale==1||b.scale==10||b.scale==100||b.scale==1000);}assert(f);}while(!stack.empty()){if(nodes%100000==0)checkpoint();auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if(3*g[0]+g[1]+g[2]>=D/2||(h[0]<=D/400&&h[3]<=D/20&&g[1]+g[2]>=22*D/100&&g[2]>=D/20)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 checkpoint();assert(nodes+1==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```
