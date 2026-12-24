# Complete carry-profile classification three denominators above the sharp minimum

**Group 13 mathematical research grid — necessary profile theorem.** Let d=s−2 and least denominator D=d+3=s+1≥5. For a primitive sharp-support residual with strictly fractional optimal atom coefficients `f_i=1−h_i/D`, h_i∈{1,…,D−1}, sum f≥d, the full carry-cover necessary profiles are exactly the following. In every listed family retain the displayed numerators greater than one and fill with ordinary ones to s=D−1 coordinates (a displayed unit 1 denotes an empty carry set and can be implicit, particularly the D5 boundary).

- H=2D−3: complementary unit pair `{a,D−a}`.
- H=2D−2: pair plus extra2.
- H=2D−1: the complete earlier slack-two list, namely pair+3 or pair+2+2, odd family `{4,D−2}`, and isolated D11 `{2,5,7}`, D13 `{2,3,5,7}`, D19 `{2,3,5,13}` (additional family overlaps treated as in prior theorem).
- H=2D: pair plus extra partition of three excess units: `{4}`, `{2,3}`, `{2,2,2}`; additionally `{6,D−3}` for D≥8 and gcd(D,3)=1; three inherited isolated cases D11 `{2,2,5,7}`, D13 `{2,2,3,5,7}`, D19 `{2,2,3,5,13}`; and one new isolated case D19 `{3,4,7,10}`.

The unit pair means gcd(a,D)=1. The formal families include only entries <D and fit the given support under the implicit-one convention. The classification is necessary/sufficient for the carry-cover condition, not realization of a primitive sparse relation matrix, exact cyclic quotient or LP dual. No live or archived data.

## 1. Slack identities and large numerator

The established primitive carry condition requires union of `B_h={t=1,…,D−2:th mod D>D−h}` to cover all interior times; |B_h|=h−gcd(h,D). Let H=Σh, G=Σ(gcd(h,D)−1). H≤2D from sum f≥D−3 (s=D−1), and overlap excess is H−2D+3−G. Thus H lies in the four levels above. The previous zero/one/two-slack classifications apply at the lower three levels: their arguments use the carry set and total excess, independent of the ordinary-one count. Here focus H=2D and exact slack three.

Every B_h is symmetric under reflection t↦D−1−t, so for even D the overlap excess is even. In odd D, gcd excess is even. Thus the only possibilities are:

- odd D: G=0 overlap3 (all units), or G=2 overlap1 (one gcd3);
- even D: G=1 overlap2 (one gcd2), or G=3 overlap0 (one gcd4, one gcd3 plus one gcd2, or three gcd2).

Time1 forces some b>D/2. For D≥15 it is unique: three large values would already cause overlap ≥4 at times1,D−2. If two large in odd D=2m+1, their excess above ones ≥D−1, leaving at most2 of the total excess D+1; both large values≤m+3≤2D/3 when m≥7, and others h≤3 cannot cover t2. In even D=2m, two large values have excess≥D, leaving at most1; both≤m+2≤2D/3 when m≥6, again t2 uncovered. A large b covers t2 iff b>2D/3, so contradiction. All D5,…,14 are checked directly below.

The unique b is a unit. If b even nonunit, time D/2 in even D is uncovered (only a larger odd h could cover). If b has gcd3, times D/3 and2D/3 require two distinct other h>D/3, in residue classes 2 and1 mod3 respectively. Write D=3m; their sum≥2m+3, so excess with b is≥b+2m>D+1 at D≥15. This contradicts total excess D+1. Gcd4 is even, already ruled out. Thus a=D−b is unit <D/2 and B_a,B_b partition the interior.

The remaining numerators have total excess a+2. Spill outside B_a consumes overlap with B_b. In shifted coordinates q=t+1 multiplied by a modulo D, B_a is precisely interval I=(0,a). Entirely contained unit sets are divisors of a by the earlier exact containment lemma, and proper divisors cannot cover residues coprime to a.

