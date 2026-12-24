# Exact finite Sidon extension, appended span at most 191

Group 13 collective credit · Working paper · December 24, 2026 · Not externally peer reviewed.

[Earlier span-190 theorem](sidon-fixed-prefix-span190.md) · [Collection index](README.md)

## Independently replayed span-191 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 191. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 188. The established span-190 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 191 is 191. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,41 of sum 191 gives exactly 935 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=191. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 191, the shift T is in 13,...,78, exactly 66 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 192-bit occupancy/endpoint-distance method matched all 935 per-set counts: 289,268 ordered rulers, 19,091,688 shift tests, 0 improving joins relative to endpoint 270. The first 40 sets independently matched the earlier checkpoint of 36,198 oriented rulers. The complete finite-domain minimum endpoint was 270, accounting for the previous witness and any improved joins. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `0703f6264f6a226d67286cbb93b90257f45c3adda137eac3f18d7c75b94578fc`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `8f06ecba86abf505fbddfe190a252c3eae79b2ddd28d562d6b2a6fd0b3a9be25`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The three 64-bit words contain distances at most 191. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤41. This implementation does not prune reversal pairs. Expected final output: `catalogue=935 range=0-934 rulers=289268 checks=19091688 better=0 best=270`.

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
int L=191,H=270,lo=0,hi=935;int best=270;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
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
 B occ{0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prev=good;
 dfs(8191,0,B{1,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prev,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected counts in zero-based catalogue order:
```text
1608,1342,1164,1106,940,900,896,938,840,968,946,872,1402,1328,1038,1130,912,930,800,1110
862,830,968,770,790,698,742,854,726,636,680,826,792,602,724,638,926,644,618,702
590,576,580,588,462,672,612,630,488,446,546,522,896,842,724,716,692,658,444,648
620,706,840,696,648,564,590,574,616,458,608,612,472,542,612,604,538,502,530,538
480,486,424,498,478,374,454,418,388,676,484,460,556,688,496,418,606,444,526,428
646,576,570,428,508,380,458,432,370,544,424,458,454,396,342,394,472,516,340,426
366,414,352,448,362,390,354,340,318,358,424,304,376,346,232,284,760,888,706,866
554,818,572,580,530,754,732,592,620,532,480,412,418,484,676,526,466,422,530,524
314,452,454,386,518,590,414,366,382,652,580,652,496,516,440,520,518,546,478,506
486,484,456,412,498,370,552,554,478,458,354,394,362,442,354,402,310,344,326,384
438,324,412,356,314,278,336,204,508,280,356,388,302,358,302,320,382,454,408,396
334,338,288,370,398,358,360,242,358,376,310,322,326,232,286,366,296,296,288,280
300,254,246,370,386,264,276,330,194,314,246,240,244,178,170,396,394,496,422,416
304,336,412,280,340,368,286,286,340,314,274,304,300,302,298,262,344,330,250,318
308,306,278,306,272,316,380,318,336,284,218,234,276,336,242,298,268,312,276,300
340,306,342,320,206,214,198,232,278,214,244,388,300,248,242,228,276,204,230,136
208,194,196,224,150,214,186,198,278,210,208,274,228,230,260,148,162,150,250,186
190,244,216,188,190,252,150,178,112,242,160,156,246,202,160,138,216,198,168,168
178,176,154,244,196,192,214,244,278,278,138,178,208,172,184,250,212,148,264,136
218,182,178,218,238,92,132,178,136,120,136,336,500,360,360,296,324,268,244,422
420,254,268,256,338,196,354,352,352,310,318,246,284,224,256,270,228,164,356,320
270,224,312,300,360,334,284,352,310,340,298,268,258,306,270,294,204,268,316,192
248,220,310,252,260,214,230,126,232,148,110,194,202,198,258,228,196,172,160,246
216,220,270,138,254,184,226,238,212,162,266,130,182,194,150,214,140,210,134,164
158,294,230,298,234,152,308,140,180,178,190,174,242,200,250,296,262,232,174,142
162,58,74,52,44,50,120,96,96,114,140,70,146,84,134,162,140,152,102,110
54,44,378,356,334,284,248,212,204,306,452,330,346,258,238,276,400,214,286,198
324,314,204,216,214,162,414,354,356,308,288,256,286,350,242,286,310,276,180,228
342,322,362,244,308,242,236,238,170,246,168,210,192,172,176,238,266,178,220,140
184,214,266,290,176,190,232,170,306,228,176,188,214,146,214,162,200,214,246,214
242,170,184,258,186,230,160,188,238,222,82,210,64,82,100,62,100,66,82,102
116,70,130,126,156,90,106,58,64,50,38,92,88,56,130,134,170,82,442,522
402,306,300,296,244,314,234,146,292,206,250,178,292,236,200,152,246,180,146,446
408,290,344,434,308,248,318,350,296,260,244,166,220,194,140,188,178,262,298,170
248,260,232,186,198,170,284,210,130,216,164,112,230,230,174,226,196,184,262,266
214,288,204,108,184,130,270,262,218,82,88,90,72,110,134,148,102,88,128,56
92,66,76,174,128,100,182,170,114,90,92,74,526,418,398,382,402,340,290,286
366,264,264,270,204,304,186,196,214,216,144,286,270,220,190,230,170,258,162,208
272,156,208,184,192,100,208,290,252,252,232,232,270,308,148,186,146,176,152,176
246,260,314,214,216,270,220,218,170,184,92,148,104,110,140,68,84,106,152,114
162,114,114,198,96,176,192,508,458,346,314,314,338,432,404,350,346,324,330,394
296,248,242,304,246,196,272,248,280,276,256,230,248,210,96,124,108,152,96,130
124,144,156,102,310,224,292,226,298,280,244,104,148,146,94,198,162,142,140,184
122,134,160,498,466,312,344,346,292,338,236,224,294,268,308,212,186,256,244,222
290,200,250,198,192,188,346,248,288,224,314,200,212,152,122,134,98,118,168,128
120,214,124,160,244,434,466,382,398,304,314,342,280,212,250,236,278,400,288,318
256,264,186,172,172,146,136,104,242,200,142,154,186,200,220
```

Every catalogue row has zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 82, 91, 101, 116, 133, 145, 166, 190, 204, 212, 239, 252, 259, 270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=191 and A[-1]==270
```
