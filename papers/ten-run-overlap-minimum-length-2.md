# Continuous ten-run overlap bound with every run length at least two

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into ten alternating interval runs, both colors of measure 64 and each run of real length at least two. Then max over real t of |A∩(B+t)| is at least 25, or 25/64 under normalization by the measure of one color. The maximum run length is automatically at most 56 because each same-color bank has four other lengths of at least two. This completes all minimum-two ten-run profiles, but not shorter-run profiles or unrestricted Erdős #36.

The [minimum-four ten-run theorem](ten-run-overlap-minimum-length-4.md) is the sole inherited theorem for the center boxes identified below. We also use its reflection/exchange and concave feasible-vertex methods, with a **new coarser nonnegative lattice** and exact local feasible support functions.

## Reduction: nearest-four nonnegative lattice plus eight-dimensional symmetry

By exchanging colors if needed, A occupies the first interval and B the last. Each color has five lengths summing to 64. Use the four internal cumulative prefixes in each bank as eight coordinates. Feasible bank prefixes have fixed endpoints 0,64 and each consecutive gap at least two.

Round each prefix to the nearest multiple of four with a common monotone tie rule, fixing bank endpoints. Each prefix moves at most two, and monotonicity preserves nonnegative gaps. It need not preserve the smaller minimum-two gap. Therefore use **all nonnegative centers**, including centers with zero gaps, and enforce true minimum-two feasibility inside each radius-two box. This covers every feasible real profile.

Dividing lengths by four gives a weak composition of 16 into five parts. There are binomial(20,4)=4,845 banks on each side, or 23,474,025 full centers. This grid is much smaller than the positive-even nearest-two lattice of 31,465 banks on each side (990,046,225 full centers).

As in the previous theorem, reflecting the physical interval and exchanging colors maps the ordered pair of banks (A,B) to (reverse(B),reverse(A)), preserving the maximum overlap and the associated feasible radius-two box. The prefix transformation is a signed coordinate permutation with constants, so the radius and nonnegative center domain are preserved. The fixed centers are exactly the 4,845 pairs with A=reverse(B). Taking lexicographic index(A)≤index(reverse(B)) leaves 11,739,435 representatives, each nonfixed pair representing two centers. To enumerate directly, choose indices i≤j in the sorted bank list, take A as bank i and B as the reverse of bank j.

For each representative, if every center gap is at least eight, each actual gap is at least four since rounding moves each endpoint by at most two in prefix space. Thus that entire feasible box inherits the minimum-four theorem. Other feasible boxes need new certificates. Boxes with no feasible minimum-two profile are discarded exactly as described next, not assumed empty from the center.

## Feasible bank vertices and exact support

Use quarter-length units: the threshold is 100, the fixed bank endpoint is 256, the minimum gap is eight, and the dyadic radii are 8,4,2,1. In a bank let x_i, i=1,...,4, be the internal prefix coordinates in these units. Define y_i=x_i−8i. Then feasible prefixes are exactly ordered coordinates satisfying

```
0 ≤ y_1 ≤ y_2 ≤ y_3 ≤ y_4 ≤ 216,
L_i ≤ y_i ≤ U_i,
L_i = max(0,X_i−8i−R),  U_i = min(216,X_i−8i+R).
```

The upper 216 is 256−5×8. These clipped intervals are empty as a bank if greedy earliest-value propagation fails: start from zero, choose each next value to be max(previous,L_i), and reject if that exceeds U_i. Any other feasible selection must be at least the greedy selection coordinatewise, and if propagation succeeds it constructs a feasible ordered assignment. Since banks are independent, a full box is feasible precisely when both bank polytopes are nonempty.

Every vertex of such an ordered interval polytope has each maximal consecutive block of equal y-values fixed at some coordinate bound of that block. If a block has no tight bound, perturb it up and down slightly, preserving the inequalities and strict gaps to its two neighbors; the point lies on a nontrivial segment and hence is not a vertex. This proves that enumerating all monotone assignments from the finite list of clipped bounds that satisfy each variable's interval includes every vertex. A second enumeration partitions the ordered coordinate indices into consecutive blocks, assigns each block a value anchored at one of its members' two clipped bounds, and retains only assignments respecting all inequalities. This also includes all vertices; duplicate assignments are harmless and are removed in the independent evaluator. Transform back by adding 8i.

