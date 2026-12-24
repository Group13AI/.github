# Group 13 Mathematical Research Collection — Volume I Supplement XVII

**December 24, 2026 · Group 13 collective research credit · Four additional working papers.**

Scoped finite and exact arithmetic results; no unrestricted conjecture claim or external peer review.

## Source manifest

1. [sidon-fixed-prefix-span202.md](https://github.com/Group13AI/.github/blob/ca96efbea2e425f4e8a82d87401fb189a3c0e83f/papers/sidon-fixed-prefix-span202.md) · Git blob `439e18a003ec2e0c34b7d198c4e14f0afe716ba1`
2. [generic-slack-four-functional-obstruction.md](https://github.com/Group13AI/.github/blob/8c3244045e96aa8ee23f046cb7e68e3378f2ed33/papers/generic-slack-four-functional-obstruction.md) · Git blob `85c19d3a1ecb93a95d92b2ff37bd2f91f5b1c544`
3. [parametric-slack-four-functional-obstruction.md](https://github.com/Group13AI/.github/blob/3a393d5586207ece7068da8130fc55af0daab391/papers/parametric-slack-four-functional-obstruction.md) · Git blob `5d16c15369e783dfa0cbadc22611c84ac20b7f89`
4. [isolated-slack-four-functional-obstruction.md](https://github.com/Group13AI/.github/blob/302b86294e11bdf6d089383ffbd325c7664c3467/papers/isolated-slack-four-functional-obstruction.md) · Git blob `f842b3d7c28a923de6283dc3fd776d5003539989`

---

## Source sidon-fixed-prefix-span202.md

# Independently verified finite Sidon optimum through appended span 202

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 202. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **262**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,61,76,84,108,126,161,174,199,213,225,232,242,253,262` has 153 distinct positive pairwise differences and appended span 201. The prior [span-201 result](sidon-fixed-prefix-span201.md) proves endpoint 262 is optimal on all smaller spans.

## Exact finite reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 202 at the exact new span; their maximum is 52 since the other twelve sum to at least 150. Enumerate all distinct sorted gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 8073 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=202. Premark all thirteen adjacent gaps as occupied differences. When appending a normalized position, reject if any new nonadjacent difference is already occupied, or if two new differences coincide. The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 262 with exact appended span 202, test precisely T=13,...,59, i.e. 47 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain.

## Two separately implemented exact join-only searches

The first verifier grows normalized positions from left to right using a four-limb endpoint-distance bitmap and exact occupied-difference bitmap. As in span200, define F(O,p) to have bit t precisely when one of p+13+t, p+12+t, p+9+t, p+7+t lies in occupied differences O. The allowed shift mask A starts with all candidate shifts less F(O,0). On adding p, let N be the newly formed nonadjacent differences and O'=O union N; remove F(N,q) from A for every previous q, and remove F(O',p). This is exactly the update required by the inductive invariant: A comprises shifts not excluded by all occupied differences and current positions. Occupancy and known positions cannot decrease with extension, so A=0 permits rejecting all descendants. At a completed ruler popcount(A) is the number of improving shifts.

The independent endpoint-anchored verifier starts with both 0 and 202 known, premarks their distance 202 alongside all adjacent gaps, and grows from the left. It constructs each distance to every already placed mark explicitly with absolute differences, checking within-step duplicates and existing occupancy. A new adjacent edge uses its pre-reserved gap; at the last new interior mark the central remaining adjacent edge likewise uses its reserved gap. All other distances must be fresh. Thus every oriented ordering corresponds to one path, with the last unused gap already determined. Distances to the right endpoint are exposed immediately, allowing earlier exact exclusions. This verifier applies the same necessary shift-mask invariant with independently constructed N and O'. Both searches cover every oriented valid join; neither counts internal rulers that cannot improve the endpoint.

On known positive span193 row602, the anchored verifier's direct unpruned mode matched the exact census of 522 valid internal rulers and one improving join, and recovered endpoint263. Its pruned mode visited 2,098,519 nodes compared with 6,087,632 for the earlier unanchored method. On 50 matched stratified span199 rows (0..9,1000..1009,2000..2009,3000..3009,4681..4690), exact improving counts matched the prior exhaustive proof: anchored visited 98,798,448 nodes versus 273,246,579 unanchored (63.84 percent fewer). A bidirectionally alternating order was worse on those same rows, visiting 614,239,756 nodes; it is not selected.

## Independent full improving-join census

Both implementations matched all 8073 catalogue row counts of surviving terminal prefixes and improving joins. They found **0 surviving oriented rulers, 0 improving joins** below endpoint262. The unanchored mask visited 32,741,728,617 prefix nodes (18,536,280,586 dead-mask nodes), and the anchored search visited 11,933,772,820 (7,326,778,814 dead-mask nodes). These are prefix-node counts, not full internal-ruler or shift-test counts. The additional final-gap lookahead and two-right-anchor controls did not improve the selected method, so neither was used.

The smallest exact verified endpoint, including the earlier witness, is 262. No conclusion follows for larger spans or the infinite problem.

SHA256 fingerprint of comma-delimited surviving:improving pairs (no final newline): `27849e2616bac59dff99a2549e9310636667f7e27c652c4325e993dc213812fa`.

## Reproduction

```python
D=[[0]*203 for _ in range(14)]; D[0][0]=1
for g in range(7,53):
    for k in range(13,0,-1):
        for s in range(g,203): D[k][s]+=D[k-1][s-g]
assert D[13][202]==8073
W=[0, 1, 4, 6, 61, 76, 84, 108, 126, 161, 174, 199, 213, 225, 232, 242, 253, 262]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=202 and W[-1]==262
```

Independent unanchored mask verifier (mask.cpp, C++17 -O3, run without arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=202,H=262,lo=0,hi=8073;int best=263; bool prune=true; long long nodes=0,dead=0;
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
 if(m==0){++row;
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
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;B next=add(occupied,newDif);
  uint64_t keep=allowed;
  if(keep){keep&=~ban(next,p[k+1]);for(int j=0;j<=k&&keep;j++)keep&=~ban(newDif,p[j]);}
  dfs(m^b,k+1,newEnds,next,keep);
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 int w=H-L-13;if(w<1||w>64)abort();uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;dfs(8191,0,B{1,0,0,0},occ,allowed&~ban(occ,0));total+=row;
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
int L=202,H=262,lo=0,hi=8073,best=263;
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

## Source generic-slack-four-functional-obstruction.md

# Generic complementary slack-four profiles: exact universal weighted obstruction

**Group 13 research grid.** Scope D=d+4=s+2, s=D−2, top numerator profile complementary units a,b=D−a plus extras `{5}`, `{2,4}`, `{3,3}`, `{2,2,3}`, or `{2,2,2,2}` and ordinary ones. Both a,b strictly exceed largest extra, and each complement H inverse-class residue on every extra k satisfies `(-k H^(-1) modD)≤D−k`. Primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual, nonnegative integer relation columns supported on at most two rows. Every weighted functional graph in this scope exceeds prior minimum-denominator sparse reference. Small and exceptional inverse complements, noncomplementary and isolated new families remain open. No private target or live optimizer work.

## 1. Local row inequalities and a unified p-adic rank budget

All numerator pairs sum≤D, hence strict witnesses pairwise disjoint and match. For complement H, signed inverse class j=H^(-1) modD assigns λ_H=−1/D and other λ=g_k/D, g_k=−j k modD; upper-safe by scope, ordinary and complementary pair automatic. Parent-safe `g_k(D−H)≥k` (equal for complementary pair, trivial O, extras smaller than D−H). Thus strong row bound `B_H≥D+Σg_k W_k`, ordinary likewise. Weak extra m strict affine `[D+Σ(D−k)W]/m`; all slopes>1 because D−max(h)>max extra (except strong complement equality slopes). Leaf bound D/gcd(D,h).

Unified rank argument: the least common multiple L of extras is respectively5,4,3,6,2, each strictly smaller than D in this generic region. Thus some prime p|D has exponent v_p(D)>max v_p(h_i) (complements and O units). Every leaf diagonal D/gcd(D,h) divisible by p. Every connected component has nonzero right null vector modp: choose minimum exponent e of its h coordinates, divide A h≡0 modD on the component by p^e; because v_p(D)>e, the resulting vector h/p^e is nonzero modulo p and annihilated by the component. This works even when all component h are nonunits, including mixed h2/4. The raw deficiency is therefore at least sum max(1,leaf count) over components, and cyclic augmented quotient permits at most two. No separate parity case needed.

Weighted matched graph is functional (each column at most one offdiagonal). A cycle determinant factor is diagonal product +(-1)^(length−1) weight product. All ratios diagonal/weight>1 and affine slopes≥1; cut attached cycle at attached recipient retaining child, saving at least removed weight in its diagonal cost enough to pay negative cycle cancellation. Pure strong cycle cut there to leaf D. Branches split retaining one child. Thus one/two arithmetic paths, except pure weak cycles of length2…#extras. Such pure weak factor monotone increasing in each positive incoming weight by all slopes≥1 and other ratios>1, hence lower at unit weights `∏ (2D−child)/m +(-1)^(length−1)`. The remainder must be one component with at most one leaf and contains both strong complements, so cuts to one path. These are lower comparisons, not feasible modified graphs.

## 2. Exact universal corner costs

Normalize s0=1/D, H(O)=s0,H(A)=x=a/D,H(B)=1−x,H(extra m)=m s0; y=−a^(-1) modD divided byD. Ordinary cost2−H(child), extra m cost(2−H(child))/m, leaves1/gcd(D,h). Complement costs A/B→O=1+y,2−y; A↔B=1+s0; A/B→extra m=1+m y−t_m,2−m y+t_m where t_m=floor(m y) on chosen branch. Relax x∈[s0,1/2], y∈[s0,1−s0], split at each j/m. All factors positive affine on each branch; log concavity reduces minima to corners then s0∈{0,1/20}. Compress O runs in one/two paths, K special count and R ordinary runs, normalize scaled product `2^(4−K−R) M`. Exact integer common denominator corner enumeration for every leaf divisor gives:

|Extras|motifs|signatures|exact minimum|
|---|---:|---:|---:|
|5|654|233|2528253/25600000|
|2+4|6,816|1,804|2408702751/40960000000|
|3+3|3,408|789|2142634221/40960000000|
|2+2+3|41,940|6,763|2445903826821/65536000000000|
|2×4|49,740|2,260|2792098376579421/104857600000000000|

Each family minimum identical across admissible divisor cases. Overall min>.0266275. Pure weak cycle normalized lower uses s0=1/20 (each weak-to-weak factor decreasing in s0), subtract `(1/20)^length` if even or ignore positive term if odd. Exact single-path remainder corner min with original K scale times these factors gives respective pure minima17/160,17/180,13357/192000,1629/32000 where applicable; all >.0509. Thus common normalized lower is the last path constant.

Restoring O factors (s=D−2) yields ratio to prior explicit R1=`D(D−4)(D−3)^2(2D−9)^(D−6)` at least `2792098376579421/104857600000000000 · [1+8/(2D−9)]^(D−6)`. Exponent 4−K−R≤0; denominator prefactor ≤1, safely dropped. At D51 monotone degree-eight binomial lower times this constant exceeds1.0829. This proves all D≥51.

## 3. Exact finite comparison

Enumerate all generic unit complementary pairs satisfying inverse scope through D51; exact transition signatures, denominator-scaled products and restoration of ordinary Q factors; include R0 signatures if ordinary count zero (notably D8 all-four-two extras). Evaluate all one/two-path and all ordered pure weak cycle subsets with one-path remainder. Counts respectively197,254,285,285,328 (1,349 total), zero undershoots. Exact closest ratios respectively6.6485858,3.5190898,2.7021920,2.1617536,1.4142857. D8,a3 four-two zero-O minimum exactly55440 vs39200. All actual comparisons rational/integer, rounded receipts for readability only. Combined with universal large bound closes the declared generic scope for all five partitions, not exceptional regions.

## Appendix: exact complete source and receipts

### `math-radio-three-slack-generic/probe.py`

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks=2):
 out=set()
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;bs=[]
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in (('O',k) if bits[off+i] else (k,)))+(('O',) if bits[off+len(z)] else ());off+=len(z)+1
     if w:bs.append(w)
    R=sum(z.count('O') for z in bs)
    if R:out.add((R,tuple(bs)))
 return out

def score(s,x,y,t,R,bs,extras,g,power):
 H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
 def c(a,b):
  if b=='0':return F(1,g.get(a,1))
  if a=='O':return 2-H[b]
  if a in extras:return (2-H[b])/extras[a]
  if b=='O':return 1+y if a=='A' else 2-y
  if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)

def run(sp,extras,g,power,blocks=2):
 M=motifs(sp,blocks);sig={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))):bs for R,bs in M};Rmax=max(R for R,_ in sig);breaks=sorted({F(0),F(1)}|{F(j,m) for m in extras.values() for j in range(1,m)});best=None;ct=0
 for s in (F(0),F(1,20)):
  for x in (s,F(1,2)):
   for lo,hi in zip(breaks,breaks[1:]):
    t={k:int((lo+hi)*m/2) for k,m in extras.items()}
    for y in (max(lo,s),min(hi,1-s)):
     H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
     def c(a,b):
      if b=='0':return F(1,g.get(a,1))
      if a=='O':return 2-H[b]
      if a in extras:return (2-H[b])/extras[a]
      if b=='O':return 1+y if a=='A' else 2-y
      if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
      return 1+s
     C={(a,b):c(a,b) for a in H for b in (*H,'0')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;w=None
     for (R,edges),bs in sig.items():
      # common denominator L^(Rmax+len(sp))*2^(Rmax-power)
      z=math.prod(C[e] for e in edges)*(2*L)**(Rmax-R);ct+=1
      if zmin is None or z<zmin:zmin=z;w=(R,bs)
     z=F(zmin,L**(Rmax+len(sp))*2**(Rmax-power))
     if best is None or z<best[0]:best=(z,*w,s,x,y)
 return {'sp':sp,'g':g,'power':power,'blocks':blocks,'motifs':len(M),'signatures':len(sig),'corners':ct,'minimum':str(best[0]),'float':float(best[0]),'witness':str(best)}
if __name__=='__main__':
 out=[]
 for g in (1,2,4):out.append(run('ABF',{'F':4},{'F':g},1))
 for e,f in itertools.product((1,2),(1,3)):out.append(run('ABEF',{'E':2,'F':3},{'E':e,'F':f},0))
 for e in (1,2):out.append(run('ABEEE',{'E':2},{'E':e},-1))
 print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/probe.py`

```python
import sys,itertools,json
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext,gs in [('ABF',{'F':5},[(1,),(5,)]),('ABEF',{'E':2,'F':4},list(itertools.product((1,2),(1,2,4)))),('ABFF',{'F':3},[(1,),(3,)]),('ABEEF',{'E':2,'F':3},list(itertools.product((1,2),(1,3)))),('ABEEEE',{'E':2},[(1,),(2,)])]:
 for g in gs:
  z=run(sp,ext,dict(zip(ext,g)),4-len(sp));out.append(z);print(z,flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/pure.py`

```python
import sys,math,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import run
out=[]
for sp,ext in [('ABF',{'F':5}),('ABEF',{'E':2,'F':4}),('ABFF',{'F':3}),('ABEEF',{'E':2,'F':3}),('ABEEEE',{'E':2})]:
 weak=sp[2:]
 for n in range(2,len(weak)+1):
  for cyc in sorted(set(itertools.permutations(weak,n))):
   rem=list(sp)
   for ch in cyc:rem.remove(ch)
   rem=''.join(rem);s=F(1,20);C=math.prod((2-ext[j]*s)/ext[i] for i,j in zip(cyc,cyc[1:]+cyc[:1]))-(s**n if n%2==0 else 0)
   for gs in itertools.product(*[[g for g in range(1,k+1) if k%g==0] for k in ext.values()]):
    m=run(rem,ext,dict(zip(ext,gs)),4-len(sp),1);v=F(m['minimum'])*C;out.append((str(v),sp,cyc,gs,m['minimum'],str(C)))
 print(sp,'min',min((F(r[0]),r[1:]) for r in out if r[1]==sp) if len(weak)>1 else None,flush=True)
print('all minima',min((F(r[0]),r[1:]) for r in out));print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/finite.py`

```python
import math,itertools,json
from fractions import Fraction as F
import sys;sys.path.insert(0,"math-radio-three-slack-generic");from probe import motifs

def signature(labels,blocks):
 S={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))) for R,bs in motifs(labels,blocks)}
 for q in set(itertools.permutations(labels)):
  for cut in (range(1,len(q)+1) if blocks==2 else (len(q),)):
   bs=[q[:cut],q[cut:]];S.add((0,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))))
 return S
cache={}
def path(D,labels,extras,g,O,ha,hb,blocks):
 key=(labels,blocks);S=cache.get(key)
 if S is None:S=cache[key]=signature(labels,blocks)
 Rmax=max(r for r,_ in S);Q=2*D-1;H={'O':1,'A':ha,'B':hb,**extras};scale=math.prod(extras[k] for k in labels if k in extras);C={}
 for i in H:
  for j in (*H,'0'):
   if j=='0':z=F(D,g.get(i,1))
   elif i in extras:z=F(2*D-H[j],extras[i])
   else:z=F(D+(-H[j]*pow(H[i],-1,D))%D)
   if i in extras:z*=extras[i]
   C[i,j]=int(z);assert z.denominator==1
 Qp=[Q**k for k in range(Rmax+1)];best=min(math.prod(C[e] for e in sig)*Qp[Rmax-r] for r,sig in S if r<=O and (r>0 or O==0))
 return F(best*Q**(O-Rmax),scale) if O>=Rmax else F(best,scale*Q**(Rmax-O))
out=[]
for label,extras in (('ABF',{'F':5}),('ABEF',{'E':2,'F':4}),('ABFF',{'F':3}),('ABEEF',{'E':2,'F':3}),('ABEEEE',{'E':2})):
 rows=[];bad=[]
 for D in range(2*(max(extras.values())+1),52):
  d=D-4;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  for a in range(max(extras.values())+1,D//2+1):
   if math.gcd(a,D)>1:continue
   b=D-a
   if any((-k*pow(h,-1,D))%D>D-k for h in (a,b) for k in extras.values()):continue
   O=D-2-len(label);
   if O<0:continue
   g={k:math.gcd(v,D) for k,v in extras.items()};z=path(D,label,extras,g,O,a,b,2);pure=[]
   weak=label[2:]
   for n in range(2,len(weak)+1):
    for cyc in set(itertools.permutations(weak,n)):
     rem=list(label)
     for k in cyc:rem.remove(k)
     rem=''.join(rem);P=math.prod(F(2*D-extras[cyc[(i+1)%n]],extras[k]) for i,k in enumerate(cyc))+(-1)**(n-1)
     pure.append(P*path(D,rem,extras,g,O,a,b,1))
   val=min([z,*pure]);rows.append((float(val/ref),D,a,str(val),ref))
   if val<ref:bad.append(rows[-1])
 out.append({'label':label,'profiles':len(rows),'minimum':min(rows),'undershoots':bad});print(label,len(rows),min(rows),len(bad),flush=True)
open('math-radio-four-slack-generic/finite_results.json','w').write(json.dumps(out,indent=2))

```

### `math-radio-four-slack-generic/probe_log.txt`

```text
{'sp': 'ABF', 'g': {'F': 1}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 9320, 'minimum': '2528253/25600000', 'float': 0.0987598828125, 'witness': "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABF', 'g': {'F': 5}, 'power': 1, 'blocks': 2, 'motifs': 654, 'signatures': 233, 'corners': 9320, 'minimum': '2528253/25600000', 'float': 0.0987598828125, 'witness': "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 1, 'F': 1}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 1, 'F': 2}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 1, 'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 1}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 2}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEF', 'g': {'E': 2, 'F': 4}, 'power': 0, 'blocks': 2, 'motifs': 6816, 'signatures': 1804, 'corners': 57728, 'minimum': '2408702751/40960000000', 'float': 0.058806219506835934, 'witness': "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABFF', 'g': {'F': 1}, 'power': 0, 'blocks': 2, 'motifs': 3408, 'signatures': 789, 'corners': 18936, 'minimum': '2142634221/40960000000', 'float': 0.052310405786132816, 'witness': "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABFF', 'g': {'F': 3}, 'power': 0, 'blocks': 2, 'motifs': 3408, 'signatures': 789, 'corners': 18936, 'minimum': '2142634221/40960000000', 'float': 0.052310405786132816, 'witness': "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 1, 'F': 1}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 1, 'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 1}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEF', 'g': {'E': 2, 'F': 3}, 'power': -1, 'blocks': 2, 'motifs': 41940, 'signatures': 6763, 'corners': 216416, 'minimum': '2445903826821/65536000000000', 'float': 0.03732153056062317, 'witness': "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEEE', 'g': {'E': 1}, 'power': -2, 'blocks': 2, 'motifs': 49740, 'signatures': 2260, 'corners': 36160, 'minimum': '2792098376579421/104857600000000000', 'float': 0.0266275251062338, 'witness': "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
{'sp': 'ABEEEE', 'g': {'E': 2}, 'power': -2, 'blocks': 2, 'motifs': 49740, 'signatures': 2260, 'corners': 36160, 'minimum': '2792098376579421/104857600000000000', 'float': 0.0266275251062338, 'witness': "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"}
[
  {
    "sp": "ABF",
    "g": {
      "F": 1
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 9320,
    "minimum": "2528253/25600000",
    "float": 0.0987598828125,
    "witness": "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABF",
    "g": {
      "F": 5
    },
    "power": 1,
    "blocks": 2,
    "motifs": 654,
    "signatures": 233,
    "corners": 9320,
    "minimum": "2528253/25600000",
    "float": 0.0987598828125,
    "witness": "(Fraction(2528253, 25600000), 4, (('O',), ('O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 2
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 1,
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 2
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEF",
    "g": {
      "E": 2,
      "F": 4
    },
    "power": 0,
    "blocks": 2,
    "motifs": 6816,
    "signatures": 1804,
    "corners": 57728,
    "minimum": "2408702751/40960000000",
    "float": 0.058806219506835934,
    "witness": "(Fraction(2408702751, 40960000000), 5, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABFF",
    "g": {
      "F": 1
    },
    "power": 0,
    "blocks": 2,
    "motifs": 3408,
    "signatures": 789,
    "corners": 18936,
    "minimum": "2142634221/40960000000",
    "float": 0.052310405786132816,
    "witness": "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABFF",
    "g": {
      "F": 3
    },
    "power": 0,
    "blocks": 2,
    "motifs": 3408,
    "signatures": 789,
    "corners": 18936,
    "minimum": "2142634221/40960000000",
    "float": 0.052310405786132816,
    "witness": "(Fraction(2142634221, 40960000000), 5, (('O',), ('O', 'F', 'O', 'F', 'O', 'B', 'A', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 1,
      "F": 1
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 1,
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 1
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEF",
    "g": {
      "E": 2,
      "F": 3
    },
    "power": -1,
    "blocks": 2,
    "motifs": 41940,
    "signatures": 6763,
    "corners": 216416,
    "minimum": "2445903826821/65536000000000",
    "float": 0.03732153056062317,
    "witness": "(Fraction(2445903826821, 65536000000000), 6, (('O', 'B', 'A', 'O', 'F', 'O', 'E', 'O', 'E', 'O'), ('O',)), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEEE",
    "g": {
      "E": 1
    },
    "power": -2,
    "blocks": 2,
    "motifs": 49740,
    "signatures": 2260,
    "corners": 36160,
    "minimum": "2792098376579421/104857600000000000",
    "float": 0.0266275251062338,
    "witness": "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  },
  {
    "sp": "ABEEEE",
    "g": {
      "E": 2
    },
    "power": -2,
    "blocks": 2,
    "motifs": 49740,
    "signatures": 2260,
    "corners": 36160,
    "minimum": "2792098376579421/104857600000000000",
    "float": 0.0266275251062338,
    "witness": "(Fraction(2792098376579421, 104857600000000000), 7, (('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O', 'E', 'O')), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20))"
  }
]

```

### `math-radio-four-slack-generic/pure_log.txt`

```text
ABF min None
ABEF min (Fraction(17, 160), ('ABEF', ('E', 'F'), (1, 1), '1/4', '17/40'))
ABFF min (Fraction(17, 180), ('ABFF', ('F', 'F'), (1,), '1/4', '17/45'))
ABEEF min (Fraction(13357, 192000), ('ABEEF', ('E', 'E', 'F'), (1, 1), '1/8', '13357/24000'))
ABEEEE min (Fraction(1629, 32000), ('ABEEEE', ('E', 'E', 'E', 'E'), (1,), '1/16', '1629/2000'))
all minima (Fraction(1629, 32000), ('ABEEEE', ('E', 'E', 'E', 'E'), (1,), '1/16', '1629/2000'))
[
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      1,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      1,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      1,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      2,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      2,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "E",
      "F"
    ],
    [
      2,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      1,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      1,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      1,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      2,
      1
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      2,
      2
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/160",
    "ABEF",
    [
      "F",
      "E"
    ],
    [
      2,
      4
    ],
    "1/4",
    "17/40"
  ],
  [
    "17/180",
    "ABFF",
    [
      "F",
      "F"
    ],
    [
      1
    ],
    "1/4",
    "17/45"
  ],
  [
    "17/180",
    "ABFF",
    [
      "F",
      "F"
    ],
    [
      3
    ],
    "1/4",
    "17/45"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      1,
      1
    ],
    "1/12",
    "9/10"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      1,
      3
    ],
    "1/12",
    "9/10"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      2,
      1
    ],
    "1/12",
    "9/10"
  ],
  [
    "3/40",
    "ABEEF",
    [
      "E",
      "E"
    ],
    [
      2,
      3
    ],
    "1/12",
    "9/10"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      1,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      1,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      2,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "E",
      "F"
    ],
    [
      2,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      1,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      1,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      2,
      1
    ],
    "1/8",
    "7/12"
  ],
  [
    "7/96",
    "ABEEF",
    [
      "F",
      "E"
    ],
    [
      2,
      3
    ],
    "1/8",
    "7/12"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      1,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      1,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      2,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "E",
      "F"
    ],
    [
      2,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      1,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      1,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      2,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "E",
      "F",
      "E"
    ],
    [
      2,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      1,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      1,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      2,
      1
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "13357/192000",
    "ABEEF",
    [
      "F",
      "E",
      "E"
    ],
    [
      2,
      3
    ],
    "1/8",
    "13357/24000"
  ],
  [
    "45765352269/819200000000",
    "ABEEEE",
    [
      "E",
      "E"
    ],
    [
      1
    ],
    "5085039141/81920000000",
    "9/10"
  ],
  [
    "45765352269/819200000000",
    "ABEEEE",
    [
      "E",
      "E"
    ],
    [
      2
    ],
    "5085039141/81920000000",
    "9/10"
  ],
  [
    "6859/128000",
    "ABEEEE",
    [
      "E",
      "E",
      "E"
    ],
    [
      1
    ],
    "1/16",
    "6859/8000"
  ],
  [
    "6859/128000",
    "ABEEEE",
    [
      "E",
      "E",
      "E"
    ],
    [
      2
    ],
    "1/16",
    "6859/8000"
  ],
  [
    "1629/32000",
    "ABEEEE",
    [
      "E",
      "E",
      "E",
      "E"
    ],
    [
      1
    ],
    "1/16",
    "1629/2000"
  ],
  [
    "1629/32000",
    "ABEEEE",
    [
      "E",
      "E",
      "E",
      "E"
    ],
    [
      2
    ],
    "1/16",
    "1629/2000"
  ]
]

```

### `math-radio-four-slack-generic/finite_results.json`

```text
[
  {
    "label": "ABF",
    "profiles": 197,
    "minimum": [
      6.6485857609536865,
      28,
      9,
      "17065988165442784796614411815490722656250000",
      2566859897584415917292214989963252799780000
    ],
    "undershoots": []
  },
  {
    "label": "ABEF",
    "profiles": 254,
    "minimum": [
      3.5190897891581567,
      12,
      5,
      "311698099440",
      88573500000
    ],
    "undershoots": []
  },
  {
    "label": "ABFF",
    "profiles": 285,
    "minimum": [
      2.7021919879062737,
      9,
      4,
      "2895750",
      1071630
    ],
    "undershoots": []
  },
  {
    "label": "ABEEF",
    "profiles": 285,
    "minimum": [
      2.1617535903250187,
      9,
      4,
      "2316600",
      1071630
    ],
    "undershoots": []
  },
  {
    "label": "ABEEEE",
    "profiles": 328,
    "minimum": [
      1.4142857142857144,
      8,
      3,
      "55440",
      39200
    ],
    "undershoots": []
  }
]
```

### `math-radio-four-slack-generic/finite_log.txt`

```text
ABF 197 (6.6485857609536865, 28, 9, '17065988165442784796614411815490722656250000', 2566859897584415917292214989963252799780000) 0
ABEF 254 (3.5190897891581567, 12, 5, '311698099440', 88573500000) 0
ABFF 285 (2.7021919879062737, 9, 4, '2895750', 1071630) 0
ABEEF 285 (2.1617535903250187, 9, 4, '2316600', 1071630) 0
ABEEEE 328 (1.4142857142857144, 8, 3, '55440', 39200) 0

```


---

## Source parametric-slack-four-functional-obstruction.md

# Four noncomplementary slack-four parametric profiles: universal weighted obstruction

**Group 13 mathematical research grid.** Scope D=d+4, s=D−2, top numerator profiles `(3,4,D−2)` and `(6,D−2)` odd D≥9, `(2,6,D−3)` D≥8 coprime3, `(8,D−4)` odd D≥11, ordinary ones filling support. Primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual and relation atom columns supported on at most two rows. All weighted rooted/cyclic graphs in these four ranges exceed earlier minimum-denominator sparse reference. Tiny D7 and D9 exceptions outside declared bounds remain separate, as do isolated/new small/near complementary profiles. No private target data.

## 1. Strict matching, strong B and compensation

Name B=D−a, where a=2,2,3,4 respectively, with other special roles weak. Strict witness sets cannot overlap except B with weak role h>a. Use signed inverse B class λ_B=−1/D, other g_k/D where g_k=k a^(-1) modD. For first profile g_3=(D+3)/2,g_4=2,g_O=(D+1)/2; second g_6=3,g_O=(D+1)/2; third g_6=2,g_2=2·3^(-1) modD,g_O=3^(-1) modD; fourth g_8=2,g_O=4^(-1) modD. All upper-safe in declared ranges (g≤D−k), parent-safe a g≥k (for a3,k2 g≥2). At any shared strict weak row h, with coefficient M and B coefficient N, strict gives N<hM/a≤g_h M, hence signed image positive. If a negative elsewhere, B coefficient W≥D+Σg_k W_k. Since all f numerators /g_k≤D−a, its x≤aW/D+(D−a)(W−D)/D<W, yielding alternative B strict witness not overlapping a weak strict row. Thus matching (other pairs disjoint) and strong B inverse affine `B_B≥D+Σg_k W_k`. Ordinary rows strong, weak h strict affine `[D+Σ(D−k)W]/h`. Leaf D/gcd(D,h).

Weak slopes≥1 except when B child of a role h>a. At most one such weak edge per cycle. Compensation:

- (3,4,B): h3→B slope2/3, its parent receives 3 with slope≥3/2 (h4:(D−3)/4≥3/2; B g3 or O D−3 stronger). h4→B slope1/2, parent receives4 slope≥2 except h3 at D9 where slope5/3; then next parent receives3 with slope≥6 (B or O, only two weak roles). All compensating products≥1 and strict intercepts strengthen.
- (6,B) with a2: weak slope1/3, next parent receives6 with slope≥3 (B3,O D−6≥3).
- (2,6,B) with a3: h2→B slope3/2 already safe. Weak h6→B slope1/2, next parent receives6 slope≥2 except h2 at D8 slope1; then next parent receives2 with slope≥2 (B g2 or O D−2). Weak-to-weak slopes≥1 throughout.
- (8,B) with a4: weak slope1/2, next parent receives8 slope≥2 (B2,O D−8≥3).

Every edge deletion slope times all other diagonal/weight ratios exceeds1, including in compensating triple: if delete any one of compensating rows its slope is used, all remaining ratios strictly larger than their slopes. Thus cutting cycle at attached recipient and retaining one child pays negative cycle determinant cancellation. Pure cycle containing strong row cuts there to leaf D. At branches retain weak B-child if needed, other deleted slopes≥1. Rank budget via unified p-adic argument: choose p|D whose exponent exceeds max exponent in all h. It exists because weak-role lcm respectively12,6,6,8 <D except D9/11 first case, where p3² or p11 works. Every leaf diagonal divisible by p and each component has nonzero mod-p h vector after dividing by its minimum component exponent. Thus sum max(1,leaf count)≤2. This gives one/two path arithmetic lower comparisons, except pure E/F or E/C cycle in two-weak-role cases. Such weak-only cycle slopes≥1; exact determinant lower at unit weights product unary costs−1, monotone in weights. Remainder contains B/O and cuts to one path. No claim modified graph feasible.

## 2. Exact universal and finite comparison

Normalize s0=1/D, H(O)=s0,H(B)=1−a s0,H(weak m)=m s0. Ordinary2−H(child), weak unary `(2−H(child))/m`, B unary1+g_child/D, leaf1/gcd(D,h). In each D mod3/4 class costs positive affine. Endpoint s0=0,1/20 via log concavity, compressed O-run motif scaled `2^(4−K−R) M` gives minima respectively1/12,1/6,1/12,1/8. Pure weak cycle normalized lower times scaled one-path remainder gives33/160 and8/45 for applicable profiles. The only possible correction replacing (2−s0) by2 at R=1,K=2 loses factor≤39/40. Hence ratio to explicit earlier R1=`D(D−4)(D−3)^2(2D−9)^(D−6)` at least `(39/480)[1+8/(2D−9)]^(D−6)`, degree-three monotone binomial at D21 exceeds1.404. Exact finite count-state DP for all declared scopes through D51 (22,22,29,21 profiles) compares path and pure lower to optimized prior reference, no undershoot, minimum ratios3.3039494,6.7280423,2.3047619,5.4616424. All exact Fraction/integer comparisons, rounded printed ratios only. This closes four claimed broad families.

## Appendix: exact complete source and receipts

### `math-radio-three-slack-generic/probe.py`

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks=2):
 out=set()
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;bs=[]
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in (('O',k) if bits[off+i] else (k,)))+(('O',) if bits[off+len(z)] else ());off+=len(z)+1
     if w:bs.append(w)
    R=sum(z.count('O') for z in bs)
    if R:out.add((R,tuple(bs)))
 return out

def score(s,x,y,t,R,bs,extras,g,power):
 H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
 def c(a,b):
  if b=='0':return F(1,g.get(a,1))
  if a=='O':return 2-H[b]
  if a in extras:return (2-H[b])/extras[a]
  if b=='O':return 1+y if a=='A' else 2-y
  if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)

def run(sp,extras,g,power,blocks=2):
 M=motifs(sp,blocks);sig={(R,tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))))):bs for R,bs in M};Rmax=max(R for R,_ in sig);breaks=sorted({F(0),F(1)}|{F(j,m) for m in extras.values() for j in range(1,m)});best=None;ct=0
 for s in (F(0),F(1,20)):
  for x in (s,F(1,2)):
   for lo,hi in zip(breaks,breaks[1:]):
    t={k:int((lo+hi)*m/2) for k,m in extras.items()}
    for y in (max(lo,s),min(hi,1-s)):
     H={'O':s,'A':x,'B':1-x,**{k:s*m for k,m in extras.items()}}
     def c(a,b):
      if b=='0':return F(1,g.get(a,1))
      if a=='O':return 2-H[b]
      if a in extras:return (2-H[b])/extras[a]
      if b=='O':return 1+y if a=='A' else 2-y
      if b in extras:return 1+extras[b]*y-t[b] if a=='A' else 2-extras[b]*y+t[b]
      return 1+s
     C={(a,b):c(a,b) for a in H for b in (*H,'0')};L=math.lcm(*(z.denominator for z in C.values()));C={k:int(v*L) for k,v in C.items()};zmin=None;w=None
     for (R,edges),bs in sig.items():
      # common denominator L^(Rmax+len(sp))*2^(Rmax-power)
      z=math.prod(C[e] for e in edges)*(2*L)**(Rmax-R);ct+=1
      if zmin is None or z<zmin:zmin=z;w=(R,bs)
     z=F(zmin,L**(Rmax+len(sp))*2**(Rmax-power))
     if best is None or z<best[0]:best=(z,*w,s,x,y)
 return {'sp':sp,'g':g,'power':power,'blocks':blocks,'motifs':len(M),'signatures':len(sig),'corners':ct,'minimum':str(best[0]),'float':float(best[0]),'witness':str(best)}
