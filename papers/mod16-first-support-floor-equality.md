# Modulo-16 first maximal support: exact all-length configuration-LP floor equality with arbitrary self-inverse multiplicity

Group 13 · 24 December 2026 · Working paper · Exact certificate, not an external peer-review or priority claim.

**Theorem.** For every finite balanced multiset on `R={1,2,3,4,5,6,7,8}` in the cyclic group C16, the maximum number I(x) of nonempty zero-sum groups in an integer partition equals floor(L(x)), where L maximizes total nonnegative real coefficients of primitive nonempty balanced multisets with exact coordinate sums x. The same holds on all subsets and unit multiples of this support. This is the first of 22 maximal opposite-free ordinary support orbits modulo 16, **not** yet a general theorem for modulus 16.

## Exact extraction of self-inverse residue 8

Let P={8,8}. A primitive containing two copies of 8 must equal P. If an optimal integer partition maximizing the number of P groups contains fewer than floor(x_8/2), at least two distinct non-P groups A,B contain an 8 each. Removing one 8 from each leaves a nonempty balanced multiset A+B−P (each group had length at least two). Replace A,B with P plus any primitive partition of the remainder. Objective cannot decrease, and the count of P increases, contradicting the tie-breaking optimum. Thus I(x)=floor(x_8/2)+I(x−floor(x_8/2)P).

For an optimal LP solution maximizing λ_P, suppose λ_P<x_8/2. At least one non-P primitive A containing exactly one 8 has positive coefficient. Reduce its coefficient by 2δ for sufficiently small positive δ. Add δ copies of P and δ copies of each primitive in an integer partition of the nonempty balanced multiset 2A−P. This preserves all coordinates, does not decrease the objective, and increases λ_P. Contradiction. Compactness ensures the maximizing optimum exists (finite columns, every column nonempty). Therefore λ_P=x_8/2 is achievable, and extracting any integer number up to floor(x_8/2) preserves optimum additively. We need only prove equality for x_8 in {0,1}.

For any such x, the LP may allocate all 8 mass to P. The remaining ordinary atoms (those with zero 8) provide an LP optimum for the remaining ordinary coordinates, even when their total residue is 8 rather than zero. Choose an optimal basic representation on these seven coordinates; its positive ordinary columns are linearly independent.

## Exact bound on the LP fractional remainder

Every primitive has length <=16 via distinct prefix sums before the final entry. For length 16, every permutation has all 16 prefix sums distinct, thus all residues appear. Swapping unequal adjacent entries would change only one intermediate prefix sum and destroy distinctness. Accordingly the only such primitives are pure vectors 16 e_r where r is a unit.

At most one pure length-16 column can occur with positive LP coefficient. If two distinct units r,s had pure columns positive, complementary slackness would force dual prices for r and s to be 1/16. The least positive integer a with ar+s=0 modulo 16 satisfies a<=14 because r differs from s. The multiset a copies of r plus one s is primitive: r has order 16, and balance with the single s requires all a r's. Its dual cost (a+1)/16<1 contradicts dual feasibility.

For the ordinary atom family excluding all pure columns and each family allowing exactly one designated pure column, the independent column sets form a linear matroid. Greedy descending-length selection finds a maximum-weight independent set (all lengths positive). Independent exact rational rank elimination yields length lists:
- No pure: [15,15,14,14,14,13,13], sum 98.
- Two pure-choice families: [16,15,15,14,14,14,13], sum 101.
- Other two pure-choice families: [16,15,15,14,14,13,13], sum 100.

Floor each positive ordinary LP coefficient and subtract the resulting integer atom combination. At most one residual 8 remains. The residual ordinary length is strictly below 101 if the basic support is nonempty; including the possible singleton 8 makes full remainder length <=101 (if no ordinary atoms, this is immediate). The remainder is integer, balanced, and has at most one 8. The fractional coefficients together with the remaining P coefficient are optimal for the remainder, since replacing them with a better solution would improve the original optimum. Thus proving floor equality for that finite domain proves it for arbitrary length, after adding back integer atom groups and extracted pairs.

## Finite exact certificate

There are 268 primitive atoms in R. Nine integer dual numerator rows U with denominator 48 satisfy u·p>=48 on every primitive atom p. Consequently F(x)=min_u floor(u·x/48) is an upper bound on floor(L(x)). The exact verifier checks every nonempty balanced vector of length <=101 with x_8<=1. It proves existence of a primitive p<=x such that for every u, u·p <= u·x−48(F(x)−1). Then F(x−p)>=F(x)−1. Induction with F(0)=0 proves I(x)>=F(x), while I(x)<=floor(L(x))<=F(x); all are equal.

