# Odd HIGH unique-two profiles: complete large-denominator exclusion by effective comparator

**Group 13 mathematical research grid.** Scope: odd strictly matched HIGH profile with unique numerator 2, complementary units a,b both different from 1,2. Earlier cycle rewire reduces all weighted functional graphs to a rooted comparison. The exact rooted motif minimum `2^(1−R)M=1/4` and earlier scan exclude all additional improvements through D99,999,999; three strict feasible improvements D31,85,91 are known. Here we close all remaining even preceding denominators d=D−1 by an effective Fourier bound and complete exact residual sieve. Thus for the stated profile and two-sparse model there are no additional improvement denominators. The full HIGH matching lemma separately removes the initial strict-matching assumption for D≥4; D3 is excluded by the independent support-four finite LP theorem. Earlier LOW profile restrictions and dense constructions are not covered.

## 1. Sufficient comparator with a slightly larger interval

For D≥1000, the same monotone six-term binomial lower bound of `[1+2/(2D−3)]^(D−3)` exceeds 27/10 (verified in `constants.py` at D1000). Thus the rooted product divided by the explicit preceding parameter-1 determinant is >27/40. It suffices for every remaining even d≥100,000,000 to find a unit pair a,u with `au≡−1 mod d` and

`40(d+a)(d+u)≤27(d+1)(2d−1)`. (1)

Choose L=floor(2d/25), A=L/d, A0=7999/100000. Then A0≤A≤2/25 and the convolution of `{1,…,L}` with itself divided by L has support [2,2L] with 2L≤4d/25. Any inverse pair in this square has `(d+a)(d+u)≤(29d/25)^2`, which satisfies (1) because `40·(29/25)^2<54` and `27(d+1)(2d−1)≥54d²` for d≥1.

## 2. Exact Jordan half-totient improvement to the Fourier bound

