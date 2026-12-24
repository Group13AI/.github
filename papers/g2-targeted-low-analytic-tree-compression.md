# Exact elimination of refinement-heavy low equality neighborhoods by analytic leaves on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

This answers the follow-up from [the Pareto mask invariant and tree-compression paper](g2-pareto-mask-invariant-tree-compression.md): can a broader low-boundary analytic guard eliminate the refinement-heavy subtrees near the low weighted-cycle equality segment? Six disjoint targeted continuous boxes are tested, including both endpoints and four interior positions. The original seven-dimensional verifier's exact baseline census is compared against the expanded analytic guard from [the low-boundary criterion](g2-expanded-low-boundary-criterion.md). All six baseline results and all six expanded-guard results are independently reconstructed. The baseline total of 3,183,914 visits is reduced to six analytic leaves, without discretizing real capacities. This is a local matched fixture result, not a universal reduction ratio or a substitute for the original complete independent root replay.

## Exact guard and fixtures

The capacity variables are $(a,p,q,u,v,x,y,c,d)$, with $b=(p+q)/2$, $u+v+x+y=2(a+b)$, and $5a+5b+c+d=1$. The previously proved expanded strict neighborhood requires $0<a\le1/400$, $u\le1/20$, $b\ge11/100$, $q\ge1/20$; the entire face $a=0$ already has a non-strict theorem including the equality segment. Thus any capacity box whose upper bounds satisfy $h_a\le1/400,h_u\le1/20$ and lower bounds satisfy $(\ell_p+\ell_q)/2\ge11/100,\ell_q\ge1/20$ is analytically certified, including both $a=0$ and $a>0$. No direct half enumeration or local integer refinement is needed for that box.

In scale 10,000, the low equality segment has centers $(0,1600,800,0,2000,x,400-x,2000,2000)$ for $0\le x\le400$. Select centers $x=0,80,160,240,320,400$, and radii $12,15,20,20,15,12$ in all nine coordinates (lower bounds truncated at zero). The boxes have disjoint interiors because successive $x$ intervals are separated. Each contains its exact equality center and lies entirely in the expanded analytic guard, while not lying entirely in the original narrow guard $a,u\le1/1000,b\ge11/100$.

Baseline and expanded arms use the same deterministic three-equation tightening, integer outward rounding, subset-DP witness evaluator, local-scale refinement and bisection rules; only the expanded analytic guard is added before witness search in the latter. Each is independently reconstructed with a direct-sum witness evaluator. To avoid repeated finite-test timeouts, the final independent implementation precomputes for each mask its saturated-vertex and internal-edge lists, and sums those lists directly against the current capacity vector. It does not use subset-mass or subset-cost dynamic programming. The actual half is independently checked against all coordinate bounds, exact mass and all graph edge products before acceptance. Previously completed unaccelerated direct-sum runs match the accelerated replay exactly. Three initial baseline direct-sum controls timed out at 45 seconds; these are retained as original timeout logs, not interpreted as completed proofs. All were subsequently replayed from the root with the independent incidence-list implementation and completed exactly.

## Results

| Root | Center x (scale 10,000) | Radius | Baseline visits | Baseline direct | Baseline analytic | Baseline local refinements | Expanded visits |
|---|---:|---:|---:|---:|---:|---:|---:|
| near-0 | 0 | 12 | 97,333 | 43,693 | 4,974 | 7,088 | 1 |
| near-1 | 80 | 15 | 615,333 | 279,338 | 28,329 | 31,273 | 1 |
| near-2 | 160 | 20 | 859,035 | 429,057 | 461 | 44,480 | 1 |
| near-3 | 240 | 20 | 869,065 | 434,071 | 462 | 45,115 | 1 |
| near-4 | 320 | 15 | 641,093 | 291,136 | 29,411 | 31,824 | 1 |
| near-5 | 400 | 12 | 102,055 | 45,748 | 5,280 | 7,480 | 1 |

