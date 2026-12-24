# Continuous ten-run overlap bound with every run length at least four

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into ten alternating interval runs, each color having measure 64, and each run of real length at least four. Then the maximum of |A∩(B+t)| over real translations t is at least 25. Equivalently the maximum normalized by the measure of either color is at least 25/64 = 0.390625. The upper bound on each length is automatic: the other four same-color runs total at least 16, hence every run has length at most 48. The [previous full at-most-nine-run theorem](nine-run-overlap-full-continuous.md) is a separate result. Ten-run profiles with shorter runs and unrestricted Erdős #36 remain open.

## Exact continuous reduction and symmetry

After exchanging colors if needed, A occupies the first run and B the last. Each color has five run lengths summing to 64. Parameterize by four internal within-color cumulative prefixes from each bank, an eight-coordinate vector. Feasibility places each adjacent prefix gap, including the gaps adjoining fixed endpoints 0 and 64, at least four.

Round each prefix to the nearest multiple of four using a common monotone tie rule that commutes with translation by four. The endpoint prefixes remain fixed, each coordinate error is at most two, and the minimum-gap condition is preserved since rounding is monotone and equivariant under addition by four. Thus every feasible real profile lies in a closed radius-two box about a lattice center whose ten lengths are positive multiples of four.

Dividing each bank's lengths by four gives a positive composition of 16 into five parts, so there are binomial(15,4)=1,365 banks on each side. The full lattice has 1,863,225 centers.

Reflection of the physical interval followed by a color exchange maps the ordered bank pair (A-bank,B-bank) to (reverse(B-bank),reverse(A-bank)). It preserves the maximum shifted overlap: reflection negates the translation, and exchanging the two colors also preserves the maximum since |B∩(A+t)|=|A∩(B−t)|. The transformation on prefix coordinates is a permutation with sign changes and additive constants (reverse prefixes are 64 minus the corresponding original prefixes), hence takes each radius-two box to the reflected/exchanged box of its transformed center, preserving the feasible subset. Its lattice orbit is fixed exactly when the first bank equals the reverse of the second. There are 1,365 fixed centers and every other orbit has size two, so exactly 932,295 representatives suffice. For lexicographically sorted banks, take the representative whenever the first bank's index is at most the index of the reversed second bank. The two programs independently enumerate this same triangular representative set.

## Exact overlap certificates

Let E_0,...,E_10 denote the eleven alternating physical interval endpoints, affine in the eight bank prefixes. For each tested shift t=E_p−E_r with 0≤p≤9, 1≤r≤10 and p+r odd, use the twenty-five opposite-color pairs. The fifty indexed candidates suffice as witnesses; no claim of exhaustiveness is required. For even i=0,2,...,8 and odd j=1,3,...,9, the translated pair overlap is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

The identity subtracts the greater left endpoint from the lesser right endpoint, then clips below at zero. The twenty-five pair overlaps sum to |A∩(B+t)| since intervals of each color have disjoint interiors.

In a box with center X and radius R, every affine form f(Y) has lower bound f(X)−R||grad f||_1. Applying this to all four arguments of each intersection minimum, clipping at zero, and summing gives a uniform sufficient lower bound for a shift.

If this direct test fails at all fifty shifts, rank them by overlap at the box center and consider up to four with center value at least 25. For each keep the pair terms with strictly positive center overlap. The sum of the selected **unclipped minima** is concave as a function of the prefix coordinates, and on feasible points it is bounded above by the true overlap because discarded terms are nonnegative and clipping only increases a raw minimum. For the primary verifier, evaluate the selected sum at all 256 corners of the eight-dimensional box; any point of that box is a convex combination of those corners. If every corner has value at least 25, the candidate certifies the entire feasible box even if some corners are infeasible.

