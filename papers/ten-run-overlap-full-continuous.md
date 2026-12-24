# Exact continuous overlap bound for every balanced partition with at most ten alternating runs

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into at most ten alternating interval runs, allowing arbitrary nonnegative real run lengths, both colors of measure 64. Then max over real t of |A∩(B+t)| ≥25, or 25/64 under normalization by the measure of either color. This is a full continuous ten-run family result, not an unrestricted solution to Erdős #36.

The [minimum-two ten-run theorem](ten-run-overlap-minimum-length-2.md) is the inherited theorem for certain whole center boxes below. Its proof methods for reflection/exchange and exact local feasible supports also extend to the zero-gap boundary. The present proof uses exact additional dyadic refinement of the small unresolved quarter-radius tail in two separately enumerated covering partitions.

## Entire continuous domain and symmetry

Exchange colors if necessary so that A occupies the first run; pad the end with zero-length alternating intervals to ten runs. Each color has five lengths summing to 64. Work with four internal cumulative prefixes per color, eight coordinates. Every feasible ordered bank has endpoints 0,64 and all five consecutive gaps nonnegative.

Round each prefix to the nearest multiple of four with a common monotone tie rule, fixing endpoints. Each prefix moves at most two; monotonicity preserves nonnegative gaps. The grid includes every weak composition of 16 into five parts, i.e. binomial(20,4)=4,845 banks. Therefore every feasible profile belongs to a closed radius-two box around one of 23,474,025 full centers.

Reflection of the enclosing physical interval followed by exchange of colors maps the ordered banks (A,B) to (reverse(B),reverse(A)), preserving the maximum shifted overlap. In prefix coordinates this is a signed permutation plus constants, and consequently it maps the entire feasible radius-two box to its companion box. The 4,845 fixed center pairs are exactly A=reverse(B); to cover all the centers enumerate bank indices i≤j in lexicographic order and use A=bank i, B=reverse(bank j). This leaves 11,739,435 representatives.

For each bank, if its two endpoint gaps are at least four and its three internal gaps at least eight at the center, every actual gap in the radius-two box is at least two. Each endpoint gap can lose only two, whereas internal gaps can lose four. Consequently if both banks satisfy those conditions, the previous minimum-two theorem certifies the whole feasible box. Subtract the required lengths (4,8,8,8,4), leaving 32. On the nearest-four grid the number of such banks is binomial(12,4)=495, and the canonical pair count is 495·496/2=122,760. No other center inherits the theorem merely from having a boundary point with fewer runs.

## Feasible supports and certificates

Use quarter-length units in the main verifiers, so the bank endpoint is 256, target is 100, and radius sequence is 8,4,2,1. Inside a box of center X and radius R, each bank prefix vector x obeys

    0 ≤ x_1 ≤ x_2 ≤ x_3 ≤ x_4 ≤ 256,
    L_i=max(0,X_i−R) ≤ x_i ≤ U_i=min(256,X_i+R).

There is a feasible vector iff the greedy earliest-value propagation, starting at zero and replacing each coordinate with max(previous,L_i), never exceeds U_i. The full box is feasible iff both banks are feasible.

At every vertex of the ordered interval polytope each maximal equal-coordinate block is anchored at one member's lower or upper bound. Otherwise a small positive and negative perturbation of all coordinates of that block is feasible, contradicting extremality. The primary evaluator enumerates all feasible monotone coordinate assignments drawn from the clipped bounds; the independent evaluator explicitly partitions indices into consecutive equal-value blocks, assigning each block an anchored value. Both enumerate supersets that include every vertex, with every enumerated vector feasible.

Every affine form f(x_A,x_B)=c+u·x_A+v·x_B has exact minimum equal to c+min(u·x_A)+min(v·x_B) over the product of the feasible bank polytopes. Each minimum is attained at a vertex. The independent evaluator caches these exact local minima for the distinct coefficient vectors used by the candidate shift formulas. The primary uses the independent ambient-box lower bound f(X)−R||grad f||_1 and clamps lower bounds for run lengths at zero.

Write E_0,...,E_10 for alternating physical endpoints, which are affine in prefixes. For even i∈{0,2,4,6,8}, odd j∈{1,3,5,7,9}, and translation t, the term of cross-color overlap is

    max(0,min(E_(i+1)−E_i,E_(j+1)−E_j,E_(i+1)−E_j−t,E_(j+1)−E_i+t)).