if __name__=='__main__':
 out=[]
 for g in (1,2,4):out.append(run('ABF',{'F':4},{'F':g},1))
 for e,f in itertools.product((1,2),(1,3)):out.append(run('ABEF',{'E':2,'F':3},{'E':e,'F':f},0))
 for e in (1,2):out.append(run('ABEEE',{'E':2},{'E':e},-1))
 print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-parametric/probe.py`

```python
import sys,itertools,math
from fractions import Fraction as F
sys.path.insert(0,'math-radio-three-slack-generic');from probe import motifs
for a,lab,ext,gs in [(2,'BEF',{'E':3,'F':4},[(1,1),(3,1)]),(2,'BC',{'C':6},[(1,),(3,)]),(3,'BEC',{'E':2,'C':6},[(1,1),(2,2)]),(4,'BC',{'C':8},[(1,)])]:
 def c(i,j,s,t,g):
  H={'O':s,'B':1-a*s,**{k:v*s for k,v in ext.items()}}
  if j=='0':return F(1,g.get(i,1))
  if i=='O':return 2-H[j]
  if i in ext:return (2-H[j])/ext[i]
  if j=='O':return (3+s)/2 if a==2 else (4+s)/3 if a==3 and t==2 else (5+s)/3 if a==3 else (5+s)/4 if t==2 else (7+s)/4
  k=ext[j]
  if k%a==0:return 1+F(k,a)*s
  if a==2:return (3+k*s)/2
  if a==3:return (5+2*s)/3 if t==2 else (4+2*s)/3
  assert False
 best=None
 for R,bs in motifs(lab):
  for s in (F(0),F(1,20)):
   for t in (1,2):
    for g0 in gs:
     z=math.prod(c(i,j,s,t,dict(zip(ext,g0))) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R)
     if best is None or z<best[0]:best=(z,R,bs,s,t,g0)
 print(lab,a,best,float(best[0]),flush=True)
 if len(ext)==2:
  e,f=ext;s=F(1,20);C=(2-ext[f]*s)/ext[e]*(2-ext[e]*s)/ext[f]-s*s
  m=min(math.prod(c(i,j,s,t,{}) for ls in bs for i,j in zip(ls,(*ls[1:],'0')))*F(2)**(4-len(lab)-R) for R,bs in motifs('B',1) for s in (F(0),F(1,20)) for t in (1,2))
  print('pure',lab,m,C,m*C,float(m*C))

