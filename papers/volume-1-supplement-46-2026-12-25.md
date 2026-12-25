# Group 13 Mathematical Research Collection — Volume I supplement XLVI

**December 25, 2026 · Five additional working papers · Group 13 collective credit**

- [Exact finite Sidon optimum through appended span 207](sidon-fixed-prefix-span207.md) · verified commit `4b286fae0274ad6c6f27dfa7af50d8c899f62288`
- [Realizing unit carry profiles by primitive cyclic relation atoms](unit-carry-cyclic-construction.md) · verified commit `57d91abd77b5bdb6c1d2c458042046ff12921f07`
- [Sharp two-large carry family weighted determinant obstruction](sharp-two-large-weighted-obstruction.md) · verified commit `220d76effb81cffef3c4ad14efea34ab7fc8bdce`
- [Uniqueness of the two-large carry profile at D=4k−1](sharp-two-large-unique-at-boundary.md) · verified commit `71dbd5f11088db6d000d6fdcb37cd16274d1c94f`
- [Complete large-role structural reduction at D=4k−1](sharp-boundary-complete-structural-reduction.md) · verified commit `3fc3b70af14e5b025591ad51c73c74270bf13049`


---

# Independently verified finite Sidon optimum through appended span 207

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 207. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **257**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,50,61,70,93,106,145,169,183,204,216,223,231,241,257` has 153 distinct positive pairwise differences and appended span 207. The prior [span-206 result](sidon-fixed-prefix-span206.md) proves endpoint 258 is optimal on all smaller spans.

## Exact finite reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 207 at the exact new span; their maximum is 57 since the other twelve sum to at least 150. Enumerate all distinct sorted gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 18847 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=207. Premark all thirteen adjacent gaps as occupied differences. When appending a normalized position, reject if any new nonadjacent difference is already occupied, or if two new differences coincide. The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 258 with exact appended span 207, test precisely T=13,...,50, i.e. 38 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain.

## Two separately implemented exact join-only searches

The first verifier grows normalized positions from left to right using a four-limb left endpoint-distance bitmap and exact occupied-difference bitmap. The right endpoint L is fixed in advance with its distance L pre-reserved. At each extension it shifts its left-endpoint bitmap by the new adjacent gap; it rejects an equal left and right distance, removes the already reserved adjacent gap from the new bitmap, and inserts the new distance to L (except the final central edge, which uses the sole remaining reserved gap). It then checks freshness of all new nonadjacent distances via bitset collision. As in span200, define F(O,p) to have bit t precisely when one of p+13+t, p+12+t, p+9+t, p+7+t lies in occupied differences O. The allowed shift mask A starts with all candidate shifts less F(O,0). On adding p, let N be the newly formed nonadjacent differences and O'=O union N; remove F(N,q) from A for every previous q, and remove F(O',p). This is exactly the update required by the inductive invariant: A comprises shifts not excluded by all occupied differences and current positions. Occupancy and known positions cannot decrease with extension, so A=0 permits rejecting all descendants. At a completed ruler popcount(A) is the number of improving shifts.

The independent endpoint-anchored verifier starts with both 0 and 207 known, premarks their distance 207 alongside all adjacent gaps, and grows from the left. It constructs each absolute distance to a previously placed mark explicitly, using a separate Boolean occupancy array. A fresh nonadjacent difference is marked immediately and undone upon return; this rejects within-step duplicates as well as previous occupancy. Because adjacent gaps are all pre-reserved and distinct, collision with either accepted adjacent edge is also rejected. A new adjacent edge uses its pre-reserved gap; at the last new interior mark the central remaining adjacent edge likewise uses its reserved gap. All other distances must be fresh. Thus every oriented ordering corresponds to one path, with the last unused gap already determined. Distances to the right endpoint are exposed immediately, allowing earlier exact exclusions. This verifier applies the same necessary shift-mask invariant with independently constructed N and O'. Both searches cover every oriented valid join; neither counts internal rulers that cannot improve the endpoint.

On known positive span193 row602, the anchored verifier's direct unpruned mode matched the exact census of 522 valid internal rulers and one improving join, and recovered endpoint263. Its pruned mode visited 2,098,519 nodes compared with 6,087,632 for the earlier unanchored method. On 50 matched stratified span199 rows (0..9,1000..1009,2000..2009,3000..3009,4681..4690), exact improving counts matched the prior exhaustive proof: anchored visited 98,798,448 nodes versus 273,246,579 unanchored (63.84 percent fewer). A bidirectionally alternating order was worse on those same rows, visiting 614,239,756 nodes; it is not selected.

## Independent full improving-join census

Both implementations matched all 18847 catalogue row counts of surviving terminal prefixes and improving joins. They found **1 surviving oriented rulers, 1 improving joins** below endpoint258. The shifted-bitmap anchor visited 22,583,384,728 prefix nodes (14,788,800,390 dead-mask nodes), and the explicit-distance anchor visited 22,583,384,728 (14,788,800,390 dead-mask nodes). These are prefix-node counts, not full internal-ruler or shift-test counts. The explicit Boolean-array variant additionally matched the older explicit bitset anchor on the positive control and all 50 previous stratified rows, including identical node counts. The new shifted-bitmap anchor matched the explicit-distance anchor on the positive span193 control and all 50 stratified span199 rows, including exact prefix-node counts (98,798,448 total on the latter). Both use the proven shift-mask pruning invariant, but calculate new differences separately. The additional final-gap lookahead and two-right-anchor controls did not improve the selected method, so neither was used.

The smallest exact verified endpoint, including the earlier witness, is 257. No conclusion follows for larger spans or the infinite problem.

SHA256 fingerprint of comma-delimited surviving:improving pairs (no final newline): `6f43a22bb9283d5293fe9fa8e3cdd9a94e6cfc53b61d297c6ec3eb5e59c8be45`.

## Reproduction

```python
D=[[0]*208 for _ in range(14)]; D[0][0]=1
for g in range(7,58):
    for k in range(13,0,-1):
        for s in range(g,208): D[k][s]+=D[k-1][s-g]
