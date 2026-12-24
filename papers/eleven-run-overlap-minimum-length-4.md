# Exact continuous overlap bound for balanced eleven-run partitions with minimum run length four

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into eleven alternating interval runs each of length at least four, with both colors of measure 64. Then max over real t of |A∩(B+t)| ≥25, or 25/64 relative to either color measure. Combined with the [full ten-run theorem](ten-run-overlap-full-continuous.md), the same bound covers arbitrary continuous partitions with at most ten alternating runs. The eleven-run theorem does not cover eleven positive runs containing a run shorter than four, and is not an unrestricted solution of Erdős #36.

## Domain, symmetry, exact feasible supports and proof method

The previous arbitrary continuous theorem applies to at most ten nonzero alternating runs. Eleven positive runs have one color at both endpoints (six A runs and five B), so their ordered internal prefixes use five plus four dimensions. This theorem restricts each run length to at least four ; the open gap is all eleven positive-run configurations containing a run shorter than four. No transfer of the ten-run theorem is made to interior eleven-run boxes.

Subtract four from each run. The two remaining total lengths are 40 and 44. Round monotone shifted internal prefixes to the nearest multiple of four, fixing bank endpoints. Thus every feasible vector lies in a radius-two closed box around a center with all gaps >=4. There are binomial(15,5)=3003 A banks and binomial(15,4)=1365 B banks. Reflection of [0,128], without exchanging colors after labeling the endpoint color A, reverses each bank and preserves max shifted overlap. There are 21 palindromic A banks (three pair amounts sum to 5), 21 palindromic B banks (two pair amounts sum <=5, the middle uses the remainder). Therefore 441 fixed centers; 4,099,095 full centers and 2,049,768 canonical centers. Canonical enumeration compares A with reverse(A), and breaks a tie by B versus reverse(B).

Both verifiers use quarter-length units, target 100, endpoint bank length 256. Remove 16(i+1) from each internal prefix, leaving monotone values in [0,160] (A) or [0,176] (B). Feasible boxes are exactly determined by greedy propagation of clipped lower/upper interval bounds. A vertex has every maximal equal-valued block anchored to a clipped bound. Primary enumerates all feasible assignments from the combined clipped bounds; independent enumerates consecutive anchored blocks and caches affine minima over their vertices. Each superset contains every vertex and only feasible points.

The sum of 30 pairwise overlaps is exactly the sum of max(0,min(f1,f2,f3,f4)) with the four affine forms for interval intersection after shift. Candidate shift is E_p-E_r with p+r odd; trying 72 shifts is safe as sufficient witnesses only. Primary affine bounds use ambient L1 radii and the guaranteed min length 16. Independent derives each affine coefficient from independently generated endpoints evaluated on unit vectors, then takes exact product vertex minima. The coupled test selects positive center terms, sums their unclipped minima (a concave function bounded above by overlap), and accepts only if every feasible Cartesian vertex pair reaches 100. Subdivide a failing box into 512 closed dyadic boxes at each of three depths, checking exact feasibility; every remaining feasible quarter-radius box is logged and not certified. Primary tests every endpoint difference at failing feasible root centers for genuine counterexamples, independent does not infer a center failure from its certificate failures.



## Exact verification census

Both separately implemented integer verifiers exhausted all 2,049,768 reflection representatives covering all 4,099,095 root centers, including all 441 fixed representatives. Both enumerated the same 301 contiguous row tranches; an independent Python weak-composition census matches every tranche. The direct, coupled and split cases exhaust the root count. Each split creates exactly 512 closed children, whose union covers the parent. Every terminal main leaf was either certified, excluded by exact infeasibility, or logged for exact finer verification. Both fine programs separately certified the union of the main residual center lists. They use 1/64-length units with root radius 16, bank endpoint 4096, minimum run length 256, and target 1600. All fine subdivision leaves were certified or excluded; no unresolved leaf or below-target center remained. Counts differ because the two exact methods accept different boxes before subdivision.

