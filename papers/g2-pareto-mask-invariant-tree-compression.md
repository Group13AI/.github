# Exact Pareto mask invariant and complementary analytic tree compression on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

This paper answers a falsifiable follow-up to [the near-C5 quotient-complementarity experiments](g2-quotient-complementarity-and-analytic-high-region.md): can a small algebraic mask signature preserve exact certificate selection, and can compact mask guards shrink exact continuous capacity-box trees? We prove an exact componentwise dominance relation, test it on 8,192 rational fixture boxes, and independently reproduce matched adaptive trees on 11 frozen and 18 stratified roots. A combined high-region analytic guard and mask family greatly reduces some fixture trees, with a negative middle-stratum control. These are completed scoped experiments; they do not establish a universal reduction ratio, alter the active seven-dimensional independent replay, or settle arbitrary G₂ weights or Erdős problem 128.

## 1. A coordinatewise Pareto invariant

The 20 minimal-bad-edge five-cycle quotient maps of the predecessor paper yield 41 distinct vertex masks $S$ that are unions of independent quotient classes. For a normalized capacity box, let $\ell_i,h_i$ be lower and upper bounds on vertex capacities. Define

$$t_S=\max\left(\sum_{i\in S}\ell_i,1-\sum_{i\notin S}h_i\right),\qquad r_S=\max(0,1/2-t_S),$$

$$J_S=\sum_{ij\in E(G_2),i,j\in S}h_ih_j.$$

When $r_S>0$, let $N_S$ be the minimum of $\sum_{i\in S:ij\in E}h_i$ over outside vertices $j\notin S$ with $\ell_j\ge r_S$. If no such $j$ exists, the single-partial template is ineligible. When $r_S=0$, set $N_S=0$. The predecessor's explicit half construction proves that $J_S+r_SN_S$ is a safe whole-box cost upper bound: take the half inside $S$ alone if its actual mass reaches one half; otherwise saturate $S$ and add the residual to the indicated vertex.

The triple $(r_S,J_S,N_S)$ is a nonnegative algebraic signature. If another eligible mask $T$ has $r_T\le r_S$, $J_T\le J_S$, $N_T\le N_S$, then

$$J_T+r_TN_T\le J_S+r_SN_S.$$

Therefore componentwise dominated signatures may be omitted without changing the minimum exact upper bound or the existence of a strict certificate in this mask family. Equal triples may be represented by one mask. This is an algebraic guarantee for **this certificate family**, not a claim that the family contains every possible half or that computing the Pareto frontier is free.

## 2. Exact signature and compact trained-family test

Use the predecessor's independently seeded 1,024-center banks (13 and 773), each with four coordinate box radii, yielding 4,096 boxes per bank. Compute all eligible signatures and remove dominated or duplicate triples. An exact integer comparison verifies that the minimum score and strict-certificate existence are unchanged in every tested box; the two banks each have 4,093 strict certificates within the 41-mask single-partial family.

| Bank | Average eligible masks | Average Pareto masks | Median Pareto masks | Maximum Pareto masks |
|---|---:|---:|---:|---:|
| 13 | 36.6533 | 2.1023 | 1 | 20 |
| 773 | 36.5300 | 2.1873 | 1 | 18 |

A separate greedy set-cover experiment chooses masks by training-bank coverage only, breaking ties by fixed mask index. It gives the nine-mask order `[32,20,12,27,16,31,2,17,24]` in the lexicographically sorted 41-mask library. Test the selected sequence without adaptation on bank 773:

| Selected masks | Training strict certificates | Held-out strict certificates |
|---:|---:|---:|
| 1 | 3500 | 3436 |
| 2 | 3858 | 3859 |
| 3 | 4045 | 4013 |
| 4 | 4068 | 4034 |
| 5 | 4085 | 4074 |
| 6 | 4089 | 4082 |
| 7 | 4091 | 4084 |
| 8 | 4092 | 4084 |
| 9 | 4093 | 4090 |

The nine masks cover every training case covered by the full library but miss three of its held-out certificates (4,090 versus 4,093). On the separately frozen 35 large pending boxes, the compact family certifies only three of the full library's eight. Thus learned compact routing is a heuristic; retaining full fallback is essential if all full-family certificates are desired. The algebraic Pareto rule is exact; the compact trained subset is not an exact universal replacement.

