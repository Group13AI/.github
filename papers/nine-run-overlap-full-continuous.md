# Exact continuous overlap bound for every balanced partition with at most nine alternating runs

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let [0,128] be partitioned into two measurable colors A and B, each of measure 64, with at most nine alternating interval runs. Then the maximum of |A∩(B+t)| over real translations t is at least 25. Equivalently, normalized by the measure of one color, the bound is 25/64 = 0.390625. This proves the full continuous family with at most nine runs; unrestricted Erdős #36 with arbitrary run count remains open.

## Complete finite box reduction

This extends the [complete continuous at-most-eight-run theorem](eight-run-overlap-full-continuous.md) and the newly completed [minimum-two theorem and positive-even center box corollary](nine-run-overlap-minimum-length-2.md). The latter's **strengthened box corollary**, not merely its length-restricted statement, is required for the inherited centers.

By exchanging colors if necessary, take the first nonempty run as A. Pad with zero-length alternating runs at the right endpoint until there are exactly nine slots, five for A and four for B. These nonnegative run lengths (including zero) leave both sets unchanged up to endpoints. Within each color the lengths sum to 64, so their internal cumulative prefixes consist of four A-prefixes and three B-prefixes, seven coordinates total. Feasibility is exactly that each bank's prefixes are nondecreasing between 0 and 64.

Round each prefix to the nearest even integer with a fixed monotone tie rule (for example, ties upward). Rounding fixes both bank endpoints, is monotone, and changes a prefix by at most one. Thus it preserves nonnegative gaps and places every feasible real profile in a closed radius-one box about a nonnegative even center.

Dividing the gaps by two gives weak compositions of 32 into five and four parts. Stars and bars shows there are respectively binomial(36,4)=58,905 and binomial(35,3)=6,545 banks. Their product is 385,533,225 centers. The strictly positive compositions have binomial(31,4)=31,465 and binomial(31,3)=4,495 banks, giving 141,435,175 positive-even centers and 244,098,050 centers with at least one zero gap.