| Count | Primary | Independent |
|---|---:|---:|
| Canonical root boxes | 2,049,768 | 2,049,768 |
| Full root centers | 4,099,095 | 4,099,095 |
| Reflection-fixed roots | 441 | 441 |
| Infeasible roots | 0 | 0 |
| Direct root accepts | 391,886 | 612,581 |
| Coupled root accepts | 1,092,021 | 891,646 |
| Split roots | 565,861 | 545,541 |
| Below-target roots | 0 | 0 |
| Generated child boxes, depth 1 | 289,720,832 | 279,316,992 |
| Generated child boxes, depth 2 | 547,768,320 | 462,882,304 |
| Generated child boxes, depth 3 | 21,071,360 | 17,070,592 |
| Infeasible child boxes, depth 1 | 0 | 0 |
| Infeasible child boxes, depth 2 | 149,508,188 | 103,655,000 |
| Infeasible child boxes, depth 3 | 4,537,764 | 2,501,312 |
| Residual child boxes, depth 1 | 1,069,860 | 904,067 |
| Residual child boxes, depth 2 | 41,155 | 33,341 |
| Residual child boxes, depth 3 | 4,700 | 4,621 |

By the nearest-four covering and reflection, exact feasible-polytope and overlap certificates, and complete finite census, every feasible point of the theorem domain is covered by an accepted box. Therefore every such partition has overlap at least 25. □

## Structural maximizing-shift completeness

For positive run lengths in this odd-run family, let a_i be the jumps of 1_A at E_i, namely +1 on even i, -1 on odd i (including the terminal odd index 11). Let b_j be the jumps of 1_B at E_j, for j=1,...,10, namely +1 on odd j and -1 on even j. The overlap F(t)=∫1_A(x)1_B(x-t)dx is continuous, compactly supported and piecewise linear. Distributionally, its second derivative is
    F''(t) = -Σ_{i=0}^{11} Σ_{j=1}^{10} a_i b_j δ(t-(E_i-E_j)).
