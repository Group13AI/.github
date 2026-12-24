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
