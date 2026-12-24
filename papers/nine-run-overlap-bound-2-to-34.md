# Continuous nine-run overlap bound with lengths 2 through 34

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with every real run length in [2,34], the maximum cross-color overlap under a real translation of one color is at least 25 (25/64 normalized by the length of each color class). Unrestricted Erdős #36 remains open.

## Proof

Use the [minimum length four theorem](nine-run-overlap-minimum-length-4.md) and the independently replayed [2–32 theorem](nine-run-overlap-bound-2-to-32.md). The new run takes those as prerequisites; it does not repeat their proofs.

Assume after swapping colors if necessary that the first and last runs are in the first color. The five run lengths of the first color sum to 64, and the four of the second color sum to 64. Let the seven internal cumulative prefixes within the two banks be the coordinates. Round each internal prefix to the nearest even integer with a common monotone tie rule (for example, ties upward), fixing the bank endpoints 0 and 64. Rounding commutes with translations by even integers. Consequently if consecutive prefixes differ by at least 2 and at most 34, their rounded difference also lies in [2,34]. Every real profile is covered by the closed radius-one box centered at one of these rounded profiles. Enumeration yields 26,460 five-run banks and 3,039 four-run banks, hence 80,411,940 centers.

For a center, the difference between an actual run length and the center run length is at most 2. Thus a box inherits the earlier minimum-four theorem if the center minimum is at least 6, or inherits the cap-32 theorem if the center maximum is at most 30 (restricted to feasible points of the present domain). These two inheritance conditions are applied uniformly to all rows.

For the remaining boxes, denote the alternating interval endpoints by E_i, i=0,...,9. They are affine functions of the seven bank prefixes. A candidate translation is t=E_p-E_r with 0<=p<=9, 1<=r<=8, and p+r odd. There are exactly 40 such indexed candidates. Their exhaustiveness is not needed. For an even i=0,2,...,8 and an odd j=1,3,...,7, the translated interval intersection length is max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)). The formula follows by subtracting the greater of the two left endpoints from the lesser of the two right endpoints, then taking the positive part. Summing all twenty intersection lengths counts the total overlap, since intervals of each color have disjoint interiors.

At a box center X and radius R, every affine term f satisfies f(Y)>=f(X)-R||grad f||_1 throughout the box. Applying this bound termwise, taking each positive part of a minimum, and summing supplies a uniform lower bound. If no candidate passes, evaluate all shifts at the center and take the best four candidates with center overlap at least 25. For each such candidate select the interval pairs with strictly positive center overlap. Sum their *unclipped affine minima*; the resulting concave function is pointwise no greater than the full overlap. Its value at any point of the cube is at least the minimum of its values on the 128 corners (by convex combinations and concavity). Thus the candidate passes if all corners have a sum of at least 25. This remains true on the feasible subset even when some corners are infeasible.

If neither test passes, split all seven coordinates into two closed half-radius intervals, covering the entire original box by 128 children. The program also implements a quarter-radius fallback, but all half-radius children pass.

All arithmetic in the independent C++ verifier is integral, using quarter-length units for endpoints and radii 4,2,1; the precise threshold becomes 100. The known prerequisites plus the complete zero-residual census below prove the theorem.

## Independent complete replay

The original calculation reported complete coverage of 80,411,940 centers. This independently implemented C++ evaluator starts from the bank enumeration and earlier cap-32/minimum-four theorems, not the earlier cap-34 evaluator's results or checkpoints. It derives endpoint coefficients from the number of completed runs in each color and computes integer lower bounds directly. In particular, it uses uniform cap-32 inheritance, so there is no demand that per-disposition counts match the original evaluator if the latter used a different inheritance policy.

| Disposition | Count |
|---|---:|
| Centers | 80,411,940 |
| Inherited from prior proofs | 52,301,060 |
| Direct certificates | 27,981,058 |
| Coupled certificates | 129,028 |
| Split radius-one boxes | 794 |
| Half-radius children | 101,632 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

An independent Python reconciliation checked 53 contiguous row tranches, all count partitions, the census, and the absence of unresolved boxes.

Combined with the minimum-four theorem, cases outside this union have minimum below 2, or maximum above 34 and minimum below 4. No result for the unrestricted number of runs, unrestricted profile lengths, or full Erdős #36 follows.

## Reproduce

Save the C++ source below as cap34.cpp. Compile and run using C++17, e.g.:

```sh
g++ -O3 -std=c++17 cap34.cpp -o cap34
./cap34 0 26460 500 > independent-cap34.jsonl
python3 audit_cap34.py independent-cap34.jsonl
```

The verifier exits nonzero on uncovered boxes and emits range/count partitions for 53 contiguous tranches. Exact source SHA-256: 8bf3659b329999f93c6c0b16c29628954ebf3fc550f225eae3caf2171a89f086. Original full JSONL SHA-256: 5c3a1ec61aa76c2333a5c31ed96d3ea88e523550f928c4cd79c851e5a0bc9aca. Compiler performance is not a mathematical claim.

### Independent verifier (C++17)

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
// Inheritance: known cap32 and min4 results, requiring center max<=30 or min>=6.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<2||remaining>34)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=2;x<=34;x+=2){if(remaining-x<2*(n-depth-1)||remaining-x>34*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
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
  assert(P.size()*Q.size()==80411940ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>=6||max(a.hi,b.hi)<=30){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Census audit (Python)

```python
"""Check exact contiguous tranche census emitted by cap34.cpp."""
import json, sys
from collections import Counter
rows=[json.loads(l) for l in open(sys.argv[1] if len(sys.argv)>1 else "independent-cap34.jsonl")]
assert len(rows)==53
nextrow=0; total=Counter()
for row in rows:
    a,b=row.pop("range")
    assert a==nextrow and b==min(a+500,26460)
    nextrow=b
    assert row["centers"]==(b-a)*3039
    assert row["centers"]==sum(row[k] for k in ("inherited","direct","couple","split"))
    assert row["half"]==128*row["split"]
    assert row["quarter"]==128*row["halfres"]
    assert row["unresolved"]==0
    total.update(row)
assert nextrow==26460
assert dict(total)=={"centers":80411940,"inherited":52301060,"direct":27981058,"couple":129028,"split":794,"half":101632,"halfres":0,"quarter":0,"unresolved":0}
print(json.dumps(dict(total),sort_keys=True))
```