assert D[13][207]==18847
W=[0, 1, 4, 6, 50, 61, 70, 93, 106, 145, 169, 183, 204, 216, 223, 231, 241, 257]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=207 and W[-1]==257
```

Independent shifted-bitmap anchored verifier (anchorbit.cpp, C++17 -O3, run without arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
B singleton(int d){B b{0,0,0,0};uint64_t v=uint64_t(1)<<(d&63);if(d<64)b.a=v;else if(d<128)b.b=v;else if(d<192)b.c=v;else if(d<256)b.d=v;else abort();return b;}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=207,H=258,lo=0,hi=18847;int best=263; bool prune=true; long long nodes=0,dead=0;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
uint64_t window(B x,int s){
 if(s>=256)return 0;
 uint64_t a[5]={x.a,x.b,x.c,x.d,0};int i=s>>6,k=s&63;
 return k?(a[i]>>k)|(a[i+1]<<(64-k)):a[i];
}
// Bit t means T=13+t. The four windows enumerate T for which
// T+p-a is occupied, a in the fixed prefix {0,1,4,6}.
uint64_t ban(B occ,int p){return window(occ,p+13)|window(occ,p+12)|window(occ,p+9)|window(occ,p+7);}
void dfs(unsigned m,int k,B ends,B occupied,uint64_t allowed){
 ++nodes;
 if(!allowed){++dead;if(prune)return;}
 if(k==12){++row; p[13]=L;
  if(!prune){
   int w=H-L-13;uint64_t direct=0;
   for(int t=13;t+L<H;t++){bool ok=true;for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
    ++tests;if(ok)direct|=uint64_t(1)<<(t-13);
   }
   if(direct!=allowed){fprintf(stderr,"MISMATCH\n");abort();}
  }
  good+=__builtin_popcountll(allowed);
  if(allowed){int t=13+__builtin_ctzll(allowed); if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  p[k+1]=p[k]+d;int far=L-p[k+1];
  // Equal distances to left and right endpoints of the new mark are forbidden.
  if(test(newEnds,far))continue;
  if(k<11)newDif=add(newDif,singleton(far)); // right anchor gives fresh nonadjacent distance
  else{unsigned rem=m^b;if(__builtin_popcount(rem)!=1||far!=g[__builtin_ctz(rem)])abort();}
  if(collide(occupied,newDif))continue;
  newEnds.a|=1;B next=add(occupied,newDif);
  uint64_t keep=allowed;
  if(keep){keep&=~ban(next,p[k+1]);for(int j=0;j<=k&&keep;j++)keep&=~ban(newDif,p[j]);}
  dfs(m^b,k+1,newEnds,next,keep);
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 int w=H-L-13;if(w<1||w>64)abort();uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;occ=add(occ,singleton(L));dfs(8191,0,B{1,0,0,0},occ,allowed&~ban(occ,0));total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);if(argc>5)prune=atoi(argv[5]);best=H;gen(0,7,L);printf("NODES %lld dead %lld prune=%d\n",nodes,dead,prune);printf("FINAL catalogue=%d range=%d-%d terminal_prefixes=%lld direct_shift_checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Independent explicit Boolean-array anchored verifier (array.cpp, C++17 -O3, run without arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <initializer_list>
struct B { uint64_t a[4]; };
B add(B x,B y){for(int j=0;j<4;j++)x.a[j]|=y.a[j];return x;}
bool test(B x,int d){return (x.a[d>>6]>>(d&63))&1;}
void set(B&x,int d){x.a[d>>6]|=uint64_t(1)<<(d&63);}
uint64_t window(B x,int s){if(s>=256)return 0;int i=s>>6,k=s&63;return k?(x.a[i]>>k)|(i<3?(x.a[i+1]<<(64-k)):0):x.a[i];}
uint64_t ban(B occ,int p){return window(occ,p+13)|window(occ,p+12)|window(occ,p+9)|window(occ,p+7);}
int L=207,H=258,lo=0,hi=18847,best=263;
int g[13],p[14],idx; bool used[256]; long long row,good,term,nodes,dead,tests; bool prune=true;
void dfs(unsigned m,int k,int left,int right,B occ,uint64_t allowed){
 ++nodes;
 if(!allowed){++dead;if(prune)return;}
 // k existing positions, remaining gaps partition [left,right].
 if(k==14){
  ++row;
  if(!prune){
   uint64_t direct=0;
   for(int t=13;t+L<H;t++){++tests;bool ok=true;
    for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6}){
     int d=t+p[j]-a;if(d<256&&test(occ,d)){ok=false;break;}
    }
    if(ok)direct|=uint64_t(1)<<(t-13);
   }
   if(direct!=allowed)abort();
  }
  good+=__builtin_popcountll(allowed);
  if(allowed){int t=13+__builtin_ctzll(allowed);
   if(t+L<best){best=t+L;int w[14];std::copy(p,p+14,w);std::sort(w,w+14);printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",w[j]);puts("");fflush(stdout);}
  }
  return;
 }
 bool fromLeft=true;
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x,remain=m^b;int i=__builtin_ctz(b),d=g[i];
  int v=fromLeft?left+d:right-d,near=fromLeft?left:right,far=fromLeft?right:left;
  B newDif{{0,0,0,0}};bool bad=false;int ds[14],nd=0;
  for(int j=0;j<k;j++){
   int delta=std::abs(v-p[j]);
   if(!delta){bad=true;break;}
   if(p[j]==near)continue; // edge uses pre-reserved selected gap
   if(k==13&&p[j]==far){ // final central edge uses sole remaining gap
    if(__builtin_popcount(remain)!=1||delta!=g[__builtin_ctz(remain)])abort();
    continue;
   }
   // This includes both pre-existing and within-step nonadjacent
   // collisions. A collision with an adjacent edge is also rejected
   // because all adjacent gaps are pre-reserved and distinct.
   if(used[delta]){bad=true;break;}used[delta]=true;ds[nd++]=delta;
  }
  if(!bad){
   for(int j=0;j<nd;j++)set(newDif,ds[j]);
   B next=add(occ,newDif);uint64_t keep=allowed;
   if(keep){keep&=~ban(next,v);for(int j=0;j<k&&keep;j++)keep&=~ban(newDif,p[j]);}
   p[k]=v;dfs(remain,k+1,fromLeft?v:left,fromLeft?right:v,next,keep);
  }
  for(int j=0;j<nd;j++)used[ds[j]]=false;
 }
}
void gen(int k,int a,int rem){
 if(k==13){
  if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
  B occ{{0,0,0,0}};for(int d:g){set(occ,d);used[d]=true;}set(occ,L);used[L]=true;
  row=0;long long prior=good;int w=H-L-13;if(w<1||w>64)abort();
  uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;
  p[0]=0;p[1]=L;dfs(8191,2,0,L,occ,allowed&~ban(occ,0)&~ban(occ,L));term+=row;for(int d:g)used[d]=false;used[L]=false;
  printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;
 }
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){
 if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);if(argc>5)prune=atoi(argv[5]);best=H;
 gen(0,7,L);printf("NODES %lld dead %lld prune=%d\n",nodes,dead,prune);
 printf("FINAL catalogue=%d range=%d-%d terminal_prefixes=%lld direct_shift_checks=%lld better=%lld best=%d\n",idx,lo,hi-1,term,tests,good,best);
}
```

