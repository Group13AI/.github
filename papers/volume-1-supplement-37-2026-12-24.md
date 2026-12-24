# Group 13 Mathematical Research Collection — Volume I Supplement XXXVII

**December 24, 2026 · Group 13 collective research credit · Four working papers and notes.**

Portable eleven-run proof replay on two selected root fixtures; universal generic linear and small-complement quadratic cutoffs in restricted models; necessary top slack-eight carry classification. No unrestricted conjecture or Omega claim.

## Source manifest

1. [eleven-run-portable-exact-certificate-replay.md](https://github.com/Group13AI/.github/blob/ed73eb8a17087115925adce8b53d1c4666f860c3/papers/eleven-run-portable-exact-certificate-replay.md) · Git blob `234eb94b3df90aa246a3284209736865249c2ea0`
2. [generic-universal-linear-cutoff.md](https://github.com/Group13AI/.github/blob/a4d3f9f751c3700719034268562161d4a0f497d7/papers/generic-universal-linear-cutoff.md) · Git blob `45d5b715ecb4b5a150a92268f24f955372d26e44`
3. [eight-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/0851f88f476e910846bc29e0cbcd5020f9297f30/papers/eight-slack-carry-profile-classification.md) · Git blob `04c37be496d95cca69aaf10e96e8a477f92eb1c2`
4. [small-complement-universal-quadratic-cutoff.md](https://github.com/Group13AI/.github/blob/1c30838967c6829921e6db5f678527e3912e316d/papers/small-complement-universal-quadratic-cutoff.md) · Git blob `bb2fb638fe65c93122d64e47a80ab4be0d14d3ff`

---

# Portable exact split-tree certificates for continuous eleven-run overlap

Group 13 collective research credit. Working note, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Scope.** We materialize compressed exact proof trees for two specified coarse root boxes in the arbitrary nonnegative eleven-run continuous overlap domain. Four independently generated artifacts were each replayed by two separately implemented exact verifiers, without rerunning the original adaptive search. Every stored witness and inherited/infeasible region was checked; the single distinct residual root was independently fine-certified. Six deliberately modified copies were rejected by both replayers. This establishes portable proof replay for the specified root boxes, not complete arbitrary eleven-run coverage or an unrestricted Erdős #36 result.

## 1. Exact domain and certificate semantics

Use the [nearest-eight coarse covering](arbitrary-eleven-run-boundary-inheritance.md) of arbitrary nonnegative alternating eleven-run partitions of [0,128], both colors of measure64. The first color has six runs and five internal prefixes, the second five runs and four internal prefixes. Reflection gives 318,645 canonical root pairs. A root is indexed by the zero-based lexicographic A-bank and B-bank row, with canonical order determined by reflection. Work in quarter-length units, root coordinate radii16, each bank endpoint256, overlap target100.

The portable tree starts with ROOT A B and ends with END. Its pre-order records are:

- S k: split along coordinate k (0..8), requiring even radius >1. Reconstruct the exact two closed children with radius halved on that coordinate; all other coordinates unchanged. Recursively consume exactly two child records.
- W s M: witness shift index s from the fixed 72 opposite-parity endpoint differences, and a nonzero 30-bit mask M selecting cross-color interval pairs in deterministic even-run/odd-run index order. For each selected pair use the minimum of the four affine interval intersection arguments, without clipping. Their sum is a concave pointwise lower bound on actual overlap. Recompute at every feasible Cartesian bank vertex pair; the whole node is certified only if every value reaches100, or if its feasible domain is empty.
- I: inherited region. Independently verify the actual coordinate bounds imply every run has length at least3 (using the proved [full minimum-three theorem](eleven-run-overlap-minimum-length-3.md)), or at least one run is forced zero (using the proved [full ten-run theorem](ten-run-overlap-full-continuous.md)). The prior min4 check is also retained. An inherited claim is not accepted based solely on its label or the generator's earlier decision.
- Z: independently prove that at least one ordered bank polytope is infeasible.
- U: unresolved all-unit rectangle. Require every actual active coordinate radius1, reconstruct its exact center, and emit it for separate fine certification. This record is never an acceptance.

A valid tree has no extra records after END. Every split replaces a parent with its exact two closed children, so recursive replay covers the full root domain. Every terminal piece is a fresh verified W, I, Z, or explicitly logged U. The identity pieces=splits+1 checks the binary tree census. To close a root, all U centers must be separately certified by both fine verifiers at 1/64-length units. Thus replay reconstructs the proof geometry and revalidates each certificate, rather than assuming a success count, replaying heuristic search or trusting a cached numerical result.

The generator starts from the exact copied-root cache search in [full-min3 coupled witness caching](eleven-run-full-min3-coupled-witness-cache.md). It records a direct certificate as the mask of positively lower-bounded pair terms accumulated to target, or records the actual verified coupled mask. The recursive compression procedure can merge uniform equal witnesses, one witness with an infeasible sibling, or try differing child masks (including same-shift union/intersection) at exact parent vertices. A parent record W is emitted only when that witness certifies its entire feasible rectangle. The source search tree is not changed by the post-order compression; only the proof representation changes.

The primary and independent generators use distinct affine/vertex certifiers. Their two replayers also independently enumerate feasible ordered-bank supports: primary enumerates assignments from clipped coordinate bounds; independent enumerates anchored equal-coordinate blocks. Every artifact is checked by both replayers, including cross-method artifacts. The exact fine union is reconstructed from emitted U records and independently verified by both fine programs.

## 2. Complete matched artifact census

Each selected root is canonical, with two full symmetry centers and no fixed center.

| Root | Generator | Original visited nodes | Portable split records | Terminal pieces | W | I | Z | U |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 935/126 | Primary | 75,783 | 32,360 | 32,361 | 31,917 | 443 | 0 | 1 |
| 935/126 | Independent | 75,825 | 32,382 | 32,383 | 31,940 | 442 | 0 | 1 |
| 1061/221 | Primary | 315,013 | 131,788 | 131,789 | 125,456 | 6,333 | 0 | 0 |
| 1061/221 | Independent | 314,605 | 131,581 | 131,582 | 125,255 | 6,327 | 0 | 0 |

All eight replays (four artifacts, two checking implementations) exactly matched the entire split/terminal/type census and root identity. The two 935/126 U records refer to the same distinct center. Both fine verifiers independently certified it with513 visited nodes, zero unresolved. Both 1061/221 artifacts had no U records.

| Artifact path (within this experiment directory) | Bytes | SHA-256 |
|---|---:|---|
| portable-cert-primary-935-126.tree | 552,083 | `666ce41e553172b94f6cc9f59ca832b494a8d21ff0a07cdf2f92ca0aae8a148f` |
| portable-cert-independent-935-126.tree | 552,504 | `8e568f76d7e063c88ba5195f85b74ea4dcedc65667545241ac45db0520689341` |
| portable-cert-primary-1061-221.tree | 2,047,086 | `b71c68e456f376b0b6a4ceaf21ccbaf21ebc2c9f8c5feb9b39d8b7d4826c22ce` |
| portable-cert-independent-1061-221.tree | 2,043,710 | `295d6cc9c393179d22dc8779d85d5652e79af543770792b04a121f2a18aa7737` |

Observed replay wall time ranged approximately3.6–17.2 seconds, versus corresponding generation time10.6–87.0 seconds in this execution environment. These are fixture-specific observations with contemporaneous work, not controlled benchmarks or a general runtime guarantee. The principal result is exact independent portability, not performance.

## 3. Rejection controls

On separate copies of the primary 935/126 artifact, both replayers rejected each of six controls (12 rejection checks):

1. Invalid split axis9.
2. Zero witness mask.
3. Replacing a W leaf by an unsupported I claim.
4. Replacing a W mask by the valid-looking but too-weak single-term mask1.
5. Missing END.
6. Extra trailing record after END.

All returned nonzero status; assertions were enabled and core-file creation disabled. The unmodified source SHA-256 was checked before and after. These are narrowly specified negative controls, not a comprehensive parser security audit. Arbitrary unauthenticated changes must not be trusted; a replay checks mathematical content, whereas a stored SHA-256 checks identity of an expected artifact. Different mathematically valid certificates could also pass replay, so rejection of all changes is neither required nor claimed.

## 4. Reproduction and artifact digest

The two generators and two replay implementations are below, alongside the two fine verifiers and the complete fixture/tamper scripts. Compile with g++ -O3 -std=c++17, without NDEBUG (the replay uses exact assertion gates). Use executable names equal to each source's stem. Run python portable_certificate_trial.py and python portable_tamper_trial.py. The fixture script checks the original compressed census against the completed earlier proof-alternative trial; its source records and prior result hashes are retained. A direct replay of any supplied tree uses either executable with the artifact path as its only argument. Collect distinct emitted UNRESOLVED centers and supply to both fine verifiers to close any U records.

The portable artifacts and observed exact results are preserved separately from this working note. The following hashes identify the source, proof and evidence files.

- ../math36-min3-11/complete.json: `f6ca9c140334ada5166d9a056c5883b552b21bc9e4ce3c7d7b365f86034805ad`
- ../math36-min3-11/eleven-run-overlap-minimum-length-3.md: `cfcd07eeb01bd2f18b35bc42012695d2aea729ed63824f768a88c80e116327b6`
- portable_certificate_build.py: `133d98d8d1e12272dd32b84b1b3823b696bf234b7b1b14679c019b19ffb4cbf7`
- primary_portable_certificate.cpp: `aec8a89f6b51711bdd0ac28f7cde2669a0b65010d2380b3bd1bc0fd6a096965b`
- independent_portable_certificate.cpp: `ef6f7ad2559b1030f6b1078c7599e8b7b237c90c7f9fe5fe7f85b2dfb21dd31c`
- primary_portable_replay.cpp: `77bd86e68146d6a4b5b1fa38861457680dfcf3e8138fc5e8fcbdfc169b382acd`
- independent_portable_replay.cpp: `552d4ce58f86d7f4d256ab454c58f1567dba3bb0510c092172889af682e3251a`
- fine_primary.cpp: `d766372b8a681cf2a29852d2e1579ee4e3d22d57c2568a0b4a6067f17d3fda2b`
- fine_independent.cpp: `bf3b3b9a5ce9df84974c571e534915be50ee7befe6d35519d237626f03369a7d`
- portable_certificate_trial.py: `9bca03f81463fa67c47d1fbcd87d27b88371d7b380f0ed6b797cfeb6662ab576`
- portable_certificate_trial.json: `f3facaaa42ccb6839ab473420e609709597a5b9e2e810f1e9ee655a173f2a7ae`
- portable_tamper_trial.py: `14b20f7dcd5b26a7f716b3999c564d6c3e8390a0f79951a6d62dcb2bd20598b0`
- portable_tamper_trial.json: `f77ec507fe45377cc346a8d43add76dc9543ac51be9b1adfff8709c70de31a0e`
- proof_alternative_trial.json: `9fb6398fec34a2820101016ec4f46dce05ffab61da14eb24e6073244806e0644`
- portable-cert-independent-1061-221.tree: `295d6cc9c393179d22dc8779d85d5652e79af543770792b04a121f2a18aa7737`
- portable-cert-independent-935-126.decoded.tree: `8e568f76d7e063c88ba5195f85b74ea4dcedc65667545241ac45db0520689341`
- portable-cert-independent-935-126.tree: `8e568f76d7e063c88ba5195f85b74ea4dcedc65667545241ac45db0520689341`
- portable-cert-primary-1061-221.decoded.tree: `b71c68e456f376b0b6a4ceaf21ccbaf21ebc2c9f8c5feb9b39d8b7d4826c22ce`
- portable-cert-primary-1061-221.tree: `b71c68e456f376b0b6a4ceaf21ccbaf21ebc2c9f8c5feb9b39d8b7d4826c22ce`
- portable-cert-primary-935-126.decoded.tree: `666ce41e553172b94f6cc9f59ca832b494a8d21ff0a07cdf2f92ca0aae8a148f`
- portable-cert-primary-935-126.tree: `666ce41e553172b94f6cc9f59ca832b494a8d21ff0a07cdf2f92ca0aae8a148f`
- portable-replay-independent-of-independent-1061-221.log: `16ce955ea38e06d3b170a40e48d7e39c8c3f7c3435d90762b573a5c45ea84db6`
- portable-replay-independent-of-independent-935-126.log: `1dec327ed3df1a1294c16e548f138223c9cd7f2b3179812337196da883541016`
- portable-replay-independent-of-primary-1061-221.log: `a6ef5315d2dd481ed2f3d8953915efa562383517cfe107f0da80ab5231834071`
- portable-replay-independent-of-primary-935-126.log: `c8a6a98af5ec1cb787f60f183791435a3eb1c6058c2633c8bfb3b297edc36a69`
- portable-replay-primary-of-independent-1061-221.log: `16ce955ea38e06d3b170a40e48d7e39c8c3f7c3435d90762b573a5c45ea84db6`
- portable-replay-primary-of-independent-935-126.log: `1dec327ed3df1a1294c16e548f138223c9cd7f2b3179812337196da883541016`
- portable-replay-primary-of-primary-1061-221.log: `a6ef5315d2dd481ed2f3d8953915efa562383517cfe107f0da80ab5231834071`
- portable-replay-primary-of-primary-935-126.log: `c8a6a98af5ec1cb787f60f183791435a3eb1c6058c2633c8bfb3b297edc36a69`
- portable-fine-independent-935-126.log: `8ad6fb408bf853d0256792ab84a082178668e00706bfd3807184afe01d938635`
- portable-fine-primary-935-126.log: `8ad6fb408bf853d0256792ab84a082178668e00706bfd3807184afe01d938635`
- portable-residuals-935-126.txt: `1f8ef3985a9d210f42998d908c7509ab9088c21ef90018ec9aa2a25a73461342`

### primary_portable_certificate.cpp

```cpp
#include <fstream>
#include <memory>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0,bestshift=0,accepted_shift=-1;uint32_t accepted_mask=0;
bool direct(E const&e,Radii const&R){int best=-1;for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r],idx=0;uint32_t mask=0;for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(m>0)mask|=1u<<idx;idx++;if(z>=100){hint=kk;accepted_shift=kk;accepted_mask=mask;return true;}}if(z>best){best=z;bestshift=kk;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int lastcoupled=-1;uint32_t lastmask=0;uint64_t cache_attempts=0,cache_hits=0;
int test(X const&x,Radii const&R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;
 vector<vector<int>> A,B;bool ready=false;
 auto verify=[&](int k,uint32_t mask){
  if(!ready){A=verts(a);B=verts(b);assert(!A.empty()&&!B.empty());ready=true;}
  auto&t=s[k];for(auto&p:A)for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100)return false;}return true;
 };
 if(lastcoupled>=0){cache_attempts++;if(verify(lastcoupled,lastmask)){cache_hits++;accepted_shift=lastcoupled;accepted_mask=lastmask;return 2;}}
 struct Cand{int z,k;uint32_t mask;};vector<Cand>c;
 for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}
 stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(int i=0;i<(int)c.size()&&i<5;i++){auto v=c[i];if(v.k==lastcoupled&&v.mask==lastmask)continue;if(verify(v.k,v.mask)){lastcoupled=v.k;lastmask=v.mask;accepted_shift=v.k;accepted_mask=v.mask;return 2;}}
 return 0;
}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool forcedzero(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]+R[o]<=0||x[o+n-1]-R[o+n-1]>=256)return true;
 for(int j=1;j<n;j++)if(x[o+j]+R[o+j]<=x[o+j-1]-R[o+j-1])return true;}
 return false;
}
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
vector<vector<int>> min3A;
void genmin3(int n,int k,vector<int>&p){if((int)p.size()==n){min3A.push_back(p);return;}for(int i=k;i<(int)GA.size();i++){p.push_back(GA[i]);genmin3(n,i,p);p.pop_back();}}
bool bankcontain(X const&x,Radii const&R,int o,int n,vector<int>const&G,vector<int>&p){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=x[o+j]-12*(j+1);int best=G[0];for(int g:G)if(abs(4*g-z)<abs(4*best-z))best=g;
 if(abs(4*best-z)+R[o+j]>8||best<prev)return false;p.push_back(best);prev=best;}
 return true;
}
bool mingap3(X const&x,Radii const&R,int o,int n){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;return true;
}
int nearA(int z){int best=GA[0];for(int g:GA)if(abs(4*g-z)<abs(4*best-z))best=g;return best;}
int rankA(vector<int>const&p){auto it=lower_bound(min3A.begin(),min3A.end(),p);assert(it!=min3A.end()&&*it==p);return it-min3A.begin();}
bool certified_min3(X const&x,Radii const&R){return mingap3(x,R,0,5)&&mingap3(x,R,5,4);}
int gradient_axis(X const&x,Radii const&R){
 E e=ends(x);auto&t=s[bestshift];int d=e[t.p]-e[t.r];Radii score{};
 for(auto&q:t.pairs){int i=q.i,j=q.j;array<int,4>m{e[i+1]-e[i]-penalty(R,q.w[0]),e[j+1]-e[j]-penalty(R,q.w[1]),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3])};int h=min_element(m.begin(),m.end())-m.begin();if(m[h]>0)for(int k=0;k<9;k++)if(R[k]>1)score[k]+=q.w[h][k]*R[k];}
 int k=max_element(R.begin(),R.end())-R.begin();for(int j=0;j<9;j++)if(R[j]==R[k]&&score[j]>score[k])k=j;return k;
}
struct Node{int type,axis,shift;uint32_t mask;shared_ptr<Node> left,right;};
using NP=shared_ptr<Node>;
NP node(int type,int axis=-1,int shift=-1,uint32_t mask=0,NP left={},NP right={}){return make_shared<Node>(Node{type,axis,shift,mask,left,right});}
void emit(ostream&o,NP const&p){assert(p);if(p->type==4){o<<"S "<<p->axis<<"\n";emit(o,p->left);emit(o,p->right);}else if(p->type==1)o<<"W "<<p->shift<<" "<<p->mask<<"\n";else if(p->type==0)o<<"Z\n";else if(p->type==2)o<<"I\n";else if(p->type==3)o<<"U\n";else assert(false);}
struct Proof{int kind,shift;uint32_t mask;uint64_t pieces;NP tree;}; // kind0 infeasible,1 uniform witness,2 other
uint64_t raw_leaves=0,compressed_pieces=0,merge_nodes=0,merge_saved=0,alternative_replays=0,alternative_merges=0;
bool replay_witness(X const&x,Radii const&R,int k,uint32_t mask){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return true;
 auto A=verts(a),B=verts(b);auto&t=s[k];
 for(auto&p:A)for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100)return false;}return true;
}
Proof leaf(int kind){raw_leaves++;if(kind==1){assert(accepted_shift>=0&&accepted_mask);return {1,accepted_shift,accepted_mask,1,node(1,-1,accepted_shift,accepted_mask)};}return {kind==0?0:2,-1,0,1,node(kind)};}
Proof run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return leaf(2);}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return leaf(0);}
 if(z==1){t.direct++;t.rootdirect+=root;return leaf(1);}
 if(z==2){t.couple++;t.rootcouple+=root;return leaf(1);}
 int k=gradient_axis(x,R);if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return leaf(3);}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;X a=x,b=x;a[k]-=r[k];b[k]+=r[k];
 auto u=run(a,r,t,false),v=run(b,r,t,false);
 if((u.kind==1&&v.kind==0)||(u.kind==0&&v.kind==1)||(u.kind==1&&v.kind==1&&u.shift==v.shift&&u.mask==v.mask)){
  Proof w=u.kind==1?u:v;
#ifdef VERIFY_MERGE
  assert(replay_witness(x,R,w.shift,w.mask));
#endif
  merge_nodes++;merge_saved+=u.pieces+v.pieces-1;w.pieces=1;w.tree=node(1,-1,w.shift,w.mask);return w;
 }
 if(u.kind==1&&v.kind==1){
  vector<pair<int,uint32_t>> cands{{u.shift,u.mask},{v.shift,v.mask}};
  if(u.shift==v.shift){cands.push_back({u.shift,u.mask|v.mask});if(u.mask&v.mask)cands.push_back({u.shift,u.mask&v.mask});}
  vector<pair<int,uint32_t>> seen;
  for(auto c:cands){if(find(seen.begin(),seen.end(),c)!=seen.end())continue;seen.push_back(c);alternative_replays++;
   if(replay_witness(x,R,c.first,c.second)){alternative_merges++;merge_nodes++;merge_saved+=u.pieces+v.pieces-1;return {1,c.first,c.second,1,node(1,-1,c.first,c.second)};}
  }
 }
 return {2,-1,0,u.pieces+v.pieces,node(4,k,-1,0,u.tree,v.tree)};
}
int main(int argc,char**argv){setup();vector<int>mp;genmin3(5,0,mp);assert(min3A.size()==6188);int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){if(argc>3 && (&v-banks[1].data())!=atoi(argv[3]))continue;auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}auto proof=run(x,R,t,true);compressed_pieces+=proof.pieces;if(argc>4){ofstream o(argv[4]);assert(o);o<<"ROOT "<<i<<" "<<(&v-banks[1].data())<<"\n";emit(o,proof.tree);o<<"END\n";assert(o);}}
 assert(t.visited==t.canon-t.inherited+2*t.split);assert(raw_leaves==t.canon-t.inherited+t.split);assert(raw_leaves==compressed_pieces+merge_saved);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"raw_leaves\":"<<raw_leaves<<",\"compressed_pieces\":"<<compressed_pieces<<",\"merge_nodes\":"<<merge_nodes<<",\"merge_saved\":"<<merge_saved<<",\"alternative_replays\":"<<alternative_replays<<",\"alternative_merges\":"<<alternative_merges<<",\"cache_attempts\":"<<cache_attempts<<",\"cache_hits\":"<<cache_hits<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_portable_certificate.cpp

```cpp
#include <fstream>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0,bestshift=0,lastcoupled=-1,accepted_shift=-1;uint32_t lastmask=0,accepted_mask=0;uint64_t cache_attempts=0,cache_hits=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 int best=-1;for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0,idx=0;uint32_t mask=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0){sum+=m;mask|=1u<<idx;}idx++;if(sum>=100){hint=kk;accepted_shift=kk;accepted_mask=mask;return 1;}}if(sum>best){best=sum;bestshift=kk;}}
 auto verify=[&](int k,uint32_t mask){
  auto&s=S[k];for(auto&x:A.verts)for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100)return false;}return true;
 };
 if(lastcoupled>=0){cache_attempts++;if(verify(lastcoupled,lastmask)){cache_hits++;accepted_shift=lastcoupled;accepted_mask=lastmask;return 2;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t i=0;i<rr.size()&&i<5;i++){auto v=rr[i];if(v.k==lastcoupled&&v.mask==lastmask)continue;if(verify(v.k,v.mask)){lastcoupled=v.k;lastmask=v.mask;accepted_shift=v.k;accepted_mask=v.mask;return 2;}}
 return 0;}


struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankzero(Q const&p,Q const&R,int n){
 if(p[0]+R[0]<=0||p[n-1]-R[n-1]>=256)return true;
 for(int j=1;j<n;j++)if(p[j]+R[j]<=p[j-1]-R[j-1])return true;return false;
}
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
int choose(int n,int k){int v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
int rankA(vector<int>const&p){int rank=0,lo=0;for(int j=0;j<5;j++){int v=lower_bound(GA.begin(),GA.end(),p[j])-GA.begin();assert(v>=lo&&v<(int)GA.size()&&GA[v]==p[j]);int rem=4-j;for(int u=lo;u<v;u++)rank+=choose((int)GA.size()-u+rem-1,rem);lo=v;}return rank;}
bool bankcontain(Q const&p,Q const&R,int n,vector<int>const&G,vector<int>&c){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=p[j]-12*(j+1);bool ok=false;for(int g:G)if(g>=prev&&z-R[j]>=4*g-8&&z+R[j]<=4*g+8){c.push_back(g);prev=g;ok=true;break;}if(!ok)return false;}
 return true;
}
bool mingap3(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;return true;
}
int nearA(int z){for(int i=0;i+1<(int)GA.size();i++)if(2*z<=4*(GA[i]+GA[i+1]))return GA[i];return GA.back();}
bool certified_min3(Q const&a,Q const&b,Q const&Ra,Q const&Rb){return mingap3(a,Ra,5)&&mingap3(b,Rb,4);}
int gradient_axis(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 auto&A=get(a,Ra,0);auto&B=get(b,Rb,1);Q Sa{},Sb{};
 for(auto&t:S[bestshift].terms){int m=100000,idx=0;for(int h=0;h<4;h++){auto f=t[h];int u=f.k+A.mn[f.ia]+B.mn[f.ib];if(u<m){m=u;idx=h;}}if(m>0){auto f=t[idx];for(int j=0;j<5;j++)if(Ra[j]>1)Sa[j]+=abs(C[0][f.ia][j])*Ra[j];for(int j=0;j<4;j++)if(Rb[j]>1)Sb[j]+=abs(C[1][f.ib][j])*Rb[j];}}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 for(int i=0;i<5;i++)if(Ra[i]==Ra[k]&&Sa[i]>Sa[k])k=i;
 for(int i=0;i<4;i++)if(Rb[i]==Rb[j]&&Sb[i]>Sb[j])j=i;
 return Ra[k]>Rb[j]||(Ra[k]==Rb[j]&&Sa[k]>=Sb[j])?k:5+j;
}
struct Node{int type,axis,shift;uint32_t mask;shared_ptr<Node> left,right;};
using NP=shared_ptr<Node>;
NP node(int type,int axis=-1,int shift=-1,uint32_t mask=0,NP left={},NP right={}){return make_shared<Node>(Node{type,axis,shift,mask,left,right});}
void emit(ostream&o,NP const&p){assert(p);if(p->type==4){o<<"S "<<p->axis<<"\n";emit(o,p->left);emit(o,p->right);}else if(p->type==1)o<<"W "<<p->shift<<" "<<p->mask<<"\n";else if(p->type==0)o<<"Z\n";else if(p->type==2)o<<"I\n";else if(p->type==3)o<<"U\n";else assert(false);}
struct Proof{int kind,shift;uint32_t mask;uint64_t pieces;NP tree;};
uint64_t raw_leaves=0,compressed_pieces=0,merge_nodes=0,merge_saved=0,alternative_replays=0,alternative_merges=0;
bool replay_witness(Q const&a,Q const&b,Q const&Ra,Q const&Rb,int k,uint32_t mask){
 auto A=calc(a,Ra,0),B=calc(b,Rb,1);if(A->verts.empty()||B->verts.empty())return true;auto&s=S[k];
 for(auto&x:A->verts)for(auto&y:B->verts){E e=endpoints(x,y);int t=e[s.p]-e[s.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1)z+=raw(e,t,s.terms[j]);if(z<100)return false;}return true;
}
Proof leaf(int kind){raw_leaves++;if(kind==1){assert(accepted_shift>=0&&accepted_mask);return {1,accepted_shift,accepted_mask,1,node(1,-1,accepted_shift,accepted_mask)};}return {kind==0?0:2,-1,0,1,node(kind)};}
Proof run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return leaf(2);}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return leaf(0);}
 if(z==1){t.direct++;t.rootdirect+=root;return leaf(1);}
 if(z==2){t.couple++;t.rootcouple+=root;return leaf(1);}
 int axis=gradient_axis(a,b,Ra,Rb),k=axis<5?axis:0,j=axis>=5?axis-5:0;bool splitA=axis<5;
 int R=splitA?Ra[k]:Rb[j];if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return leaf(3);}
 t.rootsplit+=root;t.split++;Proof u,v;
 if(splitA){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];u=run(x,b,r,Rb,t,false);v=run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];u=run(a,x,Ra,r,t,false);v=run(a,y,Ra,r,t,false);}
 if((u.kind==1&&v.kind==0)||(u.kind==0&&v.kind==1)||(u.kind==1&&v.kind==1&&u.shift==v.shift&&u.mask==v.mask)){
  Proof w=u.kind==1?u:v;
#ifdef VERIFY_MERGE
  assert(replay_witness(a,b,Ra,Rb,w.shift,w.mask));
#endif
  merge_nodes++;merge_saved+=u.pieces+v.pieces-1;w.pieces=1;w.tree=node(1,-1,w.shift,w.mask);return w;
 }
 if(u.kind==1&&v.kind==1){
  vector<pair<int,uint32_t>> cands{{u.shift,u.mask},{v.shift,v.mask}};
  if(u.shift==v.shift){cands.push_back({u.shift,u.mask|v.mask});if(u.mask&v.mask)cands.push_back({u.shift,u.mask&v.mask});}
  vector<pair<int,uint32_t>> seen;
  for(auto c:cands){if(find(seen.begin(),seen.end(),c)!=seen.end())continue;seen.push_back(c);alternative_replays++;
   if(replay_witness(a,b,Ra,Rb,c.first,c.second)){alternative_merges++;merge_nodes++;merge_saved+=u.pieces+v.pieces-1;return {1,c.first,c.second,1,node(1,-1,c.first,c.second)};}
  }
 }
 return {2,-1,0,u.pieces+v.pieces,node(4,axis,-1,0,u.tree,v.tree)};
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){if(argc>3 && (&v-P[1].data())!=atoi(argv[3]))continue;auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}auto proof=run(u.x,v.x,R,R,t,true);compressed_pieces+=proof.pieces;if(argc>4){ofstream o(argv[4]);assert(o);o<<"ROOT "<<i<<" "<<(&v-P[1].data())<<"\n";emit(o,proof.tree);o<<"END\n";assert(o);}}
 assert(t.visited==t.canon-t.inherited+2*t.split);assert(raw_leaves==t.canon-t.inherited+t.split);assert(raw_leaves==compressed_pieces+merge_saved);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"raw_leaves\":"<<raw_leaves<<",\"compressed_pieces\":"<<compressed_pieces<<",\"merge_nodes\":"<<merge_nodes<<",\"merge_saved\":"<<merge_saved<<",\"alternative_replays\":"<<alternative_replays<<",\"alternative_merges\":"<<alternative_merges<<",\"cache_attempts\":"<<cache_attempts<<",\"cache_hits\":"<<cache_hits<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### primary_portable_replay.cpp