This formula also holds for zero-length intervals. Sum over the 25 pairs to get overlap, since intervals within each color are interior-disjoint. The main verifiers try fifty candidate translations t=E_p−E_r with 0≤p≤9, 1≤r≤10, p+r odd. For each candidate, substitute its affine expression into the four arguments, lower bound those arguments by either exact bank affine minima or the ambient-box bound, then take the minimum, clip at zero and sum. If a sum reaches the target the shift certifies the entire feasible box. Trying a subset of translations is safe because only sufficient witnesses are required.

When direct testing fails, rank candidate shifts by their clipped center overlap, considering up to four with center score at least target. For a chosen shift keep pair terms with positive center score and sum their unclipped minima of four affine forms. This sum is concave and is bounded above by actual overlap for every feasible vector: dropping terms and omitting the nonnegative clipping can only weaken the bound. If the sum reaches the target at every Cartesian bank vertex pair, it reaches the target throughout the feasible product by concavity. Selection may use an infeasible center but acceptance never does. Thus every acceptance in either verifier is sound.

If neither test passes, split all eight axes into 256 closed children whose union is the parent box, and repeat through radius-one, half-radius and quarter-radius boxes. Any feasible quarter-radius box that has not passed is **not** counted as certified; its center is logged. Independently for both main verifiers, feed these logged centers to the corresponding fine-tail verifier. The fine code uses 1/64-length units (multiply the quarter-unit center by 16, root radius 16, endpoint 4096, target 1600), all 121 endpoint-aligned candidate shifts, and the same respective sound direct and vertex tests. Subdivide each uncertified box until it is accepted, discarded by exact feasibility, or reaches fine radius one. A complete proof requires absence of unresolved fine leaves and exact agreement between each main residual list and corresponding fine input.

The resulting proof checks arbitrary nonnegative gaps; in particular all profiles with shorter positive runs and all zero-degenerate cases are covered. The edge cases are not excluded by any implicit positive-gap assumption.

## Complete certificate census and audit

Both exact primary and independent replays enumerate the entire canonical lattice and agree on all 194 contiguous root tranches for representative, represented, fixed, inherited, and feasibility counts. Their certificate partitions need not agree because their sufficient tests differ.

| Disposition | Primary | Independent exact support |
|---|---:|---:|
| Canonical roots | 11,739,435 | 11,739,435 |
| Full centers represented | 23,474,025 | 23,474,025 |
| Fixed centers | 4,845 | 4,845 |
| Inherited minimum-two boxes | 122,760 | 122,760 |
| Infeasible roots | 0 | 0 |
| Direct root certificates | 8,928,613 | 9,163,067 |
| Coupled root certificates | 2,206,756 | 1,981,366 |
| Roots split | 481,306 | 472,242 |
| Center counterexamples | 0 | 0 |
| Radius-one children | 123,214,336 | 120,893,952 |
| Radius-one infeasible children | 0 | 0 |
| Radius-one residual children | 250,496 | 246,618 |
| Half-radius children | 64,126,976 | 63,134,208 |
| Half-radius infeasible children | 8,901,168 | 8,491,824 |
| Half-radius residual children | 3,190 | 3,165 |
| Quarter-radius children | 816,640 | 810,240 |
| Quarter-radius infeasible children | 139,200 | 135,680 |
| Quarter-radius residual children | 1 | 1 |
| Quarter boxes rechecked independently | 1 | 1 |
| Fine tree nodes | 257 | 257 |
| Fine tree empty | 0 | 0 |
| Fine tree direct | 256 | 256 |
| Fine tree couple | 0 | 0 |
| Fine tree split | 1 | 1 |
| Fine tree unresolved | 0 | 0 |

All quarter residuals are matched to fine-tail trees in each corresponding independent replay, and no unresolved leaf remains. Every root is therefore certified by the previous minimum-two theorem, the direct/coupled certificates, or a fully certified subdivision. All discarded subboxes have an exact infeasibility proof. The closed boxes cover the entire continuous domain by rounding and symmetry, proving the theorem.

Each main verifier was run in contiguous tranches; interruption was handled by retaining only exact complete prefix tranches and restarting at their next row. An independent audit checks full coverage and all subdivision identities, matches all root census tranches, and confirms every fine residual has exactly one complete attached tree.

