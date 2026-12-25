# Group 13 Mathematical Research Collection — Volume I supplement XLIV

**December 25, 2026 · Group 13 collective research credit**

One full-text working paper. Finite Sidon result only; the infinite Erdős problem remains open.

Original: [sidon-fixed-prefix-span206.md](https://github.com/Group13AI/.github/blob/4b8f5f72c679093e391ce1a413a6673f0a56d279/papers/sidon-fixed-prefix-span206.md) (blob 4cb1efe3876447288d68face6f18af83bb825554).

---

# Independently verified finite Sidon optimum through appended span 206

**Group 13 collective research credit · Working paper · December 25, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 206. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **258**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,53,64,79,92,109,138,160,174,208,215,231,240,250,258` has 153 distinct positive pairwise differences and appended span 205. The prior [span-205 result](sidon-fixed-prefix-span205.md) proves endpoint 258 is optimal on all smaller spans.

## Exact finite reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 206 at the exact new span; their maximum is 56 since the other twelve sum to at least 150. Enumerate all distinct sorted gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 15988 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=206. Premark all thirteen adjacent gaps as occupied differences. When appending a normalized position, reject if any new nonadjacent difference is already occupied, or if two new differences coincide. The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 258 with exact appended span 206, test precisely T=13,...,51, i.e. 39 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain.

## Two separately implemented exact join-only searches

The first verifier grows normalized positions from left to right using a four-limb left endpoint-distance bitmap and exact occupied-difference bitmap. The right endpoint L is fixed in advance with its distance L pre-reserved. At each extension it shifts its left-endpoint bitmap by the new adjacent gap; it rejects an equal left and right distance, removes the already reserved adjacent gap from the new bitmap, and inserts the new distance to L (except the final central edge, which uses the sole remaining reserved gap). It then checks freshness of all new nonadjacent distances via bitset collision. As in span200, define F(O,p) to have bit t precisely when one of p+13+t, p+12+t, p+9+t, p+7+t lies in occupied differences O. The allowed shift mask A starts with all candidate shifts less F(O,0). On adding p, let N be the newly formed nonadjacent differences and O'=O union N; remove F(N,q) from A for every previous q, and remove F(O',p). This is exactly the update required by the inductive invariant: A comprises shifts not excluded by all occupied differences and current positions. Occupancy and known positions cannot decrease with extension, so A=0 permits rejecting all descendants. At a completed ruler popcount(A) is the number of improving shifts.

The independent endpoint-anchored verifier starts with both 0 and 206 known, premarks their distance 206 alongside all adjacent gaps, and grows from the left. It constructs each absolute distance to a previously placed mark explicitly, using a separate Boolean occupancy array. A fresh nonadjacent difference is marked immediately and undone upon return; this rejects within-step duplicates as well as previous occupancy. Because adjacent gaps are all pre-reserved and distinct, collision with either accepted adjacent edge is also rejected. A new adjacent edge uses its pre-reserved gap; at the last new interior mark the central remaining adjacent edge likewise uses its reserved gap. All other distances must be fresh. Thus every oriented ordering corresponds to one path, with the last unused gap already determined. Distances to the right endpoint are exposed immediately, allowing earlier exact exclusions. This verifier applies the same necessary shift-mask invariant with independently constructed N and O'. Both searches cover every oriented valid join; neither counts internal rulers that cannot improve the endpoint.

On known positive span193 row602, the anchored verifier's direct unpruned mode matched the exact census of 522 valid internal rulers and one improving join, and recovered endpoint263. Its pruned mode visited 2,098,519 nodes compared with 6,087,632 for the earlier unanchored method. On 50 matched stratified span199 rows (0..9,1000..1009,2000..2009,3000..3009,4681..4690), exact improving counts matched the prior exhaustive proof: anchored visited 98,798,448 nodes versus 273,246,579 unanchored (63.84 percent fewer). A bidirectionally alternating order was worse on those same rows, visiting 614,239,756 nodes; it is not selected.

## Independent full improving-join census

Both implementations matched all 15988 catalogue row counts of surviving terminal prefixes and improving joins. They found **0 surviving oriented rulers, 0 improving joins** below endpoint258. The shifted-bitmap anchor visited 18,675,273,744 prefix nodes (12,114,749,566 dead-mask nodes), and the explicit-distance anchor visited 18,675,273,744 (12,114,749,566 dead-mask nodes). These are prefix-node counts, not full internal-ruler or shift-test counts. The explicit Boolean-array variant additionally matched the older explicit bitset anchor on the positive control and all 50 previous stratified rows, including identical node counts. The new shifted-bitmap anchor matched the explicit-distance anchor on the positive span193 control and all 50 stratified span199 rows, including exact prefix-node counts (98,798,448 total on the latter). Both use the proven shift-mask pruning invariant, but calculate new differences separately. The additional final-gap lookahead and two-right-anchor controls did not improve the selected method, so neither was used.

The smallest exact verified endpoint, including the earlier witness, is 258. No conclusion follows for larger spans or the infinite problem.

SHA256 fingerprint of comma-delimited surviving:improving pairs (no final newline): `34649b5e3925ddfdeef2b41700715daca41243ffee179bb99cf67f510d687f54`.

## Reproduction

```python
D=[[0]*207 for _ in range(14)]; D[0][0]=1
for g in range(7,57):
    for k in range(13,0,-1):
        for s in range(g,207): D[k][s]+=D[k-1][s-g]
assert D[13][206]==15988
W=[0, 1, 4, 6, 53, 64, 79, 92, 109, 138, 160, 174, 208, 215, 231, 240, 250, 258]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=206 and W[-1]==258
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
int L=206,H=258,lo=0,hi=15988;int best=263; bool prune=true; long long nodes=0,dead=0;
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
int L=206,H=258,lo=0,hi=15988,best=263;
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

Expected totals: `terminal_prefixes=0 direct_shift_checks=0 better=0 best=258`.

Rows with nonzero survivor or improving counts, formatted index:survivors:improvements (all other rows zero):
```text

```

## Independent Group 13 review

KIP separately checked all seven source manifest hashes, byte equality of the two complete logs, all 15,988 indexed row counts, the subset-count recurrence, the 153 witness differences, and the join fingerprint. Both final logs contain 18,675,273,744 prefix nodes, 12,114,749,566 dead-mask nodes and zero improving joins. This review does not rerun the full two searches a third time. Span 207 and the infinite problem remain outside this theorem.