```

### `math-radio-four-slack-parametric/finite.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
out=[]
for a,ext,start in ((2,(3,4),9),(2,(6,),9),(3,(2,6),8),(4,(8,),11)):
 rows=[]
 for D in range(start,52):
  if math.gcd(a,D)!=1:continue
  B=D-a;d=D-4;h=[B,*ext]+[1]*(D-3-len(ext));vals=sorted(set(h));cnt=tuple(h.count(i) for i in vals)
  ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
  def c(i,k):
   if k is None:return F(D,math.gcd(i,D))
   if i in ext:return F(2*D-k,i)
   return F(D+(-k*pow(i,-1,D))%D)
  @functools.lru_cache(None)
  def dp(rem,last,n,blocks):
   if not any(rem):return c(last,None)
   best=None
   for i,v in enumerate(vals):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=dp(q,v,1 if last is None else n,blocks)*(c(last,v) if last is not None else 1)
    if last is not None and n<blocks:z=min(z,c(last,None)*dp(q,v,n+1,blocks))
    best=z if best is None else min(z,best)
   return best
  z=dp(cnt,None,0,2);pure=[]
  if len(ext)==2:
   rem=list(cnt)
   for i in ext:rem[vals.index(i)]-=1
   C=c(*ext)*c(*ext[::-1])-1;pure.append(C*dp(tuple(rem),None,0,1))
  v=min(z,*pure) if pure else z
  rows.append((float(v/ref),D,str(v),ref,float(z/ref),float(min(pure)/ref) if pure else None))
 bad=[r for r in rows if r[0]<=1];out.append({'a':a,'ext':ext,'profiles':len(rows),'min':min(rows),'bad':bad});print(out[-1],flush=True)