Use the centered triangle Fourier identities and classical general-modulus Weil bound from the preceding effective even-D theorem (credited source https://doi.org/10.1112/jlms.70291 eq.1.4). For each divisor g|d write T_g for sum of magnitudes of normalized triangle Fourier coefficients at multiples of g; `T_g=A+θ(1−θ)/(g²A)`, θ fractional part of gA. Unlike in the earlier rough bound, use the exact multiplicative identity

`√n=Σ_(g|n) J(g)`, where `J(p^e)=p^(e/2)−p^((e−1)/2)` and J(1)=1.

It follows by prime-power telescoping. Thus Fourier error for weighted inverse-pair count is at most `τ(d)√d S_d`, with

`S_d=Σ_(g|d) J(g)(T_g²−A²)`.

For g≤12, T_g=1/g since gA<1; bound the difference by `1/g²−A0²`. For g≥13 use `T_g²−A²≤1/(2g²)+1/(16 A0²g⁴)≤c/g²`, with `c=1/2+1/(16 A0²·13²)`. All summands are nonnegative. The Dirichlet series identity for J gives `Σ_(g≥1)J(g)/g²=ζ(3/2)/ζ(2)<8/5` (proved by elementary integral bound and exact rational partial sum in the checker). Hence

`S_d ≤ c·8/5 + (1−c) Σ_(g≤12) J(g)/g² − A0² Σ_(g≤12) J(g) <223 A0²`.

The final strict inequality is checked by exact rational upper and lower bounds on the square roots with denominator 10^6: upper error coefficient <1.425647, while 223 A0²=1.4268432223. The weighted count main term is φ(d) A²≥φ(d)A0². Therefore whenever `φ(d)/(τ(d)√d)>223` the count is positive and (1) holds. This uses no assumed distribution of inverse residues beyond the credited classical Kloosterman bound.

## 3. Exact residual cutoffs and enumeration

Using the prime factors of `φ(d)/(τ(d)√d)` as in the preceding effective theorem, divide by d^(3/10) and minimize the fifth powers of local factors. For p2 the minimum is at e=6, `2/16807`; for odd primes the same minima as before. For p≥37 these factors are at least one, and the successive-e ratio is increasing and exceeds one for e≥6 even at p2. The product constant is

`C5=92557168541941786214400/19490713136219537317463733628880263`.

Thus `R(d)^10≥ C5² d³` and possible analytic failures R(d)≤223 have d≤2,380,279,682,517,110, by exact cutoff check. The squared local factors of R have minima 1/9 at p2, 1/3 at p3, 4/5 at p5; all p≥7 factors at least one and increase with exponent. Hence for any p≥7 dividing a failure `R(d)^2≥(p−1)^2/(135p)`, giving prime cutoff p≤6,713,416. Enumerate all powers of 2 (positive), 3,5, then sorted primes p≥7, pruning exact `φ²>223² τ² d` and d cutoff. This lists every analytic failure, with no floating comparisons. The C++ count completed: 1,425,847,274 total residual moduli, 1,392,545,530 beyond the preceding 100-million range, maximum d=2,021,649,740,510,400.

The primary increasing-prime traversal uses precomputed inverse tables and a combined table of residues modulo 4,849,845 (the product of primes 3,5,7,11,13,17,19) to find a small comparator for most d. For a candidate parameter a, with j=d^(-1) mod a, define u=(jd−1)/a. Every accepted candidate verifies `jd≡1 mod a` and exact transformed integer comparator `40(d+a)((a+j)d−1)≤27a(d+1)(2d−1)`, equivalent to (1). Fallback considers successive odd unit parameters (even d has only odd units). The independent replay generates the small inverse table by direct brute modular multiplication rather than Euclid, traverses prime factors in descending order, and bounds fallback by a<4096. Both independently enumerate the complete residual d-set using exact multiplicative pruning; every comparator is verified. Their outputs agree exactly:

- all analytic residual moduli: 1,425,847,274;
- beyond earlier 100-million d range: 1,392,545,530;
- largest d: 2,021,649,740,510,400;
- **zero sufficient-comparator failures**;
- fast combined-table successes 1,059,797,258, fallback successes 332,748,272;
- fallback trials 5,025,204,582;
- largest accepted a=227, at d=494,043,349,800;
- commutative mod-2^64 sum of d 16596434416660623290 and mixed checksum 6358881882320218558.

All arithmetic is 128-bit exact where products exceed 64 bits. Actual parameters never exceed 227, so primary acceptance arithmetic is well within 128-bit limits; replay additionally caps the fallback before 4096. The modular inverse table is an acceleration only, not a trusted certificate by itself. Candidate congruence and exact inequality are tested in both runs. Deterministic arithmetic enumeration, not random sampling, proves coverage.

## 4. Final scope and conclusion

For every remaining even d≥100,000,000, either the explicit Jordan-Fourier sufficient bound proves (1) or d belongs to the complete finite residual sieve and satisfies (1) by exact calculation. Together with the prior bounded all-d scan through 99,999,998, exact 15-exception motif comparison, and D≤109 rooted comparisons, this rules out every additional odd unique-two improving denominator. The full family classification in the stated model therefore has precisely three strictly improving next denominators D31,85,91 (the previously constructed primitive cyclic examples). The exact minima for these three were already attained by those constructions in the prior rooted comparison. Combining with the all-even, odd double-two, odd a=1 determinant exclusions, the support-independent HIGH witness matching lemma for D≥4, and exact D3 support-four LP obstruction gives the complete strict improvement classification for the HIGH next-denominator two-sparse relation model. This does not establish a globally smallest modulus among all denominators or dense relation matrices, and does not extend to a profile whose LP value is noninteger.

## Appendix: complete source and deterministic receipts

Compile both C++ sources with `g++ -O3`, run with no arguments. Compare all JSON fields. Run constants.py with Python standard library. The preceding bounded manuscript contains full source for the 100-million range and exceptions.

### sieve.cpp

```cpp
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <numeric>
using namespace std;using I=__int128_t;using L=long long;
const L DMAX=2380279682517110LL, Pmax=6713416, CUT=99999999; vector<int> primes; L countall=0,countgap=0,maxd=0,fail=0,fast=0,slow=0,maxa=0,maxad=0,iters=0;uint64_t sumd=0,mixsum=0; const int LIMIT=513, MOD=4849845; vector<vector<int>> invtab; vector<pair<unsigned char,unsigned char>> fasttab; 
bool small(L d,L phi,L tau){return (I)phi*phi<=(I)49729*tau*tau*d;}

L smallinverse(L d,L a){if(a==1)return 0;L i=a,j=d%a,x=0,y=1;while(j){L q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%a+a)%a:0;}
void prepare(){invtab.resize(LIMIT);for(int a=3;a<LIMIT;a+=2){invtab[a].resize(a);for(int j=1;j<a;j++)if(gcd(a,j)==1)invtab[a][j]=smallinverse(j,a);}fasttab.resize(MOD);for(int r=0;r<MOD;r++)for(int a:{3,5,7,11,13,17,19}){int j=invtab[a][r%a];if(j&&3*j<=a){fasttab[r]={(unsigned char)a,(unsigned char)j};break;}}}
bool pass(L d,L a,L j){return (I)40*(d+a)*((I)(a+j)*d-1)<=(I)27*a*(d+1)*(2*d-1);}
void comparator(L d){L a=0,j=0;auto [aa,jj]=fasttab[d%MOD];if(aa&&pass(d,aa,jj)){a=aa;j=jj;fast++;}else{slow++;for(L k=3;k<d;k+=2){iters++;L q=k<LIMIT?invtab[k][d%k]:smallinverse(d,k);if(q&&pass(d,k,q)){a=k;j=q;break;}}}if(!a){fail++;cerr<<"FAIL "<<d<<"\n";}else{if((I)(d%a)*j%a!=1||!pass(d,a,j))abort();if(a>maxa){maxa=a;maxad=d;}}sumd+=(uint64_t)d;uint64_t z=(uint64_t)d*0x9e3779b97f4a7c15ull;z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;mixsum+=z^(z>>31);}

void walk(int start,L d,L phi,L tau){countall++;if(d>CUT){countgap++;maxd=max(maxd,d);comparator(d);}for(int i=start;i<(int)primes.size();i++){L p=primes[i];if(d>DMAX/p)break;L n=d*p,f=phi*(p-1),t=tau*2;if(!small(n,f,t))break;int e=1;while(n<=DMAX&&small(n,f,t)){walk(i+1,n,f,t);if(n>DMAX/p)break;n*=p;f*=p;e++;t=tau*(e+1);}}}
int main(){prepare();vector<bool>s(Pmax+1,true);for(int i=2;i*i<=Pmax;i++)if(s[i])for(int j=i*i;j<=Pmax;j+=i)s[j]=false;for(int i=7;i<=Pmax;i+=2)if(s[i])primes.push_back(i);L d2=2,f2=1;for(int k=1;d2<=DMAX;k++){L d3=1,f3=1;for(int e=0;d3<=DMAX/d2;e++){L d5=1,f5=1;for(int z=0;d5<=DMAX/d3/d2;z++){L d=d2*d3*d5,phi=f2*f3*f5,tau=(k+1)*(e+1)*(z+1);if(small(d,phi,tau))walk(0,d,phi,tau);if(d5>DMAX/5)break;d5*=5;f5=z==0?4:f5*5;}if(d3>DMAX/3)break;d3*=3;f3=e==0?2:f3*3;}if(d2>DMAX/2)break;d2*=2;f2*=2;}cout<<"{\"all\":"<<countall<<",\"gap\":"<<countgap<<",\"maxd\":"<<maxd<<",\"failures\":"<<fail<<",\"fast\":"<<fast<<",\"slow\":"<<slow<<",\"fallback_trials\":"<<iters<<",\"maxa\":"<<maxa<<",\"maxad\":"<<maxad<<",\"sumd_mod64\":"<<sumd<<",\"mixsum_mod64\":"<<mixsum<<"}\n";}
```

### replay.cpp

```cpp
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <numeric>
using namespace std;using I=__int128_t;using L=long long;
const L DMAX=2380279682517110LL, Pmax=6713416, CUT=99999999; vector<int> primes; L countall=0,countgap=0,maxd=0,fail=0,fast=0,slow=0,maxa=0,maxad=0,iters=0;uint64_t sumd=0,mixsum=0; const int LIMIT=513, MOD=4849845; vector<vector<int>> invtab; vector<pair<unsigned char,unsigned char>> fasttab; 
bool small(L d,L phi,L tau){return (I)phi*phi<=(I)49729*tau*tau*d;}

L smallinverse(L d,L a){if(a==1)return 0;L i=a,j=d%a,x=0,y=1;while(j){L q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%a+a)%a:0;}
void prepare(){invtab.resize(LIMIT);for(int a=3;a<LIMIT;a+=2){invtab[a].resize(a);for(int j=1;j<a;j++)for(int r=1;r<a;r++)if(j*r%a==1){invtab[a][r]=j;break;}}fasttab.resize(MOD);for(int r=0;r<MOD;r++)for(int a:{3,5,7,11,13,17,19}){int j=invtab[a][r%a];if(j&&3*j<=a){fasttab[r]={(unsigned char)a,(unsigned char)j};break;}}}
bool pass(L d,L a,L j){return (I)40*(d+a)*((I)(a+j)*d-1)<=(I)27*a*(d+1)*(2*d-1);}
void comparator(L d){L a=0,j=0;auto [aa,jj]=fasttab[d%MOD];if(aa&&pass(d,aa,jj)){a=aa;j=jj;fast++;}else{slow++;for(L k=3;k<d&&k<4096;k+=2){iters++;L q=k<LIMIT?invtab[k][d%k]:smallinverse(d,k);if(q&&pass(d,k,q)){a=k;j=q;break;}}}if(!a){fail++;cerr<<"FAIL "<<d<<"\n";}else{if((I)(d%a)*j%a!=1||!pass(d,a,j))abort();if(a>maxa){maxa=a;maxad=d;}}sumd+=(uint64_t)d;uint64_t z=(uint64_t)d*0x9e3779b97f4a7c15ull;z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;mixsum+=z^(z>>31);}

void walk(int start,L d,L phi,L tau){countall++;if(d>CUT){countgap++;maxd=max(maxd,d);comparator(d);}for(int i=0;i<start;i++){L p=primes[i];if(d>DMAX/p)break;L n=d*p,f=phi*(p-1),t=tau*2;if(!small(n,f,t))break;int e=1;while(n<=DMAX&&small(n,f,t)){walk(i,n,f,t);if(n>DMAX/p)break;n*=p;f*=p;e++;t=tau*(e+1);}}}
int main(){prepare();vector<bool>s(Pmax+1,true);for(int i=2;i*i<=Pmax;i++)if(s[i])for(int j=i*i;j<=Pmax;j+=i)s[j]=false;for(int i=7;i<=Pmax;i+=2)if(s[i])primes.push_back(i);L d2=2,f2=1;for(int k=1;d2<=DMAX;k++){L d3=1,f3=1;for(int e=0;d3<=DMAX/d2;e++){L d5=1,f5=1;for(int z=0;d5<=DMAX/d3/d2;z++){L d=d2*d3*d5,phi=f2*f3*f5,tau=(k+1)*(e+1)*(z+1);if(small(d,phi,tau))walk(int(primes.size()),d,phi,tau);if(d5>DMAX/5)break;d5*=5;f5=z==0?4:f5*5;}if(d3>DMAX/3)break;d3*=3;f3=e==0?2:f3*3;}if(d2>DMAX/2)break;d2*=2;f2*=2;}cout<<"{\"all\":"<<countall<<",\"gap\":"<<countgap<<",\"maxd\":"<<maxd<<",\"failures\":"<<fail<<",\"fast\":"<<fast<<",\"slow\":"<<slow<<",\"fallback_trials\":"<<iters<<",\"maxa\":"<<maxa<<",\"maxad\":"<<maxad<<",\"sumd_mod64\":"<<sumd<<",\"mixsum_mod64\":"<<mixsum<<"}\n";}
```

### constants.py

```python
from math import isqrt,comb
from fractions import Fraction as F
import json
A=F(7999,100000);c=F(1,2)+1/(16*A*A*13**2)
def sqrt_inter(n):
 q=isqrt(n*10**12);return F(q,10**6),F(q+(q*q!=n*10**12),10**6)
def J(n):
 l=u=F(1);x=n
 for p in range(2,n+1):
  if x%p:continue
  q=1
  while x%p==0:x//=p;q*=p
  ql,qu=sqrt_inter(q);pl,pu=sqrt_inter(q//p);l*=ql-pu;u*=qu-pl
 return l,u
# absolute Dirichlet series upper bound zeta(3/2)/zeta(2)<8/5
assert sum(F(1,n)/sqrt_inter(n)[0] for n in range(1,101))+F(1,5)<F(262,100)
assert sum(F(1,n*n) for n in range(1,1001))>F(164,100)
assert F(262,164)<F(8,5)
upper=sum(J(n)[1]/(n*n) for n in range(1,13));lower=sum(J(n)[0] for n in range(1,13));S=c*F(8,5)+(1-c)*upper-A*A*lower
assert S<223*A*A
C=F(1);table=[]
for p in [2,3,5,7,11,13,17,19,23,29,31]:
 z,e=min([(F(1),0)]+[(F(p**e*(p-1)**5,p**5*(e+1)**5),e) for e in range(1,7)]);C*=z;table.append([p,e,str(z)])
assert 2*7**5>8**5 and 36**5>32*37**4
n=2380279682517111;assert C*C*(n-1)**3<=223**10<C*C*n**3
p=6713416;assert F((p-1)**2,135*p)<=223**2<F(p*p,135*(p+1))
D=1000;B=sum(F(comb(D-3,j)*2**j,(2*D-3)**j) for j in range(7));assert B>F(27,10)
assert F(40*29*29,25*25)<54
print(json.dumps({'A0':str(A),'error_bound_upper':float(S),'error_threshold':str(223*A*A),'C5':str(C),'cutoff':n,'prime_cutoff':p,'table':table,'binomial_lower_D1000':str(B)},indent=2))
```

### results.json

```json
{"all":1425847274,"gap":1392545530,"maxd":2021649740510400,"failures":0,"fast":1059797258,"slow":332748272,"fallback_trials":5025204582,"maxa":227,"maxad":494043349800,"sumd_mod64":16596434416660623290,"mixsum_mod64":6358881882320218558}
```

### replay.json

```json
{"all":1425847274,"gap":1392545530,"maxd":2021649740510400,"failures":0,"fast":1059797258,"slow":332748272,"fallback_trials":5025204582,"maxa":227,"maxad":494043349800,"sumd_mod64":16596434416660623290,"mixsum_mod64":6358881882320218558}
```

### constants.json

```json
{
  "A0": "7999/100000",
  "error_bound_upper": 1.4256465370003144,
  "error_threshold": "14268432223/10000000000",
  "C5": "92557168541941786214400/19490713136219537317463733628880263",
  "cutoff": 2380279682517111,
  "prime_cutoff": 6713416,
  "table": [
    [
      2,
      6,
      "2/16807"
    ],
    [
      3,
      4,
      "32/9375"
    ],
    [
      5,
      2,
      "1024/30375"
    ],
    [
      7,
      2,
      "32/343"
    ],
    [
      11,
      1,
      "3125/14641"
    ],
    [
      13,
      1,
      "7776/28561"
    ],
    [
      17,
      1,
      "32768/83521"
    ],
    [
      19,
      1,
      "59049/130321"
    ],
    [
      23,
      1,
      "161051/279841"
    ],
    [
      29,
      1,
      "537824/707281"
    ],
    [
      31,
      1,
      "759375/923521"
    ]
  ],
  "binomial_lower_D1000": "172051472384338358659/63426155684857084729"
}
```

## Next falsifiable question

At denominator D=d+2, can the two-slack deficit carry-cover profiles be classified exactly, including the newly detected non-complementary family (4,D−2) at odd D and exceptional patterns? Evidence required: analytic classification of all carry-cover profiles or an explicit counterexample, then exact primitive lattice and LP dual checks for any construction. Next action: classify slack-two overlap/gcd cases and inspect the near-contained carry sets, rather than treating finite profile enumeration as proof.