When neither test passes, bisect all eight coordinates and test the 256 closed children that cover the parent. Repeat at radius one, half, and quarter. A child with no feasible profile may be discarded exactly: propagate each bank's earliest possible prefixes from zero, forcing each gap at least four and each coordinate to remain in its box interval; reject only when a propagated prefix exceeds its upper bound or the last prefix cannot leave four units before 64. Greedy earliest-prefix propagation is necessary and sufficient because no later prefix can be smaller than the earliest permitted predecessor plus four, whereas choosing those earliest prefixes constructs a feasible bank whenever the final condition passes. Bank feasibility is independent across colors.

All computations use quarter-length units (box radii 8,4,2,1 and score threshold 100). The first verifier uses endpoint coefficients derived from the number of completed runs of each color.

## Independent feasible-vertex certificate

The independent evaluator uses direct endpoint formulas and explicit endpoint masks, independently enumerates banks by recursive compositions, and replaces the full-box coupled test by exact feasible-polytope vertex testing. It also strengthens the direct lower bounds for the two run-length arguments using their known feasible minimum of four.

For a bank of four internal prefixes x_1,...,x_4 in quarter units, define y_i=x_i−16i. Its feasible constraints become

```
0 ≤ y_1 ≤ y_2 ≤ y_3 ≤ y_4 ≤ 176,
clip_lo_i ≤ y_i ≤ clip_hi_i,
```

where clip_lo_i=max(0,X_i−16i−R) and clip_hi_i=min(176,X_i−16i+R). These are ordered intervals with individual lower and upper bounds. The upper 176 comes from 256−5×16, leaving the final minimum gap. Feasibility can again be checked by the greedy earliest-value propagation.

Every vertex of this ordered-interval polytope assigns each maximal block of equal y values a value equal to a bound of at least one coordinate in that block. Otherwise all coordinates of that block can be increased or decreased slightly together, preserving their bounds and order with the two neighboring blocks. Such a point is a midpoint of distinct feasible points and is not a vertex. Therefore every vertex is among the monotone assignments obtained by enumerating the clipped lower and upper bound values and keeping assignments satisfying each coordinate's interval. Extra feasible assignments do not weaken correctness. Taking the Cartesian product of the two banks' feasible assignments includes all vertices of the feasible eight-coordinate polytope. Since the selected unclipped sum is concave, its minimum on that compact polytope is bounded below by the minimum on its vertices; the finite enumeration suffices. Thus the independent implementation tests only this feasible vertex superset, rather than all infeasible corners of the ambient cube.

This is a distinct and reusable exact certificate. Its tighter feasible-domain bounds reduce the number of subdivisions without changing the statement being certified. It does not presume that the primary and secondary partition counts must be identical.

## Complete replicated census

Both implementations cover all 932,295 reflection/exchange representatives, in the same 55 contiguous first-bank index tranches covering indices 0 through 1,364. Each tranche has the same exact number of representatives, fixed centers and represented full centers. Both evaluators return zero uncovered feasible boxes. Their dispositions differ because the second exact certificate tests a smaller feasible region.

| Disposition | Primary ambient-box certificate | Independent feasible-vertex certificate |
|---|---:|---:|
| Canonical centers | 932,295 | 932,295 |
| Full centers represented | 1,863,225 | 1,863,225 |
| Fixed centers | 1,365 | 1,365 |
| Direct certificates | 388,237 | 415,771 |
| Coupled certificates | 395,318 | 441,962 |
| Split radius-two centers | 148,740 | 74,562 |
| Radius-one children | 38,077,440 | 19,087,872 |
| Infeasible radius-one children | 0 | 0 |
| Radius-one residuals | 48,748 | 10,797 |
| Half-radius children | 12,479,488 | 2,764,032 |
| Infeasible half-radius children | 6,912,744 | 925,104 |
| Half-radius residuals | 30 | 1 |
| Quarter-radius children | 7,680 | 256 |
| Infeasible quarter-radius children | 5,296 | 128 |
| Unresolved feasible quarter-radius children | 0 | 0 |

The aggregate census verifies all canonical profiles and their reflected partners; the dyadic boxes cover the continuous domain, not just the lattice points. The minimum-four ten-run theorem follows.

### Separate near-boundary observation using the nine-run theorem