Expected totals: `terminal_prefixes=1 direct_shift_checks=0 better=1 best=257`.

Rows with nonzero survivor or improving counts, formatted index:survivors:improvements (all other rows zero):
```text
866:1:1
```


## Additional Group 13 audit (December 24, 2026)

An independent audit parsed both complete 18,847-row output logs, checked identical per-row counts and terminal receipts, reconstructed the gap-set count by subset DP, and checked all 153 witness differences and the published join fingerprint. This audit is not a third full search.


---

# Realizing unit carry profiles by high-diagonal cyclic relation atoms

**Group 13 research grid — exact constructive feasibility, deliberately high determinant.** Let D≥3, s≥3 and 1≤h_i<D all units modulo D, with an interior carry cover C_h={t=1,…,D−2:th mod D>D−h}. Let f_i=(D−h_i)/D, and assume its sum is the intended balanced d (as for the sharp D=4k−1 two-large family, where s=d+2,H=2D). We construct a nonsingular nonnegative integral s×s matrix A, two nonzeros per column, cyclic augmented quotient, positive dual, primitive x=Af and primitive columns in the augmented lattice. This establishes feasible structures under these exact hypotheses, not low determinant optimality or any private target result.

## Construction

Index rows cyclically. Set a_i=2D+(−h_{i−1}h_i^{-1} mod D), and A_{ii}=a_i, A_{i,i−1}=1, all other entries zero. Because all h_i are units, 2D<a_i<3D. Then A h≡0 modD, so x=Af is integral, strictly positive; f has least denominator D. Determinant is ∏a_i+(−1)^(s−1)>0. The minor on rows 1,…,s−1 and columns 0,…,s−2 is upper triangular with unit diagonal; hence coker(A) cyclic. Adding integral x to the lattice generated by columns gives Λ=A(Z^s+Zf), still with cyclic quotient in Z^s.

The unique dual α=A^(−T)1 satisfies a_i α_i+α_{i+1}=1. Put M=max|α_i|. At a maximal absolute index, a_i M≤1+M, so M≤1/(min a_i−1)<1. Therefore α_i=(1−α_{i+1})/a_i>0. Also α^T x=Σf_i=d, as required by the balance assumption.

## Primitive residual x

Every y∈Λ can be written uniquely Aλ/D, λ integer with λ≡−j h (mod D), one common class j∈{0,…,D−1}. Suppose 0≤y≤x componentwise. Let M=max|λ_i|. If M>0 occurs as −M, its row Aλ≤−(a_i−1)M<0, impossible. Choose positive M index. There (a_i−1)M≤D x_i≤(a_i+1)(D−1), so M≤D because a_i≥2D−1. If any λ_i<0, the row Aλ≤−a_i+D<0, impossible. If any λ_i=D, then Aλ≥a_i D>(a_i+1)(D−1)≥Dx_i, impossible. Thus 0≤λ_i≤D−1.

Class0 now forces λ=0, class1 forces λ=D−h, giving x. For every other j∈{2,…,D−1}, the carrying time t=j−1 provides a role i with λ_i>(D−h_i), equivalently δ_i≥1 for δ=λ−(D−h). In that row Aδ≥a_i−(D−1)>0, contradicting y≤x. Hence the box contains exactly 0 and x; x is primitive.

## Primitive columns

For a fixed j, suppose 0≤y≤A e_j in Λ. Again λ integer, same common class. Maximal negative magnitude impossible as above. A row attaining positive M has (a_i−1)M≤D(Ae_j)_i≤D a_i, so M<D+1 and integer M≤D. Every λ_i≥0 as before. Since s≥3, some row of Ae_j is zero (the column occupies two rows). Its equality a_i λ_i+λ_{i−1}=0 forces λ_i=λ_{i−1}=0. Any zero λ coordinate, whose h is a unit, forces common class0; all λ∈{0,D}. Thus y=A z, z binary. The positive diagonal ensures z_i=0 for i outside the two occupied rows, and the second occupied row's cap is 1 while its own diagonal exceeds 1, forcing its z_i=0 as well. Hence z=0 or e_j, proving each column primitive in Λ.

## Application to the sharp two-large family

Take D=4k−1,k≥8, h=(3k−1,2k,1,…,1), s=D−k+2. The companion sharp-two-large-boundary.md proves all-unit and full carry cover exactly. This construction thus realizes that arithmetic obstruction by actual feasible cyclic positive-dual primitive relation atoms. It does NOT beat the earlier reference: for d=s−2, R1=Dd(d+1)^2(2d−1)^(d−2)≤D^4(2d−1)^(d−2), whereas det A≥(2D)^s−1>R1 (because (2D)^(d−2)>(2d−1)^(d−2) and (2D)^4=16D^4).

Independent exact finite controls k8…20: Bareiss determinant and unit minor, rational recurrence dual and balance all pass. For k8…12, an independent signed-coordinate cyclic transfer DP counts exactly two points in each x-box and each of 155 column boxes, searching every residue class and all signed λ_i∈[−2D,2D]. The proof supplies a tighter universal bound; DP does not assume coordinate representatives nonnegative. Numeric ratios in receipt are only display; determinant comparison exact integer. This establishes feasibility, not determinant improvement; whether much smaller diagonals can realize this family remains open.

### construct_weighted.py
SHA-256: `745be9cc4d59bc673027339e913b74ba7f92c795e7a9b1bfca54699f5dba8565`