- primary: main log SHA-256 `8e88ed0934abd09b65975160484db8edab060d00812d88a8d7109fe7eed20edb`; fine log SHA-256 `f213c0b9092e03015232b9b6f65e77f75bdf3a9c3a93873843048c24b2a6411d`.
- independent: main log SHA-256 `5891767a6b8267df7785873248aaccf3b77053f1ae913a8a7351e48e74db5f7a`; fine log SHA-256 `f213c0b9092e03015232b9b6f65e77f75bdf3a9c3a93873843048c24b2a6411d`.

## Reproduction

Save the five source files below, run:

```sh
g++ -O3 -std=c++17 full10_primary.cpp -o full10_primary
g++ -O3 -std=c++17 fine_primary.cpp -o fine_primary
./full10_primary 0 4845 25 > full10-primary.log
python3 audit_full10.py --extract primary | ./fine_primary > fine-primary.log
g++ -O3 -std=c++17 full10_independent.cpp -o full10_independent
g++ -O3 -std=c++17 fine_independent.cpp -o fine_independent
./full10_independent 0 4845 25 > full10-independent.log
python3 audit_full10.py --extract independent | ./fine_independent > fine-independent.log
python3 audit_full10.py --complete
```

The `--complete` audit is required; main executable exit alone is not completion. The reported classifications are the expected exact census.

### full10_primary.cpp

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
  // Extra valid lower bounds on each run length: feasible min0 => 0 units.
  int m=min4(std::max(0,e[i+1]-e[i]-R*q.w[0]),std::max(0,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=100)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 0,0,0,0. Then all y are
// nondecreasing and within [0,256]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-R);v.hi[i]=std::min(256,x[4*bank+i]+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=0;out.push_back(p);return;}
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
bool inherit(Bank const& b){return b[0]>=4&&b[4]>=4&&b[1]>=8&&b[2]>=8&&b[3]>=8;}
int main(int argc,char**argv){
 Bank q{};generate(0,64,q);assert(bank.size()==4845);shifts();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):4845,step=argc>3?std::atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=std::min(a+step,stop);Stats st;
  // Canonical pairs by comparing A with reverse B in lexicographic bank order.
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=bank[i];auto&r=bank[j];Q y{};int cum=0;for(int k=0;k<4;k++)y[k]=4*(cum+=r.lengths[4-k]);X x={p.x[0],p.x[1],p.x[2],p.x[3],y[0],y[1],y[2],y[3]};
   st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(inherit(p.lengths)&&inherit(r.lengths)){st.inherited++;continue;} int z=test(x,8);if(z<0){st.rootempty++;continue;}
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int m=fullscore(ends(x));st.minimum=std::min(st.minimum,m);
    if(m<100){st.below++;std::cout<<"CENTER_BELOW "<<m<<" ";for(int w:x)std::cout<<w<<",";std::cout<<std::endl;}
    else refine(x,4,0,st);
   }
  }
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<std::endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below)return 1;
 }
}