## 2. Nonunit cases

In zero-overlap even G3, every remaining set is contained in B_a. A nonempty nonunit set of gcd g≥2 contains an orbit of g points spaced D/g modulo D (t=0 and D−1 are never strict bad times), still equispaced after multiplying shifted coordinates by unit a. Such points cannot all lie in I of width<a<D/2. Hence each nonunit has empty B_h, so h=g. The contained unit sets partition B_a and residue one forces a whole B_a (or a1 empty case). These are the three obvious complementary-extra families.

In odd G2 one gcd3 numerator h has at most one spill. Each nonempty periodic triple has at least one point outside I, so h−3≤3 and h=3 or6. If h3, its empty set removes two excess units, leaving the old one-slack all-unit classification: pair+2, giving pair+2+3 here. If h6, its triple has one outside point (necessarily the reflection midpoint) and two inside. All other small sets contained and disjoint inside, since the sole overlap already used. No whole B_a can appear, and proper unit divisors cannot cover any coprime residue, so φ(a)≤2. The possible positive a are1,2,3,4,6; with D odd divisible3 and a unit, only1,2,4 remain. Remaining excess a+2≥5 forces a4. But a4 even means B_a contains the reflection midpoint (for odd D the midpoint is in B_h iff h is even), contradicting the spill from h6. Thus no additional G2 pattern.

In even G1 one gcd2 numerator h has at most two spills, so h−2≤4 and h∈{2,4,6} by spaced-pair periodicity. Its spill count must be even by reflection (B_a and B_h symmetric, no fixed time). If h2 empty, removing it leaves the preceding slack-two all-unit even classification, whose only possibilities are obvious complementary families; in all-unit remainder extra2 cannot occur, giving pair+2+3. If h4, its two points must both spill, consuming overlap; the other contained unit sets partition B_a and force a, giving pair+4. If h6, its two periodic pairs require exactly two spills and therefore two inside points. No whole B_a, so φ(a)≤2. With even D and unit a, only a1,3 from that list can occur; excess h6−1=5 requires a≥3, hence a3. Then b=D−3 and all excess exhausted. This produces the additional `{6,D−3}` family with gcd(D,3)=1. This family really covers, because B_(D−3) complements B_3 and B_6 contains B_3 (doubling any residue r>D−3 sends it modulo D to 2r−D>D−6). It also works in odd D coprime3 when both roles are units.

## 3. Odd all-unit slack-three near-containment lemma

The remaining case D odd, all units, overlap3. If small h=a occurs, its full B_a consumes the covering interval and remaining excess is three: exactly extras4,2+3 or2+2+2 (all-unit compatible choices). For a1 the same follows from excess a+2=3 because B_a empty. Assume a≥2 and no h=a.

For each small unit h, set c=a h^(-1) mod D. Its shifted a-residue sequence is `r_k=k c mod D` for k=1,…,h−1; `h c≡a`, and `r_(h−k)=a−r_k mod D`. Spill indices therefore reflect k↦h−k. We prove that exactly one, two, or three spills imply respectively h≤4, h≤9, h≤13.

When c∈I, first and last residues are inside; consecutive inside steps have no wrap since 2a<D. Each outside block of length j returns to I by exactly one wrap (a wrap by c<a from outside necessarily reenters I), and from its prior inside point to its next inside point ` (j+1)c>D−a`. The final step to residue a does not wrap. If there are q outside blocks, `h c=qD+a` exactly. For a single outside point, h<(2(D+a)/(D−a))<6 and its reflection-fixed index forces h even, thus h≤4. For two outsiders: one length-two block gives h<3(D+a)/(D−a)<9; two singleton blocks give h<2(2D+a)/(D−a)<10, hence h≤9. Three outsiders: one length-three block gives h<4(D+a)/(D−a)<12; two blocks, one singleton, give h<2(2D+a)/(D−a)<10; three singleton blocks give h<2(3D+a)/(D−a)<14. Thus h≤13.

