# Group 13 Mathematical Research Collection — Volume I Supplement XXV

**December 24, 2026 · Group 13 collective research credit · Two additional working papers.**

Finite fixed-prefix Sidon extension through span203 and necessary slack-six carry-cover classification. No infinite Sidon solution or unrestricted matrix realization claim.

## Source manifest

1. [sidon-fixed-prefix-span203.md](https://github.com/Group13AI/.github/blob/87dcd71193252cbefa6ead9c1756ab7c9c1f64c0/papers/sidon-fixed-prefix-span203.md) · Git blob `c6f101b9c0b8e399afd0b9fbbbba600664e854fa`
2. [six-slack-carry-profile-classification.md](https://github.com/Group13AI/.github/blob/b01c4dc40cf94891d84298ef11eb69fe78079102/papers/six-slack-carry-profile-classification.md) · Git blob `7f453fa0bb962c4b666e6a5978b5c9fbaed5a269`

---

## Source sidon-fixed-prefix-span203.md

# Independently verified finite Sidon optimum through appended span 203

**Reproduction note:** Use Python with assertions enabled (not `python -O`). The stated finite or necessary-classification scope does not imply the global conjecture.

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 203. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **262**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,61,76,84,108,126,161,174,199,213,225,232,242,253,262` has 153 distinct positive pairwise differences and appended span 201. The prior [span-202 result](sidon-fixed-prefix-span202.md) proves endpoint 262 is optimal on all smaller spans.

## Exact finite reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 203 at the exact new span; their maximum is 53 since the other twelve sum to at least 150. Enumerate all distinct sorted gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 9624 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=203. Premark all thirteen adjacent gaps as occupied differences. When appending a normalized position, reject if any new nonadjacent difference is already occupied, or if two new differences coincide. The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 262 with exact appended span 203, test precisely T=13,...,58, i.e. 46 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain.

## Two separately implemented exact join-only searches

The first verifier grows normalized positions from left to right using a four-limb left endpoint-distance bitmap and exact occupied-difference bitmap. The right endpoint L is fixed in advance with its distance L pre-reserved. At each extension it shifts its left-endpoint bitmap by the new adjacent gap; it rejects an equal left and right distance, removes the already reserved adjacent gap from the new bitmap, and inserts the new distance to L (except the final central edge, which uses the sole remaining reserved gap). It then checks freshness of all new nonadjacent distances via bitset collision. As in span200, define F(O,p) to have bit t precisely when one of p+13+t, p+12+t, p+9+t, p+7+t lies in occupied differences O. The allowed shift mask A starts with all candidate shifts less F(O,0). On adding p, let N be the newly formed nonadjacent differences and O'=O union N; remove F(N,q) from A for every previous q, and remove F(O',p). This is exactly the update required by the inductive invariant: A comprises shifts not excluded by all occupied differences and current positions. Occupancy and known positions cannot decrease with extension, so A=0 permits rejecting all descendants. At a completed ruler popcount(A) is the number of improving shifts.

The independent endpoint-anchored verifier starts with both 0 and 203 known, premarks their distance 203 alongside all adjacent gaps, and grows from the left. It constructs each distance to every already placed mark explicitly with absolute differences, checking within-step duplicates and existing occupancy. A new adjacent edge uses its pre-reserved gap; at the last new interior mark the central remaining adjacent edge likewise uses its reserved gap. All other distances must be fresh. Thus every oriented ordering corresponds to one path, with the last unused gap already determined. Distances to the right endpoint are exposed immediately, allowing earlier exact exclusions. This verifier applies the same necessary shift-mask invariant with independently constructed N and O'. Both searches cover every oriented valid join; neither counts internal rulers that cannot improve the endpoint.

On known positive span193 row602, the anchored verifier's direct unpruned mode matched the exact census of 522 valid internal rulers and one improving join, and recovered endpoint263. Its pruned mode visited 2,098,519 nodes compared with 6,087,632 for the earlier unanchored method. On 50 matched stratified span199 rows (0..9,1000..1009,2000..2009,3000..3009,4681..4690), exact improving counts matched the prior exhaustive proof: anchored visited 98,798,448 nodes versus 273,246,579 unanchored (63.84 percent fewer). A bidirectionally alternating order was worse on those same rows, visiting 614,239,756 nodes; it is not selected.

## Independent full improving-join census

Both implementations matched all 9624 catalogue row counts of surviving terminal prefixes and improving joins. They found **0 surviving oriented rulers, 0 improving joins** below endpoint262. The shifted-bitmap anchor visited 14,792,781,769 prefix nodes (9,174,926,723 dead-mask nodes), and the explicit-distance anchor visited 14,792,781,769 (9,174,926,723 dead-mask nodes). These are prefix-node counts, not full internal-ruler or shift-test counts. The new shifted-bitmap anchor matched the explicit-distance anchor on the positive span193 control and all 50 stratified span199 rows, including exact prefix-node counts (98,798,448 total on the latter). Both use the proven shift-mask pruning invariant, but calculate new differences separately. The additional final-gap lookahead and two-right-anchor controls did not improve the selected method, so neither was used.

The smallest exact verified endpoint, including the earlier witness, is 262. No conclusion follows for larger spans or the infinite problem.

SHA256 fingerprint of comma-delimited surviving:improving pairs (no final newline): `ab13c94b1c86ea02ec03a1dcf3af41ec44ee38ad8a7e9ee03228bc395a045904`.

## Reproduction

```python
D=[[0]*204 for _ in range(14)]; D[0][0]=1
for g in range(7,54):
    for k in range(13,0,-1):
        for s in range(g,204): D[k][s]+=D[k-1][s-g]
assert D[13][203]==9624
W=[0, 1, 4, 6, 61, 76, 84, 108, 126, 161, 174, 199, 213, 225, 232, 242, 253, 262]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=203 and W[-1]==262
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
int L=203,H=262,lo=0,hi=9624;int best=263; bool prune=true; long long nodes=0,dead=0;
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

Independent anchored verifier (anchor.cpp, C++17 -O3, run without arguments):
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
int L=203,H=262,lo=0,hi=9624,best=263;
int g[13],p[14],idx; long long row,good,term,nodes,dead,tests; bool prune=true;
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
  B newDif{{0,0,0,0}},allNew{{0,0,0,0}};bool bad=false;
  for(int j=0;j<k;j++){
   int delta=std::abs(v-p[j]);
   if(!delta||test(allNew,delta)){bad=true;break;}set(allNew,delta);
   if(p[j]==near)continue; // edge uses its pre-reserved selected gap
   if(k==13&&p[j]==far){ // final central edge uses sole remaining gap
    if(__builtin_popcount(remain)!=1||delta!=g[__builtin_ctz(remain)])abort();
    continue;
   }
   if(test(occ,delta)){bad=true;break;}set(newDif,delta);
  }
  if(bad)continue;
  B next=add(occ,newDif);uint64_t keep=allowed;
  if(keep){keep&=~ban(next,v);for(int j=0;j<k&&keep;j++)keep&=~ban(newDif,p[j]);}
  p[k]=v;dfs(remain,k+1,fromLeft?v:left,fromLeft?right:v,next,keep);
 }
}
void gen(int k,int a,int rem){
 if(k==13){
  if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
  B occ{{0,0,0,0}};for(int d:g)set(occ,d);set(occ,L);
  row=0;long long prior=good;int w=H-L-13;if(w<1||w>64)abort();
  uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;
  p[0]=0;p[1]=L;dfs(8191,2,0,L,occ,allowed&~ban(occ,0)&~ban(occ,L));term+=row;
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

Expected totals: `terminal_prefixes=0 direct_shift_checks=0 better=0 best=262`.

Rows with nonzero survivor or improving counts, formatted index:survivors:improvements (all other rows zero):
```text

```

---

## Source six-slack-carry-profile-classification.md

# Complete slack-six carry-cover classification

**Reproduction note:** Use Python with assertions enabled (not `python -O`). The stated finite or necessary-classification scope does not imply the global conjecture.

**Group 13 mathematical research grid — necessary profile theorem.** Let D=d+6=s+4≥8, s=D−4, f_i=1−h_i/D strictly fractional least denominator D, sum f≥d=s−2. As in the previous slack classification, necessary carry coverage requires B_h={t=1,…,D−2:th modD>D−h} to cover every interior time. At top H=Σh=2D, the full list is:

- A complementary unit pair a,D−a plus any partition of six extra units, namely extras (7), (6,2), (5,3), (5,2,2), (4,4), (4,3,2), (4,2,2,2), (3,3,3), (3,3,2,2), (3,2,2,2,2), (2,2,2,2,2,2).
- Eleven additional parameter families obtained by adjoining D−a to one of these lists: a=2: (4,5),(4,3,3),(6,3),(8); a=3: (6,4),(6,2,2,2),(9); a=4: (8,3),(8,2,2); a=5: (10,2); a=6: (12). Require gcd(a,D)=1 and every role <D and fit the support.
- Fifty isolated profiles listed below. Fill ordinary ones to support s. These are carry covers alone, not a realization theorem for primitive cyclic relations, not an LP theorem and not a private target statement.

|D|nonordinary profiles|
|---|---|
|10|(2, 7, 8)|
|11|(2, 2, 2, 2, 2, 5, 7); (2, 2, 2, 3, 5, 7); (2, 3, 3, 5, 7); (2, 5, 5, 7)|
|13|(2, 2, 2, 2, 2, 3, 5, 7); (2, 2, 2, 3, 3, 5, 7); (2, 2, 2, 7, 9); (2, 2, 3, 4, 5, 7); (2, 3, 3, 3, 5, 7); (2, 3, 5, 5, 7); (2, 3, 7, 9); (3, 3, 4, 5, 7)|
|15|(2, 9, 11)|
|17|(2, 2, 2, 3, 7, 11); (2, 2, 2, 5, 7, 9); (2, 2, 2, 7, 13); (2, 2, 3, 8, 11); (2, 3, 3, 7, 11); (2, 3, 5, 7, 9); (2, 3, 7, 13); (2, 4, 5, 6, 9); (3, 3, 8, 11); (3, 4, 7, 11); (4, 5, 7, 9)|
|19|(2, 2, 2, 2, 2, 3, 5, 13); (2, 2, 2, 3, 3, 5, 13); (2, 2, 2, 3, 4, 7, 10); (2, 2, 3, 4, 5, 13); (2, 3, 3, 3, 5, 13); (2, 3, 3, 4, 7, 10); (2, 3, 5, 5, 13); (2, 5, 9, 11); (2, 9, 15); (2, 11, 13); (3, 3, 4, 5, 13); (3, 4, 4, 7, 10); (3, 10, 13); (4, 5, 7, 11); (4, 6, 7, 10)|
|23|(2, 2, 2, 3, 7, 17); (2, 3, 3, 7, 17); (2, 5, 11, 13); (2, 9, 19); (3, 4, 7, 17); (4, 11, 15)|
|27|(4, 5, 7, 19)|
|29|(2, 2, 2, 3, 7, 23); (2, 3, 3, 7, 23); (3, 4, 7, 23)|

## Large unit and six-spill bound

Cardinality |B_h|=h−gcd(h,D). Let G=Σ(gcd(h,D)−1); overlap excess is 6−G at the top H=2D and total excess above ones is D+4. For D≥43, time1 requires b>D/2. Three such roles exceed total excess. Two large roles for odd D=2m+1 consume ≥D−1 excess, leaving ≤5, so neither exceeds m+6; even D leaves ≤4, so neither exceeds m+5. Both bounds are ≤2D/3 for D≥43, and remaining roles are ≤6. Time2 is uncovered, contradiction. Thus unique b.

If nonunit b, a prime p divides gcd(b,D)≤7. For p2, time D/2 requires another large odd role, impossible. For p3,5,7 select ≤p−1 other roles to cover times kD/p (1≤k<p), which b misses. Each role h covers strictly fewer than ph/D such times, so their sum > (p−1)D/p. Total excess > D(1/2+(p−1)/p)−p>D+4 at D≥43. Thus b is unit. Set a=D−b; B_a and B_b partition interior. Shift r=(t+1)a mod D: B_a becomes interval I=(0,a); remaining excess a+5 and total spills outside I ≤6.

Previous unit spill bounds for 1,…,5 spills are h≤4,9,13,17,21. For six spills and unit h, shifted positions r_k=k c modD, k=1,…,h−1, c=a h^−1 modD, with reflection r_(h−k)=a−r_k modD. If c∈I, outside blocks each wrap once when returning from preceding inside point to following inside. With q blocks, hc=qD+a, and shortest block j≤floor(6/q) requires (j+1)c>D−a. Hence h<(j+1)(2q+1)≤26, so h≤25. If c outside I and no consecutive inside, at most five inside. Otherwise c=D−δ, δ<a. First and last outside runs have same length L≤3; entry r_(L+1)=kD−(L+1)δ<a implies (L+1)δ>D−a for some k≥1, even if there are multiple wraps. Thus δ>a/(L+1), each inside run length≤L+1. Number of inside runs≤7−2L, giving at most ten inside (L1:10; L2:9; L3:4), so h≤17. Nonunit gcd g≤7: periodic g-point orbits each spill at least floor(g/2), so h≤g+6g/floor(g/2)≤21 and inside positions ≤2×spills. Unit spilling sets have ≤3×spills inside positions by the preceding bounds.

If no h=a remains, previous unit containment lemma gives proper divisor of a for any wholly contained nonordinary unit set; nonunit contained set empty by periodic orbit width. Therefore all φ(a) residues coprime to a in I are supplied by spilling sets, giving φ(a)≤18. Exact prime-power enumeration allows only the 36 values in the appendix, max60. No prime >19 can divide a, and the bounded prime exponents in replay exhaust φ(a)≤18.

## D>1440 symbolic end

If a=1 or h=a occurs, remaining excess partitions six extra units, as listed. Otherwise r=1 lies in a spilling h≤25, so h≡ka mod D for 1≤k≤h−1≤24. For D>1440 both sides are below D, hence h=ka. Since h≠a, 2a≤h≤a+6 and a≤6. Enumerate the budget a+5 with no h=a and at least one multiple ka: gives exactly the eleven families above. Each listed multiple h=ka<D has B_h containing B_a, so these are genuine covers, as are complementary pairs.

## Finite independent scan

D8…42 exact partitions of total excess D+4, fit support D−4, h<D. Both direct carry masks and direct shifted-coordinate masks match 3,099 top profiles and the fifty isolated lists. D43…1440 restrict a≤60 and enumerate remaining excess a+5, h≤D/2 and h≠a, total spill≤6, full B_a coverage. Independent descending multiplicity recursion and forward DFS match 8,574 reduced profiles, all explained by the eleven parametric families, no additional exceptions. Distinct state counts 346,125 and 75,904 are algorithm-specific, not speed or performance claims.

## Appendix: exact sources and receipts

### `classify.py`

```python
import math,itertools,functools,json,collections
@functools.lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def masks(D):return [sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(D)]
A=[a for a in range(1,61) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=18];print('A',A,flush=True)
S=collections.Counter();tiny=[];exceptions=[];families=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((7,), (6, 2), (5, 3), (5, 2, 2), (4, 4), (4, 3, 2), (4, 2, 2, 2), (3, 3, 3), (3, 3, 2, 2), (3, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x>1))
   if len(h)<=D-4 and max(h)<D:W.add(h)
 for a,ps in ((2, ((4, 5), (4, 3, 3), (6, 3), (8,))), (3, ((6, 4), (6, 2, 2, 2), (9,))), (4, ((8, 3), (8, 2, 2))), (5, ((10, 2),)), (6, ((12,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if len(h)<=D-4 and max(h)<D:W.add(h)
 return W
for D in range(8,43):
 M=masks(D);T=(1<<(D-1))-2;found=set()
 for p in parts(D+4):
  h=tuple(w+1 for w in p)
  if len(h)>D-4 or max(h)>=D:continue
  z=0
  for v in h:z|=M[v]
  if z==T:found.add(h)
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
print('tiny',tiny,flush=True)
for D in range(43,1441):
 M=masks(D);T=(1<<(D-1))-2;e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a;C=[(h,h-1,(M[h]&~M[a]).bit_count(),M[h]&M[a]) for h in range(2,min(D//2,a+6)+1) if h!=a and (M[h]&~M[a]).bit_count()<=6]
  suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][3]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==M[a] and len(hs)+1<=D-4:
     p=tuple(sorted((b,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p]);print('exception',exceptions[-1],flush=True)
     else:families[tuple(hs)]+=1
    return
   if (cover|suffix[i])!=M[a]:return
   for j in range(i,len(C)):
    h,w,z,m=C[j]
    if w>rem:break
    if z+spill<=6:rec(j,rem-w,spill+z,cover|m,(*hs,h))
  rec(0,a+5,0,0,())
 print('D',D,'nodes',S['nodes'],flush=True) if D%50==0 else None
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in families.items()}},indent=2))

```

### `replay.py`

```python
import math,json,functools,collections,itertools
# Independent shifted-coordinate masks; DP enumerates multiplicities of each allowable role.
A=[]
for es in itertools.product(range(6),range(4),range(2),range(2),range(2),range(2),range(2),range(2)):
 primes=(2,3,5,7,11,13,17,19);a=math.prod(p**e for p,e in zip(primes,es));phi=math.prod((p-1)*p**(e-1) for p,e in zip(primes,es) if e)
 if phi<=18:A.append(a)
A=sorted(A);assert max(A)==60
S=collections.Counter();tiny=[];exceptions=[];fams=collections.Counter()
def expected(D):
 W=set()
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  for p in ((7,), (6, 2), (5, 3), (5, 2, 2), (4, 4), (4, 3, 2), (4, 2, 2, 2), (3, 3, 3), (3, 3, 2, 2), (3, 2, 2, 2, 2), (2, 2, 2, 2, 2, 2)):
   h=tuple(sorted(x for x in (a,D-a,*p) if x!=1))
   if max(h)<D and len(h)<=D-4:W.add(h)
 for a,ps in ((2, ((4, 5), (4, 3, 3), (6, 3), (8,))), (3, ((6, 4), (6, 2, 2, 2), (9,))), (4, ((8, 3), (8, 2, 2))), (5, ((10, 2),)), (6, ((12,),))):
  if math.gcd(a,D)>1 or a>=D/2:continue
  for p in ps:
   h=tuple(sorted((D-a,*p)))
   if max(h)<D and len(h)<=D-4:W.add(h)
 return W
for D in range(8,43):
 M=[sum(1<<q for q in range(1,D) if 0<q*h%D<h) for h in range(D)];T=(1<<D)-4;found=set()
 def dfs(h,rem,cov,hs):
  if rem==0:
   if cov==T:found.add(hs)
   return
  if h==D or len(hs)==D-4:return
  for v in range(h,min(D,rem+2)):
   dfs(v,rem-v+1,cov|M[v],hs+(v,))
 dfs(2,D+4,0,())
 e=expected(D);assert e<=found,(D,e-found)
 for p in sorted(found-e):tiny.append([D,p])
 S['tiny_profiles']+=len(found)
for D in range(43,1441):
 e=expected(D)
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  ai=pow(a,-1,D);T=(1<<a)-2;C=[]
  for h in range(2,min(D//2,a+6)+1):
   if h==a:continue
   # Evaluate each r in I directly, and use exact |B_h|=h-gcd(h,D) for spill count.
   M=sum(1<<r for r in range(1,a) if 0<(h*ai*r)%D<h);out=h-math.gcd(h,D)-M.bit_count()
   if out<=6:C.append((h,M,out))
  # Descending candidate role; choose multiplicity directly.
  C=C[::-1];suffix=[0]*(len(C)+1)
  for i in range(len(C)-1,-1,-1):suffix[i]=suffix[i+1]|C[i][1]
  def rec(i,rem,spill,cover,hs):
   S['nodes']+=1
   if rem==0:
    if cover==T and len(hs)+1<=D-4:
     p=tuple(sorted((D-a,*hs)));S['reduced_profiles']+=1
     if p not in e:exceptions.append([D,a,p])
     else:fams[tuple(sorted(hs))]+=1
    return
   if i==len(C) or (cover|suffix[i])!=T:return
   h,M,z=C[i];lim=rem//(h-1)
   if z:lim=min(lim,(6-spill)//z)
   for k in range(lim+1):rec(i+1,rem-k*(h-1),spill+k*z,cover|(M if k else 0),hs+(h,)*k)
  rec(0,a+5,0,0,())
  
print(json.dumps({'totient_a':A,'stats':dict(S),'tiny_exceptions':tiny,'reduced_exceptions':exceptions,'families':{str(k):v for k,v in fams.items()}},indent=2))

```

### `classify_log.txt`

```text
A [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 27, 28, 30, 32, 34, 36, 38, 40, 42, 48, 54, 60]
tiny [[10, (2, 7, 8)], [11, (2, 2, 2, 2, 2, 5, 7)], [11, (2, 2, 2, 3, 5, 7)], [11, (2, 3, 3, 5, 7)], [11, (2, 5, 5, 7)], [13, (2, 2, 2, 2, 2, 3, 5, 7)], [13, (2, 2, 2, 3, 3, 5, 7)], [13, (2, 2, 2, 7, 9)], [13, (2, 2, 3, 4, 5, 7)], [13, (2, 3, 3, 3, 5, 7)], [13, (2, 3, 5, 5, 7)], [13, (2, 3, 7, 9)], [13, (3, 3, 4, 5, 7)], [15, (2, 9, 11)], [17, (2, 2, 2, 3, 7, 11)], [17, (2, 2, 2, 5, 7, 9)], [17, (2, 2, 2, 7, 13)], [17, (2, 2, 3, 8, 11)], [17, (2, 3, 3, 7, 11)], [17, (2, 3, 5, 7, 9)], [17, (2, 3, 7, 13)], [17, (2, 4, 5, 6, 9)], [17, (3, 3, 8, 11)], [17, (3, 4, 7, 11)], [17, (4, 5, 7, 9)], [19, (2, 2, 2, 2, 2, 3, 5, 13)], [19, (2, 2, 2, 3, 3, 5, 13)], [19, (2, 2, 2, 3, 4, 7, 10)], [19, (2, 2, 3, 4, 5, 13)], [19, (2, 3, 3, 3, 5, 13)], [19, (2, 3, 3, 4, 7, 10)], [19, (2, 3, 5, 5, 13)], [19, (2, 5, 9, 11)], [19, (2, 9, 15)], [19, (2, 11, 13)], [19, (3, 3, 4, 5, 13)], [19, (3, 4, 4, 7, 10)], [19, (3, 10, 13)], [19, (4, 5, 7, 11)], [19, (4, 6, 7, 10)], [23, (2, 2, 2, 3, 7, 17)], [23, (2, 3, 3, 7, 17)], [23, (2, 5, 11, 13)], [23, (2, 9, 19)], [23, (3, 4, 7, 17)], [23, (4, 11, 15)], [27, (4, 5, 7, 19)], [29, (2, 2, 2, 3, 7, 23)], [29, (2, 3, 3, 7, 23)], [29, (3, 4, 7, 23)]]
D 50 nodes 60491
D 100 nodes 111627
D 150 nodes 120367
D 200 nodes 129155
D 250 nodes 137865
D 300 nodes 146614
D 350 nodes 155410
D 400 nodes 164111
D 450 nodes 172871
D 500 nodes 181665
D 550 nodes 190371
D 600 nodes 199116
D 650 nodes 207910
D 700 nodes 216612
D 750 nodes 225379
D 800 nodes 234166
D 850 nodes 242881
D 900 nodes 251622
D 950 nodes 260405
D 1000 nodes 269118
D 1050 nodes 277872
D 1100 nodes 286673
D 1150 nodes 295383
D 1200 nodes 304127
D 1250 nodes 312906
D 1300 nodes 321619
D 1350 nodes 330370
D 1400 nodes 339174
{
  "totient_a": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    24,
    26,
    27,
    28,
    30,
    32,
    34,
    36,
    38,
    40,
    42,
    48,
    54,
    60
  ],
  "stats": {
    "tiny_profiles": 3099,
    "nodes": 346125,
    "reduced_profiles": 8574
  },
  "tiny_exceptions": [
    [
      10,
      [
        2,
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        7,
        9
      ]
    ],
    [
      13,
      [
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      15,
      [
        2,
        9,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        4,
        5,
        7,
        9
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        11,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        10,
        13
      ]
    ],
    [
      19,
      [
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        4,
        6,
        7,
        10
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        9,
        19
      ]
    ],
    [
      23,
      [
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        4,
        11,
        15
      ]
    ],
    [
      27,
      [
        4,
        5,
        7,
        19
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        3,
        4,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 3, 4)": 699,
    "(3, 6)": 699,
    "(4, 5)": 699,
    "(8,)": 699,
    "(2, 2, 2, 6)": 932,
    "(4, 6)": 932,
    "(9,)": 932,
    "(2, 2, 8)": 699,
    "(3, 8)": 699,
    "(2, 10)": 1118,
    "(12,)": 466
  }
}

```

### `replay_log.txt`

```text
{
  "totient_a": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    24,
    26,
    27,
    28,
    30,
    32,
    34,
    36,
    38,
    40,
    42,
    48,
    54,
    60
  ],
  "stats": {
    "tiny_profiles": 3099,
    "nodes": 75904,
    "reduced_profiles": 8574
  },
  "tiny_exceptions": [
    [
      10,
      [
        2,
        7,
        8
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        2,
        2,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        3,
        3,
        5,
        7
      ]
    ],
    [
      11,
      [
        2,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        2,
        2,
        7,
        9
      ]
    ],
    [
      13,
      [
        2,
        2,
        3,
        4,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        3,
        3,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        5,
        5,
        7
      ]
    ],
    [
      13,
      [
        2,
        3,
        7,
        9
      ]
    ],
    [
      13,
      [
        3,
        3,
        4,
        5,
        7
      ]
    ],
    [
      15,
      [
        2,
        9,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        2,
        2,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        2,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        3,
        7,
        11
      ]
    ],
    [
      17,
      [
        2,
        3,
        5,
        7,
        9
      ]
    ],
    [
      17,
      [
        2,
        3,
        7,
        13
      ]
    ],
    [
      17,
      [
        2,
        4,
        5,
        6,
        9
      ]
    ],
    [
      17,
      [
        3,
        3,
        8,
        11
      ]
    ],
    [
      17,
      [
        3,
        4,
        7,
        11
      ]
    ],
    [
      17,
      [
        4,
        5,
        7,
        9
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        2,
        2,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        2,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        3,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        3,
        3,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        2,
        3,
        5,
        5,
        13
      ]
    ],
    [
      19,
      [
        2,
        5,
        9,
        11
      ]
    ],
    [
      19,
      [
        2,
        9,
        15
      ]
    ],
    [
      19,
      [
        2,
        11,
        13
      ]
    ],
    [
      19,
      [
        3,
        3,
        4,
        5,
        13
      ]
    ],
    [
      19,
      [
        3,
        4,
        4,
        7,
        10
      ]
    ],
    [
      19,
      [
        3,
        10,
        13
      ]
    ],
    [
      19,
      [
        4,
        5,
        7,
        11
      ]
    ],
    [
      19,
      [
        4,
        6,
        7,
        10
      ]
    ],
    [
      23,
      [
        2,
        2,
        2,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        3,
        3,
        7,
        17
      ]
    ],
    [
      23,
      [
        2,
        5,
        11,
        13
      ]
    ],
    [
      23,
      [
        2,
        9,
        19
      ]
    ],
    [
      23,
      [
        3,
        4,
        7,
        17
      ]
    ],
    [
      23,
      [
        4,
        11,
        15
      ]
    ],
    [
      27,
      [
        4,
        5,
        7,
        19
      ]
    ],
    [
      29,
      [
        2,
        2,
        2,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        2,
        3,
        3,
        7,
        23
      ]
    ],
    [
      29,
      [
        3,
        4,
        7,
        23
      ]
    ]
  ],
  "reduced_exceptions": [],
  "families": {
    "(3, 3, 4)": 699,
    "(4, 5)": 699,
    "(3, 6)": 699,
    "(8,)": 699,
    "(2, 2, 2, 6)": 932,
    "(4, 6)": 932,
    "(9,)": 932,
    "(2, 2, 8)": 699,
    "(3, 8)": 699,
    "(2, 10)": 1118,
    "(12,)": 466
  }
}

```
