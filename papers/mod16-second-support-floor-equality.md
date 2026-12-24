# Modulo-16 second maximal support: exact all-length floor equality

Group 13 · 24 December 2026 · Working paper, exact finite certificate and remainder reduction; not a priority or external peer-review claim.

**Theorem.** For the support R={1,2,3,4,5,6,8,9} in C16, every finite balanced multiset has integer maximum zero-sum partition count I(x) equal to floor(L(x)), where L is the real configuration LP over primitive nonempty balanced columns. The result covers arbitrary multiplicities, including the self-inverse residue8, and every subset and unit multiple of R. It is the second of 22 ordinary maximal opposite-free support orbits; all mod16 remains open. Coordinate order in certificates is [1, 2, 3, 4, 5, 6, 9, 8].

## Exact reductions and finite proof

The [first-support theorem and self-inverse extraction](mod16-first-support-floor-equality.md) proves that both optima decrease by exactly one when removing a pair of 8s. In an LP optimum maximizing the pair coefficient, all 8 mass may be placed into P={8,8} with coefficient x8/2: otherwise decrease a nonpair primitive containing one copy of 8 by 2δ, add δ P and δ copies of a primitive partition of the nonempty balanced residual 2A−P. Objective does not decrease but pair mass increases. Integer exchange uses two distinct nonpair groups. After extracting integer pairs, x8≤1. Choose an optimal basic solution on the remaining ordinary coordinates, keeping x8/2 on P. Even when ordinary coordinates have nonzero residue sum, the ordinary LP is feasible by this exchange, its matrix has seven rows, and an optimal basic support is linearly independent. At most one length16 pure column is positive: primitive length16 implies pure unit by adjacent swapping of prefix sums; two distinct pure units would force dual prices 1/16 and violate a shorter primitive dual constraint, as proved in the first-support paper.

Rank-bound greedy selection on ordinary primitive columns, descending by length, independently checked with rational elimination, gives these five length lists (no length16 pure, then each permitted single length16 pure): [[15, 15, 15, 14, 14, 13, 13], [16, 15, 15, 15, 14, 13, 13], [16, 15, 15, 15, 14, 14, 13], [16, 15, 15, 15, 14, 13, 13], [16, 15, 15, 15, 14, 13, 13]]. The maximum sum is 102. Removing the integer parts of ordinary LP coefficients leaves ordinary length strictly below 102, plus at most one copy of 8. Thus a fractional remainder is balanced, has residue8 multiplicity at most one, and length <= 102. Its fractional solution is optimal, as replacement by a better solution would improve the parent LP. This extends the finite proof to all lengths.

The exact primary verifier enumerates 321 primitive columns (length<=16) and checks 11 integer dual numerator rows U with denominator 48, so F(x)=min_u floor(u·x/48) upper bounds floor(L(x)). For every nonempty balanced x of length <= 102 with x8<=1 the certificate finds a primitive p<=x such that u·p<=u·x−48(F(x)−1) for all rows u. Induction gives I(x)>=F(x); weak duality gives I(x)<=floor(L(x))<=F(x), hence equality.

The tail recursion fixes the first five ordinary counts (plus x8). For a=x_6, b=x_9 with a+b=t, balance gives −3a+9t+w=0 mod16; multiply by 11 to obtain a=11(w+9t) mod16. The verifier enumerates those normalized a in [0,t], stepping by16. Independent generating-function count checks exact per-length balance counts, not just total. Coordinate and dual bitsets implement the predecessor inequalities exactly.

## Verification

Full primary and independent fresh C++ replay matched every one of 102 length rows byte-for-byte. They enumerated **3,605,000,871** nonempty balanced vectors, zero missing predecessor. Replay SHA256 e37a28f6670cbbff8b96fead7632f0401efe7bdacc300294f6ab4e091ee5dcc1. Independent exact Python catalog, dual, rank and count audit, plus direct predecessor proof on every balanced vector through length12, passed. Last four sweep rows (length, balanced vector count, zero-coordinate count, cumulative):

```text
99 195420356 133660736 2945675764
100 207203304 141413578 3152879068
101 219571897 149539895 3372450965
102 232549906 158045334 3605000871
```

## Reproduction source