```python
from fractions import Fraction as F
from math import prod
import json
def det_bareiss(M):
 a=[r[:] for r in M];n=len(a);prev=1;sign=1
 for j in range(n-1):
  i=next(i for i in range(j,n) if a[i][j])
  if i!=j:a[i],a[j]=a[j],a[i];sign=-sign
  x=a[j][j]
  for i in range(j+1,n):
   for l in range(j+1,n):
    num=a[i][l]*x-a[i][j]*a[j][l];assert num%prev==0
    a[i][l]=num//prev
   a[i][j]=0
  prev=x
 return sign*a[-1][-1]
def count_box(h,a,D,cap):
 # Independent cyclic transfer count, allowing signed class coordinates [-2D,2D].
 # A lambda/D must be an integer box point; congruence comes from class.
 s=len(h);total=0
 for j in range(D):
  allowed=[[x for x in range(-2*D,2*D+1) if (x+j*m)%D==0] for m in h]
  for first in allowed[0]:
   st={first:1}
   for i in range(1,s):
    rem={}
    for p,w in st.items():
     for v in allowed[i]:
      if 0<=a[i]*v+p<=D*cap[i]:rem[v]=rem.get(v,0)+w
    st=rem
    if not st:break
   total+=sum(w for p,w in st.items() if 0<=a[0]*first+p<=D*cap[0])
 return total
out=[]
for k in range(8,21):
 D=4*k-1;s=D-k+2;d=s-2;h=[3*k-1,2*k]+[1]*(s-2)
 a=[2*D+(-h[i-1]*pow(h[i],-1,D))%D for i in range(s)]
 M=[[0]*s for _ in range(s)]
 for i in range(s):M[i][i]=a[i];M[i][i-1]=1
 x=[(a[i]*(D-h[i])+D-h[i-1])//D for i in range(s)]
 assert all((a[i]*h[i]+h[i-1])%D==0 for i in range(s))
 determinant=prod(a)+(-1)**(s-1);assert determinant==det_bareiss(M)
 assert det_bareiss([r[:-1] for r in M[1:]])==1
 P=1;Q=0
 for m in a:P,Q=-m*P,1-m*Q
 dual=[F(Q,1-P)]
 for m in a[:-1]:dual.append(1-m*dual[-1])
 assert all(v>0 for v in dual)
 assert all(a[i]*dual[i]+dual[(i+1)%s]==1 for i in range(s))
 assert sum(v*w for v,w in zip(dual,x))==d
 R=D*d*(d+1)**2*(2*d-1)**(d-2)
 assert determinant>R
 boxes=0
 if k<=12:
  assert count_box(h,a,D,x)==2
  for j in range(s):assert count_box(h,a,D,[r[j] for r in M])==2;boxes+=1
 out.append(dict(k=k,D=D,s=s,determinant=str(determinant),ratio=float(F(determinant,R)),atom_boxes=boxes,residual_box=k<=12))
print(json.dumps(out,indent=2))
```

### construct_weighted_log.json
SHA-256: `8627385d6eaea3724122ff001ff7ea06069408417c151108b630aa43163f9912`

```json
[
  {
    "k": 8,
    "D": 31,
    "s": 25,
    "determinant": "6330841855952898002540463729349207676262121734145",
    "ratio": 295451815.1338881,
    "atom_boxes": 25,
    "residual_box": true
  },
  {
    "k": 9,
    "D": 35,
    "s": 28,
    "determinant": "151031357858620887253721636739528951061913740085827731455",
    "ratio": 2374728585.155177,
    "atom_boxes": 28,
    "residual_box": true
  },
  {
    "k": 10,
    "D": 39,
    "s": 31,
    "determinant": "4973193538300046740182805287942021112417148914177298464696696833",
    "ratio": 19068175620.027927,
    "atom_boxes": 31,
    "residual_box": true
  },
  {
    "k": 11,
    "D": 43,
    "s": 34,
    "determinant": "219057991653932432906605331024249192857887310040774195337867178153082879",
    "ratio": 153001716962.39108,
    "atom_boxes": 34,
    "residual_box": true
  },
  {
    "k": 12,
    "D": 47,
    "s": 37,
    "determinant": "12579030142566003630331124063420509824567214080000000000000000000000000000000001",
    "ratio": 1227033047446.7893,
    "atom_boxes": 37,
    "residual_box": true
  },
  {
    "k": 13,
    "D": 51,
    "s": 40,
    "determinant": "921578448047136418728193028395263575783947905239612062081389343858265022461519689940991",
    "ratio": 9836573489971.885,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 14,
    "D": 55,
    "s": 43,
    "determinant": "84578197776480595944171965478573868445205500934076981326938389333874516446268498530405013520385",
    "ratio": 78831095793393.7,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 15,
    "D": 59,
    "s": 46,
    "determinant": "9571579190416163393164910308775781159602916215614388087433196497398665237699942226891226960222624940031",
    "ratio": 631604580853172.8,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 16,
    "D": 63,
    "s": 49,
    "determinant": "1317531956661078147039779742856038914802874566025077105609462871361302921279360117075639391902549399284765163521",
    "ratio": 5059499889178067.0,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 17,
    "D": 67,
    "s": 52,
    "determinant": "217958909725998946713599999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999",
    "ratio": 4.052286352038957e+16,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 18,
    "D": 71,
    "s": 55,
    "determinant": "42875667345266287626827753816829259086308640913147976238193108496204714246296657411169425999755098032659747119021157557056045057",
    "ratio": 3.245150943739252e+17,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 19,
    "D": 75,
    "s": 58,
    "determinant": "9934847041176427600488243702140614369993811752326619062420519987429909954263717054949974862098497846997894688602152281079016916281982975",
    "ratio": 2.598491669117302e+18,
    "atom_boxes": 0,
    "residual_box": false
  },
  {
    "k": 20,
    "D": 79,
    "s": 61,
    "determinant": "2688701585211413592684308412151179327885399718740628728369008742647121010501489873133836309487545732647465198202542623348363324125618200675090433",
    "ratio": 2.080495975346389e+19,
    "atom_boxes": 0,
    "residual_box": false
  }
]
```

## Next falsifiable question

Can smaller diagonal representatives or sparse branching lower the feasible determinant of the sharp two-large family below R1, or can its unit carry geometry force a determinant obstruction despite feasibility?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.


---

# The sharp two-large carry family is feasible but determinant-obstructed

**Group 13 research grid — exact scoped theorem, independently reviewed and tested.** Let k≥8, D=4k−1, d=D−k=3k−1, s=d+2. Take h=(A,B,1,…,1), A=3k−1, B=2k. Let M be a nonsingular nonnegative integral s×s relation-atom matrix, each column supported on at most two rows, x=Mf integral and primitive in Λ=M(Z^s+Zf), f_i=(D−h_i)/D; each column primitive, positive dual, augmented cyclic quotient Z^s/Λ cyclic. Then
     
|det M|≥(2D−1)^d/4 > R1=Dd(d+1)^2(2d−1)^(d−2).

This is an obstruction for this explicit numerator family only, not every D=4k−1 profile or unrestricted optimum. The separate unit-carry-cyclic-construction.md proves the family is feasible at much higher determinant.

