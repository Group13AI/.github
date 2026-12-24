# Exact continuous overlap bound for balanced eleven-run partitions with minimum run length three

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into eleven alternating interval runs, all of length at least three, with both colors of measure 64. Then max over real t of |A∩(B+t)| ≥25, or 25/64 relative to either color measure. This extends the previous [minimum-four theorem](eleven-run-overlap-minimum-length-4.md); the [full ten-run theorem](ten-run-overlap-full-continuous.md) allows arbitrary nonnegative lengths for up to ten runs. The present theorem does not cover eleven positive runs containing a run shorter than three, and does not solve unrestricted Erdős #36.

## Domain, covering and reflection

Label the endpoint color A (six runs), the other B (five runs). Subtract three from every length. The remaining bank sums are 46 and 49. Use ordered internal cumulative prefixes, with five A and four B coordinates, and the respective grids

```
A: 0,3,7,11,15,19,23,27,31,35,39,43,46
B: 0,4,8,12,16,20,24,25,29,33,37,41,45,49
```

Both grids have maximum spacing four and are invariant under reflection x→46−x or x→49−x. Nearest-grid rounding with a common monotone tie rule preserves ordered prefixes and moves every coordinate by at most two. Restoring the subtracted lengths yields a covering by closed radius-two boxes. The numbers of weakly ordered prefix tuples are binomial(17,5)=6,188 and binomial(17,4)=2,380. Each bank has 28 reflection-fixed tuples: A fixes its central prefix at 23 and chooses two weakly ordered left-half values among seven options; B chooses two left-half values among seven and mirrors them. Hence 784 fixed of 14,727,440 full root centers, giving 7,364,112 canonical representatives. Reflection preserves the optimum shift overlap and reverses both banks; A prefix comparison breaks reflection ties first, then B.

## Exact finite certificates

In quarter-length units, bank endpoint is 256, minimum gap 12, target overlap100; subtract 12(i+1) from internal prefix i. The two feasible banks are clipped interval polytopes with monotone coordinates and upper endpoints184 and196. Feasibility is determined exactly by greedy earliest-coordinate propagation. Every vertex has each maximal constant block anchored to one clipped bound, since otherwise perturbing that block positively and negatively contradicts extremality. Primary enumerates feasible assignments from all clipped bounds; independent explicitly enumerates anchored equal-coordinate blocks and exact per-bank affine minima over those vertices.

Write E_i for physical run endpoints. For even i, odd j and t=E_p−E_r, the overlap term is max(0,min(E_(i+1)−E_i,E_(j+1)−E_j,E_(i+1)−E_j−t,E_(j+1)−E_i+t)). Sum the 30 disjoint cross-color pair terms. Both verifiers try the 72 opposite-parity endpoint shifts; sufficient witness search alone establishes correctness. Primary uses f(X)−R||grad f||_1 and the known min length12; independent uses c+min f_A+min f_B for exact affine minima. The coupled test selects positive center overlap terms, sums their unclipped minima of affine forms (a concave pointwise lower bound), and verifies at every Cartesian bank vertex pair. Any acceptance is exact over the corresponding feasible box.

For root centers with endpoint gaps at least6 and interior gaps at least8 in both banks, every actual gap is at least4, since the radius-two perturbation loses at most2 on endpoint gaps and4 on interior gaps. The prior paired minimum-four theorem certifies these entire root boxes. Independent census finds 1,332 such reflection-canonical roots. No other root inherits simply because its center has larger gaps. Failed boxes subdivide each of the nine coordinate axes into halves, making exactly512 closed children, and recheck exact feasibility and witnesses at each depth. Any unresolved quarter-radius box is logged. Both finer verifiers use 1/64-length units, endpoint4096, min gap192, target1600, root radius16 and exact dyadic subdivision to fine radius1; the exact union of both main residual lists is separately certified in both fine implementations. Shift hints change only trial order, never acceptance.

## Exact verification census

