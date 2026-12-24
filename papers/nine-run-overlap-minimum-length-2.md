# Continuous nine-run overlap theorem for every profile of minimum run length two and every positive-even center box

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with every real run length at least two, the maximum cross-color overlap under a real translation of one color is at least 25 (25/64 normalized by the length of each color class). Unrestricted Erdős #36 remains open.

## Proof

Use the [minimum length four theorem](nine-run-overlap-minimum-length-4.md) and the independently replayed [2–38 theorem](nine-run-overlap-bound-2-to-38.md). They are the prerequisites for the inherited boxes, not results being proved again here.

Assume, after swapping colors if necessary, that the first and last runs are in the first color. The five run lengths of the first color sum to 64, and the four of the second color sum to 64. Since each bank sums to 64, the five-run bank has maximum gap 56 and the four-run bank maximum gap 58. Thus the lower bound two automatically implies lengths in [2,58]. Let the seven internal cumulative prefixes within the two banks be the coordinates. Round each internal prefix to the nearest even integer with a common monotone tie rule (e.g., ties upward), fixing the bank endpoints 0 and 64. Rounding commutes with translations by even integers. Therefore consecutive prefixes with difference in [2,58] have a rounded difference in the same interval: monotonicity applied to the preceding prefix plus 2 or 58 gives the respective bound. Every real feasible profile is covered by a closed radius-one box centered at one of the rounded profiles. Enumeration yields 31,465 five-run banks and 4,495 four-run banks, hence 141,435,175 centers.

Both actual and center profiles have bank sums 64. The difference between any actual run length and its center run length is at most 2 (at most 1 for a gap adjoining a fixed bank endpoint). Hence a box inherits the prior minimum-four theorem if the center minimum is at least 6, or inherits the cap-38 theorem if the center maximum is at most 36, on the feasible subset of the present domain. These two inheritance conditions are applied uniformly; previously closed interior boxes are counted but not certified again.

For the other boxes let E_i, i=0,...,9, be the alternating interval endpoints, affine in the seven bank prefixes. Candidate translations are t=E_p-E_r, where 0<=p<=9, 1<=r<=8 and p+r is odd. Exactly forty indexed candidates are used; no exhaustiveness assertion is required. For even i=0,2,...,8 and odd j=1,3,...,7, the translated interval intersection length is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

This follows by subtracting the greater left endpoint from the lesser right endpoint and taking the positive part. Summing the twenty intersections counts the cross-color overlap because intervals of each color have disjoint interiors.

An affine form f throughout a box centered at X with radius R satisfies f(Y)>=f(X)-R||grad f||_1. Each candidate shift depends affinely on the prefixes; applying this bound to each of the four affine arguments of each intersection, then summing positive parts of the minima, gives a uniform lower bound for that candidate.

If the direct test fails, rank candidate shifts by actual overlap at the center and take the best four with center value at least 25. At each of these candidates, select the interval pairs with strictly positive center overlap. The sum of the selected **unclipped** four-way affine minima is concave as a function of the prefixes, and pointwise no greater than the true overlap (because discarded terms are nonnegative and clipping is upward). Every point in the cube is a convex combination of its 128 corners; thus a minimum of at least 25 among all those corner evaluations proves the candidate uniformly, including the feasible subset of a box with some infeasible corners. If this coupled test also fails, split each of the seven coordinates into two closed half-radius intervals, yielding 128 children covering the parent. Both evaluators implement a further quarter-radius split, but none is needed in this replay.

The exact arithmetic uses quarter-length units: integer endpoint coordinates, radii 4, 2 and 1, and the threshold 100. These certificates and the exhaustive box census establish the continuous bound.

## Two implementation replays

The first evaluator derives endpoint coefficients from the number of completed runs in each color, following the cap-38 routine adapted only to the new cap, inherited cap, and enumeration size. The second independently enumerates the banks by explicit nested loops, implements endpoints by direct formulas, computes gradients from explicit endpoint masks, and evaluates the four overlap arguments directly. The two independently written implementations agree on each of 63 contiguous tranches, and a separate Python census audit reconciles their results.

