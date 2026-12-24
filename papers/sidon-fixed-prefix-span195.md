# Independently verified finite Sidon optimum through appended span 195

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 195. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **263**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263` has 153 distinct positive pairwise differences and appended span 193. The prior [span-194 result](sidon-fixed-prefix-span194.md) proves endpoint 263 is optimal on all smaller spans.

## Exhaustive exact reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 195 at the exact new span; their maximum is 45 since the other twelve sum to at least 150. Enumerate all sorted distinct gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 2164 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=195. Premark all thirteen adjacent gaps as occupied differences. When appending another normalized position, reject if any new nonadjacent difference is already occupied; all new differences from a common endpoint are inherently distinct. This test enumerates exactly all valid internal rulers. Reversal preserves the difference set, and the first independent verifier visits one orientation (last gap larger than first gap), then tests both orientations. It can also reject adjacent pairs whose sum equals an already reserved gap, necessarily a collision. The second verifier performs no reversal pruning; its endpoint-distance and occupied-difference bitsets are shifted exactly using four 64-bit limbs and retain all distances up to 195.

The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 263 with exact appended span 195, test precisely T=13,...,67, i.e. 55 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain. The two independent implementations test every potential shift.

## Independent full census

Both implementations matched all 2164 catalogue row counts and improving-join counts: **1,325,418 oriented rulers, 72,897,990 shift checks, 0 improving joins** below the prior endpoint 263. The optimal value follows by selecting the smallest exact verified endpoint, including the earlier witness. No conclusions follow for bigger spans or the infinite density problem.

SHA256 fingerprints of comma-delimited counts (no final newline): `a3d85dd5414dd9c6c17e6cf7ff5b80b2542b540e6686c2b3a8f4eb71121bcfbd`, and count:improvements pairs `ce9e53f75f475821465a2fa48f9b4650c57d2ad31d7a13f61d3bd5372f459379`.

## Reproduction

Independent catalogue count and attaining witness check:
```python
D=[[0]*196 for _ in range(14)]; D[0][0]=1
for g in range(7,46):
    for k in range(13,0,-1):
        for s in range(g,196): D[k][s]+=D[k-1][s-g]