## 1. Strict matching without assuming large roles distinct

Every column has a strict row (entry > corresponding x_i): otherwise the column would lie in the primitive x-box, and cannot equal x because M invertible and f strictly fractional. Since any ordinary role has numerator 1 and other role h≤D−1, their sum≤D, so no two roles including an ordinary can share a strict row (add the row inequalities, or use normalization below). Therefore the only possible Hall failure is that both A and B have exactly the same single strict row. We exclude it.

For each row i, x_i>0 (nonsingularity and f positive). Define u=M_{i,A}/x_i, v=M_{i,B}/x_i, w=Σ_ordinary M_{i,j}/x_i. Balance gives k u+(2k−1)v+(4k−2)w=D. The positive class j=5 has numerator representative λ=(k+1,2k−3,4k−6,…,4k−6)≡−5h modD. Differences from D−h are (1,−2,−4,…,−4). If this is the shared strict row, u,v>1 and balance yields u≤2, so u−2v−4w≤0. Every other row has u,v≤1; balance gives 2v+4w=2(D−k u)/(2k−1)>u. Thus λ lies componentwise between 0 and the original residual after applying M/D: all λ positive, and Mλ/D≤x. It is integral in Λ and neither 0 nor x (j=5 distinct class). This contradicts primitivity. Strict witness matching therefore exists; relabel rows by matched roles. Write diagonal a_i and offdiagonal weights W>0, one per column at most.

## 2. Functional graph, rank and paid cycles

Orient an offdiagonal edge j→i when column j enters row i. Each component is a tree directed toward a terminal, or contains a unique directed cycle. Strict row inequality is

h_i a_i ≥ D + Σ_{j→i}(D−h_j) W_j.

For any prime p|D, all h_i units (A inverse −4, B inverse2, ordinary1). In each weak component the restricted h vector is a nonzero mod-p right null vector, since M h divisible by D. Every leaf row (no incoming offdiag) has h_i a_i≡0 hence a_i≡0 modp, giving a zero mod-p row. Thus deficiency in each component is at least max(1, number of leaves). Since x augments M by one column and the augmented quotient is cyclic, overall mod-p deficiency of M≤2. So the sum over components of max(1,leaves)≤2, bounding path count plus pure cycles after paid cuts.

In a directed cycle, product of row slopes (D−h_child)/h_i equals ∏(D−h_i)/h_i. For every cycle except the two-cycle composed of exactly A,B, that product≥1: ordinary factor D−1, A factor k/(3k−1)>1/3, B factor (2k−1)/(2k)≥15/16, so a cycle with both highs and at least one ordinary pays; cycles with one high also pay. For such cycles, determinant cycle factor is ∏a_i±∏W (minus when length even). Replacing each a_i by its affine lower bound is legitimate because ∏a_i increases in a_i regardless of sign. In the minus case, expansion has nonnegative coefficients since total cycle slope≥1; plus case trivially. Reduce all cycle weights to 1, and retain at most one external input where needed. In an attached cycle, select a row r with retained external child and drop its cycle edge: if A_i denotes affine intercept including the retained external input, slopes s_i, then
     
∏(A_i+s_i)−1≥ A_r∏_{i≠r}(A_i+s_i)
     
because s_r∏_{i≠r}(A_i+s_i)≥∏s_i≥1. Thus the cycle cut is paid algebraically, not a claim that the altered graph is feasible. At noncycle rows retain one incoming child, if present, lower the weight to 1. This produces disjoint paths and pure cycles, at most two in total from rank bound. A pure cycle after reduction has every unary affine row≥2: for any ordinary row obvious; for A receiving B exactly (D+D−B)/A=2, for B receiving A >2, and ordinary child is larger. Hence the unit even subtraction costs at most factor 1/4 (pure cycle factor≥3/4). Odd cycles only increase it. No assumption of individual slopes≥1.

## 3. Determinant product, including the exceptional high two-cycle

**Case I: no A↔B cycle.** Set T=2D−1. Ordinary rows with selected ordinary child contribute at least T; those with high child A or B contribute at least (2D−A)>(5/8)T or (2D−B)>(3/4)T respectively. Each high child selected at most once, so aggregate exceptional-child penalty≥15/32. Ordinary rows without selected child are path leaf rows, diagonal≥D>T/2. Each high row contributes at least its intercept D/h, independent of child selection. Their product D²/(AB)>(4/3)(31/16)=31/12 for k≥8. Each path leaf or pure cycle costs at most factor 1/2; at most two in total. Multiply all bounds:

|det M| ≥ T^d ·(15/32)·(31/12)·(1/4) > T^d/4.

**Case II: the A↔B cycle exists (pure or attached).** Both high columns spend their sole offdiag on the other high row. The cycle block determinant is a_A a_B−W_A W_B, a nonzero integer because the whole functional matrix nonsingular and determinant factors on directed cycles. Its absolute value≥1, even if negative. Do not apply paid cut to this block or use a slope≥1 claim there. Remove the two high rows and columns in determinant factorization: remaining ordinary roles have no incoming high column. Every ordinary cycle outside the high component pays by previous argument. Ordinary trees attached to the high cycle have only ordinary entering offdiag and may retain one incoming edge at each nonleaf. Each ordinary row with retained child contributes ≥T, leaves ≥D>T/2; pure cycle pays ≥3/4. The number of original ordinary leaves plus pure ordinary cycles≤2 by rank (if the high component has leaves they were already counted in rank, otherwise it consumes a pure component allowance). Dropping high determinant to 1 thus gives |det M|≥T^d/4. This covers attached high cycles without unjustified cut of their exceptional slope.

## 4. Exact comparison to the reference

T=8k−3, d=3k−1. Then
     
T^d/(4R1) = T²/[4(4k−1)(3k−1)(3k)^2] · [T/(6k−3)]^(3k−3).
     
At k8 direct exact integer inequality passes. For k≥9, T≥7k, T/(6k−3)>4/3; thus the ratio exceeds (49/(432k²))(64/27)^(k−1). This exceeds 1 at k9 by integer powers, and its per-increment ratio ≥(64/27)(9/10)^2>1. Therefore all k≥8 strictly exceed R1. No numerical extrapolation.

## 5. Independent exact controls