The verifier recursively fixes five ordinary counts, with remaining counts a=x_6, b=x_7 and a+b=t, ordinary weighted partial sum w including 8 x_8. Balance requires a=w+7t mod16, so the loop over a in [0,t] steps by16. Primitive coordinate and dual-cutoff bitsets represent exactly the inequalities above; no numerical tolerance. An independent Python audit uses a composition enumerator, exact rational rank elimination, integer dual feasibility, direct predecessor checks for lengths through12, and independent generating-function DP counts. Full C++ replay reproduces the complete per-length count and zero-coordinate census exactly.

**Verified count:** 3,372,450,886 nonzero balanced vectors across lengths1–101; no missing predecessor. Last four full sweep rows:
```text
98 184201444 126259844 2750255492
99 195420357 133660665 2945675849
100 207203143 141413339 3152878992
101 219571894 149539970 3372450886
```

## Canonical maximal support orbits

The ordinary opposite-free maximal supports choose one of each pair {a,16−a}, a=1..7. There are 128 such supports. Multiplication by the eight units yields 22 orbits: twelve size8, six size4 and four size2. The smallest representative is {1,..,7}; the residue8 is fixed by every unit. Arbitrary ordinary opposite pairs and zeros extract by the usual integer/LP exchange proof (see the modulo-15 synthesis); however the other 21 mod16 representatives **remain open**. This proof does not establish an all-moduli statement.

## Standalone exact verifier

Save as verify.cpp; compile `g++ -O3 -std=c++17 verify.cpp -o verify` and execute `./verify 1 101 > sweep.log`. Any failed predecessor aborts immediately.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=48,M=9,N=268,W=(N+63)/64,CAP=101;
constexpr int R[8]={1,2,3,4,5,6,7,8};
constexpr int U[M][8]={{3,6,9,12,15,18,21,24},{9,18,27,36,21,6,15,24},{15,30,13,12,27,26,9,24},{15,30,21,12,27,18,9,24},{18,36,30,24,18,12,6,24},{21,42,15,36,9,30,3,24},{30,12,18,24,6,36,18,24},{33,18,3,36,21,6,39,24},{39,30,21,12,3,42,33,24}};
using V=std::array<int,8>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==7){
  x[i]=n;if((r+n*R[i])%16)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<8;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[8][17],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[8];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=16;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<8;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>16||w%16)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<8;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<8;i++)for(int j=P[p][i];j<=16;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<8;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<16)bm.intersect(coord[5][a]);
 if(b<16)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  int a=(w+7*t)%16;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=16*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=16){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<8;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<16)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%16,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};for(int e=0;e<=1&&e<=n;e++){x[7]=e;for(int j=0;j<M;j++)z[j]=U[j][7]*e;Bits f=full;f.intersect(coord[7][e]);go(n-e,0,8*e,z,f,e==0);}total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent audit

Save data.json and cap.json below; save the Python script as independent.py then execute `python3 independent.py sweep.log`. The catalog data contain exact integer dual numerators; each is checked anew, all primitive columns are independently generated, and rank/census checks do not depend on the C++ recursion.