```

### full10_independent.cpp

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
 if(i==4){Q x=cur;for(int j=0;j<4;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=256;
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
 for(int j=0;j<4;j++){lo[j]=max(0,q[j]-R);hi[j]=min(256,q[j]+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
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
bool inherit(B const& b){return b[0]>=4&&b[4]>=4&&b[1]>=8&&b[2]>=8&&b[3]>=8;}
int main(int argc,char**argv){
 setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):4845,step=argc>3?atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=P[i];auto&q=P[j];Q x=p.x,y;int c=0;for(int k=0;k<4;k++)y[k]=4*(c+=q.gaps[4-k]);st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(inherit(p.gaps)&&inherit(q.gaps)){st.inherited++;continue;}
   int z=test(x,y,8);
   if(z<0)st.rootempty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(x,y,4,0,st);}
  }
  cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*st.split&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
 }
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
using std::array;using std::vector;
using Bank=array<int,5>;using X=array<int,8>;using E=array<int,11>;using Q=array<int,4>;
struct Profile{Bank lengths;Q x;};
vector<Profile> bank;
void generate(int n,int remain,Bank& q){
 if(n==4){if(remain<0||remain>64||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=0;k<=64;k+=4){if(remain-k<0)break;q[n]=k;generate(n+1,remain-k,q);}
}
E ends(X const&x){
 auto[a,b,c,d,e,f,g,h]=x;return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+h,4096+h,8192};
}
constexpr int mask[11]={0,1,17,18,34,36,68,72,136,128,0};
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;array<Pair,25> pairs;};
vector<Shift> sh;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<8;k++)n+=std::abs((mask[a]>>k&1)-(mask[b]>>k&1)+h*((mask[p]>>k&1)-(mask[r]>>k&1)));return n;}
void shifts(){for(int p=0;p<=10;p++)for(int r=0;r<=10;r++){Shift t;t.p=p;t.r=r;int k=0;
 for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)t.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
 assert(k==25);sh.push_back(t);}assert(sh.size()==121);}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){
 for(auto&s:sh){int t=e[s.p]-e[s.r],sum=0;for(auto&q:s.pairs){int i=q.i,j=q.j;
  // Extra valid lower bounds on each run length: feasible min0 => 0 units.
  int m=min4(std::max(0,e[i+1]-e[i]-R*q.w[0]),std::max(0,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=1600)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 0,0,0,0. Then all y are
// nondecreasing and within [0,4096]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-R);v.hi[i]=std::min(4096,x[4*bank+i]+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=0;out.push_back(p);return;}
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
 for(int k=0;k<121;k++){auto&s=sh[k];int t=e[s.p]-e[s.r],z=0;uint32_t mask=0;for(int j=0;j<25;j++){auto&q=s.pairs[j];int u=raw(e,t,q.i,q.j);if(u>0){z+=u;mask|=1u<<j;}}if(z>=1600)c.push_back({z,k,mask});}
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.score>b.score||(a.score==b.score&&a.k<b.k);});
 if(c.empty())return 0;
 auto u=vertices(a),v=vertices(b);assert(!u.empty()&&!v.empty());
 for(size_t k=0;k<c.size()&&k<4;k++){auto&z=c[k];auto&s=sh[z.k];bool ok=true;
  for(auto&p:u){for(auto&q:v){X Y={p[0],p[1],p[2],p[3],q[0],q[1],q[2],q[3]};E e2=ends(Y);int t=e2[s.p]-e2[s.r],sum=0;
    for(int j=0;j<25;j++)if(z.mask>>j&1){auto&r=s.pairs[j];sum+=raw(e2,t,r.i,r.j);}if(sum<1600){ok=false;break;}}
    if(!ok)break;
  }if(ok)return 2;
 }return 0;
}
int fullscore(E const&e){int m=0;for(int a:e)for(int b:e){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=std::max(0,raw(e,a-b,i,j));m=std::max(z,m);}return m;}

struct TailStats{uint64_t nodes=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
int checkTail(X const&x,int R){return test(x,R);}
void walk(X const&x,int R,TailStats& st){
 st.nodes++;
 int z=checkTail(x,R);if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.couple++;return;}
 if(R==1){st.unresolved++;std::cout<<"FINE_UNRESOLVED ";for(int a:x)std::cout<<a<<",";std::cout<<std::endl;return;}
 st.split++;int r=R/2;
 for(int m=0;m<256;m++){X y=x;for(int j=0;j<8;j++)y[j]+=(m>>j&1)?r:-r;walk(y,r,st);}
}
int main(){
 shifts();
 X x{};uint64_t n=0;
 while(std::cin>>x[0]){
  for(int j=1;j<8;j++){if(!(std::cin>>x[j]))return 3;}
  X y=x;for(int j=0;j<8;j++)y[j]*=16;
  TailStats st;walk(y,16,st);n++;
  assert(st.nodes==1+256*st.split&&st.nodes==st.empty+st.direct+st.couple+st.split+st.unresolved);
  std::cout<<"{\"quarter_index\":"<<n<<",\"center\":[";
  for(int j=0;j<8;j++){if(j)std::cout<<",";std::cout<<x[j];}
  std::cout<<"],\"nodes\":"<<st.nodes<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"unresolved\":"<<st.unresolved<<"}"<<std::endl;
 }
}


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
using Q=array<int,4>;using B=array<int,5>;using X=array<int,8>;using E=array<int,11>;
struct Profile{B gaps;Q x;int lo;};
vector<Profile>P;
struct Local{vector<Q> verts;vector<int> mn;};
vector<Q>C;
map<Q,int> idx;
struct Form{int a,b,h,ia,ib,k;};
using Term=array<Form,4>;
struct Shift{int p,r;array<Term,25>terms;};
vector<Shift>S;
constexpr int masks[11]={0,1,17,18,34,36,68,72,136,128,0};
constexpr int cons[11]={0,0,0,0,0,0,0,0,0,4096,8192};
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
 for(int p=0;p<=10;p++)for(int r=0;r<=10;r++){Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};
  S.push_back(s);
 }assert(S.size()==121);cerr<<"coefficient bank "<<C.size()<<endl;
}
// Independent vertex enumeration: partition indices into consecutive blocks of
// equal values and anchor each block to an actual clipped coordinate bound.
void blockverts(int i,int prev,Q const&lo,Q const&hi,Q& cur,vector<Q>& out){
 if(i==4){Q x=cur;for(int j=0;j<4;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=4096;
 for(int j=i;j<4;j++){
  l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;
  // Valid shared anchor can be a clipped lower or upper bound of any member.
  int z[8],n=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[n++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[n++]=hi[k];}
  sort(z,z+n);n=unique(z,z+n)-z;
  for(int k=0;k<n;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=-128&&a<=4224);z=(z<<13)|(a+128);}return z;}
unordered_map<uint64_t,unique_ptr<Local>> cache;
constexpr size_t MAXCACHE=120000;
unique_ptr<Local> calc(Q const& q,int R){
 auto v=make_unique<Local>();Q lo{},hi{},u{};int prev=0;
 for(int j=0;j<4;j++){lo[j]=max(0,q[j]-R);hi[j]=min(4096,q[j]+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,lo,hi,u,v->verts);
 sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());
 assert(!v->verts.empty());
 v->mn.resize(C.size());
 for(size_t i=0;i<C.size();i++){int m=100000;for(auto &w:v->verts){int z=0;for(int j=0;j<4;j++)z+=C[i][j]*w[j];m=min(m,z);}assert(m>=-100000&&m<=100000);v->mn[i]=m;}
 return v;
}
Local const& get(Q const&q,int R){
 auto k=key(q,R);auto it=cache.find(k);if(it!=cache.end())return *it->second;
 return *cache.emplace(k,calc(q,R)).first->second;
}
E endpoints(Q const&a,Q const&b){return {0,a[0],a[0]+b[0],a[1]+b[0],a[1]+b[1],a[2]+b[1],a[2]+b[2],a[3]+b[2],a[3]+b[3],4096+b[3],8192};}
int raw(E const&e,int t,Term const& q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int exactscore(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int test(Q const&a,Q const&b,int R){
 if(cache.size()>MAXCACHE)cache.clear(); // both local references obtained after clearing
 auto&A=get(a,R);if(A.verts.empty())return -1;auto&B=get(b,R);if(B.verts.empty())return -1;
 // Exact minima of each affine argument on product feasible polytope.
 // This uses independence of the ordered-prefix banks, not ambient-box bounds.
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=1600)return 1;}}
 E e=endpoints(a,b);
 struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<121;k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<25;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=1600)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t k=0;k<rr.size()&&k<4;k++){const auto& rk=rr[k];const auto&s=S[rk.k];bool ok=true;
  for(const auto&x:A.verts){for(const auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<25;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<1600){ok=false;break;}}if(!ok)break;}if(ok)return 2;
 }
 return 0;
}

struct TailStats{uint64_t nodes=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
int checkTail(X const&x,int R){Q a={x[0],x[1],x[2],x[3]},b={x[4],x[5],x[6],x[7]};return test(a,b,R);}
void walk(X const&x,int R,TailStats& st){
 st.nodes++;
 int z=checkTail(x,R);if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.couple++;return;}
 if(R==1){st.unresolved++;std::cout<<"FINE_UNRESOLVED ";for(int a:x)std::cout<<a<<",";std::cout<<std::endl;return;}
 st.split++;int r=R/2;
 for(int m=0;m<256;m++){X y=x;for(int j=0;j<8;j++)y[j]+=(m>>j&1)?r:-r;walk(y,r,st);}
}
int main(){
 setup();
 X x{};uint64_t n=0;
 while(std::cin>>x[0]){
  for(int j=1;j<8;j++){if(!(std::cin>>x[j]))return 3;}
  X y=x;for(int j=0;j<8;j++)y[j]*=16;
  TailStats st;walk(y,16,st);n++;
  assert(st.nodes==1+256*st.split&&st.nodes==st.empty+st.direct+st.couple+st.split+st.unresolved);
  std::cout<<"{\"quarter_index\":"<<n<<",\"center\":[";
  for(int j=0;j<8;j++){if(j)std::cout<<",";std::cout<<x[j];}
  std::cout<<"],\"nodes\":"<<st.nodes<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"unresolved\":"<<st.unresolved<<"}"<<std::endl;
 }
}


```