| Disposition | Count |
|---|---:|
| Centers | 141,435,175 |
| Inherited from prior proofs | 94,338,065 |
| Direct certificates | 47,039,170 |
| Coupled certificates | 57,837 |
| Split radius-one boxes | 103 |
| Half-radius children | 13,184 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

Only profiles having a run of length below two remain outside the minimum-two theorem. The following strengthening covers some of them as well. Nothing here proves the unrestricted nine-run family, an unrestricted number of runs, or full Erdős #36.


## Positive-even center boxes: strengthened certificate inheritance

**Corollary.** Each radius-one prefix box centered at any strictly positive even composition of the two banks is certified on its entire feasible subset, without requiring actual gaps to be at least two or bounded above by the cap. Here feasible means nondecreasing bank prefixes with fixed endpoints 0 and 64.

This is a strengthening of the *box certificates*, not an unsupported extension of a prior theorem's statement. For the base [2,24] calculation, each box was either skipped for center minimum at least six, in which case every feasible point has actual minimum at least four and the previously proved minimum-four theorem applies, or directly certified by exact affine/concave inequalities, with complete dyadic subdivision where necessary. The latter calculations require only feasibility for the overlap interpretation; they do not assume the actual minimum is at least two.

Inductively, a later cap's only extra skip is a maximum-center-gap test. Such a skipped center itself belongs to the enumerated lattice of the earlier cap whose certificates it inherits. By the strengthened statement for that earlier *identical radius-one box*, its entire feasible subset is already covered, regardless of whether an actual profile lies in the earlier cap's stated length range. The same reasoning applies to the earlier partial-row enablement of the cap skips.

For transparency, the proof chain uses [cap24](nine-run-overlap-bound-2-to-24.md) with only center-minimum-six skips; [cap26](nine-run-overlap-bound-2-to-26.md) with center maximum at most 22 inherited from cap24; [cap28](nine-run-overlap-bound-2-to-28.md) with at most 24 from cap26; [cap30](nine-run-overlap-bound-2-to-30.md) with at most 26 from cap28 where enabled; [cap32](nine-run-overlap-bound-2-to-32.md) with at most 26 from cap28 or at most 28 from cap30 where enabled; [cap34](nine-run-overlap-bound-2-to-34.md) with at most 30 from cap32; [cap36](nine-run-overlap-bound-2-to-36.md) with at most 32 from cap34; [cap38](nine-run-overlap-bound-2-to-38.md) with at most 34 from cap36; and the present cap58 with at most 36 from cap38. The minimum-six skip remains safe throughout. For every max skip the same positive center has strictly smaller cap and the same radius-one box. Thus the strengthened induction is finite, and all other boxes have exhaustive dyadic certificates.

Since all positive even compositions of 64 into five or four parts have maximum at most 58, the current census covers **every** such center. For a general nonnegative profile, nearest-even monotone rounding is still valid, but may create zero gaps. Consequently the only lattice centers still needing certificates for an unrestricted nine-run theorem are those with at least one zero gap. That is a precise upcoming finite box problem, not a completed theorem.

## Reproduce

Save the two source blocks and audit below to the indicated filenames. Both exact implementations can be executed with a C++17 compiler:

```sh
g++ -O3 -std=c++17 cap58.cpp -o cap58
g++ -O3 -std=c++17 cap58-independent.cpp -o cap58-independent
./cap58 0 31465 500 > cap58-primary.jsonl
./cap58-independent 0 31465 500 > cap58-independent.jsonl
python3 audit_cap58.py
```

Both executables return nonzero on unresolved boxes, and the audit requires the exact expected census, tranche continuity, and identical partitions. Compilation and execution speed are not mathematical claims.

Both tranche JSONL files have SHA-256 `7f3141981879c1b3b7769c81cef6a1d1d2e7c7af1665c699064df3457a0f25fb`.