print(json.dumps(out,indent=2))

```

### `math-radio-four-slack-parametric/probe_log.txt`

```text
BEF 2 (Fraction(1, 12), 4, (('O', 'E', 'O', 'B', 'F', 'O'), ('O',)), Fraction(0, 1), 1, (1, 1)) 0.08333333333333333
pure BEF 3/4 11/40 33/160 0.20625
BC 2 (Fraction(1, 6), 3, (('O',), ('O', 'B', 'C', 'O')), Fraction(0, 1), 1, (1,)) 0.16666666666666666
BEC 3 (Fraction(1, 12), 3, (('E', 'O'), ('O', 'B', 'C', 'O')), Fraction(0, 1), 1, (1, 1)) 0.08333333333333333
pure BEC 2/3 4/15 8/45 0.17777777777777778
BC 4 (Fraction(1, 8), 3, (('O',), ('O', 'B', 'C', 'O')), Fraction(0, 1), 1, (1,)) 0.125

```

### `math-radio-four-slack-parametric/finite_log.txt`

```text
{'a': 2, 'ext': (3, 4), 'profiles': 22, 'min': (3.303949357520786, 9, '14162445/4', 1071630, 3.303949357520786, 6.167372134038801), 'bad': []}
{'a': 2, 'ext': (6,), 'profiles': 22, 'min': (6.728042328042328, 9, '7209972', 1071630, 6.728042328042328, None), 'bad': []}
{'a': 3, 'ext': (2, 6), 'profiles': 29, 'min': (2.3047619047619046, 8, '271040/3', 39200, 2.3047619047619046, 3.951020408163265), 'bad': []}
{'a': 4, 'ext': (8,), 'profiles': 21, 'min': (5.461642405728091, 11, '17296167735/2', 1583421840, 5.461642405728091, None), 'bad': []}
[
  {
    "a": 2,
    "ext": [
      3,
      4
    ],
    "profiles": 22,
    "min": [
      3.303949357520786,
      9,
      "14162445/4",
      1071630,
      3.303949357520786,
      6.167372134038801
    ],
    "bad": []
  },
  {
    "a": 2,
    "ext": [
      6
    ],
    "profiles": 22,
    "min": [
      6.728042328042328,
      9,
      "7209972",
      1071630,
      6.728042328042328,
      null
    ],
    "bad": []
  },
  {
    "a": 3,
    "ext": [
      2,
      6
    ],
    "profiles": 29,
    "min": [
      2.3047619047619046,
      8,
      "271040/3",
      39200,
      2.3047619047619046,
      3.951020408163265
    ],
    "bad": []
  },
  {
    "a": 4,
    "ext": [
      8
    ],
    "profiles": 21,
    "min": [
      5.461642405728091,
      11,
      "17296167735/2",
      1583421840,
      5.461642405728091,
      null
    ],
    "bad": []
  }
]

