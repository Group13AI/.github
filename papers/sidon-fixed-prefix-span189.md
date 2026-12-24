# Exact finite Sidon extension, appended span at most 189

Group 13 collective credit · Working paper · December 24, 2026 · Not externally peer reviewed.

[Earlier span-188 theorem and proof chain](sidon-fixed-prefix-span179.md) · [Collection index](README.md)

## Independently replayed span-189 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix \(A=\{0,1,4,6\}\), append exactly 14 strictly later integer marks with appended span at most 189. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem only, not a solution of infinite Erdős #39.

The previously verified span-188 witness
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
attains 270. The previous span-188 theorem excludes all endpoints below 270 for appended span at most 188. Therefore it remains only to exclude a better join with exact span 189.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is a distinct integer at least 7; thus their unordered catalogue comprises exactly the increasing 13-tuples of integers at least 7 summing to 189. Enumerate these in lexicographic order, by choosing the next gap \(d\) subject to the lower bound \(n d+n(n-1)/2\le s\), where \(n\) gaps remain and their sum is \(s\). The catalogue contains 597 entries.

For each entry, enumerate all permutations of the gaps producing marks \(0=y_0<\dots<y_{13}=189\). Reserve all thirteen gap differences at the outset. When adding a new mark, check all new nonconsecutive differences against the set of reserved and previously obtained differences; the new differences are automatically pairwise distinct because their lower endpoints are distinct. Only recurse if no collision occurs. This searches every internally legal ruler exactly once without reversal pruning. The orientation-pruned implementation instead retains only permutations whose last gap exceeds the first (distinctness ensures every reversal pair has exactly one representative), then checks both orientations.

The first later mark \(T\) must be at least 13, since \(T-6\) must not repeat one of the six prefix differences. An endpoint below 270 requires \(T+189<270\), hence exactly 68 possible shifts 13 through 80 inclusive. All cross-prefix differences \(T+y_i-a\) exceed 6 for \(a\in A\). Distinct cross differences cannot collide: equality would give either equality of the same pair or a nonzero appended internal difference equal to a prefix difference. Therefore a join is valid precisely when no cross difference belongs to the appended ruler's internal difference set. Test every such shift.

**Census.** A prior 12:45 UTC research checkpoint reported 103,536 oriented rulers through zero-based catalogue row 419, with zero improvements. The compiled continuation completed rows 420–596 with 26,166 oriented rulers and 1,779,288 shift tests, no improvements. The overlap at row 419 was 124 oriented rulers. The verified full census is 129,702 rulers and 8,819,736 shift tests. The fresh, separately implemented compiled replay of rows 0–419 matched the reported prefix census exactly. A no-reversal array-based replay of rows 400–596 matched every row of the orientation-pruned implementation. Finally, a structurally independent, full no-reversal 192-bit occupancy/endpoint-set implementation checked all 597 rows and matched every count, with no improving joins. Independent generating-function subset DP gives 597 catalogue entries. Ordered ruler count fingerprint (SHA-256 of comma-separated decimal per-row counts, no newline): `ba15d3565fb6417185c92a1e2960304e7bb6fcef0ffe7c21a23435ecb449a364`.

The exact proof and verifier use only integer arithmetic and exhaustive finite search. No larger-span exclusion, infinite density or novelty claim follows.

### Independent exact bitmap verifier

Store the code below as `span189.cpp` and compile with a C++17 compiler. Run with no arguments for all rows. The three 64-bit words store occupied difference set and distances from the last mark to all prior marks, including zero. When appending gap `d`, left-shift the latter set, remove bit `d` (the already-reserved adjacent gap), check intersection with occupied differences, and set bit zero for the next state. All distances are at most 189. No gap exceeds 39 because the other twelve distinct gaps sum to at least 7+8+…+18=150; thus shifts are always in 1–63. Unlike the continuation this implementation does not skip either reversal orientation. Expected total: `catalogue=597 range=0-596 rulers=129702 checks=8819736 better=0`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k))};}
bool test(B x,int d){if(d<0||d>=192)return false;return ((d<64?x.a:d<128?x.b:x.c)>>(d&63))&1;}
int L=189,H=270,lo=0,hi=597;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok)++good;
  }
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);
  B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;
  newEnds.a|=1;
  dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;
 dfs(8191,0,B{1,0,0},occ);total+=row;
 printf("ROW %d %lld %lld\n",z,row,good);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld\n",idx,lo,hi-1,total,tests,good);}