assert D[13][195]==2164
W=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=195 and W[-1]==263
```

Independent array reversal verifier (save as verify.cpp, compile C++17 with -O3, run without arguments):
```cpp
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
int L=195,H=263,lo=0,hi=2164;
int g[13], y[14];bool used[512];unsigned adjacency[13];
long long total=0,better=0,sets=0,row_rulers=0,row_better=0;int best=263;
void witness(int t,bool rev){
 int end=t+L;if(end>=best)return;best=end;
 printf("BEST %d T=%d reverse=%d P=",end,t,rev);
 for(int j=0;j<14;j++)printf("%d,",rev?L-y[13-j]:y[j]);puts("");fflush(stdout);
}
void visit(unsigned mask,int k,unsigned lim,int last){
 if(!mask){
  row_rulers+=2;
  for(int t=13;t+L<H;++t){
   bool a=false,b=false;
   for(int j=0;j<14&&!(a&&b);++j){
    int p=t+y[j],q=t+L-y[j];
    a|=used[p]||used[p-1]||used[p-4]||used[p-6];
    b|=used[q]||used[q-1]||used[q-4]||used[q-6];
   }
   row_better+=(!a)+(!b);if(!a)witness(t,false);if(!b)witness(t,true);
  }return;
 }
 if(!(mask&lim))return;
 for(unsigned m=mask&(last<0?8191u:adjacency[last]);m;m&=m-1){
  unsigned b=m&-m;int i=__builtin_ctz(b),p=y[k]+g[i],j=k-1;
  if(k==12&&!(b&lim))continue;
  for(;j>=0;--j)if(used[p-y[j]])break;if(j>=0)continue;
  for(j=0;j<k;j++)used[p-y[j]]=true;
  y[k+1]=p;visit(mask^b,k+1,k?lim:~((b<<1)-1),i);
  for(j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=sets++;if(z<lo||z>=hi)return;
 row_rulers=0;row_better=0;for(int d:g)used[d]=true;
 for(int i=0;i<13;i++){adjacency[i]=0;for(int j=0;j<13;j++)if(i!=j&&!used[g[i]+g[j]])adjacency[i]|=1u<<j;}
 visit(8191,0,~0u,-1);for(int d:g)used[d]=false;total+=row_rulers;better+=row_better;
 printf("ROW %d %lld %lld cumulative=%lld best=%d\n",z,row_rulers,row_better,total,best);fflush(stdout);return;}
 int n=13-k;for(int i=a;n*i+n*(n-1)/2<=rem;i++){g[k]=i;gen(k+1,i+1,rem-i);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);best=H;gen(0,7,L);printf("FINAL spans=%d sets=%lld range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",L,sets,lo,hi-1,total,total*(H-L-13),better,best);}
```

Independent bitset full orientation verifier (same compilation, no arguments):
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
int L=195,H=263,lo=0,hi=2164;int best=263;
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

Expected final totals: `rulers=1325418 checks=72897990 better=0 best=263`.

Expected canonical row ordered-ruler counts (index 0..2163):
```text
3314,3110,2752,2876,2424,2126,1910,2158,2268,2144,2268,2352,2204,2366,2882,3132,2582,2540,2254,2434
2066,2264,2180,2104,2040,2328,2362,2220,2020,2036,1978,1860,1804,1714,1764,1776,1596,1866,1830,1620
1620,1774,1884,1504,1622,1592,1614,1184,1454,1354,1616,1636,1534,1406,1270,1426,1566,1824,1302,1620
1282,1292,1346,1386,1088,1350,1512,1188,1258,1262,2070,2154,1686,1814,1800,1954,1434,1428,1662,1652
1292,1648,1812,1576,1600,1534,1342,1462,1262,1160,1380,1150,1524,1300,1484,1362,1404,1468,1148,1270
1318,1194,1090,1122,1206,1260,966,1330,1258,1268,872,1238,1022,1042,974,986,1216,950,1190,1100
1120,1128,1548,1498,1352,1376,1440,1308,894,1308,1296,1084,1360,1448,1294,1430,1102,1340,1166,1370
1170,1054,1132,926,1066,1252,948,846,1108,1184,1038,1036,1124,1216,984,974,990,1154,846,1080
998,892,932,906,932,838,1136,760,742,828,888,1022,734,834,928,954,870,1032,1048,872
1022,1080,872,820,722,1010,1150,846,656,922,872,896,984,824,892,880,790,778,756,860
554,852,542,670,534,552,1870,1994,1508,1922,1692,2012,1202,1536,1358,1594,1378,1626,1466,1666
1316,1452,1170,984,1412,1178,1052,1454,1332,1398,1284,1084,1290,1204,1270,1146,1080,1146,1108,1006
1016,1196,1034,1428,950,1116,1106,1008,848,978,960,984,1002,796,1604,1372,1720,1312,1326,1340
1624,1176,954,1510,1522,1082,1314,1018,1138,1002,1026,1080,1052,1158,890,1098,1010,1152,1248,1020
1180,1180,1096,862,1054,984,1224,914,1010,924,936,944,950,856,802,824,1008,708,1040,836
822,1054,792,1130,978,656,902,718,834,734,808,724,944,810,792,978,852,780,652,814
714,920,680,618,526,762,1102,1104,1046,1160,942,868,906,636,722,1082,1202,968,988,886
836,782,884,854,674,898,876,578,858,850,928,916,914,876,868,794,790,788,692,652
700,780,624,536,538,596,652,818,626,678,872,694,904,660,776,656,672,700,812,634
776,872,764,636,764,874,452,522,566,552,696,694,594,688,722,858,526,598,410,682
636,706,710,872,758,712,482,702,682,688,694,826,700,642,544,508,414,528,614,468
426,556,624,344,430,352,258,882,1006,1030,1104,938,756,654,718,946,910,1016,904,1078
966,686,686,680,802,740,762,766,764,796,590,670,782,766,582,732,688,618,802,776
828,662,506,778,732,672,604,576,772,592,666,836,914,868,712,972,814,714,692,572
928,958,674,876,596,900,648,790,734,776,740,732,678,580,858,714,786,666,566,540
684,680,682,472,506,694,656,406,570,538,770,736,560,708,594,418,728,456,572,726
534,480,604,472,732,510,562,640,496,534,560,562,714,686,576,552,610,588,504,656
476,430,380,536,586,520,594,454,590,386,598,470,642,430,434,508,546,382,552,540
462,472,346,386,356,522,444,396,390,392,528,474,492,450,506,472,424,534,404,388
464,392,462,504,610,492,346,548,494,324,522,360,402,386,346,388,314,434,528,532
648,440,352,472,308,562,496,512,446,462,440,520,402,256,430,496,406,356,360,576
532,628,620,572,446,406,308,450,720,596,588,436,410,604,500,560,408,412,496,632
558,420,518,430,470,474,432,318,330,458,484,452,390,480,596,392,438,374,454,494
328,540,506,492,530,510,352,414,360,350,344,372,364,486,484,556,738,452,522,408
460,624,586,412,398,430,334,258,386,232,274,268,294,466,258,304,350,496,472,446
406,380,440,298,358,202,314,342,114,898,1278,990,1054,830,650,500,650,828,852,972
806,770,684,484,688,598,648,714,964,844,834,712,856,812,788,704,664,424,612,662
756,430,478,636,686,552,684,516,512,962,710,710,656,806,764,560,648,976,806,810
890,976,712,630,662,692,692,590,580,556,706,722,696,608,572,486,752,740,480,760
730,690,604,406,662,568,630,462,582,556,570,436,592,644,874,698,530,628,656,594
524,540,482,558,614,386,568,542,438,318,352,704,564,622,700,466,476,528,616,492
348,486,480,602,322,536,372,478,432,498,550,388,382,444,560,624,470,536,360,360
434,374,560,564,514,490,536,600,428,448,450,382,430,558,454,274,538,456,270,368
286,480,488,494,456,390,582,396,356,356,500,424,420,646,512,612,542,516,412,282
624,648,510,518,528,364,552,466,420,440,618,588,414,464,372,604,454,420,386,490
324,426,246,524,326,466,600,456,428,496,554,416,332,474,470,454,436,418,428,458
460,448,542,388,468,494,440,444,246,484,210,334,344,326,232,416,348,448,362,408
456,296,308,258,232,290,286,208,218,144,78,326,366,334,192,184,302,246,228,204
242,212,152,196,260,168,182,176,268,192,192,202,220,320,354,232,320,278,170,242
126,244,240,206,356,256,334,306,382,352,214,102,126,94,212,150,188,242,248,290
264,138,54,190,146,194,224,384,198,1044,1046,1066,866,664,572,516,806,824,840,1166
834,968,698,582,720,744,746,830,634,646,472,796,696,822,608,504,418,584,678,432
416,648,658,466,438,464,1026,806,724,722,820,780,688,796,876,802,496,790,590,872
578,462,520,638,730,488,574,610,506,534,862,684,600,620,820,906,550,644,602,592
560,546,740,630,412,476,520,782,458,540,494,500,458,742,534,544,576,508,454,438
642,654,634,534,478,586,434,392,324,408,400,498,378,380,540,492,494,482,514,366
424,376,522,398,512,402,496,462,472,518,510,430,518,516,570,526,454,480,462,294
394,454,564,432,376,594,368,532,476,340,604,506,676,488,414,510,274,486,678,456
488,430,650,416,362,436,482,546,382,478,500,530,472,456,586,430,380,392,518,396
436,392,396,416,396,588,490,490,610,496,336,562,654,376,412,460,358,278,404,486
354,422,404,322,438,304,270,406,326,250,298,274,174,166,392,238,312,202,164,318
308,238,192,174,298,250,280,156,390,238,208,234,340,322,140,272,222,254,284,294
282,366,386,250,302,150,172,242,208,162,280,236,138,252,220,250,296,332,298,190
224,134,102,354,394,248,224,336,164,152,116,344,348,284,236,268,182,104,358,298
326,294,280,202,258,382,358,152,192,236,166,292,174,298,314,38,136,1230,1324,1100
826,682,702,658,852,918,882,766,560,572,426,640,460,692,582,622,596,516,538,722
424,380,390,590,498,368,420,538,340,410,1244,1068,814,738,1018,848,888,914,766,698
974,746,856,608,602,838,628,454,574,548,614,636,600,512,630,490,342,422,518,596
432,542,448,322,396,622,428,434,312,646,708,488,632,532,566,498,576,436,590,582
412,430,508,514,376,406,470,408,538,352,526,354,498,432,478,436,368,426,262,438
390,432,314,626,506,508,656,448,562,716,510,350,410,454,308,372,634,430,490,516
534,440,538,564,582,530,496,554,486,456,438,482,376,484,476,436,372,216,346,274
364,358,424,550,646,622,636,472,500,526,486,696,412,396,486,622,404,430,332,252
338,334,224,274,202,184,266,262,234,298,332,286,232,194,210,160,224,208,172,244
164,174,170,384,324,248,224,370,424,222,236,160,274,280,238,260,336,242,442,352
262,264,106,462,310,324,228,210,192,76,266,214,318,202,128,162,414,344,410,236
368,290,230,212,296,380,148,428,326,268,154,160,318,328,222,206,114,336,298,180
170,88,574,420,264,308,294,326,160,1524,1050,1180,978,832,876,888,854,1004,968,746
806,580,738,750,678,584,586,588,472,548,636,420,490,508,574,504,608,508,412,660
710,696,534,682,624,554,532,574,458,588,354,396,490,514,554,482,792,542,452,408
312,390,556,336,398,520,394,574,294,374,470,406,278,634,664,638,532,692,600,672
548,576,666,508,646,664,580,620,616,378,390,284,518,292,446,452,374,314,348,450
404,302,260,330,322,460,512,358,432,234,572,602,740,660,592,600,440,740,414,494
526,480,500,484,312,556,386,498,450,432,694,250,440,342,584,250,458,482,432,358
468,528,392,564,460,264,460,404,284,258,274,266,276,216,462,338,258,200,328,224
310,236,160,238,216,182,374,216,182,224,358,218,340,320,362,386,194,262,318,336
236,330,304,266,246,146,286,226,258,332,154,414,232,190,142,366,488,334,276,334
214,172,186,348,222,246,308,258,408,278,398,448,438,420,258,312,230,154,176,218
204,1214,1280,1020,878,742,878,694,872,1110,932,854,776,916,830,822,940,788,780,784
638,654,658,606,702,566,636,640,714,656,576,516,660,582,682,628,492,612,574,618
500,544,482,550,728,598,340,596,598,540,520,476,578,452,502,464,416,262,440,404
228,338,346,442,442,276,324,170,234,392,260,430,290,270,350,322,242,338,226,154
212,176,258,246,212,678,456,696,582,520,532,688,636,524,614,482,482,538,632,640
646,500,494,496,530,480,458,520,178,280,300,324,324,292,218,294,354,392,226,320
254,426,360,214,462,316,340,344,228,130,114,230,424,342,156,226,390,288,406,188
448,410,286,444,182,162,308,408,248,290,246,204,316,186,356,468,280,130,436,468
370,334,272,334,308,304,474,414,418,326,1416,1042,972,930,862,824,752,792,812,560
724,612,660,594,624,576,720,574,652,618,516,500,452,524,740,680,726,600,706,520
580,758,464,672,606,508,560,428,426,512,552,434,420,336,386,390,370,716,542,666
666,582,564,554,676,484,604,530,542,468,550,628,432,362,432,456,566,506,522,424
348,292,558,288,348,286,508,256,402,272,212,298,264,236,234,230,372,210,276,344
386,442,340,342,446,310,334,434,292,266,250,358,234,306,136,334,206,300,326,338
482,368,210,348,214,326,414,376,432,236,232,338,372,396,376,328,472,172,394,400
354,442,388,1148,1304,998,966,882,950,668,916,724,742,694,648,562,690,806,634,716
550,518,452,408,842,602,804,524,624,698,780,636,680,598,476,470,512,644,454,426
350,472,490,452,410,360,454,428,444,392,342,336,394,344,282,256,212,392,354,242
424,390,412,430,452,424,450,324,266,338,238,338,250,102,298,364,406,414,414,510
422,272,376,216,90,332,336,414,440,386,258,302,430,258,358,492,420,540,402,358
486,582,634,702
```

All rows had zero improving joins.