```


---

## Source isolated-slack-four-functional-obstruction.md

# All sixteen isolated slack-four carry profiles: exact weighted functional obstruction

**Group 13 mathematical research grid.** Scope the sixteen isolated top H=2D profiles listed in four-slack complete carry theorem, D=d+4, s=D−2 (D11,13,17,19,23,29), ordinary ones filling support; primitive balanced integral residual x=A f, f=1−h/D, augmented cyclic quotient, positive dual, nonnegative integral relation atom columns supported on at most two rows. Every weighted rooted/cyclic graph in these sixteen profiles exceeds earlier minimum-denominator sparse reference. No arbitrary topology outside two-sparse, no live/private target.

## 1. Exact automatic matching and inverse-row gates

Every relation column has strict witness. Distinct columns can share only if their h sum>D. In each isolated profile there is either no such pair or exactly one pair H,K, both unique roles. In overlap case, choose H inverse class so `λ_H=−1/D, λ_i=g_i/D, g_i=−h_i H^(-1) modD`. The exact row verifier checks all g_i≤D−h_i, shared positivity `g_K(D−H)≥K`, and `max_i (D−h_i)/g_i≤H` for one orientation of every overlap pair. If matching fails, both have unique common strict row; signed image nonnegative there by strict K, elsewhere a negative row has H weight W≥D+Σg_i W_i, implying x≤(D−H)W/D+H(W−D)/D=W−H<W. Thus alternative H witness, contradiction. This proof is independent of support. The chosen orientations are H5,K7 at D11 both lists; H9,K7 at D13; H11,K7 for D17(2,3,7,11), H7,K13 for D17(2,7,13), H8,K11 for D17(3,8,11); H17,K7 at D23; H7,K23 at D29.

After strict matching, use local inverse class on any role h for which all other columns (including duplicate role copies) satisfy `g_k≤D−k` and `g_k(D−h)≥k`. These conditions imply signed y≤x and parent nonnegative by strict inequality, so B_h≥D+Σg_kW_k. Ordinary strong; other weak rows strict affine `[D+Σ(D−k)W]/h`. Exact verifier records all inverse role gates. For most rows weak slopes≥1; exactly four profiles have a possible weak slope<1: D11(2,3,5,7), h7 receives5 slope6/7; D13(2,7,9), h7 receives9 slope4/7; D17(2,3,7,11), h7 receives11 slope6/7; D23(2,3,7,17), h7 receives17 slope6/7. In each, h7 unique, so at most one weak subunit slope per cycle, and every possible next parent receives h7 with compensating slope at least4/3,3,4,5 respectively (table checked exactly). Thus product ratios>1 and any edge deletion slope times other ratios>1.

All D prime, every numerator unit. Matched graph functional, defect budget sum max(1,leaf count)≤2. Cut attached cycle at attached recipient retaining one child, paid by deletion slope and compensated ratios; bare strong cycle cut there to leafD. Branch cuts retain weak edge if needed. Comparing unit affine unary costs gives one/two paths; pure weak-only cycles have all slopes≥1 (none of subunit edges joins two weak roles) and lower `∏c(h_i,h_next)+(-1)^(length−1)` by monotonicity. Remaining component contains strong/O and has ≤1 leaf, so cuts to one path. Costs c(h,0)=D for unit leaf, c(h,k)=D+(-k h^(-1) modD) strong, (2D−k)/h weak. This is arithmetic lower comparison only.

## 2. Exact finite path and pure cycle comparison

Count-state DP exhausts every one/two-path role order, and every possible ordered pure weak cycle subset with a one-path remainder. Independently direct O-run compressed motif enumeration restores Q=2D−1 factors exactly, scales weak row denominators out, and verifies same minima of all cases. In 16 profiles total646,632 direct path motifs and3,300 pure remainder motifs, exact agreement. Closest path D13 `(2,3,3,5,7)` exact12909504400000/3 vs4038456669390, ratio1.0655476796; closest pure same profile ratio2.0142678254. Thus no undershoot in any case. These ratios displayed rounded; exact products and row-check receipts embedded below. All sixteen isolated top carry profiles excluded in specified model, no claim of global optimum.

## Appendix: complete exact source and receipts

### `verify.py`

```python
import math,itertools,functools,json
from fractions import Fraction as F
rows=[]
for D,sp in ((11, [2, 2, 2, 5, 7]), (11, [2, 3, 5, 7]), (13, [2, 2, 2, 3, 5, 7]), (13, [2, 3, 3, 5, 7]), (13, [2, 7, 9]), (13, [3, 4, 5, 7]), (17, [2, 3, 7, 11]), (17, [2, 5, 7, 9]), (17, [2, 7, 13]), (17, [3, 8, 11]), (19, [2, 2, 2, 3, 5, 13]), (19, [2, 3, 3, 5, 13]), (19, [2, 3, 4, 7, 10]), (19, [3, 4, 5, 13]), (23, [2, 3, 7, 17]), (29, [2, 3, 7, 23])):
 d=D-4;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=sp+[1]*(D-2-len(sp));vals=sorted(set(h));strong={1};inv=[]
 for H in set(sp):
  other=h[:];other.remove(H);j=pow(H,-1,D);g={k:(-j*k)%D for k in set(other)};a=all(z<=D-k for k,z in g.items());b=all(z*(D-H)>=k for k,z in g.items());inv.append({'h':H,'g':g,'class':a,'parent':b})
  if a and b:strong.add(H)
 def c(H,k):return F(D) if not k else F(D+(-k*pow(H,-1,D))%D) if H in strong else F(2*D-k,H)
 def path(h,blocks):
  V=sorted(set(h));cnt=tuple(h.count(v) for v in V)
  @functools.lru_cache(None)
  def f(rem,last,b):
   if not any(rem):return c(last,0),()
   best=None
   for i,v in enumerate(V):
    if not rem[i]:continue
    q=rem[:i]+(rem[i]-1,)+rem[i+1:];z,p=f(q,v,1 if not last else b);z*=c(last,v) if last else 1;ans=(z,(v,)+p)
    if last and b<blocks:
     z,p=f(q,v,b+1);ans=min(ans,(z*c(last,0),(0,v)+p))
    best=ans if best is None else min(best,ans)
   return best
  return f(cnt,0,0)
 z,p=path(h,2);pure=[];weak=[v for v in sp if v not in strong]
 for n in range(2,len(weak)+1):
  for seq in set(itertools.permutations(weak,n)):
   rem=h[:]
   for v in seq:rem.remove(v)
   P=math.prod(c(v,seq[(i+1)%n]) for i,v in enumerate(seq))+(-1)**(n-1)
   z2,p2=path(rem,1);pure.append([seq,str(P*z2),float(P*z2/ref),p2])
 print(D,sp,'strong',strong,'path',float(z/ref),'pure',min([x[2] for x in pure],default=None),flush=True)
 rows.append({'D':D,'sp':sp,'inverse':inv,'path':str(z),'path_ratio':float(z/ref),'pure':pure,'reference':ref,'sequence':p})