For the slope to fall, the combined coefficient at that breakpoint must be negative, which requires at least one pair with a_i b_j>0, i.e. i+j odd. A positive global maximum exists because ∫F(t)dt=|A||B|>0. At the beginning of the leftmost maximum plateau, the incoming slope is positive and the outgoing slope nonpositive, hence a negative jump occurs at an opposite-parity endpoint alignment. Thus the 72 parity candidates already used in both verifiers include a maximizing translation (60 actual A/B parity pairs plus 12 harmless pairs involving B's omitted endpoints 0 and 11). The argument handles coincident breakpoint values by summing the signed jumps. This is a structural completeness lemma, not the numerical lower bound itself.


## Reproduction and exact implementation

Compile the two C++17 programs with e.g. g++ -O3 -std=c++17, run each with arguments 0 3003 10, recording stdout at primary.log and independent.log. Compile the fine programs and supply the union of main UNRESOLVED centers as lines of nine space-separated integers to each, saving stdout at fine-primary.log and fine-independent.log. Then run python audit.py --complete. The audit independently generates weak compositions and reflection-canonical tranches; no hash or acceptance category is assumed to substitute for the certificates.

| Artifact | SHA-256 |
|---|---|
| primary.cpp | `9ee979cf9314bc5e82c9a7870cd0d6a1365bdc5bfd8fbdfdf7950e687db575b5` |
| independent.cpp | `f739705b053e7219168896d87994ac530a93a0f385532de8105a6f9cde09119b` |
| primary.log | `1e9637f3eeeb50fb01a97525484937247d51685246b0bb697b837f460677bee7` |
| independent.log | `eb9e16797a38b2ea8bae7ea50bcae4eca39d9515b4c8aa6f8df0ba3228dc9611` |
| fine_primary.cpp | `d86c0c1eded58e26ea6ea5874ad4508c89523ed8d1c7f1a48b62cd5ba13eded0` |
| fine_independent.cpp | `b0f9ddf3bfb79fd0ffa39756efb8ec66f8850cbfcfe4ee60df45b34aa9221e89` |
| fine-primary.log | `65807df5575c23f443c4e1b5222b2ea8626dedef673b818b4868fb9346f812e0` |
| fine-independent.log | `edbc93fc94157d9eb2da56fc6056d3f7201918bde7de5bff27348af40ff85456` |
| audit.py | `8278560a88449f3d20df89513e3e1ad490a3046caaa2790351a6334bff72a6b8` |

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
void gen(int n,int rem,vector<int>&g,vector<Bank>&out){
 if(n==1){g.push_back(rem);auto r=g;reverse(r.begin(),r.end());Bank b{g,{},g<=r,g==r};int s=0;for(int i=0;i+1<(int)g.size();i++)b.pref.push_back(16*(s+=g[i]+1));out.push_back(b);g.pop_back();return;}
 for(int k=0;k<=rem;k++){g.push_back(k);gen(n-1,rem-k,g,out);g.pop_back();}
}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(6,10,g,banks[0]);gen(5,11,g,banks[1]);assert(banks[0].size()==3003&&banks[1].size()==1365);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){for(auto&t:s){int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(16,e[i+1]-e[i]-R*q.w[0]),max(16,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=100)return true;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=256-16*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-16*(i+1);l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=16*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,int R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}
struct Stats{uint64_t canon=0,full=0,fixed=0,empty=0,direct=0,couple=0,split=0,below=0,child[3]{},ce[3]{},cr[3]{};};
void refine(X const&x,int R,int d,Stats&st){for(int m=0;m<512;m++){X y=x;for(int k=0;k<9;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.ce[d]++;else if(!z){st.cr[d]++;if(d<2)refine(y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int w:y)cout<<w<<",";cout<<endl;}}}}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):3003,step=argc>3?atoi(argv[3]):10,depth=argc>4?atoi(argv[4]):3;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats t;for(int i=a;i<b;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;int z=test(x,8);if(z<0)t.empty++;else if(z==1)t.direct++;else if(z==2)t.couple++;else{t.split++;int sc=score(ends(x));if(sc<100){t.below++;cout<<"CENTER_BELOW "<<sc<<" ";for(int w:x)cout<<w<<",";cout<<endl;}else if(depth)refine(x,4,0,t);}}cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"below\":"<<t.below<<",\"child\":["<<t.child[0]<<","<<t.child[1]<<","<<t.child[2]<<"],\"ce\":["<<t.ce[0]<<","<<t.ce[1]<<","<<t.ce[2]<<"],\"cr\":["<<t.cr[0]<<","<<t.cr[1]<<","<<t.cr[2]<<"]}"<<endl;assert(t.canon==t.empty+t.direct+t.couple+t.split);if(t.below)return 1;}}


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
void add(int b,vector<int> g){Q x{};int c=0;for(int i=0;i+1<(int)g.size();i++)x[i]=16*(c+=g[i]+1);P[b].push_back({x,g});}
void setup(){
 for(int a=0;a<=10;a++)for(int b=0;b<=10-a;b++)for(int c=0;c<=10-a-b;c++)for(int d=0;d<=10-a-b-c;d++)for(int e=0;e<=10-a-b-c-d;e++)add(0,{a,b,c,d,e,10-a-b-c-d-e});
 for(int a=0;a<=11;a++)for(int b=0;b<=11-a;b++)for(int c=0;c<=11-a-b;c++)for(int d=0;d<=11-a-b-c;d++)add(1,{a,b,c,d,11-a-b-c-d});
 assert(P[0].size()==3003&&P[1].size()==1365);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=16*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=0&&a<=256);z=(z<<9)|a;}return z;}
