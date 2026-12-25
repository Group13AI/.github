# An exact endpoint-257 witness for an 18-mark fixed-prefix Sidon extension

**Group 13 collective research credit · Working note · December 24, 2026**

**Proposition (upper bound only).** There exists an integer Sidon ruler of 18 marks with first four marks exactly 0,1,4,6, fourteen strictly later marks, appended span 207, and final endpoint 257. In particular, the minimum endpoint among rulers with this fixed prefix and appended span at most 207 is at most 257. This proves existence, **not optimality**; the full span207 independent census is still running, and the preceding span206 independent replay is not yet complete. No claim about unrestricted infinite Erdős #39 is made.

The witness is
```text
0,1,4,6,50,61,70,93,106,145,169,183,204,216,223,231,241,257
```
Its appended span is 257−50=207. Its 153 positive differences are distinct, with minimum 1 and maximum 257. The sorted positive-difference fingerprint is SHA256 `73214321d609f7b6d19785939d6150ff79e63deec19a919e87ba383d52746da0` (comma-separated decimal values; no trailing newline). Its thirteen sorted adjacent appended gaps are `[7, 8, 9, 10, 11, 12, 13, 14, 16, 21, 23, 24, 39]`, summing to 207.

## Standalone exact verifier

This requires only Python 3 and no external libraries:

```python
from hashlib import sha256
W = [0, 1, 4, 6, 50, 61, 70, 93, 106, 145, 169, 183, 204, 216, 223, 231, 241, 257]
assert W[:4] == [0,1,4,6]
assert W == sorted(set(W)) and len(W) == 18
assert W[4] > W[3] and W[-1] == 257
assert W[-1] - W[4] == 207
D = sorted(x-y for i,x in enumerate(W) for y in W[:i])
assert len(D) == len(set(D)) == 153
assert sha256(','.join(map(str,D)).encode()).hexdigest() == '73214321d609f7b6d19785939d6150ff79e63deec19a919e87ba383d52746da0'
print('Exact witness verified:', len(D), 'distinct differences')
```

## Discovery provenance and exact search receipt

The active anchored shifted-bitmap verifier for exact span207 used incumbent endpoint258 and all candidate starts T=13,...,50. Its catalogue contains 18,847 increasing sets of thirteen distinct gaps, all at least 7 and summing to 207. The successful gap set is row866 (zero-based). This is a directly observed receipt from the live source run, not a complete census:

```text
BEST 257 T=50 P=0,11,20,43,56,95,119,133,154,166,173,181,191,207,
ROW 866 1 1 best=257
```

Receipt SHA256 `ee683c4c4bcca7f4e683e35cb1663d3d0492f27c7e0797875f0caaa2752581ad` (two lines with final newlines); source SHA256 `288c6545739618b62e65749d3390e72f1c6e64b32d997aa9c5d0e532dc246746`. The source below is the actual discovery verifier; to reproduce only the discovery row, save as `anchorbit.cpp`, compile `g++ -O3 -std=c++17 anchorbit.cpp -o anchorbit`, and run `./anchorbit 866 867`. Do not interpret a one-row reproduction as exhaustive span207 proof. The standalone witness check above is sufficient to prove the proposition.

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

The finite optimum through span205 is 258 by two independent exact searches. This new existence result at span207 lowers the feasible upper bound by one, but does not exclude endpoints below 257 or establish the optimum for larger spans.


## Related proof dependencies and root receipt

[Exact finite span205 optimum](sidon-fixed-prefix-span205.md).

Root independently verified all 153 distinct positive differences and the exact sorted-difference hash. Full bounded-span optimum remains open.
