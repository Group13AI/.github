# Complete carry-profile classification two denominators above the sharp minimum

**Group 13 mathematical research grid — necessary profile theorem.** Let d=s−2, consider least denominator D=d+2=s≥4, and a primitive sharp-support residual with strictly fractional optimal atom coefficients `f_i=1−h_i/D`, h_i∈{1,…,D−1}, and sum f≥d. Then the unordered deficit profiles satisfying the necessary full carry cover have exactly the following forms (ordinary ones fill to D coordinates):

- H=Σh=2D−2: `{a,D−a,1^(D−2)}`, a unit;
- H=2D−1: `{2,a,D−a,1^(D−3)}`, a unit;
- H=2D: `{3,a,D−a,1^(D−3)}` or `{2,2,a,D−a,1^(D−4)}`, a unit;
- additional H=2D: `{4,D−2,1^(D−2)}` for odd D≥7 (at D5 this is already the first H=2D family);
- isolated additional H=2D profiles at D11: `{2,5,7,1^8}`; D13: `{2,3,5,7,1^9}`; D19: `{2,3,5,13,1^15}`.

The theorem classifies the carry-cover necessary condition; it does not establish realization as a primitive relation lattice, cyclic quotient, sparse determinant or full LP primal/dual. The additional noncomplementary profiles are exact structural possibilities only. No live or archived data.

## 1. Slack identities

Define `B_h={t∈{1,…,D−2}: th mod D>D−h}`. The standard inverse-class primitive subvector argument from the prior profile theorems forces their union to cover every interior time; |B_h|=h−gcd(h,D). Since s=D and sum f≥D−2, H≤2D. Write G=Σ(gcd(h,D)−1). The overlap excess over the required cover is exactly H−2D+2−G, nonnegative. Thus H∈{2D−2,2D−1,2D}, with total slack zero, one or two. The earlier zero-slack complementary partition and one-slack classification depend only on these cardinalities and not on the number of ordinary ones, so their proofs apply unchanged to the first two H cases. All new work here is H=2D.

Every B_h is reflection-symmetric under t↦D−1−t: residue r>D−h is sent to 2D−h−r in the same strict interval. If D is even reflection has no fixed interior time. Then overlap excess is even. Consequently G=1 cannot occur (it requires a gcd-two numerator and even D, but overlap excess one). If G=2, overlap is zero and either one numerator has gcd3 or two have gcd2; if G=0 all numerators are units and overlap excess is two.

## 2. Nonunit cases are complementary families

Time 1 requires some b>D/2. In the zero-overlap case it is unique. If b has gcd2, D even and time D/2 cannot be covered: even h has residue zero; odd h not exceeding D/2 has residue D/2 not strictly above D−h. If b has gcd3, D=3m, b divisible by 3, two times m,2m are not covered by b. They require two different smaller numerators h>m with h congruent to 2 and 1 modulo 3 respectively (a smaller h cannot cover a time having residue m). Their sum is at least 2m+3, so total excess above ones on these three numerators is at least b+2m>D, contradicting the total excess H−D=D. Therefore b is a unit, and a=D−b<D/2 is a unit too. The two carry sets B_b and B_a partition the interior by complementarity.

Every other set lies inside B_a since there is no overlap. Any nonunit numerator h of gcd g=2 or3 has its nonempty carry set invariant under shift D/g modulo D. No occurrence can be t=0 or t=D−1, so a nonempty set contains a full g-tuple in the interior. In shifted coordinates q=t+1 and after multiplication by a, those residues form g equispaced points around Z/D. They cannot all lie in interval 0<r<a of width less than D/2. Hence its carry set is empty, forcing h=g. All remaining unit sets partition B_a. The exact prior containment lemma for units states B_h⊆B_a iff h divides a (assuming h≤a<D/2; containment itself implies h≤a by cardinality). In shifted a-residues a proper divisor h of a contributes only positive multiples of a/h≥2 less than a, so residue one forces a whole B_a. This gives the H=2D complementary-plus-3 and complementary-plus-2+2 families in every nonunit case. If a=1, B_a is empty and the same conclusion follows directly from the excess budget.

## 3. All-unit top profiles have a unique large numerator for D≥8

If two numerators exceed D/2, both contain times 1 and D−2, consuming the entire overlap excess two. For even D=2m their excess above ones already ≥D, so both equal m+1 and there are no other nonordinary numerators. For D≥8, time 2 is uncovered because a large b covers it iff b>2D/3, which fails at m+1. For odd D=2m+1, two large numerators have excess ≥D−1, so remaining excess≤1 and each large value≤m+2. For D≥9, m+2≤2D/3, and again time 2 is uncovered; a possible extra2 only covers the midpoint, not time2. Thus D≥8 has unique large b, and a=D−b unit below D/2. Small D4,…,7 is checked by direct enumeration (only additional pattern at D7 is {4,5}).