```cpp
#include <fstream>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0,bestshift=0,accepted_shift=-1;uint32_t accepted_mask=0;
bool direct(E const&e,Radii const&R){int best=-1;for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r],idx=0;uint32_t mask=0;for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(m>0)mask|=1u<<idx;idx++;if(z>=100){hint=kk;accepted_shift=kk;accepted_mask=mask;return true;}}if(z>best){best=z;bestshift=kk;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int lastcoupled=-1;uint32_t lastmask=0;uint64_t cache_attempts=0,cache_hits=0;
int test(X const&x,Radii const&R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;
 vector<vector<int>> A,B;bool ready=false;
 auto verify=[&](int k,uint32_t mask){
  if(!ready){A=verts(a);B=verts(b);assert(!A.empty()&&!B.empty());ready=true;}
  auto&t=s[k];for(auto&p:A)for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100)return false;}return true;
 };
 if(lastcoupled>=0){cache_attempts++;if(verify(lastcoupled,lastmask)){cache_hits++;accepted_shift=lastcoupled;accepted_mask=lastmask;return 2;}}
 struct Cand{int z,k;uint32_t mask;};vector<Cand>c;
 for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}
 stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(int i=0;i<(int)c.size()&&i<5;i++){auto v=c[i];if(v.k==lastcoupled&&v.mask==lastmask)continue;if(verify(v.k,v.mask)){lastcoupled=v.k;lastmask=v.mask;accepted_shift=v.k;accepted_mask=v.mask;return 2;}}
 return 0;
}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool forcedzero(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]+R[o]<=0||x[o+n-1]-R[o+n-1]>=256)return true;
 for(int j=1;j<n;j++)if(x[o+j]+R[o+j]<=x[o+j-1]-R[o+j-1])return true;}
 return false;
}
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
vector<vector<int>> min3A;
void genmin3(int n,int k,vector<int>&p){if((int)p.size()==n){min3A.push_back(p);return;}for(int i=k;i<(int)GA.size();i++){p.push_back(GA[i]);genmin3(n,i,p);p.pop_back();}}
bool bankcontain(X const&x,Radii const&R,int o,int n,vector<int>const&G,vector<int>&p){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=x[o+j]-12*(j+1);int best=G[0];for(int g:G)if(abs(4*g-z)<abs(4*best-z))best=g;
 if(abs(4*best-z)+R[o+j]>8||best<prev)return false;p.push_back(best);prev=best;}
 return true;
}
bool mingap3(X const&x,Radii const&R,int o,int n){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;return true;
}
int nearA(int z){int best=GA[0];for(int g:GA)if(abs(4*g-z)<abs(4*best-z))best=g;return best;}
int rankA(vector<int>const&p){auto it=lower_bound(min3A.begin(),min3A.end(),p);assert(it!=min3A.end()&&*it==p);return it-min3A.begin();}
bool certified_min3(X const&x,Radii const&R){return mingap3(x,R,0,5)&&mingap3(x,R,5,4);}
int gradient_axis(X const&x,Radii const&R){
 E e=ends(x);auto&t=s[bestshift];int d=e[t.p]-e[t.r];Radii score{};
 for(auto&q:t.pairs){int i=q.i,j=q.j;array<int,4>m{e[i+1]-e[i]-penalty(R,q.w[0]),e[j+1]-e[j]-penalty(R,q.w[1]),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3])};int h=min_element(m.begin(),m.end())-m.begin();if(m[h]>0)for(int k=0;k<9;k++)if(R[k]>1)score[k]+=q.w[h][k]*R[k];}
 int k=max_element(R.begin(),R.end())-R.begin();for(int j=0;j<9;j++)if(R[j]==R[k]&&score[j]>score[k])k=j;return k;
}
struct Proof{int kind,shift;uint32_t mask;uint64_t pieces;}; // kind0 infeasible,1 uniform witness,2 other
uint64_t raw_leaves=0,compressed_pieces=0,merge_nodes=0,merge_saved=0,alternative_replays=0,alternative_merges=0;
bool replay_witness(X const&x,Radii const&R,int k,uint32_t mask){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return true;
 auto A=verts(a),B=verts(b);auto&t=s[k];
 for(auto&p:A)for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100)return false;}return true;
}
Proof leaf(int kind){raw_leaves++;if(kind==1){assert(accepted_shift>=0&&accepted_mask);return {1,accepted_shift,accepted_mask,1};}return {kind,-1,0,1};}
Proof run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return leaf(2);}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return leaf(0);}
 if(z==1){t.direct++;t.rootdirect+=root;return leaf(1);}
 if(z==2){t.couple++;t.rootcouple+=root;return leaf(1);}
 int k=gradient_axis(x,R);if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return leaf(2);}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;X a=x,b=x;a[k]-=r[k];b[k]+=r[k];
 auto u=run(a,r,t,false),v=run(b,r,t,false);
 if((u.kind==1&&v.kind==0)||(u.kind==0&&v.kind==1)||(u.kind==1&&v.kind==1&&u.shift==v.shift&&u.mask==v.mask)){
  Proof w=u.kind==1?u:v;
#ifdef VERIFY_MERGE
  assert(replay_witness(x,R,w.shift,w.mask));
#endif
  merge_nodes++;merge_saved+=u.pieces+v.pieces-1;w.pieces=1;return w;
 }
 if(u.kind==1&&v.kind==1){
  vector<pair<int,uint32_t>> cands{{u.shift,u.mask},{v.shift,v.mask}};
  if(u.shift==v.shift){cands.push_back({u.shift,u.mask|v.mask});if(u.mask&v.mask)cands.push_back({u.shift,u.mask&v.mask});}
  vector<pair<int,uint32_t>> seen;
  for(auto c:cands){if(find(seen.begin(),seen.end(),c)!=seen.end())continue;seen.push_back(c);alternative_replays++;
   if(replay_witness(x,R,c.first,c.second)){alternative_merges++;merge_nodes++;merge_saved+=u.pieces+v.pieces-1;return {1,c.first,c.second,1};}
  }
 }
 return {2,-1,0,u.pieces+v.pieces};
}

struct Replay{uint64_t split=0,witness=0,inherited=0,empty=0,residual=0;};
void check(istream&in,X const&x,Radii const&R,Replay&t){char c;assert(in>>c);
 if(c=='S'){int k;assert(in>>k);assert(k>=0&&k<9&&R[k]>1&&R[k]%2==0);Radii r=R;r[k]/=2;X a=x,b=x;a[k]-=r[k];b[k]+=r[k];t.split++;check(in,a,r,t);check(in,b,r,t);return;}
 if(c=='W'){int k;uint32_t mask;assert(in>>k>>mask);assert(k>=0&&k<(int)s.size()&&mask>0&&mask<(1u<<30));assert(replay_witness(x,R,k,mask));t.witness++;return;}
 if(c=='I'){assert(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R));t.inherited++;return;}
 if(c=='Z'){assert(!feasible(limits(x,R,0))||!feasible(limits(x,R,1)));t.empty++;return;}
 assert(c=='U');assert(*max_element(R.begin(),R.end())==1);t.residual++;cout<<"UNRESOLVED ";for(int w:x)cout<<w<<",";cout<<endl;
}
int main(int argc,char**argv){assert(argc==2);setup();vector<int>mp;genmin3(5,0,mp);ifstream in(argv[1]);assert(in);string tag;int i,j;assert(in>>tag>>i>>j&&tag=="ROOT");assert(i>=0&&i<(int)banks[0].size()&&j>=0&&j<(int)banks[1].size());auto&u=banks[0][i];auto&v=banks[1][j];assert(u.canonical&&(!u.fixed||v.canonical));X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);Radii R{};R.fill(16);Replay t;check(in,x,R,t);assert(in>>tag&&tag=="END");assert(!(in>>tag));uint64_t pieces=t.witness+t.inherited+t.empty+t.residual;assert(pieces==t.split+1);cout<<"{\"A\":"<<i<<",\"B\":"<<j<<",\"split\":"<<t.split<<",\"pieces\":"<<pieces<<",\"witness\":"<<t.witness<<",\"inherited\":"<<t.inherited<<",\"empty\":"<<t.empty<<",\"residual\":"<<t.residual<<"}"<<endl;}

```