### audit_full10.py

```python
"""Verify full10 main tranches and finer residual logs. Partial mode permits active runs."""
import argparse,collections,hashlib,json,re
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--complete',action='store_true')
p.add_argument('--extract',choices=['primary','independent'])
p.add_argument('--skip',type=int,default=0)
a=p.parse_args()
names=['primary','independent']
def parse_main(name):
    f=Path('full10-'+name+'.log')
    rows=[];res=[];pending=[]
    for line in f.read_text().splitlines():
        if line.startswith('UNRESOLVED R=1 X='):
            q=line.split('X=',1)[1]
            if not q.endswith(','):
                assert not a.complete
                break
            v=list(map(int,q.rstrip(',').split(',')));assert len(v)==8
            pending.append(v)
        elif line.startswith('{'):
            try:r=json.loads(line)
            except json.JSONDecodeError:
                assert not a.complete;break
            assert len(pending)==r['childres'][2]
            rows.append(r);res.extend(pending);pending=[]
        elif line:
            assert not line.startswith('CENTER_BELOW'),line
            assert not a.complete,line
    if a.complete:assert not pending
    n=0;t=collections.Counter();ch=[0]*3;em=[0]*3;re=[0]*3
    for r in rows:
        x,y=r['range'];assert x==n and y==min(x+25,4845);n=y
        assert r['canon']==sum(4845-k for k in range(x,y))
        assert r['fixed']==y-x and r['full']==2*r['canon']-r['fixed']
        assert r['canon']==sum(r[k] for k in ('inherited','rootempty','direct','couple','split'))
        assert r['below']==0 and r['rootempty']==0
        assert r['child'][0]==256*r['split'] and r['child'][1]==256*r['childres'][0] and r['child'][2]==256*r['childres'][1]
        for k,z in [('child',ch),('empty',em),('childres',re)]:
            for i,v in enumerate(r[k]):z[i]+=v
        t.update({k:r[k] for k in ('canon','full','fixed','inherited','rootempty','direct','couple','split','below')})
    assert sum(1 for _ in res)==re[2]
    if a.complete:
        assert n==4845 and (t['canon'],t['full'],t['fixed'],t['inherited'])==(11739435,23474025,4845,122760)
    return f,rows,res,{'rows':n,'tranches':len(rows),'total':dict(t),'children':ch,'empty':em,'residual':re}
if a.extract:
    _,_,res,_=parse_main(a.extract)
    assert 0<=a.skip<=len(res)
    for x in res[a.skip:]: print(*x)
    raise SystemExit
logs=[parse_main(n) for n in names]
for x,y in zip(logs[0][1],logs[1][1]):
    assert all(x[k]==y[k] for k in ('range','canon','full','fixed','inherited','rootempty'))
out={}
for n,(f,rows,res,s) in zip(names,logs):
    s['quarter_boxes']=len(res)
    tail=Path('fine-'+n+'.log')
    t=collections.Counter();ix=0
    if tail.exists():
        for l in tail.read_text().splitlines():
            if not l.startswith('{'):
                assert not l.startswith('FINE_UNRESOLVED'),l
                if a.complete:raise ValueError(l)
                continue
            try:r=json.loads(l)
            except json.JSONDecodeError:
                assert not a.complete;break
            assert ix<len(res) and r['center']==res[ix]
            ix+=1
            assert r['quarter_index']==ix
            assert r['nodes']==1+256*r['split']
            assert r['nodes']==sum(r[k] for k in ('empty','direct','couple','split','unresolved'))
            assert r['unresolved']==0
            t.update({k:r[k] for k in ('nodes','empty','direct','couple','split','unresolved')})
    s['fine_confirmed']=ix;s['fine_totals']=dict(t)
    if a.complete:
        assert ix==len(res)
        s['main_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
        s['fine_sha256']=hashlib.sha256(tail.read_bytes()).hexdigest()
    out[n]=s
out['matching_tranches']=min(len(r[1]) for r in logs)
out['complete']=all(s['rows']==4845 and s['quarter_boxes']==s['fine_confirmed'] for s in (out['primary'],out['independent']))
if a.complete:assert out['complete']
print(json.dumps(out,indent=2))

```