If a ten-run balanced profile has a shortest run of length ℓ, recolor that run as its opposite color, reducing the run count by at least one. Restore balance by recoloring a segment of length ℓ at the edge of an excess-color run adjacent to a depleted-color run, extending the depleted run. A run of the excess color long enough exists: the excess color has total measure 64+ℓ and at most five runs, and its longest run is at least (64+ℓ)/5 > ℓ because ℓ≤64/5. This operation does not increase the number of runs. The resulting balanced profile has at most nine runs, so the [full nine-run theorem](nine-run-overlap-full-continuous.md) guarantees overlap ≥25. For any fixed shift, transferring back can lose at most 2ℓ of overlap, since the recoloring and restoration change each color by an addition and a removal of measure ℓ, and previously counted points are lost only by removal from one of the two intersecting sets. Consequently the original overlap is at least 25−2ℓ. In particular, for ℓ≤0.31964064 the normalized lower bound is at least 0.38063623. This is a different, weaker boundary-strip threshold, not a proof of the 25/64 ten-run theorem for small gaps.

## Reproduce

Save the two exact C++17 verifiers and the audit below as the indicated filenames. Run:

```sh
g++ -O3 -std=c++17 ten_min4_primary.cpp -o ten_min4_primary
g++ -O3 -std=c++17 ten_min4_independent.cpp -o ten_min4_independent
./ten_min4_primary 0 1365 25 > ten-min4-primary.log
./ten_min4_independent 0 1365 25 > ten-min4-independent.log
python3 audit_ten_min4.py
```

The executables stop with nonzero status on an unresolved quarter-radius child (or on a split-center profile whose exact center maximum is below 25). The audit matches the center partitions across the two implementations, verifies all expected counts, and checks all 55 contiguous tranches. The differing subdivision partitions are intentional. SHA-256 of primary log: `6ce8a83242a8c08b9951ade8d21f73d3a12374e9d5b6bea3fcf20d21e1449022`; independent log: `0923e0b26feac3b1568b5353f5fc53beb725d862e8453e4ca3ae4f64f3196ad2`.