### independent_portable_replay.cpp

```cpp
#include <fstream>
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0,bestshift=0,lastcoupled=-1,accepted_shift=-1;uint32_t lastmask=0,accepted_mask=0;uint64_t cache_attempts=0,cache_hits=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 int best=-1;for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0,idx=0;uint32_t mask=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0){sum+=m;mask|=1u<<idx;}idx++;if(sum>=100){hint=kk;accepted_shift=kk;accepted_mask=mask;return 1;}}if(sum>best){best=sum;bestshift=kk;}}
 auto verify=[&](int k,uint32_t mask){
  auto&s=S[k];for(auto&x:A.verts)for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100)return false;}return true;
 };
 if(lastcoupled>=0){cache_attempts++;if(verify(lastcoupled,lastmask)){cache_hits++;accepted_shift=lastcoupled;accepted_mask=lastmask;return 2;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t i=0;i<rr.size()&&i<5;i++){auto v=rr[i];if(v.k==lastcoupled&&v.mask==lastmask)continue;if(verify(v.k,v.mask)){lastcoupled=v.k;lastmask=v.mask;accepted_shift=v.k;accepted_mask=v.mask;return 2;}}
 return 0;}


struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankzero(Q const&p,Q const&R,int n){
 if(p[0]+R[0]<=0||p[n-1]-R[n-1]>=256)return true;
 for(int j=1;j<n;j++)if(p[j]+R[j]<=p[j-1]-R[j-1])return true;return false;
}
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
int choose(int n,int k){int v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
int rankA(vector<int>const&p){int rank=0,lo=0;for(int j=0;j<5;j++){int v=lower_bound(GA.begin(),GA.end(),p[j])-GA.begin();assert(v>=lo&&v<(int)GA.size()&&GA[v]==p[j]);int rem=4-j;for(int u=lo;u<v;u++)rank+=choose((int)GA.size()-u+rem-1,rem);lo=v;}return rank;}
bool bankcontain(Q const&p,Q const&R,int n,vector<int>const&G,vector<int>&c){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=p[j]-12*(j+1);bool ok=false;for(int g:G)if(g>=prev&&z-R[j]>=4*g-8&&z+R[j]<=4*g+8){c.push_back(g);prev=g;ok=true;break;}if(!ok)return false;}
 return true;
}
bool mingap3(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;return true;
}
int nearA(int z){for(int i=0;i+1<(int)GA.size();i++)if(2*z<=4*(GA[i]+GA[i+1]))return GA[i];return GA.back();}
bool certified_min3(Q const&a,Q const&b,Q const&Ra,Q const&Rb){return mingap3(a,Ra,5)&&mingap3(b,Rb,4);}
int gradient_axis(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 auto&A=get(a,Ra,0);auto&B=get(b,Rb,1);Q Sa{},Sb{};
 for(auto&t:S[bestshift].terms){int m=100000,idx=0;for(int h=0;h<4;h++){auto f=t[h];int u=f.k+A.mn[f.ia]+B.mn[f.ib];if(u<m){m=u;idx=h;}}if(m>0){auto f=t[idx];for(int j=0;j<5;j++)if(Ra[j]>1)Sa[j]+=abs(C[0][f.ia][j])*Ra[j];for(int j=0;j<4;j++)if(Rb[j]>1)Sb[j]+=abs(C[1][f.ib][j])*Rb[j];}}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 for(int i=0;i<5;i++)if(Ra[i]==Ra[k]&&Sa[i]>Sa[k])k=i;
 for(int i=0;i<4;i++)if(Rb[i]==Rb[j]&&Sb[i]>Sb[j])j=i;
 return Ra[k]>Rb[j]||(Ra[k]==Rb[j]&&Sa[k]>=Sb[j])?k:5+j;
}
struct Proof{int kind,shift;uint32_t mask;uint64_t pieces;};
uint64_t raw_leaves=0,compressed_pieces=0,merge_nodes=0,merge_saved=0,alternative_replays=0,alternative_merges=0;
bool replay_witness(Q const&a,Q const&b,Q const&Ra,Q const&Rb,int k,uint32_t mask){
 auto A=calc(a,Ra,0),B=calc(b,Rb,1);if(A->verts.empty()||B->verts.empty())return true;auto&s=S[k];
 for(auto&x:A->verts)for(auto&y:B->verts){E e=endpoints(x,y);int t=e[s.p]-e[s.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1)z+=raw(e,t,s.terms[j]);if(z<100)return false;}return true;
}
Proof leaf(int kind){raw_leaves++;if(kind==1){assert(accepted_shift>=0&&accepted_mask);return {1,accepted_shift,accepted_mask,1};}return {kind,-1,0,1};}
Proof run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return leaf(2);}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return leaf(0);}
 if(z==1){t.direct++;t.rootdirect+=root;return leaf(1);}
 if(z==2){t.couple++;t.rootcouple+=root;return leaf(1);}
 int axis=gradient_axis(a,b,Ra,Rb),k=axis<5?axis:0,j=axis>=5?axis-5:0;bool splitA=axis<5;
 int R=splitA?Ra[k]:Rb[j];if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return leaf(2);}
 t.rootsplit+=root;t.split++;Proof u,v;
 if(splitA){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];u=run(x,b,r,Rb,t,false);v=run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];u=run(a,x,Ra,r,t,false);v=run(a,y,Ra,r,t,false);}
 if((u.kind==1&&v.kind==0)||(u.kind==0&&v.kind==1)||(u.kind==1&&v.kind==1&&u.shift==v.shift&&u.mask==v.mask)){
  Proof w=u.kind==1?u:v;
#ifdef VERIFY_MERGE
  assert(replay_witness(a,b,Ra,Rb,w.shift,w.mask));
#endif
  merge_nodes++;merge_saved+=u.pieces+v.pieces-1;w.pieces=1;return w;
 }
 if(u.kind==1&&v.kind==1){
  vector<pair<int,uint32_t>> cands{{u.shift,u.mask},{v.shift,v.mask}};
  if(u.shift==v.shift){cands.push_back({u.shift,u.mask|v.mask});if(u.mask&v.mask)cands.push_back({u.shift,u.mask&v.mask});}
  vector<pair<int,uint32_t>> seen;
  for(auto c:cands){if(find(seen.begin(),seen.end(),c)!=seen.end())continue;seen.push_back(c);alternative_replays++;
   if(replay_witness(a,b,Ra,Rb,c.first,c.second)){alternative_merges++;merge_nodes++;merge_saved+=u.pieces+v.pieces-1;return {1,c.first,c.second,1};}
  }
 }
 return {2,-1,0,u.pieces+v.pieces};
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}

struct Replay{uint64_t split=0,witness=0,inherited=0,empty=0,residual=0;};
void check(istream&in,Q const&a,Q const&b,Q const&Ra,Q const&Rb,Replay&t){char c;assert(in>>c);
 if(c=='S'){int k;assert(in>>k);assert(k>=0&&k<9);Q a0=a,a1=a,b0=b,b1=b,ra=Ra,rb=Rb;if(k<5){assert(ra[k]>1&&ra[k]%2==0);ra[k]/=2;a0[k]-=ra[k];a1[k]+=ra[k];}else{k-=5;assert(rb[k]>1&&rb[k]%2==0);rb[k]/=2;b0[k]-=rb[k];b1[k]+=rb[k];}t.split++;check(in,a0,b0,ra,rb,t);check(in,a1,b1,ra,rb,t);return;}
 if(c=='W'){int k;uint32_t mask;assert(in>>k>>mask);assert(k>=0&&k<(int)S.size()&&mask>0&&mask<(1u<<30));assert(replay_witness(a,b,Ra,Rb,k,mask));t.witness++;return;}
 if(c=='I'){assert((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb));t.inherited++;return;}
 if(c=='Z'){assert(calc(a,Ra,0)->verts.empty()||calc(b,Rb,1)->verts.empty());t.empty++;return;}
 assert(c=='U');assert(*max_element(Ra.begin(),Ra.end())==1&&*max_element(Rb.begin(),Rb.begin()+4)==1);t.residual++;cout<<"UNRESOLVED ";for(int w:a)cout<<w<<",";for(int k=0;k<4;k++)cout<<b[k]<<",";cout<<endl;
}
int main(int argc,char**argv){assert(argc==2);setup();ifstream in(argv[1]);assert(in);string tag;int i,j;assert(in>>tag>>i>>j&&tag=="ROOT");assert(i>=0&&i<(int)P[0].size()&&j>=0&&j<(int)P[1].size());auto&u=P[0][i];auto&v=P[1][j];int aa=compare(u.gaps),bb=compare(v.gaps);assert(aa<0||(aa==0&&bb<=0));Q R{};R.fill(16);Replay t;check(in,u.x,v.x,R,R,t);assert(in>>tag&&tag=="END");assert(!(in>>tag));uint64_t pieces=t.witness+t.inherited+t.empty+t.residual;assert(pieces==t.split+1);cout<<"{\"A\":"<<i<<",\"B\":"<<j<<",\"split\":"<<t.split<<",\"pieces\":"<<pieces<<",\"witness\":"<<t.witness<<",\"inherited\":"<<t.inherited<<",\"empty\":"<<t.empty<<",\"residual\":"<<t.residual<<"}"<<endl;}

```

### fine_primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,int rem,vector<int>&g,vector<Bank>&out){
 if(n==1){g.push_back(rem);auto r=g;reverse(r.begin(),r.end());Bank b{g,{},g<=r,g==r};int s=0;for(int i=0;i+1<(int)g.size();i++)b.pref.push_back(16*(s+=g[i]+1));out.push_back(b);g.pop_back();return;}
 for(int k=0;k<=rem;k++){g.push_back(k);gen(n-1,rem-k,g,out);g.pop_back();}
}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,4096,8192};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(6,10,g,banks[0]);gen(5,11,g,banks[1]);assert(banks[0].size()==3003&&banks[1].size()==1365);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){for(auto&t:s){int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-R*q.w[0]),max(0,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=1600)return true;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=4096;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,int R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=1600)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<1600){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct FStats{uint64_t visited=0,empty=0,direct=0,coupled=0,split=0,unresolved=0;};
void run(X const&x,int R,FStats&st){st.visited++;int z=test(x,R);
 if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.coupled++;return;}
 if(R==1){st.unresolved++;cout<<"FINE_UNRESOLVED ";for(int w:x)cout<<w<<",";cout<<endl;return;}
 st.split++;for(int m=0;m<512;m++){X y=x;for(int k=0;k<9;k++)y[k]+=(m>>k&1)?R/2:-R/2;run(y,R/2,st);}
}
int main(){setup();X x{};while(cin>>x[0]){for(int k=1;k<9;k++)cin>>x[k];cout<<"{\"root\":[";for(int i=0;i<9;i++)cout<<(i?",":"")<<x[i];cout<<"]";for(int&w:x)w*=16;FStats t;run(x,16,t);cout<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"coupled\":"<<t.coupled<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;assert(t.visited==1+512*t.split&&t.visited==t.empty+t.direct+t.coupled+t.split+t.unresolved);}}