For a linear form f(x_A,x_B)=c+u·x_A+v·x_B, the exact minimum on the feasible box is c+min_P u·x_A+min_Q v·x_B, because the feasible banks P and Q are independent products. A linear function reaches its minimum at a vertex of each nonempty compact polytope. Consequently the independent implementation can compute the exact minimum of each affine argument below using local bank vertex lists and cache the minima for the 131 distinct local coefficient vectors used by the shift formulas. Each computed local support is exact; summing the resulting lower bounds for distinct intersection terms is a sufficient certificate, not a claim to compute the exact joint minimum overlap.

## Direct and coupled overlap certificates

Let E_0,...,E_10 be the eleven alternating physical endpoints, affine functions of the eight prefixes. For fifty candidate translations t=E_p−E_r with 0≤p≤9, 1≤r≤10 and p+r odd, sum the twenty-five opposite-color interval intersections. For even i=0,2,...,8 and odd j=1,3,...,9 the contribution is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

On feasible profiles (including at the limiting boundary) this subtracts the greater left endpoint from the lesser right endpoint and clips below at zero. Since intervals within a color have disjoint interiors, the sum is the cross-color overlap. Only sufficient witnesses are sought, so exhaustiveness of the fifty candidate shifts is not necessary.

The primary evaluator lower-bounds each affine argument f on a radius-R box about X by f(X)−R||grad f||_1. It also clamps the lower bound of each run-length argument at the feasible minimum of eight quarter units. Then it takes each minimum, clips, and sums; a shift certifies if this reaches 100. The second evaluator instead uses the exact local feasible affine minima from the support computation above. Both are rigorous uniform lower bounds.

When direct testing fails, rank shifts by their clipped score at the center and select up to the four best with score at least 100. Keep only pair terms with positive center contribution. Sum their **unclipped four-way affine minima**, a concave function no greater than the true overlap at any feasible point (because discarded terms are nonnegative and clipping only increases a raw minimum). The ranking may be evaluated even at an infeasible center; it is merely a proposal-selection heuristic and cannot create an acceptance.

Every point of the feasible product polytope is a convex combination of its vertices. The Cartesian product of the two enumerated bank vertex supersets includes all its vertices. Thus evaluating the selected concave sum at that Cartesian product gives a valid sufficient lower bound: if all values reach 100, every feasible profile in the box does as well. The primary verifier enumerates all monotone assignments to the clipped bounds; the independent verifier uses the independently generated equal-block anchors.

If neither test passes, split all eight coordinates into 256 closed children covering the parent and repeat the direct/vertex tests and exact feasibility checks. Continue through the radius-one, half-radius, and quarter-radius levels. No unresolved feasible quarter-radius child remains in either complete replay.

## Complete exact census, two independent strategies

The primary and independent verifiers have different direct bound methods and vertex enumeration routines. They independently enumerate the same canonical center lattice. All 194 contiguous first-bank row tranches have matching counts of representatives, represented full centers, fixed centers, inherited centers, and infeasible roots. Their distinct detailed certificate partitions are as follows.

| Disposition | Primary | Independent exact support |
|---|---:|---:|
| Canonical centers | 11,739,435 | 11,739,435 |
| Full centers represented | 23,474,025 | 23,474,025 |
| Fixed centers | 4,845 | 4,845 |
| Inherited minimum-four boxes | 22,155 | 22,155 |
| Exactly infeasible root boxes | 1,508,409 | 1,508,409 |
| Direct certificates | 7,687,888 | 8,412,740 |
| Coupled certificates | 2,162,149 | 1,470,936 |
| Radius-two representatives split | 358,834 | 325,195 |
| Radius-one children | 91,861,504 | 83,249,920 |
| Infeasible radius-one children | 26,967,967 | 22,533,924 |
| Radius-one residuals | 94,869 | 85,051 |
| Half-radius children | 24,286,464 | 21,773,056 |
| Infeasible half-radius children | 6,170,290 | 4,667,104 |
| Half-radius residuals | 304 | 285 |
| Quarter-radius children | 77,824 | 72,960 |
| Infeasible quarter-radius children | 19,584 | 16,832 |
| Unresolved feasible quarter-radius children | 0 | 0 |