When c outside I, first and last indices both spill unless h=2, which is the one-spill case. For two spills and h≥5, r2,r3 inside implies c=D−δ with 0<δ<a; r2=D−2δ<a implies δ>(D−a)/2. Consecutive inside decrements r2 to r_(h−2) require (h−4)δ<a, hence h≤5. For three spills the extra one must be reflection-fixed (h even). If h≥8, r2,r3 inside before midpoint, same δ bound. Consecutive inside decrements from r2 to r_(h/2−1) require `(h/2−3)δ<a`, hence h≤8. Smaller values already meet the bounds. This completes the assertion.

## 4. Exact totient reduction and all large D

All φ(a) coprime residues in I must be supplied by spilling sets, because every entirely contained set is a proper divisor of a. A single 3-spill set has h≤13 and at most h−4≤9 inside points; combined 2-spill and 1-spill have at most6+2=8, or three 1-spills at most6. Fewer total spills provide no more. Therefore φ(a)≤9. Since φ even for a>2, all possibilities can be obtained from prime factors 2,3,5,7 with exponents at most4,2,1,1 respectively, by the elementary totient product. The exact list is `1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,24,30`; hence a≤30.

Residue one is covered by some spilling set h≤13 at index k≤h−1≤12, so `k a≡h mod D` after multiplying k c≡1 by h. For D>360, k a≤360 and h≤13, hence equality ka=h. Since h≠a and h≤a+3 by remaining excess, h multiple of a forces a≤3. a1 was already handled. For a2, h4 would consume excess3 of remaining4, leaving a numerator2 which is a whole B_a, contradiction to our nonfamily assumption (it is simply obvious pair+4). Thus a3,h6 only; h6 consumes all excess a+2=5. This gives `{6,D−3}`, D odd coprime3. Together with even nonunit case this is exactly the new infinite family.

## 5. Complete finite residual and independent cross-checks

For odd D15,…,359 enumerate only a≤30 with φ(a)≤9, a unit and a<D/2, partitions of excess a+2 into small unit numerators h≤D/2 excluding h=a. Exact carry masks give 1,105,482 reduced partitions, 117 surviving nonfamily covers: 115 instances a3 family `{6,D−3}`, and at D19 the two profiles `{2,2,3,5,13}` (inherited prior isolated plus2) and `{3,4,7,10}` (new). Small D5,…,14 directly enumerate every top-profile partition; they add inherited D11 `{2,2,5,7}` and D13 `{2,2,3,5,7}`, and family6 at D8,10,11,13,14; D7 family6 overlaps obvious pair+4. Thus all finite exceptions are as listed.

Independent broad C++ scan D5…70 exhausts 34,750,744 top-profile partitions, 2,276 covers. The exact checker compares the complete nonordinary multisets against the claimed families (including the implicit-one convention for D5) at every D: equality. The reduced profile list is also compared exactly to the expected family/isolated set. Independent near-containment arithmetic D≤256 verifies 45,205 shifted coordinate pairs, including 3,857 one-spill, 8,845 two-spill and 5,001 three-spill cases; all obey proved bounds. It independently enumerates φ≤9 list. All obvious complementary families satisfy cover because the unit complementary pair covers alone. Every new isolated case and family instance in finite range is checked directly; family6 validity is analytic as above. Hence full necessity and carry-cover sufficiency. No primitive relation or modulus improvement is implied.

## Appendix: exact reduced/broad profile verifiers and receipts

### reduced.py