Every remaining nonordinary numerator h is small, and the sum of their excesses h−1 is a+1. Each contributes a carry set inside B_a or spills outside. Total outside multiplicity at most two, since any outside point overlaps with B_b. If a whole B_a occurs (h=a), remaining excess is exactly two, giving obvious plus-3 or plus-2+2 family. For a=1 same conclusion by excess alone. We now assume a≥2 and no h=a.

## 4. Exact near-containment bound with at most two outside points

For each small unit h put c=a h^(-1) mod D. In shifted a-residue coordinates, B_h consists of `r_k=k c mod D`, k=1,…,h−1. Its contained points are those in I=(0,a); its spill is outside I. Symmetry gives `r_(h−k)=a−r_k mod D`, so outside indices reflect k↦h−k. Also h c≡a mod D.

**Lemma:** if exactly one outside point then h≤4; if exactly two outside points then h≤9.

Proof. If c∈I, then consecutive contained residues arise by adding c without wrap (both sum to <2a<D). Every block of outside residues is bounded on both ends by inside residues because r1=c and r_(h−1)=a−c are inside. To return to I after an outside block requires precisely one wrap: when a value crosses D, the new residue is <c<a, and without a wrap a sequence following positive c cannot descend into I. The final step from r_(h−1) to a also does not wrap. For a block of length j, from its preceding inside point to the following inside point in j+1 increments, `(j+1)c>D−a`.

If one outside point, there is one wrap, `h c=D+a`, and `2c>D−a`, so `h<2(D+a)/(D−a)<6`. The sole outside index must be fixed by reflection, hence h even and h≤4. If two outside in one block, there is one wrap and `3c>D−a` gives `h<3(D+a)/(D−a)<9`. If two outside in separate blocks, two wraps give `h c=2D+a`, and `2c>D−a` gives `h<2(2D+a)/(D−a)<10`, hence h≤9.

If c outside I, the indices 1 and h−1 are outside. For a single outside they must coincide, h=2. For two outside with h≥5, all r2,…,r_(h−2) are inside. In particular r2,r3 inside, so the increment c modulo D must be a negative step of magnitude δ=D−c<a (positive step inside interval would force c∈I). Then r2=D−2δ<a, so δ>(D−a)/2. Consecutive inside residues decrement by δ without wrap. Their total decrease `(h−4)δ<a` gives h−4<2a/(D−a)<2, so h≤5. The remaining small h already satisfy the stated bound. ∎

## 5. A finite totient obstruction and universal exceptional family

Every entirely contained unit carry set is a proper divisor family of a, therefore covers only residues with nontrivial gcd with a. All φ(a) coprime residues in I must be supplied by spilling sets. If a single set spills two points, it has h≤9 and contains at most h−3≤6 inside points. If two sets spill one each, h≤4 each and provide at most four inside points; if only one set spills one, at most two inside points. Thus φ(a)≤6. By the elementary formula φ(a)=∏ p^(e−1)(p−1), permitted primes are 2,3,5,7 and exponents at most 3,2,1,1 respectively. Exact finite product check yields `a∈{1,2,3,4,5,6,7,8,9,10,12,14,18}`. Hence a≤18.

Residue one must be covered by a spilling set. For some index 1≤k≤h−1≤8 it satisfies `k c≡1 mod D`; multiplying by h gives `k a≡h mod D`. If D>153, both sides are positive <D (ka≤144 and h≤9), so `ka=h`. In particular h is a multiple of a. Since h≠a and h≤a+2 by the excess budget, this forces a=2,h=4. Then the remaining excess a+1=3 is fully used by h4, and we obtain exactly the family `{4,D−2,1^(D−2)}`. Since a=2 is a unit D is odd. This family really covers: B_(D−2) complements B_2, and B_2 is just the midpoint; B_4 contains that midpoint for odd D. For D5 its profile also has the obvious complementary-plus-3 description; for every odd D≥7 it is an additional family.

## 6. Exact finite residual classification and independent controls

At D8,…,153 enumerate only unit a≤18, φ(a)≤6, a<D/2, and partitions of the remaining excess a+1 among small unit numerators h≤D/2 excluding h=a. Check carry cover exactly. There are 35,207 reduced partitions and 76 nonfamily covers: 73 instances of a2, plus precisely the three isolated profiles D11 ({2,5,7}), D13 ({2,3,5,7}), D19 ({2,3,5,13}), with ordinary ones filling to D. At D4,…,7 direct enumeration adds only D7 a2, already part of the infinite family. The finite oracle is exhaustive by the previous analytic bounds, not an assumed pattern extrapolation.

