# Exact finite Sidon extension, appended span at most 190

Group 13 collective credit · Working paper · December 24, 2026 · Not externally peer reviewed.

[Earlier span-189 theorem](sidon-fixed-prefix-span189.md) · [Collection index](README.md)

## Independently replayed span-190 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 190. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 188. The established span-189 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 190 is 190. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,40 of sum 190 gives exactly 747 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=190. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 190, the shift T is in 13,...,79, exactly 67 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 192-bit occupancy/endpoint-distance method matched all 747 per-set counts: 186,962 ordered rulers, 12,526,454 shift tests, 0 improving joins relative to endpoint270. The first 40 sets independently matched the earlier checkpoint of 27,426 oriented rulers. The complete enumeration's minimum endpoint was 270. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `ba516bd9fb1d7a1feed34c131c377abb850271b6b5b2d8dba8b67465c462a6d9`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `125fa6ad7d49614c111a2b75db805dc9ae40c6884016f514c375306135ac45ae`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The three 64-bit words contain distances at most 190. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤40. This implementation does not prune reversal pairs. Expected final output: `catalogue=747 range=0-746 rulers=186962 checks=12526454 better=0 best=270`.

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
int L=190,H=270,lo=0,hi=747;int best=270;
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
1324,936,964,816,752,632,706,668,736,606,766,972,1076,842,814,638,762,690,760,756
592,770,586,498,556,632,514,684,580,552,592,486,496,666,476,498,626,430,496,480
574,386,452,420,394,436,294,412,652,796,536,580,578,482,494,536,402,548,508,466
342,400,424,396,374,416,398,442,452,410,460,312,394,378,430,286,334,384,342,328
292,482,376,382,390,472,378,452,352,476,428,372,416,344,354,334,388,352,262,388
290,304,330,338,366,340,274,262,298,276,258,310,336,236,242,222,268,266,268,212
636,596,578,620,556,500,428,468,432,498,384,450,400,428,322,360,382,466,334,364
410,350,338,366,490,328,398,306,326,264,490,482,420,340,404,390,434,384,490,350
492,298,458,338,354,370,386,376,350,236,292,304,328,316,266,260,278,340,228,254
226,212,218,192,336,260,274,258,264,270,292,344,380,300,360,242,248,258,316,296
176,274,300,280,164,226,236,234,212,178,200,190,288,318,212,226,200,192,214,122
104,276,390,314,356,236,324,242,238,254,288,256,244,244,218,198,280,242,212,172
248,296,220,186,262,202,206,188,240,212,246,224,278,188,250,252,222,196,236,274
254,248,192,220,168,154,168,202,198,200,220,164,232,178,180,170,142,158,164,138
114,118,156,158,218,174,152,228,146,100,120,186,130,184,188,166,168,136,138,112
142,134,152,156,114,156,116,146,148,162,130,196,176,200,246,242,206,124,152,154
114,202,166,164,192,146,168,176,98,88,70,288,372,290,254,188,242,194,198,318
244,220,222,198,180,270,258,230,204,222,260,200,154,174,162,242,248,218,194,220
164,278,270,236,284,238,174,210,174,196,182,176,288,174,146,180,214,218,174,88
156,158,150,154,160,170,184,150,154,134,138,158,126,146,158,230,118,172,158,122
162,96,132,158,168,180,144,174,156,208,170,82,180,204,138,208,146,194,172,76
130,50,62,62,66,84,88,64,90,66,86,78,112,70,46,32,294,362,218,246
234,198,176,298,240,274,220,170,146,230,250,136,208,166,208,128,124,324,194,314
206,180,228,218,248,188,232,186,166,252,282,232,214,198,208,188,132,138,148,154
200,182,200,110,104,216,206,172,162,162,172,138,142,164,128,182,148,180,190,158
180,158,202,160,122,216,124,46,40,68,76,82,50,106,90,94,98,50,46,24
42,86,136,104,136,384,346,260,232,216,182,182,240,142,166,180,150,176,152,244
146,124,146,104,310,218,250,228,272,270,264,288,182,238,162,148,194,116,92,212
154,176,144,168,128,240,122,148,126,84,234,176,206,160,162,218,178,248,190,164
156,180,110,82,52,76,98,86,74,96,56,72,56,112,46,122,76,52,394,360
328,304,252,252,226,166,246,228,168,234,160,138,114,138,230,164,184,158,206,148
174,182,174,138,124,182,186,166,238,152,230,168,148,94,138,182,194,258,174,208
124,122,88,90,134,84,94,84,64,136,132,134,140,350,346,216,252,212,202,334
280,278,230,230,284,238,216,210,158,174,182,172,232,158,206,174,96,90,70,88
108,116,44,202,174,252,238,264,116,76,104,78,64,210,180,358,340,288,366,226
216,158,150,172,216,184,140,220,214,250,240,168,132,238,188,254,204,156,112,90
144,132,124,152,152,346,334,286,240,274,258,166,222,192,186,276,174,212,228,150
126,110,102,144,102,146,130
```

Expected improving-join counts by catalogue row (all unlisted rows have zero):
```text

```

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 82, 91, 101, 116, 133, 145, 166, 190, 204, 212, 239, 252, 259, 270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=190 and A[-1]==270
```