Both main verifiers exhausted all 7,364,112 canonical roots covering 14,727,440 centers, with matching independent Python root/tranche census. Every main root is inherited, infeasible, directly certified, coupled certified or split. Every terminal feasible main box is certified or logged for finer verification. Exhaustive paired fine verification of the exact residual union left no unresolved leaves and no primary root below target.

| Count | Primary | Independent |
|---|---:|---:|
| Canonical roots | 7,364,112 | 7,364,112 |
| Full centers | 14,727,440 | 14,727,440 |
| Reflection-fixed | 784 | 784 |
| Inherited minimum-four | 1,332 | 1,332 |
| Infeasible roots | 0 | 0 |
| Direct roots | 2,512,328 | 3,116,852 |
| Coupled roots | 3,453,491 | 2,903,274 |
| Split roots | 1,396,961 | 1,342,654 |
| Below-target roots | 0 | 0 |
| Child boxes, depth 1 | 715,244,032 | 687,438,848 |
| Child boxes, depth 2 | 1,056,449,024 | 946,657,280 |
| Child boxes, depth 3 | 98,437,632 | 89,788,416 |
| Infeasible children, depth 1 | 0 | 0 |
| Infeasible children, depth 2 | 183,252,106 | 134,570,288 |
| Infeasible children, depth 3 | 9,982,720 | 5,878,880 |
| Residual children, depth 1 | 2,063,377 | 1,848,940 |
| Residual children, depth 2 | 192,261 | 175,368 |
| Residual children, depth 3 | 9,640 | 9,501 |

The nearest-grid covering, reflection symmetry and exact subdivision identities cover every feasible point by one of the accepted main or fine certificates, or by the prior minimum-four theorem on inherited roots. Thus every partition in the theorem domain has overlap at least25. □

## Reproduction

Compile primary.cpp, independent.cpp, fine_primary.cpp and fine_independent.cpp with g++ -O3 -std=c++17; run each main program with arguments 0 6188 10 and save stdout to primary.log, independent.log. Supply the distinct union of main UNRESOLVED centers as space-separated nine-integer rows to each fine program and save stdout to fine-primary.log, fine-independent.log. Run python audit.py --complete. The following source and log hashes identify the verified artifacts. Fine ordering may differ in reproduction since staged residuals were appended during the original run; the exact union and counts remain the validation criterion.

| Artifact | SHA-256 |
|---|---|
| primary.cpp | `4172b62cb717b3f4f01875b1e44484ae61e272ce58a13ff7bb9ba7275a8edef9` |
| independent.cpp | `464189960c1a5ed498e9569bc35506a4c698d069d6d52086c10efebb3ee03793` |
| primary.log | `11aa9a1ad1c653f61d438449791747aa7b1f2298f18d1e0a73c6ad35d837c695` |
| independent.log | `545335706b52df3ea2061ef40c6565fb44803ac6ac63d2b1bae88d16adec2997` |
| fine_primary.cpp | `3899819543b06ad0330529e161ef518371cc7d69a4099aff10acb7d6a4b3afca` |
| fine_independent.cpp | `073481e1391e6cc60b55cf2f992db4478133784f0bf4ce047eaff44d0e67ffdf` |
| fine-primary.log | `bb4528f515c8b27356ab75ff3dec0a3919d9e84a8152ddd02ec8a5ae3e2df95d` |
| fine-independent.log | `4c137f3912dbce3927df758d77cc6dbaf1c85395d85c7285f8c9c46280cb0f7c` |
| audit.py | `f94fb1d9f200ec330550f7d58dbd185a24ffc14962c1b0afb1545527c3127ee1` |

