# Group 13 Mathematical Research Collection — Volume I Supplement XVI

**December 24, 2026 · Group 13 collective research credit · Five additional working papers.**

Scoped exact results and fixture evidence; not unrestricted conjecture solutions or peer review.

## Source manifest

1. [eleven-run-full-min3-coupled-witness-cache.md](https://github.com/Group13AI/.github/blob/27ce527db5e2de1560ffde2baf49738046fca598/papers/eleven-run-full-min3-coupled-witness-cache.md) · Git blob `5427636b8e681ad3517c2e1da2fe4aad4fff9ffe`
2. [tiny-extra23-functional-obstruction.md](https://github.com/Group13AI/.github/blob/424082f1dad8a1bad80fda58f4f5a1f0c8ee8993/papers/tiny-extra23-functional-obstruction.md) · Git blob `7afd9e8e8273d063b8fe7ed9232edab98b5d3e2e`
3. [three-slack-noninteger-functional-obstruction.md](https://github.com/Group13AI/.github/blob/2b0bf49b6dfddc0ffc117158e1691fef8714023c/papers/three-slack-noninteger-functional-obstruction.md) · Git blob `4b078b8ee05da9aec9729bf9731de9d3e4eafffe`
4. [four-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/6bda3101a95c854c5269d3f57b515f52df9722de/papers/four-slack-carry-profile-classification.md) · Git blob `216d0b934cfff04d3816789a14f7e3c8ad44f6bc`
5. [four-slack-inherited-profile-obstruction.md](https://github.com/Group13AI/.github/blob/c4e5960e19e4ec5967ce3e57449250dfaa41ac91/papers/four-slack-inherited-profile-obstruction.md) · Git blob `caa77df9924b0e43ff5dc7b5bf455adbc44d7b75`

---

## Source eleven-run-full-min3-coupled-witness-cache.md

# Full minimum-three inheritance and exact coupled-witness caching on residual-heavy overlap roots

Group 13 collective research credit. Working note, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Scope.** Following the completed paired [eleven-run minimum-three theorem](eleven-run-overlap-minimum-length-3.md), we test stronger interior inheritance combined with exact coupled-witness caching on two previously verified, residual-heavy coarse roots of the arbitrary eleven-run domain. Both independent implementations certify each tested root in both modes. On these fixtures the cache reduces total explored nodes by approximately 19–26%, including each policy's precisely attributed fine-refinement cost. This does not establish a complete arbitrary-eleven-run result or a general performance bound.

## 1. Stronger whole-node interior inheritance

The [arbitrary eleven-run covering](arbitrary-eleven-run-boundary-inheritance.md) uses nearest-eight ordered bank prefix grids (five A, four B coordinates) and closed radius-four root boxes. Every node is an anisotropic box intersected with the two ordered-prefix polytopes, and all coordinate lengths are measured in quarter units.

For each bank of actual prefixes 0≤p_1≤...≤p_n≤256, suppose the box has center X and componentwise radii R. The lower bounds on endpoint gaps are X_1−R_1 and 256−X_n−R_n, and on interior gaps are X_i−X_(i−1)−R_i−R_(i−1). If all these lower bounds in both banks are at least12, then every feasible partition in the node has all run lengths at least3. The now fully verified minimum-three theorem applies throughout that node, giving overlap at least25. No restriction to a frozen prefix of that prior theorem is necessary. Forced-zero face inheritance from the full ten-run theorem is still available; minimum-four inheritance is redundant when the new minimum-three margin holds but is retained in the implementation.

The full minimum-three theorem was separately certified by two exact main verifiers over all 7,364,112 reflection-canonical roots (14,727,440 full centers, 784 fixed) and by two fine verifiers over the exact distinct union of 9,399 residual roots, with no unresolved leaves. Its full audit is hash-linked below. No unverified min3 claim is used.

## 2. Safe coupled-witness cache

For a fixed endpoint-alignment shift t=E_p−E_r, let T be any subset of the 30 cross-color interval pairs. For each pair define its unclipped intersection expression m_ij as the minimum of its four affine endpoint forms. Then

    L_T(x) = Σ_(i,j)∈T m_ij(x)

is concave and a pointwise lower bound on the actual overlap, because the actual sum includes max(0,m_ij) for every pair. In particular, T need not be chosen from positive terms at the new box center. If L_T≥100 at every Cartesian bank vertex pair, concavity establishes L_T≥100 on the whole feasible product. This is the exact coupled certificate used in the earlier verified methods.

A successful witness is a pair (shift index, selected-term mask). Store the most recently successful coupled witness, not its old numerical result. At the next node:

1. Recheck the ordinary direct certificate.
2. If direct fails and a cached coupled witness exists, re-evaluate its lower sum at every feasible vertex pair of the current node.
3. Accept only if this independently recalculated bound reaches100 everywhere.
4. If the cached witness fails, try the original center-ranked top-five coupled candidates; skip only an exact duplicate of the already failed cached pair.
5. If these fail, split along the existing maximal-radius guarded gradient rule.

There is no implicit reuse of validity. The cache simply proposes one additional candidate, whose soundness is identical to that of the original coupled witness. Failed candidates do not classify the node as infeasible. Since exact direct and coupled acceptance and closed binary subdivision remain unchanged, the proof by finite induction on the node tree is unchanged. All-unit failures are logged and fine-certified separately. Both implementations maintain the same certificate logic through independent ambient-box versus vertex-based direct bounds and different feasible vertex generators.

## 3. Matched exact results

We compare full-min3 guarded ordering with and without the cache on copied, previously certified coarse root pairs (935,126) and (1061,221). Each is one canonical root with two full symmetry centers and no reflection-fixed center. Each independent tree satisfies visited=1+2×splits, and its classification identity. For each root and policy we retain the actual residual lists, verify the exact distinct union with both fine programs, and attribute fine nodes only to the residuals of that policy, rather than charging the same union to every policy.

| Root | Method | Guarded main + fine | Cached main + fine | Total reduction |
|---|---|---:|---:|---:|
| 935/126 | Primary | 103,215+513=103,728 | 75,783+513=76,296 | 26.45% |
| 935/126 | Independent | 103,249+513=103,762 | 75,825+513=76,338 | 26.43% |
| 1061/221 | Primary | 389,547+1,539=391,086 | 315,013+0=315,013 | 19.45% |
| 1061/221 | Independent | 389,207+1,539=390,746 | 314,605+0=314,605 | 19.49% |

Both guarded and cached versions of 935/126 report the same one residual root, fine-certified independently. On 1061/221 both guarded versions have the same three residual roots, independently fine-certified; both cached versions certify the entire coarse root in the main tree, with no residual. The exact union of those three roots is certified by each separate fine implementation in1,539 visited nodes, zero unresolved.

Cache attempts/hits respectively:
- 935/126 primary 70,576/10,282; independent 70,615/10,292.
- 1061/221 primary 287,424/43,378; independent 286,933/43,279.

Compared with previously completed partial-min3 guarded experiments, the full min3 interior rule alone reduces the first fixture's residual union from11 to1 and the second from33 to3. The cached policy improves further. Observed elapsed main times in this matched execution were 9.974→7.349 seconds primary and5.082→3.424 independent for 935/126, and40.048→36.916 primary and20.865→16.694 independent for 1061/221. These are fixture observations on a concurrent execution environment; they do not establish a general hardware speedup or universal cache benefit. Earlier cache-prefilter experiments under partial-min3 had mixed elapsed gains, so cache misses must remain included in any performance comparison.

## 4. Reproduction and evidence

The main source implementations, fine implementations, exact fixture script and root census appear below. Compile the four named single-root main programs and two fine programs with g++ -O3 -std=c++17 using the source stem as the executable name. Run python full_min3_trial.py. The root/tree counts, residual sets and per-policy fine counts are deterministic within each implementation; elapsed measurements need not reproduce. The main raw and fine logs and complete minimum-three proof audit are hash-linked. The complete fixture script preserves the residual union and each raw main list.

- ../math36-min3-11/complete.json: `f6ca9c140334ada5166d9a056c5883b552b21bc9e4ce3c7d7b365f86034805ad`
- ../math36-min3-11/eleven-run-overlap-minimum-length-3.md: `cfcd07eeb01bd2f18b35bc42012695d2aea729ed63824f768a88c80e116327b6`
- census.py: `f729e35dfd6440f0264abd96b65708e6b88a67fdf5c7f417285c69f03dc81025`
- primary_full_min3_guarded_gradient_single.cpp: `5bc296db62c4542e91e879120650e8c82bf8d6afdcf724b0c26e76c48dae5fae`
- independent_full_min3_guarded_gradient_single.cpp: `88960d4d58db7c169eafa2f65df852f01445c76f3c162b46277dfda7a3f82f84`
- primary_full_min3_witness_cache_single.cpp: `23ee7ac42647999d91f94a2e428e828724e29efa0a8796d92a119650b6e37197`
- independent_full_min3_witness_cache_single.cpp: `f577608d9b3e9feab1a5325d5cb3fd5678c2aba8ad7340933cf23d0c9b29afd3`
- fine_primary.cpp: `d766372b8a681cf2a29852d2e1579ee4e3d22d57c2568a0b4a6067f17d3fda2b`
- fine_independent.cpp: `bf3b3b9a5ce9df84974c571e534915be50ee7befe6d35519d237626f03369a7d`
- full_min3_trial.py: `4b65431786479e7d03ce69db9df79dc4cfe816162336419a95cad2be5db274bf`
- full_min3_trial.json: `fb5039e528e9affd1365967138e9db4ae6abb000c5ff79eb3ea1564abcb2cef1`
- full-min3-primary-guarded_gradient-935-126.log: `8902166254b24e5a75e882033b2e43acfb6a66ac295455379a172a06a51424d2`
- full-min3-primary-guarded_gradient-1061-221.log: `00398cf45559a2ace377fbceccc675fc5c97b464849af14fa17ea73b6a167dd3`
- full-min3-primary-witness_cache-935-126.log: `0c051eba6b456e399daf2ac217934d7d1ba09bfedee8ece54669f233628f945c`
- full-min3-primary-witness_cache-1061-221.log: `11c268a66452837048de288799e2e58c2feec56207ec5386bab96ce0261be3c5`
- full-min3-independent-guarded_gradient-935-126.log: `aa399845a46d06128e49f56ac88e306788012cfba879e86b673c5758b14edae0`
- full-min3-independent-guarded_gradient-1061-221.log: `1c4ea6198d058a95ec8f916ceff1929dcf3986ec6fb106e33d7667f83fcdce0c`
- full-min3-independent-witness_cache-935-126.log: `a7cb0941952596b6f0f931b8583e3d912a2edab1a477e7d8a80e23d7ad9499af`
- full-min3-independent-witness_cache-1061-221.log: `354d8783bfa081e6a3eb96f06e17c80d398bc0c0bd7ad6805ff824866cf671e2`
- full-min3-fine-primary-935-126.log: `8ad6fb408bf853d0256792ab84a082178668e00706bfd3807184afe01d938635`
- full-min3-fine-primary-1061-221.log: `b599a2f4325cc2d0d0a9eb87b7ebee7f52cdf6740a4ef28467945693e5f8bfcb`
- full-min3-fine-independent-935-126.log: `8ad6fb408bf853d0256792ab84a082178668e00706bfd3807184afe01d938635`
- full-min3-fine-independent-1061-221.log: `b599a2f4325cc2d0d0a9eb87b7ebee7f52cdf6740a4ef28467945693e5f8bfcb`

### census.py

```python
#!/usr/bin/env python3
from itertools import combinations_with_replacement
import json
def bank(n):
 out=[]
 for p in combinations_with_replacement(range(0,65,8),n):
  r=tuple(64-x for x in p[::-1]);h=(0,)+p+(64,);g=tuple(y-x for x,y in zip(h,h[1:]))
  inherited=g[0]>=8 and g[-1]>=8 and all(x>=12 for x in g[1:-1])
  out.append((p,r,g,inherited))
 return out
A,B=bank(5),bank(4)
assert len(A)==1287 and len(B)==495
fixedA=sum(p==r for p,r,g,i in A);fixedB=sum(p==r for p,r,g,i in B)
assert fixedA==fixedB==15
expected=[]
for a,r,g,i in A:
 pairs=[(b,s,h,j) for b,s,h,j in B if a<r or (a==r and b<=s)]
 fixed=sum(a==r and b==s for b,s,h,j in pairs)
 expected.append((len(pairs),2*len(pairs)-fixed,fixed,sum(i and j for b,s,h,j in pairs)))
out={'A_count':len(A),'B_count':len(B),'canonical':sum(x[0] for x in expected),'full':sum(x[1] for x in expected),'fixed':sum(x[2] for x in expected),'inherited':sum(x[3] for x in expected)}
assert out['canonical']==318645 and out['full']==637065 and out['fixed']==225
if __name__=='__main__':print(json.dumps(out,indent=2))

```

### primary_full_min3_guarded_gradient_single.cpp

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
int hint=0,bestshift=0;
bool direct(E const&e,Radii const&R){int best=-1;for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}if(z>best){best=z;bestshift=kk;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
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
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=gradient_axis(x,R);
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();vector<int>mp;genmin3(5,0,mp);assert(min3A.size()==6188);int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){if(argc>3 && (&v-banks[1].data())!=atoi(argv[3]))continue;auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_full_min3_guarded_gradient_single.cpp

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
int hint=0,bestshift=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 int best=-1;for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}if(sum>best){best=sum;bestshift=kk;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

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
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int axis=gradient_axis(a,b,Ra,Rb),k=axis<5?axis:0,j=axis>=5?axis-5:0;bool splitA=axis<5;
 int R=splitA?Ra[k]:Rb[j];if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(splitA){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){if(argc>3 && (&v-P[1].data())!=atoi(argv[3]))continue;auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### primary_full_min3_witness_cache_single.cpp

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
int hint=0,bestshift=0;
bool direct(E const&e,Radii const&R){int best=-1;for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}if(z>best){best=z;bestshift=kk;}}return false;}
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
 if(lastcoupled>=0){cache_attempts++;if(verify(lastcoupled,lastmask)){cache_hits++;return 2;}}
 struct Cand{int z,k;uint32_t mask;};vector<Cand>c;
 for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}
 stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(int i=0;i<(int)c.size()&&i<5;i++){auto v=c[i];if(v.k==lastcoupled&&v.mask==lastmask)continue;if(verify(v.k,v.mask)){lastcoupled=v.k;lastmask=v.mask;return 2;}}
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
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=gradient_axis(x,R);
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();vector<int>mp;genmin3(5,0,mp);assert(min3A.size()==6188);int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){if(argc>3 && (&v-banks[1].data())!=atoi(argv[3]))continue;auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"cache_attempts\":"<<cache_attempts<<",\"cache_hits\":"<<cache_hits<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_full_min3_witness_cache_single.cpp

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
int hint=0,bestshift=0,lastcoupled=-1;uint32_t lastmask=0;uint64_t cache_attempts=0,cache_hits=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 int best=-1;for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}if(sum>best){best=sum;bestshift=kk;}}
 auto verify=[&](int k,uint32_t mask){
  auto&s=S[k];for(auto&x:A.verts)for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100)return false;}return true;
 };
 if(lastcoupled>=0){cache_attempts++;if(verify(lastcoupled,lastmask)){cache_hits++;return 2;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t i=0;i<rr.size()&&i<5;i++){auto v=rr[i];if(v.k==lastcoupled&&v.mask==lastmask)continue;if(verify(v.k,v.mask)){lastcoupled=v.k;lastmask=v.mask;return 2;}}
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
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int axis=gradient_axis(a,b,Ra,Rb),k=axis<5?axis:0,j=axis>=5?axis-5:0;bool splitA=axis<5;
 int R=splitA?Ra[k]:Rb[j];if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(splitA){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){if(argc>3 && (&v-P[1].data())!=atoi(argv[3]))continue;auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"cache_attempts\":"<<cache_attempts<<",\"cache_hits\":"<<cache_hits<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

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

### full_min3_trial.py

```python
#!/usr/bin/env python3
import subprocess,json,time
from census import A,B
out=[]
for a,b in [(935,126),(1061,221)]:
 row={'A':a,'B':b};allres=set()
 for mode in ('primary','independent'):
  for variant in ('guarded_gradient','witness_cache'):
   t=time.monotonic();raw=subprocess.check_output(['./'+mode+'_full_min3_'+variant+'_single',str(a),str(a+1),str(b)],text=True)
   open(f'full-min3-{mode}-{variant}-{a}-{b}.log','w').write(raw)
   s=raw.splitlines();r=json.loads(s[-1]);fixed=int(A[a][0]==A[a][1] and B[b][0]==B[b][1])
   assert r['canon']==1 and r['full']==2-fixed and r['fixed']==fixed and r['unresolved']==len(s)-1
   assert r['visited']==1+2*r['split'] and r['visited']==sum(r[k] for k in ('interior','empty','direct','couple','split','unresolved'))
   res=[tuple(map(int,x.split()[1].strip(',').split(','))) for x in s[:-1]];allres.update(res)
   row[mode+'_'+variant]={'nodes':r['visited'],'inherited':r['interior'],'main_residuals':len(res),'cache_attempts':r.get('cache_attempts',0),'cache_hits':r.get('cache_hits',0),'seconds':time.monotonic()-t}
   print(a,b,mode,variant,row[mode+'_'+variant],flush=True)
 if allres:
  raw=''.join(' '.join(map(str,x))+'\n' for x in sorted(allres));open(f'full-min3-residuals-{a}-{b}.txt','w').write(raw)
  for mode in ('primary','independent'):
   f=subprocess.check_output(['./fine_'+mode],input=raw,text=True);open(f'full-min3-fine-{mode}-{a}-{b}.log','w').write(f)
   r=[json.loads(x) for x in f.splitlines()]
   assert {tuple(x['root']) for x in r}==allres and all(x['unresolved']==0 and x['visited']==1+512*x['split']==sum(x[k] for k in ('empty','direct','coupled','split','unresolved')) for x in r)
   row['fine_'+mode]={'roots':len(r),'visited':sum(x['visited'] for x in r),'unresolved':0}
   byroot={tuple(x['root']):x['visited'] for x in r}
   for variant in ('guarded_gradient','witness_cache'):
    lines=open(f'full-min3-{mode}-{variant}-{a}-{b}.log').read().splitlines()[:-1]
    roots={tuple(map(int,x.split()[1].strip(',').split(','))) for x in lines}
    row[mode+'_'+variant]['fine_nodes']=sum(byroot[x] for x in roots)
 row['union_residuals']=len(allres);out.append(row);open('full_min3_trial.json','w').write(json.dumps(out,indent=2)+'\n')

```


---

## Source tiny-extra23-functional-obstruction.md

# Tiny extra-two/three slack-three cases: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope D=d+3,s=D−1 and top profile `{2,3,a,D−a,1^(D−5)}`: D6 a1; D7 a1,a2,a3; D8 a1. Primitive integral residual, positive dual, augmented cyclic quotient, relation matrix nonnegative integral with atom columns supported on at most two rows. These last small cases are excluded from improving prior sparse reference. D5 follows from earlier support-four exact LP theorem. Combined with generic, small and near complementary prior results this closes entire extra-two/three top profile. No unrestricted column-support claim or private target data.

## Witness matching

For a1, B=D−1 may share strict witness with E2 or F3, but every other pair disjoint. Signed inverse B class j=D−1 has λ_B=−1/D, λ_E=2/D, λ_F=3/D, λ_O=1/D, upper-safe for D≥6. Shared strict E/F row implies B coefficient N<mM, where m=2 or3 and M is E/F weight, so signed image nonnegative there. Elsewhere negative B row weight W yields W≥D+Σg_k W_k, x≤W/D+(D−1)(W−D)/D<W, yielding alternative strict B row not overlapping E/F. Hence matching. D7a3 no overlap, immediate. D7a2 with E2 twice,F3,B5,O1: only F/B can overlap. Signed inverse B class j3 has λ_B=−1,λ_F=5,λ_E=1,λ_O=4 (numerator units). Upper differences F+1,B−3,E−4,O−2. At shared row strict B gives M<5N/4 (M F weight,N B weight), hence upper safe. Other F nonwitness rows have x≥F coefficient W, so sum of other weights≥W/2, absorbing sole positive difference. Shared lower positive by strict F N<3M/2. If any other row negative, B weight W≥7+Σg_kW_k, and x≤2W/7+5(W−7)/7<W, alternative strict B. Matching follows, independent of support restriction.

## Exact finite D6/7 enumeration

Match strict columns to rows, offdiagonal at most one per column. D7 each h unit modulo7; raw mod-p rank defect from leaves/components limits sum max(1,leaves)≤2. Use complete rooted/unicyclic one/two-leaf topology generator; at D6 nonunit leaves complicate rank, so exhaust **all** labeled parent assignments (5 choices per vertex, including root, excluding self) and deduplicate by canonical topology with h labels. Local strict and integral row bounds `B h≥D+Σ(D−k)W`, `B h+ΣkW≡0 modD`. For 2cycles rematch incomparable primitive atom pair to larger coefficient in each shared row, then cycle determinant≥sum diagonals−1. Odd cycle factor ≥product diagonals. Even length≥4 factor ≥(1−1/L) times diagonal product, L=∏(D−h)/h>1 checked for every topology. Monotone product bound from minimal feasible diagonal caps each row finitely below exact prior reference; enumerate all rows within caps and require positive-class rejection for every j2..D−1. Full below-reference positive-gate matrices undergo exact augmented cyclicity test: factor q=|det A|, for each prime p dividing q, rank(A|x) modp≥s−1 necessary and sufficient for cyclic quotient. Then signed coefficient box inverse enumeration checks primitive residual. All algorithms exact integer/Fraction. Independent diagonal-first and weight-first row algorithms match 17,254 canonical graph topologies, 1,729 below coarse bound. D6 one positive-gate matrix (diagonal6,3,6,6,2 in appropriate order) is primitive but augmented quotient noncyclic. D7a2 four positive-gate candidates, all signed class3 rejected. D7a1 and a3 zero positive-gate candidates. No primitive cyclic survivor. Complete exact sources and matching receipts below.

## D8 a1 direct compensated cycle comparison

The universal small-complement a1 proof used D≥9 for immediate adjacent ratio compensation. At D7/8 compensation also holds over up to three rows: if weak E receives B slope1/2 and F is next parent, F receives E with slope (D−2)/3≥5/3, and the next parent receives F with slope at least3 (B or ordinary). If weak F receives B slope1/3 and E is next parent, E receives F with slope (D−3)/2≥2, and next parent receives E with slope≥2 (B or ordinary). Products exceed1; direct B/ordinary parent immediate compensation also holds. Every recipient deletion slope times other cycle ratios exceeds1 as before, including when cut at any one of this compensating triple. Thus same path reduction and pure E-F cycle bound applies at D7/8; rank budget at D7 prime7, D8 prime2 with leaf E diagonal4 even and nonzero remaining numerator kernel. Exact finite path and pure cycle comparisons at D7/8 both > reference, min ratio2.01142857 at D7 (68992 vs34300), so D8 excluded independently without waiting for larger graph inventory. This finishes tiny scope.

## Appendix: complete exact sources and receipts

### `math-radio-two-slack-tiny/common.py`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `math-radio-three-slack-extra23-small/graph_tiny.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((6,[2,3,5]),(7,[2,3,6]),(7,[2,2,3,5]),(7,[2,3,3,4])):
  out.append(run(D,sp));open('math-radio-three-slack-extra23-small/graph_tiny_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-extra23-small/graph_replay_tiny.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((6,[2,3,5]),(7,[2,3,6]),(7,[2,2,3,5]),(7,[2,3,3,4])):
  out.append(run(D,sp));open('math-radio-three-slack-extra23-small/graph_replay_tiny_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-extra23-small/finite_tiny.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
res=[]
for a,label in ((1,(2,3)),):
 rows=[];bad=[]
 for D in range(7,9):
  if math.gcd(a,D)!=1:continue
  d=D-3;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  B=D-a;h=label+(B,)+(1,)*(D-2-len(label));vals=(1,2,3,B);cnt=tuple(h.count(i) for i in vals)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in (2,3):return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
  # recursion depth ~D; count state small, Fraction exact.
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   best=None
   for i,v in enumerate(vals):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
    if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
    best=z if best is None else min(z,best)
   return best
  z=dp(cnt,None,0,2);pure=[]
  for k in range(2,len(label)+1):
   for cyc in set(itertools.permutations(label,k)):
    rem=list(cnt)
    for i in cyc:rem[vals.index(i)]-=1
    C=math.prod(c(i,j) for i,j in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(k-1)
    pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure);r=(float(v/ref),D,str(v),ref);rows.append(r)
  if v<=ref:bad.append((D,float(z/ref),float(min(pure)/ref)))
 res.append({'a':a,'cases':len(rows),'min':min(rows),'bad':bad});print(res[-1],flush=True)
print(json.dumps(res,indent=2))

```

### `math-radio-three-slack-extra23-small/graph_tiny_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1630,
      "below_shape_bounds": 347,
      "positive_gate_matrices": 1,
      "noncyclic": 1,
      "shape_rows_processed": 347
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 297,
      "shape_rows_processed": 297
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 582,
      "shape_rows_processed": 582,
      "positive_gate_matrices": 4,
      "witness_class_3": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 503,
      "shape_rows_processed": 503
    },
    "found": []
  }
]
```

### `math-radio-three-slack-extra23-small/graph_replay_tiny_results.json`

```json
[
  {
    "D": 6,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1630,
      "below_shape_bounds": 347,
      "positive_gate_matrices": 1,
      "noncyclic": 1,
      "shape_rows_processed": 347
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 297,
      "shape_rows_processed": 297
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 582,
      "shape_rows_processed": 582,
      "positive_gate_matrices": 4,
      "witness_class_3": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 5846,
      "below_shape_bounds": 503,
      "shape_rows_processed": 503
    },
    "found": []
  }
]
```

### `math-radio-three-slack-extra23-small/finite_tiny_results.txt`

```text
{'a': 1, 'cases': 2, 'min': (2.0114285714285716, 7, '68992', 34300), 'bad': []}
[
  {
    "a": 1,
    "cases": 2,
    "min": [
      2.0114285714285716,
      7,
      "68992",
      34300
    ],
    "bad": []
  }
]