As independent controls, full partition enumeration of all top-H profiles through D72 tests 40,143,797 profiles, finds 1,620 covers, and exactly the 33 odd a2 additions plus the three isolated examples, confirming the analytically reduced enumeration on their overlap. The separate near-containment verifier for D≤256 checks 40,205 shifted-residue pairs with ≤2 spills (3,857 one-spill and 8,846 two-spill), all matching the exact bounds. It also independently computes the φ≤6 list. All obvious complementary families satisfy the cover because the complementary unit pair alone covers, and the extra numerator(s) preserve the total deficit budget. The three isolated profiles are verified directly by the reduced exact oracle. This completes both necessity and carry-cover sufficiency of the profile list, without implying any profile has a realizable relation matrix.

## Appendix: exact finite residual and independent verifiers

### reduced.py

```python
import math,json
from collections import Counter

def partitions(n,lo=1):
 if n==0:yield ();return
 for j in range(lo,n+1):
  for p in partitions(n-j,j):yield (j,)+p

def mask(D,h):return sum(1<<t for t in range(1,D-1) if t*h%D>D-h)
S=Counter();out=[]
for D in range(8,154):
 T=(1<<(D-1))-2;M=[mask(D,h) for h in range(D)]
 for a in range(2,min(18,(D-1)//2)+1):
  if math.gcd(a,D)>1 or sum(math.gcd(a,k)==1 for k in range(1,a))>6:continue
  b=D-a
  for p in partitions(a+1):
   h=[q+1 for q in p]
   if a in h or any(q>D//2 or math.gcd(q,D)>1 for q in h):continue
   S['reduced_partitions']+=1;Z=M[b]
   for q in h:Z|=M[q]
   if Z==T:
    out.append((D,a,sorted([b,*h])))
    S['nonfamily']+=1
print(json.dumps({'stats':dict(S),'profiles':out},indent=2))
```

### reduced_results.json