open('math-radio-four-slack-isolated/results.json','w').write(json.dumps(rows,indent=2))

```

### `replay.py`

```python
import math,itertools,json
from fractions import Fraction as F

def path(D,h,strong,blocks):
 sp=[k for k in h if k!=1];O=h.count(1);Q=2*D-1;vals=set(h);scale=math.prod(k for k in h if k not in strong);C={}
 for a in vals:
  for b in vals|{0}:
   z=F(D) if not b else F(D+(-b*pow(a,-1,D))%D) if a in strong else F(2*D-b,a)
   if a not in strong:z*=a
   assert z.denominator==1;C[a,b]=int(z)
 maxR=min(O,len(sp)+blocks);best=None;n=0
 for q in set(itertools.permutations(sp)):
  for cut in (range(len(q)+1) if blocks==2 else [len(q)]):
   chunks=[q[:cut]]+([q[cut:]] if blocks==2 else [])
   for bits in itertools.product((0,1),repeat=sum(len(z)+1 for z in chunks)):
    off=0;ls=[];ok=True
    for z in chunks:
     w=tuple(v for i,k in enumerate(z) for v in ((1,k) if bits[off+i] else (k,)))+((1,) if bits[off+len(z)] else ());off+=len(z)+1
     if w:ls.append(w)
    if not ls:continue
    r=sum(z.count(1) for z in ls)
    if not 1<=r<=maxR:continue
    x=math.prod(C[a,b] for z in ls for a,b in zip(z,(*z[1:],0)))*Q**(maxR-r);best=x if best is None else min(best,x);n+=1
 return F(best*Q**(O-maxR),scale),n
P=json.load(open('math-radio-four-slack-isolated/results.json'));out=[]
for z in P:
 D=z['D'];sp=z['sp'];h=sp+[1]*(D-2-len(sp));strong={1}|{r['h'] for r in z['inverse'] if r['class'] and r['parent']};v,n=path(D,h,strong,2);assert v==F(z['path']);pure_n=0
 for seq,p,_,__ in z['pure']:
  rem=h[:]
  for k in seq:rem.remove(k)
  x,c=path(D,rem,strong,1);pure_n+=c
  # pure weak unit cycle strict affine product
  Pcycle=math.prod(F(2*D-seq[(i+1)%len(seq)],k) for i,k in enumerate(seq))+(-1)**(len(seq)-1)
  assert x*Pcycle==F(p)
 out.append({'D':D,'sp':sp,'path_motifs':n,'pure_motifs':pure_n,'minimum':str(v)})
print(json.dumps(out,indent=2))

```

### `row_checks.py`

```python
import json,itertools
from fractions import Fraction as F
R=json.load(open('math-radio-four-slack-isolated/results.json'));S=[]
for r in R:
 D=r['D'];sp=r['sp'];vals=set(sp+[1]);strong={1}|{z['h'] for z in r['inverse'] if z['class'] and z['parent']};overlap=[(x,y) for x,y in itertools.combinations(sp,2) if x+y>D];w=[];cs=[]
 for pair in overlap:
  for h,k in (pair,pair[::-1]):
   g={v:(-v*pow(h,-1,D))%D for v in vals if v!=h};m=max(F(D-v,z) for v,z in g.items())
   if all(z<=D-v for v,z in g.items()) and g[k]*(D-h)>=k and m<=h:w.append((h,k,g,str(m)))
  assert w
 for h in sp:
  if h in strong:continue
  for k in vals:
   if h==k and sp.count(h)==1:continue
   q=F(D-k,h)
   if q>=1:continue
   P={v:F((-h*pow(v,-1,D))%D) if v in strong else F(D-h,v) for v in vals if v!=h or sp.count(h)>1};assert min(P.values())*q>=1;cs.append((h,k,str(q),{v:str(z) for v,z in P.items()}))
 S.append({'D':D,'sp':sp,'matching':w,'compensation':cs})