## 3. Matched continuous-tree experiment

Use a standalone fixture variant of the seven-dimensional exact continuous certifier. The original baseline tightens the same three linear normalization equations, uses the pre-existing strictly checked direct witness and low-region analytic guard, and splits the largest weighted group width at an integer midpoint. Near an unresolved width-one box it may refine integer scale by factors of ten, never approximating the underlying real capacity domain. The variant adds the explicit mask upper-bound guard **before** the direct witness search. Its template checks use twice the current integer mass scale to represent vertex 7's averaged shadow capacity exactly. The success threshold is strict and all products use 64-bit integers.

Six arms use precisely the same normalization, branching, and direct fallback:

0. Baseline, no new mask or high guard.
1. The nine fixed compact masks, then baseline fallback.
2. The full 41 masks, then baseline fallback.
3. The strengthened analytic high guard $3a+2b\ge1/2$ (proved in the predecessor paper), then baseline fallback.
4. High guard plus compact masks.
5. High guard plus full masks.

For each completed fixture tree with $R$ supplied roots, the verifier checks $N+R=2(D+E+A+M)$, where $D$ is direct witnesses, $E$ empty leaves, $A$ analytic leaves and $M$ template leaves. The direct witness maximum remains strictly below 2,000,000,000,000 on denominator $10^{14}$; a template maximum is below 8,000,000,000,000 on denominator $4\cdot10^{14}$. Analytic leaves use exact proven guards rather than finite-grid estimates. Each fixture arm is replayed from its roots with an independent direct-sum witness function instead of the subset-DP witness function; all exact censuses, maximum numerators and refinement counts must match. This tests the new guards without changing the live seven-dimensional replay.

### Frozen replay subtrees

Choose 11 roots from the separately frozen 35-box frontier, including roots directly covered by new masks and noncovered controls. The roots have disjoint interiors because they are different pending boxes of a single binary covering frontier. All 66 fixture-arm completions match independently.

| Root | Baseline | Compact | Full | High | High+compact | High+full |
|---|---:|---:|---:|---:|---:|---:|
| root-12 | 1 | 1 | 1 | 1 | 1 | 1 |
| root-13 | 1 | 1 | 1 | 1 | 1 | 1 |
| root-21 | 6,577 | 6,533 | 6,511 | 243 | 243 | 243 |
| root-26 | 22,581 | 20,437 | 20,425 | 229 | 215 | 215 |
| root-28 | 10,745 | 9,789 | 9,721 | 119 | 111 | 111 |
| root-29 | 5,305 | 4,247 | 4,183 | 67 | 59 | 59 |
| root-30 | 1,157 | 685 | 685 | 27 | 19 | 19 |
| root-31 | 1 | 1 | 1 | 1 | 1 | 1 |
| root-32 | 99 | 23 | 23 | 1 | 1 | 1 |
| root-33 | 9 | 1 | 1 | 1 | 1 | 1 |
| root-34 | 7 | 1 | 1 | 1 | 1 | 1 |

The aggregate visit counts are 46,483 / 41,719 / 41,553 / 691 / 653 / 653. Compact alone reduces visits by 10.25%, full by 10.61%; the compact masks retain 96.6% of the full node reduction on these roots. High guard alone reduces 98.51%, combined guards 98.60%. The two final 653-node arms have 86 direct,19 template,227 analytic leaves (compact), and 84 direct,21 template,227 analytic (full). There are zero empty, pending or refined boxes in the completed aggregate. Observed primary wall times for the first three arms were 1.92,1.59,1.81 seconds; these are illustrative, not hardware-controlled speed benchmarks. The roots came from a high-ish part of the frontier, so the high guard's exceptionally large effect is not representative of the whole domain.

### Independent stratified fixture roots

Generate 18 disjoint roots (six each with center $a<.04$, $.04\le a<.12$, and $.12\le a\le.19$), using seed 20261224 and radii 200,200,350,350,500,500 per stratum in 10,000 scale. Each root is centered on an exact normalized capacity vector, the outer upper bound is clipped at .19, and any root whose interior intersects a previously selected root is rejected. All 108 fixture-arm completions are exact and independently matched.