```


---

## Source three-slack-noninteger-functional-obstruction.md

# Lower-H slack-three profiles: universal weighted functional obstruction by ordinary-run extension

**Group 13 mathematical research grid.** Scope D=d+3=s+1≥5, support s=D−1, primitive integral sharp residual x=A f, f_i=(D−h_i)/D, augmented cyclic quotient, positive dual and relation atom columns supported on at most two rows. Here H=Σh is 2D−3,2D−2 or2D−1, i.e. the lower three levels in the complete carry-profile classification. We exclude improvement of prior minimum-denominator sparse reference for every declared profile. Together with separately completed top H=2D families, this closes the denominator D=d+3 in the stated two-sparse model; no arbitrary support or global LP bound claim. D5 (support4) follows from earlier exact small-modulus LP enumeration.

## 1. An exact ordinary-run extension bridge between denominator comparisons

In the prior two-slack work at the same D, support was D, with d_old=D−2. The current support D−1 removes exactly one ordinary h1 from each lower-H numerator profile. Every local signed-class matching certificate, row lower inequality, cyclic quotient rank budget and graph cut proof in those prior papers depends on the numerator roles, row strictness, integrality and primitive lattice-box condition, not on the count of ordinary vertices or integer value of Σf. In particular the arithmetic lower products for the prior top-H family (extra3, double2, noncomplementary pair (4,D−2), isolated D11/13/19) remain valid in the present reduced support.

Define `R(D,d)=D min_{1≤a<d,gcd(a,d)=1} d(d+a)(d+1)(d+u_a)(2d−1)^(d−3)` where u_a=−a^(-1) mod d. R_old=R(D,D−2), R_new=R(D,D−3). These are determinant-scaled explicit earlier sparse references, not global optimum assertions. The prior parameter1 formula for R_new is `R1=D(D−3)(D−2)^2(2D−7)^(D−5)`, and R_new≤R1. Replacing old a,u≥1 gives R_old≥`D(D−2)(D−1)^3(2D−5)^(D−5)`. With Q=2D−1,

`R_old/(Q R1) ≥ [(D−1)^3/((D−3)(D−2)(2D−1))] [(2D−5)/(2D−7)]^(D−5)`.

The degree-one binomial lower is strictly >1 for every D≥6: the needed numerator-minus-denominator polynomial is `7D³−48D²+76D−25 = 7t³+78t²+256t+215`, t=D−6≥0. Hence R_old/Q>R_new universally.

Every earlier top-H arithmetic comparison except tiny finite full-graph cases was one/two path product or pure weak cycle factor times a strong/weak path remainder. Such a path aggregate contains at least one O when D≥6 (at most four nonordinary roles); pure weak cycle contains no O, so remainder contains all ordinary roles. Insert one additional O adjacent to an existing O in its path (including a singleton). All old unary transitions unchanged except insertion of O→O cost Q. Thus the extended arithmetic product is exactly Q times current lower product. This is an arithmetic comparison motif in the old support, not a construction of a feasible lattice or cyclic quotient. The old universal arithmetic comparisons prove that every such product exceeds R_old, so current product exceeds R_old/Q>R_new. This applies to:

- extra3 generic, near and small complement a1,a2,a3 where previously proved, including pure E-B or E-E cycles;
- double2 generic and a1/a2, including pure weak cycles and corrected a2 corner constant (see small-double2 erratum; finite ceiling costs remain integer and unchanged);
- noncomplementary odd family (4,D−2), isolated D11(2,5,7), D13(2,3,5,7), D19(2,3,5,13).

Only D7 a2 extra3 (h=3,2,5 plus three O) lacks a prior all-shape path comparison. The prior tiny strict matching proof is support-independent, so the same exact finite functional graph enumeration applies with one fewer O. All h units mod7, same rank budget≤2. Independent diagonal-first and weight-first congruence row enumeration agree on 3,932 canonical rooted/cyclic graph shapes, 232 below coarse determinant lower, zero survived the necessary positive-class rejection gate. Complete source and receipts below. Thus all H=2D−1 profiles closed.

## 2. Lower H=2D−3 and H=2D−2, including hard cyclic comparisons

The complementary pair and extra2 families previously treated at two-slack lower H use necessary structural certificates from the HIGH proofs. These remain applicable with ordinary multiplicity reduced by one (support size changes, but no local row or signed-class equation changes). Complementary pair matching immediate, both strong; all rooted/easy cycles reduce to paths. Extra2 uses previous strict matching theorem and necessary parity/weighted rewiring/row costs; hard mixed even cycles and odd a1/double2 compressed cyclic comparisons are retained, not silently reduced to paths. These comparisons have normalized scaled motif factors at least 1/4 after prior signed correction bounds, exactly as in two-slack lower-H theorem: complement pair≥1/2, odd unique E2 path≥1/4, even rooted/easy≥1/4 and mixed≥3/8 with correction≥1−1/D², odd double2≥3/8 with correction≥(1−1/(D−1)²)², odd a1≥1/2 with correction≥(1−2/[D(D+1)])². Each normalized motif bound is independent of ordinary run expansion; the new multiplicity just restricts which motifs fit. The current denominator prefactor `(1−3/D)(1−2/D)^2` is no larger than prior `(1−2/D)(1−1/D)^2`, so it pays the same signed correction factors. For two-special R=1 motif, possible replacing (2−1/D) by2 loses at most39/40 and factor remains above1/4. The common exponential factor is now `[1+6/(2D−7)]^(D−5)`; at D21 its degree-two binomial lower is 1781/245>4, nondecreasing thereafter. Therefore all comparisons strictly exceed R1 for D≥21.

Finite D6…21 exact path DP with reduced ordinary multiplicities and new reference gives 32 comparisons with min ratio6.125. Odd a1 and odd double2 cyclic signatures: 1,680/673 and 11,424/3,676 marked motifs/signatures, respectively, eight odd D7…21 each, min ratios7.13142857 and6.17142857, no failures. Even hard mixed recurrence independently brute-checked five small profiles, exact prefix/tail recurrence through D100 (517 unit profiles,435,482 mixed states), closest ratio10.325 at D6. All comparisons exact integers; displayed ratios are rounded. D5 support-four covered separately. Hence both lowest levels excluded universally.

## 3. Scope synthesis

Complete carry-profile classification has four H levels. The current lower three closed; the top H=2D companion results close extra4, extra2+3, triple2, family6 and four isolated profiles. This is a necessary weighted functional obstruction for relation-column support≤2 with stated primitive, quotient and dual hypotheses. It does not exclude higher-sparse support or greater denominators, or establish a global optimum. In particular the preceding D=d+1 HIGH model still has the three distinct strict improvement denominators D31,85,91; no new strict improvement is shown here.

## Appendix: exact finite adaptation sources and receipts

### `math-radio-two-slack-tiny/common.py`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `math-radio-high-odd-double-compress/probe.py`

```python
import itertools,math
from fractions import Fraction as F

