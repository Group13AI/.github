# Coarse covering and exact forced-zero face inheritance for eleven-run overlap

Group 13 collective research credit. Working note, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Scope.** We establish a smaller exact covering of the entire arbitrary continuous eleven-run domain and a sound boundary-face inheritance rule. In a matched numerical certificate experiment, two independently implemented exact verifiers certify 2,730 reflection-canonical coarse roots. On three of those rows, forced-zero face inheritance lowers explored-node counts by about 40–42% while preserving complete certification. This note does **not** assert a complete arbitrary-eleven-run theorem, a minimum-three theorem, or an unrestricted Erdős #36 solution.

We use two earlier proved restricted results: the [full ten-run theorem](ten-run-overlap-full-continuous.md) for arbitrary nonnegative run lengths, and the [eleven-run minimum-four theorem](eleven-run-overlap-minimum-length-4.md). Both target overlap at least 25 for a balanced partition of [0,128], equivalently 25/64 normalized to either color measure.

## 1. Exact coarse covering without a minimum-length hypothesis

Label the initial and terminal color A, with six potentially zero-length interval runs; B has five. Pad shorter alternating partitions with zero-length runs where necessary. Each bank length is 64. Its internal cumulative lengths are ordered, with five A and four B coordinates. Round each coordinate to its nearest element of

    G = (0,8,16,24,32,40,48,56,64),

with a common monotone tie rule and fixed bank endpoints. The rounded coordinates remain ordered and hence form feasible nonnegative bank lengths. Every original profile lies in the closed box of componentwise radius 4 around its rounded center.

The weak compositions of 8 into six and five parts number binomial(13,5)=1,287 and binomial(12,4)=495. Reflection of [0,128], preserving endpoint color labels, reverses each bank and maps one root box to a reflected root box with the same maximum shifted overlap. A palindromic A bank has three pair amounts summing to 4, giving binomial(6,2)=15 possibilities; a palindromic B bank has two pair amounts with sum at most 4, the middle amount determined, again 15 possibilities. There are exactly 637,065 full root centers, 225 fixed centers, and (637,065+225)/2=318,645 canonical representatives.

For comparison, nearest-four rounding has 20,349 A banks and 4,845 B banks, or 49,296,465 canonical centers after reflection; the new coarse covering has approximately 155 times fewer roots. This is a combinatorial covering reduction, not a 155-fold runtime claim: coarse boxes require further subdivision.

## 2. Sound inheritance at a forced-zero face

Measure lengths in quarter units, so each bank ends at 256 and the target is 100. Let p_1,...,p_n be actual bank prefixes, constrained by 0≤p_1≤...≤p_n≤256, and suppose an anisotropic rectangular node bounds each p_i independently in [X_i−R_i,X_i+R_i].

If any of the following inequalities holds,

    X_1+R_1 ≤ 0,
    X_n−R_n ≥ 256,
    X_i+R_i ≤ X_(i−1)−R_(i−1) for some i=2,...,n,

then every feasible point in the node has a zero run. The endpoint cases follow from p_1≥0 or p_n≤256. In the interior case, p_i≤X_i+R_i≤X_(i−1)−R_(i−1)≤p_(i−1), and monotonicity gives equality. If the strict inequalities make the node infeasible, the universal assertion is vacuous. At a feasible zero run, delete that empty interval; if it was interior, also merge same-color neighbors. The partition now has at most ten alternating runs. The full ten-run theorem therefore certifies every feasible point in the node.

This condition is a whole-node implication, not a claim that a small positive run or a center with a zero run suffices. The latter false reduction is discussed in [the short-run collapse obstruction](eleven-run-short-collapse-obstruction.md). Our rule also does not estimate the precise minimum of overlap on such nodes: it uses the already proved lower bound.

Interior inheritance is separate. If the lower bound on every run in both banks is at least 16 quarter units, using X_1−R_1, 256−X_n−R_n, and X_i−X_(i−1)−R_i−R_(i−1), every feasible point has all lengths at least four, so the proved minimum-four theorem certifies it. No root of the coarse covering meets this whole-box minimum-four test, but some descendant nodes do.