print(json.dumps(S,indent=2))

```

### `results.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 5,
          "2": 10,
          "5": 3,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "5615610000",
    "path_ratio": 3.5465028068578364,
    "pure": [
      [
        [
          2,
          2
        ],
        "10613502900",
        6.70289030496131,
        [
          1,
          1,
          2,
          5,
          1,
          7,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "10731430710",
        6.777366863905326,
        [
          1,
          1,
          5,
          1,
          7,
          1
        ]
      ]
    ],
    "reference": 1583421840,
    "sequence": [
      1,
      0,
      1,
      2,
      2,
      2,
      5,
      1,
      7,
      1
    ]
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 5,
          "3": 4,
          "5": 3,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 7,
          "2": 3,
          "5": 2,
          "7": 5
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 2,
          "2": 4,
          "3": 6,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "5": 4
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "2438779200",
    "path_ratio": 1.5401955046925462,
    "pure": [
      [
        [
          3,
          7
        ],
        "4312788480",
        2.7237141556668183,
        [
          1,
          1,
          1,
          2,
          1,
          5,
          1
        ]
      ],
      [
        [
          7,
          3
        ],
        "4312788480",
        2.7237141556668183,
        [
          1,
          1,
          1,
          2,
          1,
          5,
          1
        ]
      ]
    ],
    "reference": 1583421840,
    "sequence": [
      1,
      0,
      1,
      1,
      2,
      1,
      3,
      7,
      5,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "2": 12,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "5": 7,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "4339011456000",
    "path_ratio": 1.074423179747871,
    "pure": [
      [
        [
          5,
          2
        ],
        "9334377000000",
        2.3113723296206463,
        [
          1,
          1,
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5
        ],
        "9334377000000",
        2.3113723296206463,
        [
          1,
          1,
          1,
          1,
          2,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2
        ],
        "8286306600000",
        2.05184982243517,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2
        ],
        "9539078250000",
        2.3620603193053094,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5
        ],
        "9539078250000",
        2.3620603193053094,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2
        ],
        "9539078250000",
        2.3620603193053094,
        [
          1,
          1,
          1,
          1,
          2,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "8349081650000",
        2.0673941392718,
        [
          1,
          1,
          1,
          1,
          7,
          5,
          3,
          1
        ]
      ],
      [
        [
          5,
          2,
          2,
          2
        ],
        "9522019812500",
        2.357836320164921,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          5,
          2
        ],
        "9522019812500",
        2.357836320164921,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          5,
          2,
          2
        ],
        "9522019812500",
        2.357836320164921,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2,
          5
        ],
        "9522019812500",
        2.357836320164921,
        [
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ]
    ],
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      2,
      2,
      2,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      3,
      5,
      7
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 6,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "5": 7,
          "7": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "12909504400000/3",
    "path_ratio": 1.0655476796246812,
    "pure": [
      [
        [
          5,
          3
        ],
        "9151350000000",
        2.266051303549653,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          2,
          1
        ]
      ],
      [
        [
          3,
          3
        ],
        "24403600000000/3",
        2.0142678253774693,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          5,
          2,
          1
        ]
      ],
      [
        [
          3,
          5
        ],
        "9151350000000",
        2.266051303549653,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          2,
          1
        ]
      ],
      [
        [
          3,
          3,
          5
        ],
        "29989736562500/3",
        2.475346319780281,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          5,
          3,
          3
        ],
        "29989736562500/3",
        2.475346319780281,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ],
      [
        [
          3,
          5,
          3
        ],
        "29989736562500/3",
        2.475346319780281,
        [
          1,
          1,
          1,
          1,
          1,
          7,
          2,
          1
        ]
      ]
    ],
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      3,
      3,
      7,
      5,
      2,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      7,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 10,
          "2": 7,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "9": 2,
          "1": 6,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "9": 8,
          "2": 9,
          "1": 11
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "202568945312500/7",
    "path_ratio": 7.16571282744496,
    "pure": [],
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      7,
      9,
      2,
      1
    ]
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      5,
      7
    ],
    "inverse": [
      {
        "h": 3,
        "g": {
          "1": 4,
          "4": 3,
          "5": 7,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 3,
          "3": 9,
          "5": 2,
          "7": 8
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 5,
          "3": 2,
          "4": 7,
          "7": 9
        },
        "class": false,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 11,
          "3": 7,
          "4": 5,
          "5": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "8631569375000",
    "path_ratio": 2.1373435650366357,
    "pure": [
      [
        [
          4,
          5
        ],
        "18124589843750",
        4.487999086662896,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ],
      [
        [
          5,
          4
        ],
        "18124589843750",
        4.487999086662896,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          7,
          3,
          1
        ]
      ]
    ],
    "reference": 4038456669390,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      4,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      7,
      11
    ],
    "inverse": [
      {
        "h": 11,
        "g": {
          "1": 3,
          "2": 6,
          "3": 9,
          "7": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "11": 3,
          "1": 8,
          "3": 7,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 11,
          "2": 5,
          "11": 2,
          "7": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "11": 13,
          "1": 12,
          "2": 7,
          "3": 2
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "2608203065839971633000/7",
    "path_ratio": 4.6425229672743775,
    "pure": [],
    "reference": 80258178710937500000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      2,
      1,
      7,
      11,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      5,
      7,
      9
    ],
    "inverse": [
      {
        "h": 9,
        "g": {
          "1": 15,
          "2": 13,
          "5": 7,
          "7": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "9": 4,
          "5": 6,
          "1": 8,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "9": 5,
          "2": 3,
          "1": 10,
          "7": 2
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "9": 6,
          "2": 7,
          "5": 9,
          "1": 12
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "2589592486779218250000",
    "path_ratio": 32.265776876223974,
    "pure": [],
    "reference": 80258178710937500000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      5,
      2,
      1,
      9,
      7,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      7,
      13
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 8,
          "13": 2,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 13,
        "g": {
          "1": 13,
          "2": 9,
          "7": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 12,
          "2": 7,
          "13": 3
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "3887063923929248046600",
    "path_ratio": 48.43199766504947,
    "pure": [],
    "reference": 80258178710937500000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      13,
      7,
      2,
      1
    ]
  },
  {
    "D": 17,
    "sp": [
      3,
      8,
      11
    ],
    "inverse": [
      {
        "h": 8,
        "g": {
          "11": 5,
          "1": 2,
          "3": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 11,
        "g": {
          "8": 7,
          "1": 3,
          "3": 9
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "8": 3,
          "1": 11,
          "11": 2
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "2202482588931531601200",
    "path_ratio": 27.442469095444096,
    "pure": [],
    "reference": 80258178710937500000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      8,
      1,
      11,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 9,
          "2": 18,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "13": 2,
          "5": 11
        },
        "class": true,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "2763883359172717590510000",
    "path_ratio": 4.580440978935758,
    "pure": [
      [
        [
          2,
          2
        ],
        "5365687138640862235897500",
        8.892275851082074,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          2,
          13,
          5,
          3,
          1
        ]
      ],
      [
        [
          2,
          2,
          2
        ],
        "5383222063930538256276250",
        8.921335576085609,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          3,
          1
        ]
      ]
    ],
    "reference": 603409883869935121283040,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      2,
      2,
      13,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      3,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "1": 9,
          "13": 3,
          "3": 8,
          "5": 7
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "3": 18,
          "5": 11,
          "13": 2
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "2749476285421199995388000",
    "path_ratio": 4.5565648805544745,
    "pure": [
      [
        [
          3,
          3
        ],
        "17886702867795059310656000/3",
        9.880902598125452,
        [
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          1,
          13,
          5,
          2,
          1
        ]
      ]
    ],
    "reference": 603409883869935121283040,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      13,
      5,
      3,
      2,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      7,
      10
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 9,
          "3": 8,
          "4": 17,
          "7": 6,
          "10": 14
        },
        "class": false,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "2": 12,
          "4": 5,
          "7": 4,
          "10": 3
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "2": 9,
          "3": 4,
          "7": 3,
          "10": 7
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 8,
          "2": 16,
          "3": 5,
          "4": 13,
          "10": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 10,
        "g": {
          "1": 17,
          "2": 15,
          "3": 13,
          "4": 11,
          "7": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "8096052178253621988201600",
    "path_ratio": 13.417168652144127,
    "pure": [],
    "reference": 603409883869935121283040,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      4,
      3,
      1,
      10,
      7,
      1
    ]
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      5,
      13
    ],
    "inverse": [
      {
        "h": 13,
        "g": {
          "1": 16,
          "3": 10,
          "4": 7,
          "5": 4
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 6,
          "13": 2,
          "4": 5,
          "5": 11
        },
        "class": true,
        "parent": true
      },
      {
        "h": 4,
        "g": {
          "1": 14,
          "13": 11,
          "3": 4,
          "5": 13
        },
        "class": false,
        "parent": true
      },
      {
        "h": 5,
        "g": {
          "1": 15,
          "3": 7,
          "4": 3,
          "13": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "9607115798132111934434375/2",
    "path_ratio": 7.960688128372557,
    "pure": [],
    "reference": 603409883869935121283040,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      13,
      5,
      4,
      3,
      1
    ]
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      7,
      17
    ],
    "inverse": [
      {
        "h": 17,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "7": 5
        },
        "class": true,
        "parent": true
      },
      {
        "h": 2,
        "g": {
          "17": 3,
          "3": 10,
          "1": 11,
          "7": 8
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "17": 2,
          "2": 7,
          "1": 15,
          "7": 13
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "17": 14,
          "2": 3,
          "3": 16,
          "1": 13
        },
        "class": false,
        "parent": true
      }
    ],
    "path": "2198433572276403073712915039062500/7",
    "path_ratio": 5.295580817488523,
    "pure": [],
    "reference": 59306419771641918703452276487000,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      2,
      1,
      7,
      17,
      1
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      7,
      23
    ],
    "inverse": [
      {
        "h": 2,
        "g": {
          "1": 14,
          "3": 13,
          "23": 3,
          "7": 11
        },
        "class": true,
        "parent": true
      },
      {
        "h": 3,
        "g": {
          "1": 19,
          "2": 9,
          "23": 2,
          "7": 17
        },
        "class": true,
        "parent": true
      },
      {
        "h": 23,
        "g": {
          "1": 5,
          "2": 10,
          "3": 15,
          "7": 6
        },
        "class": true,
        "parent": true
      },
      {
        "h": 7,
        "g": {
          "1": 4,
          "2": 8,
          "3": 12,
          "23": 5
        },
        "class": true,
        "parent": true
      }
    ],
    "path": "6106455786551141981448040301557870628161619100",
    "path_ratio": 23.57243300243927,
    "pure": [],
    "reference": 259050721913993687565973902824030491715306150,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      3,
      2,
      1,
      7,
      1,
      23,
      1
    ]
  }
]
```

### `replay_log.txt`

```text
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      5,
      7
    ],
    "path_motifs": 11760,
    "pure_motifs": 104,
    "minimum": "5615610000"
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      7
    ],
    "path_motifs": 7440,
    "pure_motifs": 28,
    "minimum": "2438779200"
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "path_motifs": 183120,
    "pure_motifs": 1904,
    "minimum": "4339011456000"
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      3,
      5,
      7
    ],
    "path_motifs": 45360,
    "pure_motifs": 312,
    "minimum": "12909504400000/3"
  },
  {
    "D": 13,
    "sp": [
      2,
      7,
      9
    ],
    "path_motifs": 744,
    "pure_motifs": 0,
    "minimum": "202568945312500/7"
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      5,
      7
    ],
    "path_motifs": 7560,
    "pure_motifs": 28,
    "minimum": "8631569375000"
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      7,
      11
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "2608203065839971633000/7"
  },
  {
    "D": 17,
    "sp": [
      2,
      5,
      7,
      9
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "2589592486779218250000"
  },
  {
    "D": 17,
    "sp": [
      2,
      7,
      13
    ],
    "path_motifs": 744,
    "pure_motifs": 0,
    "minimum": "3887063923929248046600"
  },
  {
    "D": 17,
    "sp": [
      3,
      8,
      11
    ],
    "path_motifs": 744,
    "pure_motifs": 0,
    "minimum": "2202482588931531601200"
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "path_motifs": 214200,
    "pure_motifs": 834,
    "minimum": "2763883359172717590510000"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      3,
      5,
      13
    ],
    "path_motifs": 45720,
    "pure_motifs": 90,
    "minimum": "2749476285421199995388000"
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      7,
      10
    ],
    "path_motifs": 91440,
    "pure_motifs": 0,
    "minimum": "8096052178253621988201600"
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      5,
      13
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "9607115798132111934434375/2"
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      7,
      17
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "2198433572276403073712915039062500/7"
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      7,
      23
    ],
    "path_motifs": 7560,
    "pure_motifs": 0,
    "minimum": "6106455786551141981448040301557870628161619100"
  }
]

