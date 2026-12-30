## Independently replayed span-192 optimum 270 (24 December 2026)

**Author: Group 13**

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 192. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 188. The established span-191 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 192 is 192. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,42 of sum 192 gives exactly 1158 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=192. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. It additionally rejects an adjacent pair of gaps whose sum equals a reserved gap, since that would create a repeated nonconsecutive difference. This prefilter is necessary and cannot discard a valid ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 192, the shift T is in 13,...,77, exactly 65 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 256-bit occupancy/endpoint-distance method matched all 1158 per-set counts: 410,628 ordered rulers, 26,690,820 shift tests, 0 improving joins relative to endpoint 270. The first 40 sets independently matched the earlier checkpoint of 44,432 oriented rulers. The complete finite-domain minimum endpoint was 270, accounting for the previous witness and any improved joins. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `9634113ab1b04328816ebe77183fa699cf67ac9906da7c5f26fa929db98a71d2`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `64b59044f853e5e2bcf44dc6be4b6c2c010de90789b83d1ae9e565e921ae2ec7`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The four 64-bit words contain distances at most 192. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤42. This implementation does not prune reversal pairs. Expected final output: `catalogue=1158 range=0-1157 rulers=410628 checks=26690820 better=0 best=270`.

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
int L=192,H=270,lo=0,hi=1158;int best=270;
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
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prev=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prev,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected counts in zero-based catalogue order:
```text
1840,1576,1602,1284,1212,1012,1132,1070,1214,1092,1264,1066,1578,1568,1442,1246,1264,1336,904,1058
1086,1108,1112,1222,1034,980,818,1014,900,1012,784,874,876,804,786,730,854,912,994,772
688,716,740,794,792,662,682,650,798,734,694,752,566,678,696,598,968,908,972,804
904,870,600,832,756,800,856,788,704,722,670,558,666,592,638,678,666,646,700,618
722,498,610,534,530,590,516,540,522,610,490,538,536,614,500,432,918,746,708,622
712,642,560,568,630,572,654,652,680,726,642,510,458,624,456,468,528,636,522,572
572,530,586,538,538,370,550,630,522,466,414,532,486,422,416,484,404,382,450,416
398,408,438,424,398,430,400,318,412,324,1082,1014,958,984,904,846,710,780,626,700
816,752,798,528,826,584,594,570,644,646,648,558,534,574,594,778,548,518,468,540
474,658,658,604,602,424,426,866,706,684,730,770,518,552,522,632,884,602,756,470
628,580,486,544,468,486,570,660,564,578,488,464,520,440,538,454,538,436,442,442
340,482,480,464,480,406,450,348,314,348,518,386,332,310,626,454,422,402,418,406
414,452,476,462,410,494,508,382,476,324,324,446,468,426,526,368,328,416,352,376
318,382,338,324,352,374,322,458,358,312,328,334,234,308,490,444,332,332,350,338
250,420,318,334,292,204,288,202,260,158,160,458,486,620,498,334,402,376,494,428
514,402,406,360,356,440,332,362,402,354,336,384,370,330,402,400,366,356,400,356
376,392,286,288,424,440,526,322,444,350,298,396,370,380,394,316,342,430,344,334
458,328,410,376,324,276,322,252,302,282,348,236,410,330,266,386,324,220,244,360
328,318,240,256,264,274,208,236,192,192,206,224,280,288,196,260,192,288,222,288
350,296,174,202,152,182,256,200,242,312,274,278,224,240,282,230,190,170,214,148
192,260,140,284,260,220,194,258,232,148,230,208,272,234,198,168,238,268,216,244
230,292,256,270,342,352,162,202,318,226,286,254,212,266,242,244,314,152,294,284
226,288,224,296,218,204,162,140,208,186,208,150,170,80,446,556,466,338,402,332
344,314,430,490,324,392,312,294,320,276,392,372,314,350,440,366,372,364,306,284
430,272,320,220,556,420,352,262,416,328,266,456,456,404,444,352,262,318,436,272
362,324,278,290,300,288,330,346,292,264,292,254,294,426,308,378,302,278,264,178
174,258,336,192,348,250,286,404,222,230,248,230,192,176,218,250,158,280,240,204
198,224,240,250,252,234,240,224,288,132,200,234,212,230,236,206,186,280,160,200
180,178,314,280,310,266,194,266,300,178,342,192,246,182,120,334,278,270,194,306
244,216,222,354,162,200,252,206,142,210,102,82,84,64,34,108,128,82,92,144
114,102,124,122,118,134,108,148,112,146,98,174,156,78,130,102,108,118,448,578
422,420,302,314,328,350,506,398,372,278,290,388,284,350,328,286,340,350,232,286
194,336,214,254,132,640,394,394,314,408,340,396,304,326,304,358,314,338,240,278
280,356,362,346,340,264,328,240,274,378,276,214,358,246,220,186,170,188,264,274
302,280,228,218,142,156,226,278,380,316,288,270,196,286,274,308,276,318,190,154
222,238,298,170,280,220,186,276,232,282,238,278,284,286,280,332,236,260,218,240
300,294,280,182,244,210,182,200,104,92,154,40,56,138,156,84,152,116,142,160
130,172,156,182,136,186,108,146,100,78,88,62,42,156,128,116,68,166,148,108
196,186,118,168,584,538,498,322,330,376,384,392,434,322,274,248,266,282,334,202
268,224,314,242,192,190,192,180,538,438,312,434,454,516,398,416,336,438,336,350
382,320,220,194,292,352,212,240,220,164,210,316,250,272,214,316,218,188,246,226
208,208,206,168,214,206,188,224,168,274,232,348,194,210,330,236,222,290,304,250
298,296,230,302,200,214,272,168,158,308,330,236,232,220,104,134,112,98,204,96
122,146,68,102,82,264,102,92,72,140,94,66,88,172,140,128,78,112,264,102
142,114,102,148,122,130,218,594,544,492,528,366,464,354,384,420,336,310,302,362
274,268,288,252,244,262,246,232,322,356,386,232,302,252,184,288,296,330,198,280
140,198,192,260,216,176,314,404,330,252,334,304,360,242,280,338,204,188,222,256
144,184,206,220,272,358,466,256,278,240,348,354,146,294,264,194,262,234,138,136
154,136,124,92,246,94,112,94,144,134,116,110,164,154,110,100,204,188,194,164
126,250,176,112,686,550,508,354,404,354,348,544,410,460,372,404,320,382,494,330
388,304,284,392,338,272,216,348,324,344,288,312,234,340,308,290,270,258,192,154
136,138,214,124,194,72,126,152,152,130,94,316,282,384,288,340,370,302,272,404
182,126,130,188,168,136,122,114,150,188,122,114,226,196,190,124,154,216,186,232
572,498,418,408,366,394,332,252,340,236,318,338,372,252,294,262,468,310,366,260
292,268,324,326,230,248,160,430,374,320,294,282,290,302,240,274,272,196,118,260
160,174,118,148,172,224,162,224,134,216,110,244,198,262,186,258,594,460,496,456
410,336,360,330,430,290,402,300,336,274,374,340,370,254,334,394,258,282,242,248
198,224,202,178,102,94,154,184,206,170,108,164,184,214,180,214,288,270
```

Every catalogue row has zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 82, 91, 101, 116, 133, 145, 166, 190, 204, 212, 239, 252, 259, 270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=192 and A[-1]==270
```