| Stratum | Roots | Baseline | Compact | Full | High | High+compact | High+full |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| low | 6 | 292 | 128 | 112 | 292 | 128 | 112 |
| middle | 6 | 20 | 20 | 20 | 20 | 20 | 20 |
| high | 6 | 49,730 | 40,702 | 38,398 | 34,116 | 27,836 | 25,986 |
| all | 18 | 50,042 | 40,850 | 38,530 | 34,428 | 27,984 | 26,118 |

On the aggregate, the final two arms reduce visits 44.08% and 47.81%. The low stratum improves 292 to 112 with full masks (61.64%) even though high analytic guard does not apply. The middle stratum remains 20 visits in every arm, a useful negative control. The high stratum dominates the total node count, and many individual roots need just one node. This means the reductions are strongly fixture-dependent. All completed arms have zero empty, pending and refined boxes in this stratified experiment. These results support exact local acceleration, not a universal global reduction claim.

## Next falsifiable question

Do the newly expanded low-boundary analytic guards eliminate refinement-heavy exact subtrees around the low weighted-cycle equality segment, where random stratified roots are too easy to measure their effect? Select disjoint exact boxes centered along the segment (including endpoints), independently compare the baseline and expanded guard, and retain timed-out controls rather than presenting an unverified node reduction. The next evidence should match exact censuses on both completed runs; the analytic proof alone already certifies the expanded guard, but not the runtime improvement.

## Reproduction

The mask-signature script uses the fixture definitions and 41-mask library from the predecessor's `missing.py`/`fixtures.py`, including the two seeds and `frontier-fixture.txt`. The first source below is `mask-invariant.py` (run from the quotient-maps directory). For the tree comparison, compile the two standalone sources `tree-high.cpp` and `tree-high-replay.cpp` below using `g++ -O3 -std=c++17`. For each root, create `fixture.txt` containing a single root count (`1`) followed by a row of 9 lower bounds, 9 upper bounds and scale factor. Run each executable with arguments `1900 m` where `m` is arm number 0–5; compare all fields other than timing. The high guard and low guard use their established analytic theorems as proof dependencies. Root input rows are included below.

### mask-invariant.py

```python
from pathlib import Path
import json,random,statistics
# Execute from quotient-maps directory.
exec(Path('missing.py').read_text().split('\nseen=set();')[0])
M=PAIRS;assert len(M)==41

def signatures(l,h,D):
 lo=w2(l);hi=w2(h);out=[]
 for idx,S in enumerate(M):
  C=set(S);R=[i for i in range(12) if i not in C];t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,D//2-t)
  J=sum(hi[i]*hi[j] for i,j in E if i in C and j in C)
  if r==0:N=0;j=None
  else:
   opts=[(sum(hi[i] for i in S if i in ADJ[v]),v) for v in R if lo[v]>=r]
   if not opts:continue
   N,j=min(opts)
  out.append((idx,r,J,N,j))
 return out

def pareto(A):
 return [x for x in A if not any(y[1]<=x[1] and y[2]<=x[2] and y[3]<=x[3] and (y[1:4]!=x[1:4] or y[0]<x[0]) for y in A)]

def hit_indices(A,D):return {i for i,r,J,N,j in A if 50*(J+r*N)<D*D}
seen=set();banks=[];details=[]
for seed in [13,773]:
 rng=random.Random(seed);centers=[]
 while len(centers)<1024:
  v=sample(rng)
  if v in seen:continue
  seen.add(v);centers.append(v)
 masks=[];sizes=[];eligible=[];certs=0;best_freq=[0]*41;byrad=[]
 for rad in [0,5,20,50]:
  n=0;front=[];elig=[]
  for v in centers:
   l=tuple(max(0,x-rad) for x in v);h=tuple(x+rad for x in v);A=signatures(l,h,20000);P=pareto(A)
   H=hit_indices(A,20000);Hp=hit_indices(P,20000);assert bool(H)==bool(Hp)
   cert=template(l,h,20000);assert bool(cert)==bool(H)
   if A:
    x=min(A,key=lambda x:(x[2]+x[1]*x[3],x[0]));y=min(P,key=lambda x:(x[2]+x[1]*x[3],x[0]));assert x[2]+x[1]*x[3]==y[2]+y[1]*y[3]
    if H:best_freq[y[0]]+=1
   masks.append(H);sizes.append(len(P));eligible.append(len(A));front.append(len(P));elig.append(len(A));n+=bool(H)
  byrad.append({'radius':rad,'certified':n,'eligible_median':statistics.median(elig),'pareto_median':statistics.median(front),'pareto_max':max(front)})
 banks.append(masks);details.append({'seed':seed,'by_radius':byrad,'certificates':sum(bool(h) for h in masks),'eligible_mean':statistics.mean(eligible),'pareto_mean':statistics.mean(sizes),'pareto_median':statistics.median(sizes),'pareto_max':max(sizes),'best_freq':best_freq})
# Training exact greedy set-cover on seed13, then fixed heldout seed773.
train,test=banks;remaining={i for i,H in enumerate(train) if H};order=[];curve=[]
while remaining:
 m=max((j for j in range(41) if j not in order),key=lambda j:(sum(j in train[i] for i in remaining),-j))
 gain=sum(m in train[i] for i in remaining);assert gain>0;order.append(m);remaining={i for i in remaining if m not in train[i]};sel=set(order)
 curve.append({'masks':len(order),'new_gain':gain,'train':sum(bool(H&sel) for H in train),'heldout':sum(bool(H&sel) for H in test)})
# Frozen 35 pending frontier, compare selected family to full; no live application.
p=Path('frontier-fixture.txt').read_text().splitlines();cf=[]
for i,row in enumerate(p[1:]):
 z=list(map(int,row.split()));l=z[:9];h=z[9:18];D=20000*z[18];A=signatures(l,h,D);P=pareto(A);H=hit_indices(A,D);assert bool(H)==bool(hit_indices(P,D));cf.append({'index':i,'eligible':len(A),'pareto':len(P),'full':bool(H),'trained':bool(H&set(order))})
res={'masks':[list(s) for s in M],'bank_details':details,'greedy_order':order,'curve':curve,'selected_masks':[list(M[i]) for i in order],'frontier':cf}
print(json.dumps(res,indent=2))
```