```python
import math,json,functools
from collections import Counter
@functools.lru_cache(None)
def partitions(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in partitions(n-j,j))
def mask(D,h):return sum(1<<t for t in range(1,D-1) if t*h%D>D-h)
A=[a for a in range(1,31) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=9];S=Counter();out=[]
for D in range(15,361,2):
 T=(1<<(D-1))-2;M=[mask(D,h) for h in range(D)]
 for a in A:
  if a<2 or a>=D/2 or math.gcd(a,D)>1:continue
  b=D-a
  for p in partitions(a+2):
   h=[w+1 for w in p]
   if a in h or any(q>D//2 or math.gcd(q,D)>1 for q in h):continue
   S['partitions']+=1;z=M[b]
   for q in h:z|=M[q]
   if z==T:out.append([D,a,sorted([b,*h])]);S['nonfamily']+=1
print(json.dumps({'totient_le9':A,'stats':dict(S),'profiles':out},indent=2))
```

### reduced_results.json

```json
{
  "totient_le9": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    12,
    14,
    15,
    16,
    18,
    20,
    24,
    30
  ],
  "stats": {
    "partitions": 1105482,
    "nonfamily": 117
  },
  "profiles": [
    [
      17,
      3,
      [
        6,
        14
      ]
    ],
    [
      19,
      3,
      [
        6,
        16
      ]
    ],
    [
      19,
      6,
      [
        2,
        2,
        3,
        5,
        13
      ]
    ],
    [
      19,
      9,
      [
        3,
        4,
        7,
        10
      ]
    ],
    [
      23,
      3,
      [
        6,
        20
      ]
    ],
    [
      25,
      3,
      [
        6,
        22
      ]
    ],
    [
      29,
      3,
      [
        6,
        26
      ]
    ],
    [
      31,
      3,
      [
        6,
        28
      ]
    ],
    [
      35,
      3,
      [
        6,
        32
      ]
    ],
    [
      37,
      3,
      [
        6,
        34
      ]
    ],
    [
      41,
      3,
      [
        6,
        38
      ]
    ],
    [
      43,
      3,
      [
        6,
        40
      ]
    ],
    [
      47,
      3,
      [
        6,
        44
      ]
    ],
    [
      49,
      3,
      [
        6,
        46
      ]
    ],
    [
      53,
      3,
      [
        6,
        50
      ]
    ],
    [
      55,
      3,
      [
        6,
        52
      ]
    ],
    [
      59,
      3,
      [
        6,
        56
      ]
    ],
    [
      61,
      3,
      [
        6,
        58
      ]
    ],
    [
      65,
      3,
      [
        6,
        62
      ]
    ],
    [
      67,
      3,
      [
        6,
        64
      ]
    ],
    [
      71,
      3,
      [
        6,
        68
      ]
    ],
    [
      73,
      3,
      [
        6,
        70
      ]
    ],
    [
      77,
      3,
      [
        6,
        74
      ]
    ],
    [
      79,
      3,
      [
        6,
        76
      ]
    ],
    [
      83,
      3,
      [
        6,
        80
      ]
    ],
    [
      85,
      3,
      [
        6,
        82
      ]
    ],
    [
      89,
      3,
      [
        6,
        86
      ]
    ],
    [
      91,
      3,
      [
        6,
        88
      ]
    ],
    [
      95,
      3,
      [
        6,
        92
      ]
    ],
    [
      97,
      3,
      [
        6,
        94
      ]
    ],
    [
      101,
      3,
      [
        6,
        98
      ]
    ],
    [
      103,
      3,
      [
        6,
        100
      ]
    ],
    [
      107,
      3,
      [
        6,
        104
      ]
    ],
    [
      109,
      3,
      [
        6,
        106
      ]
    ],
    [
      113,
      3,
      [
        6,
        110
      ]
    ],
    [
      115,
      3,
      [
        6,
        112
      ]
    ],
    [
      119,
      3,
      [
        6,
        116
      ]
    ],
    [
      121,
      3,
      [
        6,
        118
      ]
    ],
    [
      125,
      3,
      [
        6,
        122
      ]
    ],
    [
      127,
      3,
      [
        6,
        124
      ]
    ],
    [
      131,
      3,
      [
        6,
        128
      ]
    ],
    [
      133,
      3,
      [
        6,
        130
      ]
    ],
    [
      137,
      3,
      [
        6,
        134
      ]
    ],
    [
      139,
      3,
      [
        6,
        136
      ]
    ],
    [
      143,
      3,
      [
        6,
        140
      ]
    ],
    [
      145,
      3,
      [
        6,
        142
      ]
    ],
    [
      149,
      3,
      [
        6,
        146
      ]
    ],
    [
      151,
      3,
      [
        6,
        148
      ]
    ],
    [
      155,
      3,
      [
        6,
        152
      ]
    ],
    [
      157,
      3,
      [
        6,
        154
      ]
    ],
    [
      161,
      3,
      [
        6,
        158
      ]
    ],
    [
      163,
      3,
      [
        6,
        160
      ]
    ],
    [
      167,
      3,
      [
        6,
        164
      ]
    ],
    [
      169,
      3,
      [
        6,
        166
      ]
    ],
    [
      173,
      3,
      [
        6,
        170
      ]
    ],
    [
      175,
      3,
      [
        6,
        172
      ]
    ],
    [
      179,
      3,
      [
        6,
        176
      ]
    ],
    [
      181,
      3,
      [
        6,
        178
      ]
    ],
    [
      185,
      3,
      [
        6,
        182
      ]
    ],
    [
      187,
      3,
      [
        6,
        184
      ]
    ],
    [
      191,
      3,
      [
        6,
        188
      ]
    ],
    [
      193,
      3,
      [
        6,
        190
      ]
    ],
    [
      197,
      3,
      [
        6,
        194
      ]
    ],
    [
      199,
      3,
      [
        6,
        196
      ]
    ],
    [
      203,
      3,
      [
        6,
        200
      ]
    ],
    [
      205,
      3,
      [
        6,
        202
      ]
    ],
    [
      209,
      3,
      [
        6,
        206
      ]
    ],
    [
      211,
      3,
      [
        6,
        208
      ]
    ],
    [
      215,
      3,
      [
        6,
        212
      ]
    ],
    [
      217,
      3,
      [
        6,
        214
      ]
    ],
    [
      221,
      3,
      [
        6,
        218
      ]
    ],
    [
      223,
      3,
      [
        6,
        220
      ]
    ],
    [
      227,
      3,
      [
        6,
        224
      ]
    ],
    [
      229,
      3,
      [
        6,
        226
      ]
    ],
    [
      233,
      3,
      [
        6,
        230
      ]
    ],
    [
      235,
      3,
      [
        6,
        232
      ]
    ],
    [
      239,
      3,
      [
        6,
        236
      ]
    ],
    [
      241,
      3,
      [
        6,
        238
      ]
    ],
    [
      245,
      3,
      [
        6,
        242
      ]
    ],
    [
      247,
      3,
      [
        6,
        244
      ]
    ],
    [
      251,
      3,
      [
        6,
        248
      ]
    ],
    [
      253,
      3,
      [
        6,
        250
      ]
    ],
    [
      257,
      3,
      [
        6,
        254
      ]
    ],
    [
      259,
      3,
      [
        6,
        256
      ]
    ],
    [
      263,
      3,
      [
        6,
        260
      ]
    ],
    [
      265,
      3,
      [
        6,
        262
      ]
    ],
    [
      269,
      3,
      [
        6,
        266
      ]
    ],
    [
      271,
      3,
      [
        6,
        268
      ]
    ],
    [
      275,
      3,
      [
        6,
        272
      ]
    ],
    [
      277,
      3,
      [
        6,
        274
      ]
    ],
    [
      281,
      3,
      [
        6,
        278
      ]
    ],
    [
      283,
      3,
      [
        6,
        280
      ]
    ],
    [
      287,
      3,
      [
        6,
        284
      ]
    ],
    [
      289,
      3,
      [
        6,
        286
      ]
    ],
    [
      293,
      3,
      [
        6,
        290
      ]
    ],
    [
      295,
      3,
      [
        6,
        292
      ]
    ],
    [
      299,
      3,
      [
        6,
        296
      ]
    ],
    [
      301,
      3,
      [
        6,
        298
      ]
    ],
    [
      305,
      3,
      [
        6,
        302
      ]
    ],
    [
      307,
      3,
      [
        6,
        304
      ]
    ],
    [
      311,
      3,
      [
        6,
        308
      ]
    ],
    [
      313,
      3,
      [
        6,
        310
      ]
    ],
    [
      317,
      3,
      [
        6,
        314
      ]
    ],
    [
      319,
      3,
      [
        6,
        316
      ]
    ],
    [
      323,
      3,
      [
        6,
        320
      ]
    ],
    [
      325,
      3,
      [
        6,
        322
      ]
    ],
    [
      329,
      3,
      [
        6,
        326
      ]
    ],
    [
      331,
      3,
      [
        6,
        328
      ]
    ],
    [
      335,
      3,
      [
        6,
        332
      ]
    ],
    [
      337,
      3,
      [
        6,
        334
      ]
    ],
    [
      341,
      3,
      [
        6,
        338
      ]
    ],
    [
      343,
      3,
      [
        6,
        340
      ]
    ],
    [
      347,
      3,
      [
        6,
        344
      ]
    ],
    [
      349,
      3,
      [
        6,
        346
      ]
    ],
    [
      353,
      3,
      [
        6,
        350
      ]
    ],
    [
      355,
      3,
      [
        6,
        352
      ]
    ],
    [
      359,
      3,
      [
        6,
        356
      ]
    ]
  ]
}
```