## primary.cpp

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
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(3+v-prev);prev=v;}g.push_back(3+grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]+3*(j+1)));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(5,{0,3,7,11,15,19,23,27,31,35,39,43,46},0,g,banks[0]);gen(4,{0,4,8,12,16,20,24,25,29,33,37,41,45,49},0,g,banks[1]);assert(banks[0].size()==6188&&banks[1].size()==2380);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,int R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(12,e[i+1]-e[i]-R*q.w[0]),max(12,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=256-12*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-12*(i+1);l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=12*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,int R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,empty=0,direct=0,couple=0,split=0,below=0,child[3]{},ce[3]{},cr[3]{};};
void refine(X const&x,int R,int d,Stats&st){for(int m=0;m<512;m++){X y=x;for(int k=0;k<9;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.ce[d]++;else if(!z){st.cr[d]++;if(d<2)refine(y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int w:y)cout<<w<<",";cout<<endl;}}}}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188,step=argc>3?atoi(argv[3]):10,depth=argc>4?atoi(argv[4]):3;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats t;for(int i=a;i<b;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}int z=test(x,8);if(z<0)t.empty++;else if(z==1)t.direct++;else if(z==2)t.couple++;else{t.split++;int sc=score(ends(x));if(sc<100){t.below++;cout<<"CENTER_BELOW "<<sc<<" ";for(int w:x)cout<<w<<",";cout<<endl;}else if(depth)refine(x,4,0,t);}}cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"below\":"<<t.below<<",\"child\":["<<t.child[0]<<","<<t.child[1]<<","<<t.child[2]<<"],\"ce\":["<<t.ce[0]<<","<<t.ce[1]<<","<<t.ce[2]<<"],\"cr\":["<<t.cr[0]<<","<<t.cr[1]<<","<<t.cr[2]<<"]}"<<endl;assert(t.canon==t.inherited+t.empty+t.direct+t.couple+t.split);if(t.below)return 1;}}


```

## independent.cpp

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
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]+3*(i+1));g.push_back(3+p[i]-prev);prev=p[i];}g.push_back(3+end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
void setup(){vector<int>A{0,3,7,11,15,19,23,27,31,35,39,43,46},B{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},46);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},49);
 assert(P[0].size()==6188&&P[1].size()==2380);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=12*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=0&&a<=256);z=(z<<9)|a;}return z;}
unordered_map<uint64_t,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256-12*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-12*(j+1);lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){auto k=key(q,R);auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,empty=0,direct=0,couple=0,split=0,child[3]{},ce[3]{},cr[3]{};};
void split(Q const&a,Q const&b,int R,int d,Stats&st){for(int m=0;m<512;m++){Q x=a,y=b;for(int j=0;j<5;j++)x[j]+=(m>>j&1)?R:-R;for(int j=0;j<4;j++)y[j]+=(m>>(j+5)&1)?R:-R;st.child[d]++;int z=test(x,y,R);if(z<0)st.ce[d]++;else if(z==0){st.cr[d]++;if(d<2)split(x,y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int t:x)cout<<t<<",";for(int j=0;j<4;j++)cout<<y[j]<<",";cout<<endl;}}}}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188,step=argc>3?atoi(argv[3]):10;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;for(int i=a;i<b;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;st.canon++;bool fixed=!aa&&!bb;st.fixed+=fixed;st.full+=fixed?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){st.inherited++;continue;}int z=test(u.x,v.x,8);if(z<0)st.empty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(u.x,v.x,4,0,st);}}
 cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"ce\":["<<st.ce[0]<<","<<st.ce[1]<<","<<st.ce[2]<<"],\"cr\":["<<st.cr[0]<<","<<st.cr[1]<<","<<st.cr[2]<<"]}"<<endl;assert(st.canon==st.inherited+st.empty+st.direct+st.couple+st.split&&st.child[0]==512*st.split&&st.child[1]==512*st.cr[0]&&st.child[2]==512*st.cr[1]);}}


```

## fine_primary.cpp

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
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(3+v-prev);prev=v;}g.push_back(3+grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]+3*(j+1)));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,4096,8192};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(5,{0,3,7,11,15,19,23,27,31,35,39,43,46},0,g,banks[0]);gen(4,{0,4,8,12,16,20,24,25,29,33,37,41,45,49},0,g,banks[1]);assert(banks[0].size()==6188&&banks[1].size()==2380);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,int R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(192,e[i+1]-e[i]-R*q.w[0]),max(192,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=1600){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=4096-192*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-192*(i+1);l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=192*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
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

## fine_independent.cpp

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
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]+3*(i+1));g.push_back(3+p[i]-prev);prev=p[i];}g.push_back(3+end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
void setup(){vector<int>A{0,3,7,11,15,19,23,27,31,35,39,43,46},B{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},46);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},49);
 assert(P[0].size()==6188&&P[1].size()==2380);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=192*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<int,Q>;map<Key,unique_ptr<Local>> cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=4096-192*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-192*(j+1);lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){Key k={R,q};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=1600){hint=kk;return 1;}}}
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