All six baseline trees have zero empty and pending boxes; their aggregate census is $N=3,183,914,D=1,523,043,A=68,917$, and $N+6=2(D+A)$. Total local integer-scale refinements are 167,260. Every expanded tree has exactly one analytic leaf, so the combined alternative has six visits, six analytic leaves, zero direct leaves, zero refinements and no pending cases. All 12 primary/independent arm counts and standardized maximum cost numerators match; the baseline's largest strict direct numerator is 1,999,999,980,000 on denominator $10^{14}$. The expanded leaves use the proven non-strict face/strict neighborhood theorem, not a rounded cost claim at equality.

The reduction on these deliberately targeted roots is $1-6/3183914\approx99.99981\%$. This demonstrates why exact equality analysis can remove the source of scale-refinement explosion. All boxes were selected inside the new guard, so this number must not be generalized to arbitrary weighted regions or the entire original proof tree. The original live independent replay remains unchanged.

## Next falsifiable question

Can a separate root-to-leaf certificate experiment combining the expanded high guard $3a+2b\ge1/2$, expanded low-boundary guard, compact exact mask templates with full fallback, and original direct witness fallback cover the entire seven-dimensional region with substantially fewer visits than the 64,939,491-node primary tree? It needs an independent root replay, exact leaf-count checks and retention of any unresolved boxes. Do not replace or interrupt the existing independent replay in order to test it.

## Reproduction

Compile `tree-near.cpp` and `tree-near-replay-fast.cpp` below with `g++ -O3 -std=c++17`. For each root, write `fixture.txt` with root count 1 followed by its nine lower bounds, nine upper bounds, and scale factor 1. Run each executable with `1900 0` (baseline) and `1900 6` (expanded low guard). Compare all completion fields before timing. The analytic guards depend on the earlier proved low-region and high-region theorems; no preceding computational result is inherited.