### scan.cpp

```cpp
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
using namespace std;using U=__uint128_t;using L=long long;
int D;U target;vector<U>M;vector<int>p;L tested,good;
void go(int rem,int lo,U mask,int gcdAll){if(!rem){if((int)p.size()>D-1)return;tested++;int g=(int)p.size()<D-1?1:gcdAll;if(mask==target&&g==1){good++;cout<<D<<":";for(int h:p)cout<<h<<",";cout<<"\n";}return;}for(int w=lo;w<=min(rem,D-2);w++){int h=w+1;p.push_back(h);go(rem-w,w,mask|M[h],gcd(gcdAll,h));p.pop_back();}}
int main(int argc,char**argv){int hi=argc>1?stoi(argv[1]):70;for(D=5;D<=hi;D++){target=((U)1<<(D-1))-2;M.assign(D,0);for(int h=1;h<D;h++)for(int t=1;t<D-1;t++)if(t*h%D>D-h)M[h]|=(U)1<<t;tested=good=0;go(D+1,1,0,D);cerr<<D<<" "<<tested<<" "<<good<<"\n";}}
```

### count70.txt

```text
5 5 4
6 9 3
7 16 9
8 24 7
9 36 9
10 50 7
11 71 17
12 95 6
13 129 20
14 170 10
15 225 12
16 291 13
17 379 25
18 484 9
19 621 30
20 786 13
21 996 18
22 1249 16
23 1569 34
24 1952 12
25 2430 31
26 3004 19
27 3712 27
28 4559 19
29 5598 43
30 6836 12
31 8343 46
32 10137 25
33 12304 30
34 14877 25
35 17971 37
36 21631 18
37 26009 55
38 31179 28
39 37332 36
40 44577 25
41 53168 61
42 63255 18
43 75169 64
44 89128 31
45 105552 36
46 124748 34
47 147267 70
48 173519 24
49 204220 64
50 239937 31
51 281583 48
52 329925 37
53 386149 79
54 451270 27
55 526817 61
56 614148 37
57 715214 54
58 831814 43
59 966461 88
60 1121499 24
61 1300150 91
62 1505493 46
63 1741624 54
64 2012552 49
65 2323514 73
66 2679683 30
67 3087729 100
68 3554339 49
69 4087962 66
70 4697199 37
```