### Primary verifier (ten_min4_primary.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
// Ten alternating slots, 5 per color; quarter units, min gap 16.
using Bank=array<int,5>; using X=array<int,8>;using E=array<int,11>;
struct Profile{Bank a;array<int,4> x;int lo,hi,rev;};
vector<Profile> banks;
int W[11][8]{},K[11]{};
struct F{int a,b,s,w;};using Term=array<F,4>;struct SH{int p,r;array<Term,25> ts;};
vector<SH>S;
void setup(){
 for(int a=4;a<=48;a+=4)for(int b=4;b<=48;b+=4)for(int c=4;c<=48;c+=4)for(int d=4;d<=48;d+=4){
  int e=64-a-b-c-d;if(e<4||e>48)continue;Bank q={a,b,c,d,e};banks.push_back({q,{4*a,4*(a+b),4*(a+b+c),4*(64-e)},*min_element(q.begin(),q.end()),*max_element(q.begin(),q.end()),-1});
 }
 assert(banks.size()==1365);map<Bank,int> lookup;for(int i=0;i<(int)banks.size();i++)lookup[banks[i].a]=i;
 for(auto &p:banks){Bank r=p.a;reverse(r.begin(),r.end());p.rev=lookup.at(r);}
 for(int i=0;i<(int)banks.size();i++)assert(banks[banks[i].rev].rev==i);
 for(int i=0;i<=10;i++){int a=(i+1)/2,b=i/2;if(a==5)K[i]+=256;else if(a)W[i][a-1]=1;if(b==5)K[i]+=256;else if(b)W[i][b+3]=1;}
 for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)%2==1){SH s;s.p=p;s.r=r;int u=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2){
   Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
   for(auto &f:t)for(int l=0;l<8;l++)f.w+=abs(W[f.a][l]-W[f.b][l]+f.s*(W[p][l]-W[r][l]));s.ts[u++]=t;
  }S.push_back(s);
 }assert(S.size()==50);
}
E endpoints(X const& x){E e{};for(int i=0;i<11;i++){e[i]=K[i];for(int l=0;l<8;l++)e[i]+=W[i][l]*x[l];}return e;}
bool feasible(X const& x,int R){
 for(int b=0;b<2;b++){int prev=0;for(int j=0;j<4;j++){int k=4*b+j;prev=max(x[k]-R,prev+16);if(prev>x[k]+R)return false;}if(prev+16>256)return false;}return true;
}
int score(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int exhaustive(E const&e){int m=0;for(int p=0;p<=10;p++)for(int r=0;r<=10;r++)m=max(m,score(e,e[p]-e[r]));return m;}
int certify(X const&x,int R){
 E e=endpoints(x);
 for(auto &s:S){int sum=0,t=e[s.p]-e[s.r];for(auto &z:s.ts){int m=100000;for(F f:z){m=min(m,e[f.a]-e[f.b]+f.s*t-R*f.w);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100)return 1;}}
 struct Rk{int z,k;uint32_t m;};vector<Rk>rr;
 for(int k=0;k<50;k++){auto&s=S[k];int t=e[s.p]-e[s.r],sum=0;uint32_t m=0;for(int u=0;u<25;u++){int v=100000;for(F f:s.ts[u])v=min(v,e[f.a]-e[f.b]+f.s*t);if(v>0){m|=1u<<u;sum+=v;}}if(sum>=100)rr.push_back({sum,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(int k=0;k<min(4,(int)rr.size());k++){auto rk=rr[k];auto&s=S[rk.k];bool ok=true;for(int m=0;m<256;m++){X y=x;for(int j=0;j<8;j++)y[j]+=((m>>j)&1)?R:-R;E a=endpoints(y);int t=a[s.p]-a[s.r],sum=0;for(int u=0;u<25;u++)if(rk.m>>u&1){int v=100000;for(F f:s.ts[u])v=min(v,a[f.a]-a[f.b]+f.s*t);sum+=v;}if(sum<100){ok=false;break;}}if(ok)return 2;}
 return 0;
}
struct Stats{uint64_t canon=0,full=0,fixed=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const& x,int R,int depth,Stats&st){
 assert(depth<3);for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=((m>>k)&1)?R:-R;st.child[depth]++;if(!feasible(y,R)){st.empty[depth]++;continue;}if(certify(y,R))continue;st.childres[depth]++;if(depth<2)refine(y,R/2,depth+1,st);else{cout<<"UNRESOLVED R="<<R<<" X=";for(int a:y)cout<<a<<",";cout<<endl;}}}
int main(int argc,char**argv){
 setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1365,step=argc>3?atoi(argv[3]):25;assert(start>=0&&start<stop&&stop<=1365);
 for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;
  for(int i=a;i<b;i++)for(int j=0;j<1365;j++){
   if(i>banks[j].rev)continue;st.canon++;bool fixed=i==banks[j].rev;st.fixed+=fixed;st.full+=fixed?1:2;auto&p=banks[i];auto&q=banks[j];X x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2],q.x[3]};
   int z=certify(x,8);
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int exact=exhaustive(endpoints(x));st.minimum=min(st.minimum,exact);
    if(exact<100){st.below++;cout<<"CENTER_BELOW score="<<exact<<" A=";for(int t:p.a)cout<<t<<",";cout<<" B=";for(int t:q.a)cout<<t<<",";cout<<endl;continue;}
    refine(x,4,0,st);
   }
  }
  cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<endl;
  assert(st.canon==st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below||st.childres[2])return 1;
 }
}
```

### Independent verifier (ten_min4_independent.cpp)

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
 if(n==4){if(remain<4||remain>48||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=4;k<=48;k+=4){if(remain-k<4*(4-n))break;q[n]=k;generate(n+1,remain-k,q);}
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
  // Extra valid lower bounds on each run length: feasible min4 => 16 units.
  int m=min4(std::max(16,e[i+1]-e[i]-R*q.w[0]),std::max(16,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=100)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 16,32,48,64. Then all y are
// nondecreasing and within [0,176]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-16*(i+1)-R);v.hi[i]=std::min(176,x[4*bank+i]-16*(i+1)+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=16*(j+1);out.push_back(p);return;}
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
struct Stats{uint64_t canon=0,full=0,fixed=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const&x,int R,int d,Stats&st){
 for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.empty[d]++;else if(z==0){st.childres[d]++;if(d<2)refine(y,R/2,d+1,st);else{std::cout<<"UNRESOLVED R="<<R<<" X=";for(int j:y)std::cout<<j<<",";std::cout<<std::endl;}}}
}
int main(int argc,char**argv){
 Bank q{};generate(0,64,q);assert(bank.size()==1365);shifts();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):1365,step=argc>3?std::atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=std::min(a+step,stop);Stats st;
  // Canonical pairs by comparing A with reverse B in lexicographic bank order.
  for(int i=a;i<b;i++)for(int j=i;j<1365;j++){
   auto&p=bank[i];auto&r=bank[j];Q y{};int cum=0;for(int k=0;k<4;k++)y[k]=4*(cum+=r.lengths[4-k]);X x={p.x[0],p.x[1],p.x[2],p.x[3],y[0],y[1],y[2],y[3]};
   st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   int z=test(x,8);assert(z>=0);
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int m=fullscore(ends(x));st.minimum=std::min(st.minimum,m);
    if(m<100){st.below++;std::cout<<"CENTER_BELOW "<<m<<" ";for(int w:x)std::cout<<w<<",";std::cout<<std::endl;}
    else refine(x,4,0,st);
   }
  }
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<std::endl;
  assert(st.canon==st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below||st.childres[2])return 1;
 }
}
```