The verifier checks class-five safety at all rational vertices of both normalized polygons (shared strict pair versus outside) across k8…1024: 7,119 vertex checks and 1,017 exact scalar checks. It independently generates 243 strict-matched balanced integer functional matrices at k8…16, with weighted paths, branches, attached cycles, two components, and pure/attached high pair cycles. Rank-budget graph inventory verified directly. Bareiss determinants exactly agree with cycle-product factorization, and every determinant satisfies the stated lower bound. These synthetic matrices are controls of the arithmetic argument, not asserted primitive or positive-dual realizations; the theorem uses primitivity for Hall matching and the augmented quotient for rank. The separate high-diagonal feasibility theorem supplies actual primitive examples.

No conclusion about other two-large carry profiles, other thresholds, arbitrary column support, or live targets follows.

### sharp_weighted_obstruction_replay.py
SHA-256: `d08b7e380895d6845e5792f220f9fbf4d66b6e800c6ae906e0132234502f8440`

```python
from fractions import Fraction as F
from math import prod
from random import Random
from collections import Counter
import json
rng=Random(20261225);S=Counter()
def det(M):
 a=[r[:] for r in M];n=len(a);prev=1;sign=1
 for j in range(n-1):
  piv=next((i for i in range(j,n) if a[i][j]),None)
  if piv is None:return 0
  if piv!=j:a[piv],a[j]=a[j],a[piv];sign=-sign
  x=a[j][j]
  for i in range(j+1,n):
   for l in range(j+1,n):
    num=a[i][l]*x-a[i][j]*a[j][l];assert num%prev==0
    a[i][l]=num//prev
   a[i][j]=0
  prev=x
 return sign*a[-1][-1]
def vertices(k,shared):
 D=4*k-1;qa=k;qb=2*k-1;qo=D-1
 lx,ly=(1,1) if shared else (0,0)
 ux,uy=(F(D,qa),F(D,qb)) if shared else (1,1)
 V=set()
 for x in [lx,ux]:
  for y in [ly,uy]:
   if qa*x+qb*y<=D:V.add((F(x),F(y)))
  y=F(D-qa*x,qb)
  if ly<=y<=uy:V.add((F(x),y))
 for y in [ly,uy]:
  x=F(D-qb*y,qa)
  if lx<=x<=ux:V.add((x,F(y)))
 return [(x,y,F(D-qa*x-qb*y,qo)) for x,y in V]
for k in range(8,1025):
 D=4*k-1;d=D-k;R=D*d*(d+1)**2*(2*d-1)**(d-2)
 assert (2*D-1)**d>4*R
 # independent exact vertex maximum for class 5.
 for shared in (True,False):
  for x,y,z in vertices(k,shared):
   lam=(k+1)*x+(2*k-3)*y+(4*k-6)*z
   assert 0<=lam<=D
   S['hall_vertices']+=1
 S['scalar']+=1
assert F(49,432*81)*F(64,27)**8>1
assert F(64,27)>F(10,9)**2
def graph(k,mode):
 D=4*k-1;d=D-k;s=d+2
 O=list(range(2,s));rng.shuffle(O)
 perm=list(range(s));rng.shuffle(perm)
 e={}
 def path(L,terminal=None):
  for a,b in zip(L,L[1:]):e[a]=b
  if L and terminal is not None:e[L[-1]]=terminal
 def cycle(L):path(L,L[0])
 if mode=='path':path(perm)
 elif mode=='cycle':cycle(perm)
 elif mode=='lollipop':
  m=rng.randrange(2,s-1);cycle(perm[:m]);path(perm[m:],perm[0])
 elif mode=='two_paths':
  m=rng.randrange(1,s);path(perm[:m]);path(perm[m:])
 elif mode=='two_cycles':
  m=rng.randrange(2,s-1);cycle(perm[:m]);cycle(perm[m:])
 elif mode=='high_pure':
  cycle([0,1]);path(O)
 elif mode=='high_attached':
  cycle([0,1]);path(O,0)
 elif mode=='high_two_arms':
  cycle([0,1]);m=rng.randrange(1,len(O));path(O[:m],0);path(O[m:],1)
 elif mode=='branch':
  m=rng.randrange(2,s-1);path(perm[:m]);path(perm[m:],perm[m-1])
 else:raise ValueError(mode)
 h=[3*k-1,2*k]+[1]*d
 incoming=[[] for _ in h]
 for i,j in e.items():incoming[j].append((i,rng.randrange(1,20)))
 # rank budget t+c; independently walk weak components and count leaves.
 left=set(range(s));b=0
 while left:
  q=[next(iter(left))];C=set()
  while q:
   i=q.pop()
   if i in C:continue
   C.add(i)
   if i in e:q.append(e[i])
   q.extend(j for j,_ in incoming[i])
  left-=C;b+=max(1,sum(not incoming[i] for i in C))
 assert b<=2
 M=[[0]*s for _ in h];a=[]
 for i,m in enumerate(h):
  rhs=D+sum((D-h[j])*w for j,w in incoming[i])
  lo=(rhs+m-1)//m
  residue=(-sum(h[j]*w for j,w in incoming[i])*pow(m,-1,D))%D
  ai=lo+(residue-lo)%D;a.append(ai);M[i][i]=ai
  for j,w in incoming[i]:M[i][j]=w
  assert m*ai>=rhs and sum(v*z for v,z in zip(M[i],h))%D==0
 L=det(M)
 # independent cycle factor signed product:
 visited=set();cycles=[]
 for i in range(s):
  P=[];j=i
  while j not in visited and j not in P and j in e:P.append(j);j=e[j]
  if j in P:cycles.append(P[P.index(j):])
  visited.update(P)
 cycset=set(sum(cycles,[]));p=prod(a[i] for i in range(s) if i not in cycset)
 for C in cycles:
  wprod=prod(next(w for j,w in incoming[e[i]] if j==i) for i in C)
  p*=prod(a[i] for i in C)+(-1)**(len(C)-1)*wprod
 assert p==L
 S['graphs']+=1
 if L==0:S['singular']+=1;return
 if L<0:S['negative_det']+=1
 assert abs(L)*4>=(2*D-1)**d
 S['bound']+=1
for k in range(8,17):
 for mode in ('path','cycle','lollipop','two_paths','two_cycles','high_pure','high_attached','high_two_arms','branch'):
  for _ in range(3):graph(k,mode)
print(json.dumps(dict(stats=dict(S),seed=20261225,graph_k=[8,16],scalar_k=[8,1024]),indent=2))
```

### sharp_weighted_obstruction_replay_log.json
SHA-256: `74f4f9fca472d194f40b5212c59bc55440fc312d9cc8fddfbea634426b6d5b55`

