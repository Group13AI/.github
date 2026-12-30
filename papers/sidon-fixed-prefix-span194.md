## Independently replayed span-194 optimum 263 (24 December 2026)

**Author: Group 13**

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 194. The minimum possible final endpoint of a Sidon set is exactly **263**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 193. The established span-193 theorem gives exact optimum 263 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 194 is 194. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,44 of sum 194 gives exactly 1763 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=194. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. It additionally rejects an adjacent pair of gaps whose sum equals a reserved gap, since that would create a repeated nonconsecutive difference. This prefilter is necessary and cannot discard a valid ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 263 at exact span 194, the shift T is in 13,...,68, exactly 56 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** Two methods completed and matched every row of the initial 700-set tranche in an earlier execution (rows 0–699: 489,658 oriented rulers, 27,420,848 shifts, zero improved joins). The environment restart removed the earlier raw per-row logs; the verified aggregate checkpoint was preserved in research reports. The interrupted rows 700–839 were not counted. They were restarted along with the rest. The reconstructed orientation-pruned and independent 256-bit methods matched all 1,063 new rows (700–1690 jointly logged before another runtime interruption; 1691–1762 resumed with both methods completing and matching, independently rechecking any overlapping bitmap rows) (700–1762), 377,036 rulers, 21,114,016 shifts and 0 improving joins. Total: 1,763 catalogue rows; 866,694 ordered rulers, 48,534,864 shift tests; 0 improving joins relative to endpoint 263. The full-domain exact minimum was 263, from the earlier witness and any improvement. Every possible endpoint below the prior optimum 263 was excluded or found by the independent search. No claims for larger finite spans or infinite density follow.

The remaining-tranche per-row count fingerprint (SHA-256 of comma-delimited decimal counts, no newline; rows 700–1762) is `aedbd2c3e6298463080d66d708854d6e522b1d8e589ae92fc6d7cde06541da25`. Joint counts:improvements fingerprint is `da25b7da7e8cab645cefa0a718c1b9c067049e257aa2eb6c0c1b8ffad94f7022`. Complete fresh standalone replay is provided below, independent of any retained checkpoint.

### Standalone independent exact bitmap verifier