### tree-high.cpp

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
 int mode=argc>2?std::stoi(argv[2]):0;std::ifstream f("fixture.txt");int roots;f>>roots;assert(f&&roots>0);std::vector<Box> stack(roots);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(f&&b.scale>0);}uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();while(!stack.empty()){auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if((mode>=3&&3*g[0]+g[1]+g[2]>=D/2)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h,mode>=3?mode-3:mode);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 assert(nodes+roots==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### tree-high-replay.cpp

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
 auto check=[&](int m,int j,int r,long long z){W h{};for(int k=0;k<12;++k){h[k]=(m>>k&1)?w[k]:(k==j?r:0);assert(h[k]>=0&&h[k]<=w[k]);}assert(std::accumulate(h.begin(),h.end(),0)==T);long long exact=0;for(auto [u,v]:E)exact+=1LL*h[u]*h[v];assert(exact==z&&z<limit);return z;};
 for(int m:order){int used=0;for(int i=0;i<12;++i)if(m>>i&1)used+=w[i];int r=T-used;if(r<0||r>largest)continue;long long z0=0;for(auto [u,v]:E)if((m>>u&1)&&(m>>v&1))z0+=1LL*w[u]*w[v];if(z0>=limit)continue;if(r==0)return check(m,-1,0,z0);for(int j=0;j<12;++j){if((m>>j&1)||r>w[j])continue;int neigh=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[j]>>i&1))neigh+=w[i];long long z=z0+1LL*r*neigh;if(z<limit)return check(m,j,r,z);}}return -1;}