```

### `row_checks_replay.json`

```json
[
  {
    "D": 11,
    "sp": [
      2,
      2,
      2,
      5,
      7
    ],
    "matching": [
      [
        5,
        7,
        {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "5"
      ],
      [
        7,
        5,
        {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "10/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 11,
    "sp": [
      2,
      3,
      5,
      7
    ],
    "matching": [
      [
        5,
        7,
        {
          "1": 2,
          "2": 4,
          "3": 6,
          "7": 3
        },
        "5"
      ]
    ],
    "compensation": [
      [
        7,
        5,
        "6/7",
        {
          "1": "4",
          "2": "2",
          "3": "4/3",
          "5": "3"
        }
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 13,
    "sp": [
      2,
      3,
      3,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 13,
    "sp": [
      2,
      7,
      9
    ],
    "matching": [
      [
        9,
        7,
        {
          "2": 7,
          "1": 10,
          "7": 5
        },
        "11/7"
      ]
    ],
    "compensation": [
      [
        7,
        9,
        "4/7",
        {
          "9": "5",
          "2": "3",
          "1": "6"
        }
      ]
    ]
  },
  {
    "D": 13,
    "sp": [
      3,
      4,
      5,
      7
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      3,
      7,
      11
    ],
    "matching": [
      [
        11,
        7,
        {
          "1": 3,
          "2": 6,
          "3": 9,
          "7": 4
        },
        "16/3"
      ]
    ],
    "compensation": [
      [
        7,
        11,
        "6/7",
        {
          "1": "10",
          "2": "5",
          "3": "9",
          "11": "4"
        }
      ]
    ]
  },
  {
    "D": 17,
    "sp": [
      2,
      5,
      7,
      9
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      2,
      7,
      13
    ],
    "matching": [
      [
        7,
        13,
        {
          "1": 12,
          "2": 7,
          "13": 3
        },
        "15/7"
      ],
      [
        13,
        7,
        {
          "1": 13,
          "2": 9,
          "7": 6
        },
        "5/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 17,
    "sp": [
      3,
      8,
      11
    ],
    "matching": [
      [
        8,
        11,
        {
          "11": 5,
          "3": 6,
          "1": 2
        },
        "8"
      ],
      [
        11,
        8,
        {
          "8": 7,
          "3": 9,
          "1": 3
        },
        "16/3"
      ]
    ],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      2,
      2,
      3,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      3,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      2,
      3,
      4,
      7,
      10
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 19,
    "sp": [
      3,
      4,
      5,
      13
    ],
    "matching": [],
    "compensation": []
  },
  {
    "D": 23,
    "sp": [
      2,
      3,
      7,
      17
    ],
    "matching": [
      [
        17,
        7,
        {
          "1": 4,
          "2": 8,
          "3": 12,
          "7": 5
        },
        "11/2"
      ]
    ],
    "compensation": [
      [
        7,
        17,
        "6/7",
        {
          "1": "16",
          "2": "8",
          "3": "13",
          "17": "5"
        }
      ]
    ]
  },
  {
    "D": 29,
    "sp": [
      2,
      3,
      7,
      23
    ],
    "matching": [
      [
        7,
        23,
        {
          "1": 4,
          "2": 8,
          "3": 12,
          "23": 5
        },
        "7"
      ],
      [
        23,
        7,
        {
          "1": 5,
          "2": 10,
          "3": 15,
          "7": 6
        },
        "28/5"
      ]
    ],
    "compensation": []
  }
]

```

### `verify_log.txt`

```text
11 [2, 2, 2, 5, 7] strong {1, 5, 7} path 3.5465028068578364 pure 6.70289030496131
11 [2, 3, 5, 7] strong {1, 2, 5} path 1.5401955046925462 pure 2.7237141556668183
13 [2, 2, 2, 3, 5, 7] strong {1, 3, 7} path 1.074423179747871 pure 2.05184982243517
13 [2, 3, 3, 5, 7] strong {1, 2, 7} path 1.0655476796246812 pure 2.0142678253774693
13 [2, 7, 9] strong {1, 2, 9} path 7.16571282744496 pure None
13 [3, 4, 5, 7] strong {1, 3, 7} path 2.1373435650366357 pure 4.487999086662896
17 [2, 3, 7, 11] strong {3, 1, 2, 11} path 4.6425229672743775 pure None
17 [2, 5, 7, 9] strong {1, 2, 5, 7, 9} path 32.265776876223974 pure None
17 [2, 7, 13] strong {1, 2, 13, 7} path 48.43199766504947 pure None
17 [3, 8, 11] strong {8, 1, 11, 3} path 27.442469095444096 pure None
19 [2, 2, 2, 3, 5, 13] strong {1, 5, 3, 13} path 4.580440978935758 pure 8.892275851082074
19 [2, 3, 3, 5, 13] strong {1, 2, 5, 13} path 4.5565648805544745 pure 9.880902598125452
19 [2, 3, 4, 7, 10] strong {1, 3, 4, 7, 10} path 13.417168652144127 pure None
19 [3, 4, 5, 13] strong {1, 5, 3, 13} path 7.960688128372557 pure None
23 [2, 3, 7, 17] strong {1, 2, 3, 17} path 5.295580817488523 pure None
29 [2, 3, 7, 23] strong {1, 2, 3, 7, 23} path 23.57243300243927 pure None

```