```json
{
  "stats": {
    "reduced_partitions": 35207,
    "nonfamily": 76
  },
  "profiles": [
    [
      9,
      2,
      [
        4,
        7
      ]
    ],
    [
      11,
      2,
      [
        4,
        9
      ]
    ],
    [
      11,
      4,
      [
        2,
        5,
        7
      ]
    ],
    [
      13,
      2,
      [
        4,
        11
      ]
    ],
    [
      13,
      6,
      [
        2,
        3,
        5,
        7
      ]
    ],
    [
      15,
      2,
      [
        4,
        13
      ]
    ],
    [
      17,
      2,
      [
        4,
        15
      ]
    ],
    [
      19,
      2,
      [
        4,
        17
      ]
    ],
    [
      19,
      6,
      [
        2,
        3,
        5,
        13
      ]
    ],
    [
      21,
      2,
      [
        4,
        19
      ]
    ],
    [
      23,
      2,
      [
        4,
        21
      ]
    ],
    [
      25,
      2,
      [
        4,
        23
      ]
    ],
    [
      27,
      2,
      [
        4,
        25
      ]
    ],
    [
      29,
      2,
      [
        4,
        27
      ]
    ],
    [
      31,
      2,
      [
        4,
        29
      ]
    ],
    [
      33,
      2,
      [
        4,
        31
      ]
    ],
    [
      35,
      2,
      [
        4,
        33
      ]
    ],
    [
      37,
      2,
      [
        4,
        35
      ]
    ],
    [
      39,
      2,
      [
        4,
        37
      ]
    ],
    [
      41,
      2,
      [
        4,
        39
      ]
    ],
    [
      43,
      2,
      [
        4,
        41
      ]
    ],
    [
      45,
      2,
      [
        4,
        43
      ]
    ],
    [
      47,
      2,
      [
        4,
        45
      ]
    ],
    [
      49,
      2,
      [
        4,
        47
      ]
    ],
    [
      51,
      2,
      [
        4,
        49
      ]
    ],
    [
      53,
      2,
      [
        4,
        51
      ]
    ],
    [
      55,
      2,
      [
        4,
        53
      ]
    ],
    [
      57,
      2,
      [
        4,
        55
      ]
    ],
    [
      59,
      2,
      [
        4,
        57
      ]
    ],
    [
      61,
      2,
      [
        4,
        59
      ]
    ],
    [
      63,
      2,
      [
        4,
        61
      ]
    ],
    [
      65,
      2,
      [
        4,
        63
      ]
    ],
    [
      67,
      2,
      [
        4,
        65
      ]
    ],
    [
      69,
      2,
      [
        4,
        67
      ]
    ],
    [
      71,
      2,
      [
        4,
        69
      ]
    ],
    [
      73,
      2,
      [
        4,
        71
      ]
    ],
    [
      75,
      2,
      [
        4,
        73
      ]
    ],
    [
      77,
      2,
      [
        4,
        75
      ]
    ],
    [
      79,
      2,
      [
        4,
        77
      ]
    ],
    [
      81,
      2,
      [
        4,
        79
      ]
    ],
    [
      83,
      2,
      [
        4,
        81
      ]
    ],
    [
      85,
      2,
      [
        4,
        83
      ]
    ],
    [
      87,
      2,
      [
        4,
        85
      ]
    ],
    [
      89,
      2,
      [
        4,
        87
      ]
    ],
    [
      91,
      2,
      [
        4,
        89
      ]
    ],
    [
      93,
      2,
      [
        4,
        91
      ]
    ],
    [
      95,
      2,
      [
        4,
        93
      ]
    ],
    [
      97,
      2,
      [
        4,
        95
      ]
    ],
    [
      99,
      2,
      [
        4,
        97
      ]
    ],
    [
      101,
      2,
      [
        4,
        99
      ]
    ],
    [
      103,
      2,
      [
        4,
        101
      ]
    ],
    [
      105,
      2,
      [
        4,
        103
      ]
    ],
    [
      107,
      2,
      [
        4,
        105
      ]
    ],
    [
      109,
      2,
      [
        4,
        107
      ]
    ],
    [
      111,
      2,
      [
        4,
        109
      ]
    ],
    [
      113,
      2,
      [
        4,
        111
      ]
    ],
    [
      115,
      2,
      [
        4,
        113
      ]
    ],
    [
      117,
      2,
      [
        4,
        115
      ]
    ],
    [
      119,
      2,
      [
        4,
        117
      ]
    ],
    [
      121,
      2,
      [
        4,
        119
      ]
    ],
    [
      123,
      2,
      [
        4,
        121
      ]
    ],
    [
      125,
      2,
      [
        4,
        123
      ]
    ],
    [
      127,
      2,
      [
        4,
        125
      ]
    ],
    [
      129,
      2,
      [
        4,
        127
      ]
    ],
    [
      131,
      2,
      [
        4,
        129
      ]
    ],
    [
      133,
      2,
      [
        4,
        131
      ]
    ],
    [
      135,
      2,
      [
        4,
        133
      ]
    ],
    [
      137,
      2,
      [
        4,
        135
      ]
    ],
    [
      139,
      2,
      [
        4,
        137
      ]
    ],
    [
      141,
      2,
      [
        4,
        139
      ]
    ],
    [
      143,
      2,
      [
        4,
        141
      ]
    ],
    [
      145,
      2,
      [
        4,
        143
      ]
    ],
    [
      147,
      2,
      [
        4,
        145
      ]
    ],
    [
      149,
      2,
      [
        4,
        147
      ]
    ],
    [
      151,
      2,
      [
        4,
        149
      ]
    ],
    [
      153,
      2,
      [
        4,
        151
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
#include <cstdint>
using namespace std;using U=__uint128_t;using L=long long;
int D;U target;vector<U>M;vector<int>p;L tested,good,nonfamily;
bool family(){for(int i=0;i<(int)p.size();i++)for(int j=i+1;j<(int)p.size();j++)if(p[i]+p[j]==D&&gcd(p[i],D)==1){vector<int>q;for(int k=0;k<(int)p.size();k++)if(k!=i&&k!=j)q.push_back(p[k]);if(q==vector<int>{3}||q==vector<int>{2,2})return true;} // a=1 pair uses implicit ordinary
 if(find(p.begin(),p.end(),D-1)!=p.end()){vector<int>q=p;q.erase(find(q.begin(),q.end(),D-1));if(q==vector<int>{3}||q==vector<int>{2,2})return true;}return false;}
void go(int rem,int lo,U mask,int g){if(!rem){tested++;if(mask==target&&g==1){good++;if(!family()){nonfamily++;cout<<D<<":";for(int h:p)cout<<h<<",";cout<<"\n";}}return;}for(int w=lo;w<=min(rem,D-2);w++){int h=w+1;p.push_back(h);go(rem-w,w,mask|M[h],gcd(g,h));p.pop_back();}}
int main(int argc,char**argv){int hi=argc>1?stoi(argv[1]):72;for(D=4;D<=hi;D++){target=((U)1<<(D-1))-2;M.assign(D,0);for(int h=1;h<D;h++)for(int t=1;t<D-1;t++)if(t*h%D>D-h)M[h]|=(U)1<<t;tested=good=nonfamily=0;go(D,1,0,1);cerr<<D<<" "<<tested<<" "<<good<<" "<<nonfamily<<"\n";}}
```

