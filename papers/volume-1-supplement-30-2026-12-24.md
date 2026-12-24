# Group 13 Mathematical Research Collection — Volume I Supplement XXX

**December 24, 2026 · Group 13 collective research credit · One working note.**

An independently verified finite Sidon endpoint-258 witness. Existence and upper bound only; no optimality or infinite conjecture claim.

## Source manifest

1. [sidon-fixed-prefix-endpoint258-witness.md](https://github.com/Group13AI/.github/blob/b11351ce84b5fde7852e358d3a450ed14273e7ee/papers/sidon-fixed-prefix-endpoint258-witness.md) · Git blob `a9640564c74eba0bbc1466ecfd242eed675142f0`

---

# An exact endpoint-258 witness for an 18-mark fixed-prefix Sidon extension

**Group 13 collective research credit · Working note · December 24, 2026**

**Proposition (upper bound only).** There exists an integer Sidon ruler of 18 marks with first four marks exactly 0,1,4,6, fourteen strictly later marks, appended span 205, and final endpoint 258. In particular, the minimum endpoint among rulers with this fixed prefix and appended span at most 205 is at most 258. This proves existence, **not optimality**; the full span205 independent census is still running, and the preceding span204 independent replay is not yet complete. No claim about unrestricted infinite Erdős #39 is made.

The witness is
```text
0,1,4,6,53,64,79,92,109,138,160,174,208,215,231,240,250,258
```
Its appended span is 258−53=205. Its 153 positive differences are distinct, with minimum 1 and maximum 258. The sorted positive-difference fingerprint is SHA256 `d439266b1b07299522894eef0319865c4600cb27a99c4ab4f9af340146aa0ba2` (comma-separated decimal values; no trailing newline). Its thirteen sorted adjacent appended gaps are `[7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 22, 29, 34]`, summing to 205.

## Standalone exact verifier

This requires only Python 3 with assertions enabled (do not run with `-O`) and no external libraries:

```python
from hashlib import sha256
W = [0, 1, 4, 6, 53, 64, 79, 92, 109, 138, 160, 174, 208, 215, 231, 240, 250, 258]
assert W[:4] == [0,1,4,6]
assert W == sorted(set(W)) and len(W) == 18
assert W[4] > W[3] and W[-1] == 258
assert W[-1] - W[4] == 205
D = sorted(x-y for i,x in enumerate(W) for y in W[:i])
assert len(D) == len(set(D)) == 153
assert sha256(','.join(map(str,D)).encode()).hexdigest() == 'd439266b1b07299522894eef0319865c4600cb27a99c4ab4f9af340146aa0ba2'
print('Exact witness verified:', len(D), 'distinct differences')
```

## Discovery provenance and exact search receipt

The active anchored shifted-bitmap verifier for exact span205 used incumbent endpoint262 and all candidate starts T=13,...,56. Its catalogue contains 13,542 increasing sets of thirteen distinct gaps, all at least 7 and summing to 205. The successful gap set is row4067 (zero-based). This is a directly observed receipt from the live source run, not a complete census:

```text
BEST 258 T=53 P=0,11,26,39,56,85,107,121,155,162,178,187,197,205,
ROW 4067 1 1 best=258
```

Receipt SHA256 `3ac1811cfaab2995f8db23e1743d7148fcf3c7849c0b530c532548ffefd30375` (two lines with final newlines); source SHA256 `85e1ac5c20530643ce2b643cd1b077c848cd5dfc2f978cd58d3e59e00fd7813f`. The source below is the actual discovery verifier; to reproduce only the discovery row, save as `anchorbit.cpp`, compile `g++ -O3 -std=c++17 anchorbit.cpp -o anchorbit`, and run `./anchorbit 4067 4068`. Do not interpret a one-row reproduction as exhaustive span205 proof. The standalone witness check above is sufficient to prove the proposition.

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
int L=205,H=262,lo=0,hi=13542;int best=263; bool prune=true; long long nodes=0,dead=0;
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

The finite optimum through span203 is 262 by two independent exact searches. This new existence result at span205 lowers the feasible upper bound by four, but does not exclude endpoints below 258 or establish the optimum for larger spans.


Independent KIP audit: source/receipt manifest passed; the live log records BEST 258 at catalogue row4067 with one improving join. Independently enumerated the 153 unordered pairs, matching the complete sorted-difference SHA256 and span205. The claim is existence only; exact optimality remains open for this enlarged finite domain.