## audit.py

```python

#!/usr/bin/env python3
import itertools,json,pathlib,hashlib,sys
D=pathlib.Path(__file__).resolve().parent
from itertools import combinations_with_replacement
def banks(grid,n):
 out=[]
 for p in combinations_with_replacement(grid,n):
  rev=tuple(grid[-1]-x for x in p[::-1])
  h=(0,)+p+(grid[-1],)
  gaps=tuple(3+y-x for x,y in zip(h,h[1:]))
  inherited=gaps[0]>=6 and gaps[-1]>=6 and all(x>=8 for x in gaps[1:-1])
  out.append((p,rev,inherited))
 return out
A=banks([0,3,7,11,15,19,23,27,31,35,39,43,46],5);B=banks([0,4,8,12,16,20,24,25,29,33,37,41,45,49],4)
assert len(A)==6188 and len(B)==2380
fixedA=sum(a==r for a,r,_ in A);fixedB=sum(b==r for b,r,_ in B)
assert fixedA==fixedB==28
expected=[]
for a,r,i in A:
 if a>r: expected.append((0,0,0,0))
 elif a<r: expected.append((len(B),2*len(B),0,sum(j for b,s,j in B) if i else 0))
 else: expected.append(((len(B)+fixedB)//2,len(B),fixedB,sum(j and b<=s for b,s,j in B) if i else 0))
assert tuple(map(sum,zip(*expected)))==(7364112,14727440,784,1332)
def audit(name):
 p=D/(name+'.log');raw=p.read_bytes()
 lines=raw.decode().splitlines()
 if raw and not raw.endswith(b'\n'): lines.pop()
 rows=[]; pending=[];residual=[];below=[];start=0
 for line in lines:
  if line.startswith('UNRESOLVED '):
   words=line.split();assert int(words[1])==1
   x=tuple(map(int,words[2].strip(',').split(',')));assert len(x)==9;pending.append(x);continue
  if line.startswith('CENTER_BELOW '): below.append(line);continue
  r=json.loads(line);lo,hi=r['range'];assert lo==start and lo<hi<=len(A)
  assert tuple(r[k] for k in ('canon','full','fixed','inherited'))==tuple(map(sum,zip(*expected[lo:hi])))
  assert r['canon']==sum(r[k] for k in ('inherited','empty','direct','couple','split'))
  assert r['child']==[512*(r['split']-r.get('below',0)),512*r['cr'][0],512*r['cr'][1]]
  assert all(0<=a+b<=c for a,b,c in zip(r['ce'],r['cr'],r['child']))
  assert len(pending)==r['cr'][2]
  residual.extend(pending);pending=[];rows.append(r);start=hi
 sums={k:sum(r.get(k,0) for r in rows) for k in ('canon','full','fixed','inherited','empty','direct','couple','split','below')}
 sums.update({k:[sum(r[k][j] for r in rows) for j in range(3)] for k in ('child','ce','cr')})
 return dict(through=start,completed_tranches=len(rows),sums=sums,residuals=residual,pending_residuals=pending,center_below=below,sha256=hashlib.sha256(raw).hexdigest(),complete=start==6188 and not (pending or below))
P=audit('primary');I=audit('independent')
union=set(tuple(x) for x in P['residuals']+I['residuals']+P['pending_residuals']+I['pending_residuals'])
def fine(name):
 p=D/('fine-'+name+'.log')
 if not p.exists(): return {'certified':[], 'missing':sorted(union), 'sha256':None,'complete':not union}
 raw=p.read_bytes();lines=raw.decode().splitlines()
 if raw and not raw.endswith(b'\n'): lines.pop()
 results={}
 for line in lines:
  assert not line.startswith('FINE_UNRESOLVED'),line
  r=json.loads(line);x=tuple(r['root']);assert len(x)==9 and x not in results
  assert r['visited']==1+512*r['split']==sum(r[k] for k in ('empty','direct','coupled','split','unresolved'))
  results[x]=r
 certified={x for x,r in results.items() if not r['unresolved']}
 assert certified<=union, (certified-union)
 return {'certified':sorted(certified),'missing':sorted(union-certified),'sha256':hashlib.sha256(raw).hexdigest(),'complete':union<=certified,'counts':list(results.values())}
Fp=fine('primary');Fi=fine('independent')
output={'scope':'balanced continuous 11 alternating runs, all lengths >=3 on [0,128]','root_count':14727440,'fixed':784,'canonical':7364112,'common_through':min(P['through'],I['through']),'primary':P,'independent':I,'fine_primary':Fp,'fine_independent':Fi,'complete':P['complete'] and I['complete'] and Fp['complete'] and Fi['complete']}
print(json.dumps(output,indent=2))
if '--complete' in sys.argv: assert output['complete']


```

