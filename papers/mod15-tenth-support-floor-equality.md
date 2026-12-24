# Modulo-15 tenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,2,3,6,8,10,11}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the tenth of the sixteen maximal opposite-free support orbits, complementing the [ninth support paper](mod15-ninth-support-floor-equality.md). The remaining six maximal support orbits are not settled by this result. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the twelve integer dual numerator rows U given in the verifier, with K=300, each u·p≥K for all 187 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤92, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,2,8,11.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [14,14,13,13,13,13,11], sum 91;
- each of the four allowed-pure families: [15,14,14,13,13,13,11], sum 93.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 93. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤92. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–92 contains **992,468,640** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,7,14,31,63,111]. The last four counts are:

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 89 | 57,940,545 | 794,612,831 |
| 90 | 61,803,349 | 856,416,180 |
| 91 | 65,878,179 | 922,294,359 |
| 92 | 70,174,281 | 992,468,640 |

The primary uses tail congruence a≡w+11t (mod 15), since 10a+11(t−a)+w=−a+11t+w. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all twelve predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,751 vectors. Separate generating-function dynamic programming computes all 92 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete replay of the standalone C++17 verifier regenerated its primitive catalog and matched every output line of the primary run byte-for-byte; both sweep logs have SHA-256 b0a4cb27ea5c370843e8a75319f692451f7f89d39d3f30b2a231a9115329dc5a. This is a replay of the same predecessor algorithm, not a statistically independent proof. All scripts are included below to reproduce the result.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 92 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
#include <cassert>
constexpr int K=300,M=12,N=187,W=(N+63)/64;
constexpr int R[7]={1,2,3,6,8,10,11};
constexpr int U[M][7]={
{20,40,60,120,160,200,220},{40,80,120,90,170,100,140},
{40,80,120,240,20,100,140},{60,120,180,60,180,100,60},
{70,140,60,120,110,100,170},{100,100,100,100,100,100,100},
{120,90,60,120,60,150,120},{120,140,60,120,60,100,120},
{136,92,108,96,68,100,116},{160,20,180,60,80,100,260},
{160,95,180,60,80,100,110},{220,140,60,120,260,100,20}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; Bits all(){for(auto &x:a)x=~0ull;return *this;} bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M],nz[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){ V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  int a=(w+R[6]*t)%15; // 10a+11(t-a)+w divisible by 15
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=15*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=15){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):92;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
# Exact, pure Python independent primitive generation, rank cap, small predecessor replay, and full census.
from itertools import product
from math import gcd
R=(1,2,3,6,8,10,11);K=300
U=((20,40,60,120,160,200,220),(40,80,120,90,170,100,140),
(40,80,120,240,20,100,140),(60,120,180,60,180,100,60),
(70,140,60,120,110,100,170),(100,100,100,100,100,100,100),
(120,90,60,120,60,150,120),(120,140,60,120,60,100,120),
(136,92,108,96,68,100,116),(160,20,180,60,80,100,260),
(160,95,180,60,80,100,110),(220,140,60,120,260,100,20))
def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==187
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs[0]==(14,14,13,13,13,13,11)
assert all(v==(15,14,14,13,13,13,11) for v in runs[1:])
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
N=92
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a];assert sum(v[1:])==992468640
assert v[1:8]==[0,0,7,14,31,63,111]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
# Compare primary full sweep every individual count if log supplied.
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,93))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All 92 primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the ninth support](mod15-ninth-support-floor-equality.md).