```json
{"R":[1,2,3,4,5,6,7,8],"P":[[0,0,0,0,0,0,0,2],[0,0,0,0,2,1,0,0],[0,0,0,1,0,2,0,0],[0,0,0,1,1,0,1,0],[0,0,0,2,0,0,0,1],[0,0,1,0,0,1,1,0],[0,0,1,0,1,0,0,1],[0,1,0,0,0,0,2,0],[0,1,0,0,0,1,0,1],[1,0,0,0,0,0,1,1],[0,0,0,4,0,0,0,0],[0,0,1,2,1,0,0,0],[0,0,2,0,2,0,0,0],[0,0,2,1,0,1,0,0],[0,0,3,0,0,0,1,0],[0,1,0,1,2,0,0,0],[0,1,0,2,0,1,0,0],[0,1,1,0,1,1,0,0],[0,1,1,1,0,0,1,0],[0,1,2,0,0,0,0,1],[0,2,0,0,0,2,0,0],[0,2,0,0,1,0,1,0],[0,2,0,1,0,0,0,1],[1,0,0,0,3,0,0,0],[1,0,0,1,1,1,0,0],[1,0,0,2,0,0,1,0],[1,0,1,0,0,2,0,0],[1,0,1,0,1,0,1,0],[1,0,1,1,0,0,0,1],[1,1,0,0,0,1,1,0],[1,1,0,0,1,0,0,1],[2,0,0,0,0,0,2,0],[2,0,0,0,0,1,0,1],[0,0,0,0,0,3,2,0],[0,0,0,0,0,4,0,1],[0,0,0,0,1,1,3,0],[0,0,0,0,1,2,1,1],[0,0,0,0,2,0,2,1],[0,0,0,1,0,0,4,0],[0,0,0,1,0,1,2,1],[0,0,1,0,0,0,3,1],[0,0,4,1,0,0,0,0],[0,1,2,2,0,0,0,0],[0,1,3,0,1,0,0,0],[0,2,0,3,0,0,0,0],[0,2,1,1,1,0,0,0],[0,2,2,0,0,1,0,0],[0,3,0,0,2,0,0,0],[0,3,0,1,0,1,0,0],[0,3,1,0,0,0,1,0],[0,4,0,0,0,0,0,1],[1,0,1,3,0,0,0,0],[1,0,2,1,1,0,0,0],[1,0,3,0,0,1,0,0],[1,1,0,2,1,0,0,0],[1,1,1,0,2,0,0,0],[1,1,1,1,0,1,0,0],[1,1,2,0,0,0,1,0],[1,2,0,0,1,1,0,0],[1,2,0,1,0,0,1,0],[1,2,1,0,0,0,0,1],[2,0,0,1,2,0,0,0],[2,0,0,2,0,1,0,0],[2,0,1,0,1,1,0,0],[2,0,1,1,0,0,1,0],[2,0,2,0,0,0,0,1],[2,1,0,0,0,2,0,0],[2,1,0,0,1,0,1,0],[2,1,0,1,0,0,0,1],[3,0,0,0,0,1,1,0],[3,0,0,0,1,0,0,1],[0,0,0,0,5,0,1,0],[0,0,0,1,4,0,0,1],[0,0,0,3,0,1,2,0],[0,0,1,0,1,4,0,0],[0,0,1,0,3,0,2,0],[0,0,1,2,0,0,3,0],[0,0,2,0,0,3,0,1],[0,0,2,0,1,0,3,0],[0,0,2,1,0,0,2,1],[0,1,0,0,0,5,0,0],[0,1,0,0,1,3,1,0],[0,1,0,0,3,0,1,1],[0,2,4,0,0,0,0,0],[0,3,2,1,0,0,0,0],[0,4,0,2,0,0,0,0],[0,4,1,0,1,0,0,0],[0,5,0,0,0,1,0,0],[1,0,0,0,0,4,1,0],[1,0,0,0,1,2,2,0],[1,0,0,0,1,3,0,1],[1,0,0,0,2,0,3,0],[1,0,0,1,0,1,3,0],[1,0,1,0,0,0,4,0],[1,0,5,0,0,0,0,0],[1,1,3,1,0,0,0,0],[1,2,1,2,0,0,0,0],[1,2,2,0,1,0,0,0],[1,3,0,1,1,0,0,0],[1,3,1,0,0,1,0,0],[1,4,0,0,0,0,1,0],[2,0,2,2,0,0,0,0],[2,0,3,0,1,0,0,0],[2,1,0,3,0,0,0,0],[2,1,1,1,1,0,0,0],[2,1,2,0,0,1,0,0],[2,2,0,0,2,0,0,0],[2,2,0,1,0,1,0,0],[2,2,1,0,0,0,1,0],[2,3,0,0,0,0,0,1],[3,0,0,2,1,0,0,0],[3,0,1,0,2,0,0,0],[3,0,1,1,0,1,0,0],[3,0,2,0,0,0,1,0],[3,1,0,0,1,1,0,0],[3,1,0,1,0,0,1,0],[3,1,1,0,0,0,0,1],[4,0,0,0,0,2,0,0],[4,0,0,0,1,0,1,0],[4,0,0,1,0,0,0,1],[0,0,0,0,0,1,6,0],[0,0,0,0,0,2,4,1],[0,0,0,0,1,0,5,1],[0,0,0,3,4,0,0,0],[0,0,1,1,5,0,0,0],[0,0,2,3,0,0,2,0],[0,0,3,0,1,3,0,0],[0,0,4,0,0,2,0,1],[0,1,0,0,6,0,0,0],[0,1,1,0,4,0,1,0],[0,1,2,0,0,4,0,0],[0,2,0,0,4,0,0,1],[0,5,2,0,0,0,0,0],[0,6,0,1,0,0,0,0],[1,0,2,1,0,0,3,0],[1,1,0,0,1,4,0,0],[1,3,3,0,0,0,0,0],[1,4,1,1,0,0,0,0],[1,5,0,0,1,0,0,0],[2,0,0,0,0,5,0,0],[2,0,0,0,1,3,1,0],[2,1,4,0,0,0,0,0],[2,2,2,1,0,0,0,0],[2,3,0,2,0,0,0,0],[2,3,1,0,1,0,0,0],[2,4,0,0,0,1,0,0],[3,0,3,1,0,0,0,0],[3,1,1,2,0,0,0,0],[3,1,2,0,1,0,0,0],[3,2,0,1,1,0,0,0],[3,2,1,0,0,1,0,0],[3,3,0,0,0,0,1,0],[4,0,0,3,0,0,0,0],[4,0,1,1,1,0,0,0],[4,0,2,0,0,1,0,0],[4,1,0,0,2,0,0,0],[4,1,0,1,0,1,0,0],[4,1,1,0,0,0,1,0],[4,2,0,0,0,0,0,1],[5,0,0,0,1,1,0,0],[5,0,0,1,0,0,1,0],[5,0,1,0,0,0,0,1],[0,0,0,0,0,8,0,0],[0,0,0,0,1,6,1,0],[0,0,0,0,4,0,4,0],[0,0,1,0,2,0,5,0],[0,0,2,0,0,0,6,0],[0,0,5,0,1,2,0,0],[0,0,6,0,0,1,0,1],[0,1,4,0,0,3,0,0],[0,2,1,0,5,0,0,0],[0,8,0,0,0,0,0,0],[1,0,0,0,0,2,5,0],[1,0,0,0,1,0,6,0],[1,6,1,0,0,0,0,0],[2,4,2,0,0,0,0,0],[2,5,0,1,0,0,0,0],[3,0,0,0,1,4,0,0],[3,2,3,0,0,0,0,0],[3,3,1,1,0,0,0,0],[3,4,0,0,1,0,0,0],[4,0,4,0,0,0,0,0],[4,1,2,1,0,0,0,0],[4,2,0,2,0,0,0,0],[4,2,1,0,1,0,0,0],[4,3,0,0,0,1,0,0],[5,0,1,2,0,0,0,0],[5,0,2,0,1,0,0,0],[5,1,0,1,1,0,0,0],[5,1,1,0,0,1,0,0],[5,2,0,0,0,0,1,0],[6,0,0,0,2,0,0,0],[6,0,0,1,0,1,0,0],[6,0,1,0,0,0,1,0],[6,1,0,0,0,0,0,1],[0,0,0,0,0,0,8,1],[0,0,0,0,8,0,0,1],[0,0,2,0,0,7,0,0],[0,0,7,0,1,1,0,0],[0,0,8,0,0,0,0,1],[0,1,6,0,0,2,0,0],[1,0,0,0,1,7,0,0],[2,7,0,0,0,0,0,0],[3,5,1,0,0,0,0,0],[4,3,2,0,0,0,0,0],[4,4,0,1,0,0,0,0],[5,1,3,0,0,0,0,0],[5,2,1,1,0,0,0,0],[5,3,0,0,1,0,0,0],[6,0,2,1,0,0,0,0],[6,1,0,2,0,0,0,0],[6,1,1,0,1,0,0,0],[6,2,0,0,0,1,0,0],[7,0,0,1,1,0,0,0],[7,0,1,0,0,1,0,0],[7,1,0,0,0,0,1,0],[8,0,0,0,0,0,0,1],[0,0,0,0,3,0,7,0],[0,0,0,2,8,0,0,0],[0,0,1,0,1,0,8,0],[0,0,1,0,9,0,0,0],[0,0,4,0,0,6,0,0],[0,0,9,0,1,0,0,0],[0,1,8,0,0,1,0,0],[1,0,0,0,0,0,9,0],[4,6,0,0,0,0,0,0],[5,4,1,0,0,0,0,0],[6,2,2,0,0,0,0,0],[6,3,0,1,0,0,0,0],[7,0,3,0,0,0,0,0],[7,1,1,1,0,0,0,0],[7,2,0,0,1,0,0,0],[8,0,0,2,0,0,0,0],[8,0,1,0,1,0,0,0],[8,1,0,0,0,1,0,0],[9,0,0,0,0,0,1,0],[0,0,6,0,0,5,0,0],[0,1,10,0,0,0,0,0],[6,5,0,0,0,0,0,0],[7,3,1,0,0,0,0,0],[8,1,2,0,0,0,0,0],[8,2,0,1,0,0,0,0],[9,0,1,1,0,0,0,0],[9,1,0,0,1,0,0,0],[10,0,0,0,0,1,0,0],[0,0,0,0,2,0,10,0],[0,0,1,0,0,0,11,0],[0,0,8,0,0,4,0,0],[8,4,0,0,0,0,0,0],[9,2,1,0,0,0,0,0],[10,0,2,0,0,0,0,0],[10,1,0,1,0,0,0,0],[11,0,0,0,1,0,0,0],[0,0,0,1,12,0,0,0],[0,0,10,0,0,3,0,0],[10,3,0,0,0,0,0,0],[11,1,1,0,0,0,0,0],[12,0,0,1,0,0,0,0],[0,0,0,0,1,0,13,0],[0,0,12,0,0,2,0,0],[12,2,0,0,0,0,0,0],[13,0,1,0,0,0,0,0],[0,0,14,0,0,1,0,0],[14,1,0,0,0,0,0,0],[0,0,0,0,0,0,16,0],[0,0,0,0,16,0,0,0],[0,0,16,0,0,0,0,0],[16,0,0,0,0,0,0,0]],"U":[[3,6,9,12,15,18,21,24],[9,18,27,36,21,6,15,24],[15,30,13,12,27,26,9,24],[15,30,21,12,27,18,9,24],[18,36,30,24,18,12,6,24],[21,42,15,36,9,30,3,24],[30,12,18,24,6,36,18,24],[33,18,3,36,21,6,39,24],[39,30,21,12,3,42,33,24]],"K":48}
```
cap.json (conservative 8-dimensional rank data; the tighter ordinary cap is independently computed in the script):
```json
{"cap": 109, "runs": [[15, 15, 14, 14, 14, 13, 13, 9], [16, 15, 15, 14, 14, 14, 13, 9], [16, 15, 15, 14, 14, 14, 13, 9], [16, 15, 15, 14, 14, 13, 13, 9], [16, 15, 15, 14, 14, 13, 13, 9]]}
```
```python
from itertools import product
from math import gcd
from collections import Counter
import json,sys
D=json.load(open('data.json'));R=tuple(D['R']);K=D['K'];U=D['U'];P=[]
N=101
units=[u for u in range(1,16) if gcd(u,16)==1]
A={tuple(sorted(r)) for r in product(*[(a,16-a) for a in range(1,8)])}
orbits={min(tuple(sorted(u*x%16 for x in r)) for u in units):{tuple(sorted(u*x%16 for x in r)) for u in units} for r in A}
assert len(A)==128 and len(orbits)==22 and Counter(map(len,orbits.values()))=={8:12,4:6,2:4} and min(orbits)==R[:-1]
def vectors(n,i=0,p=()):
 if i==7:yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
for n in range(1,17):
 for x in vectors(n):
  if dot(x,R)%16==0 and not any(fits(p,x) for p in P):P.append(x)
assert P==[tuple(p) for p in D['P']]
assert all(dot(u,p)>=K for p in P for u in U)
def rank(A):
 from fractions import Fraction
 a=[list(map(Fraction,r)) for r in A];nr=0
 for j in range(8):
  k=next((k for k in range(nr,len(a)) if a[k][j]),None)
  if k is None:continue
  a[nr],a[k]=a[k],a[nr];r=a[nr]
  for k in range(nr+1,len(a)):
   f=a[k][j]/r[j]
   if f:a[k]=[x-f*y for x,y in zip(a[k],r)]
  nr+=1
 return nr
pure=[p for p in P if sum(p)==16];ord=[p for p in P if sum(p)<16]
assert len(pure)==4
runs=[]
for p in [None,*pure]:
 sel=[]
 for v in sorted(ord+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs.append(list(map(sum,sel)))
assert runs==json.load(open('cap.json'))['runs'] and max(map(sum,runs))==110
P0=[p for p in P if p[-1]==0];pure0=[p for p in P0 if sum(p)==16];ord0=[p for p in P0 if sum(p)<16]
runs0=[]
for p in [None,*pure0]:
 sel=[]
 for v in sorted(ord0+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs0.append(list(map(sum,sel)))
assert max(map(sum,runs0))==N
print('Exact rank caps:',runs,'ordinary caps:',runs0,flush=True)
c=0
for n in range(1,13):
 for x in vectors(n):
  if x[-1]>1 or dot(x,R)%16:continue
  y=[dot(u,x) for u in U];z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 12:',c,flush=True)
a=[[0]*16 for _ in range(N+1)];a[0][0]=1
for r in R[:-1]:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(16):b[n][s]+=b[n-1][(s-r)%16]
 a=b
v=[a[0][0]]+[a[n][0]+a[n-1][8] for n in range(1,N+1)]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:],flush=True)
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:counts[-1][0]+1])
 print('All primary sweep counts matched independently.',flush=True)
```