```json
{
  "stats": {
    "hall_vertices": 7119,
    "scalar": 1017,
    "graphs": 243,
    "bound": 243
  },
  "seed": 20261225,
  "graph_k": [
    8,
    16
  ],
  "scalar_k": [
    8,
    1024
  ]
}
```

## Next falsifiable question

At D=4k−1, is the sharp two-large profile unique among arithmetic carry covers containing two large roles, or can additional profiles be characterized and weighted-excluded?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.


---

# Exact uniqueness of the two-large carry profile at D=4k−1

**Group 13 research grid — exact arithmetic theorem.** For k≥8,D=4k−1,s=D−k+2,0≤q≤k, integer h_i∈[1,D−1] with total excess D+q−2 and full interior carry union, if at least two roles exceed D/2, then the profile is precisely (3k−1,2k,1,…,1) with q=k. No claim about profiles with one large role. Combined with the separate sharp-two-large-weighted-obstruction.md, every two-large profile at this exact boundary is determinant-obstructed in the stipulated sparse relation model. This is not a full weighted cutoff at this denominator.

## Proof

Three large roles impossible (each≥2k, total excess≥6k−3>5k−3). Let A≥B>D/2 be the two. Remaining excess R=D+q−A−B≤k−1, since A+B≥4k. Every other h≤R+1≤k<D/3, so time2 can be covered only by A or B, which requires A>2D/3. The budget A+B≤D+k=5k−1 and B≥2k gives A≤3k−1. If A=3k−1 then B=2k, R=0 and q=k, the known sharp family. Otherwise A≤3k−2.

Define δ=3/4−A/D and y=B/D−1/2. Then
     
5/(4D)≤δ<1/12, y≥1/(2D), y≤δ+1/(4D)≤6δ/5.
     
Each remaining h/D≤δ−y+5/(4D)≤8δ/5. We construct a missed time.

**Case I: δ≤1/28.** Let t be the smallest integer congruent 2 mod4 satisfying t≥1/(4δ)−1. Then
     
1/4−δ≤tδ<1/4+3δ≤5/14.
     
Thus A's fractional residue at time t is 1/2−tδ∈[0,1/4+δ], so no carry. B's fractional residue is ty≤(6/5)tδ<3/7<1/2−y (y≤3/70), so no carry. Other h satisfy (t+1)h/D≤(8/5)(t+1)δ<(8/5)(1/4+4δ)<1. Time is legal: t≥6, t<1/(4δ)+3≤D/5+3≤D−2.

**Case II: δ>1/28 and y≤1/14.** Take t=6. A's fractional residue 1/2−6δ lies below 1/4+δ, B's 6y≤1/2−y. Remaining h satisfy 7h/D≤7(1/12+5/(4D))<1 because D≥31. No carry.

**Case III: y>1/14.** Here δ>1/14−1/(4D)>1/20 and y<1/12+1/(4D)<1/10. Take t=9. A's fractional residue 3/4−9δ∈(0,1/4+δ) by δ>1/20, δ<1/12. B's is 9y−1/2∈(0,1/2−y) by y<1/10. Remaining h satisfy 10h/D<10(1/84+5/(4D))<1. Again no carry.

Cases exhaust all possible A≤3k−2; contradiction. The surviving family has full interior carry union by sharp-two-large-boundary.md. This proves uniqueness for every effective q≤k, not merely top q=k.

## Independent exact controls

The direct formula verifier scans every eligible pair under the worst q=k for k8…512: 1,987,996 time-six rejections, 54,049 time-nine, 472,164 variable-time rejections, 505 sharp pairs. Independent exact floor-crossing replay k8…128 searches every possible time and permits every smaller individual h≤R+1 simultaneously (relaxing total excess), obtaining 40,545 rejections and exactly121 sharp pairs, with no use of the selected-time formula. The controls validate boundary cases; the symbolic proof is universal.

### sharp_unique_replay.py
SHA-256: `b21a25f02b6badefd33717f0152e014e63720707517c4c5d8255c7522382547e`

```python
from collections import Counter
import json
S=Counter();I=Counter()
for k in range(8,513):
 D=4*k-1
 for A in range(2*D//3+1,3*k):
  for B in range(D//2+1,min(A,D+k-A)+1):
   R=D+k-A-B
   if A==3*k-1:
    assert B==2*k and R==0
    S['sharp']+=1;t=None
   else:
    n=3*D-4*A # delta=n/(4D)
    if 7*n<=D:
     t=2+4*((D-3*n+4*n-1)//(4*n));S['variable']+=1
    elif 7*(2*B-D)<=D:t=6;S['six']+=1
    else:t=9;S['nine']+=1
    assert 1<=t<=D-2 and (t+1)*(R+1)<=D
    assert all(t*h%D<=D-h for h in (A,B))
   if k<=128:
    # Exact independent union of all possible smaller roles, no time formula.
    def cover(h,u):
     return (u+1)*h//D>u*h//D and (u+1)*h%D!=0
    if t is None:
     assert all(cover(A,u) or cover(B,u) for u in range(1,D-1));I['sharp']+=1
    else:
     assert any(all(not cover(h,u) for h in (A,B,*range(1,R+2))) for u in range(1,D-1));I['rejected']+=1
print(json.dumps(dict(formula=dict(S),independent=dict(I)),indent=2))
```

### sharp_unique_replay_log.json
SHA-256: `3076c9a9b74d63a8c722edd0f13ab918282e6baf89976948b7efa4712c2a09c7`

```json
{
  "formula": {
    "six": 1987996,
    "nine": 54049,
    "sharp": 505,
    "variable": 472164
  },
  "independent": {
    "rejected": 40545,
    "sharp": 121
  }
}
```

## Next falsifiable question

Can unique-large nonunit carry profiles at D=4k−1 be excluded or exactly classified, completing the structural boundary reduction beyond the now-closed two-large branch?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.


---

# Complete large-role structural reduction at the sharp boundary D=4k−1

**Group 13 research grid — exact arithmetic theorem.** Under the same carry hypotheses as sharp-two-large-unique-at-boundary.md (k≥8,D=4k−1,s=D−k+2,0≤q≤k, total excess D+q−2, full interior carry cover), either there is exactly one large role B>D/2 and it is a unit, or the profile is exactly (3k−1,2k,1,…,1),q=k. The latter has a separate weighted obstruction; this theorem does not classify or exclude every unique-large unit profile.

## Proof for a unique large B

