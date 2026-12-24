# Modulo-15 fifteenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,3,4,5,6,7,13}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the fifteenth of sixteen maximal opposite-free support orbits, complementing the [fourteenth support paper](mod15-fourteenth-support-floor-equality.md). The remaining one maximal support orbit is not settled by this result. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the nineteen integer dual numerator rows U given in the verifier, with K=900, each u·p≥K for all 144 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤87, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,4,7,13.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [13,13,12,12,12,12,11], sum 85;
- each of the four allowed-pure families (13,7,4,1): [15,13,13,12,12,12,11], sum 88.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 88. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤87. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–87 contains **682,392,154** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,8,14,28,65,114].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 84 | 41,510,136 | 539,600,215 |
| 85 | 44,437,569 | 584,037,784 |
| 86 | 47,535,249 | 631,573,033 |
| 87 | 50,819,121 | 682,392,154 |

The primary uses tail congruence derived from 7a+13(t−a)+w = −6a+13t+w. If w+13t is not divisible by 3 no tail exists; otherwise 2a≡(w+13t)/3 mod 5 gives a≡3((w+13t)/3) mod 5 with 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all nineteen predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,737 vectors. Separate generating-function dynamic programming computes all 87 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete second execution of the self-contained C++17 verifier extracted from this manuscript and compiled afresh with the generic flags above regenerated its primitive catalog and matched every primary output line byte-for-byte; both logs have SHA-256 0c5a6c5e50d6676b15d8b8ad9949e724f80fe87bcaad7e901dbc635c75cab33b. This is a replay of the same predecessor algorithm, not a distinct proof. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 87 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=900,M=19,N=144,W=(N+63)/64,CAP=87;
constexpr int R[7]={1,3,4,5,6,7,13};
constexpr int U[M][7]={{60,180,240,300,360,420,780},{180,540,270,450,180,360,540},{180,540,420,300,180,360,540},{240,720,60,300,540,780,420},{270,360,180,450,270,540,360},{280,540,220,500,180,460,340},{285,180,240,300,360,420,330},{300,180,300,420,360,300,300},{300,300,300,300,300,300,300},{300,540,300,420,180,300,300},{330,540,420,300,180,285,240},{348,324,492,300,288,276,204},{360,180,540,300,360,420,180},{360,180,540,450,360,270,180},{420,360,780,300,720,240,60},{460,180,340,500,360,220,280},{480,540,120,600,180,660,390},{660,180,390,600,360,120,480},{780,540,420,300,180,60,240}};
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
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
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
  // 7a+13(t-a)+w=-6a+13t+w. Require divisibility by 3, then invert 2 mod 5.
  if((w+13*t)%3)return;
  int a=(3*((w+13*t)/3))%5;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=5*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=5){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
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
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 3, 4, 5, 6, 7, 13); K=900; N=87
U=((60, 180, 240, 300, 360, 420, 780), (180, 540, 270, 450, 180, 360, 540), (180, 540, 420, 300, 180, 360, 540), (240, 720, 60, 300, 540, 780, 420), (270, 360, 180, 450, 270, 540, 360), (280, 540, 220, 500, 180, 460, 340), (285, 180, 240, 300, 360, 420, 330), (300, 180, 300, 420, 360, 300, 300), (300, 300, 300, 300, 300, 300, 300), (300, 540, 300, 420, 180, 300, 300), (330, 540, 420, 300, 180, 285, 240), (348, 324, 492, 300, 288, 276, 204), (360, 180, 540, 300, 360, 420, 180), (360, 180, 540, 450, 360, 270, 180), (420, 360, 780, 300, 720, 240, 60), (460, 180, 340, 500, 360, 220, 280), (480, 540, 120, 600, 180, 660, 390), (660, 180, 390, 600, 360, 120, 480), (780, 540, 420, 300, 180, 60, 240))
# Verify canonical support numbering under unit multiplication modulo 15.
from itertools import product
units=(1,2,4,7,8,11,13,14)
def canonical(r):
 return min(tuple(sorted(a*x%15 for x in r)) for a in units)
orbits=sorted({canonical(r) for r in product(*[(i,15-i) for i in range(1,8)])})
assert len(orbits)==16 and orbits[14]==R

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
assert len(P)==144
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
assert runs==[(13, 13, 12, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11)]
assert max(map(sum,runs))==N+1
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
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the fourteenth support](mod15-fourteenth-support-floor-equality.md).