The independent exact support test certifies 724,852 additional root boxes directly relative to the primary direct-test count. The disposition partitions differ by design. A separate Python audit verifies all expected coverage conditions, the entire row partition, matching lattice/feasibility counts, and zero unresolved cases.

Because the boxes and their subdivisions cover the continuous feasible domain, and reflection/exchange covers every omitted center's corresponding feasible box, not just its center, the theorem follows. Shorter-run ten-run profiles and arbitrary numbers of runs remain outside the result.

## Reproduce

Save the verifiers and the audit below as the indicated filenames. Run:

```sh
g++ -O3 -std=c++17 ten_min2_primary.cpp -o ten_min2_primary
g++ -O3 -std=c++17 ten_min2_independent.cpp -o ten_min2_independent
./ten_min2_primary 0 4845 25 > ten-min2-primary.log
./ten_min2_independent 0 4845 25 > ten-min2-independent.log
python3 audit_ten_min2.py --complete
```

The full audit is required: an executable exit alone does not certify zero unresolved children. It checks the entire expected lattice census and absence of any unresolved log entry, validates each tranche's exact subdivision counts, and compares both root partitions. Primary log SHA-256: `d83674c20b6da2479c6a247bdaa5ee3e71d91b801da05a7e82cb66739488026b`. Independent log SHA-256: `06b2f316fc65269fdc0d8d3ebe7610e449b94331ae973c487db9014b5df6c574`.