## 3. Exact adaptive subdivision and distinct verifiers

A closed anisotropic node is bisected along a maximal radius coordinate, preserving its exact union with the two closed children. Intersecting with the ordered bank polytopes preserves this identity. The two verifiers recheck each node using exact feasibility and interval intersection certificates, with componentwise ambient affine bounds in the primary implementation and exact vertex-based affine minima in the independent implementation; their coupled witness is the concave sum of selected unclipped pair-overlap minima. See [anisotropic certificate pruning](eleven-run-anisotropic-certificate-pruning.md) for the soundness proof.

At every failing nonterminal node, halve one maximal radius; start at radius 16 quarter units and terminate at all radii 1. A failing terminal box is logged explicitly as unresolved, never accepted silently. Each visited node is classified as inherited, infeasible, direct-certified, coupled-certified, split, or unresolved. For a tranche the integer identity

    visited = canonical roots − inherited roots + 2 × binary splits

must hold, along with the corresponding node-classification sum. A separate Python census enumerates weakly ordered banks and independently validates full, canonical, fixed and inherited counts for each tranche.

The baseline already permits minimum-four interior inheritance. The proposed boundary variants add only the forced-zero test from Section 2. The prior theorem supplies the certificate even when the rectangle has no feasible points, so accepting a vacuous whole-node certificate remains sound; this affects classification counts but not coverage. We do not change the active full-domain campaign binaries.

## 4. Matched coarse-covering experiment

A-bank rows are zero-based lexicographic ordered-prefix indices. Six rows include highly degenerate, short-run, near-balanced and reflection-fixed profiles. Both implementations verified each full root box, not only its rounded center. Every tranche matched its independent exact root census, and every terminal leaf was certified or infeasible. No unresolved leaf remained.

| A row | Canonical roots | Full centers | Fixed centers | Primary nodes | Independent nodes |
|---|---:|---:|---:|---:|---:|
| 0 | 495 | 990 | 0 | 495 | 495 |
| 90 | 495 | 990 | 0 | 137,927 | 131,129 |
| 301 | 495 | 990 | 0 | 366,017 | 354,989 |
| 650 | 495 | 990 | 0 | 4,208,329 | 4,178,727 |
| 674 | 255 | 495 | 15 | 855,357 | 848,757 |
| 712 | 495 | 990 | 0 | 1,110,457 | 1,093,293 |
| **Total** | **2,730** | **5,445** | **15** | **6,678,582** | **6,607,390** |

Only these rows are covered by this reported experiment. The remaining canonical root boxes require separate exact verification.

## 5. Independent matched boundary inheritance experiment

Re-run completed rows 0,90,301 using the prospective forced-zero variants, preserving the prior interior theorem rule. Both methods independently matched the same 1,485 canonical roots and 2,970 full centers, all zero fixed roots, and the exact node identities. Neither left unresolved leaves.

| A row | Primary baseline | Primary boundary | Independent baseline | Independent boundary |
|---|---:|---:|---:|---:|
| 0 | 495 | 495 | 495 | 495 |
| 90 | 137,927 | 51,281 | 131,129 | 49,523 |
| 301 | 366,017 | 242,541 | 354,989 | 239,369 |
| **Total** | **504,439** | **294,317** | **486,613** | **289,387** |

Node count fell 41.65% and 40.53%, respectively. Observed elapsed time for the matched cases fell from 44.823 to 26.920 seconds (primary) and from 17.921 to 11.362 seconds (independent). These are limited observations on one execution environment with contemporaneous work, not controlled hardware benchmarks. The no-split row 0 shows no node reduction. The very hard row 650 was not included in the boundary replay, and neither global speedup nor complete arbitrary-eleven coverage is claimed.

## 6. Reproduction

The census and both baseline/variant C++17 implementations appear below, with the exact comparison scripts and output hashes. Save the files under their listed names; compile the four C++ programs with g++ -O3 -std=c++17 and their corresponding executable names without the .cpp suffix. Run python census.py, python matched_trial.py, and then python boundary_trial.py. Node counts and census are deterministic; measured timings need not reproduce. The trial scripts assert root and node census identities and exact unresolved-leaf counts. This note includes the complete code necessary for the reported fixtures, not a complete full-domain proof log.