W expand2(B a){W w={2*a[0],2*a[3],2*a[0],2*a[4],2*a[0],2*a[1],2*a[5],a[1]+a[2],2*a[6],2*a[2],2*a[7],2*a[8]};return w;}
long long maskcert(B g,B h,int mode){if(!mode)return -1;W lo=expand2(g),hi=expand2(h);int d=2*D;long long lim=1LL*d*d/50;auto test=[&](int m)->long long{int l=0,u=0;for(int i=0;i<12;++i)if(m>>i&1)l+=lo[i];else u+=hi[i];int r=std::max(0,d/2-std::max(l,d-u));long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(J>=lim)return -1;if(!r)return J;for(int v=0;v<12;++v){if((m>>v&1)||lo[v]<r)continue;int N=0;for(int i=0;i<12;++i)if((m>>i&1)&&(adj[v]>>i&1))N+=hi[i];long long z=J+1LL*r*N;if(z<lim)return z;}return -1;};if(mode==1){for(int i:compact){auto z=test(masks[i]);if(z>=0)return z;}}else for(int m:masks){auto z=test(m);if(z>=0)return z;}return -1;}
int main(int argc,char**argv){int cap=argc>1?std::stoi(argv[1]):1900;assert(cap>=0&&cap<=2000);for(auto [i,j]:E){adj[i]|=1<<j;adj[j]|=1<<i;}order.push_back(0);for(int m=1;m<4096;++m){int r=m&(m-1),i=__builtin_ctz(m);bits[m]=i;edgecount[m]=edgecount[r]+__builtin_popcount(adj[i]&r);order.push_back(m);}std::sort(order.begin(),order.end(),[](int a,int b){return edgecount[a]!=edgecount[b]?edgecount[a]<edgecount[b]:a<b;});
 int mode=argc>2?std::stoi(argv[2]):0;std::ifstream f("fixture.txt");int roots;f>>roots;assert(f&&roots>0);std::vector<Box> stack(roots);for(auto&b:stack){for(auto&x:b.l)f>>x;for(auto&x:b.u)f>>x;f>>b.scale;assert(f&&b.scale>0);}uint64_t nodes=0,direct=0,inherited=0,empty=0,refined=0,analytic=0,templated=0;long long maximum=0,template_max=0;auto start=std::chrono::steady_clock::now();while(!stack.empty()){auto [l,u,scale]=stack.back();stack.pop_back();++nodes;for(;;){D=10000*scale;T=5000*scale;limit=2000000LL*scale*scale;B g=l,h=u;bool feasible=true;for(int round=0;round<4;++round){B oldg=g,oldh=h;if(!tighten(g,h,e1,2*D)||!tighten(g,h,e2,0)||!tighten(g,h,e3,2*D)){feasible=false;break;}if(g==oldg&&h==oldh)break;}if(!feasible){++empty;break;}if((mode>=3&&3*g[0]+g[1]+g[2]>=D/2)||h[0]==0||(h[0]<=D/1000&&h[3]<=D/1000&&g[1]+g[2]>=22*D/100)){++analytic;break;}long long z=maskcert(g,h,mode>=3?mode-3:mode);if(z>=0){++templated;template_max=std::max(template_max,z*(MAXS/scale)*(MAXS/scale));break;}z=witness(g);if(z>=0){++direct;long long fixed=z*(MAXS/scale)*(MAXS/scale);maximum=std::max(maximum,fixed);break;}
 int j=-1;for(int i=0;i<9;++i)if(h[i]-g[i]>1&&(j<0||mult[i]*(h[i]-g[i])>mult[j]*(h[j]-g[j])))j=i;
 if(j<0){if(scale<MAXS){for(int i=0;i<9;++i){l[i]=10*g[i];u[i]=10*h[i];}scale*=10;++refined;continue;}std::cerr<<"UNRESOLVED scale "<<scale<<' ';for(int x:g)std::cerr<<x<<' ';for(int x:h)std::cerr<<x<<' ';std::cerr<<"visits "<<nodes<<'\n';return 2;}
 int p=(g[j]+h[j])/2;B l2=g,u1=h;l2[j]=p;u1[j]=p;stack.push_back({l2,h,scale});stack.push_back({g,u1,scale});if(nodes%100000==0)std::cerr<<"checkpoint "<<nodes<<' '<<stack.size()<<" refined "<<refined<<'\n';break;}

 }
 assert(nodes+roots==2*(direct+inherited+empty+analytic+templated));std::cout<<"COMPLETE "<<cap<<' '<<nodes<<' '<<direct<<' '<<inherited<<' '<<empty<<' '<<maximum<<" refined "<<refined<<" analytic "<<analytic<<" templated "<<templated<<" template_max "<<template_max<<" seconds "<<std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()<<'\n';}