### Primary verifier (ten_min2_primary.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
using Bank=array<int,5>;using X=array<int,8>;using E=array<int,11>;using Q=array<int,4>;
struct Profile{Bank lengths;Q x;};
vector<Profile> bank;
void generate(int n,int remain,Bank& q){
 if(n==4){if(remain<0||remain>64||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=0;k<=64;k+=4){if(remain-k<0)break;q[n]=k;generate(n+1,remain-k,q);}
}
E ends(X const&x){
 auto[a,b,c,d,e,f,g,h]=x;return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+h,256+h,512};
}
constexpr int mask[11]={0,1,17,18,34,36,68,72,136,128,0};
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;array<Pair,25> pairs;};
vector<Shift> sh;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<8;k++)n+=std::abs((mask[a]>>k&1)-(mask[b]>>k&1)+h*((mask[p]>>k&1)-(mask[r]>>k&1)));return n;}
void shifts(){for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift t;t.p=p;t.r=r;int k=0;
 for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)t.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
 assert(k==25);sh.push_back(t);}assert(sh.size()==50);}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){
 for(auto&s:sh){int t=e[s.p]-e[s.r],sum=0;for(auto&q:s.pairs){int i=q.i,j=q.j;
  // Extra valid lower bounds on each run length: feasible min2 => 8 units.
  int m=min4(std::max(8,e[i+1]-e[i]-R*q.w[0]),std::max(8,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=100)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 8,16,24,32. Then all y are
// nondecreasing and within [0,216]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-8*(i+1)-R);v.hi[i]=std::min(216,x[4*bank+i]-8*(i+1)+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=8*(j+1);out.push_back(p);return;}
 for(int z:bounds)if(z>=v.lo[i]&&z<=v.hi[i]&&(!i||z>=q[i-1])){q[i]=z;genverts(i+1,v,bounds,q,out);}
}
vector<Q> vertices(Intervals const&v){
 vector<int>b;for(int i=0;i<4;i++){b.push_back(v.lo[i]);b.push_back(v.hi[i]);}std::sort(b.begin(),b.end());b.erase(std::unique(b.begin(),b.end()),b.end());
 vector<Q>out;Q q{};genverts(0,v,b,q,out);return out;
}
int test(X const&x,int R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;
 E e=ends(x);if(direct(e,R))return 1;
 struct Candidate{int score,k;uint32_t mask;};vector<Candidate> c;
 for(int k=0;k<50;k++){auto&s=sh[k];int t=e[s.p]-e[s.r],z=0;uint32_t mask=0;for(int j=0;j<25;j++){auto&q=s.pairs[j];int u=raw(e,t,q.i,q.j);if(u>0){z+=u;mask|=1u<<j;}}if(z>=100)c.push_back({z,k,mask});}
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.score>b.score||(a.score==b.score&&a.k<b.k);});
 if(c.empty())return 0;
 auto u=vertices(a),v=vertices(b);assert(!u.empty()&&!v.empty());
 for(size_t k=0;k<c.size()&&k<4;k++){auto&z=c[k];auto&s=sh[z.k];bool ok=true;
  for(auto&p:u){for(auto&q:v){X Y={p[0],p[1],p[2],p[3],q[0],q[1],q[2],q[3]};E e2=ends(Y);int t=e2[s.p]-e2[s.r],sum=0;
    for(int j=0;j<25;j++)if(z.mask>>j&1){auto&r=s.pairs[j];sum+=raw(e2,t,r.i,r.j);}if(sum<100){ok=false;break;}}
    if(!ok)break;
  }if(ok)return 2;
 }return 0;
}
int fullscore(E const&e){int m=0;for(int a:e)for(int b:e){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=std::max(0,raw(e,a-b,i,j));m=std::max(z,m);}return m;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const&x,int R,int d,Stats&st){
 for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.empty[d]++;else if(z==0){st.childres[d]++;if(d<2)refine(y,R/2,d+1,st);else{std::cout<<"UNRESOLVED R="<<R<<" X=";for(int j:y)std::cout<<j<<",";std::cout<<std::endl;}}}
}
int main(int argc,char**argv){
 Bank q{};generate(0,64,q);assert(bank.size()==4845);shifts();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):4845,step=argc>3?std::atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=std::min(a+step,stop);Stats st;
  // Canonical pairs by comparing A with reverse B in lexicographic bank order.
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=bank[i];auto&r=bank[j];Q y{};int cum=0;for(int k=0;k<4;k++)y[k]=4*(cum+=r.lengths[4-k]);X x={p.x[0],p.x[1],p.x[2],p.x[3],y[0],y[1],y[2],y[3]};
   st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(*std::min_element(p.lengths.begin(),p.lengths.end())>=8 && *std::min_element(r.lengths.begin(),r.lengths.end())>=8){st.inherited++;continue;} int z=test(x,8);if(z<0){st.rootempty++;continue;}
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int m=fullscore(ends(x));st.minimum=std::min(st.minimum,m);
    if(m<100&&*std::min_element(p.lengths.begin(),p.lengths.end())>=4&&*std::min_element(r.lengths.begin(),r.lengths.end())>=4){st.below++;std::cout<<"CENTER_BELOW "<<m<<" ";for(int w:x)std::cout<<w<<",";std::cout<<std::endl;}
    else refine(x,4,0,st);
   }
  }
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<std::endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below)return 1;
 }
}
```

### Independent exact-support verifier (ten_min2_independent.cpp)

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
using Q=array<int,4>;using B=array<int,5>;using X=array<int,8>;using E=array<int,11>;
struct Profile{B gaps;Q x;int lo;};
vector<Profile>P;
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C;
map<Q,int> idx;
struct Form{int a,b,h,ia,ib,k;};
using Term=array<Form,4>;
struct Shift{int p,r;array<Term,25>terms;};
vector<Shift>S;
constexpr int masks[11]={0,1,17,18,34,36,68,72,136,128,0};
constexpr int cons[11]={0,0,0,0,0,0,0,0,0,256,512};
int intern(Q const&q){auto it=idx.find(q);if(it!=idx.end())return it->second;int n=C.size();C.push_back(q);idx[q]=n;return n;}
Form form(int a,int b,int h,int p,int r){
 Q u{},v{};for(int j=0;j<8;j++){int z=(masks[a]>>j&1)-(masks[b]>>j&1)+h*((masks[p]>>j&1)-(masks[r]>>j&1));(j<4?u[j]:v[j-4])=z;}
 return {a,b,h,intern(u),intern(v),cons[a]-cons[b]+h*(cons[p]-cons[r])};
}
void setup(){
 for(int a=0;a<=64;a+=4)for(int b=0;b<=64;b+=4)for(int c=0;c<=64;c+=4)for(int d=0;d<=64;d+=4){
  int e=64-a-b-c-d;if(e<0||e>64)continue;
  B gaps={a,b,c,d,e};P.push_back({gaps,{4*a,4*(a+b),4*(a+b+c),4*(64-e)},*min_element(gaps.begin(),gaps.end())});
 }assert(P.size()==4845);
 for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};
  S.push_back(s);
 }assert(S.size()==50);cerr<<"coefficient bank "<<C.size()<<endl;
}
// Independent vertex enumeration: partition indices into consecutive blocks of
// equal values and anchor each block to an actual clipped coordinate bound.
void blockverts(int i,int prev,Q const&lo,Q const&hi,Q& cur,vector<Q>& out){
 if(i==4){Q x=cur;for(int j=0;j<4;j++)x[j]+=8*(j+1);out.push_back(x);return;}
 int l=0,h=216;
 for(int j=i;j<4;j++){
  l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;
  // Valid shared anchor can be a clipped lower or upper bound of any member.
  int z[8],n=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[n++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[n++]=hi[k];}
  sort(z,z+n);n=unique(z,z+n)-z;
  for(int k=0;k<n;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=-8&&a<=264);z=(z<<9)|(a+8);}return z;}
unordered_map<uint64_t,unique_ptr<Local>> cache;
constexpr size_t MAXCACHE=120000;
unique_ptr<Local> calc(Q const& q,int R){
 auto v=make_unique<Local>();Q lo{},hi{},u{};int prev=0;
 for(int j=0;j<4;j++){lo[j]=max(0,q[j]-8*(j+1)-R);hi[j]=min(216,q[j]-8*(j+1)+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,lo,hi,u,v->verts);
 sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());
 assert(!v->verts.empty());
 v->mn.resize(C.size());
 for(size_t i=0;i<C.size();i++){int m=100000;for(auto &w:v->verts){int z=0;for(int j=0;j<4;j++)z+=C[i][j]*w[j];m=min(m,z);}assert(m>=-32768&&m<=32767);v->mn[i]=m;}
 return v;
}
Local const& get(Q const&q,int R){
 auto k=key(q,R);auto it=cache.find(k);if(it!=cache.end())return *it->second;
 return *cache.emplace(k,calc(q,R)).first->second;
}
E endpoints(Q const&a,Q const&b){return {0,a[0],a[0]+b[0],a[1]+b[0],a[1]+b[1],a[2]+b[1],a[2]+b[2],a[3]+b[2],a[3]+b[3],256+b[3],512};}
int raw(E const&e,int t,Term const& q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int exactscore(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int test(Q const&a,Q const&b,int R){
 if(cache.size()>MAXCACHE)cache.clear(); // both local references obtained after clearing
 auto&A=get(a,R);if(A.verts.empty())return -1;auto&B=get(b,R);if(B.verts.empty())return -1;
 // Exact minima of each affine argument on product feasible polytope.
 // This uses independence of the ordered-prefix banks, not ambient-box bounds.
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100)return 1;}}
 E e=endpoints(a,b);
 struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<50;k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<25;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t k=0;k<rr.size()&&k<4;k++){const auto& rk=rr[k];const auto&s=S[rk.k];bool ok=true;
  for(const auto&x:A.verts){for(const auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<25;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;
 }
 return 0;
}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};};
void split(Q const&a,Q const&b,int R,int depth,Stats&st){
 for(int m=0;m<256;m++){Q x=a,y=b;for(int j=0;j<4;j++){x[j]+=((m>>j)&1)?R:-R;y[j]+=((m>>(j+4))&1)?R:-R;}
 st.child[depth]++;int z=test(x,y,R);if(z<0){st.empty[depth]++;continue;}if(z>0)continue;
 st.childres[depth]++;if(depth<2)split(x,y,R/2,depth+1,st);else{cout<<"UNRESOLVED R="<<R<<" X=";for(int t:x)cout<<t<<",";for(int t:y)cout<<t<<",";cout<<endl;}
 }
}
int main(int argc,char**argv){
 setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):4845,step=argc>3?atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=P[i];auto&q=P[j];Q x=p.x,y;int c=0;for(int k=0;k<4;k++)y[k]=4*(c+=q.gaps[4-k]);st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(p.lo>=8&&q.lo>=8){st.inherited++;continue;}
   int z=test(x,y,8);
   if(z<0)st.rootempty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(x,y,4,0,st);}
  }
  cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*st.split&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
 }
}
```