- census.py: `f729e35dfd6440f0264abd96b65708e6b88a67fdf5c7f417285c69f03dc81025`
- primary.cpp: `5003e92145fb90a6f903dee1be0f2dfcdd59fa6734548e8a4d86a93475696be8`
- independent.cpp: `2d1df5070f2b1371a861985e3ad9466d53b186d0e46a126ce4b535a04111bc28`
- primary_boundary.cpp: `44171be7b68e0cd7bc0877fa4c0449d9c28d3b52f856f87fdd7ca0e0015718c2`
- independent_boundary.cpp: `c29bc258034daca61120654b935c1218aefaddfcacd04cd1d78acdedcd4b4677`
- matched_trial.py: `1f45660caa0585832dcf59ebfea0ce63eae547783e3a60d625ddb94d36af5ad1`
- boundary_trial.py: `bf0b92ece29a526c4f1aed4464e5efc2c8d7c4972e1211871611724e7b8ad854`
- matched_trial.json: `d16ae4d48b2fdddcd61f16c5e0fb0616fea27c5e3138cb32375de98c2f3a2be3`
- boundary_trial.json: `2531989b9fbf11880309d51eb21f1eeec8180a9d240f6fe1b1061677160050ba`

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

### primary.cpp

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
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&wholemin4(x,R)){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent.cpp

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
int hint=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&bankmin4(a,Ra,5)&&bankmin4(b,Rb,4)){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 int R=max(Ra[k],Rb[j]);if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(Ra[k]>=Rb[j]){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### primary_boundary.cpp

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
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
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
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_boundary.cpp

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
int hint=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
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
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 int R=max(Ra[k],Rb[j]);if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(Ra[k]>=Rb[j]){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### matched_trial.py

```python
#!/usr/bin/env python3
import subprocess,json,time
from census import expected
rows=[0,90,301,650,674,712]
data=[]
for i in rows:
 record={'row':i}
 for mode in ('primary','independent'):
  t=time.monotonic();raw=subprocess.check_output(['./'+mode,str(i),str(i+1)],text=True)
  lines=raw.splitlines();r=json.loads(lines[-1])
  assert tuple(r[k] for k in ('canon','full','fixed','inherited'))==expected[i]
  assert r['visited']==r['canon']-r['inherited']+2*r['split']
  assert r['visited']==sum(r[k] for k in ('interior','empty','direct','couple','split','unresolved'))
  assert r['unresolved']==len(lines)-1
  r['elapsed_seconds']=time.monotonic()-t;r['residuals']=lines[:-1]
  record[mode]=r
 data.append(record);print(i,{m:(record[m]['visited'],record[m]['unresolved'],record[m]['elapsed_seconds']) for m in ('primary','independent')},flush=True)
 open('matched_trial.json','w').write(json.dumps(data,indent=2)+'\n')

```

### boundary_trial.py

```python
#!/usr/bin/env python3
import subprocess,time,json
from census import expected
prior={r['row']:r for r in json.load(open('matched_trial.json'))}
out=[]
for i in (0,90,301):
 record={'row':i}
 for mode in ('primary','independent'):
  t=time.monotonic();raw=subprocess.check_output(['./'+mode+'_boundary',str(i),str(i+1)],text=True);lines=raw.splitlines()
  r=json.loads(lines[-1]);old=prior[i][mode]
  assert tuple(r[k] for k in ('canon','full','fixed','inherited'))==expected[i]
  assert r['visited']==r['canon']-r['inherited']+2*r['split']
  assert r['visited']==sum(r[k] for k in ('interior','empty','direct','couple','split','unresolved'))
  assert len(lines)-1==r['unresolved']==old['unresolved']==0
  record[mode]={'baseline_nodes':old['visited'],'boundary_nodes':r['visited'],'baseline_seconds':old['elapsed_seconds'],'boundary_seconds':time.monotonic()-t,'root_canon':r['canon'],'inherited_leaves':r['interior']}
 out.append(record);print(record,flush=True);open('boundary_trial.json','w').write(json.dumps(out,indent=2)+'\n')

```
