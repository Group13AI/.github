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