unordered_map<uint64_t,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256-16*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-16*(j+1);lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){auto k=key(q,R);auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100)return 1;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
struct Stats{uint64_t canon=0,full=0,fixed=0,empty=0,direct=0,couple=0,split=0,child[3]{},ce[3]{},cr[3]{};};
void split(Q const&a,Q const&b,int R,int d,Stats&st){for(int m=0;m<512;m++){Q x=a,y=b;for(int j=0;j<5;j++)x[j]+=(m>>j&1)?R:-R;for(int j=0;j<4;j++)y[j]+=(m>>(j+5)&1)?R:-R;st.child[d]++;int z=test(x,y,R);if(z<0)st.ce[d]++;else if(z==0){st.cr[d]++;if(d<2)split(x,y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int t:x)cout<<t<<",";for(int j=0;j<4;j++)cout<<y[j]<<",";cout<<endl;}}}}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):3003,step=argc>3?atoi(argv[3]):10;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;for(int i=a;i<b;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;st.canon++;bool fixed=!aa&&!bb;st.fixed+=fixed;st.full+=fixed?1:2;int z=test(u.x,v.x,8);if(z<0)st.empty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(u.x,v.x,4,0,st);}}
 cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"ce\":["<<st.ce[0]<<","<<st.ce[1]<<","<<st.ce[2]<<"],\"cr\":["<<st.cr[0]<<","<<st.cr[1]<<","<<st.cr[2]<<"]}"<<endl;assert(st.canon==st.empty+st.direct+st.couple+st.split&&st.child[0]==512*st.split&&st.child[1]==512*st.cr[0]&&st.child[2]==512*st.cr[1]);}}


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
bool direct(E const&e,int R){for(auto&t:s){int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(256,e[i+1]-e[i]-R*q.w[0]),max(256,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=1600)return true;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=4096-256*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-256*(i+1);l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=256*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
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
void add(int b,vector<int> g){Q x{};int c=0;for(int i=0;i+1<(int)g.size();i++)x[i]=16*(c+=g[i]+1);P[b].push_back({x,g});}
void setup(){
 for(int a=0;a<=10;a++)for(int b=0;b<=10-a;b++)for(int c=0;c<=10-a-b;c++)for(int d=0;d<=10-a-b-c;d++)for(int e=0;e<=10-a-b-c-d;e++)add(0,{a,b,c,d,e,10-a-b-c-d-e});
 for(int a=0;a<=11;a++)for(int b=0;b<=11-a;b++)for(int c=0;c<=11-a-b;c++)for(int d=0;d<=11-a-b-c;d++)add(1,{a,b,c,d,11-a-b-c-d});
 assert(P[0].size()==3003&&P[1].size()==1365);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=256*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<int,Q>;map<Key,unique_ptr<Local>> cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=4096-256*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-256*(j+1);lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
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

## audit.py

```python

#!/usr/bin/env python3
import itertools,json,pathlib,hashlib,sys
D=pathlib.Path(__file__).resolve().parent
def compositions(n,k):
 if k==1: yield (n,);return
 for i in range(n+1):
  for rest in compositions(n-i,k-1): yield (i,)+rest
A=list(compositions(10,6));B=list(compositions(11,5))
assert len(A)==3003 and len(B)==1365
fixedA=sum(a==a[::-1] for a in A);fixedB=sum(b==b[::-1] for b in B)
assert fixedA==fixedB==21
expected=[]
for a in A:
 if a>a[::-1]: expected.append((0,0,0))
 elif a<a[::-1]: expected.append((len(B),2*len(B),0))
 else: expected.append(((len(B)+fixedB)//2,len(B),fixedB))
assert tuple(map(sum,zip(*expected)))==(2049768,4099095,441)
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
  assert tuple(r[k] for k in ('canon','full','fixed'))==tuple(map(sum,zip(*expected[lo:hi])))
  assert r['canon']==sum(r[k] for k in ('empty','direct','couple','split'))
  assert r['child']==[512*(r['split']-r.get('below',0)),512*r['cr'][0],512*r['cr'][1]]
  assert all(0<=a+b<=c for a,b,c in zip(r['ce'],r['cr'],r['child']))
  assert len(pending)==r['cr'][2]
  residual.extend(pending);pending=[];rows.append(r);start=hi
 sums={k:sum(r.get(k,0) for r in rows) for k in ('canon','full','fixed','empty','direct','couple','split','below')}
 sums.update({k:[sum(r[k][j] for r in rows) for j in range(3)] for k in ('child','ce','cr')})
 return dict(through=start,completed_tranches=len(rows),sums=sums,residuals=residual,pending_residuals=pending,center_below=below,sha256=hashlib.sha256(raw).hexdigest(),complete=start==3003 and not (pending or below))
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
output={'scope':'balanced continuous 11 alternating runs, all lengths >=4 on [0,128]','root_count':4099095,'fixed':441,'canonical':2049768,'common_through':min(P['through'],I['through']),'primary':P,'independent':I,'fine_primary':Fp,'fine_independent':Fi,'complete':P['complete'] and I['complete'] and Fp['complete'] and Fi['complete']}
print(json.dumps(output,indent=2))
if '--complete' in sys.argv: assert output['complete']


```

## Exact verification aggregate output

The unabridged audit is reproducible from the two main and two fine logs listed above. Its SHA-256 is `6912dd3f38c0db3d7960a92266b6b84e5415ef2a0e74ef47dd23233ad624bae5`.

```json

{
  "scope": "balanced continuous 11 alternating runs, all lengths >=4 on [0,128]",
  "root_count": 4099095,
  "fixed": 441,
  "canonical": 2049768,
  "common_through": 3003,
  "complete": true,
  "primary": {
    "through": 3003,
    "completed_tranches": 301,
    "sums": {
      "canon": 2049768,
      "full": 4099095,
      "fixed": 441,
      "empty": 0,
      "direct": 391886,
      "couple": 1092021,
      "split": 565861,
      "below": 0,
      "child": [
        289720832,
        547768320,
        21071360
      ],
      "ce": [
        0,
        149508188,
        4537764
      ],
      "cr": [
        1069860,
        41155,
        4700
      ]
    },
    "center_below": [],
    "sha256": "1e9637f3eeeb50fb01a97525484937247d51685246b0bb697b837f460677bee7",
    "complete": true,
    "main_residual_count": 4700
  },
  "fine_primary": {
    "missing": [],
    "sha256": "65807df5575c23f443c4e1b5222b2ea8626dedef673b818b4868fb9346f812e0",
    "complete": true,
    "certified_count": 4700,
    "totals": {
      "visited": 2415708,
      "empty": 363136,
      "direct": 1943947,
      "coupled": 103916,
      "split": 4709,
      "unresolved": 0
    }
  },
  "independent": {
    "through": 3003,
    "completed_tranches": 301,
    "sums": {
      "canon": 2049768,
      "full": 4099095,
      "fixed": 441,
      "empty": 0,
      "direct": 612581,
      "couple": 891646,
      "split": 545541,
      "below": 0,
      "child": [
        279316992,
        462882304,
        17070592
      ],
      "ce": [
        0,
        103655000,
        2501312
      ],
      "cr": [
        904067,
        33341,
        4621
      ]
    },
    "center_below": [],
    "sha256": "eb9e16797a38b2ea8bae7ea50bcae4eca39d9515b4c8aa6f8df0ba3228dc9611",
    "complete": true,
    "main_residual_count": 4621
  },
  "fine_independent": {
    "missing": [],
    "sha256": "edbc93fc94157d9eb2da56fc6056d3f7201918bde7de5bff27348af40ff85456",
    "complete": true,
    "certified_count": 4700,
    "totals": {
      "visited": 2375260,
      "empty": 344448,
      "direct": 1930564,
      "coupled": 95618,
      "split": 4630,
      "unresolved": 0
    }
  }
}

```