Save as verify.cpp; compile g++ -O3 -std=c++17 verify.cpp -o verify and run ./verify > sweep.log.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=48,M=11,N=321,W=(N+63)/64,CAP=102;
constexpr int R[8]={1,2,3,4,5,6,9,8};
constexpr int U[M][8]={{3,6,9,12,15,18,27,24},{6,12,18,24,30,36,6,24},{9,18,27,12,21,30,9,24},{9,18,27,36,21,6,33,24},{12,24,12,24,12,24,12,24},{12,24,24,12,12,24,12,24},{19,22,25,12,15,18,11,24},{27,6,33,12,39,18,3,24},{30,12,18,24,6,36,30,24},{33,18,3,36,21,6,9,24},{39,30,21,12,3,42,15,24}};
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
  int a=(11*(w+9*t))%16;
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

Independent Python audit: save the exact JSON catalogs as data.json and cap.json, save the script as independent.py, then run python3 independent.py sweep.log. It independently enumerates the 128 raw ordinary supports and 22 orbits, regenerates primitive columns, checks dual constraints, all rank caps, small exact predecessor cases and per-length total census.

data.json:
```json
{"R":[1,2,3,4,5,6,9,8],"P":[[0,0,0,0,0,0,0,2],[0,0,0,0,2,1,0,0],[0,0,0,1,0,2,0,0],[0,0,0,2,0,0,0,1],[0,0,1,0,1,0,0,1],[0,0,1,1,0,0,1,0],[0,1,0,0,0,1,0,1],[0,1,0,0,1,0,1,0],[1,0,0,0,0,1,1,0],[0,0,0,0,0,1,2,1],[0,0,0,0,1,0,3,0],[0,0,0,4,0,0,0,0],[0,0,1,2,1,0,0,0],[0,0,2,0,2,0,0,0],[0,0,2,1,0,1,0,0],[0,1,0,1,2,0,0,0],[0,1,0,2,0,1,0,0],[0,1,1,0,1,1,0,0],[0,1,2,0,0,0,0,1],[0,2,0,0,0,2,0,0],[0,2,0,1,0,0,0,1],[0,2,1,0,0,0,1,0],[1,0,0,0,3,0,0,0],[1,0,0,1,1,1,0,0],[1,0,1,0,0,2,0,0],[1,0,1,1,0,0,0,1],[1,0,2,0,0,0,1,0],[1,1,0,0,1,0,0,1],[1,1,0,1,0,0,1,0],[2,0,0,0,0,1,0,1],[2,0,0,0,1,0,1,0],[0,0,0,0,0,4,0,1],[0,0,0,0,1,3,1,0],[0,0,0,0,3,0,1,1],[0,0,0,1,1,1,1,1],[0,0,0,1,2,0,2,0],[0,0,0,2,0,1,2,0],[0,0,1,0,0,2,1,1],[0,0,1,0,1,1,2,0],[0,0,2,0,0,0,2,1],[0,0,4,1,0,0,0,0],[0,1,0,0,0,2,2,0],[0,1,0,1,0,0,2,1],[0,1,1,0,0,0,3,0],[0,1,2,2,0,0,0,0],[0,1,3,0,1,0,0,0],[0,2,0,3,0,0,0,0],[0,2,1,1,1,0,0,0],[0,2,2,0,0,1,0,0],[0,3,0,0,2,0,0,0],[0,3,0,1,0,1,0,0],[0,4,0,0,0,0,0,1],[1,0,0,0,1,0,2,1],[1,0,0,1,0,0,3,0],[1,0,1,3,0,0,0,0],[1,0,2,1,1,0,0,0],[1,0,3,0,0,1,0,0],[1,1,0,2,1,0,0,0],[1,1,1,0,2,0,0,0],[1,1,1,1,0,1,0,0],[1,2,0,0,1,1,0,0],[1,2,1,0,0,0,0,1],[1,3,0,0,0,0,1,0],[2,0,0,1,2,0,0,0],[2,0,0,2,0,1,0,0],[2,0,1,0,1,1,0,0],[2,0,2,0,0,0,0,1],[2,1,0,0,0,2,0,0],[2,1,0,1,0,0,0,1],[2,1,1,0,0,0,1,0],[3,0,0,0,1,0,0,1],[3,0,0,1,0,0,1,0],[0,0,0,0,0,2,4,0],[0,0,0,1,0,0,4,1],[0,0,0,1,4,0,0,1],[0,0,0,2,3,0,1,0],[0,0,0,3,1,1,1,0],[0,0,1,0,0,0,5,0],[0,0,1,0,1,4,0,0],[0,0,1,0,4,0,1,0],[0,0,2,0,0,3,0,1],[0,0,2,0,1,2,1,0],[0,0,3,0,0,1,1,1],[0,0,3,0,1,0,2,0],[0,1,0,0,0,5,0,0],[0,1,0,3,0,0,2,0],[0,1,1,0,0,3,1,0],[0,1,2,0,0,1,2,0],[0,2,0,1,0,1,2,0],[0,2,4,0,0,0,0,0],[0,3,0,0,0,0,2,1],[0,3,2,1,0,0,0,0],[0,4,0,2,0,0,0,0],[0,4,1,0,1,0,0,0],[0,5,0,0,0,1,0,0],[1,0,0,0,1,3,0,1],[1,0,0,1,2,0,1,1],[1,0,0,2,1,0,2,0],[1,0,1,0,2,0,2,0],[1,0,5,0,0,0,0,0],[1,1,1,0,0,0,2,1],[1,1,3,1,0,0,0,0],[1,2,0,0,0,0,3,0],[1,2,1,2,0,0,0,0],[1,2,2,0,1,0,0,0],[1,3,0,1,1,0,0,0],[1,3,1,0,0,1,0,0],[2,0,0,1,0,0,2,1],[2,0,1,0,0,0,3,0],[2,0,2,2,0,0,0,0],[2,0,3,0,1,0,0,0],[2,1,0,3,0,0,0,0],[2,1,1,1,1,0,0,0],[2,1,2,0,0,1,0,0],[2,2,0,0,2,0,0,0],[2,2,0,1,0,1,0,0],[2,3,0,0,0,0,0,1],[3,0,0,2,1,0,0,0],[3,0,1,0,2,0,0,0],[3,0,1,1,0,1,0,0],[3,1,0,0,1,1,0,0],[3,1,1,0,0,0,0,1],[3,2,0,0,0,0,1,0],[4,0,0,0,0,2,0,0],[4,0,0,1,0,0,0,1],[4,0,1,0,0,0,1,0],[0,0,0,0,0,5,2,0],[0,0,0,3,0,0,4,0],[0,0,0,3,4,0,0,0],[0,0,1,0,0,3,3,0],[0,0,1,1,5,0,0,0],[0,0,2,0,0,1,4,0],[0,0,3,0,1,3,0,0],[0,0,4,0,0,2,0,1],[0,0,4,0,1,1,1,0],[0,0,5,0,0,0,1,1],[0,1,0,0,6,0,0,0],[0,1,0,1,0,1,4,0],[0,1,2,0,0,4,0,0],[0,1,3,0,0,2,1,0],[0,1,4,0,0,0,2,0],[0,2,0,0,0,0,4,1],[0,2,0,0,4,0,0,1],[0,3,0,2,0,0,2,0],[0,4,0,0,0,1,2,0],[0,5,2,0,0,0,0,0],[0,6,0,1,0,0,0,0],[1,0,0,3,2,0,1,0],[1,0,1,0,0,0,4,1],[1,1,0,0,0,0,5,0],[1,1,0,0,1,4,0,0],[1,3,3,0,0,0,0,0],[1,4,1,1,0,0,0,0],[1,5,0,0,1,0,0,0],[2,0,0,0,0,5,0,0],[2,0,0,3,0,0,2,0],[2,1,4,0,0,0,0,0],[2,2,0,0,0,0,2,1],[2,2,2,1,0,0,0,0],[2,3,0,2,0,0,0,0],[2,3,1,0,1,0,0,0],[2,4,0,0,0,1,0,0],[3,0,1,0,0,0,2,1],[3,0,3,1,0,0,0,0],[3,1,0,0,0,0,3,0],[3,1,1,2,0,0,0,0],[3,1,2,0,1,0,0,0],[3,2,0,1,1,0,0,0],[3,2,1,0,0,1,0,0],[4,0,0,3,0,0,0,0],[4,0,1,1,1,0,0,0],[4,0,2,0,0,1,0,0],[4,1,0,0,2,0,0,0],[4,1,0,1,0,1,0,0],[4,2,0,0,0,0,0,1],[5,0,0,0,1,1,0,0],[5,0,1,0,0,0,0,1],[5,1,0,0,0,0,1,0],[0,0,0,0,0,8,0,0],[0,0,0,0,6,0,2,0],[0,0,0,1,0,1,6,0],[0,0,1,0,0,6,1,0],[0,0,2,0,0,4,2,0],[0,0,3,0,0,2,3,0],[0,0,4,0,0,0,4,0],[0,0,5,0,1,2,0,0],[0,0,6,0,0,1,0,1],[0,0,6,0,1,0,1,0],[0,1,0,0,0,0,6,1],[0,1,4,0,0,3,0,0],[0,1,5,0,0,1,1,0],[0,2,0,2,0,0,4,0],[0,2,1,0,5,0,0,0],[0,3,0,0,0,1,4,0],[0,5,0,1,0,0,2,0],[0,8,0,0,0,0,0,0],[1,0,0,0,0,0,7,0],[1,6,1,0,0,0,0,0],[2,1,0,0,0,0,4,1],[2,4,2,0,0,0,0,0],[2,5,0,1,0,0,0,0],[3,0,0,0,0,0,5,0],[3,0,0,0,1,4,0,0],[3,2,3,0,0,0,0,0],[3,3,1,1,0,0,0,0],[3,4,0,0,1,0,0,0],[4,0,4,0,0,0,0,0],[4,1,0,0,0,0,2,1],[4,1,2,1,0,0,0,0],[4,2,0,2,0,0,0,0],[4,2,1,0,1,0,0,0],[4,3,0,0,0,1,0,0],[5,0,0,0,0,0,3,0],[5,0,1,2,0,0,0,0],[5,0,2,0,1,0,0,0],[5,1,0,1,1,0,0,0],[5,1,1,0,0,1,0,0],[6,0,0,0,2,0,0,0],[6,0,0,1,0,1,0,0],[6,1,0,0,0,0,0,1],[7,0,0,0,0,0,1,0],[0,0,0,0,0,0,8,1],[0,0,0,0,8,0,0,1],[0,0,0,1,7,0,1,0],[0,0,2,0,0,7,0,0],[0,0,3,0,0,5,1,0],[0,0,4,0,0,3,2,0],[0,0,5,0,0,1,3,0],[0,0,7,0,1,1,0,0],[0,0,8,0,0,0,0,1],[0,1,0,2,0,0,6,0],[0,1,6,0,0,2,0,0],[0,1,7,0,0,0,1,0],[0,2,0,0,0,1,6,0],[0,4,0,1,0,0,4,0],[0,7,0,0,0,0,2,0],[1,0,0,0,1,7,0,0],[2,0,0,0,0,0,6,1],[2,7,0,0,0,0,0,0],[3,5,1,0,0,0,0,0],[4,0,0,0,0,0,4,1],[4,3,2,0,0,0,0,0],[4,4,0,1,0,0,0,0],[5,1,3,0,0,0,0,0],[5,2,1,1,0,0,0,0],[5,3,0,0,1,0,0,0],[6,0,0,0,0,0,2,1],[6,0,2,1,0,0,0,0],[6,1,0,2,0,0,0,0],[6,1,1,0,1,0,0,0],[6,2,0,0,0,1,0,0],[7,0,0,1,1,0,0,0],[7,0,1,0,0,1,0,0],[8,0,0,0,0,0,0,1],[0,0,0,2,0,0,8,0],[0,0,0,2,8,0,0,0],[0,0,1,0,9,0,0,0],[0,0,4,0,0,6,0,0],[0,0,5,0,0,4,1,0],[0,0,6,0,0,2,2,0],[0,0,7,0,0,0,3,0],[0,0,9,0,1,0,0,0],[0,1,0,0,0,1,8,0],[0,1,8,0,0,1,0,0],[0,3,0,1,0,0,6,0],[0,6,0,0,0,0,4,0],[4,6,0,0,0,0,0,0],[5,4,1,0,0,0,0,0],[6,2,2,0,0,0,0,0],[6,3,0,1,0,0,0,0],[7,0,3,0,0,0,0,0],[7,1,1,1,0,0,0,0],[7,2,0,0,1,0,0,0],[8,0,0,2,0,0,0,0],[8,0,1,0,1,0,0,0],[8,1,0,0,0,1,0,0],[0,0,0,0,0,1,10,0],[0,0,6,0,0,5,0,0],[0,0,7,0,0,3,1,0],[0,0,8,0,0,1,2,0],[0,1,10,0,0,0,0,0],[0,2,0,1,0,0,8,0],[0,5,0,0,0,0,6,0],[6,5,0,0,0,0,0,0],[7,3,1,0,0,0,0,0],[8,1,2,0,0,0,0,0],[8,2,0,1,0,0,0,0],[9,0,1,1,0,0,0,0],[9,1,0,0,1,0,0,0],[10,0,0,0,0,1,0,0],[0,0,0,0,11,0,1,0],[0,0,8,0,0,4,0,0],[0,0,9,0,0,2,1,0],[0,0,10,0,0,0,2,0],[0,1,0,1,0,0,10,0],[0,4,0,0,0,0,8,0],[8,4,0,0,0,0,0,0],[9,2,1,0,0,0,0,0],[10,0,2,0,0,0,0,0],[10,1,0,1,0,0,0,0],[11,0,0,0,1,0,0,0],[0,0,0,1,0,0,12,0],[0,0,0,1,12,0,0,0],[0,0,10,0,0,3,0,0],[0,0,11,0,0,1,1,0],[0,3,0,0,0,0,10,0],[10,3,0,0,0,0,0,0],[11,1,1,0,0,0,0,0],[12,0,0,1,0,0,0,0],[0,0,12,0,0,2,0,0],[0,0,13,0,0,0,1,0],[0,2,0,0,0,0,12,0],[12,2,0,0,0,0,0,0],[13,0,1,0,0,0,0,0],[0,0,14,0,0,1,0,0],[0,1,0,0,0,0,14,0],[14,1,0,0,0,0,0,0],[0,0,0,0,0,0,16,0],[0,0,0,0,16,0,0,0],[0,0,16,0,0,0,0,0],[16,0,0,0,0,0,0,0]],"U":[[3,6,9,12,15,18,27,24],[6,12,18,24,30,36,6,24],[9,18,27,12,21,30,9,24],[9,18,27,36,21,6,33,24],[12,24,12,24,12,24,12,24],[12,24,24,12,12,24,12,24],[19,22,25,12,15,18,11,24],[27,6,33,12,39,18,3,24],[30,12,18,24,6,36,30,24],[33,18,3,36,21,6,9,24],[39,30,21,12,3,42,15,24]],"K":48}
```
cap.json:
```json
{"cap":102,"runs":[[15,15,15,14,14,13,13,9],[16,15,15,15,14,13,13,9],[16,15,15,15,14,14,13,9],[16,15,15,15,14,13,13,9],[16,15,15,15,14,13,13,9]],"runs0":[[15,15,15,14,14,13,13],[16,15,15,15,14,13,13],[16,15,15,15,14,14,13],[16,15,15,15,14,13,13],[16,15,15,15,14,13,13]]}
```
```python
from itertools import product
from math import gcd
from collections import Counter
import json,sys
D=json.load(open('data.json'));R=tuple(D['R']);K=D['K'];U=D['U'];P=[]
N=json.load(open('cap.json'))['cap']
units=[u for u in range(1,16) if gcd(u,16)==1]
A={tuple(sorted(r)) for r in product(*[(a,16-a) for a in range(1,8)])}
orbits={min(tuple(sorted(u*x%16 for x in r)) for u in units):{tuple(sorted(u*x%16 for x in r)) for u in units} for r in A}
assert len(A)==128 and len(orbits)==22 and Counter(map(len,orbits.values()))=={8:12,4:6,2:4} and sorted(orbits)[1]==R[:-1]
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
assert runs==json.load(open('cap.json'))['runs']
P0=[p for p in P if p[-1]==0];pure0=[p for p in P0 if sum(p)==16];ord0=[p for p in P0 if sum(p)<16]
runs0=[]
for p in [None,*pure0]:
 sel=[]
 for v in sorted(ord0+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs0.append(list(map(sum,sel)))
assert runs0==json.load(open('cap.json'))['runs0'] and max(map(sum,runs0))==N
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