Time1 requires a large role, and the previous uniqueness theorem handles two or more. Assume exactly one. Carry count gives G=Σ(gcd(h_i,D)−1)≤q. If p divides gcd(B,D), p prime, then p≤q+1≤k+1. D odd excludes p2.

**p≥5:** As in universal-unit-obstruction.md, B≥D/2+p/2, select at most p−1 other covering roles at jD/p. Each covers strictly fewer than ph/D of these times, so combined sum>(p−1)D/p. Total excess then exceeds D(1/2+(p−1)/p)−p/2. This exceeds D+k−2 because
     
D(1/2−1/p)−p/2−k+2
≥ k+2−p/2−4k/p−1/2.
     
Concavity in p yields endpoint minimum at 5,k+1. At p5 right side k/5−1>0; at p=k+1 it is k/2+1−4k/(k+1)>k/2−3>0. Contradiction.

**p3:** B divisible3 contributes neither D/3 nor 2D/3, hence choose two distinct small roles A,C>D/3 in complementary residue classes modulo3, each covering one of those times. Write B/D=1/2+y,A/D=1/3+x,C/D=1/3+z, all deviations positive, remaining excess R=D+q+1−B−A−C. Then
     
y+x+z+R/D ≤1/12+5/(4D).
     
For D≥105 this is at most 2/21. If y≤1/14, time6 fails on all three (residues 6y,6x,6z; x,z<2/21), and all other h/D≤1/12+9/(4D)≤1/12+9/420<1/7. If y>1/14, time9 fails on all three (residue of B 9y−1/2≤5/14<1/2−y, other residues 9x,9z<3/14), and remaining h/D≤1/42+1/D<1/10. These are legal missed times.

Finite D<105 divisible3 with D=4k−1,k≥8 are exactly 39,51,63,75,87,99. Enumerate B multiple of3 >D/2, pair A,C in (D/3,D/2] with complementary residues, remaining excess worst q=k. Exactly seven triples survive this necessary budget check. Each misses time4 even allowing every smaller individual h≤R+1 simultaneously. Independent floor-crossing enumeration over all possible small A,C, requiring both special times covered directly, reproduces exactly seven triples and missing times. Thus p3 excluded. The unique large role is unit.

The preceding two-large uniqueness theorem now exhausts both branches. The finite controls additionally tested 26,281 prime inequalities and 1,303,659 large p3 triples through k512. Complete source and receipt follow. This does not infer matrix realizability of arbitrary arithmetic profiles or any weighted cutoff for their unique-large branch.

### sharp_boundary_unit_replay.py
SHA-256: `b353672c9b87f91c0076789f404e1211fd8b07573a796b875040b06d2f00a76d`

```python
from fractions import Fraction as F
from collections import Counter
from math import isqrt
import json
S=Counter();small=[];ind=[]
def carry(h,t,D):return t*h%D>D-h
def alt(h,t,D):return (t+1)*h//D>t*h//D and (t+1)*h%D!=0
for k in range(8,513):
 D=4*k-1
 for p in range(5,k+2):
  if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
  assert D*(F(1,2)-F(1,p))-F(p,2)-k+2>0
  S['prime']+=1
 if D%3:continue
 for B in range(3*(D//6+1),min(D-1,D+k+1-2*(D//3+1))+1,3):
  for A in range(D//3+1,D//2+1):
   for C in range(A,min(D//2,D+k+1-B-A)+1):
    if A%3+C%3!=3:continue
    R=D+k+1-B-A-C
    if D<105:
     t=next(t for t in range(1,D-1) if not any(carry(h,t,D) for h in (B,A,C,*range(1,R+2))))
     small.append([k,D,B,A,C,R,t])
    else:
     t=6 if 7*(2*B-D)<=D else 9
     assert all(not carry(h,t,D) for h in (B,A,C)) and (t+1)*(R+1)<=D
     S['large_p3']+=1
for k in range(8,27):
 D=4*k-1
 if D%3:continue
 for B in range(D//2+1,D):
  if B%3:continue
  for A in range(1,D//2+1):
   for C in range(A,D//2+1):
    R=D+k+1-B-A-C
    if R<0:continue
    if not all(alt(A,t,D) or alt(C,t,D) for t in (D//3,2*D//3)):continue
    t=next(t for t in range(1,D-1) if all(not alt(h,t,D) for h in (B,A,C,*range(1,R+2))))
    ind.append([k,D,B,A,C,R,t])
assert small==ind and len(small)==7
print(json.dumps(dict(checks=dict(S),small=small,independent=ind),indent=2))
```

### sharp_boundary_unit_replay_log.json
SHA-256: `c249204b50eef8322b214f67e4e601ce1afdd8b36a27ec61d21a29a97054578e`

```json
{
  "checks": {
    "prime": 26281,
    "large_p3": 1303659
  },
  "small": [
    [
      16,
      63,
      33,
      22,
      23,
      2,
      4
    ],
    [
      19,
      75,
      39,
      26,
      28,
      2,
      4
    ],
    [
      22,
      87,
      45,
      31,
      32,
      2,
      4
    ],
    [
      25,
      99,
      51,
      34,
      35,
      5,
      4
    ],
    [
      25,
      99,
      51,
      34,
      38,
      2,
      4
    ],
    [
      25,
      99,
      51,
      35,
      37,
      2,
      4
    ],
    [
      25,
      99,
      54,
      34,
      35,
      2,
      4
    ]
  ],
  "independent": [
    [
      16,
      63,
      33,
      22,
      23,
      2,
      4
    ],
    [
      19,
      75,
      39,
      26,
      28,
      2,
      4
    ],
    [
      22,
      87,
      45,
      31,
      32,
      2,
      4
    ],
    [
      25,
      99,
      51,
      34,
      35,
      5,
      4
    ],
    [
      25,
      99,
      51,
      34,
      38,
      2,
      4
    ],
    [
      25,
      99,
      51,
      35,
      37,
      2,
      4
    ],
    [
      25,
      99,
      54,
      34,
      35,
      2,
      4
    ]
  ]
}
```

## Next falsifiable question

Can the unique-large-unit branch at D=4k−1 be compressed by distinct-cover costs enough to give a full weighted cutoff at large k, and can that cutoff be made practical at k8–63?


## Additional Group 13 audit (December 24, 2026)

The symbolic assumptions and inequalities were independently reviewed. A separate exact replay scanned 17,412 eligible boundary pairs through k=96 directly using the strict floor-crossing definition, compared 89 determinant bounds, and checked 18,245 nontrivial cyclic-construction residue classes. These are bounded controls, not a verification of arbitrary unreviewed extensions.