### Primary verifier (cap58.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <chrono>
using namespace std;
// Independent C++ replay. All endpoint/prefix coordinates in quarter-length units.
// The radius-one, half-radius, quarter-radius boxes have radii 4,2,1 respectively.
// Inheritance: known cap38 and min4 results, requiring center max<=36 or min>=6.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<2||remaining>58)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=2;x<=58;x+=2){if(remaining-x<2*(n-depth-1)||remaining-x>58*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
}
int coeff[10][7]{},constant[10]{};
E endp(V7 const& x){
  E y{};
  for(int i=0;i<10;i++) {y[i]=constant[i]; for(int k=0;k<7;k++)y[i]+=coeff[i][k]*x[k];}
  return y;
}
struct F {int a,b,s,w;};
using Term=array<F,4>;
struct Sh{int p,r;array<Term,20> ts;};
vector<Sh> S;
void setup(){
  // Derive from how many of each color have ended, independent of published masks.
  for(int i=0;i<10;i++){
    int a=(i+1)/2,b=i/2;
    if(a==5)constant[i]+=256;else if(a)coeff[i][a-1]=1;
    if(b==4)constant[i]+=256;else if(b)coeff[i][b+3]=1;
  }
  for(int p=0;p<10;p++)for(int r=1;r<9;r++)if((p+r)%2){
    Sh sh;sh.p=p;sh.r=r;int u=0;
    for(int i=0;i<10;i+=2)for(int j=1;j<8;j+=2){
      Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
      for(F& f:t)for(int k=0;k<7;k++)f.w+=abs(coeff[f.a][k]-coeff[f.b][k]+f.s*(coeff[p][k]-coeff[r][k]));
      sh.ts[u++]=t;
    }
    S.push_back(sh);
  }
  assert(S.size()==40);
}
// Direct certificate: each affine term lower-bounded by center value minus radius times coefficient L1.
bool simple(E const& e,int R){
  for(auto& sh:S){int total=0,t=e[sh.p]-e[sh.r];for(auto& term:sh.ts){
    int m=100000;for(F f:term){int q=e[f.a]-e[f.b]+f.s*t-R*f.w;if(q<m)m=q;if(m<=0)break;}
    if(m>0)total+=m;if(total>=100)return true;
  }}return false;
}
bool coupled(V7 const& x,E const& e,int R){
  struct Rank {int z,idx;uint32_t mask;};
  vector<Rank> ranks;
  for(int k=0;k<(int)S.size();k++){
    Sh const& sh=S[k];int t=e[sh.p]-e[sh.r],z=0;uint32_t msk=0;
    for(int u=0;u<20;u++){int m=100000; for(F f:sh.ts[u])m=min(m,e[f.a]-e[f.b]+f.s*t); if(m>0){z+=m;msk|=1u<<u;}}
    if(z>=100)ranks.push_back({z,k,msk});
  }
  stable_sort(ranks.begin(),ranks.end(),[](auto& a,auto& b){return a.z>b.z;});
  for(int k=0;k<min(4,(int)ranks.size());k++){
    auto rk=ranks[k]; Sh const& sh=S[rk.idx];bool ok=true;
    for(int m=0;m<128;m++){
      V7 v=x;for(int j=0;j<7;j++)v[j]+=((m>>j)&1)?R:-R;
      E y=endp(v);int t=y[sh.p]-y[sh.r],sum=0;
      for(int u=0;u<20;u++)if(rk.mask>>u&1u){int a=100000;for(F f:sh.ts[u])a=min(a,y[f.a]-y[f.b]+f.s*t);sum+=a;}
      if(sum<100){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}
int check(V7 const& x,int R){ E e=endp(x); if(simple(e,R))return 1; if(coupled(x,e,R))return 2; return 0; }
struct Stat{
  uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;
  void print(int a,int b) const {
   cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<centers<<",\"inherited\":"<<inherited<<",\"direct\":"<<direct<<",\"couple\":"<<couple<<",\"split\":"<<split<<",\"half\":"<<half<<",\"halfres\":"<<halfres<<",\"quarter\":"<<quarter<<",\"unresolved\":"<<unresolved<<"}"<<endl;
   assert(centers==inherited+direct+couple+split && half==128*split && quarter==128*halfres);
  }
};
void quarter(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?1:-1;st.quarter++;if(!check(y,1)){st.unresolved++;if(st.unresolved==1){cerr<<"UNRESOLVED ";for(int z:y)cerr<<z<<" ";cerr<<endl;}}}}
void half(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?2:-2;st.half++;if(!check(y,2)){st.halfres++;quarter(y,st);}}}
int main(int argc,char**argv) {
  vector<int> a; gen(5,0,64,a,P); gen(4,0,64,a,Q);setup();
  cerr<<"banks "<<P.size()<<" "<<Q.size()<<" census "<<P.size()*Q.size()<<endl;
  assert(P.size()*Q.size()==141435175ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>=6||max(a.hi,b.hi)<=36){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Independent verifier (cap58-independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
// Independent implementation: explicit prefix masks and endpoint formulas,
// quarter-unit endpoint coordinates. Cap38 and minimum4 previously proved.
using Prefix=array<int,7>; using End=array<int,10>;
struct Bank5{array<int,5>a;int lo,hi;array<int,4>x;};
struct Bank4{array<int,4>a;int lo,hi;array<int,3>x;};
vector<Bank5>P;vector<Bank4>Q;
template<size_t N>int mn(array<int,N>const&a){return *std::min_element(a.begin(),a.end());}
template<size_t N>int mx(array<int,N>const&a){return *std::max_element(a.begin(),a.end());}
void banks(){
 for(int a=2;a<=58;a+=2)for(int b=2;b<=58;b+=2)for(int c=2;c<=58;c+=2){
   int d=64-a-b-c;
   if(d>=2&&d<=58){array<int,4> z={a,b,c,d};Q.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d)}});}
   for(d=2;d<=58;d+=2){int e=64-a-b-c-d;if(e<2||e>58)continue;array<int,5>z={a,b,c,d,e};P.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d-e),4*(64-e)}});}
 }
 assert(P.size()==31465&&Q.size()==4495);
}
End endpoints(Prefix const& x){
 int a=x[0],b=x[1],c=x[2],d=x[3],e=x[4],f=x[5],g=x[6];
 return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+256,512};
}
constexpr array<int,10> mask={0,1,17,18,34,36,68,72,8,0};
int norm(int a,int b,int p,int r,int sign){
 int z=0;
 for(int bit=0;bit<7;bit++) z+=std::abs((mask[a]>>bit&1)-(mask[b]>>bit&1)+sign*((mask[p]>>bit&1)-(mask[r]>>bit&1)));
 return z;
}
struct Pair {int i,j;array<int,4> w;};
struct Shift {int p,r;array<Pair,20> pairs;};
vector<Shift> shifts;
void setup(){
 for(int p=0;p<10;p++)for(int r=1;r<=8;r++)if((p+r)&1){
  Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<9;i+=2)for(int j=1;j<9;j+=2){
    s.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
  }
  assert(k==20);shifts.push_back(s);
 }
 assert(shifts.size()==40);
}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(End const& z,int t,int i,int j){
 return min4(z[i+1]-z[i],z[j+1]-z[j],z[i+1]-z[j]-t,z[j+1]-z[i]+t);
}
bool elementary(End const& z,int radius){
 for(auto& s:shifts){int t=z[s.p]-z[s.r],sum=0;
  for(auto& q:s.pairs){int i=q.i,j=q.j;int lo=min4(z[i+1]-z[i]-radius*q.w[0],z[j+1]-z[j]-radius*q.w[1],z[i+1]-z[j]-t-radius*q.w[2],z[j+1]-z[i]+t-radius*q.w[3]);
   sum+=std::max(0,lo);if(sum>=100)return true;
  }
 }return false;
}
int test(Prefix const& x,int radius){
 End z=endpoints(x);
 if(elementary(z,radius))return 1;
 struct Candidate{int sum;int index;array<bool,20> include;};
 vector<Candidate> c;
 for(size_t i=0;i<shifts.size();i++){auto&s=shifts[i];int t=z[s.p]-z[s.r];Candidate y{};y.index=i;
  for(int k=0;k<20;k++){auto&q=s.pairs[k];int v=raw(z,t,q.i,q.j);y.include[k]=v>0;y.sum+=std::max(0,v);}
  if(y.sum>=100)c.push_back(y);
 }
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.sum>b.sum||(a.sum==b.sum&&a.index<b.index);});
 for(size_t a=0;a<c.size()&&a<4;a++){
  auto&y=c[a];auto&s=shifts[y.index];bool ok=true;
  for(int corner=0;corner<128;corner++){Prefix v=x;for(int l=0;l<7;l++)v[l]+=(corner>>l&1)?radius:-radius;
   End zz=endpoints(v);int t=zz[s.p]-zz[s.r],sum=0;
   for(int k=0;k<20;k++)if(y.include[k])sum+=raw(zz,t,s.pairs[k].i,s.pairs[k].j);
   if(sum<100){ok=false;break;}
  }
  if(ok)return 2;
 }
 return 0;
}
struct Counts{uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;};
void split(Prefix const& x,int parentR,Counts& c){
 int R=parentR/2;assert(R==2||R==1);
 for(int m=0;m<128;m++){
  Prefix y=x;for(int j=0;j<7;j++)y[j]+=(m>>j&1)?R:-R;
  if(R==2)c.half++;else c.quarter++;
  if(!test(y,R)){
   if(R==1)c.unresolved++;
   else {c.halfres++;split(y,R,c);}
  }
 }
}
int main(int argc,char**argv){
 banks();setup();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):P.size(),stride=argc>3?std::atoi(argv[3]):500;
 assert(start>=0&&start<stop&&stop<=(int)P.size());
 for(int a=start;a<stop;a+=stride){
  int b=std::min(stop,a+stride);Counts c;
  for(int i=a;i<b;i++)for(auto& q:Q){
   auto&p=P[i];c.centers++;
   if(std::min(p.lo,q.lo)>=6||std::max(p.hi,q.hi)<=36){c.inherited++;continue;}
   Prefix x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2]};
   int z=test(x,4);
   if(z==1)c.direct++;else if(z==2)c.couple++;else{c.split++;split(x,4,c);}
  }
  assert(c.centers==c.inherited+c.direct+c.couple+c.split&&c.half==128*c.split&&c.quarter==128*c.halfres);
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<c.centers<<",\"inherited\":"<<c.inherited<<",\"direct\":"<<c.direct<<",\"couple\":"<<c.couple<<",\"split\":"<<c.split<<",\"half\":"<<c.half<<",\"halfres\":"<<c.halfres<<",\"quarter\":"<<c.quarter<<",\"unresolved\":"<<c.unresolved<<"}"<<std::endl;
  if(c.unresolved)return 1;
 }
}
```

### Python census audit (audit_cap58.py)

```python
"""Reconcile the two independent exact tranche outputs, assert complete partition."""
import json, sys, hashlib
from collections import Counter
from pathlib import Path
primary=Path(sys.argv[1] if len(sys.argv)>1 else 'cap58-primary.jsonl')
independent=Path(sys.argv[2] if len(sys.argv)>2 else 'cap58-independent.jsonl')
a=[json.loads(l) for l in primary.read_text().splitlines()]
b=[json.loads(l) for l in independent.read_text().splitlines()]
assert a==b and len(a)==63
nextrow=0; total=Counter()
for row in a:
    x,y=row.pop('range')
    assert x==nextrow and y==min(x+500,31465)
    nextrow=y
    assert row['centers']==(y-x)*4495
    assert row['centers']==sum(row[k] for k in ('inherited','direct','couple','split'))
    assert row['half']==128*row['split'] and row['quarter']==128*row['halfres']
    assert row['unresolved']==0
    total.update(row)
assert nextrow==31465
assert dict(total)=={'centers':141435175,'inherited':94338065,'direct':47039170,'couple':57837,'split':103,'half':13184,'halfres':0,'quarter':0,'unresolved':0}
print(json.dumps(dict(total),sort_keys=True))
print('primary',hashlib.sha256(primary.read_bytes()).hexdigest())
print('independent',hashlib.sha256(independent.read_bytes()).hexdigest())
```