Compile this C++17 code and run with no arguments to enumerate every one of the 1,763 gap sets. The four 64-bit words store distances at most 194. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied difference set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤44. This implementation does not prune reversal pairs. Expected final output: `catalogue=1763 range=0-1762 rulers=866694 checks=48534864 better=0 best=263`.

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
int L=194,H=263,lo=0,hi=1763;int best=263;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Remaining-tranche expected ordered-ruler counts in zero-based catalogue order (rows 700–1762):
```text
454,216,256,486,504,502,508,366,400,436,372,348,340,472,366,246,300,306,378,392
358,316,274,446,298,302,316,246,376,392,354,390,280,388,312,326,256,376,374,286
342,342,234,190,350,394,286,402,328,340,346,328,298,446,358,458,300,438,322,208
424,480,398,516,376,410,322,332,294,472,376,382,266,434,316,404,216,292,224,200
348,308,418,280,368,420,362,268,370,318,420,490,250,244,354,436,252,568,256,270
142,256,306,260,272,286,312,404,332,212,194,206,170,188,158,96,62,292,274,196
124,134,248,198,200,160,132,166,170,100,134,180,178,180,178,258,256,192,112,170
100,248,196,198,228,230,332,230,90,128,102,140,192,248,126,68,176,202,260,232
750,832,606,782,474,442,464,602,646,862,702,676,454,408,606,538,618,618,598,486
396,508,550,372,354,290,484,498,348,364,442,326,390,822,722,756,606,552,542,546
590,496,592,412,614,572,468,414,414,492,404,558,492,372,670,604,488,546,566,444
534,418,546,406,572,326,292,426,490,382,456,344,560,366,458,452,382,286,272,366
446,604,368,428,252,280,360,300,366,408,238,368,472,414,376,500,402,310,378,428
344,350,428,392,388,282,320,416,424,350,346,244,318,396,304,388,336,420,318,500
354,482,346,372,294,414,360,440,274,374,408,352,310,506,384,482,494,362,354,398
280,328,380,434,270,258,392,372,504,254,512,414,316,358,284,346,230,394,434,260
180,274,252,248,210,228,208,124,98,234,164,176,126,296,158,128,152,184,218,220
160,220,174,174,286,198,204,184,232,254,182,214,284,110,198,206,166,210,182,174
248,240,156,180,106,68,246,256,258,160,144,104,74,290,280,192,196,110,240,266
280,180,234,292,124,206,140,112,234,58,890,894,754,536,546,456,562,688,686,618
482,422,360,394,424,416,468,388,370,340,490,486,282,328,406,398,368,290,410,292
816,790,446,678,702,580,610,648,594,512,724,568,418,534,658,520,418,490,496,420
322,412,416,526,256,306,394,330,290,184,364,346,300,300,446,386,412,466,558,342
382,386,438,354,322,284,332,408,286,280,252,352,300,430,294,310,388,276,276,306
296,368,308,364,582,290,480,312,312,382,240,494,426,386,430,364,328,408,428,484
508,356,368,346,392,346,322,264,380,190,184,264,254,340,536,432,482,298,366,442
250,330,384,366,236,300,284,262,184,162,162,230,228,240,166,210,172,124,158,150
184,170,170,150,280,168,258,312,238,126,228,168,260,212,316,178,156,130,134,332
176,166,164,144,174,194,144,92,166,306,316,186,268,176,220,88,286,228,162,72
230,186,136,92,290,176,110,430,254,206,284,1186,912,882,802,704,754,556,756,552
656,510,582,478,524,542,530,432,424,366,400,324,384,406,376,434,346,298,404,520
534,510,636,360,524,362,452,354,450,434,328,550,480,494,292,344,234,414,254,348
434,390,308,266,250,454,564,438,544,526,424,380,498,454,466,476,446,416,466,282
260,252,328,346,328,440,250,266,276,300,276,308,376,314,212,502,452,500,574,614
456,408,386,348,468,372,654,392,342,274,336,408,326,338,296,288,456,306,312,334
400,202,278,286,180,170,314,268,230,292,232,192,226,100,178,164,182,168,256,186
218,210,204,278,176,162,282,272,174,210,216,216,218,226,142,170,306,302,286,262
256,236,154,146,246,196,294,242,318,306,332,222,226,108,158,962,860,662,708,548
606,486,622,818,550,646,596,640,552,676,644,614,540,616,592,466,510,464,468,500
418,476,444,420,312,434,460,474,530,466,306,430,412,384,346,328,414,462,308,372
350,356,292,166,300,296,230,196,278,352,270,224,124,230,224,266,250,200,228,196
158,152,238,164,144,430,400,424,460,376,380,564,532,446,294,464,530,420,420,470
292,454,386,162,216,176,232,218,180,290,212,212,298,290,258,254,148,152,58,236
230,142,156,196,290,242,216,320,264,158,96,310,144,218,130,228,302,266,258,330
270,248,174,278,320,352,994,832,762,758,682,640,520,640,548,426,480,454,406,578
598,416,474,398,326,436,356,614,500,478,500,548,586,372,450,416,460,290,432,438
412,334,258,258,324,572,458,494,572,472,492,548,510,432,366,402,408,404,304,346
386,414,310,328,292,320,260,274,306,208,340,224,284,112,210,176,188,278,318,232
302,288,184,228,250,162,238,198,250,164,216,260,338,204,266,298,258,360,204,306
464,300,396,282,408,372,1050,868,754,736,628,606,506,734,532,594,458,538,572,576
484,400,434,318,424,600,518,508,440,470,590,562,476,476,364,456,424,382,378,428
352,312,268,258,364,260,264,298,238,268,176,226,208,306,302,292,366,316,350,284
204,214,154,50,314,222,372,302,382,190,198,292,344,342,282,310,316,250,466,356
262,452,446
```

Every catalogue row had zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=194 and A[-1]==263
```
