# Anisotropic binary subdivision for exact continuous overlap certificates

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Result (scoped certificate experiment).** On four previously verified tranches of the eleven-run minimum-three lattice (9,520 distinct reflection-canonical roots, 19,040 full centers), replacing uniform nine-axis subdivision with exact binary subdivision preserves complete certification of these roots in two independently implemented evaluators. Explored nodes fall by over 94% in both implementations; observed elapsed time falls by approximately one third. This is not a complete minimum-three or arbitrary eleven-run theorem, and is not an unrestricted Erdős #36 result.

## Covering grid and local certificate

For eleven alternating positive runs in [0,128], label the endpoint color A (six runs) and B the other (five runs); each has measure 64. For minimum run length 3, subtract 3 from every run. A and B shifted internal prefixes have lengths 46 and 49, respectively, with five plus four coordinates. Use reflection-invariant grids

    A = (0,3,7,11,15,19,23,27,31,35,39,43,46),
    B = (0,4,8,12,16,20,24,25,29,33,37,41,45,49).

The largest grid gap is 4, so monotone nearest-grid rounding gives a radius-two cover. There are 6,188 A and 2,380 B ordered weak-prefix banks, 28 reflection-fixed of each. Reflection reverses both banks, giving 14,727,440 full centers and 7,364,112 canonical centers. The full campaign continues separately; only lexicographic A rows 90,301,502,712 are examined here. Each contains all 2,380 B banks as canonical pairs, giving 9,520 roots. None of these roots is inherited or fixed.

Work in quarter-length units, endpoint bank length 256 and target overlap 100. For coordinate center X and componentwise radii R>=0, restrict to a closed rectangular box and the two ordered-prefix polytopes. After subtracting 12(i+1) from internal prefix i, each bank is nondecreasing, with endpoints 0 and 256−12n (n the number of runs of the bank). Clip coordinate bounds and propagate lower bounds greedily. A vertex of this polytope must have every maximal equal-coordinate block anchored at one actual clipped bound; otherwise that block admits both positive and negative small perturbations, contradicting extremality.

For even run index i, odd run index j and candidate shift t=E_p−E_r, the pair intersection is

    max(0,min(E_(i+1)−E_i,E_(j+1)−E_j,E_(i+1)−E_j−t,E_(j+1)−E_i+t)).

All 30 terms sum to overlap; terms are nonnegative. A lower bound for an affine form a·x+c on an anisotropic box is a·X+c−Σ|a_k|R_k. The primary evaluator uses this bound together with the known minimum run length 12; the independent implementation instead obtains exact affine minima from feasible vertices of each bank. Both also use the same sound coupled principle: for a candidate shift, retain selected pair terms, drop their nonnegative clipping, and sum the selected minima of affine forms. This concave function is a pointwise lower bound on overlap, so checking every vertex pair certifies the entire feasible product.

## Exact binary subdivision

The old scheme bisects all nine coordinates at once, generating 512 closed children from each failed certificate. The new scheme chooses a maximal radius coordinate k (ties by index), and replaces its interval [X_k−R_k,X_k+R_k] by two closed half intervals. It then rechecks the full certificate in both children. Their union is exactly the parent box; intersecting with the feasible ordered-prefix domain preserves this identity. Infeasible children can be discarded only by the exact feasibility test.

Starting at radius 8, the algorithm permits radii 8,4,2,1 independently. It must reach an all-unit box after at most 27 bisections along any path. If its certificate still fails, it is explicitly unresolved. Soundness follows by finite induction: an accepted parent is certified; an infeasible parent has no feasible points; and an internal parent is covered exactly by its two children. The number of visited nodes equals the number of non-inherited roots plus twice the number of splits. Node classification and root classification are checked by exact assertions. No heuristic certification is admitted. A previous successful shift is tried first as an ordering hint, but all its lower bounds are recomputed on each box.

## Exact fixture results

Both adaptive implementations were compared with their corresponding uniform subroutines on the same four rows. The independent implementation generates bank supports by anchored blocks and affine coefficients by endpoint unit-vector evaluation rather than using the primary implementation's ambient-box bound. All four tranches have matching root census and root-split counts within each pair of methods; no root or quarter/fine leaf remained unresolved.

| A row | Canonical roots | Primary uniform nodes | Primary binary nodes | Independent uniform nodes | Independent binary nodes |
|---|---:|---:|---:|---:|---:|
| 90 | 2,380 | 2,380 | 2,380 | 2,380 | 2,380 |
| 301 | 2,380 | 82,252 | 4,756 | 72,012 | 4,506 |
| 502 | 2,380 | 163,660 | 8,940 | 147,276 | 8,038 |
| 712 | 2,380 | 251,724 | 11,868 | 247,628 | 11,284 |
| **Total** | **9,520** | **500,016** | **27,944** | **469,296** | **26,208** |

Primary explored-node reduction 94.41%; independent explored-node reduction 94.42%. The observed elapsed totals were 4.704 versus 3.010 seconds for the primary pair, and 1.539 versus 1.041 seconds for the independent pair, on this one execution environment with contemporaneous work. These are fixture-specific wall-clock observations, not independent hardware benchmarks, and fewer nodes do not imply universal runtime reduction (the primary method was slower on the no-split row 90). More challenging residual-tail rows and the entire domain have not been tested with this adaptive method. The active uniform min3 proof jobs were not changed.

## Reproduction

The following exact standalone sources are the adaptive verifiers. Compile with g++ -O3 -std=c++17 and respective output names `adaptive` and `adaptive_independent`. Run each for row ranges (90,91), (301,302), (502,503), (712,713). The exact node counts are deterministic. Comparison data and scripts are hash-linked below. The two uniform baselines, also included, use the same corresponding affine and coupled certifiers but split nine axes simultaneously.

- primary.cpp: `4172b62cb717b3f4f01875b1e44484ae61e272ce58a13ff7bb9ba7275a8edef9`
- independent.cpp: `464189960c1a5ed498e9569bc35506a4c698d069d6d52086c10efebb3ee03793`
- adaptive.cpp: `e739316053b568476a76685026d46c6c993a5f68198154a20c81356252f25dcd`
- adaptive_independent.cpp: `734b4be7ef8a3328fe3353db0cbfcf2e4f65aeec6b5acdf38909d6d0cb46a95f`
- adaptive_trial.py: `75c028128fee98bad2fcebbddb5ce143162d4d1b82ff6f7c2e0c887a16f425e1`
- adaptive_independent_trial.py: `fcc976798e14bda99d135189accd1cde83a4faf0f4e2824864819dd231140d0e`
- adaptive_trial.json: `1f8d51ebd2501fe3f2c1afbb8695584ab4fb11b63c017aab4f767e5e8a0b1b3f`
- adaptive_independent_trial.json: `8b0609f8698af0e8fa8a11ccb56cc3259197144d43344c204ea29440eda41c66`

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

### adaptive.cpp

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
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,3,7,11,15,19,23,27,31,35,39,43,46},0,g,banks[0]);gen(4,{0,4,8,12,16,20,24,25,29,33,37,41,45,49},0,g,banks[1]);assert(banks[0].size()==6188&&banks[1].size()==2380);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(12,e[i+1]-e[i]-penalty(R,q.w[0])),max(12,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256-12*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-12*(i+1);l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=12*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188;
 Stats t;Radii R{};R.fill(8);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### adaptive_independent.cpp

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
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256-12*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-12*(j+1);lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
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

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;int z=test(a,b,Ra,Rb);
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
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188;
 Stats t;Q R{};R.fill(8);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```