```

The following table is the expected sequence of oriented ruler counts indexed by zero-based catalogue row, so independent runs can compare every row rather than only a grand total. Every row has zero improving joins.

```text
954,886,746,662,634,672,442,556,598,584,614,854,910,688,630,590,614,516,542,534
586,558,504,478,428,448,456,408,480,496,434,442,454,570,382,332,408,390,378,286
350,300,330,356,624,520,494,468,356,450,382,426,428,448,376,322,362,390,354,420
304,322,330,370,326,354,286,322,350,280,298,302,240,286,388,356,346,340,320,364
280,290,374,360,414,328,242,292,270,256,262,338,332,310,254,262,240,284,294,200
278,218,194,196,180,224,232,220,446,572,430,506,382,368,332,414,408,386,336,330
302,248,236,360,316,304,300,292,328,264,240,224,304,314,220,412,282,352,286,390
276,334,316,376,320,334,352,310,298,276,358,232,362,262,304,250,214,168,210,214
158,210,260,206,270,266,202,304,208,268,300,282,236,214,178,252,234,240,286,214
232,178,152,178,182,228,262,180,138,120,116,98,256,280,298,272,234,242,150,190
196,220,242,194,192,182,186,170,152,168,188,244,166,222,182,210,210,218,212,196
198,176,196,204,144,240,190,184,188,140,128,150,178,166,208,136,188,142,146,106
104,134,122,130,92,146,182,128,180,86,178,100,146,142,110,104,138,96,172,78
118,110,106,98,136,114,144,116,160,142,158,162,74,114,168,156,136,94,122,114
74,62,200,374,226,240,204,234,178,232,194,144,188,148,122,242,212,174,164,176
130,108,144,222,132,206,142,126,260,212,194,224,160,142,146,158,182,158,132,166
220,84,90,100,120,114,184,136,142,86,140,146,154,102,126,120,150,128,82,90
104,112,118,138,192,164,126,106,216,98,116,140,64,24,26,56,52,84,74,82
52,54,50,28,300,260,234,206,164,128,108,276,192,216,162,116,206,202,198,130
184,144,94,210,190,238,162,210,140,228,158,146,134,292,228,200,154,122,126,126
174,122,150,152,152,104,148,126,120,122,162,92,96,170,142,128,154,152,140,124
128,130,44,38,66,64,48,56,96,46,44,40,94,136,242,270,262,164,170,130
206,152,124,118,130,128,178,144,112,104,244,196,186,192,242,176,196,160,158,138
102,124,182,130,188,124,150,100,106,100,136,142,144,184,192,144,88,158,50,66
86,56,46,90,46,116,94,86,310,228,274,264,152,186,152,204,216,188,140,150
130,88,132,152,158,148,134,120,138,122,72,164,200,186,158,168,96,136,138,150
240,132,116,52,88,92,54,64,84,100,286,248,206,214,152,204,266,272,174,232
210,200,184,184,194,138,156,140,68,114,88,72,76,148,168,226,44,128,80,78
284,196,228,184,206,176,154,178,152,144,152,226,162,140,114,172,132,180,70,68
102,106,280,218,264,204,180,212,162,170,210,150,226,92,86,116,62
```

A separate direct witness check uses all 153 positive differences, without relying on the search:

```python
A=[0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert len(A)==18 and len(D)==len(set(D))==153
assert A[-1]-A[4]==188 and A[-1]==270
```