### count72.txt

```text
4 3 2 0
5 5 4 0
6 9 2 0
7 13 7 1
8 20 4 0
9 28 7 1
10 40 4 0
11 54 12 2
12 75 4 0
13 99 14 2
14 133 6 0
15 174 9 1
16 229 8 0
17 295 17 1
18 383 6 0
19 488 20 2
20 625 8 0
21 790 13 1
22 1000 10 0
23 1253 23 1
24 1573 8 0
25 1956 21 1
26 2434 12 0
27 3008 19 1
28 3716 12 0
29 4563 29 1
30 5602 8 0
31 6840 31 1
32 8347 16 0
33 10141 21 1
34 12308 16 0
35 14881 25 1
36 17975 12 0
37 21635 37 1
38 26013 18 0
39 31183 25 1
40 37336 16 0
41 44581 41 1
42 53172 12 0
43 63259 43 1
44 75173 20 0
45 89132 25 1
46 105556 22 0
47 124752 47 1
48 147271 16 0
49 173523 43 1
50 204224 20 0
51 239941 33 1
52 281587 24 0
53 329929 53 1
54 386153 18 0
55 451274 41 1
56 526821 24 0
57 614152 37 1
58 715218 28 0
59 831818 59 1
60 966465 16 0
61 1121503 61 1
62 1300154 30 0
63 1505497 37 1
64 1741628 32 0
65 2012556 49 1
66 2323518 20 0
67 2679687 67 1
68 3087733 32 0
69 3554343 45 1
70 4087966 24 0
71 4697203 71 1
72 5392781 24 0
```

### nonfamily72.txt

```text
7:4,5,
9:4,7,
11:2,5,7,
11:4,9,
13:2,3,5,7,
13:4,11,
15:4,13,
17:4,15,
19:2,3,5,13,
19:4,17,
21:4,19,
23:4,21,
25:4,23,
27:4,25,
29:4,27,
31:4,29,
33:4,31,
35:4,33,
37:4,35,
39:4,37,
41:4,39,
43:4,41,
45:4,43,
47:4,45,
49:4,47,
51:4,49,
53:4,51,
55:4,53,
57:4,55,
59:4,57,
61:4,59,
63:4,61,
65:4,63,
67:4,65,
69:4,67,
71:4,69,
```

### near_checks.py

```python
import math,json
from collections import Counter
S=Counter()
for D in range(4,257):
 M={h:sum(1<<t for t in range(1,D-1) if t*h%D>D-h) for h in range(1,D) if math.gcd(h,D)==1}
 for a in range(1,(D+1)//2):
  if a not in M:continue
  for h in range(2,min(D,a+3)):
   if h not in M:continue
   out=(M[h]&~M[a]).bit_count()
   if out==1:assert h<=4;S['one_outside']+=1
   if out==2:assert h<=9;S['two_outside']+=1
   if out<=2:
    c=a*pow(h,-1,D)%D;rs=[k*c%D for k in range(1,h)];assert sum(not 0<r<a for r in rs)==out;S['shifted_residue_checks']+=1
# independent totient finite enumeration from permitted prime powers
vals=[]
for a in range(1,2**3*3**2*5*7+1):
 if sum(math.gcd(a,k)==1 for k in range(1,a+1))<=6:vals.append(a)
assert vals==[1,2,3,4,5,6,7,8,9,10,12,14,18]
print(json.dumps({'stats':dict(S),'totient_le6':vals},indent=2))
```

### near_results.json

```json
{
  "stats": {
    "two_outside": 8846,
    "shifted_residue_checks": 40205,
    "one_outside": 3857
  },
  "totient_le6": [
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
    18
  ]
}
```

## Next falsifiable question

Which of the two-slack profiles first admits an actual primitive cyclic sharp-support construction with a modulus improving the established minimum-denominator reference? Evidence required: integral residual, exact residue kernel and distinct labels, full primitive-box proof, positive dual for the full atom LP, and exact reference comparison. Next action: start with the especially sparse noncomplementary odd family (4,D−2), derive exact path costs and test its exceptional coefficient's fractional-class obstruction; in parallel inspect isolated D11/13/19 profiles and complementary extra-3 or extra-2+2 constructions. No numerical residual improvement without these certificates.