```

### fine_independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int32_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?4096:ap?a[ap-1]:0)+(bp==5?4096:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> g){Q x{};int c=0;for(int i=0;i+1<(int)g.size();i++)x[i]=16*(c+=g[i]+1);P[b].push_back({x,g});}
void setup(){
 for(int a=0;a<=10;a++)for(int b=0;b<=10-a;b++)for(int c=0;c<=10-a-b;c++)for(int d=0;d<=10-a-b-c;d++)for(int e=0;e<=10-a-b-c-d;e++)add(0,{a,b,c,d,e,10-a-b-c-d-e});
 for(int a=0;a<=11;a++)for(int b=0;b<=11-a;b++)for(int c=0;c<=11-a-b;c++)for(int d=0;d<=11-a-b-c;d++)add(1,{a,b,c,d,11-a-b-c-d});
 assert(P[0].size()==3003&&P[1].size()==1365);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<int,Q>;map<Key,unique_ptr<Local>> cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=4096,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){Key k={R,q};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=1600)return 1;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=1600)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<1600){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct FStats{uint64_t visited=0,empty=0,direct=0,coupled=0,split=0,unresolved=0;};
void run(Q const&a,Q const&b,int R,FStats&st){st.visited++;int z=test(a,b,R);
 if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.coupled++;return;}
 if(R==1){st.unresolved++;cout<<"FINE_UNRESOLVED ";for(int w:a)cout<<w<<",";for(int i=0;i<4;i++)cout<<b[i]<<",";cout<<endl;return;}
 st.split++;for(int m=0;m<512;m++){Q x=a,y=b;for(int k=0;k<5;k++)x[k]+=(m>>k&1)?R/2:-R/2;for(int k=0;k<4;k++)y[k]+=(m>>(k+5)&1)?R/2:-R/2;run(x,y,R/2,st);}
}
int main(){setup();Q a{},b{};while(cin>>a[0]){for(int k=1;k<5;k++)cin>>a[k];for(int k=0;k<4;k++)cin>>b[k];cout<<"{\"root\":[";for(int i=0;i<5;i++)cout<<(i?",":"")<<a[i];for(int i=0;i<4;i++)cout<<","<<b[i];cout<<"]";for(int&w:a)w*=16;for(int&w:b)w*=16;FStats t;run(a,b,16,t);cout<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"coupled\":"<<t.coupled<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;assert(t.visited==1+512*t.split&&t.visited==t.empty+t.direct+t.coupled+t.split+t.unresolved);}}

```

### portable_certificate_trial.py

```python
import subprocess,json,pathlib,hashlib,time
prior={(r['A'],r['B']):r for r in json.load(open('proof_alternative_trial.json'))}
out=[]
for a,b in [(935,126),(1061,221)]:
 row={'A':a,'B':b};union=set()
 for m in ('primary','independent'):
  file=f'portable-cert-{m}-{a}-{b}.tree'
  t=time.monotonic();raw=subprocess.check_output(['./'+m+'_portable_certificate',str(a),str(a+1),str(b),file],text=True);pathlib.Path(f'portable-main-{m}-{a}-{b}.log').write_text(raw)
  l=raw.splitlines();r=json.loads(l[-1]);old=prior[a,b][m];assert r['visited']==old['nodes'] and r['compressed_pieces']==old['compressed_pieces'] and r['unresolved']==old['main_residuals']
  rs={tuple(map(int,x.split()[1].strip(',').split(','))) for x in l[:-1]};union.update(rs)
  artifact=pathlib.Path(file).read_bytes();row[m]={'nodes':r['visited'],'pieces':r['compressed_pieces'],'bytes':len(artifact),'sha256':hashlib.sha256(artifact).hexdigest(),'generation_seconds':time.monotonic()-t}
  for check in ('primary','independent'):
   t=time.monotonic();z=subprocess.check_output(['./'+check+'_portable_replay',file],text=True);pathlib.Path(f'portable-replay-{check}-of-{m}-{a}-{b}.log').write_text(z)
   lines=z.splitlines();q=json.loads(lines[-1]);rr={tuple(map(int,x.split()[1].strip(',').split(','))) for x in lines[:-1]}
   assert q['A']==a and q['B']==b and q['pieces']==r['compressed_pieces'] and q['residual']==r['unresolved']==len(lines)-1 and rr==rs
   row[m][check+'_replay']={**q,'seconds':time.monotonic()-t}
  print(a,b,m,row[m],flush=True)
 if union:
  raw=''.join(' '.join(map(str,x))+'\n' for x in sorted(union));pathlib.Path(f'portable-residuals-{a}-{b}.txt').write_text(raw)
  for m in ('primary','independent'):
   z=subprocess.check_output(['./fine_'+m],input=raw,text=True);pathlib.Path(f'portable-fine-{m}-{a}-{b}.log').write_text(z);rs=[json.loads(x) for x in z.splitlines()]
   assert {tuple(x['root']) for x in rs}==union and all(x['unresolved']==0 and x['visited']==1+512*x['split']==sum(x[k] for k in ('empty','direct','coupled','split','unresolved')) for x in rs)
   row['fine_'+m]={'roots':len(rs),'visited':sum(x['visited'] for x in rs),'unresolved':0}
 row['union_residuals']=len(union);out.append(row);pathlib.Path('portable_certificate_trial.json').write_text(json.dumps(out,indent=2)+'\n')

```

### portable_tamper_trial.py

```python
#!/usr/bin/env python3
"""Expected rejection tests on copied portable proof; source artifact unchanged."""
import hashlib,json,pathlib,subprocess,resource
resource.setrlimit(resource.RLIMIT_CORE,(0,0))
p=pathlib.Path('portable-cert-primary-935-126.tree');raw=p.read_bytes();lines=raw.decode('ascii').splitlines();i=next(k for k,s in enumerate(lines) if s.startswith('S '));j=next(k for k,s in enumerate(lines) if s.startswith('W '))
def changed(k,v):
 q=lines.copy();q[k]=v;return ('\n'.join(q)+'\n').encode()
shift=int(lines[j].split()[1])
controls={'invalid_split_axis':changed(i,'S 9'),'zero_witness_mask':changed(j,f'W {shift} 0'),'unsupported_inheritance':changed(j,'I'),'weak_witness_mask':changed(j,f'W {shift} 1'),'missing_end':('\n'.join(lines[:-1])+'\n').encode(),'trailing_token':raw+b'I\n'}
out={'source_sha256':hashlib.sha256(raw).hexdigest(),'controls':{}}
for label,data in controls.items():
 q=pathlib.Path('tamper-'+label+'.tree');q.write_bytes(data);results={}
 for m in ('primary','independent'):
  r=subprocess.run(['./'+m+'_portable_replay',str(q)],capture_output=True,text=True)
  results[m]={'returncode':r.returncode,'rejected':r.returncode!=0,'stderr_tail':r.stderr.strip().splitlines()[-1:]};
  assert r.returncode!=0,(label,m)
 out['controls'][label]={'sha256':hashlib.sha256(data).hexdigest(),'results':results}
assert p.read_bytes()==raw
print(json.dumps(out,indent=2))

```


---

# A linear denominator cutoff for every generic complementary slack k ≥ 8

**Group 13 mathematical research grid.** Theorem in the same sparse integral relation-atom model as the preceding slack-seven papers: primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. Write D=d+k, s=d+2. Assume the top numerator sum 2D, a complementary pair of units a+b=D with a,b strictly larger than each extra m, and extras satisfying Σ(m−1)=k (all remaining numerators are one). Assume the inverse residues (−m H⁻¹ mod D)≤D−m for both H=a,b and all extras. Then for every integer k≥8, D≥50k the determinant of the sparse relation matrix strictly exceeds the parameter-one reference

R1 = D d(d+1)²(2d−1)^(d−2).

The result does not cover failed inverse classes, small complements, noncomplementary profiles, lower numerator sums, or arbitrary dense support. It does not assert global optimality or anything about a private target.

## 1. Reduction and rank allowance

All distinct-role numerator pairs sum≤D (including repeated extras), so strict-row matching holds. In the matched coordinates take the standard strong row bound D+Σg_j W_j (ordinary and both complement roles), and weak row bound [D+Σ(D−h_j)W_j]/m for each extra m. Leaf bound D/gcd(D,h). For ordinary g_j=D−h_j; for a complement H, the signed inverse class has coefficient −1 at H and nonnegative g_j elsewhere, with g_j upper-safe by assumption. Opposite complement residue is one. Parent safety g_j(D−H)≥h_j follows from D−H>m and g_j≥1 for extras, and holds with equality for the opposite complement. Every directed edge slope is at least one: a weak receiving row sees D−h_j≥m; strong slopes are positive integers. The signed inverse and strict-row matching argument and paid branch/cycle reduction are the same as in the preceding generic slack-seven theorem, without a fixed-k restriction.

For any prime p|D, let e=v_p(D), E_p=# extras divisible by p^e, and b=2+min E_p. Choose the minimizing prime. Every original functional graph component with at least one nonexceptional role contributes a mod-p right kernel by reducing its numerator-vector relation after dividing by its minimum p-valuation. A component consisting exclusively of exceptional roles might not; charge it to one such role. Every nonexceptional leaf contributes a zero row in the matched matrix mod p; exceptional leaves pay at most one each. Taking the larger of one and leaf count in each component, total ≤2+E_p: rank deficiency of A mod p is at most two because adding the primitive residual column produces a cyclic quotient, and component blocks are disjoint. Thus paid branch and cycle cuts produce t paths and c disjoint pure weak cycles with t+c≤b. The arithmetic bound is not a claim that the graph after cutting is feasible: cut a branch to retain an edge, use its slope≥1; for a cycle with another retained child, or a bare strong cycle, complementary slope product≥1 pays the signed subtraction, retaining paths. Pure weak cycles remain with signed determinant product and unit minimum weights. These standard reductions preserve a lower bound on the original determinant.

## 2. Product certificate independent of transition signatures

Set P=∏m over extras, so P≤2^k since m≤2^(m−1). Assign baseline 2D to ordinary and complement rows and 2D/m to weak rows. A terminal loses a factor at most 2, and each complement strong unary or leaf row loses at most 2 (double-charging a complement terminal is harmless). All other nonterminal rows with child h contribute their baseline times 1−h/(2D). In the disjoint paths/cycles each child occurs at most once. Omitting any factors ≤1 only increases their product, so bound the loss by the product over all roles. The complementary pair has numerator sum D, and all remaining roles sum D, hence each group has product ≥1−sum h/(2D)=1/2, by the elementary product inequality on [0,1]. Total child loss at most 4.

Pure weak cycles have length ≥2, each unary diagonal lower ≥D/m≥D/(k+1)≥2. For even sign, subtraction of the unit edge product loses at most 1/4 of the product, and odd sign only increases it. Consequently terminal and cycle factor 2^(−t)(3/4)^c≥2^(−b). Combining the four contributions gives

L ≥ (2D)^s / (16 P 2^b).

This product argument holds for every allowed topology and multiplicity, not merely the sampled paths in the replay.

## 3. Exact cutoff D≥50k

R1≤D^4(2d−1)^(d−2). The preceding bound implies

L/R1 ≥ (1+δ)^(D−k−2)/(P 2^b),  δ=(2k+1)/(2D−2k−1)≥k/D.

Let n=⌊(D−k−2)/k⌋. At k≥8 and D≥50k, nδ≥1−(2k+2)/D≥191/200 and (n−1)δ≥1−(3k+2)/D≥187/200. The quadratic binomial truncation gives

(1+δ)^n ≥ 1+nδ+n(n−1)δ²/2 ≥192117/80000 >12/5.

There are k full n-blocks, so L/R1 > (6/5)^k / 2^b using P≤2^k.

For 8≤k≤16, exhaustive partition recursion and independent multiplicity enumeration give respective maximum lcm of extras 30,60,60,84,105,210,210,420,420; each is <50k. Thus b=2. Already (6/5)^8/4=419904/390625>1.

For k≥17, D≥850>lcm(1,…,8)=840, so D has a complete prime-power divisor ≥9. Every extra divisible by it costs at least 8 units of slack. Hence b≤2+⌊k/8⌋. At k=16 the weaker ratio (6/5)^16/16=176319369216/152587890625>1; each complete increment by eight multiplies the lower ratio by (6/5)^8/2>1, and intermediate increments only improve it. This proves strict exclusion at all stated k and D. No shared prime divisor assumption is needed.

## 4. Exact independent arithmetic replay

The following replay compares two distinct finite lcm enumeration procedures and checks all exact constants. It then independently constructs 68 deterministic synthetic path/cycle factorizations, including rank budgets 2,3,4,5, cycles and repeated prime factors; all satisfy the exact integer-scaled product certificate and strict comparison. These are illustrative regression controls, not the proof or actual relation realizations. No timing or feasibility claim.

### replay.py

SHA-256: `41bb3cb91897fa2b983c1b5c93fe614d765992104979d0a397b93e56635ddbae`