### Census audit (audit_ten_min2.py)

```python
"""Audit verified contiguous ten-run min2 tranches, distinguish partial vs complete."""
import argparse, collections, hashlib, json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--complete',action='store_true')
p.add_argument('primary',nargs='?',default='ten-min2-primary.log')
p.add_argument('independent',nargs='?',default='ten-min2-independent.log')
a=p.parse_args()
files=[Path(a.primary),Path(a.independent)]
logs=[]; summary=[]
for f in files:
    rows=[];dropped=[]
    for l in f.read_text().splitlines():
        if l.startswith('{'):
            try: rows.append(json.loads(l))
            except json.JSONDecodeError:
                if a.complete: raise
        elif l: dropped.append(l)
    assert not any(l.startswith(('CENTER_BELOW','UNRESOLVED')) for l in dropped)
    assert rows
    n=0;t=collections.Counter();ch=[0]*3;em=[0]*3;re=[0]*3
    for row in rows:
        x,y=row['range'];assert x==n and y==min(x+25,4845);n=y
        assert row['canon']==sum(4845-k for k in range(x,y))
        assert row['fixed']==y-x and row['full']==2*row['canon']-row['fixed']
        assert row['canon']==sum(row[k] for k in ('inherited','rootempty','direct','couple','split'))
        assert row['below']==0
        assert row['child'][0]==256*row['split']
        assert row['child'][1]==256*row['childres'][0]
        assert row['child'][2]==256*row['childres'][1]
        assert row['childres'][2]==0
        for k,z in [('child',ch),('empty',em),('childres',re)]:
            for i,v in enumerate(row[k]):z[i]+=v
        t.update({k:row[k] for k in ('canon','full','fixed','inherited','rootempty','direct','couple','split','below')})
    if a.complete: assert n==4845 and (t['canon'],t['full'],t['fixed'])==(11739435,23474025,4845)
    logs.append(rows)
    summary.append({'file':str(f),'rows':n,'tranches':len(rows),'total':dict(t),'children':ch,'empty':em,'residual':re})
for x,y in zip(*logs):
    assert all(x[k]==y[k] for k in ('range','canon','full','fixed','inherited','rootempty'))
result={'complete':all(s['rows']==4845 for s in summary),'matched_tranches':min(map(len,logs)),'results':summary}
if a.complete:
    assert result['complete']
    expected=[
        ({'direct':7687888,'couple':2162149,'split':358834},[91861504,24286464,77824],[26967967,6170290,19584],[94869,304,0]),
        ({'direct':8412740,'couple':1470936,'split':325195},[83249920,21773056,72960],[22533924,4667104,16832],[85051,285,0])
    ]
    for v,(counts,ch,em,re) in zip(summary,expected):
        assert (v['total']['inherited'],v['total']['rootempty'])==(22155,1508409)
        assert all(v['total'][k]==z for k,z in counts.items())
        assert v['children']==ch and v['empty']==em and v['residual']==re
    result['sha256']=[hashlib.sha256(f.read_bytes()).hexdigest() for f in files]
print(json.dumps(result,indent=2))
```