### Census audit (audit_ten_min4.py)

```python
"""Reconcile two independent exact certifications; methods have distinct partitions."""
import json, sys, hashlib
from pathlib import Path
from collections import Counter
files=[Path(sys.argv[1] if len(sys.argv)>1 else 'ten-min4-primary.log'),Path(sys.argv[2] if len(sys.argv)>2 else 'ten-min4-independent.log')]
logs=[[json.loads(l) for l in p.read_text().splitlines()] for p in files]
assert len(logs[0])==len(logs[1])==55
alltot=[]
for r in logs:
    n=0;t=Counter();ch=[0]*3;em=[0]*3;re=[0]*3
    for a in r:
        i,j=a['range'];assert i==n and j==min(i+25,1365);n=j
        assert a['canon']==sum(1365-k for k in range(i,j))
        assert a['fixed']==j-i and a['full']==2*a['canon']-a['fixed']
        assert a['canon']==a['direct']+a['couple']+a['split'] and a['below']==0
        assert a['child'][0]==256*a['split'] and a['child'][1]==256*a['childres'][0] and a['child'][2]==256*a['childres'][1] and a['childres'][2]==0
        for k,z in [('child',ch),('empty',em),('childres',re)]:
            for h,v in enumerate(a[k]):z[h]+=v
        t.update({k:v for k,v in a.items() if k in ('canon','full','fixed','direct','couple','split','below')})
    assert (n,t['canon'],t['full'],t['fixed'],t['below'],re[2])==(1365,932295,1863225,1365,0,0)
    alltot.append({'totals':dict(t),'children':ch,'empty':em,'residual':re})
    print(alltot[-1])
for a,b in zip(*logs):
    assert all(a[k]==b[k] for k in ('range','canon','full','fixed'))
expected=[
    ({'direct':388237,'couple':395318,'split':148740},[38077440,12479488,7680],[0,6912744,5296],[48748,30,0]),
    ({'direct':415771,'couple':441962,'split':74562},[19087872,2764032,256],[0,925104,128],[10797,1,0])
]
for t,(counts,ch,em,re) in zip(alltot,expected):
    assert all(t['totals'][k]==v for k,v in counts.items())
    assert t['children']==ch and t['empty']==em and t['residual']==re
for p in files:print(p,hashlib.sha256(p.read_bytes()).hexdigest())
```