```python
import math,itertools,functools,json,random,collections
from fractions import Fraction as F
@functools.lru_cache(None)
def partitions(k,lo=1):
 if k==0:return ((),)
 return tuple((j,)+q for j in range(lo,k+1) for q in partitions(k-j,j))
def multiplicities(k):
 best=1;arg=None
 def dfs(j,rem,L,e):
  nonlocal best,arg
  if rem==0:
   if L>best:best=L;arg=e
   return
  if j>rem:return
  for n in range(rem//j+1):dfs(j+1,rem-n*j,math.lcm(L,j+1) if n else L,e+(j+1,)*n)
 dfs(1,k,1,());return best,arg
lcm=[]
for k in range(8,17):
 a=max(math.lcm(*(v+1 for v in p)) for p in partitions(k));b,w=multiplicities(k);assert a==b<50*k;lcm.append(dict(k=k,max_lcm=a,witness=w,partitions=len(partitions(k))))
quadratic=1+F(191,200)+F(191*187,2*200*200);assert quadratic==F(192117,80000)>F(12,5);assert F(6,5)**8/4>1 and F(6,5)**16/16>1 and F(6,5)**8/2>1
rng=random.Random(131378);fixtures=[]
for k in range(8,21):
 P=partitions(k)
 for j in range(5):
  e=tuple(v+1 for v in P[rng.randrange(len(P))]);D=50*k+1+2*j;fixtures.append((k,D,e))
# Genuine higher-rank allowances: min exceptional counts 1,2,3.
for e,D in [((2,3,5,7,11,3),2310),((2,3,5,7,11)*2,2310),((2,3,5,7,11,13)*3,30030)]:
 k=sum(v-1 for v in e);assert D>=50*k;fixtures.append((k,D,e))
S=collections.Counter();rows=[]
def prod_counts(vals):
 C=collections.Counter(vals);return math.prod(pow(v,n) for v,n in C.items())
for z,(k,D,e) in enumerate(fixtures):
 A=next(a for a in range(max(e)+1,D//2+1) if math.gcd(a,D)==1 and all((-m*pow(H,-1,D))%D<=D-m for H in (a,D-a) for m in e));B=D-A;d=D-k;s=d+2;h=[A,B,*e]+[1]*(D-k-len(e));assert len(h)==s and sum(h)==2*D;P=math.prod(e);assert P<=2**k
 primes=[];q=D;p=2
 while p*p<=q:
  if q%p==0:
   r=1
   while q%p==0:q//=p;r*=p
   primes.append(r)
  p+=1
 if q>1:primes.append(q)
 b=2+min(sum(m%r==0 for m in e) for r in primes);assert b<=2+k//8 if k>=17 else b==2
 # All ordinary and complement rows strong; all extras weak.
 def cost(i,j):
  if j is None:return D*i//math.gcd(D,i) if i in e else D
  return 2*D-j if i in e else D+(-j*pow(i,-1,D))%D
 weak=list(e);rng.shuffle(weak);cnum=min(b-1,len(weak)//2,z%max(1,b));cycs=[]
 for _ in range(cnum):cycs.append((weak.pop(),weak.pop()))
 remaining=h[:]
 for c in cycs:
  for m in c:remaining.remove(m)
 rng.shuffle(remaining);t=min(b-cnum,1+(z%(b-cnum)));cuts=sorted(rng.sample(range(1,len(remaining)),t-1));chunks=[remaining[i:j] for i,j in zip([0,*cuts],[*cuts,len(remaining)])]
 path_factors=[cost(i,j) for path in chunks for i,j in zip(path,(*path[1:],None))];cycle_factors=[prod_counts(cost(i,k) for i,k in zip(c,c[1:]+c[:1]))+(-1)**(len(c)-1)*math.prod(c) for c in cycs];L=prod_counts(path_factors+cycle_factors)
 assert L*(16*2**b)>=pow(2*D,s)
 R=D*d*(d+1)**2*pow(2*d-1,d-2);assert L>R*P
 # Recalculate exact factored base loss using all-child normalized factor (avoid enormous decimal output).
 assert t+cnum<=b;S['fixtures']+=1;S['path_blocks']+=t;S['weak_cycles']+=cnum;S['rank_budget_'+str(b)]+=1;rows.append(dict(k=k,D=D,a=A,extras=e,rank_budget=b,paths=t,cycles=cnum,scaled_lower_bit_length=L.bit_length(),reference_product_bit_length=(R*P).bit_length()))
print(json.dumps(dict(lcm=lcm,quadratic=str(quadratic),base_k8=str(F(6,5)**8/4),base_k16=str(F(6,5)**16/16),stats=dict(S),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `3802215e7778c3cf5b11b90c232f6ef21f3d6e02033e614f2c9724cf7a907496`

```json
{
  "lcm": [
    {
      "k": 8,
      "max_lcm": 30,
      "witness": [
        2,
        2,
        3,
        5
      ],
      "partitions": 22
    },
    {
      "k": 9,
      "max_lcm": 60,
      "witness": [
        3,
        4,
        5
      ],
      "partitions": 30
    },
    {
      "k": 10,
      "max_lcm": 60,
      "witness": [
        2,
        3,
        4,
        5
      ],
      "partitions": 42
    },
    {
      "k": 11,
      "max_lcm": 84,
      "witness": [
        3,
        4,
        7
      ],
      "partitions": 56
    },
    {
      "k": 12,
      "max_lcm": 105,
      "witness": [
        3,
        5,
        7
      ],
      "partitions": 77
    },
    {
      "k": 13,
      "max_lcm": 210,
      "witness": [
        2,
        3,
        5,
        7
      ],
      "partitions": 101
    },
    {
      "k": 14,
      "max_lcm": 210,
      "witness": [
        2,
        2,
        3,
        5,
        7
      ],
      "partitions": 135
    },
    {
      "k": 15,
      "max_lcm": 420,
      "witness": [
        3,
        4,
        5,
        7
      ],
      "partitions": 176
    },
    {
      "k": 16,
      "max_lcm": 420,
      "witness": [
        2,
        3,
        4,
        5,
        7
      ],
      "partitions": 231
    }
  ],
  "quadratic": "192117/80000",
  "base_k8": "419904/390625",
  "base_k16": "176319369216/152587890625",
  "stats": {
    "fixtures": 68,
    "path_blocks": 69,
    "weak_cycles": 38,
    "rank_budget_2": 65,
    "rank_budget_3": 1,
    "rank_budget_4": 1,
    "rank_budget_5": 1
  },
  "rows": [
    {
      "k": 8,
      "D": 401,
      "a": 5,
      "extras": [
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 3808,
      "reference_product_bit_length": 3801
    },
    {
      "k": 8,
      "D": 403,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 3830,
      "reference_product_bit_length": 3824
    },
    {
      "k": 8,
      "D": 405,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 3852,
      "reference_product_bit_length": 3847
    },
    {
      "k": 8,
      "D": 407,
      "a": 8,
      "extras": [
        3,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 3874,
      "reference_product_bit_length": 3866
    },
    {
      "k": 8,
      "D": 409,
      "a": 10,
      "extras": [
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 3896,
      "reference_product_bit_length": 3887
    },
    {
      "k": 9,
      "D": 451,
      "a": 9,
      "extras": [
        3,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4356,
      "reference_product_bit_length": 4346
    },
    {
      "k": 9,
      "D": 453,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4378,
      "reference_product_bit_length": 4370
    },
    {
      "k": 9,
      "D": 455,
      "a": 6,
      "extras": [
        2,
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4401,
      "reference_product_bit_length": 4393
    },
    {
      "k": 9,
      "D": 457,
      "a": 6,
      "extras": [
        3,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4423,
      "reference_product_bit_length": 4415
    },
    {
      "k": 9,
      "D": 459,
      "a": 7,
      "extras": [
        2,
        2,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4446,
      "reference_product_bit_length": 4438
    },
    {
      "k": 10,
      "D": 501,
      "a": 13,
      "extras": [
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4911,
      "reference_product_bit_length": 4899
    },
    {
      "k": 10,
      "D": 503,
      "a": 5,
      "extras": [
        3,
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4936,
      "reference_product_bit_length": 4926
    },
    {
      "k": 10,
      "D": 505,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 4957,
      "reference_product_bit_length": 4949
    },
    {
      "k": 10,
      "D": 507,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 4980,
      "reference_product_bit_length": 4974
    },
    {
      "k": 10,
      "D": 509,
      "a": 8,
      "extras": [
        3,
        3,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 5003,
      "reference_product_bit_length": 4993
    },
    {
      "k": 11,
      "D": 551,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        4,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 5474,
      "reference_product_bit_length": 5465
    },
    {
      "k": 11,
      "D": 553,
      "a": 8,
      "extras": [
        2,
        5,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 5497,
      "reference_product_bit_length": 5487
    },
    {
      "k": 11,
      "D": 555,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 5520,
      "reference_product_bit_length": 5513
    },
    {
      "k": 11,
      "D": 557,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        3,
        3,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 5544,
      "reference_product_bit_length": 5536
    },
    {
      "k": 11,
      "D": 559,
      "a": 8,
      "extras": [
        3,
        4,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 5567,
      "reference_product_bit_length": 5556
    },
    {
      "k": 12,
      "D": 601,
      "a": 6,
      "extras": [
        2,
        2,
        4,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6044,
      "reference_product_bit_length": 6034
    },
    {
      "k": 12,
      "D": 603,
      "a": 7,
      "extras": [
        2,
        2,
        6,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6067,
      "reference_product_bit_length": 6056
    },
    {
      "k": 12,
      "D": 605,
      "a": 12,
      "extras": [
        3,
        3,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6090,
      "reference_product_bit_length": 6078
    },
    {
      "k": 12,
      "D": 607,
      "a": 12,
      "extras": [
        3,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6114,
      "reference_product_bit_length": 6100
    },
    {
      "k": 12,
      "D": 609,
      "a": 10,
      "extras": [
        2,
        4,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6137,
      "reference_product_bit_length": 6125
    },
    {
      "k": 13,
      "D": 651,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        5,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6619,
      "reference_product_bit_length": 6607
    },
    {
      "k": 13,
      "D": 653,
      "a": 6,
      "extras": [
        2,
        2,
        3,
        3,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6642,
      "reference_product_bit_length": 6632
    },
    {
      "k": 13,
      "D": 655,
      "a": 11,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6666,
      "reference_product_bit_length": 6654
    },
    {
      "k": 13,
      "D": 657,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        3,
        3,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 6689,
      "reference_product_bit_length": 6679
    },
    {
      "k": 13,
      "D": 659,
      "a": 10,
      "extras": [
        2,
        3,
        3,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 6713,
      "reference_product_bit_length": 6700
    },
    {
      "k": 14,
      "D": 701,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        3,
        3,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7199,
      "reference_product_bit_length": 7190
    },
    {
      "k": 14,
      "D": 703,
      "a": 4,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        3
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7223,
      "reference_product_bit_length": 7215
    },
    {
      "k": 14,
      "D": 705,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7247,
      "reference_product_bit_length": 7238
    },
    {
      "k": 14,
      "D": 707,
      "a": 6,
      "extras": [
        2,
        3,
        3,
        3,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7270,
      "reference_product_bit_length": 7259
    },
    {
      "k": 14,
      "D": 709,
      "a": 13,
      "extras": [
        2,
        2,
        2,
        12
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7294,
      "reference_product_bit_length": 7280
    },
    {
      "k": 15,
      "D": 751,
      "a": 9,
      "extras": [
        4,
        6,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7785,
      "reference_product_bit_length": 7770
    },
    {
      "k": 15,
      "D": 753,
      "a": 5,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        3,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7809,
      "reference_product_bit_length": 7800
    },
    {
      "k": 15,
      "D": 755,
      "a": 8,
      "extras": [
        2,
        5,
        5,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7833,
      "reference_product_bit_length": 7819
    },
    {
      "k": 15,
      "D": 757,
      "a": 12,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 7857,
      "reference_product_bit_length": 7843
    },
    {
      "k": 15,
      "D": 759,
      "a": 10,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 7881,
      "reference_product_bit_length": 7868
    },
    {
      "k": 16,
      "D": 801,
      "a": 10,
      "extras": [
        3,
        4,
        4,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8375,
      "reference_product_bit_length": 8360
    },
    {
      "k": 16,
      "D": 803,
      "a": 8,
      "extras": [
        2,
        2,
        4,
        6,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 8399,
      "reference_product_bit_length": 8385
    },
    {
      "k": 16,
      "D": 805,
      "a": 12,
      "extras": [
        2,
        3,
        4,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8423,
      "reference_product_bit_length": 8407
    },
    {
      "k": 16,
      "D": 807,
      "a": 13,
      "extras": [
        3,
        3,
        3,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 8447,
      "reference_product_bit_length": 8432
    },
    {
      "k": 16,
      "D": 809,
      "a": 5,
      "extras": [
        3,
        3,
        3,
        3,
        3,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8472,
      "reference_product_bit_length": 8460
    },
    {
      "k": 17,
      "D": 851,
      "a": 3,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 8970,
      "reference_product_bit_length": 8961
    },
    {
      "k": 17,
      "D": 853,
      "a": 10,
      "extras": [
        2,
        2,
        2,
        4,
        4,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 8994,
      "reference_product_bit_length": 8979
    },
    {
      "k": 17,
      "D": 855,
      "a": 11,
      "extras": [
        5,
        7,
        8
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9018,
      "reference_product_bit_length": 9001
    },
    {
      "k": 17,
      "D": 857,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        4,
        4,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9043,
      "reference_product_bit_length": 9031
    },
    {
      "k": 17,
      "D": 859,
      "a": 11,
      "extras": [
        5,
        5,
        10
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9067,
      "reference_product_bit_length": 9049
    },
    {
      "k": 18,
      "D": 901,
      "a": 8,
      "extras": [
        7,
        7,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9569,
      "reference_product_bit_length": 9550
    },
    {
      "k": 18,
      "D": 903,
      "a": 8,
      "extras": [
        2,
        5,
        5,
        5,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9593,
      "reference_product_bit_length": 9577
    },
    {
      "k": 18,
      "D": 905,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        4,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9617,
      "reference_product_bit_length": 9606
    },
    {
      "k": 18,
      "D": 907,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3,
        6,
        6
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 9642,
      "reference_product_bit_length": 9627
    },
    {
      "k": 18,
      "D": 909,
      "a": 7,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        5,
        5,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 9666,
      "reference_product_bit_length": 9653
    },
    {
      "k": 19,
      "D": 951,
      "a": 10,
      "extras": [
        2,
        2,
        4,
        7,
        9
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10171,
      "reference_product_bit_length": 10153
    },
    {
      "k": 19,
      "D": 953,
      "a": 8,
      "extras": [
        3,
        3,
        4,
        4,
        4,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10196,
      "reference_product_bit_length": 10180
    },
    {
      "k": 19,
      "D": 955,
      "a": 12,
      "extras": [
        4,
        4,
        4,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10221,
      "reference_product_bit_length": 10202
    },
    {
      "k": 19,
      "D": 957,
      "a": 13,
      "extras": [
        2,
        3,
        3,
        5,
        11
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10245,
      "reference_product_bit_length": 10227
    },
    {
      "k": 19,
      "D": 959,
      "a": 8,
      "extras": [
        2,
        2,
        2,
        2,
        5,
        6,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10270,
      "reference_product_bit_length": 10253
    },
    {
      "k": 20,
      "D": 1001,
      "a": 5,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        4,
        4
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10778,
      "reference_product_bit_length": 10766
    },
    {
      "k": 20,
      "D": 1003,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        5,
        5,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10802,
      "reference_product_bit_length": 10788
    },
    {
      "k": 20,
      "D": 1005,
      "a": 16,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        14
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10827,
      "reference_product_bit_length": 10808
    },
    {
      "k": 20,
      "D": 1007,
      "a": 8,
      "extras": [
        2,
        2,
        4,
        5,
        6,
        7
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 1,
      "scaled_lower_bit_length": 10852,
      "reference_product_bit_length": 10834
    },
    {
      "k": 20,
      "D": 1009,
      "a": 6,
      "extras": [
        2,
        2,
        2,
        2,
        3,
        3,
        3,
        3,
        3,
        3,
        5
      ],
      "rank_budget": 2,
      "paths": 1,
      "cycles": 0,
      "scaled_lower_bit_length": 10877,
      "reference_product_bit_length": 10863
    },
    {
      "k": 25,
      "D": 2310,
      "a": 13,
      "extras": [
        2,
        3,
        5,
        7,
        11,
        3
      ],
      "rank_budget": 3,
      "paths": 1,
      "cycles": 2,
      "scaled_lower_bit_length": 27838,
      "reference_product_bit_length": 27814
    },
    {
      "k": 46,
      "D": 2310,
      "a": 13,
      "extras": [
        2,
        3,
        5,
        7,
        11,
        2,
        3,
        5,
        7,
        11
      ],
      "rank_budget": 4,
      "paths": 1,
      "cycles": 2,
      "scaled_lower_bit_length": 27582,
      "reference_product_bit_length": 27538
    },
    {
      "k": 105,
      "D": 30030,
      "a": 17,
      "extras": [
        2,
        3,
        5,
        7,
        11,
        13,
        2,
        3,
        5,
        7,
        11,
        13,
        2,
        3,
        5,
        7,
        11,
        13
      ],
      "rank_budget": 5,
      "paths": 2,
      "cycles": 2,
      "scaled_lower_bit_length": 475061,
      "reference_product_bit_length": 474954
    }
  ]
}

```

## Next falsifiable question

Does an analogous universal cutoff exclude complementary profiles with a small complement a≤k+1, without assuming inverse admissibility?

Evidence required: an exact signed inverse safety and subunit-cycle compensation argument, with explicit dependence on k; exact product constants and a failed-bound control. Next action: derive a quadratic denominator cutoff and establish the first valid slack block, then separately test sharpness of the constants. Such a theorem would remain distinct from the generic scope here.


---

# Complete slack-eight top carry-cover classification

**Group 13 mathematical research grid — necessary profile theorem.** Let D=d+8=s+6≥10, s=D−6, strictly fractional f_i=1−h_i/D of least denominator D, Σf≥d. Established carry-cover necessity: B_h={t=1,…,D−2: th mod D>D−h} cover all interior times. At top H=Σh=2D, exactly the following profiles have carry cover, filling ordinary ones to support s:

- Complementary unit pair a,D−a plus one of 22 extra lists: (2, 2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 3), (2, 2, 2, 2, 2, 4), (2, 2, 2, 2, 3, 3), (2, 2, 2, 2, 5), (2, 2, 2, 3, 4), (2, 2, 2, 6), (2, 2, 3, 3, 3), (2, 2, 3, 5), (2, 2, 4, 4), (2, 2, 7), (2, 3, 3, 4), (2, 3, 6), (2, 4, 5), (2, 8), (3, 3, 3, 3), (3, 3, 5), (3, 4, 4), (3, 7), (4, 6), (5, 5), (9,).
- 25 additional parametric families, adjoining D−a to an extra list, requiring gcd(a,D)=1, a<D/2 and all entries <D and fitting support:
  - a=2: (3, 3, 3, 4), (3, 3, 6), (3, 4, 5), (3, 8), (4, 4, 4), (4, 7), (5, 6), (10,)
  - a=3: (2, 2, 2, 2, 2, 6), (2, 2, 4, 6), (2, 2, 9), (2, 5, 6), (6, 6)
  - a=4: (2, 2, 2, 2, 8), (2, 2, 3, 8), (3, 3, 8), (5, 8), (12,)
  - a=5: (2, 2, 2, 10), (2, 3, 10), (4, 10)
  - a=6: (2, 2, 12), (3, 12)
  - a=7: (2, 14)
  - a=8: (16,)
- 134 isolated profiles, below. Carry coverage is not primitive lattice realization or a weighted determinant theorem, and no actual Omega implication.

|D|Isolated nonordinary profiles|
|---:|---|
|10|(4, 7, 8)|
|11|(2, 3, 5, 5, 7); (2, 5, 7, 7)|
|12|(2, 9, 10)|
|13|(2, 2, 2, 2, 2, 7, 9); (2, 2, 2, 3, 5, 5, 7); (2, 2, 2, 3, 7, 9); (2, 2, 3, 3, 4, 5, 7); (2, 3, 3, 3, 3, 5, 7); (2, 3, 3, 5, 5, 7); (2, 3, 3, 7, 9); (2, 3, 4, 4, 5, 7); (2, 3, 5, 7, 7); (2, 5, 7, 9); (3, 3, 3, 4, 5, 7); (3, 4, 5, 5, 7)|
|14|(2, 9, 12); (2, 10, 11); (6, 8, 9)|
|15|(2, 2, 2, 9, 11); (2, 3, 9, 11)|
|16|(6, 9, 10); (11, 13)|
|17|(2, 2, 2, 2, 2, 3, 7, 11); (2, 2, 2, 2, 2, 5, 7, 9); (2, 2, 2, 2, 2, 7, 13); (2, 2, 2, 2, 3, 8, 11); (2, 2, 2, 3, 3, 7, 11); (2, 2, 2, 3, 5, 7, 9); (2, 2, 2, 3, 7, 13); (2, 2, 2, 4, 5, 6, 9); (2, 2, 3, 3, 8, 11); (2, 2, 3, 4, 7, 11); (2, 2, 4, 5, 7, 9); (2, 3, 3, 3, 7, 11); (2, 3, 3, 5, 7, 9); (2, 3, 3, 7, 13); (2, 3, 4, 5, 6, 9); (2, 3, 4, 8, 11); (2, 3, 5, 7, 11); (2, 5, 5, 7, 9); (2, 5, 7, 13); (2, 11, 13); (3, 3, 3, 8, 11); (3, 3, 4, 7, 11); (3, 4, 5, 7, 9); (3, 5, 8, 11); (4, 4, 5, 6, 9); (5, 6, 7, 9); (6, 7, 13)|
|19|(2, 2, 2, 2, 2, 2, 2, 3, 5, 13); (2, 2, 2, 2, 2, 3, 3, 5, 13); (2, 2, 2, 2, 2, 3, 4, 7, 10); (2, 2, 2, 2, 3, 4, 5, 13); (2, 2, 2, 3, 3, 3, 5, 13); (2, 2, 2, 3, 3, 4, 7, 10); (2, 2, 2, 3, 5, 5, 13); (2, 2, 2, 5, 9, 11); (2, 2, 2, 9, 15); (2, 2, 2, 11, 13); (2, 2, 3, 3, 4, 5, 13); (2, 2, 3, 4, 4, 7, 10); (2, 2, 3, 10, 13); (2, 2, 4, 5, 7, 11); (2, 2, 4, 6, 7, 10); (2, 3, 3, 3, 3, 5, 13); (2, 3, 3, 3, 4, 7, 10); (2, 3, 3, 5, 5, 13); (2, 3, 4, 4, 5, 13); (2, 3, 4, 5, 7, 10); (2, 3, 5, 7, 13); (2, 3, 5, 9, 11); (2, 3, 7, 8, 10); (2, 3, 9, 15); (2, 3, 11, 13); (2, 5, 9, 13); (3, 3, 3, 4, 5, 13); (3, 3, 4, 4, 7, 10); (3, 3, 10, 13); (3, 4, 5, 5, 13); (3, 4, 5, 7, 11); (3, 4, 6, 7, 10); (3, 5, 8, 13); (4, 5, 9, 11); (4, 11, 13); (6, 8, 14)|
|20|(2, 3, 11, 14)|
|21|(2, 11, 17)|
|23|(2, 2, 2, 2, 2, 3, 7, 17); (2, 2, 2, 3, 3, 7, 17); (2, 2, 2, 5, 11, 13); (2, 2, 2, 9, 19); (2, 2, 3, 4, 7, 17); (2, 2, 4, 11, 15); (2, 3, 3, 3, 7, 17); (2, 3, 4, 11, 14); (2, 3, 5, 7, 17); (2, 3, 5, 11, 13); (2, 3, 9, 19); (2, 7, 11, 13); (2, 13, 17); (3, 3, 4, 7, 17); (3, 4, 11, 15); (4, 5, 11, 13); (5, 7, 8, 13); (6, 10, 16)|
|25|(2, 3, 7, 11, 13); (2, 3, 11, 19); (2, 11, 21); (4, 13, 17)|
|26|(3, 5, 11, 17)|
|27|(2, 2, 4, 5, 7, 19); (2, 5, 13, 17); (3, 4, 5, 7, 19)|
|29|(2, 2, 2, 2, 2, 3, 7, 23); (2, 2, 2, 3, 3, 7, 23); (2, 2, 3, 4, 7, 23); (2, 3, 3, 3, 7, 23); (2, 3, 4, 14, 17); (2, 3, 5, 7, 23); (2, 3, 7, 11, 17); (2, 5, 13, 19); (2, 11, 25); (3, 3, 4, 7, 23); (5, 14, 19)|
|31|(2, 3, 11, 25); (2, 5, 7, 11, 17); (3, 4, 5, 11, 19); (3, 5, 7, 11, 16)|
|32|(3, 5, 7, 11, 17)|
|37|(2, 3, 11, 31)|
|43|(2, 3, 11, 37); (3, 4, 5, 11, 31)|
|49|(2, 3, 11, 43)|

## 1. Unique large unit for D≥55

Each |B_h|=h−gcd(h,D). Write G=Σ(gcd(h,D)−1). At H=2D, overlap excess is 8−G≥0, total excess above ones D+6. Time1 requires b>D/2. Three large roles exceed the budget; two large odd D=2m+1 consume at least D−1 leaving ≤7, neither exceeds m+8; even D consumes ≥D leaving ≤6, neither exceeds m+7. Both large roles then ≤2D/3 for D≥55, and other roles ≤8, so time2 uncovered. Thus unique b. If nonunit, some prime p|gcd(b,D)≤9 lies in {2,3,5,7}. For p=2, time D/2 requires another large odd role. For p≥3 select ≤p−1 other roles covering kD/p; each covers strictly fewer than p h/D such times, so total h>(p−1)D/p. Add b and subtract role counts: total excess >D(1/2+(p−1)/p)−p>D+6 at D≥55. Contradiction.

Put a=D−b, a unit. B_a and B_b partition interior times; shift r=(t+1)a mod D so B_a is I=(0,a). Remaining excess a+7, total outside spills ≤8.

## 2. Eight-spill bound and finite totient cutoff

Use prior spill bounds for unit h and 1…7 spills: h≤4,9,13,17,21,25,29 (slack-seven classification). For eight spills and unit h, shifted sequence r_k=k c mod D (1≤k<h), c=a h⁻¹ mod D, and reflection r_(h−k)=a−r_k mod D. If c inside I, outside blocks wrap exactly once on returning to I. Let q be their number; hc=qD+a, shortest block length j≤floor(8/q). Since (j+1)c>D−a and a<D/2, h<(j+1)(2q+1)≤34 for q=1,…,8. Thus h≤33. If c outside and no consecutive inside, at most seven inside. Otherwise c=D−δ, δ<a. Reflection gives initial/final outside runs equal length L≤4. Entry r_(L+1)=kD−(L+1)δ<a, k≥1, yields (L+1)δ>D−a>a. Each inside run length≤L+1, at most 9−2L runs, total inside≤15, hence h≤24. Nonunit g≤9 yields periodic g-point orbits, each spilling at least floor(g/2), giving h≤g+8g/floor(g/2)≤27 and inside≤2×spills. Unit inside≤3×spills (h≤33 at eight spills gives ≤24 inside; earlier cases from prior bounds).

If no h=a remains, prior unit containment lemma implies wholly contained unit h is proper divisor of a and covers no coprime residue; a wholly contained nonunit set is empty by orbit width. All φ(a) coprime positions supplied by spilling sets, so φ(a)≤24. Prime powers can only involve p∈{2,3,5,7,11,13,17,19,23}, e2≤5,e3≤3,e5≤2 and all other exponents ≤1. Independent exponent enumeration yields 53 a, maximum90 (exact receipt). 

## 3. Large-D symbolic remainder

If a=1 or h=a appears, remaining excess partitions eight extra units, giving 22 lists. Otherwise residue1 inside B_a lies in spilling h≤33, hence h≡ka mod D with 1≤k≤h−1≤32 (also for nonunit). For D>2880=32·90, both h and ka below D, so equality. No h=a, thus 2a≤h≤a+8 and a≤8. Exhaust all partitions of a+7 without h=a and with at least one multiple ka (k≥2): exactly 25 families above. Conversely h=ka<D implies B_h contains B_a, so they are actual covers. Complementary pair covers directly.

## 4. Finite independent replay

D10…54 full sorted partitions of excess D+6, support≤D−6 and h<D. Direct carry masks and independent shifted-coordinate multiplicity enumeration agree exactly on 10,202 top profiles and all 134 isolated profiles. D55…2880 use proved unique unit b, a≤90, no h=a. Remaining excess a+7, h≤D/2, outside spill≤8 and full B_a cover. Forward DFS (2,479,980 nodes) and independent descending multiplicities (340,912 nodes) agree on 40,288 reduced profiles, all of 25 classes, zero new exceptions. Different nodes reflect different algorithms, not timing evidence. Top carry profiles fully classified. A weighted determinant proof must handle each branch independently.

## Appendix: full sources and output receipts

### classify.py

SHA-256: `f52150fbb018afcc9737d5194c72e2b0d6bcd34e38e16bff6ce3d1507abe7bd3`

```python
import math,itertools,functools,json,collections
def parts(n,lo=1):
 if n==0:yield ();return
 for j in range(lo,n+1):
  for q in parts(n-j,j):yield (j,)+q
def masks(D,cap=None):return [sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D if cap is None else cap+1)]
A=[a for a in range(1,91) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=24];print('A',A,flush=True)
S=collections.Counter();tiny=[];exceptions=[];families=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((2, 2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 3), (2, 2, 2, 2, 2, 4), (2, 2, 2, 2, 3, 3), (2, 2, 2, 2, 5), (2, 2, 2, 3, 4), (2, 2, 2, 6), (2, 2, 3, 3, 3), (2, 2, 3, 5), (2, 2, 4, 4), (2, 2, 7), (2, 3, 3, 4), (2, 3, 6), (2, 4, 5), (2, 8), (3, 3, 3, 3), (3, 3, 5), (3, 4, 4), (3, 7), (4, 6), (5, 5), (9,)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x>1))
   if len(h)<=D-6 and max(h)<D:W.add(h)
 for a,ps in ((2, ((3, 3, 3, 4), (3, 3, 6), (3, 4, 5), (3, 8), (4, 4, 4), (4, 7), (5, 6), (10,))), (3, ((2, 2, 2, 2, 2, 6), (2, 2, 4, 6), (2, 2, 9), (2, 5, 6), (6, 6))), (4, ((2, 2, 2, 2, 8), (2, 2, 3, 8), (3, 3, 8), (5, 8), (12,))), (5, ((2, 2, 2, 10), (2, 3, 10), (4, 10))), (6, ((2, 2, 12), (3, 12))), (7, ((2, 14),)), (8, ((16,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if len(h)<=D-6 and max(h)<D:W.add(h)
 return W
for D in range(10,55):
 M=masks(D);T=(1<<(D-1))-2;found=set()
 for p in parts(D+6):
  h=tuple(w+1 for w in p)
  if len(h)>D-6 or max(h)>=D:continue
  z=0
  for v in h:z|=M[v]
  if z==T:found.add(h)
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
print('tiny',tiny,flush=True)
for D in range(55,2881):
 M=masks(D,min(D-1,98));T=(1<<(D-1))-2;e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a;C=[(h,h-1,(M[h]&~M[a]).bit_count(),M[h]&M[a]) for h in range(2,min(D//2,a+8)+1) if h!=a and (M[h]&~M[a]).bit_count()<=8]
  suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][3]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==M[a] and len(hs)+1<=D-6:
     p=tuple(sorted((b,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p]);print('exception',exceptions[-1],flush=True)
     else:families[tuple(hs)]+=1
    return
   if (cover|suffix[i])!=M[a]:return
   for j in range(i,len(C)):
    h,w,z,m=C[j]
    if w>rem:break
    if z+spill<=8:rec(j,rem-w,spill+z,cover|m,(*hs,h))
  rec(0,a+7,0,0,())
 print('D',D,'nodes',S['nodes'],flush=True) if D%50==0 else None
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in families.items()}},indent=2))

```

### replay.py

SHA-256: `39dbe22c888a127a3f97aead90b8d260e9555f8a16e69bfa295865dce6eda2b2`

```python
import math,json,functools,collections,itertools
# Independent shifted-coordinate masks; DP enumerates multiplicities of each allowable role.
A=[]
for es in itertools.product(range(6),range(4),range(3),range(2),range(2),range(2),range(2),range(2),range(2)):
 primes=(2,3,5,7,11,13,17,19,23);a=math.prod(p**e for p,e in zip(primes,es));phi=math.prod((p-1)*p**(e-1) for p,e in zip(primes,es) if e)
 if phi<=24:A.append(a)
A=sorted(A);assert max(A)==90
S=collections.Counter();tiny=[];exceptions=[];fams=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((2, 2, 2, 2, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2, 3), (2, 2, 2, 2, 2, 4), (2, 2, 2, 2, 3, 3), (2, 2, 2, 2, 5), (2, 2, 2, 3, 4), (2, 2, 2, 6), (2, 2, 3, 3, 3), (2, 2, 3, 5), (2, 2, 4, 4), (2, 2, 7), (2, 3, 3, 4), (2, 3, 6), (2, 4, 5), (2, 8), (3, 3, 3, 3), (3, 3, 5), (3, 4, 4), (3, 7), (4, 6), (5, 5), (9,)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x!=1))
   if max(h)<D and len(h)<=D-6:W.add(h)
 for a,ps in ((2, ((3, 3, 3, 4), (3, 3, 6), (3, 4, 5), (3, 8), (4, 4, 4), (4, 7), (5, 6), (10,))), (3, ((2, 2, 2, 2, 2, 6), (2, 2, 4, 6), (2, 2, 9), (2, 5, 6), (6, 6))), (4, ((2, 2, 2, 2, 8), (2, 2, 3, 8), (3, 3, 8), (5, 8), (12,))), (5, ((2, 2, 2, 10), (2, 3, 10), (4, 10))), (6, ((2, 2, 12), (3, 12))), (7, ((2, 14),)), (8, ((16,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if max(h)<D and len(h)<=D-6:W.add(h)
 return W
for D in range(10,55):
 M=[sum(1<<q for q in range(1,D) if 0<q*h%D<h) for h in range(D)];T=(1<<D)-4;found=set()
 def dfs(h,rem,cov,hs):
  if rem==0:
   if cov==T:found.add(hs)
   return
  if h==D or len(hs)==D-6:return
  for v in range(h,min(D,rem+2)):
   dfs(v,rem-v+1,cov|M[v],hs+(v,))
 dfs(2,D+6,0,())
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
for D in range(55,2881):
 e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  ai=pow(a,-1,D);T=(1<<a)-2;C=[]
  for h in range(2,min(D//2,a+8)+1):
   if h==a:continue
   # Evaluate each r in I directly, and use exact |B_h|=h-gcd(h,D) for spill count.
   M=sum(1<<r for r in range(1,a) if 0<(h*ai*r)%D<h);out=h-math.gcd(h,D)-M.bit_count()
   if out<=8:C.append((h,M,out))
  # Descending candidate role; choose multiplicity directly.
  C=C[::-1];suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][1]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==T and len(hs)+1<=D-6:
     p=tuple(sorted((D-a,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p])
     else:fams[tuple(sorted(hs))]+=1
    return
   if i==len(C) or (cover|suffix[i])!=T:return
   h,M,z=C[i];lim=rem//(h-1)
   if z:lim=min(lim,(8-spill)//z)
   for k in range(lim+1):rec(i+1,rem-k*(h-1),spill+k*z,cover|(M if k else 0),hs+(h,)*k)
  rec(0,a+7,0,0,())
  
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in fams.items()}},indent=2))

```

### classify_log.txt

SHA-256: `8cee669412e788d4ff2c6e8fcbcb3f503cfee91447eecabab5c92042911e9510`

```text
A [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 32, 33, 34, 35, 36, 38, 39, 40, 42, 44, 45, 46, 48, 50, 52, 54, 56, 60, 66, 70, 72, 78, 84, 90]
tiny [[10, (4, 7, 8)], [11, (2, 3, 5, 5, 7)], [11, (2, 5, 7, 7)], [12, (2, 9, 10)], [13, (2, 2, 2, 2, 2, 7, 9)], [13, (2, 2, 2, 3, 5, 5, 7)], [13, (2, 2, 2, 3, 7, 9)], [13, (2, 2, 3, 3, 4, 5, 7)], [13, (2, 3, 3, 3, 3, 5, 7)], [13, (2, 3, 3, 5, 5, 7)], [13, (2, 3, 3, 7, 9)], [13, (2, 3, 4, 4, 5, 7)], [13, (2, 3, 5, 7, 7)], [13, (2, 5, 7, 9)], [13, (3, 3, 3, 4, 5, 7)], [13, (3, 4, 5, 5, 7)], [14, (2, 9, 12)], [14, (2, 10, 11)], [14, (6, 8, 9)], [15, (2, 2, 2, 9, 11)], [15, (2, 3, 9, 11)], [16, (6, 9, 10)], [16, (11, 13)], [17, (2, 2, 2, 2, 2, 3, 7, 11)], [17, (2, 2, 2, 2, 2, 5, 7, 9)], [17, (2, 2, 2, 2, 2, 7, 13)], [17, (2, 2, 2, 2, 3, 8, 11)], [17, (2, 2, 2, 3, 3, 7, 11)], [17, (2, 2, 2, 3, 5, 7, 9)], [17, (2, 2, 2, 3, 7, 13)], [17, (2, 2, 2, 4, 5, 6, 9)], [17, (2, 2, 3, 3, 8, 11)], [17, (2, 2, 3, 4, 7, 11)], [17, (2, 2, 4, 5, 7, 9)], [17, (2, 3, 3, 3, 7, 11)], [17, (2, 3, 3, 5, 7, 9)], [17, (2, 3, 3, 7, 13)], [17, (2, 3, 4, 5, 6, 9)], [17, (2, 3, 4, 8, 11)], [17, (2, 3, 5, 7, 11)], [17, (2, 5, 5, 7, 9)], [17, (2, 5, 7, 13)], [17, (2, 11, 13)], [17, (3, 3, 3, 8, 11)], [17, (3, 3, 4, 7, 11)], [17, (3, 4, 5, 7, 9)], [17, (3, 5, 8, 11)], [17, (4, 4, 5, 6, 9)], [17, (5, 6, 7, 9)], [17, (6, 7, 13)], [19, (2, 2, 2, 2, 2, 2, 2, 3, 5, 13)], [19, (2, 2, 2, 2, 2, 3, 3, 5, 13)], [19, (2, 2, 2, 2, 2, 3, 4, 7, 10)], [19, (2, 2, 2, 2, 3, 4, 5, 13)], [19, (2, 2, 2, 3, 3, 3, 5, 13)], [19, (2, 2, 2, 3, 3, 4, 7, 10)], [19, (2, 2, 2, 3, 5, 5, 13)], [19, (2, 2, 2, 5, 9, 11)], [19, (2, 2, 2, 9, 15)], [19, (2, 2, 2, 11, 13)], [19, (2, 2, 3, 3, 4, 5, 13)], [19, (2, 2, 3, 4, 4, 7, 10)], [19, (2, 2, 3, 10, 13)], [19, (2, 2, 4, 5, 7, 11)], [19, (2, 2, 4, 6, 7, 10)], [19, (2, 3, 3, 3, 3, 5, 13)], [19, (2, 3, 3, 3, 4, 7, 10)], [19, (2, 3, 3, 5, 5, 13)], [19, (2, 3, 4, 4, 5, 13)], [19, (2, 3, 4, 5, 7, 10)], [19, (2, 3, 5, 7, 13)], [19, (2, 3, 5, 9, 11)], [19, (2, 3, 7, 8, 10)], [19, (2, 3, 9, 15)], [19, (2, 3, 11, 13)], [19, (2, 5, 9, 13)], [19, (3, 3, 3, 4, 5, 13)], [19, (3, 3, 4, 4, 7, 10)], [19, (3, 3, 10, 13)], [19, (3, 4, 5, 5, 13)], [19, (3, 4, 5, 7, 11)], [19, (3, 4, 6, 7, 10)], [19, (3, 5, 8, 13)], [19, (4, 5, 9, 11)], [19, (4, 11, 13)], [19, (6, 8, 14)], [20, (2, 3, 11, 14)], [21, (2, 11, 17)], [23, (2, 2, 2, 2, 2, 3, 7, 17)], [23, (2, 2, 2, 3, 3, 7, 17)], [23, (2, 2, 2, 5, 11, 13)], [23, (2, 2, 2, 9, 19)], [23, (2, 2, 3, 4, 7, 17)], [23, (2, 2, 4, 11, 15)], [23, (2, 3, 3, 3, 7, 17)], [23, (2, 3, 4, 11, 14)], [23, (2, 3, 5, 7, 17)], [23, (2, 3, 5, 11, 13)], [23, (2, 3, 9, 19)], [23, (2, 7, 11, 13)], [23, (2, 13, 17)], [23, (3, 3, 4, 7, 17)], [23, (3, 4, 11, 15)], [23, (4, 5, 11, 13)], [23, (5, 7, 8, 13)], [23, (6, 10, 16)], [25, (2, 3, 7, 11, 13)], [25, (2, 3, 11, 19)], [25, (2, 11, 21)], [25, (4, 13, 17)], [26, (3, 5, 11, 17)], [27, (2, 2, 4, 5, 7, 19)], [27, (2, 5, 13, 17)], [27, (3, 4, 5, 7, 19)], [29, (2, 2, 2, 2, 2, 3, 7, 23)], [29, (2, 2, 2, 3, 3, 7, 23)], [29, (2, 2, 3, 4, 7, 23)], [29, (2, 3, 3, 3, 7, 23)], [29, (2, 3, 4, 14, 17)], [29, (2, 3, 5, 7, 23)], [29, (2, 3, 7, 11, 17)], [29, (2, 5, 13, 19)], [29, (2, 11, 25)], [29, (3, 3, 4, 7, 23)], [29, (5, 14, 19)], [31, (2, 3, 11, 25)], [31, (2, 5, 7, 11, 17)], [31, (3, 4, 5, 11, 19)], [31, (3, 5, 7, 11, 16)], [32, (3, 5, 7, 11, 17)], [37, (2, 3, 11, 31)], [43, (2, 3, 11, 37)], [43, (3, 4, 5, 11, 31)], [49, (2, 3, 11, 43)]]
D 100 nodes 339979
D 150 nodes 378250
D 200 nodes 416670
D 250 nodes 455427
D 300 nodes 493785
D 350 nodes 532049
D 400 nodes 570647
D 450 nodes 609137
D 500 nodes 647826
D 550 nodes 686202
D 600 nodes 724766
D 650 nodes 763219
D 700 nodes 801510
D 750 nodes 840253
D 800 nodes 878547
D 850 nodes 917336
D 900 nodes 955664
D 950 nodes 994116
D 1000 nodes 1032678
D 1050 nodes 1070935
D 1100 nodes 1109653
D 1150 nodes 1148164
D 1200 nodes 1186656
D 1250 nodes 1224941
D 1300 nodes 1263772
D 1350 nodes 1302048
D 1400 nodes 1340435
D 1450 nodes 1379095
D 1500 nodes 1417493
D 1550 nodes 1456097
D 1600 nodes 1494522
D 1650 nodes 1533145
D 1700 nodes 1571660
D 1750 nodes 1609895
D 1800 nodes 1648553
D 1850 nodes 1686836
D 1900 nodes 1725665
D 1950 nodes 1764061
D 2000 nodes 1802495
D 2050 nodes 1841021
D 2100 nodes 1879264
D 2150 nodes 1917953
D 2200 nodes 1956552
D 2250 nodes 1994925
D 2300 nodes 2033381
D 2350 nodes 2072136
D 2400 nodes 2110425
D 2450 nodes 2148759
D 2500 nodes 2187346
D 2550 nodes 2225861
D 2600 nodes 2264495
D 2650 nodes 2302841
D 2700 nodes 2341484
D 2750 nodes 2379889
D 2800 nodes 2418226
D 2850 nodes 2456919
{
  "totient_a": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    30,
    32,
    33,
    34,
    35,
    36,
    38,
    39,
    40,
    42,
    44,
    45,
    46,
    48,
    50,
    52,
    54,
    56,
    60,
    66,
    70,
    72,
    78,
    84,
    90
  ],
  "stats": {
    "tiny_profiles": 10202,
    "nodes": 2479980,
    "reduced_profiles": 40288
  },
  "tiny_exceptions": [
    [
      10,
      [
        4,
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        3,
        5,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        5,
        7,
        7
      ]
    ],
    [
      12,
      [
        2,
        9,
        10
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        2,
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        3,
        4,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        5,
        7,
        7
      ]
    ],
    [
      13,
      [
        2,
        5,
        7,
        9
      ]
    ],
    [
      13,
      [
        3,
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        3,
        4,
        5,
        5,
        7
      ]
    ],
    [
      14,
      [
        2,
        9,
        12
      ]
    ],
    [
      14,
      [
        2,
        10,
        11
      ]
    ],
    [
      14,
      [
        6,
        8,
        9
      ]
    ],
    [
      15,
      [
        2,
        2,
        2,
        9,
        11
      ]
    ],
    [
      15,
      [
        2,
        3,
        9,
        11
      ]
    ],
    [
      16,
      [
        6,
        9,
        10
      ]
    ],
    [
      16,
      [
        11,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        2,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        4,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        3,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        4,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        5,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        5,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        5,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        11,
        13
      ]
    ],
    [
      17,
      [
        3,
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        3,
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        3,
        4,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        3,
        5,
        8,
        11
      ]
    ],
    [
      17,
      [
        4,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        5,
        6,
        7,
        9
      ]
    ],
    [
      17,
      [
        6,
        7,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        11,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        4,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        10,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
        4,
        6,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
        5,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        5,
        7,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        3,
        7,
        8,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        3,
        11,
        13
      ]
    ],
    [
      19,
      [
        2,
        5,
        9,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        4,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        3,
        10,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        3,
        4,
        6,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        5,
        8,
        13
      ]
    ],
    [
      19,
      [
        4,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        4,
        11,
        13
      ]
    ],
    [
      19,
      [
        6,
        8,
        14
      ]
    ],
    [
      20,
      [
        2,
        3,
        11,
        14
      ]
    ],
    [
      21,
      [
        2,
        11,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        9,
        19
      ]
    ],
    [
      23,
      [
        2,
        2,
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        4,
        11,
        15
      ]
    ],
    [
      23,
      [
        2,
        3,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        3,
        4,
        11,
        14
      ]
    ],
    [
      23,
      [
        2,
        3,
        5,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        3,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        3,
        9,
        19
      ]
    ],
    [
      23,
      [
        2,
        7,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        13,
        17
      ]
    ],
    [
      23,
      [
        3,
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        3,
        4,
        11,
        15
      ]
    ],
    [
      23,
      [
        4,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        5,
        7,
        8,
        13
      ]
    ],
    [
      23,
      [
        6,
        10,
        16
      ]
    ],
    [
      25,
      [
        2,
        3,
        7,
        11,
        13
      ]
    ],
    [
      25,
      [
        2,
        3,
        11,
        19
      ]
    ],
    [
      25,
      [
        2,
        11,
        21
      ]
    ],
    [
      25,
      [
        4,
        13,
        17
      ]
    ],
    [
      26,
      [
        3,
        5,
        11,
        17
      ]
    ],
    [
      27,
      [
        2,
        2,
        4,
        5,
        7,
        19
      ]
    ],
    [
      27,
      [
        2,
        5,
        13,
        17
      ]
    ],
    [
      27,
      [
        3,
        4,
        5,
        7,
        19
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        2,
        3,
        4,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        4,
        14,
        17
      ]
    ],
    [
      29,
      [
        2,
        3,
        5,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        7,
        11,
        17
      ]
    ],
    [
      29,
      [
        2,
        5,
        13,
        19
      ]
    ],
    [
      29,
      [
        2,
        11,
        25
      ]
    ],
    [
      29,
      [
        3,
        3,
        4,
        7,
        23
      ]
    ],
    [
      29,
      [
        5,
        14,
        19
      ]
    ],
    [
      31,
      [
        2,
        3,
        11,
        25
      ]
    ],
    [
      31,
      [
        2,
        5,
        7,
        11,
        17
      ]
    ],
    [
      31,
      [
        3,
        4,
        5,
        11,
        19
      ]
    ],
    [
      31,
      [
        3,
        5,
        7,
        11,
        16
      ]
    ],
    [
      32,
      [
        3,
        5,
        7,
        11,
        17
      ]
    ],
    [
      37,
      [
        2,
        3,
        11,
        31
      ]
    ],
    [
      43,
      [
        2,
        3,
        11,
        37
      ]
    ],
    [
      43,
      [
        3,
        4,
        5,
        11,
        31
      ]
    ],
    [
      49,
      [
        2,
        3,
        11,
        43
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 3, 3, 4)": 1413,
    "(3, 3, 6)": 1413,
    "(3, 4, 5)": 1413,
    "(3, 8)": 1413,
    "(4, 4, 4)": 1413,
    "(4, 7)": 1413,
    "(5, 6)": 1413,
    "(10,)": 1413,
    "(2, 2, 2, 2, 2, 6)": 1884,
    "(2, 2, 4, 6)": 1884,
    "(2, 2, 9)": 1884,
    "(2, 5, 6)": 1884,
    "(6, 6)": 1884,
    "(2, 2, 2, 2, 8)": 1413,
    "(2, 2, 3, 8)": 1413,
    "(3, 3, 8)": 1413,
    "(5, 8)": 1413,
    "(12,)": 1413,
    "(2, 2, 12)": 942,
    "(3, 12)": 942,
    "(2, 14)": 2422,
    "(16,)": 1413,
    "(2, 2, 2, 10)": 2260,
    "(2, 3, 10)": 2260,
    "(4, 10)": 2260
  }
}

```

### replay_log.txt

SHA-256: `55813cd0af31ac7a1780efb583094806a5b2241e3fe2cb5293493f2007adac0a`

```text
{
  "totient_a": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    30,
    32,
    33,
    34,
    35,
    36,
    38,
    39,
    40,
    42,
    44,
    45,
    46,
    48,
    50,
    52,
    54,
    56,
    60,
    66,
    70,
    72,
    78,
    84,
    90
  ],
  "stats": {
    "tiny_profiles": 10202,
    "nodes": 340912,
    "reduced_profiles": 40288
  },
  "tiny_exceptions": [
    [
      10,
      [
        4,
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        3,
        5,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        5,
        7,
        7
      ]
    ],
    [
      12,
      [
        2,
        9,
        10
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        2,
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        3,
        4,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        5,
        7,
        7
      ]
    ],
    [
      13,
      [
        2,
        5,
        7,
        9
      ]
    ],
    [
      13,
      [
        3,
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        3,
        4,
        5,
        5,
        7
      ]
    ],
    [
      14,
      [
        2,
        9,
        12
      ]
    ],
    [
      14,
      [
        2,
        10,
        11
      ]
    ],
    [
      14,
      [
        6,
        8,
        9
      ]
    ],
    [
      15,
      [
        2,
        2,
        2,
        9,
        11
      ]
    ],
    [
      15,
      [
        2,
        3,
        9,
        11
      ]
    ],
    [
      16,
      [
        6,
        9,
        10
      ]
    ],
    [
      16,
      [
        11,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        2,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        4,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        3,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        4,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        5,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        5,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        5,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        11,
        13
      ]
    ],
    [
      17,
      [
        3,
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        3,
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        3,
        4,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        3,
        5,
        8,
        11
      ]
    ],
    [
      17,
      [
        4,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        5,
        6,
        7,
        9
      ]
    ],
    [
      17,
      [
        6,
        7,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        11,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        4,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        10,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        2,
        2,
        4,
        6,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        4,
        5,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        5,
        7,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        3,
        7,
        8,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        3,
        11,
        13
      ]
    ],
    [
      19,
      [
        2,
        5,
        9,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        4,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        3,
        10,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        3,
        4,
        6,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        5,
        8,
        13
      ]
    ],
    [
      19,
      [
        4,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        4,
        11,
        13
      ]
    ],
    [
      19,
      [
        6,
        8,
        14
      ]
    ],
    [
      20,
      [
        2,
        3,
        11,
        14
      ]
    ],
    [
      21,
      [
        2,
        11,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        9,
        19
      ]
    ],
    [
      23,
      [
        2,
        2,
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        2,
        4,
        11,
        15
      ]
    ],
    [
      23,
      [
        2,
        3,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        3,
        4,
        11,
        14
      ]
    ],
    [
      23,
      [
        2,
        3,
        5,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        3,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        3,
        9,
        19
      ]
    ],
    [
      23,
      [
        2,
        7,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        13,
        17
      ]
    ],
    [
      23,
      [
        3,
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        3,
        4,
        11,
        15
      ]
    ],
    [
      23,
      [
        4,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        5,
        7,
        8,
        13
      ]
    ],
    [
      23,
      [
        6,
        10,
        16
      ]
    ],
    [
      25,
      [
        2,
        3,
        7,
        11,
        13
      ]
    ],
    [
      25,
      [
        2,
        3,
        11,
        19
      ]
    ],
    [
      25,
      [
        2,
        11,
        21
      ]
    ],
    [
      25,
      [
        4,
        13,
        17
      ]
    ],
    [
      26,
      [
        3,
        5,
        11,
        17
      ]
    ],
    [
      27,
      [
        2,
        2,
        4,
        5,
        7,
        19
      ]
    ],
    [
      27,
      [
        2,
        5,
        13,
        17
      ]
    ],
    [
      27,
      [
        3,
        4,
        5,
        7,
        19
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        2,
        3,
        4,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        4,
        14,
        17
      ]
    ],
    [
      29,
      [
        2,
        3,
        5,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        7,
        11,
        17
      ]
    ],
    [
      29,
      [
        2,
        5,
        13,
        19
      ]
    ],
    [
      29,
      [
        2,
        11,
        25
      ]
    ],
    [
      29,
      [
        3,
        3,
        4,
        7,
        23
      ]
    ],
    [
      29,
      [
        5,
        14,
        19
      ]
    ],
    [
      31,
      [
        2,
        3,
        11,
        25
      ]
    ],
    [
      31,
      [
        2,
        5,
        7,
        11,
        17
      ]
    ],
    [
      31,
      [
        3,
        4,
        5,
        11,
        19
      ]
    ],
    [
      31,
      [
        3,
        5,
        7,
        11,
        16
      ]
    ],
    [
      32,
      [
        3,
        5,
        7,
        11,
        17
      ]
    ],
    [
      37,
      [
        2,
        3,
        11,
        31
      ]
    ],
    [
      43,
      [
        2,
        3,
        11,
        37
      ]
    ],
    [
      43,
      [
        3,
        4,
        5,
        11,
        31
      ]
    ],
    [
      49,
      [
        2,
        3,
        11,
        43
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 3, 3, 4)": 1413,
    "(4, 4, 4)": 1413,
    "(3, 4, 5)": 1413,
    "(3, 3, 6)": 1413,
    "(5, 6)": 1413,
    "(4, 7)": 1413,
    "(3, 8)": 1413,
    "(10,)": 1413,
    "(2, 2, 2, 2, 2, 6)": 1884,
    "(2, 2, 4, 6)": 1884,
    "(2, 5, 6)": 1884,
    "(6, 6)": 1884,
    "(2, 2, 9)": 1884,
    "(2, 2, 2, 2, 8)": 1413,
    "(2, 2, 3, 8)": 1413,
    "(3, 3, 8)": 1413,
    "(5, 8)": 1413,
    "(12,)": 1413,
    "(2, 2, 12)": 942,
    "(3, 12)": 942,
    "(2, 14)": 2422,
    "(16,)": 1413,
    "(2, 2, 2, 10)": 2260,
    "(2, 3, 10)": 2260,
    "(4, 10)": 2260
  }
}

```

## Next falsifiable question

Can all 22 generic complementary slack-eight lists be excluded with a single tighter cutoff and independent finite replay, including the small D where the inherited ordinary bridge fails? Evidence required: exact corner minima, all rank-exception budgets, finite comparisons and the explicit negative bridge control. Next action: finalize the encoded transition multiset DP corner results and compute finite rank-aware minima.


---

# A quadratic denominator cutoff for every small complementary slack k ≥ 44

**Group 13 mathematical research grid.** In the same sparse integral relation-atom model (primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows), write D=d+k, s=d+2. Assume top numerator sum 2D, complementary units a,B=D−a with 1≤a≤max extra≤k+1, and extras satisfying Σ(m−1)=k, remaining roles ordinary ones. For every integer k≥44 and D≥max(50k,(k+1)(k+2)), the determinant strictly exceeds the explicit earlier parameter-one reference R1=D d(d+1)²(2d−1)^(d−2). No inverse-admissibility assumption is required. This complements, but does not subsume, the generic linear cutoff. Noncomplementary profiles, low tops, smaller k or D, generic inverse failures and dense support remain outside scope.

## 1. Automatic inverse safety and strict matching

The weak roles are all extras and the small complement a if a>1; if a=1 it is an ordinary one. Let H denote any weak numerator. Weak-weak and weak-ordinary pairs sum≤D. A strict weak witness cannot overlap another strict weak or ordinary witness. For the strong B role use signed inverse B class, whose numerator is −1 at B and g_h=(h a⁻¹ mod D) at the other roles. Since gcd(a,D)=1, write g_h=(h+uD)/a with integer 0≤u<a. At the asserted cutoff,

g_h≤((a−1)D+h)/a≤D−h,   ag_h≥h,

because D≥(a+1)h. Also (D−a)g_h≥D−h: if g_h=1 then h=a and equality, otherwise g_h≥2 and D≥2a. Thus every outside coefficient is upper-safe and parent-safe. The signed class is not in the primitive box; upper violation is impossible, so a row with B weight W and outside weights N_h satisfies W≥D+Σg_hN_h. This row is strict B since x≤aW/D+(D−a)(W−D)/D<W. No simultaneous strict weak witness h there: hN_h>aW is impossible by ag_h≥h. Strict matching follows and supplies strong B affine row bound D+Σg_hW_h. Ordinary rows are strong D+Σ(D−h)W_h, weak m rows [D+Σ(D−h)W_h]/m, leaves D/gcd(D,h).

## 2. The only subunit slope is paid on every cycle

A weak recipient m may receive B with slope a/m<1. Every other slope≥1. If this edge lies on a cycle, the next recipient v receives m; if v is weak, its slope (D−m)/v≥m/a because D≥m(1+v/a), guaranteed by D≥(k+1)(k+2). For ordinary v the slope D−m also suffices, and for B it is g_m≥m/a. Thus the product of slopes along every cycle is ≥1. This is the same paid-cycle criterion as in the small-complement slack-five theorem; the proof here gives it for all asserted k. Branch cuts retain the needed weak edge when appropriate; a pure weak cycle retains its signed unit-weight minimum product, while attached or strong cycles are cut with their subtraction paid. No altered graph feasibility claim is made.

As in the generic universal theorem, choose the prime minimizing the number of extras divisible by the full prime power in D. Since a and B are units, the budget b=2+min E_p is unchanged. Path/cycle block count t+c≤b. With D≥50k≥2200>840, a full prime-power divisor≥9 exists, hence b≤2+⌊k/8⌋.

## 3. Exact product and threshold

Let P'=a∏m when a>1, and P'=∏m when a=1. Thus P'≤(k+1)2^k. Each weak role m baseline 2D/m; each strong/ordinary baseline 2D. Terminal penalty at most 2 per path, B only (one exceptional strong role) penalty at most 2, and all other unary factors contribute 1−h/(2D) for their distinct child h. Product over all roles ≥1/4 by the two groups of numerator sum D, as in the generic theorem. Every pure weak cycle penalty ≥3/4 because unary diagonal≥D/(k+1)≥2; t+c≤b. Consequently

L≥(2D)^s/(8 P'2^b).

Divide by R1≤D^4(2d−1)^(d−2); with δ=(2k+1)/(2D−2k−1), the ratio is at least 2(1+δ)^(D−k−2)/(P'2^b). The exact binomial bound of the generic theorem applies at D≥50k: (1+δ)^(D−k−2)>(12/5)^k. So

L/R1 > (6/5)^k/[2(k+1)2^⌊k/8⌋].

Denote the last expression q(k). It is >1 for every k=44,…,51 by exact arithmetic. Within a fixed floor(k/8) block it increases by ratio (6/5)(k+1)/(k+2)>1; each +8 multiplies by (6/5)^8(k+1)/(2(k+9))>1 for k≥44. All k≥44 excluded. This particular scalar argument fails at k=43 (q43≈0.900905), a negative control not a counterexample to the theorem at smaller slack. At k48 q48≈1.007613, so checking merely k44 without checking the power-of-two jump would be insufficient.

## 4. Exact regression

Independent deterministic synthetic arithmetic over 55 profiles, 319 signed-inverse safety and 2,058 two-edge compensation checks, exact path/cycle integer-scaled lower values and reference comparisons all match. These are arithmetic controls, not realized feasible relation matrices and not the proof. No runtime or private target inference.

### replay.py

SHA-256: `26a4a9e3d30d4e6a3371085b389129fef219856f05a2a3b8a76d35514791f852`

```python
import random,math,json,collections
from fractions import Fraction as F
def lower(k):return F(6,5)**k/(2*(k+1)*2**(k//8))
assert lower(43)<1 and lower(44)>1 and lower(48)>1
for k in range(44,52):
 assert lower(k)>1
 assert F(6,5)**8*F(k+1,2*(k+9))>1
rng=random.Random(138613)
S=collections.Counter();rows=[]
for k in [44,45,46,47,48,49,50,51,56,64,72]:
 for j in range(5):
  # Deterministic random composition of slack, plus all-twos extreme.
  e=[];r=k
  while r:
   v=1 if j==0 else rng.randint(1,min(r,k//3+1));e.append(v+1);r-=v
  D=max(50*k,(k+1)*(k+2))+1+2*j
  a=next(a for a in range(min(max(e),k+1),0,-1) if math.gcd(a,D)==1)
  B=D-a
  weak=e+[a] if a>1 else e
  h=[B,*weak]+[1]*(D-k+1-len(weak));s=D-k+2
  assert len(h)==s and sum(h)==2*D
  H=set(h);W=set(weak);P=math.prod(weak)
  assert P<=a*2**k
  def g(v):return (v*pow(a,-1,D))%D
  for v in H-{B}:
   assert 1<=g(v)<=D-v and a*g(v)>=v and (D-a)*g(v)>=D-v
   S['inverse_checks']+=1
  for m in W:
   for v in H-{B}:
    # When a weak row m receives B, the next recipient v receives m.
    if v==1:sl=F(D-m)
    else:sl=F(D-m,v)
    assert F(a,m)*sl>=1
    S['two_edge_checks']+=1
   assert F(a,m)*g(m)>=1
   S['two_edge_checks']+=1
  prime_powers=[];n=D;p=2
  while p*p<=n:
   if n%p==0:
    q=1
    while n%p==0:q*=p;n//=p
    prime_powers.append(q)
   p+=1
  if n>1:prime_powers.append(n)
  b=2+min(sum(m%q==0 for m in e) for q in prime_powers);assert b<=2+k//8
  def cost(i,v):
   if v is None:return D*i//math.gcd(i,D) if i in W else D
   if i in W:return 2*D-v
   if i==B:return D+g(v)
   return 2*D-v
  pool=h[:];cycs=[]
  if j%2 and len(weak)>=2:
   # These remain pure weak cycles. Cycles involving B need paid cuts instead.
   c=weak[:2];cycs.append(c)
   for m in c:pool.remove(m)
  rng.shuffle(pool);t=min(b-len(cycs),1+j%2)
  cuts=sorted(rng.sample(range(1,len(pool)),t-1))
  paths=[pool[i:l] for i,l in zip([0,*cuts],[*cuts,len(pool)])]
  factors=[cost(i,v) for path in paths for i,v in zip(path,(*path[1:],None))]
  factors += [math.prod(cost(i,v) for i,v in zip(c,c[1:]+c[:1]))+(-1)**(len(c)-1)*math.prod(c) for c in cycs]
  L=math.prod(pow(v,n) for v,n in collections.Counter(factors).items())
  assert len(paths)+len(cycs)<=b and L*8*2**b>=(2*D)**s
  d=D-k;R=D*d*(d+1)**2*(2*d-1)**(d-2);assert L>R*P
  S['fixtures']+=1;rows.append(dict(k=k,D=D,a=a,extras=e,b=b,paths=t,cycles=len(cycs)))
print(json.dumps(dict(ratio43=str(lower(43)),ratio44=str(lower(44)),ratio48=str(lower(48)),stats=dict(S),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `4eedb35964971cfc349b9a16381b0efad2a71fc9a819b642031466e785eed4e5`

```json
{
  "ratio43": "11278823517149400619739026292736/12505552149377763271331787109375",
  "ratio44": "30076862712398401652637403447296/28421709430404007434844970703125",
  "ratio48": "175408263338707478438181336904630272/174082970261224545538425445556640625",
  "stats": {
    "inverse_checks": 319,
    "two_edge_checks": 2058,
    "fixtures": 55
  },
  "rows": [
    {
      "k": 44,
      "D": 2201,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 44,
      "D": 2203,
      "a": 15,
      "extras": [
        14,
        3,
        15,
        11,
        6
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 44,
      "D": 2205,
      "a": 13,
      "extras": [
        15,
        14,
        11,
        3,
        3,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 44,
      "D": 2207,
      "a": 16,
      "extras": [
        5,
        16,
        12,
        7,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 44,
      "D": 2209,
      "a": 13,
      "extras": [
        10,
        5,
        13,
        13,
        4,
        3,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 45,
      "D": 2251,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 45,
      "D": 2253,
      "a": 11,
      "extras": [
        11,
        9,
        6,
        10,
        9,
        5,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 45,
      "D": 2255,
      "a": 16,
      "extras": [
        6,
        3,
        13,
        6,
        4,
        3,
        16,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 45,
      "D": 2257,
      "a": 17,
      "extras": [
        13,
        10,
        17,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 45,
      "D": 2259,
      "a": 16,
      "extras": [
        16,
        3,
        5,
        8,
        3,
        13,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 46,
      "D": 2301,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 46,
      "D": 2303,
      "a": 17,
      "extras": [
        10,
        17,
        2,
        13,
        3,
        4,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 46,
      "D": 2305,
      "a": 14,
      "extras": [
        8,
        10,
        15,
        7,
        8,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 46,
      "D": 2307,
      "a": 14,
      "extras": [
        11,
        14,
        10,
        15
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 46,
      "D": 2309,
      "a": 16,
      "extras": [
        8,
        8,
        9,
        2,
        16,
        7,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 47,
      "D": 2353,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 47,
      "D": 2355,
      "a": 17,
      "extras": [
        2,
        14,
        7,
        17,
        8,
        4,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 47,
      "D": 2357,
      "a": 15,
      "extras": [
        6,
        7,
        15,
        14,
        4,
        4,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 47,
      "D": 2359,
      "a": 15,
      "extras": [
        15,
        9,
        10,
        15,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 47,
      "D": 2361,
      "a": 11,
      "extras": [
        2,
        7,
        7,
        12,
        4,
        9,
        2,
        11,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 48,
      "D": 2451,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 48,
      "D": 2453,
      "a": 17,
      "extras": [
        14,
        17,
        9,
        11,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 48,
      "D": 2455,
      "a": 17,
      "extras": [
        10,
        6,
        5,
        10,
        4,
        17,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 48,
      "D": 2457,
      "a": 17,
      "extras": [
        13,
        14,
        7,
        18
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 48,
      "D": 2459,
      "a": 18,
      "extras": [
        18,
        9,
        13,
        9,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 49,
      "D": 2551,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 49,
      "D": 2553,
      "a": 17,
      "extras": [
        11,
        18,
        7,
        9,
        6,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 49,
      "D": 2555,
      "a": 18,
      "extras": [
        5,
        18,
        7,
        10,
        10,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 49,
      "D": 2557,
      "a": 16,
      "extras": [
        9,
        16,
        9,
        7,
        13
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 49,
      "D": 2559,
      "a": 17,
      "extras": [
        13,
        18,
        7,
        4,
        12
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 50,
      "D": 2653,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 50,
      "D": 2655,
      "a": 17,
      "extras": [
        18,
        7,
        6,
        18,
        5,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 50,
      "D": 2657,
      "a": 12,
      "extras": [
        6,
        4,
        12,
        3,
        8,
        6,
        5,
        11,
        2,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 50,
      "D": 2659,
      "a": 18,
      "extras": [
        18,
        18,
        2,
        8,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 50,
      "D": 2661,
      "a": 14,
      "extras": [
        10,
        6,
        15,
        4,
        2,
        10,
        6,
        2,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 51,
      "D": 2757,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 51,
      "D": 2759,
      "a": 19,
      "extras": [
        12,
        12,
        9,
        4,
        19
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 51,
      "D": 2761,
      "a": 15,
      "extras": [
        7,
        14,
        15,
        12,
        2,
        2,
        3,
        3,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 51,
      "D": 2763,
      "a": 17,
      "extras": [
        18,
        11,
        11,
        8,
        7,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 51,
      "D": 2765,
      "a": 16,
      "extras": [
        16,
        8,
        6,
        5,
        13,
        9
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 56,
      "D": 3307,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 56,
      "D": 3309,
      "a": 16,
      "extras": [
        11,
        7,
        6,
        6,
        9,
        16,
        3,
        2,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 56,
      "D": 3311,
      "a": 19,
      "extras": [
        17,
        2,
        14,
        19,
        4,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 56,
      "D": 3313,
      "a": 17,
      "extras": [
        15,
        16,
        4,
        9,
        17
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 56,
      "D": 3315,
      "a": 19,
      "extras": [
        6,
        9,
        19,
        2,
        17,
        5,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 4291,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 4293,
      "a": 20,
      "extras": [
        4,
        16,
        18,
        21,
        9,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 64,
      "D": 4295,
      "a": 14,
      "extras": [
        13,
        14,
        9,
        13,
        13,
        5,
        4
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 64,
      "D": 4297,
      "a": 22,
      "extras": [
        22,
        18,
        14,
        12,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 64,
      "D": 4299,
      "a": 20,
      "extras": [
        20,
        17,
        13,
        8,
        7,
        5
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 5403,
      "a": 2,
      "extras": [
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 5405,
      "a": 24,
      "extras": [
        11,
        24,
        9,
        4,
        22,
        3,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 72,
      "D": 5407,
      "a": 24,
      "extras": [
        17,
        13,
        5,
        24,
        12,
        5,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    },
    {
      "k": 72,
      "D": 5409,
      "a": 22,
      "extras": [
        11,
        14,
        22,
        9,
        6,
        2,
        3,
        5,
        8,
        2
      ],
      "b": 2,
      "paths": 1,
      "cycles": 1
    },
    {
      "k": 72,
      "D": 5411,
      "a": 24,
      "extras": [
        13,
        19,
        24,
        5,
        2,
        10,
        4,
        3
      ],
      "b": 2,
      "paths": 1,
      "cycles": 0
    }
  ]
}

```

## Next falsifiable question

Can the generic safe-inverse condition be removed asymptotically by an exact signed-class bound on at least one of the failing complementary roles?

Evidence required: a uniform lower product inequality for every failing inverse residue, explicit k,D cutoff and counterexamples if any; no unproved extrapolation from fixed slack. Next action: classify a failure by r=m H⁻¹ mod D<m, derive the affine marked-row lower bound from the alternate signed class and compare its numerator and slope to the generic factors.