### check.py

```python
import math,json
from collections import defaultdict,Counter
raw=defaultdict(set)
for line in open('math-radio-three-slack-profile/profiles70.txt'):
 D,p=line.strip().split(':');raw[int(D)].add(tuple(int(h) for h in p.split(',') if h))
for D in range(5,71):
 expected=set()
 for a in range(1,D):
  if math.gcd(a,D)>1:continue
  for extra in ((4,),(2,3),(2,2,2)):
   h=[a,D-a,*extra]
   if len([v for v in h if v>1])<=D-1 and max(h)<D:expected.add(tuple(sorted(v for v in h if v>1)))
 if D>=8 and math.gcd(D,3)==1:expected.add(tuple(sorted((6,D-3))))
 if D in (11,13,19):expected.add(tuple(sorted([2]+{11:[2,5,7],13:[2,3,5,7],19:[2,3,5,13]}[D])))
 if D==19:expected.add((3,4,7,10))
 assert raw[D]==expected,(D,raw[D]^expected)
r=json.load(open('math-radio-three-slack-profile/reduced_results.json'));actual={tuple((D,a,*h)) for D,a,h in r['profiles']};expected={(D,3,6,D-3) for D in range(15,361,2) if D%3};expected|={(19,6,2,2,3,5,13),(19,9,3,4,7,10)};assert actual==expected,(actual^expected)
print(json.dumps({'broad_cover_profiles':sum(map(len,raw.values())),'broad_denominators':len(raw),'reduced_exception_profiles':len(actual),'reduced_family_6':len(actual)-2},indent=2))
```