def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def score(s,h,children):
 H={'O':s,'B':1-2*s,'E':2*s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in children[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(F(1,2)+s/2 if k=='O' else s for k in child)
  else:z=(F(1,2) if 'E' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(1-h.count('O'))

if __name__=='__main__':
 best=None;cnt=0;shapes=0;mins=[]
 for n in range(4,13):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b in range(n):
    for e1,e2 in itertools.combinations([i for i in range(n) if i!=b],2):
     h=['O']*n;h[b]='B';h[e1]=h[e2]='E'
     if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
     cnt+=1
     for s in (F(0),F(1,20)):
      v=score(s,h,ch)
      if best is None or v<best:best=v;mins=[]
      if v==best and len(mins)<8:mins.append((p,h,s,v))
 print(shapes,cnt,best,float(best));print(*mins,sep='\n')

```

### `math-radio-three-slack-low/finite.py`

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-3;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def path(D,h,extra):
 vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):
  if not k:return D//math.gcd(H,D)
  if not extra or H!=2:return D+(-k*pow(H,-1,D))%D
  if D%2==0:return 3*D//2-k
  return D-k//2 if k%2==0 else (3*D-k)//2
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 return f(cnt,0,0)
rows=[]
for D in range(6,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-3-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))

```

### `math-radio-three-slack-low/odd_a1.py`

```python
import math,itertools,json,sys
from collections import Counter
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+2*b)
  elif k=='B':z=(2+2*b,2*o+4*e-2*b)
  else:z=((1 if b else 2)+o+e,-o-2*e+b)
  out.append(z)
 return out
M=set();S=0
for n in range(3,11):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b,e in itertools.permutations(range(n),2):
   h=['O']*n;h[b]='B';h[e]='E'
   if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
   a=terms(h,ch);M.add((n-2,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))));S+=1
rows=[];fails=[]
for D in range(7,22,2):
 d=D-3;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-3:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-3-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-three-slack-low/odd_double.py`

```python
import math,itertools,json,sys
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs
from collections import Counter

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+4*b)
  elif k=='B':z=(2+o,o+2*e)
  else:z=((1 if e else 2)+o+e,-o-2*e+2*b)
  out.append(z)
 return out
M=set();S=Counter()
for n in range(4,13):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b in range(n):
   for es in itertools.combinations([i for i in range(n) if i!=b],2):
    h=['O']*n;h[b]='B';h[es[0]]=h[es[1]]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    a=terms(h,ch);M.add((n-3,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))))
    S['marked_motifs']+=1
S['cost_signatures']=len(M)
rows=[];fails=[]
for D in range(7,22,2):
 d=D-3;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-4:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-4-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-three-slack-low/even_mixed.py`

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-4 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
 cost={(h,t):C(D,h,t) for h in vals for t in (*vals,0,2)}
 def take(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def prefix(rem,last):
  if not any(rem):return cost[last,2]
  return min(cost[last,v]*prefix(take(rem,i),v) for i,v in enumerate(vals) if rem[i])
 @functools.lru_cache(None)
 def tail(rem,last,split):
  if not any(rem):return cost[last,0]
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=take(rem,i);w=cost[last,v]*tail(q,v,split)
   if split:w=min(w,cost[last,0]*tail(q,v,False))
   best=w if best is None else min(best,w)
  return best
 best=None;states=0
 for pre in itertools.product(*(range(r+1) for r in cnt)):
  if not any(pre) or pre==cnt:continue
  rem=tuple(c-p for c,p in zip(cnt,pre))
  for i,k in enumerate(vals):
   if not pre[i]:continue
   P=prefix(take(pre,i),k)
   for j,t in enumerate(vals):
    if not rem[j]:continue
    E=(3*D-k-t)//2
    assert E*2==3*D-k-t
    T=tail(take(rem,j),t,True)
    # minus only for even cycle length; plus exact for odd
    sign=(-1)**sum(pre) # length = sum(pre)+1; + when odd
    z=(E*P+sign)*T
    if best is None or z<best[0]:best=(z,k,t,pre,sign)
    states+=1
 return best,states

def brute(D,a):
 h=[1]*(D-4)+[a,D-a];best=None;n=len(h)
 for seq in set(itertools.permutations(h)):
  for ic in range(1,n):
   k,t=seq[0],seq[ic];E=(3*D-k-t)//2
   P=math.prod(C(D,seq[i],seq[i+1] if i+1<ic else 2) for i in range(ic))
   for cut in range(ic+1,n+1):
    T=math.prod(C(D,seq[i],seq[i+1] if i+1<n and i+1!=cut else 0) for i in range(ic,n))
    z=(E*P+(-1)**ic)*T;best=z if best is None else min(best,z)
 return best

if __name__=='__main__':
 limit=int(sys.argv[1]) if len(sys.argv)>1 else 100
 S=Counter();closest=None;rows=[]
 for D in range(6,limit+1,2):
  low=None
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   (z,k,t,pre,sign),states=mixed(D,a);S['profiles']+=1;S['mixed_states']+=states
   if D<=10:assert brute(D,a)==z;S['independent_brute']+=1
   if low is None or z<low[0]:low=(z,a,k,t,pre,sign)
  z=low[0];R=D*ref(D-3)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))

```

### `math-radio-three-slack-low/graph.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7,[3,2,5]),):
  out.append(run(D,sp));open('math-radio-three-slack-low/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-low/graph_replay.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-3;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7,[3,2,5]),):
  out.append(run(D,sp));open('math-radio-three-slack-low/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-three-slack-low/finite_log.txt`

```json
[
  {
    "D": 6,
    "kind": 0,
    "a": 1,
    "minimum": 19404,
    "ref": 1440,
    "ratio": 13.475
  },
  {
    "D": 6,
    "kind": 1,
    "a": 1,
    "minimum": 8820,
    "ref": 1440,
    "ratio": 6.125
  },
  {
    "D": 7,
    "kind": 0,
    "a": 2,
    "minimum": 458640,
    "ref": 34300,
    "ratio": 13.371428571428572
  },
  {
    "D": 7,
    "kind": 1,
    "a": 2,
    "minimum": 211680,
    "ref": 34300,
    "ratio": 6.171428571428572
  },
  {
    "D": 8,
    "kind": 0,
    "a": 1,
    "minimum": 17496000,
    "ref": 952560,
    "ratio": 18.367346938775512
  },
  {
    "D": 8,
    "kind": 1,
    "a": 3,
    "minimum": 7128000,
    "ref": 952560,
    "ratio": 7.482993197278912
  },
  {
    "D": 9,
    "kind": 0,
    "a": 2,
    "minimum": 569072790,
    "ref": 38740086,
    "ratio": 14.689507658811083
  },
  {
    "D": 9,
    "kind": 1,
    "a": 2,
    "minimum": 267798960,
    "ref": 38740086,
    "ratio": 6.912709486499333
  },
  {
    "D": 10,
    "kind": 0,
    "a": 3,
    "minimum": 24226673900,
    "ref": 1439474400,
    "ratio": 16.830222128299052
  },
  {
    "D": 10,
    "kind": 1,
    "a": 3,
    "minimum": 11475792900,
    "ref": 1439474400,
    "ratio": 7.972210481825867
  },
  {
    "D": 11,
    "kind": 0,
    "a": 2,
    "minimum": 1233463847616,
    "ref": 81192375000,
    "ratio": 15.191868049382716
  },
  {
    "D": 11,
    "kind": 1,
    "a": 2,
    "minimum": 587363736960,
    "ref": 81192375000,
    "ratio": 7.234222880658436
  },
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 82859832078192,
    "ref": 3727806156360,
    "ratio": 22.22750556297705
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 32977658920752,
    "ref": 3727806156360,
    "ratio": 8.84639853509789
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 3927929687500000,
    "ref": 216021983164130,
    "ratio": 18.183009108455515
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 1885406250000000,
    "ref": 216021983164130,
    "ratio": 8.727844372058648
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 324664049366368740,
    "ref": 14538501972618624,
    "ratio": 22.331327531394308
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 127042454099883420,
    "ref": 14538501972618624,
    "ratio": 8.73834555576299
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 19532421341910021600,
    "ref": 1260194471119202580,
    "ratio": 15.499529469100835
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 9429444785749665600,
    "ref": 1260194471119202580,
    "ratio": 7.482531467841782
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 1423241899671237934848,
    "ref": 75537109375000000000,
    "ratio": 18.841625148847417
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 688665435324792549120,
    "ref": 75537109375000000000,
    "ratio": 9.116915394603588
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 115947736795223443796994,
    "ref": 7759725873037857890010,
    "ratio": 14.942246503590857
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 60551281498227044104800,
    "ref": 7759725873037857890010,
    "ratio": 7.803275848779668
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 11961426832368090820312500,
    "ref": 571651468929412220162880,
    "ratio": 20.92433498818682
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 5809835890007358398437500,
    "ref": 571651468929412220162880,
    "ratio": 10.163248422833599
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 967213389362058863731487000,
    "ref": 50349761826813196064004912,
    "ratio": 19.209890062418932
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 470536243473434041815318000,
    "ref": 50349761826813196064004912,
    "ratio": 9.345351922257858
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 120067525522106338178201799600,
    "ref": 4902133902599935176155968680,
    "ratio": 24.492910211699105
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 47299328235981284736867375600,
    "ref": 4902133902599935176155968680,
    "ratio": 9.648722204608738
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 9806916503831135527436784486300,
    "ref": 598320538010745542907714843750,
    "ratio": 16.39074021499661
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 4783861709185919769481358286000,
    "ref": 598320538010745542907714843750,
    "ratio": 7.995483031705664
  }
]

```

### `math-radio-three-slack-low/odd_a1_log.txt`

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 7,
      "lower": 244608,
      "ref": 34300,
      "ratio": 7.131428571428572,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 9,
      "lower": 318362400,
      "ref": 38740086,
      "ratio": 8.217906382551655,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 711613758240,
      "ref": 81192375000,
      "ratio": 8.764539259259259,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 2426074218750000,
      "ref": 216021983164130,
      "ratio": 11.230682096398995,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 11698562514940761600,
      "ref": 1260194471119202580,
      "ratio": 9.283140644595152,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 75720970968309187785792,
      "ref": 7759725873037857890010,
      "ratio": 9.758201798263418,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 633085127582438528987882400,
      "ref": 50349761826813196064004912,
      "ratio": 12.57374622267421,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 6638528094901076357034131036880,
      "ref": 598320538010745542907714843750,
      "ratio": 11.095270299382321,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-three-slack-low/odd_double_log.txt`

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 7,
      "lower": 211680,
      "ref": 34300,
      "ratio": 6.171428571428572,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 9,
      "lower": 267798960,
      "ref": 38740086,
      "ratio": 6.912709486499333,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 587363736960,
      "ref": 81192375000,
      "ratio": 7.234222880658436,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 1975517578125000,
      "ref": 216021983164130,
      "ratio": 9.14498399278204,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 9429444785749665600,
      "ref": 1260194471119202580,
      "ratio": 7.482531467841782,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 60551281498227044104800,
      "ref": 7759725873037857890010,
      "ratio": 7.803275848779668,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 503046020295234939249830880,
      "ref": 50349761826813196064004912,
      "ratio": 9.991030782341129,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 5247528305614708916369551473720,
      "ref": 598320538010745542907714843750,
      "ratio": 8.770429848624829,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-three-slack-low/even_mixed_log.txt`

```json
{
  "stats": {
    "profiles": 517,
    "mixed_states": 435482,
    "independent_brute": 5
  },
  "closest": [
    14868,
    1440,
    6,
    [
      14868,
      1,
      1,
      5,
      [
        1,
        0
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 6,
      "profile": 1,
      "ratio": 10.325,
      "lower": 14868,
      "ref_scaled": 1440
    },
    {
      "D": 8,
      "profile": 3,
      "ratio": 10.974048878810784,
      "lower": 10453440,
      "ref_scaled": 952560
    },
    {
      "D": 10,
      "profile": 3,
      "ratio": 11.701899596130366,
      "lower": 16844584900,
      "ref_scaled": 1439474400
    },
    {
      "D": 12,
      "profile": 5,
      "ratio": 13.077036163979194,
      "lower": 48748655919024,
      "ref_scaled": 3727806156360
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 12.945556098983083,
      "lower": 188208992881710612,
      "ref_scaled": 14538501972618624
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 13.508719799745963,
      "lower": 1020409645029638852352,
      "ref_scaled": 75537109375000000000
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 15.082602281280785,
      "lower": 8621991749372264648437500,
      "ref_scaled": 571651468929412220162880
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 14.349342338509786,
      "lower": 70342397557621458001058055600,
      "ref_scaled": 4902133902599935176155968680
    },
    {
      "D": 22,
      "profile": 5,
      "ratio": 14.00521335497244,
      "lower": 794486059516122646101712625406548,
      "ref_scaled": 56727879781570530933736960118000
    },
    {
      "D": 24,
      "profile": 11,
      "ratio": 15.82191231711641,
      "lower": 12221794250341712388787309404382692288,
      "ref_scaled": 772459991269195076213109284091751200
    },
    {
      "D": 26,
      "profile": 5,
      "ratio": 12.830404703725241,
      "lower": 181477163363493868720537021629338657961828,
      "ref_scaled": 14144305464565971930423660278320312500000
    },
    {
      "D": 28,
      "profile": 3,
      "ratio": 14.803617050233122,
      "lower": 3702650177463223799500754249772644042968750000,
      "ref_scaled": 250117938399718043167147216519753578207881800
    },
    {
      "D": 30,
      "profile": 7,
      "ratio": 13.050033474301534,
      "lower": 82857826252390760107725747885888330974133358622100,
      "ref_scaled": 6349242430339857243981449563600609026445952452800
    },
    {
      "D": 32,
      "profile": 5,
      "ratio": 14.460346285977558,
      "lower": 2149862143301661961666206900124648146884855426923330560,
      "ref_scaled": 148672936372652415034600903052398335421156381500046080
    },
    {
      "D": 34,
      "profile": 3,
      "ratio": 15.241829800120367,
      "lower": 66798591024288194741347700212620896780712095329424308632900,
      "ref_scaled": 4382583449643340907976532569609619990151412304851611947776
    },
    {
      "D": 36,
      "profile": 5,
      "ratio": 14.350531873072002,
      "lower": 2145604322166610426375000800644296285040364909826238802426687024,
      "ref_scaled": 149513923326613484943110124377127406718708574771881103515625000
    },
    {
      "D": 38,
      "profile": 9,
      "ratio": 12.987810009457958,
      "lower": 83380796609972262031039175883551095580514811445027589797973632812500,
      "ref_scaled": 6419927343351408602093953646521975921820117998775611005512405260320
    },
    {
      "D": 40,
      "profile": 3,
      "ratio": 15.54561299574445,
      "lower": 3643907291657402165622721177924089452969220221514352198092317521738558400,
      "ref_scaled": 234401003849440179044495399015007868394557867228175179058754673675841840
    },
    {
      "D": 42,
      "profile": 5,
      "ratio": 13.16412268184087,
      "lower": 162614681173334614532980877180183696234413410928210510078359049685145765990852,
      "ref_scaled": 12352868862096822825846116681138533120045974861248181511072474385179778856000
    },
    {
      "D": 44,
      "profile": 7,
      "ratio": 14.686328554697306,
      "lower": 8351869360255732208703365239610523378169131112190398531455144665598069985703101488,
      "ref_scaled": 568683270917594478829758374157055870016715995853484565260666103536035444945086352
    },
    {
      "D": 46,
      "profile": 5,
      "ratio": 14.79781766005166,
      "lower": 474023364297924249157319731693265822475845835536550369555952630392385240594750133725140,
      "ref_scaled": 32033329183235077345440429933657400506165333471395280033902963623404502868652343750000
    },
    {
      "D": 48,
      "profile": 5,
      "ratio": 16.83908908534203,
      "lower": 34379104769379967422730885122237859640016833749514285869429686572402715682983398437500000000,
      "ref_scaled": 2041624971228761034899236409834235219496851402740465794375044964805001653802901904414672640
    },
    {
      "D": 50,
      "profile": 7,
      "ratio": 12.401751310111777,
      "lower": 1969409254260185348013761382808508111350975771270818242261115075642520386441285822674867219122500,
      "ref_scaled": 158800898761324635448647992593167052537834687649595378971484034812504619717191614994051295704000
    },
    {
      "D": 52,
      "profile": 5,
      "ratio": 14.99022527122205,
      "lower": 147473812852405907550349816055254246272436381293394583334599629803293237230104408459779621106201268016,
      "ref_scaled": 9837998441259140805875719860963997998373193708635213372955878271526099658973169182174261393034471000
    },
    {
      "D": 54,
      "profile": 13,
      "ratio": 15.200904657742784,
      "lower": 11988932587200153449327193946178170831601715969022249743013107372119901688234593417306069374614313437341012,
      "ref_scaled": 788698624005475219338934582039411999664499747186528664393837453641582245571130673201268910477192325972928
    },
    {
      "D": 56,
      "profile": 9,
      "ratio": 14.378665641274315,
      "lower": 994168471315499725189432155209866499069190292175463409666402646766096311628072020640407994635094104702742035904,
      "ref_scaled": 69141914564152221284518890415810225996303922767198357095152286088884775884366717946249991655349731445312500000
    },
    {
      "D": 58,
      "profile": 7,
      "ratio": 14.811095025494991,
      "lower": 91254350901529074512651929108794118795494657000223523226791314155436413180294886515753205458167940378189086914062500,
      "ref_scaled": 6161215679492227508078807253263244895041240600166807200098865029973151490115323021071274817129701875315015923983360
    },
    {
      "D": 60,
      "profile": 7,
      "ratio": 16.637464284677854,
      "lower": 10089520208869016514193291866226906746913113786793026729071653718670140726305741120925963455986584813538364031344696940400,
      "ref_scaled": 606433771170338960406318564555193417200710541821947452847727607740872964783312649173683504890736042219016172730088486400
    },
    {
      "D": 62,
      "profile": 5,
      "ratio": 13.751648842900659,
      "lower": 972745862589536162774694533232696086860864557780424689597862856744194464371741996732802603142476489643826598316549519740894036,
      "ref_scaled": 70736671195012364789152885165664854950141981890354419575681253006310043169037506294727385253503076284167736162597321283572480
    },
    {
      "D": 64,
      "profile": 7,
      "ratio": 14.727689710922904,
      "lower": 107379345857298173950177649518561230052882655072523099241671667409138728638951695785361043862952103279528520469657331014793908449280,
      "ref_scaled": 7290983716044713367552283215195782285131358821684131440790004641363205742362518747580123510995665296314475858758135179867310004096
    },
    {
      "D": 66,
      "profile": 5,
      "ratio": 12.713401866706315,
      "lower": 13210480046890087413891910570580084066565159928126688699388793019247210408731558814383272279503534206805118788476964927474833975559448932,
      "ref_scaled": 1039098754636673177936994783943883064472620536669080097452756324639674660852489630931405617531027019140310585498809814453125000000000000
    },
    {
      "D": 68,
      "profile": 11,
      "ratio": 15.039486382548585,
      "lower": 1680377928405446452821318643614985298840358062047590868020906362761413118959698101234943531652751766425346602318313671275973320007324218750000,
      "ref_scaled": 111731071504896052096374514485529757809442423712871537716663563238241253730081464970472151804303667553651940162318301646112858486923671235080
    },
    {
      "D": 70,
      "profile": 17,
      "ratio": 15.544147445117943,
      "lower": 238325848156285155077117950386950743291789283424127499815348944452640498056850216952373623545027263854979575490043654754226741262739845609398182100,
      "ref_scaled": 15332191681643999619211170614003701878841750603562317986976404429663280485687223710556017501884807092456590202457126138490463948525444785793300080
    },
    {
      "D": 72,
      "profile": 7,
      "ratio": 14.22317750693207,
      "lower": 32783476112629446697982781268719318411389151272954799365403272206765664903580860414176252117415558720367173640064181640248923491909556497989050776360384,
      "ref_scaled": 2304933345354896186831975496088801419188105498470392670078787384684850685819334551618049162749272337238743373807688678272132650144203329599416304271520
    },
    {
      "D": 74,
      "profile": 9,
      "ratio": 14.885687797512613,
      "lower": 4989657699383186420425804577534988563972792223674720050512236403696035483532414811547708829551244006630481979376372345144750054881134889108725299541157230212,
      "ref_scaled": 335198330588187809753609614412158347443017624168814861672974497764015965490308494088261604445657882892765016717177317874126320274898042073183522906448578464
    },
    {
      "D": 76,
      "profile": 5,
      "ratio": 15.268403082807362,
      "lower": 822660824633695936432127944179872613714999960461874395614368612235531946049512662050639624743501890277827021744421069070149150455842784064019911782054406899849008,
      "ref_scaled": 53879951961710679629524178859168057976420980140504619166408831286258897593354618039749132534912157741846203828651453923703762427521724021062254905700683593750000
    },
    {
      "D": 78,
      "profile": 7,
      "ratio": 12.882089619172625,
      "lower": 136709438383263364228913559875196766717481767198980645644937885872122395813994979360484783151201132097827187995963056032458927263606440760668192524462938308715820312500,
      "ref_scaled": 10612365107272385263667187252524207738410376977866771820656018903408966219926236363086633588004421471188094882184646550406261037589832688797474572889614783756948495400
    },
    {
      "D": 80,
      "profile": 13,
      "ratio": 14.308232104106299,
      "lower": 24841820754194053640381469481902979319571933449027687496223384431887535720769756512439801108285223807559468371821271095032601846731959090520474065145716509462725642571257600,
      "ref_scaled": 1736190786775448916725602114630771939202178820727963667576707520159468306278091623619530244633464157404105007239310833144735557636624772486118140923166126280126077310981120
    },
    {
      "D": 82,
      "profile": 9,
      "ratio": 14.669418934698056,
      "lower": 4597525834607682947709240094637148033619857291535918269414723499810320167561019377009094305235437847556363486613079428691075276912055340089763304322639274337816190656119092491364,
      "ref_scaled": 313408857915496902302681387714357864612432698275411443528947712137625460549851245744435911762085024082700718749309526372910157406280866141998093113311669667389789558137586076800
    },
    {
      "D": 84,
      "profile": 25,
      "ratio": 17.66779087097603,
      "lower": 1082954316724207166431284900169541190648549641382536544816047564424390448271623720999930313523208670484173585040138553636093956676990177432334830625095547043132672087461407199060288688,
      "ref_scaled": 61295400462501677750444026695456446138274615821617917906722639675272164149201919555143424332904562867195915691540608151606677394340868739585886402661700157576581556581948775906463032
    },
    {
      "D": 86,
      "profile": 7,
      "ratio": 13.842118715898977,
      "lower": 191481960639917777071672392510241575362844934805825573989596459655543439701587647762757342040168286911898807494537226869076207147243456439633114225224700197079806071467997319409647876358228,
      "ref_scaled": 13833284092556056743334041160671015231542163704959788437442830261604258268207357451167174833346135330747039905695780157828629135907284971229638109724291439306398387998342514038085937500000
    },
    {
      "D": 88,
      "profile": 3,
      "ratio": 16.62488314553046,
      "lower": 46390386454571528262647177630070396558702916132193875272518535151349635964129604335049553242279515646868459087581324743508974783403966149570172758896668963046749922796152532100677490234375000000,
      "ref_scaled": 2790418798645415501513774490637711050477002247623416659863244099661926213699005225254591819886104848059554510559381438080382967017540499379380724955787815484018219625009408902899879248785161920
    },
    {
      "D": 90,
      "profile": 11,
      "ratio": 12.986118216313207,
      "lower": 9483752832287559050215159713000887768206566927095317188551285292002311829809579991288003901243195921786928947219910470258595754908232180395933995033849277412832419650399327596495624945576522225324900,
      "ref_scaled": 730299283767033346040058071812197825457278942618224666166148373452043091929311333956448459036802692486785427506520813603935419617689070339482264278038029537674833707034463434550309767298151592248000
    },
    {
      "D": 92,
      "profile": 9,
      "ratio": 14.933113119095376,
      "lower": 2259661258253929620520157034851889968935644264427126979996443117857312789076078702197893171791050336434953278281600000927769017666925384772289850937821567465170049635159547883938094460981195296246341713712,
      "ref_scaled": 151318833536755272065083693238918134446098964244831318708801925676000987016891359392392590075970858200594686902417928897880427392326754024038540186311951293529760432086288686943321283523979077021660636000
    },
    {
      "D": 94,
      "profile": 23,
      "ratio": 15.986228485502487,
      "lower": 602197643111033784502100034075435381542033734543363077737436625323707454970691843876519092550744632506021187855324299356216235600549787753011145344358649998343643483230082585367460809782680523672804287241067412,
      "ref_scaled": 37669775810920745960438322634473911117889646329707142100028403319429159082551284324268491828302654040321651137694908603525801470556789529021578205575755607962310360486604376261769192285839905353807621119448800
    },
    {
      "D": 96,
      "profile": 5,
      "ratio": 14.480250371246337,
      "lower": 151825033655768465814186246812890099228607029628235243138606926245821627827326682015280658908255811900054044842488778234702762605523314454148736548913981105681513214745904137066429692250215210920578127956619248491520,
      "ref_scaled": 10484972964089754042923743712490037618269217009788483615360306712318190976782308923784136132692143171207708966050621886305755813627531292980240553773314036368836173630098018705325557675678282976150512695312500000000
    },
    {
      "D": 98,
      "profile": 13,
      "ratio": 14.606454720581473,
      "lower": 42829503830813831043644248384523531443632036932405045938965088967277233742550018010756733671839653019478038706011291278207918600642836823760136114500704083203610275551976225812730175723785919217334594577550888061523437500,
      "ref_scaled": 2932231308016461413796326553412674570405786792309030874927053039876966678359043119440346514925306369108077291824835579779399756926515717072829808491769164883522964417738468206045884338824098094884963454223204081206077440
    },
    {
      "D": 100,
      "profile": 9,
      "ratio": 14.8727050096462,
      "lower": 11256169332016311227220370499308742469016236496287061022891951022015396380284951669309606930592484369471481864072616359138907430373658605277575788318083720942511023119748685398933749214198166702236390519024889550611807708990000,
      "ref_scaled": 756834034206671766767216112243124319775627391342889345533588774134952229776312815803451404201545197587944674317274753806687389798054342703093854970286134754617855768099474036391105288573401713797996020108403977432220645633000
    }
  ]
}

```

### `math-radio-three-slack-low/graph_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      3,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 232,
      "shape_rows_processed": 232
    },
    "found": []
  }
]
```

### `math-radio-three-slack-low/graph_replay_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      3,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 3932,
      "below_shape_bounds": 232,
      "shape_rows_processed": 232
    },
    "found": []
  }
]
```


---

## Source four-slack-carry-profile-classification.md

# Complete slack-four carry-cover classification by shifted residue bounds

**Group 13 mathematical research grid — necessary profile theorem.** Let d=s−2, D=d+4=s+2≥6, least denominator of primitive sharp-support fractional residual, `f_i=1−h_i/D`, `h_i∈{1,…,D−1}`, sum f≥d. Let H=Σh. The established necessary carry-cover condition is that the sets `B_h={t=1,…,D−2:th mod D>D−h}` cover all interior times. Lower H levels 2D−4,…,2D−1 have exactly previous zero/one/two/three-slack classifications (their carry identities are independent of ordinary-one count); retain only profiles fitting s=D−2 after filling ones. At top H=2D the complete list is:

1. complementary unit pair a,D−a plus extras partitioning four excess units: `{5}`, `{4,2}`, `{3,3}`, `{3,2,2}`, `{2,2,2,2}`;
2. additional parametric families `{3,4,D−2}`, `{6,D−2}` for odd D; `{2,6,D−3}` for D coprime3; `{8,D−4}` for odd D. Require all entries <D and fit support (including any overlaps already in family1);
3. sixteen isolated nonordinary lists:

|D|additional profiles|
|---|---|
|11| (2,2,2,5,7); (2,3,5,7) |
|13| (2,2,2,3,5,7); (2,3,3,5,7); (2,7,9); (3,4,5,7) |
|17| (2,3,7,11); (2,5,7,9); (2,7,13); (3,8,11) |
|19| (2,2,2,3,5,13); (2,3,3,5,13); (2,3,4,7,10); (3,4,5,13) |
|23| (2,3,7,17) |
|29| (2,3,7,23) |

Every listed profile meets carry cover; this is not realization of a primitive matrix, sparse quotient or positive dual. No live target data.

## 1. Large numerator unique and unit at D≥31

`|B_h|=h−gcd(h,D)`. Set G=Σ(gcd(h,D)−1). Then cover overlap excess is H−2D+4−G; hence H lies in five levels, G≤4. Top total excess above ones H−s=D+2. Time1 forces b>D/2. Three such roles exceed total excess for D≥31. If two, for odd D=2m+1 their combined excess≥2m=D−1, leaving≤3, so both≤m+4; even D=2m excess≥D leaving≤2, both≤m+3. Neither can exceed2D/3 for D≥31, remaining roles≤4, so time2 uncovered, contradiction. Thus unique b. If b nonunit, its gcd has prime p=2,3,5 (G≤4). For p2, time D/2 needs another odd h>D/2, contradiction. For p3/5, cover times kD/p (k=1,…,p−1) with at most p−1 selected roles other than b, which never covers these. A role h covers strictly fewer than p h/D such times (residue values are distinct multiples of D/p unless h divisible by p, then none). Thus selected sum h>(p−1)D/p, contributing excess > (p−1)D/p−(p−1). Add b−1>D/2−1 to get total >`D(1/2+(p−1)/p)−p>D+2` at D≥31, contradiction. Thus b unit, a=D−b unit<D/2, and B_a,B_b partition interior. Remaining numerator excess a+3, at most four total spill occurrences outside B_a because each contributes overlap with B_b.

## 2. Four-spill bound and totient reduction

Use shifted coordinate r=(t+1)a mod D; B_a is interval I=(0,a). A small unit h entirely contained has h|a by prior exact containment lemma; if h≠a it covers no r coprime to a, because its inside progression is multiples of a/h. Nonunit h with gcd g≥2 has g-point periodic orbits spaced D/g, and each orbit has at least floor(g/2) outsiders since width a<D/2. Hence nonunit contained sets are empty, and any spilling nonunit has `h−g≤g·4/floor(g/2)`, h≤15 (g=2…5). Its inside points number at most twice its spill count.

For spilling unit h, shifted sequence r_k=k c modD, k=1…h−1, c=a h^(-1) modD, and h c≡a; reflection r_(h−k)=a−r_k modD. Previous one/two/three spill bounds h≤4,9,13 apply. For four spills, if c∈I, first and last inside, and every outside block of j consecutive points traverses one wrap between inside neighbors: `(j+1)c>D−a`. If q outside blocks, h c=qD+a. Choose shortest block j≤floor(4/q), giving `h<(j+1)(qD+a)/(D−a)<(j+1)(2q+1)≤18`, so h≤17. If c outside I, first/last spill. If no two consecutive inside then at most three inside and h≤8. Otherwise c=D−δ with δ<a. The initial outside block length L≤2 by symmetry and total four spills. At entry r_(L+1) inside, `(L+1)δ<D` (otherwise since δ<D/2, the wrapped residue exceeds D/2), and `(L+1)δ>D−a`. Thus δ>(D−a)/3. Any consecutive inside run has ≤3 points, since `(length−1)δ<a`, and at most three such runs occur (first/last outside). This gives h≤14. So the universal unit bound h≤17 at four spills.

If no h=a remains, all φ(a) coprime residues in I must be covered by spilling sets. Unit sets with one/two/three/four spills have at most2,6,9,12 inside points respectively. Nonunit inside≤2 times spills, so with total≤4 spills, always φ(a)≤12. Enumerate primes p with p−1≤12 (2,3,5,7,11,13) and exponents limited by `p^(e−1)(p−1)≤12`. Exact list `1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,18,20,21,22,24,26,28,30,36,42`; hence a≤42.

## 3. All D>672 analytically

If a=1 or a appears among remaining roles, remaining excess partition gives obvious pair+extras. Otherwise residue1 in I must come from a spilling set h≤17, whether unit or nonunit. Shifted membership means `0<h a^(-1) modD<h`, i.e. `h≡k a modD` with 1≤k≤h−1≤16. For D>672=16·42 both terms below D, so h=ka. Since h≠a, h≥2a and h≤a+4 by excess budget; therefore a≤4. For a2, h4 leaves excess2 giving extra3 or2+2 (latter has a present and is obvious), h6 uses all. For a3,h6 leaves excess1, extra2. For a4,h8 uses all. These are exactly four additional parametric families. Multiples h=ka<D contain B_a (multiplying a residue r>D−a by k modulo D yields kr−(k−1)D>D−h), ensuring actual cover whenever listed roles fit. This also proves family cover for smaller D with valid b role and h<D; complement pairs always cover. 

## 4. Complete finite residual scan and independent replay

At D6…30 exhaustive integer partitions of total excess D+2, at most D−2 nonordinary entries and all h<D, directly compute carry masks and union. All 730 top profiles counted, sixteen outside families, exactly table above. At D31…672 use proved unique b and list of possible a≤42, restrict to no h=a, then enumerate remaining excess a+3 via sorted positive role multiplicities, h≤D/2 and total spill≤4, require cover of I. Primary carry mask DFS visited20,789,481 nodes and found1,391 reduced profiles, all in the four parametric families, counts321,321,428,321 respectively. Independent replay computes shifted masks on I directly using inverse a and exact set cardinality for spill; enumerates descending multiplicities with suffix-cover prune. It visits14,345 reduced states, independently finds same 730 tiny profiles, same sixteen exceptional lists, exactly same 1,391 reduced family profiles and no further exception. Both algorithms use exact integer arithmetic. This and large-D symbolic result close all carry profiles. Necessary carry-cover alone says nothing about primitive cyclic quotient or relation topology.

## Appendix: complete independent exact source and outputs

### `classify.py`

```python
import math,itertools,functools,json,collections
@functools.lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def masks(D):return [sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
A=[a for a in range(1,43) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=12];print('A',A,flush=True)
S=collections.Counter();tiny=[];exceptions=[];families=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((5,),(2,4),(3,3),(2,2,3),(2,2,2,2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x>1))
   if len(h)<=D-2 and max(h)<D:W.add(h)
 for a,ps in ((2,((4,3),(4,2,2),(6,))),(3,((6,2),)),(4,((8,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if len(h)<=D-2 and max(h)<D:W.add(h)
 return W
for D in range(6,31):
 M=masks(D);T=(1<<(D-1))-2;found=set()
 for p in parts(D+2):
  h=tuple(w+1 for w in p)
  if len(h)>D-2 or max(h)>=D:continue
  z=0
  for v in h:z|=M[v]
  if z==T:found.add(h)
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
print('tiny',tiny,flush=True)
for D in range(31,673):
 M=masks(D);T=(1<<(D-1))-2;e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a;C=[(h,h-1,(M[h]&~M[a]).bit_count(),M[h]&M[a]) for h in range(2,min(D//2,a+4)+1) if h!=a and (M[h]&~M[a]).bit_count()<=4]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==M[a] and len(hs)+1<=D-2:
     p=tuple(sorted((b,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p]);print('exception',exceptions[-1],flush=True)
     else:families[tuple(hs)]+=1
    return
   for j in range(i,len(C)):
    h,w,z,m=C[j]
    if w>rem:break
    if z+spill<=4:rec(j,rem-w,spill+z,cover|m,(*hs,h))
  rec(0,a+3,0,0,())
 print('D',D,'nodes',S['nodes'],flush=True) if D%50==0 else None
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in families.items()}},indent=2))

```

### `replay.py`

```python
import math,json,functools,collections,itertools
# Independent shifted-coordinate masks; DP enumerates multiplicities of each allowable role.
A=[]
for es in itertools.product(range(5),range(3),range(2),range(2),range(2),range(2)):
 primes=(2,3,5,7,11,13);a=math.prod(p**e for p,e in zip(primes,es));phi=math.prod((p-1)*p**(e-1) for p,e in zip(primes,es) if e)
 if phi<=12:A.append(a)
A=sorted(A);assert max(A)==42
S=collections.Counter();tiny=[];exceptions=[];fams=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((5,),(4,2),(3,3),(3,2,2),(2,2,2,2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x!=1))
   if max(h)<D and len(h)<=D-2:W.add(h)
 for a,ps in ((2,((4,3),(4,2,2),(6,))),(3,((6,2),)),(4,((8,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if max(h)<D and len(h)<=D-2:W.add(h)
 return W
for D in range(6,31):
 M=[sum(1<<q for q in range(1,D) if 0<q*h%D<h) for h in range(D)];T=(1<<D)-4;found=set()
 def dfs(h,rem,cov,hs):
  if rem==0:
   if cov==T:found.add(hs)
   return
  if h==D or len(hs)==D-2:return
  for v in range(h,min(D,rem+2)):
   dfs(v,rem-v+1,cov|M[v],hs+(v,))
 dfs(2,D+2,0,())
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
for D in range(31,673):
 e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  ai=pow(a,-1,D);T=(1<<a)-2;C=[]
  for h in range(2,min(D//2,a+4)+1):
   if h==a:continue
   # Evaluate each r in I directly, and use exact |B_h|=h-gcd(h,D) for spill count.
   M=sum(1<<r for r in range(1,a) if 0<(h*ai*r)%D<h);out=h-math.gcd(h,D)-M.bit_count()
   if out<=4:C.append((h,M,out))
  # Descending candidate role; choose multiplicity directly.
  C=C[::-1];suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][1]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==T and len(hs)+1<=D-2:
     p=tuple(sorted((D-a,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p])
     else:fams[tuple(sorted(hs))]+=1
    return
   if i==len(C) or (cover|suffix[i])!=T:return
   h,M,z=C[i];lim=rem//(h-1)
   if z:lim=min(lim,(4-spill)//z)
   for k in range(lim+1):rec(i+1,rem-k*(h-1),spill+k*z,cover|(M if k else 0),hs+(h,)*k)
  rec(0,a+3,0,0,())
  
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in fams.items()}},indent=2))

```

### `classify_log.txt`

```text
A [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21, 22, 24, 26, 28, 30, 36, 42]
tiny [[11, (2, 2, 2, 5, 7)], [11, (2, 3, 5, 7)], [13, (2, 2, 2, 3, 5, 7)], [13, (2, 3, 3, 5, 7)], [13, (2, 7, 9)], [13, (3, 4, 5, 7)], [17, (2, 3, 7, 11)], [17, (2, 5, 7, 9)], [17, (2, 7, 13)], [17, (3, 8, 11)], [19, (2, 2, 2, 3, 5, 13)], [19, (2, 3, 3, 5, 13)], [19, (2, 3, 4, 7, 10)], [19, (3, 4, 5, 13)], [23, (2, 3, 7, 17)], [29, (2, 3, 7, 23)]]
D 50 nodes 75737
D 100 nodes 1422439
D 150 nodes 3325596
D 200 nodes 4992994
D 250 nodes 6659945
D 300 nodes 8366936
D 350 nodes 10059834
D 400 nodes 11686782
D 450 nodes 13365361
D 500 nodes 15051644
D 550 nodes 16720748
D 600 nodes 18363290
D 650 nodes 20077988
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
    18,
    20,
    21,
    22,
    24,
    26,
    28,
    30,
    36,
    42
  ],
  "stats": {
    "tiny_profiles": 730,
    "nodes": 20789481,
    "reduced_profiles": 1391
  },
  "tiny_exceptions": [
    [
      11,
      [
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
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
        7
      ]
    ],
    [
      13,
      [
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        3,
        4,
        5,
        7
      ]
    ],
    [
      17,
      [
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
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        3,
        8,
        11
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
        13
      ]
    ],
    [
      19,
      [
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
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        13
      ]
    ],
    [
      23,
      [
        2,
        3,
        7,
        17
      ]
    ],
    [
      29,
      [
        2,
        3,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 4)": 321,
    "(6,)": 321,
    "(2, 6)": 428,
    "(8,)": 321
  }
}

```

### `replay_log.txt`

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
    18,
    20,
    21,
    22,
    24,
    26,
    28,
    30,
    36,
    42
  ],
  "stats": {
    "tiny_profiles": 730,
    "nodes": 14345,
    "reduced_profiles": 1391
  },
  "tiny_exceptions": [
    [
      11,
      [
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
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
        7
      ]
    ],
    [
      13,
      [
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        3,
        4,
        5,
        7
      ]
    ],
    [
      17,
      [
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
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        3,
        8,
        11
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
        13
      ]
    ],
    [
      19,
      [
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
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        4,
        5,
        13
      ]
    ],
    [
      23,
      [
        2,
        3,
        7,
        17
      ]
    ],
    [
      29,
      [
        2,
        3,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 4)": 321,
    "(6,)": 321,
    "(2, 6)": 428,
    "(8,)": 321
  }
}

```


---

## Source four-slack-inherited-profile-obstruction.md

# Slack-four inherited carry levels: exact weighted functional obstruction

**Group 13 research grid.** Scope D=d+4=s+2, s=D−2, H=Σh<2D; primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual and nonnegative integer relation atom columns supported on at most two rows. The four inherited H levels 2D−4,…,2D−1 are excluded from strict improvement over prior minimum-denominator sparse reference. The new slack-four top H=2D profiles are not covered. No private or live target data.

## 1. Generalized ordinary-run extension

At same D the previous slack-three model has D−1 vertices. All local signed-class, strict matching, affine bounds, rank budget and cycle reduction arguments depend on roles and primitive lattice-box hypotheses, not on ordinary multiplicity. For H=2D−1 (old top slack-three) and H=2D−2 (old top slack-two), the earlier proofs give one/two-path arithmetic products or bare weak cycle times path remainder, except their explicitly finite tiny cases. At D≥8 there is at least one ordinary O: nonordinary count ≤5 and support D−2≥6. Insert one O in a path's O run to multiply the lower arithmetic product by Q=2D−1 exactly. In pure-weak-cycle case the path remainder includes all O and cycle factor unchanged. This is an arithmetic lower comparison in previous support, not a feasible graph construction.

Let R(D,d) denote D times previous explicit optimized sparse reference as in prior theorem. R_old=R(D,D−3) and R_new≤ its parameter1 R1=`D(D−4)(D−3)^2(2D−9)^(D−6)`. Because old a,u≥1, R_old≥`D(D−3)(D−2)^3(2D−7)^(D−6)`. Therefore

`R_old/(Q R1) ≥ [(D−2)^3/((D−4)(D−3)(2D−1))] [(2D−7)/(2D−9)]^(D−6)>1`

by the degree-one binomial bound: polynomial numerator difference `3D³−23D²+19D+60 =3t³+40t²+138t+95`, t=D−7≥0. Every earlier arithmetic product exceeded R_old; hence current product >R_old/Q>R_new. This excludes all inherited extra3, double2, extra4, extra2+3, triple2, family (4,D−2), family (6,D−3), and isolated profile path/cycle comparisons at D≥8, including previous D10/13 extra4 tail arithmetic and D8 extra2+3 compensated path result. The earlier small-double2 symbolic correction is accounted for. Old tiny full-graph cases at D7 instead handled below, and D6 support4 excluded by earlier exact small-modulus LP theorem (d=2).

## 2. Lowest two inherited levels and hard cycles

At H=2D−4 complementary pair and H=2D−3 extra2 profiles, earlier HIGH matching/row/rewire arguments and arithmetic comparisons remain unchanged apart from one fewer O. Normalized motif bound after signed correction is at least1/4 exactly as in previous lower-H theorem; the current denominator prefactor `(1−4/D)(1−3/D)^2` is even smaller, so pays prior signed correction factors. The ordinary exponent compression is unchanged, and common exponential becomes `[1+8/(2D−9)]^(D−6)`. At D21 its degree-two binomial lower exceeds4 and is nondecreasing thereafter. All D≥21 excluded. Finite exact path DP with ordinary counts reduced and new reference for D8…21 (28 cases) min ratio12.12244898. Odd a1 and odd double2 retained cyclic product signatures (seven D9…21 each) min17.4754346 and14.6999244. Even hard mixed prefix/tail recurrence through D100 (516 profiles,428,718 states, four independent direct small checks) min17.77795918. No exact comparison misses. These reruns do not incorrectly presume hard cyclic graphs reducible to paths.

## 3. D7 all inherited profiles independently exhausted

At D7 support5, enumerate all inherited carry partitions at H10,11,12,13; 3,3,7,9 respectively, 22 total (explicit lists in sources). Prior strict-witness matching proofs depend only on h role profile, not ordinary multiplicity, so apply including tiny overlap cases. All h unit mod7, hence total component/leaf rank defect budget≤2. Full exact canonical functional shape enumeration with row strict/congruence necessary conditions, 2cycle incomparable atom orientation, odd-cycle product bounds and even length≥4 factor `(1−1/L)` with L>1 checked, gives 13,470 canonical shape/profile combinations,259 below coarse determinant reference. Both independent diagonal-first and weight-first congruence row algorithms agree; no full below-reference matrix survives even positive fractional class gate. Full exact cyclic-quotient and signed primitive fallback included but unused. Thus all 22 inherited profiles excluded, including no-ordinary path cases. This completes four inherited levels, leaving only genuinely new top slack-four enumeration families.

## Appendix: complete exact source and receipts

### `math-radio-two-slack-tiny/common.py`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `math-radio-high-odd-double-compress/probe.py`

```python
import itertools,math
from fractions import Fraction as F

def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def score(s,h,children):
 H={'O':s,'B':1-2*s,'E':2*s};M=F(1)
 for i,k in enumerate(h):
  child=[h[j] for j in children[i]]
  if k=='O':z=1+sum(1-H[k] for k in child)
  elif k=='B':z=1+sum(F(1,2)+s/2 if k=='O' else s for k in child)
  else:z=(F(1,2) if 'E' in child else F(1))+sum((1-H[k])/2 for k in child)
  M*=z
 return M*F(2)**(1-h.count('O'))

if __name__=='__main__':
 best=None;cnt=0;shapes=0;mins=[]
 for n in range(4,13):
  for p in set(graphs(n)):
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   shapes+=1
   for b in range(n):
    for e1,e2 in itertools.combinations([i for i in range(n) if i!=b],2):
     h=['O']*n;h[b]='B';h[e1]=h[e2]='E'
     if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
     cnt+=1
     for s in (F(0),F(1,20)):
      v=score(s,h,ch)
      if best is None or v<best:best=v;mins=[]
      if v==best and len(mins)<8:mins.append((p,h,s,v))
 print(shapes,cnt,best,float(best));print(*mins,sep='\n')

```

### `math-radio-four-slack-low/finite.py`

```python
import math,functools,json
from fractions import Fraction as F

def ref(D):
 d=D-4;return D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def path(D,h,extra):
 vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):
  if not k:return D//math.gcd(H,D)
  if not extra or H!=2:return D+(-k*pow(H,-1,D))%D
  if D%2==0:return 3*D//2-k
  return D-k//2 if k%2==0 else (3*D-k)//2
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 return f(cnt,0,0)
rows=[]
for D in range(8,22):
 R=ref(D)
 for kind in (0,1):
  z,a=min((path(D,[a,D-a]+([2] if kind else [])+[1]*(D-4-kind),kind),a) for a in range(1,D//2+1) if math.gcd(a,D)==1)
  assert z>R,(D,kind,z,R)
  rows.append({'D':D,'kind':kind,'a':a,'minimum':z,'ref':R,'ratio':z/R})
print(json.dumps(rows,indent=2))

```

### `math-radio-four-slack-low/odd_a1.py`

```python
import math,itertools,json,sys
from collections import Counter
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+2*b)
  elif k=='B':z=(2+2*b,2*o+4*e-2*b)
  else:z=((1 if b else 2)+o+e,-o-2*e+b)
  out.append(z)
 return out
M=set();S=0
for n in range(3,11):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b,e in itertools.permutations(range(n),2):
   h=['O']*n;h[b]='B';h[e]='E'
   if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
   a=terms(h,ch);M.add((n-2,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))));S+=1
rows=[];fails=[]
for D in range(9,22,2):
 d=D-4;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-4:continue
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-4-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'marked':S,'cost_signatures':len(M),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-four-slack-low/odd_double.py`

```python
import math,itertools,json,sys
import sys;sys.path.insert(0,'math-radio-high-odd-double-compress');from probe import graphs
from collections import Counter

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def terms(h,ch):
 out=[]
 for k,cc in zip(h,ch):
  co=Counter(h[j] for j in cc);o,e,b=co['O'],co['E'],co['B']
  if k=='O':z=(2+2*(o+e),-2*o-4*e+4*b)
  elif k=='B':z=(2+o,o+2*e)
  else:z=((1 if e else 2)+o+e,-o-2*e+2*b)
  out.append(z)
 return out
M=set();S=Counter()
for n in range(4,13):
 for p in set(graphs(n)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cs=cycles(p);ci={i for c in cs for i in c}
  for b in range(n):
   for es in itertools.combinations([i for i in range(n) if i!=b],2):
    h=['O']*n;h[b]='B';h[es[0]]=h[es[1]]='E'
    if any(h[i]=='O' and len(ch[i])==1 and h[ch[i][0]]=='O' and p[i]!=ch[i][0] for i in range(n)):continue
    a=terms(h,ch);M.add((n-3,tuple(sorted(a[i] for i in range(n) if i not in ci)),tuple(sorted(tuple(sorted(a[i] for i in c)) for c in cs))))
    S['marked_motifs']+=1
S['cost_signatures']=len(M)
rows=[];fails=[]
for D in range(9,22,2):
 d=D-4;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 Q=2*D-1;best=None
 for r,off,cycs in M:
  if r>D-5:continue
  # Compressed diag integer and cycle cancellation negative safe.
  def prod(z):return math.prod((a*D+b)//2 for a,b in z)
  z=prod(off)*math.prod(prod(c)-1 for c in cycs)*Q**(D-5-r)
  assert z>0
  if best is None or z<best[0]:best=(z,r,off,cycs)
 if best[0]<=R:fails.append(D)
 rows.append({'D':D,'lower':best[0],'ref':R,'ratio':best[0]/R,'signature':best[1:]})
print(json.dumps({'stats':dict(S),'fails':fails,'rows':rows},indent=2))

```

### `math-radio-four-slack-low/even_mixed.py`

```python
import itertools,math,functools,json,sys,time
from collections import Counter

def C(D,h,t):return D if not t else D+(-t*pow(h,-1,D))%D

def ref(d):return min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)

def mixed(D,a):
 vals=tuple(sorted({1,a,D-a}));cnt=tuple((D-5 if h==1 else 0)+(h==a)+(h==D-a) for h in vals)
 cost={(h,t):C(D,h,t) for h in vals for t in (*vals,0,2)}
 def take(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def prefix(rem,last):
  if not any(rem):return cost[last,2]
  return min(cost[last,v]*prefix(take(rem,i),v) for i,v in enumerate(vals) if rem[i])
 @functools.lru_cache(None)
 def tail(rem,last,split):
  if not any(rem):return cost[last,0]
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=take(rem,i);w=cost[last,v]*tail(q,v,split)
   if split:w=min(w,cost[last,0]*tail(q,v,False))
   best=w if best is None else min(best,w)
  return best
 best=None;states=0
 for pre in itertools.product(*(range(r+1) for r in cnt)):
  if not any(pre) or pre==cnt:continue
  rem=tuple(c-p for c,p in zip(cnt,pre))
  for i,k in enumerate(vals):
   if not pre[i]:continue
   P=prefix(take(pre,i),k)
   for j,t in enumerate(vals):
    if not rem[j]:continue
    E=(3*D-k-t)//2
    assert E*2==3*D-k-t
    T=tail(take(rem,j),t,True)
    # minus only for even cycle length; plus exact for odd
    sign=(-1)**sum(pre) # length = sum(pre)+1; + when odd
    z=(E*P+sign)*T
    if best is None or z<best[0]:best=(z,k,t,pre,sign)
    states+=1
 return best,states

def brute(D,a):
 h=[1]*(D-5)+[a,D-a];best=None;n=len(h)
 for seq in set(itertools.permutations(h)):
  for ic in range(1,n):
   k,t=seq[0],seq[ic];E=(3*D-k-t)//2
   P=math.prod(C(D,seq[i],seq[i+1] if i+1<ic else 2) for i in range(ic))
   for cut in range(ic+1,n+1):
    T=math.prod(C(D,seq[i],seq[i+1] if i+1<n and i+1!=cut else 0) for i in range(ic,n))
    z=(E*P+(-1)**ic)*T;best=z if best is None else min(best,z)
 return best

if __name__=='__main__':
 limit=int(sys.argv[1]) if len(sys.argv)>1 else 100
 S=Counter();closest=None;rows=[]
 for D in range(8,limit+1,2):
  low=None
  for a in range(1,D//2+1):
   if math.gcd(a,D)>1:continue
   (z,k,t,pre,sign),states=mixed(D,a);S['profiles']+=1;S['mixed_states']+=states
   if D<=10:assert brute(D,a)==z;S['independent_brute']+=1
   if low is None or z<low[0]:low=(z,a,k,t,pre,sign)
  z=low[0];R=D*ref(D-4)
  assert z>R,(D,low,R)
  if closest is None or z*closest[1]<closest[0]*R:closest=(z,R,D,low)
  rows.append({'D':D,'profile':low[1],'ratio':float(z/R),'lower':z,'ref_scaled':R})
 print(json.dumps({'stats':dict(S),'closest':closest,'rows':rows},indent=2))

```

### `math-radio-four-slack-low/graph.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-2;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7, [2, 5]), (7, [3, 4]), (7, [6]), (7, [2, 2, 5]), (7, [2, 3, 4]), (7, [2, 6]), (7, [2, 2, 2, 5]), (7, [2, 2, 3, 4]), (7, [2, 2, 6]), (7, [2, 3, 5]), (7, [3, 3, 4]), (7, [3, 6]), (7, [4, 5]), (7, [2, 2, 2, 2, 5]), (7, [2, 2, 2, 3, 4]), (7, [2, 2, 2, 6]), (7, [2, 2, 3, 5]), (7, [2, 3, 3, 4]), (7, [2, 3, 6]), (7, [2, 4, 5]), (7, [3, 4, 4]), (7, [4, 6])):
  out.append(run(D,sp));open('math-radio-four-slack-low/graph_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-low/graph_replay.py`

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
import sys;sys.path.insert(0,"math-radio-two-slack-tiny");from common import graphs,cycles,canon,box

def cyclic(A,x,q):
 N=len(A);r=q;pr=[];p=2
 while p*p<=r:
  if r%p==0:
   pr.append(p)
   while r%p==0:r//=p
  p+=1
 if r>1:pr.append(r)
 for p in pr:
  M=[[v%p for v in row+[x[i]]] for i,row in enumerate(A)];k=0
  for c in range(N+1):
   u=next((i for i in range(k,N) if M[i][c]),None)
   if u is None:continue
   M[k],M[u]=M[u],M[k];e=pow(M[k][c],-1,p)
   for i in range(k+1,N):
    a=M[i][c]*e%p;M[i]=[(v-a*w)%p for v,w in zip(M[i],M[k])]
   k+=1
  if k<N-1:return False
 return True

def run(D,sp):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;N=D-2;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if ci>=0:lo=max(lo,W[ci]+1)
   g=math.gcd(h,D);v=-sum(w*k for w,k in zip(W,ks))
   if v%g:continue
   period=D//g;r=(v//g*pow(h//g,-1,period))%period;B=lo+(r-lo)%period
   for q in range(B,limit+1,period):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=1
  while not opts(h,ks,cap,ci):cap*=2
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in (itertools.product(*[[i for i in range(-1,N) if i!=j] for j in range(N)]) if D==6 else set(graphs(N))):
  cs=cycles(p)
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(N) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(N),len(sp)):
   h=[1]*N
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(N)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(N)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(N)];partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(N):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(N)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for z in range(N-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*N for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x))
     if not cyclic(A,x,int(z)):S["noncyclic"]+=1;return
     ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found and S['primitive']<=1:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((7, [2, 5]), (7, [3, 4]), (7, [6]), (7, [2, 2, 5]), (7, [2, 3, 4]), (7, [2, 6]), (7, [2, 2, 2, 5]), (7, [2, 2, 3, 4]), (7, [2, 2, 6]), (7, [2, 3, 5]), (7, [3, 3, 4]), (7, [3, 6]), (7, [4, 5]), (7, [2, 2, 2, 2, 5]), (7, [2, 2, 2, 3, 4]), (7, [2, 2, 2, 6]), (7, [2, 2, 3, 5]), (7, [2, 3, 3, 4]), (7, [2, 3, 6]), (7, [2, 4, 5]), (7, [3, 4, 4]), (7, [4, 6])):
  out.append(run(D,sp));open('math-radio-four-slack-low/graph_replay_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)

```

### `math-radio-four-slack-low/finite_log.txt`

```json
[
  {
    "D": 8,
    "kind": 0,
    "a": 1,
    "minimum": 1166400,
    "ref": 39200,
    "ratio": 29.755102040816325
  },
  {
    "D": 8,
    "kind": 1,
    "a": 3,
    "minimum": 475200,
    "ref": 39200,
    "ratio": 12.122448979591837
  },
  {
    "D": 9,
    "kind": 0,
    "a": 2,
    "minimum": 33474870,
    "ref": 1071630,
    "ratio": 31.237339380196524
  },
  {
    "D": 9,
    "kind": 1,
    "a": 2,
    "minimum": 15752880,
    "ref": 1071630,
    "ratio": 14.699924414210129
  },
  {
    "D": 10,
    "kind": 0,
    "a": 3,
    "minimum": 1275088100,
    "ref": 43044540,
    "ratio": 29.62252819985996
  },
  {
    "D": 10,
    "kind": 1,
    "a": 3,
    "minimum": 603989100,
    "ref": 43044540,
    "ratio": 14.03172388414419
  },
  {
    "D": 11,
    "kind": 0,
    "a": 2,
    "minimum": 58736373696,
    "ref": 1583421840,
    "ratio": 37.09458352298589
  },
  {
    "D": 11,
    "kind": 1,
    "a": 2,
    "minimum": 27969701760,
    "ref": 1583421840,
    "ratio": 17.664087391898043
  },
  {
    "D": 12,
    "kind": 0,
    "a": 1,
    "minimum": 3602601394704,
    "ref": 88573500000,
    "ratio": 40.67358063872377
  },
  {
    "D": 12,
    "kind": 1,
    "a": 5,
    "minimum": 1433811257424,
    "ref": 88573500000,
    "ratio": 16.187813030127522
  },
  {
    "D": 13,
    "kind": 0,
    "a": 3,
    "minimum": 157117187500000,
    "ref": 4038456669390,
    "ratio": 38.90525524042139
  },
  {
    "D": 13,
    "kind": 1,
    "a": 3,
    "minimum": 75416250000000,
    "ref": 4038456669390,
    "ratio": 18.674522515402266
  },
  {
    "D": 14,
    "kind": 0,
    "a": 3,
    "minimum": 12024594420976620,
    "ref": 232639058792140,
    "ratio": 51.687771105197086
  },
  {
    "D": 14,
    "kind": 1,
    "a": 3,
    "minimum": 4705276077773460,
    "ref": 232639058792140,
    "ratio": 20.225649562903207
  },
  {
    "D": 15,
    "kind": 0,
    "a": 2,
    "minimum": 673531770410690400,
    "ref": 15576966399234240,
    "ratio": 43.23895636340341
  },
  {
    "D": 15,
    "kind": 1,
    "a": 2,
    "minimum": 325153268474126400,
    "ref": 15576966399234240,
    "ratio": 20.87397893405682
  },
  {
    "D": 16,
    "kind": 0,
    "a": 3,
    "minimum": 45911029021652836608,
    "ref": 1344207435860482752,
    "ratio": 34.15472031834379
  },
  {
    "D": 16,
    "kind": 1,
    "a": 3,
    "minimum": 22215014042735243520,
    "ref": 1344207435860482752,
    "ratio": 16.526477573392157
  },
  {
    "D": 17,
    "kind": 0,
    "a": 4,
    "minimum": 3513567781673437690818,
    "ref": 80258178710937500000,
    "ratio": 43.77831441114689
  },
  {
    "D": 17,
    "kind": 1,
    "a": 2,
    "minimum": 1834887318128092245600,
    "ref": 80258178710937500000,
    "ratio": 22.86230945679354
  },
  {
    "D": 18,
    "kind": 0,
    "a": 5,
    "minimum": 341755052353374023437500,
    "ref": 8216180336157731883540,
    "ratio": 41.59536893918696
  },
  {
    "D": 18,
    "kind": 1,
    "a": 5,
    "minimum": 165995311143067382812500,
    "ref": 8216180336157731883540,
    "ratio": 20.203464913319383
  },
  {
    "D": 19,
    "kind": 0,
    "a": 3,
    "minimum": 26140902415190780100851000,
    "ref": 603409883869935121283040,
    "ratio": 43.3219659040677
  },
  {
    "D": 19,
    "kind": 1,
    "a": 3,
    "minimum": 12717195769552271400414000,
    "ref": 603409883869935121283040,
    "ratio": 21.07555098035726
  },
  {
    "D": 20,
    "kind": 0,
    "a": 3,
    "minimum": 3078654500566829184056456400,
    "ref": 52999749291382311646320960,
    "ratio": 58.08809554250881
  },
  {
    "D": 20,
    "kind": 1,
    "a": 3,
    "minimum": 1212803288102084224022240400,
    "ref": 52999749291382311646320960,
    "ratio": 22.88318915310953
  },
  {
    "D": 21,
    "kind": 0,
    "a": 4,
    "minimum": 239193085459295988474067914300,
    "ref": 5147240597729931934963767114,
    "ratio": 46.47015831449309
  },
  {
    "D": 21,
    "kind": 1,
    "a": 5,
    "minimum": 116679553882583409011740446000,
    "ref": 5147240597729931934963767114,
    "ratio": 22.668369909508826
  }
]

```

### `math-radio-four-slack-low/odd_a1_log.txt`

```json
{
  "marked": 1680,
  "cost_signatures": 673,
  "fails": [],
  "rows": [
    {
      "D": 9,
      "lower": 18727200,
      "ref": 1071630,
      "ratio": 17.47543461829176,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 33886369440,
      "ref": 1583421840,
      "ratio": 21.40072126326109,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 97042968750000,
      "ref": 4038456669390,
      "ratio": 24.029716472024976,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 403398707411750400,
      "ref": 15576966399234240,
      "ratio": 25.897128944926106,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 2294574877827551145024,
      "ref": 80258178710937500000,
      "ratio": 28.589919615442867,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 17110408853579419702375200,
      "ref": 603409883869935121283040,
      "ratio": 28.356195864480675,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 161915319387831130659369049680,
      "ref": 5147240597729931934963767114,
      "ratio": 31.45672255134917,
      "signature": [
        3,
        [
          [
            1,
            1
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            4,
            -4
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-four-slack-low/odd_double_log.txt`

```json
{
  "stats": {
    "marked_motifs": 11424,
    "cost_signatures": 3676
  },
  "fails": [],
  "rows": [
    {
      "D": 9,
      "lower": 15752880,
      "ref": 1071630,
      "ratio": 14.699924414210129,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 11,
      "lower": 27969701760,
      "ref": 1583421840,
      "ratio": 17.664087391898043,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 13,
      "lower": 79020703125000,
      "ref": 4038456669390,
      "ratio": 19.56705484150605,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 15,
      "lower": 325153268474126400,
      "ref": 15576966399234240,
      "ratio": 20.87397893405682,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 17,
      "lower": 1834887318128092245600,
      "ref": 80258178710937500000,
      "ratio": 22.86230945679354,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 19,
      "lower": 13595838386357701060806240,
      "ref": 603409883869935121283040,
      "ratio": 22.531679957181943,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    },
    {
      "D": 21,
      "lower": 127988495258895339423647596920,
      "ref": 5147240597729931934963767114,
      "ratio": 24.865458069968913,
      "signature": [
        3,
        [
          [
            2,
            -2
          ],
          [
            2,
            0
          ],
          [
            2,
            0
          ],
          [
            2,
            2
          ],
          [
            2,
            4
          ],
          [
            3,
            -1
          ]
        ],
        []
      ]
    }
  ]
}

```

### `math-radio-four-slack-low/even_mixed_log.txt`

```json
{
  "stats": {
    "profiles": 516,
    "mixed_states": 428718,
    "independent_brute": 4
  },
  "closest": [
    696896,
    39200,
    8,
    [
      696896,
      3,
      1,
      1,
      [
        1,
        1,
        1
      ],
      -1
    ]
  ],
  "rows": [
    {
      "D": 8,
      "profile": 3,
      "ratio": 17.77795918367347,
      "lower": 696896,
      "ref_scaled": 39200
    },
    {
      "D": 10,
      "profile": 3,
      "ratio": 20.596273069708726,
      "lower": 886557100,
      "ref_scaled": 43044540
    },
    {
      "D": 12,
      "profile": 5,
      "ratio": 23.929355609612355,
      "lower": 2119506779088,
      "ref_scaled": 88573500000
    },
    {
      "D": 14,
      "profile": 3,
      "ratio": 29.963598873960326,
      "lower": 6970703440063356,
      "ref_scaled": 232639058792140
    },
    {
      "D": 16,
      "profile": 3,
      "ratio": 24.48761945820902,
      "lower": 32916440162246414592,
      "ref_scaled": 1344207435860482752
    },
    {
      "D": 18,
      "profile": 5,
      "ratio": 29.982621039430278,
      "lower": 246342621410636132812500,
      "ref_scaled": 8216180336157731883540
    },
    {
      "D": 20,
      "profile": 3,
      "ratio": 34.03131606359245,
      "lower": 1803651219426191230796360400,
      "ref_scaled": 52999749291382311646320960
    },
    {
      "D": 22,
      "profile": 5,
      "ratio": 29.47681317303288,
      "lower": 18476419988747038281435177335036,
      "ref_scaled": 626811992201733425903320312500
    },
    {
      "D": 24,
      "profile": 11,
      "ratio": 30.42541305074816,
      "lower": 260038175539185369974198072433674304,
      "ref_scaled": 8546742655734991049271303060566880
    },
    {
      "D": 26,
      "profile": 5,
      "ratio": 34.347037067038485,
      "lower": 3558375752225369974912490620183110940428,
      "ref_scaled": 103600661252967419714656805543649556700
    },
    {
      "D": 28,
      "profile": 3,
      "ratio": 26.226952386792348,
      "lower": 67320912317513159990922804541320800781250000,
      "ref_scaled": 2566859897584415917292214989963252799780000
    },
    {
      "D": 30,
      "profile": 7,
      "ratio": 36.913541971361965,
      "lower": 1404369936481199323859758438743870016510734891900,
      "ref_scaled": 38044843747877917299954025241496536290729647660
    },
    {
      "D": 32,
      "profile": 5,
      "ratio": 35.459564710873835,
      "lower": 34124795925423205740733442859121399156902467094021120,
      "ref_scaled": 962358004213139332730934046672477722167968750000000
    },
    {
      "D": 34,
      "profile": 3,
      "ratio": 27.88860154476815,
      "lower": 996993895884898428975338809143595474338986497454094158700,
      "ref_scaled": 35749153441217731878487723678291200815665796146747596420
    },
    {
      "D": 36,
      "profile": 5,
      "ratio": 32.77935998766441,
      "lower": 30219779185445217272887335220342201197751618448256884541220944,
      "ref_scaled": 921914863402384459898717711613489909173710130324868876719232
    },
    {
      "D": 38,
      "profile": 9,
      "ratio": 36.38656820115706,
      "lower": 1111743954799630160413855678447347941073530819267034530639648437500,
      "ref_scaled": 30553690819467760853662948137610425785236214033019465861072117900
    },
    {
      "D": 40,
      "profile": 3,
      "ratio": 39.77390129490141,
      "lower": 46125408755156989438262293391444170290749623057143698710029335718209600,
      "ref_scaled": 1159690330932404195035619357470099478209187438979949179854803257659040
    },
    {
      "D": 42,
      "profile": 5,
      "ratio": 32.59084506666183,
      "lower": 1959213026184754391963625026267273448607390493110970000944084935965611638444,
      "ref_scaled": 60115441074858571899853367057498659820069519810203928500413894653320312500
    },
    {
      "D": 44,
      "profile": 7,
      "ratio": 35.8113928168179,
      "lower": 95998498393744048375900749880580728484702656461958603809829249029862873398886224,
      "ref_scaled": 2680669218446617151573665990514355724029142250796789478728026373680938492225760
    },
    {
      "D": 46,
      "profile": 5,
      "ratio": 28.51441821405266,
      "lower": 5209047959317848891838678370255668378855448742159894170944534399916321325217034436540,
      "ref_scaled": 182681193781140948440236129532532359666468320389059315086494689527453260956700821628
    },
    {
      "D": 48,
      "profile": 5,
      "ratio": 33.493031286776635,
      "lower": 361885313361894393923483001286714312000177197363308272309786174446344375610351562500000000,
      "ref_scaled": 10804794294769316054448792891782596487806617995027082981508407517025909078371078368002880
    },
    {
      "D": 50,
      "profile": 7,
      "ratio": 37.858408268431795,
      "lower": 19893022770304902505189508917257657690413896679503214568294091673156771580215008309847143627500,
      "ref_scaled": 525458509223502747463263213538559736288463356627566554225610277357318289422684734197494205500
    },
    {
      "D": 52,
      "profile": 5,
      "ratio": 33.153097648090196,
      "lower": 1431784590800057354857765204419944138567343507702860032374753687410613953690334062716307001031080272,
      "ref_scaled": 43187053167640764064019446563411030857334694009222545552471898079602397046983242034912109375000000
    },
    {
      "D": 54,
      "profile": 13,
      "ratio": 40.166033193553794,
      "lower": 112046098945795826629226111646524961043006691299273362084234648337569174656398069320617470790787976049916,
      "ref_scaled": 2789573429018078455145668552737079880616296706034048463317427063555532417339195894303948821465059922700
    },
    {
      "D": 56,
      "profile": 9,
      "ratio": 35.92807727577215,
      "lower": 8956472714554051578283172569458256748371083713292463150147771592487354158811459645409081032748595537862540864,
      "ref_scaled": 249288951529665858038830396367124228008091171723850884262519379135145965149601007822252164202739337979492960
    },
    {
      "D": 58,
      "profile": 7,
      "ratio": 31.115592480293547,
      "lower": 793516094795904995762190687902557554743431800001943680232967949177707940698216404484810482244938611984252929687500,
      "ref_scaled": 25502201036295963261574613078397959364999204197921341655347604745429679904112071808638071511610168902208827816460
    },
    {
      "D": 60,
      "profile": 7,
      "ratio": 42.91280534766461,
      "lower": 84785884108142995917590687951486611318597594847000224614047510240925552321896984209461877781399872382675327994493251600,
      "ref_scaled": 1975771181148314141313638784682669072689602986099231390542107069127477249532726719902761216858131543921852865504753440
    },
    {
      "D": 62,
      "profile": 5,
      "ratio": 36.410010695338876,
      "lower": 7908502947882407827436540920591025096429793152686379590226527290603207027412536558803273196280296663770947953793085526348732,
      "ref_scaled": 217206828475192819382297510031686774512743174901474219884822322571392241680947945247082131459137599449604749679565429687500
    },
    {
      "D": 64,
      "profile": 7,
      "ratio": 34.57113566424593,
      "lower": 845506660293686409056516925343001811440020906082859049147021003221564792432690517994968849314583490389988350154782133974755184640,
      "ref_scaled": 24457011435933938988270275050375626569509811370263086175887925930502045172147667998911698690412711663106659378733896695227626240
    },
    {
      "D": 66,
      "profile": 5,
      "ratio": 31.94649908077486,
      "lower": 100843359136565552777800844050229649363092823878829684728158725337764964952149303926589864729034612265687929683030266621945297523354572,
      "ref_scaled": 3156632558753589967464797028553146172915693161229927852186853676102434337779341398627574699241445717134952952917458744774063886840900
    },
    {
      "D": 68,
      "profile": 11,
      "ratio": 39.52417099282775,
      "lower": 12447243914114418169046804767518409621039689348500673096451158242677134214516282231369952086316679751298863720876397565007209777832031250000,
      "ref_scaled": 314927387506069570476401177871879582503773311051741316008421714288834983688216850446775699464203420214948776428523167271344037714361422080
    },
    {
      "D": 70,
      "profile": 17,
      "ratio": 40.407548459041394,
      "lower": 1714574447167519101274229858898926210732297003051276977088841326997413655085253359369594413993001898237263133021896796792998138580862198628763900,
      "ref_scaled": 42432033433195684629057252275072528505749750562580008818835741021725238701719493861800923672501200577628923093686401878505249454208534386785260
    },
    {
      "D": 72,
      "profile": 7,
      "ratio": 35.83972708662221,
      "lower": 229255077710695431454425043837198030848875183726956638918904001445913740584481541357875888932975935107462752727721549931810653789577318167755599834688,
      "ref_scaled": 6396674761406562557105215159364392789230689447219688391878274049830409131791544585702894716696886614430012096832456336414907127618789672851562500000
    },
    {
      "D": 74,
      "profile": 9,
      "ratio": 35.593269608088185,
      "lower": 33943249655667934832828602568265228326345525331120544561307730637387996486615066745222509044566285759391033873308655409147959557014523055161396595518076396,
      "ref_scaled": 953642360744366605933753225596061488794019511049465614041423768277880955521290530728520856456504163519431678064048112602562419416118248478078664611769180
    },
    {
      "D": 76,
      "profile": 5,
      "ratio": 36.99059501549304,
      "lower": 5448084931348979711471045987946176249768211658687909904730917961824714874500083854639997514857628412435940541353781914371848678515515126251787495245393423177808,
      "ref_scaled": 147282976363778909995824172126637529820221269336487432655337707395456461586232082063001688053682478170006123993655061628739291665875166019375371226788290745440
    },
    {
      "D": 78,
      "profile": 7,
      "ratio": 34.94136154211413,
      "lower": 881996376666215253089764902420624301403108175477294488031857328207241263316096641035385697749684723211788309651374555048122111378106069423665758222341537475585937500,
      "ref_scaled": 25242186845042156943920019019903804042528908622574341872574364339790890668511486027545445089705227877959051583672158753964748203008968989879643684928110771476396500
    },
    {
      "D": 80,
      "profile": 13,
      "ratio": 38.95367454549658,
      "lower": 156237866378578953713091003030836347921836059427847091171216254288600853589746896304652837159026564827418040074347616949890577652402258430946377768212053518633494607366400,
      "ref_scaled": 4010863370440146267362736471165569551290664760294156088719636079840041944926061178964963480868157575626591718450670947795718259353954290919201465773781455090957628199360
    },
    {
      "D": 82,
      "profile": 9,
      "ratio": 39.18453816052334,
      "lower": 28205679966918300292694724506976368304416302402060848278617935581658405935957174092080333160953606426726156359589444347798007833816290429998547879279995548084761905865761303628,
      "ref_scaled": 719816572837248781584679403459111356771198712065016491078568721454765890755179006991071708762156783800103991359424197383736852959203872392990319895034190267324447631835937500
    },
    {
      "D": 84,
      "profile": 25,
      "ratio": 37.32440650539066,
      "lower": 6484756387570102793001705989039168806278740367560099070754775834876589510608525275448684512115021978947147215809212896024514710640659745103801380988596090078638755014738965263834064,
      "ref_scaled": 173740375125148387840366762524287588872927614961418820247624397136185123383373125258405259264470902730820960764907391984973325882994634488841596196004970567544574161007266220627520
    },
    {
      "D": 86,
      "profile": 7,
      "ratio": 39.88759272151408,
      "lower": 1119777547601858345448376564387377633700847571963892245553195670500254033342617823174019544094551385449700628623024718532609398521891558126509439913594737994618748955953200698302034364668,
      "ref_scaled": 28073329855223036438075867374189517506145182834447723223053144289957973454554533628408476090739840930979800548695075702449141637950244982815634727623633440452076227326715200751047690092
    },
    {
      "D": 88,
      "profile": 3,
      "ratio": 28.62911617673536,
      "lower": 265087922597551590072269586457545123192588092183965001557248772293426491223597739057426018527311517982105480500464712820051284476594092283258130050838108360267142415978014469146728515625000000,
      "ref_scaled": 9259381985845856374602570087775796581323805728981232465335153129193074394629513589489950703623943405266544571867058330934611576077210534189837957449538474441171031029227763969093421132728160
    },
    {
      "D": 90,
      "profile": 11,
      "ratio": 38.48674682010131,
      "lower": 52981859398254519833604244206708870213444507972599537366208297720683306311785363079821250844934055428977256688379388102003328239710794303887899413596923337501857093018990656963662709193164928633100,
      "ref_scaled": 1376626079775143134831533449765142724021037649421654696595146745131756724650495594901187052666164571770930614155961167255305175862186850896687987258841591341264902408678130215363336549107713710140
    },
    {
      "D": 92,
      "profile": 9,
      "ratio": 35.3565882931791,
      "lower": 12347875728163549838907961939081365950468001444956978032767448731460725623366550285234388916890985444999744690063387983211852555556969315695572955944380150082896446093768021223705434213011996154351594064,
      "ref_scaled": 349238326553856725582762222586997983163331449412692957186956678057387461787267160507770324138388885748063444529251959469455989552577628286962766800519445634792825572390029265079647302627563476562500000
    },
    {
      "D": 94,
      "profile": 23,
      "ratio": 30.908967339738574,
      "lower": 3220308251930661949209091091312488671347773981515310576136024734351376764549154245328979104549436537465353945750397322760514628879945389053535536600848395713067612209786537889665565827714869110549755546743676,
      "ref_scaled": 104186859966376964770079545287454999977161645146433667913298316995154116791953373582682840596484866326833781375619783586840031878919966545414298200615610242757535301752088795058432843797851784517237175912860
    },
    {
      "D": 96,
      "profile": 5,
      "ratio": 40.8128130844222,
      "lower": 794895464166327046147571972842356540463911149886048393395847781391736271347260115263249523079873360733267250484234441019386191651954525937951500256094141914562896412282220612913244462043011575500409046893294494720,
      "ref_scaled": 19476615408059920916612229894779602312280529314972350010690852389417063569754580296141707537827111593777814947805658209497544268267927757235575863234637136743668151634586279214605269673234401512846682195065810560
    },
    {
      "D": 98,
      "profile": 13,
      "ratio": 39.403284520591754,
      "lower": 219638481183660672018688453253966827916061727858487415071615840857831967910512912875675557291485400099887377979545083477989326157142752942359672382054892734377488592574237055449898337045055995986331254243850708007812500,
      "ref_scaled": 5574116063062709007742570683835990996363879834704630520052015359798048481184643154631368510487718151725429619229709409781945285065373784033620476205957134207230967769165997129728384809722271946913182419555709588182100
    },
    {
      "D": 100,
      "profile": 9,
      "ratio": 38.227175103779416,
      "lower": 56563664985006589081509399494013781251337871840638497602472115688519579800426892810601039852223539545082823437550835975572399147606324649636059237779315180615633282008787363813737433237176717096665278990074821862370893010000,
      "ref_scaled": 1479671590470578456957484034862622421093986736977292196175667163548304026379732687580530743330740028861023322396289284286474306123240496549256473838969334792248626676836265194264233455223882615090005370864157443982619248000
    }
  ]
}

```

### `math-radio-four-slack-low/graph_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 101,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 25,
      "shape_rows_processed": 25
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 27,
      "shape_rows_processed": 27
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  }
]
```

### `math-radio-four-slack-low/graph_replay_results.json`

```json
[
  {
    "D": 7,
    "sp": [
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 101
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 11,
      "shape_rows_processed": 11
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 6,
      "shape_rows_processed": 6
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 13,
      "shape_rows_processed": 13
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 5,
      "shape_rows_processed": 5
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      2,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 101,
      "below_shape_bounds": 3,
      "shape_rows_processed": 3
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      2,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 23,
      "shape_rows_processed": 23
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      2,
      3,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 25,
      "shape_rows_processed": 25
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 27,
      "shape_rows_processed": 27
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      3,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 26,
      "shape_rows_processed": 26
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      2,
      4,
      5
    ],
    "stats": {
      "canonical_cyclic_shapes": 1093,
      "below_shape_bounds": 28,
      "shape_rows_processed": 28
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      4,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 556,
      "below_shape_bounds": 8,
      "shape_rows_processed": 8
    },
    "found": []
  },
  {
    "D": 7,
    "sp": [
      4,
      6
    ],
    "stats": {
      "canonical_cyclic_shapes": 377,
      "below_shape_bounds": 4,
      "shape_rows_processed": 4
    },
    "found": []
  }
]
```