For the strictly positive centers, inherit the earlier positive-even center box theorem, which covers the entire feasible portion of each radius-one box, even when an actual point has a run shorter than two. In brief: the base cap24 certificates are exact throughout the boxes except for minimum-six centers, for which actual gaps are at least four. Every successive max-cap skip refers to the *same* previously enumerated radius-one box with a smaller cap; hence the strengthened statement follows inductively. The minimum-six skip remains safe throughout. See the [minimum-two paper](nine-run-overlap-minimum-length-2.md#positive-even-center-boxes-strengthened-certificate-inheritance) for the full explicit inheritance chain. In particular, simply assuming that the actual lengths in inherited boxes are at least two would be invalid; the stronger certificate is essential.

It remains to certify all zero-gap centers, which are not inherited from the positive-center result. No lower bound on the actual run lengths is imposed.

## Direct and coupled certificates

Write the ten alternating interval endpoints as E_0,...,E_9, affine in the seven prefixes. For each of forty candidate translations t=E_p−E_r, with 0≤p≤9, 1≤r≤8, and p+r odd, use all twenty opposite-color run pairs. The candidate set need not contain every optimum: each accepted candidate proves a sufficient bound.

For even i=0,2,...,8 and odd j=1,3,...,7, the intersection of the A-run [E_i,E_(i+1)] and translated B-run [E_j+t,E_(j+1)+t] has length

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

This identity follows by subtracting the larger left endpoint from the smaller right endpoint and taking the positive part. It holds for feasible profiles, including empty intervals. Since the intervals within each color have disjoint interiors, the sum over twenty pairs is the desired overlap.

Each affine argument f has lower bound f(X)−R||grad f||_1 on the radius-R box centered at X. Taking the minimum of the four lower bounds, then the positive part, then summing over the twenty pairs yields a valid uniform lower bound. A box is certified if any of the forty shifts reaches 25.

If no direct lower bound passes, rank shifts by the overlap at the center. Consider up to the four best shifts with center overlap at least 25. Keep only terms whose center overlap is strictly positive, replacing each kept positive part by the raw minimum of its four affine arguments. The sum of these raw minima is concave and nowhere greater than the true overlap on the feasible subset; omitted terms are nonnegative and taking a positive part can only increase a raw minimum. Every point of the box is a convex combination of its 128 corners, so all corner sums at least 25 prove the bound throughout the box. The corner values need not come from feasible profiles: concavity is an algebraic property of the raw affine minima on the whole box, and pointwise comparison to the true overlap is required only at feasible points.

If neither test passes, bisect all seven coordinates into 128 closed children covering the parent. Repeat the two tests on each half-radius child; any unresolved half-radius child is further split into 128 quarter-radius children. The exact computations below leave zero quarter-radius misses. All values are integral in quarter-length units (threshold 100; radii 4, 2 and 1).

## Independently replicated exact census

Two independently implemented C++17 evaluators use different bank enumeration and endpoint encodings (prefix counts and explicit endpoint masks/formulas), implementing the exact tests above. Their full emitted census agrees byte-for-byte on all 118 contiguous row tranches. A separate Python audit requires matching records, continuous ranges, exact partition counts, and no unresolved children.

| Disposition | Count |
|---|---:|
| Nonnegative even centers | 385,533,225 |
| Inherited positive-even box certificates | 141,435,175 |
| Newly tested zero-gap centers | 244,098,050 |
| Direct certificates | 243,844,348 |
| Coupled certificates | 247,822 |
| Radius-one boxes requiring subdivision | 5,880 |
| Half-radius children | 752,640 |
| Half-radius children requiring further subdivision | 19 |
| Quarter-radius children | 2,432 |
| Unresolved | 0 |

These counts prove every feasible radius-one box, hence every nonnegative real nine-slot profile. Padding covers fewer nonempty runs as well. This establishes the theorem for all balanced continuous profiles with at most nine runs; the number of runs in unrestricted Erdős #36 remains unbounded and no general result is asserted.

## Reproduce

First verify the positive-even center corollary in [the minimum-two paper](nine-run-overlap-minimum-length-2.md). Then save the verifiers and audit below with the indicated names and run:

```sh
g++ -O3 -std=c++17 full9.cpp -o full9
g++ -O3 -std=c++17 full9-independent.cpp -o full9-independent
./full9 0 58905 500 > full9-primary.jsonl
./full9-independent 0 58905 500 > full9-independent.jsonl
python3 audit_full9.py
```

Both executable sources return nonzero if any unresolved quarter-radius child occurs; the separate audit checks the expected totals and every range. Both exact outputs have SHA-256 `75bd069378539b3363fc76e2519fd0708e241eb4e22658b0a370f439e4030920`.

### Primary evaluator (full9.cpp)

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
// Inheritance: known positive-even center box corollary, requiring every center gap positive.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<0||remaining>64)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=0;x<=64;x+=2){if(remaining-x<0||remaining-x>64*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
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
  assert(P.size()*Q.size()==385533225ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>0){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Independent evaluator (full9-independent.cpp)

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
// quarter-unit endpoint coordinates. Positive-even center box corollary previously proved.
using Prefix=array<int,7>; using End=array<int,10>;
struct Bank5{array<int,5>a;int lo,hi;array<int,4>x;};
struct Bank4{array<int,4>a;int lo,hi;array<int,3>x;};
vector<Bank5>P;vector<Bank4>Q;
template<size_t N>int mn(array<int,N>const&a){return *std::min_element(a.begin(),a.end());}
template<size_t N>int mx(array<int,N>const&a){return *std::max_element(a.begin(),a.end());}
void banks(){
 for(int a=0;a<=64;a+=2)for(int b=0;b<=64;b+=2)for(int c=0;c<=64;c+=2){
   int d=64-a-b-c;
   if(d>=0&&d<=64){array<int,4> z={a,b,c,d};Q.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d)}});}
   for(d=0;d<=64;d+=2){int e=64-a-b-c-d;if(e<0||e>64)continue;array<int,5>z={a,b,c,d,e};P.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d-e),4*(64-e)}});}
 }
 assert(P.size()==58905&&Q.size()==6545);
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
   if(std::min(p.lo,q.lo)>0){c.inherited++;continue;}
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

### Census audit (audit_full9.py)

```python
"""Reconcile independent exact full-nine-run outputs and their entire row census."""
import json,sys,hashlib
from collections import Counter
from pathlib import Path
primary=Path(sys.argv[1] if len(sys.argv)>1 else 'full9-primary.jsonl')
independent=Path(sys.argv[2] if len(sys.argv)>2 else 'full9-independent.jsonl')
a=[json.loads(l) for l in primary.read_text().splitlines()]
b=[json.loads(l) for l in independent.read_text().splitlines()]
assert a==b and len(a)==118
n=0;total=Counter()
for r in a:
    x,y=r.pop('range')
    assert x==n and y==min(x+500,58905)
    n=y
    assert r['centers']==(y-x)*6545
    assert r['centers']==sum(r[k] for k in ('inherited','direct','couple','split'))
    assert r['half']==128*r['split'] and r['quarter']==128*r['halfres']
    assert r['unresolved']==0
    total.update(r)
assert n==58905 and total['inherited']==141435175
assert dict(total)=={'centers':385533225,'inherited':141435175,'direct':243844348,'couple':247822,'split':5880,'half':752640,'halfres':19,'quarter':2432,'unresolved':0}
print(json.dumps(dict(total),sort_keys=True))
print('primary',hashlib.sha256(primary.read_bytes()).hexdigest())
print('independent',hashlib.sha256(independent.read_bytes()).hexdigest())
```