### Primary tree-near.cpp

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
const std::vector<int> compact={32,20,12,27,16,31,2,17,24};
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
long long maskcert(B g,B h,int mode){if(!mode)return -1;W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;auto test=[&](int m)->long long{int l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)return -1;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}return -1;};if(mode==1){for(int i:compact){auto z=test(masks[i]);if(z>=0)return z;}}else for(int m:masks){auto z=test(m);if(z>=0)return z;}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 int mode=argc>2?std::stoi(argv[2]):0;std::ifstream f("fixture.txt");int roots;f>>roots;assert(f&&roots>0);std::vector<Box> stack(roots);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(f&&b.scale>0);}uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();while(!stack.empty()){auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if((mode>=3&&3*g[0]+g[1]+g[2]>=D/2)||(mode>=6&&h[0]<=D/400&&h[3]<=D/20&&g[1]+g[2]>=22*D/100&&g[2]>=D/20)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h,mode>=6?mode-6:mode>=3?mode-3:mode);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 assert(nodes+roots==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Independent tree-near-replay-fast.cpp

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
const std::vector<int> compact={32,20,12,27,16,31,2,17,24};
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
long long maskcert(B g,B h,int mode){if(!mode)return -1;W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;auto test=[&](int m)->long long{int l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)return -1;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}return -1;};if(mode==1){for(int i:compact){auto z=test(masks[i]);if(z>=0)return z;}}else for(int m:masks){auto z=test(m);if(z>=0)return z;}return -1;}
int main(int argc,char**argv){init_direct_lists();int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 int mode=argc>2?std::stoi(argv[2]):0;std::ifstream f("fixture.txt");int roots;f>>roots;assert(f&&roots>0);std::vector<Box> stack(roots);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(f&&b.scale>0);}uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();while(!stack.empty()){auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if((mode>=3&&3*g[0]+g[1]+g[2]>=D/2)||(mode>=6&&h[0]<=D/400&&h[3]<=D/20&&g[1]+g[2]>=22*D/100&&g[2]>=D/20)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h,mode>=6?mode-6:mode>=3?mode-3:mode);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 assert(nodes+roots==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Exact fixture inputs

```json
[
  {
    "root": "near-0",
    "center": [
      0,
      1600,
      800,
      0,
      2000,
      0,
      400,
      2000,
      2000
    ],
    "radius": 12,
    "lower": [
      0,
      1588,
      788,
      0,
      1988,
      0,
      388,
      1988,
      1988
    ],
    "upper": [
      12,
      1612,
      812,
      12,
      2012,
      12,
      412,
      2012,
      2012
    ]
  },
  {
    "root": "near-1",
    "center": [
      0,
      1600,
      800,
      0,
      2000,
      80,
      320,
      2000,
      2000
    ],
    "radius": 15,
    "lower": [
      0,
      1585,
      785,
      0,
      1985,
      65,
      305,
      1985,
      1985
    ],
    "upper": [
      15,
      1615,
      815,
      15,
      2015,
      95,
      335,
      2015,
      2015
    ]
  },
  {
    "root": "near-2",
    "center": [
      0,
      1600,
      800,
      0,
      2000,
      160,
      240,
      2000,
      2000
    ],
    "radius": 20,
    "lower": [
      0,
      1580,
      780,
      0,
      1980,
      140,
      220,
      1980,
      1980
    ],
    "upper": [
      20,
      1620,
      820,
      20,
      2020,
      180,
      260,
      2020,
      2020
    ]
  },
  {
    "root": "near-3",
    "center": [
      0,
      1600,
      800,
      0,
      2000,
      240,
      160,
      2000,
      2000
    ],
    "radius": 20,
    "lower": [
      0,
      1580,
      780,
      0,
      1980,
      220,
      140,
      1980,
      1980
    ],
    "upper": [
      20,
      1620,
      820,
      20,
      2020,
      260,
      180,
      2020,
      2020
    ]
  },
  {
    "root": "near-4",
    "center": [
      0,
      1600,
      800,
      0,
      2000,
      320,
      80,
      2000,
      2000
    ],
    "radius": 15,
    "lower": [
      0,
      1585,
      785,
      0,
      1985,
      305,
      65,
      1985,
      1985
    ],
    "upper": [
      15,
      1615,
      815,
      15,
      2015,
      335,
      95,
      2015,
      2015
    ]
  },
  {
    "root": "near-5",
    "center": [
      0,
      1600,
      800,
      0,
      2000,
      400,
      0,
      2000,
      2000
    ],
    "radius": 12,
    "lower": [
      0,
      1588,
      788,
      0,
      1988,
      388,
      0,
      1988,
      1988
    ],
    "upper": [
      12,
      1612,
      812,
      12,
      2012,
      412,
      12,
      2012,
      2012
    ]
  }
]
```

### Exact matched output data

```json
[
  {
    "root": "near-0",
    "arms": [
      [
        97333,
        43693,
        0,
        4974,
        0,
        7088,
        2.03554,
        5.69245
      ],
      [
        1,
        0,
        0,
        1,
        0,
        0,
        2.2144e-05,
        2.0441e-05
      ]
    ]
  },
  {
    "root": "near-1",
    "arms": [
      [
        615333,
        279338,
        0,
        28329,
        0,
        31273,
        10.2631,
        38.2608
      ],
      [
        1,
        0,
        0,
        1,
        0,
        0,
        1.8368e-05,
        2.6069e-05
      ]
    ]
  },
  {
    "root": "near-2",
    "arms": [
      [
        859035,
        429057,
        0,
        461,
        0,
        44480,
        14.5183,
        52.3983
      ],
      [
        1,
        0,
        0,
        1,
        0,
        0,
        2.1743e-05,
        2.7131e-05
      ]
    ]
  },
  {
    "root": "near-3",
    "arms": [
      [
        869065,
        434071,
        0,
        462,
        0,
        45115,
        14.5399,
        25.7508
      ],
      [
        1,
        0,
        0,
        1,
        0,
        0,
        2.3926e-05,
        2.1232e-05
      ]
    ]
  },
  {
    "root": "near-4",
    "arms": [
      [
        641093,
        291136,
        0,
        29411,
        0,
        31824,
        24.0792,
        20.5829
      ],
      [
        1,
        0,
        0,
        1,
        0,
        0,
        2.664e-05,
        1.9148e-05
      ]
    ]
  },
  {
    "root": "near-5",
    "arms": [
      [
        102055,
        45748,
        0,
        5280,
        0,
        7480,
        2.42539,
        2.90942
      ],
      [
        1,
        0,
        0,
        1,
        0,
        0,
        2.3565e-05,
        3.1788e-05
      ]
    ]
  }
]
```