### check_results.json

```json
{
  "broad_cover_profiles": 2276,
  "broad_denominators": 66,
  "reduced_exception_profiles": 117,
  "reduced_family_6": 115
}
```

### near_checks.py

```python
import math,json
from collections import Counter
S=Counter()
for D in range(5,257):
 M={h:sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(1,D) if math.gcd(h,D)==1}
 for a in range(1,(D+1)//2):
  if a not in M:continue
  for h in range(2,min(D,a+4)):
   if h not in M:continue
   out=(M[h]&~M[a]).bit_count()
   if out in (1,2,3):assert h<={1:4,2:9,3:13}[out];S[f'outside_{out}']+=1
   if out<=3:
    c=a*pow(h,-1,D)%D;assert sum(not 0<k*c%D<a for k in range(1,h))==out;S['shifted_checks']+=1
A=[a for a in range(1,2**4*3**2*5*7+1) if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=9]
assert A==[1,2,3,4,5,6,7,8,9,10,12,14,15,16,18,20,24,30]
print(json.dumps({'stats':dict(S),'totient_le9':A},indent=2))
```

### near_results.json

```json
{
  "stats": {
    "outside_1": 3857,
    "shifted_checks": 45205,
    "outside_2": 8845,
    "outside_3": 5001
  },
  "totient_le9": [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    12,
    14,
    15,
    16,
    18,
    20,
    24,
    30
  ]
}
```

The complete broad profile file `profiles70.txt` is generated directly by `scan 70`; the independent checker consumes it. Its exact hash accompanies the paper.

## Next falsifiable question

Can the new slack-three noncomplementary infinite family (6,D−3) or isolated D19 profile (3,4,7,10) be realized as a primitive cyclic sharp-support configuration, and could either beat the established minimum-denominator reference? Evidence required: exact relation lattice, support labels, primitive signed-box proof, full LP dual and exact comparison. Next action: derive short-path templates and inverse-class obstructions for these new roles; test the isolated D19 profile exhaustively in weighted rooted topology if no construction appears. The remaining obvious pair-plus-extra slack-three families are separate.
