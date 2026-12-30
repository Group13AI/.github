## Independently replayed span-193 optimum 263 (24 December 2026)

**Author: Group 13**

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 193. The minimum possible final endpoint of a Sidon set is exactly **263**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 193. The established span-192 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 193 is 193. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,43 of sum 193 gives exactly 1436 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=193. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. It additionally rejects an adjacent pair of gaps whose sum equals a reserved gap, since that would create a repeated nonconsecutive difference. This prefilter is necessary and cannot discard a valid ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 193, the shift T is in 13,...,76, exactly 64 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 256-bit occupancy/endpoint-distance method matched all 1436 per-set counts: 630,252 ordered rulers, 40,336,128 shift tests, 1 improving join relative to endpoint 270. The prior 600-row paired checkpoint was revalidated against both retained logs, with 368,886 oriented rulers and no improving joins; the remaining 836 rows were independently enumerated and reconciled. There was exactly one valid join below 270 across all 1,436 gap sets, in zero-based row 602, with shift T=70 and endpoint 263. Thus the displayed set is unique among all fixed-prefix extensions of appended span at most 193 having endpoint below 270. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `b653230bd2e767f1cbc9ba519b8fd7d63be44469c70c4fa1ef6871b8e48b2642`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `a09482b6b0d28479884c0ae5ad74c2f968c97e7e5dcc4058edd265c06023233a`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The four 64-bit words contain distances at most 193. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤43. This implementation does not prune reversal pairs. Expected final output: `catalogue=1436 range=0-1435 rulers=630252 checks=40336128 better=1 best=263`.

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
int L=193,H=270,lo=0,hi=1436;int best=270;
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
2284,2200,1870,1650,1514,1324,1288,1364,1420,1454,1562,1526,1296,2078,2016,1666,1596,1320,1742,1336
1432,1476,1470,1210,1362,1452,1382,1078,1212,1284,1182,1256,1142,1166,1246,1098,950,1178,1112,1194
1048,1318,832,934,1010,1030,1180,946,962,804,1138,932,1126,816,820,862,764,748,848,958
692,1280,1436,1048,1130,1106,1056,1034,1008,914,1076,1044,1320,1064,880,900,820,862,1014,774
884,942,880,940,864,690,916,782,826,832,758,716,826,810,576,690,712,740,718,746
766,682,760,740,634,1014,1018,936,830,904,794,696,796,976,898,810,800,848,760,798
942,652,600,614,756,564,790,650,770,622,710,786,806,698,786,714,672,552,626,788
758,584,540,534,628,558,762,618,564,594,516,652,494,584,626,648,602,530,640,524
558,510,460,486,462,462,420,408,386,1406,1276,1016,1480,1038,1100,956,1020,902,882,1126
1012,968,988,872,780,706,744,726,988,1008,742,966,694,738,720,838,630,588,620,640
690,698,760,710,1026,614,720,648,624,1062,990,1002,836,946,766,800,732,796,864,800
758,646,740,688,790,750,650,654,744,652,908,848,742,816,490,642,534,666,672,612
556,618,600,474,616,436,624,564,788,558,558,480,540,502,660,532,642,570,494,516
444,510,366,792,644,630,642,556,578,544,456,590,590,618,580,574,604,522,506,490
552,458,634,618,480,580,556,374,478,498,510,492,502,336,428,518,336,604,442,452
484,426,626,418,430,494,552,438,334,396,420,478,480,408,436,470,570,402,456,570
446,410,494,452,294,472,432,316,284,302,276,322,194,562,610,752,618,616,474,478
480,622,472,492,672,550,458,432,532,600,474,594,502,490,360,532,508,458,522,500
550,456,544,386,470,474,498,364,418,274,558,648,532,546,488,480,402,396,472,600
396,550,492,440,444,458,514,392,510,472,484,414,428,404,402,360,324,416,296,384
370,412,442,396,304,444,378,390,340,290,386,530,332,400,338,418,366,338,350,378
320,366,300,240,306,412,282,342,220,356,320,334,294,342,358,428,308,432,258,280
308,256,228,312,302,348,364,300,390,344,272,280,348,380,398,290,302,362,206,296
306,320,296,260,318,354,336,290,318,270,322,276,174,240,272,320,354,260,382,256
188,296,348,236,312,270,356,282,284,278,402,502,386,220,262,272,378,228,288,294
278,216,348,328,302,290,286,356,216,320,256,372,308,364,280,308,314,290,346,204
206,166,254,334,220,254,264,280,298,254,158,112,530,880,596,558,468,456,408,510
568,662,640,416,446,318,454,324,394,606,520,462,506,534,532,428,320,364,534,404
448,526,498,350,332,566,460,556,426,460,438,320,512,586,474,596,544,418,430,382
482,450,466,500,328,376,352,494,412,526,406,364,262,428,286,314,322,324,470,408
486,366,522,314,382,320,284,288,272,278,230,378,316,354,468,302,226,338,424,188
370,278,324,278,250,320,390,344,342,366,290,222,290,356,264,414,356,310,174,302
260,282,308,136,286,256,260,350,310,328,224,324,212,356,320,328,284,408,430,364
312,324,344,316,236,400,382,248,332,250,252,404,140,222,362,312,232,438,194,438
298,330,324,174,362,362,336,286,200,246,240,226,224,284,190,118,132,170,96,72
54,148,228,106,140,186,144,100,128,108,94,138,132,138,172,114,256,170,98,148
178,156,228,296,174,76,112,142,142,134,82,212,110,746,688,554,522,408,356,410
466,556,710,516,460,448,360,486,478,614,422,366,374,520,394,334,316,372,348,338
268,366,234,668,468,600,466,414,506,410,438,550,422,456,340,302,400,368,326,436
486,324,468,456,470,420,526,402,342,398,444,428,362,418,392,316,250,528,318,376
272,322,228,438,416,358,328,372,298,306,248,300,232,342,334,386,380,250,366,270
252,354,374,326,290,402,282,382,234,218,268,304,252,246,360,318,398,346,270,294
320,506,274,262,324,360,262,376,394,338,292,350,326,344,348,348,258,286,476,290
384,266,302,320,268,308,232,150,294,178,150,146,84,86,122,138,170,64,226,126
124,198,158,194,296,180,152,156,200,228,248,224,124,150,150,124,192,126,122,120
84,58,204,202,158,88,82,202,238,160,176,238,210,262,124,156,152,100,64,742
848,700,454,432,468,480,562,518,538,284,274,382,430,380,416,426,364,314,320,206
396,292,346,214,294,180,716,566,464,578,596,646,568,470,450,538,580,354,442,514
336,436,288,290,348,506,290,324,306,240,282,292,252,414,440,250,428,354,374,360
318,308,428,238,272,284,246,312,182,422,330,224,324,234,186,270,320,290,392,314
384,304,242,486,384,374,318,272,408,344,404,494,294,366,304,410,182,276,254,250
282,384,370,452,332,338,338,282,216,232,174,152,140,102,230,240,130,164,162,138
134,138,120,112,182,212,210,198,144,198,182,150,138,114,230,156,172,110,218,128
68,304,242,196,166,204,192,118,98,146,138,76,184,136,220,232,904,580,726,610
612,492,564,548,504,496,488,494,400,452,342,246,356,358,302,372,390,272,332,256
348,464,358,400,362,324,392,316,278,452,290,330,422,300,266,256,270,314,248,278
306,212,296,430,398,490,400,438,400,370,290,410,352,376,450,198,292,266,298,310
238,200,270,274,364,280,360,394,474,420,356,332,408,278,324,400,244,308,340,372
222,200,258,264,230,360,142,270,240,192,216,148,178,194,96,134,236,188,130,134
146,110,120,194,186,194,242,190,164,140,106,146,188,280,228,148,156,200,140,258
306,286,182,88,874,870,514,614,514,472,432,644,586,428,542,518,524,554,624,480
510,482,418,396,344,426,338,476,298,348,420,374,334,366,284,274,312,340,376,274
400,340,364,246,178,224,210,198,174,268,190,126,196,216,204,256,194,190,144,200
108,438,360,544,348,404,452,380,300,404,508,506,330,352,176,170,188,200,198,190
264,184,220,168,102,66,198,172,148,310,232,268,188,270,176,236,160,308,332,308
210,214,262,850,628,546,592,524,504,440,542,436,464,320,274,522,414,392,420,366
310,300,460,442,438,414,380,326,428,292,340,332,384,266,302,236,272,548,382,436
464,466,484,448,380,346,340,262,344,346,222,186,278,226,208,268,170,172,168,110
170,212,212,224,282,204,192,194,242,160,224,244,224,214,256,194,324,190,304,364
882,782,592,660,538,508,524,536,470,432,324,484,444,360,352,384,504,488,506,412
424,458,432,364,320,368,314,276,262,274,248,306,356,220,190,162,144,266,264,270
266,248,160,160,244,240,350,270,214,222,242,372,284,220,334,352
```

Expected improving-join counts by catalogue row (all unlisted rows have zero):
```text
602:1
```

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=193 and A[-1]==263
```