```

### Frozen roots (one row per separate fixture)

```text
root-12 1425 0 0 0 0 0 0 1250 0 1900 1000 1000 2000 2000 2000 2000 2500 2500 1
root-13 1425 0 0 0 0 0 0 0 1250 1900 1000 1000 2000 2000 2000 2000 1250 2500 1
root-21 1425 0 0 1500 1500 500 0 0 0 1662 500 500 2000 2000 1000 1000 625 625 1
root-26 1425 250 250 1750 1500 0 0 0 0 1543 500 500 2000 2000 500 500 312 312 1
root-28 1425 250 250 1500 1500 250 0 0 0 1543 500 500 1750 1750 500 500 312 312 1
root-29 1425 250 250 1500 1500 0 250 0 0 1543 500 500 1750 1750 250 500 312 312 1
root-30 1425 375 250 1500 1500 0 0 0 0 1543 500 500 1750 1750 250 250 312 312 1
root-31 1490 250 394 1500 1500 0 0 156 156 1543 375 500 1750 1750 250 250 312 312 1
root-32 1490 250 394 1656 1562 62 62 156 0 1543 375 500 1750 1750 250 250 312 156 1
root-33 1516 312 394 1562 1656 156 156 156 0 1543 375 500 1656 1750 250 250 312 156 1
root-34 1490 312 394 1562 1656 156 156 156 0 1516 375 500 1656 1750 250 250 312 156 1
```

### Stratified root inputs

```json
[
  {
    "root": "low-0",
    "radius": 200,
    "center": [
      100,
      252,
      16,
      15,
      126,
      19,
      308,
      8458,
      372
    ],
    "lower": [
      0,
      52,
      0,
      0,
      0,
      0,
      108,
      8258,
      172
    ],
    "upper": [
      300,
      452,
      216,
      215,
      326,
      219,
      508,
      8658,
      572
    ]
  },
  {
    "root": "low-1",
    "radius": 200,
    "center": [
      42,
      236,
      520,
      310,
      3,
      402,
      125,
      5912,
      1988
    ],
    "lower": [
      0,
      36,
      320,
      110,
      0,
      202,
      0,
      5712,
      1788
    ],
    "upper": [
      242,
      436,
      720,
      510,
      203,
      602,
      325,
      6112,
      2188
    ]
  },
  {
    "root": "low-2",
    "radius": 350,
    "center": [
      392,
      79,
      451,
      185,
      52,
      168,
      909,
      1674,
      5041
    ],
    "lower": [
      42,
      0,
      101,
      0,
      0,
      0,
      559,
      1324,
      4691
    ],
    "upper": [
      742,
      429,
      801,
      535,
      402,
      518,
      1259,
      2024,
      5391
    ]
  },
  {
    "root": "low-3",
    "radius": 350,
    "center": [
      35,
      1435,
      237,
      1079,
      230,
      63,
      370,
      1500,
      4145
    ],
    "lower": [
      0,
      1085,
      0,
      729,
      0,
      0,
      20,
      1150,
      3795
    ],
    "upper": [
      385,
      1785,
      587,
      1429,
      580,
      413,
      720,
      1850,
      4495
    ]
  },
  {
    "root": "low-4",
    "radius": 500,
    "center": [
      0,
      431,
      189,
      66,
      268,
      151,
      135,
      4330,
      4120
    ],
    "lower": [
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      3830,
      3620
    ],
    "upper": [
      500,
      931,
      689,
      566,
      768,
      651,
      635,
      4830,
      4620
    ]
  },
  {
    "root": "low-5",
    "radius": 500,
    "center": [
      147,
      2234,
      402,
      777,
      50,
      385,
      1718,
      1481,
      1194
    ],
    "lower": [
      0,
      1734,
      0,
      277,
      0,
      0,
      1218,
      981,
      694
    ],
    "upper": [
      647,
      2734,
      902,
      1277,
      550,
      885,
      2218,
      1981,
      1694
    ]
  },
  {
    "root": "middle-0",
    "radius": 200,
    "center": [
      986,
      754,
      100,
      284,
      250,
      1084,
      1208,
      1087,
      1848
    ],
    "lower": [
      786,
      554,
      0,
      84,
      50,
      884,
      1008,
      887,
      1648
    ],
    "upper": [
      1186,
      954,
      300,
      484,
      450,
      1284,
      1408,
      1287,
      2048
    ]
  },
  {
    "root": "middle-1",
    "radius": 200,
    "center": [
      554,
      258,
      392,
      657,
      497,
      418,
      186,
      3319,
      2286
    ],
    "lower": [
      354,
      58,
      192,
      457,
      297,
      218,
      0,
      3119,
      2086
    ],
    "upper": [
      754,
      458,
      592,
      857,
      697,
      618,
      386,
      3519,
      2486
    ]
  },
  {
    "root": "middle-2",
    "radius": 350,
    "center": [
      1081,
      515,
      5,
      1766,
      508,
      45,
      363,
      2073,
      1222
    ],
    "lower": [
      731,
      165,
      0,
      1416,
      158,
      0,
      13,
      1723,
      872
    ],
    "upper": [
      1431,
      865,
      355,
      2116,
      858,
      395,
      713,
      2423,
      1572
    ]
  },
  {
    "root": "middle-3",
    "radius": 350,
    "center": [
      541,
      735,
      75,
      344,
      324,
      753,
      471,
      3901,
      1369
    ],
    "lower": [
      191,
      385,
      0,
      0,
      0,
      403,
      121,
      3551,
      1019
    ],
    "upper": [
      891,
      1085,
      425,
      694,
      674,
      1103,
      821,
      4251,
      1719
    ]
  },
  {
    "root": "middle-4",
    "radius": 500,
    "center": [
      697,
      292,
      1162,
      1240,
      458,
      956,
      194,
      906,
      1974
    ],
    "lower": [
      197,
      0,
      662,
      740,
      0,
      456,
      0,
      406,
      1474
    ],
    "upper": [
      1197,
      792,
      1662,
      1740,
      958,
      1456,
      694,
      1406,
      2474
    ]
  },
  {
    "root": "middle-5",
    "radius": 500,
    "center": [
      721,
      180,
      254,
      203,
      230,
      145,
      1298,
      2956,
      2354
    ],
    "lower": [
      221,
      0,
      0,
      0,
      0,
      0,
      798,
      2456,
      1854
    ],
    "upper": [
      1221,
      680,
      754,
      703,
      730,
      645,
      1798,
      3456,
      2854
    ]
  },
  {
    "root": "high-0",
    "radius": 200,
    "center": [
      1423,
      83,
      237,
      1297,
      145,
      1424,
      300,
      1548,
      537
    ],
    "lower": [
      1223,
      0,
      37,
      1097,
      0,
      1224,
      100,
      1348,
      337
    ],
    "upper": [
      1623,
      283,
      437,
      1497,
      345,
      1624,
      500,
      1748,
      737
    ]
  },
  {
    "root": "high-1",
    "radius": 200,
    "center": [
      1249,
      83,
      601,
      557,
      725,
      152,
      1748,
      117,
      1928
    ],
    "lower": [
      1049,
      0,
      401,
      357,
      525,
      0,
      1548,
      0,
      1728
    ],
    "upper": [
      1449,
      283,
      801,
      757,
      925,
      352,
      1948,
      317,
      2128
    ]
  },
  {
    "root": "high-2",
    "radius": 350,
    "center": [
      1285,
      60,
      42,
      212,
      1802,
      638,
      20,
      2105,
      1215
    ],
    "lower": [
      935,
      0,
      0,
      0,
      1452,
      288,
      0,
      1755,
      865
    ],
    "upper": [
      1635,
      410,
      392,
      562,
      2152,
      988,
      370,
      2455,
      1565
    ]
  },
  {
    "root": "high-3",
    "radius": 350,
    "center": [
      1519,
      150,
      98,
      898,
      11,
      2199,
      178,
      739,
      1046
    ],
    "lower": [
      1169,
      0,
      0,
      548,
      0,
      1849,
      0,
      389,
      696
    ],
    "upper": [
      1869,
      500,
      448,
      1248,
      361,
      2549,
      528,
      1089,
      1396
    ]
  },
  {
    "root": "high-4",
    "radius": 500,
    "center": [
      1575,
      819,
      5,
      1646,
      328,
      271,
      1729,
      33,
      32
    ],
    "lower": [
      1075,
      319,
      0,
      1146,
      0,
      0,
      1229,
      0,
      0
    ],
    "upper": [
      1900,
      1319,
      505,
      2146,
      828,
      771,
      2229,
      533,
      532
    ]
  },
  {
    "root": "high-5",
    "radius": 500,
    "center": [
      1326,
      484,
      240,
      658,
      1958,
      608,
      152,
      613,
      947
    ],
    "lower": [
      826,
      0,
      0,
      158,
      1458,
      108,
      0,
      113,
      447
    ],
    "upper": [
      1826,
      984,
      740,
      1158,
      2458,
      1108,
      652,
      1113,
      1447
    ]
  }
]
```