## Exact verification aggregate output

The unabridged audit is reproducible from the four logs and has SHA-256 `f6ca9c140334ada5166d9a056c5883b552b21bc9e4ce3c7d7b365f86034805ad`.

```json

{
  "scope": "balanced continuous 11 alternating runs, all lengths >=3 on [0,128]",
  "root_count": 14727440,
  "fixed": 784,
  "canonical": 7364112,
  "common_through": 6188,
  "complete": true,
  "primary": {
    "through": 6188,
    "completed_tranches": 619,
    "sums": {
      "canon": 7364112,
      "full": 14727440,
      "fixed": 784,
      "inherited": 1332,
      "empty": 0,
      "direct": 2512328,
      "couple": 3453491,
      "split": 1396961,
      "below": 0,
      "child": [
        715244032,
        1056449024,
        98437632
      ],
      "ce": [
        0,
        183252106,
        9982720
      ],
      "cr": [
        2063377,
        192261,
        9640
      ]
    },
    "center_below": [],
    "sha256": "11aa9a1ad1c653f61d438449791747aa7b1f2298f18d1e0a73c6ad35d837c695",
    "complete": true,
    "main_residual_count": 9640
  },
  "fine_primary": {
    "missing": [],
    "sha256": "bb4528f515c8b27356ab75ff3dec0a3919d9e84a8152ddd02ec8a5ae3e2df95d",
    "complete": true,
    "certified_count": 9399,
    "totals": {
      "visited": 4826295,
      "empty": 186112,
      "direct": 4435356,
      "coupled": 195419,
      "split": 9408,
      "unresolved": 0
    }
  },
  "independent": {
    "through": 6188,
    "completed_tranches": 619,
    "sums": {
      "canon": 7364112,
      "full": 14727440,
      "fixed": 784,
      "inherited": 1332,
      "empty": 0,
      "direct": 3116852,
      "couple": 2903274,
      "split": 1342654,
      "below": 0,
      "child": [
        687438848,
        946657280,
        89788416
      ],
      "ce": [
        0,
        134570288,
        5878880
      ],
      "cr": [
        1848940,
        175368,
        9501
      ]
    },
    "center_below": [],
    "sha256": "545335706b52df3ea2061ef40c6565fb44803ac6ac63d2b1bae88d16adec2997",
    "complete": true,
    "main_residual_count": 9501
  },
  "fine_independent": {
    "missing": [],
    "sha256": "4c137f3912dbce3927df758d77cc6dbaf1c85395d85c7285f8c9c46280cb0f7c",
    "complete": true,
    "certified_count": 9399,
    "totals": {
      "visited": 4783287,
      "empty": 171008,
      "direct": 4409068,
      "coupled": 193887,
      "split": 9324,
      "unresolved": 0
    }
  }
}

```
