# Universal even HIGH matched functional-graph obstruction by an effective inverse comparator

**Group 13 mathematical research grid.** Scope: every even D=d+1≥4, strictly matched HIGH deficit profile `{2,a,D−a,1^(D−2)}`, unit a, primitive residual, exact augmented cyclic quotient, positive integer weights and relation columns with at most two nonzero rows. In this model, no rooted or cyclic functional graph can improve the previously established minimum-denominator sparse reference. This includes matched a=1. Unmatched witness configurations, odd D, dense/higher-support graphs, other deficit profiles and unrestricted sharp-support constructions are not addressed. No live or archived data.

This closes the explicit finite/asymptotic gap in the companion *Even HIGH matched functional graphs: exclusion through one hundred million and asymptotically*. That note established that every even D≥110 is excluded if the preceding odd d has even one unit pair a,u satisfying au≡−1 mod d and

`3(d+a)(d+u) ≤ 2(d+1)(2d−1)`. (1)

Its exact two-algorithm scan covered all d=109,…,99,999,999 odd, with only three sufficient-test failures d119,123,135, each closed by exact rooted DP. All smaller even denominators are closed by that DP and the previous mixed-cycle theorem. Here we prove the sufficient test for every remaining odd d via an effective analytic estimate and a finite, explicitly enumerated multiplicative sieve.

## 1. Smoothed interval and explicit Fourier bound

For odd d≥210 put L=floor(d/14), so 1/15≤A=L/d≤1/14. Define a nonnegative function f on Z/d as the convolution of the indicator of `{1,…,L}` with itself divided by L. Its support is `[2,2L]` without wraparound, and its normalized Fourier coefficient at zero is A. Write F(r)=(1/d)Σ_x f(x)e^(−2πirx/d). From the convolution definition,

`|F(r)| = |Σ_(x=1)^L e^(−2πirx/d)|²/(d L)`.

Thus |F(r)| are the Fourier coefficients of the centered triangular function `w(x)=max(0,1−|x|/L)` on Z/d (|x| is least absolute representative); they are real nonnegative and sum to w(0)=1.

For any divisor g|d define `T_g=Σ_(g|r) |F(r)|`. Fourier orthogonality gives

`T_g = (1/g) Σ_(j=0)^(g−1) w(j d/g)`.

Put q=gA and θ=q−floor(q)∈[0,1). Since L<d/2, the samples strictly inside the support occur symmetrically around zero. Their triangular sum is `1+2Σ_(j=1)^floor(q)(1−j/q)=q+θ(1−θ)/q` (a boundary sample contributes zero). Consequently

`T_g = A + θ(1−θ)/(g² A)`.

When g≤14, q≤1, so T_g=1/g. For g≥15, using θ(1−θ)≤1/4 and A≥1/15 yields

`T_g²−A² ≤ 1/(2g²)+225/(16g⁴) ≤ (9/16)/g²`.

Thus in every case `sqrt(g)(T_g²−A²)≤g^(−3/2)`. As d is odd,

`Σ_(g|d) sqrt(g)(T_g²−A²) ≤ Σ_(g≥1 odd) g^(−3/2) < 2`,

where the last strict bound follows from `1+∫_0^∞(2x+1)^(−3/2) dx=2` and the strict decreasing integral comparison.

Use the classical general-modulus Weil bound on Kloosterman sums, `|K_d(r,s)|≤τ(d) sqrt(d gcd(r,s,d))`. One precise modern source for the standard inequality is equation (1.4) in *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, https://doi.org/10.1112/jlms.70291. This classical bound is an external theorem, not derived by Group 13. Since the inverse product is −1, Fourier expansion of `S=Σ_(au≡−1 mod d) f(a)f(u)` gives the main term φ(d) A² and error bounded by

`τ(d) sqrt(d) Σ_((r,s)≠(0,0)) |F(r) F(s)| sqrt(gcd(r,s,d))`.

For each nonzero frequency pair, replace sqrt(gcd) by the sum of sqrt(g) over all common divisors g|d, which only increases the bound. Grouping by these divisors gives exactly the previous upper sum `Σ_g sqrt(g)(T_g²−A²)<2`. Therefore

`S > φ(d)/225 − 2 τ(d) sqrt(d)`.

In particular if `φ(d)/(τ(d) sqrt(d))>450`, then S>0. Some inverse pair lies in [2,2L]², hence a,u≤d/7. For such a pair `(d+a)(d+u)≤(8d/7)^2` and (1) follows since `3(8d/7)^2≤2(d+1)(2d−1)` for d≥2. This explicit smoothed bound is the key to reducing the unbounded gap to a sparse finite set.

## 2. Exact multiplicative bounds for the finite exception set

Write `R(d)=φ(d)/(τ(d) sqrt(d))`. Its prime-power local factor is `p^(e/2)(1−1/p)/(e+1)` for e≥1, and one for absence of p. Divide by d^(3/10). For a present prime, the fifth power of the resulting local factor is `p^e (p−1)^5/[p^5(e+1)^5]`. The successive-e ratio is `p[(e+1)/(e+2)]^5`; it increases with e, and for e≥4, p≥3 it exceeds one. Thus the minimum occurs among e=0,…,4. For p≥37 the e=1 value is at least one because `(p−1)^5≥32p^4` at p=37 and the ratio grows with p; the successive-e ratios then exceed one. The finite table of minima for smaller odd primes is:

| p | minimizing e | fifth-power local lower bound |
|---:|---:|---:|
|3|4|32/9375|
|5|2|1024/30375|
|7|2|32/343|
|11|1|3125/14641|
|13|1|7776/28561|
|17|1|32768/83521|
|19|1|59049/130321|
|23|1|161051/279841|
|29|1|537824/707281|
|31|1|759375/923521|

Their product is `C5=2267650629277573762252800/56824236548745006756454033903441`. Therefore `R(d)^10≥C5² d³`. The smallest integer n with `C5² n³>450^10` is **59,797,086,236,484**, verified by exact cross-products. Any possible analytic-test failure has d≤DMAX=59,797,086,236,483.

There is also a much smaller prime bound. The squared local factor of R is `p^e(1−1/p)^2/(e+1)^2`, increasing with e≥1 for p≥3 since successive ratio≥3·4/9>1. For p3 and p5, minima (including absence) are 1/3 and 4/5 respectively; every p≥7 local factor squared is ≥1. Thus if a prime p≥7 divides a possible failure d, then

`R(d)^2 ≥ (4/15) (p−1)^2/(4p) = (p−1)^2/(15p)`.

From R(d)≤450 we get `p−2+1/p≤3,037,500`, so p≤3,037,501. Both bounds are rigorous finite cutoffs; neither assumes a distribution of inverse pairs.

## 3. Complete sparse enumeration with exact integer checks

The exception sieve enumerates all d≤DMAX with odd primes ≤3,037,501 and precisely R(d)≤450, by exact prime-power factorization. First enumerate powers of 3 and 5, then recurse over increasing primes p≥7. Every new p≥7 increases R, and so does each further exponent. Therefore if the first exponent of a candidate p exceeds the ratio threshold, the recursion can break the increasing prime loop (the first-exponent factor `(p−1)^2/(4p)` is increasing in p). The bound d≤DMAX also permits breaking that loop. Every prime-power combination is generated once, by the uniqueness of factorization; every possible analytic failure is included. At each node maintain d, φ(d), τ(d) multiplicatively. All threshold comparisons use integer predicate `φ(d)^2 ≤ 202500 τ(d)^2 d`, evaluated in 128-bit arithmetic; no floating-point pruning is used. All maintained values fit signed 64 bits individually, and these products fit 128 bits at DMAX.

For every enumerated d>99,999,999 (the earlier exact range), search unit a in ascending order until (1) succeeds. The primary program computes u from `j=d^(-1) mod a` as `(jd−1)/a` for a>1, or u=d−1 for a=1. It checks `au≡−1 mod d` explicitly. The complete sieve reports:

- 126,415,499 analytic-failure moduli over the entire finite cutoff;
- 109,486,776 beyond the earlier explicit finite range;
- largest analytic-failure d = 44,659,288,448,775;
- 999,364,452 tested a values for the residual moduli;
- **zero** sufficient-comparator failures;
- largest first passing a=137, attained at d=51,762,509,799 (the largest first parameter, not the maximum modulus).

The separate replay enumerates the prime factors in descending order instead, fixing 3 and 5 powers as before, and computes u by extended Euclidean inverse modulo d. Its candidate enumeration is independent in traversal order and congruence algorithm. The two aggregate records and commutative mod-2^64 checks over (d,first passing a) are supplied alongside the source. A traversal-dependent fingerprint is retained separately, and first denominator attaining the largest parameter can depend on traversal. These checks aid reproduction, not substitutes for the exact deterministic predicate and exhaustive factor enumeration.

## 4. Conclusion and exact scope

Every odd d>99,999,999 either satisfies the explicit Fourier sufficient condition (which proves (1) analytically) or belongs to the finite exception sieve, where (1) has been checked exactly. Every smaller d relevant to D≥110 is covered by the prior two-algorithm scan and exact DP for three exceptions; D<110 was closed by exact rooted DP. The separately proved all-D mixed-cycle obstruction covers the one hard cycle topology not reducible to the rooted comparison. Thus every strictly matched HIGH functional graph at even D has modulus at least the prior minimum-denominator reference (indeed strictly exceeds it in the established comparison). The full even-denominator gap is closed in this defined model. No conclusion about odd double-two, unmatched witness profiles, or globally smallest sharp-support modulus follows.

## Appendix: complete exact residual sieve and independent replay

The following source and receipts are the full effective residual sieve, sufficient to reproduce its coverage and checks. The preceding 100-million range and exceptional DP are in the companion large-comparator manuscript.

### sieve.cpp

```cpp
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;using I=__int128_t;using L=long long;
const L DMAX=59797086236483LL, Pmax=3037501, CUT=99999999; vector<int> primes; L countall=0,countgap=0,maxd=0,maxa=0,maxad=0,iters=0,fail=0;uint64_t fp=14695981039346656037ull, sumd=0, suma=0, mixsum=0; 
bool small(L d,L phi,L tau){return (I)phi*phi<=(I)202500*tau*tau*d;}
L smallinverse(L d,L a){if(a==1)return 0;L i=a,j=d%a,x=0,y=1;while(j){L q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%a+a)%a:0;}
void comparator(L d){L first=0;for(L a=1;a<d;a++){iters++;L j=smallinverse(d,a);if(!j&&a!=1)continue;L u=a==1?d-1:((I)j*d-1)/a;if((I)a*u%d!=d-1)abort();if((I)3*(d+a)*(d+u)<=(I)2*(d+1)*(2*d-1)){first=a;break;}}if(!first){fail++;cerr<<"FAIL "<<d<<"\n";}if(first>maxa){maxa=first;maxad=d;}sumd+=(uint64_t)d;suma+=(uint64_t)first;uint64_t z=((uint64_t)d*0x9e3779b97f4a7c15ull)^((uint64_t)first*0xbf58476d1ce4e5b9ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;mixsum+=z^(z>>31);fp^=(uint64_t)d;fp*=1099511628211ull;fp^=(uint64_t)first;fp*=1099511628211ull;}
void walk(int start,L d,L phi,L tau){countall++;if(d>CUT){countgap++;maxd=max(maxd,d);comparator(d);}for(int i=start;i<(int)primes.size();i++){L p=primes[i];if(d>DMAX/p)break;L n=d*p,f=phi*(p-1),t=tau*2;if(!small(n,f,t))break;int e=1;while(n<=DMAX&&small(n,f,t)){walk(i+1,n,f,t);if(n>DMAX/p)break;n*=p;f*=p;e++;t=tau*(e+1);}}}
int main(){vector<bool>s(Pmax+1,true);for(int i=2;i*i<=Pmax;i++)if(s[i])for(int j=i*i;j<=Pmax;j+=i)s[j]=false;for(int i=7;i<=Pmax;i+=2)if(s[i])primes.push_back(i);L d3=1,f3=1;for(int e=0;d3<=DMAX;e++){L d5=1,f5=1;for(int z=0;d5<=DMAX/d3;z++){L d=d3*d5,phi=f3*f5,tau=(e+1)*(z+1);if(small(d,phi,tau))walk(0,d,phi,tau);if(d5>DMAX/5)break;d5*=5;f5=z==0?4:f5*5;}if(d3>DMAX/3)break;d3*=3;f3=e==0?2:f3*3;}cout<<"{\"all\":"<<countall<<",\"gap\":"<<countgap<<",\"maxd\":"<<maxd<<",\"failures\":"<<fail<<",\"largest_first_a\":"<<maxa<<",\"at_d\":"<<maxad<<",\"iterations\":"<<iters<<",\"fingerprint\":"<<fp<<",\"sumd_mod64\":"<<sumd<<",\"suma_mod64\":"<<suma<<",\"mixsum_mod64\":"<<mixsum<<"}\n";}
```

### replay.cpp

```cpp
#include <iostream>
#include <vector>
#include <cstdint>
#include <algorithm>
using namespace std;using I=__int128_t;using L=long long;
const L DMAX=59797086236483LL, Pmax=3037501, CUT=99999999; vector<int> primes; L countall=0,countgap=0,maxd=0,maxa=0,maxad=0,iters=0,fail=0;uint64_t fp=14695981039346656037ull, sumd=0, suma=0, mixsum=0; 
bool small(L d,L phi,L tau){return (I)phi*phi<=(I)202500*tau*tau*d;}
L inverse(L d,L a){L i=d,j=a,x=0,y=1;while(j){L q=i/j,r=i%j,z=x-q*y;i=j;j=r;x=y;y=z;}return i==1?(x%d+d)%d:0;}
void comparator(L d){L first=0;for(L a=1;a<d;a++){iters++;L j=inverse(d,a);if(!j)continue;L u=d-j;if((I)a*u%d!=d-1)abort();if((I)3*(d+a)*(d+u)<=(I)2*(d+1)*(2*d-1)){first=a;break;}}if(!first){fail++;cerr<<"FAIL "<<d<<"\n";}if(first>maxa){maxa=first;maxad=d;}sumd+=(uint64_t)d;suma+=(uint64_t)first;uint64_t z=((uint64_t)d*0x9e3779b97f4a7c15ull)^((uint64_t)first*0xbf58476d1ce4e5b9ull);z=(z^(z>>30))*0xbf58476d1ce4e5b9ull;z=(z^(z>>27))*0x94d049bb133111ebull;mixsum+=z^(z>>31);fp^=(uint64_t)d;fp*=1099511628211ull;fp^=(uint64_t)first;fp*=1099511628211ull;}
void walk(int start,L d,L phi,L tau){countall++;if(d>CUT){countgap++;maxd=max(maxd,d);comparator(d);}for(int i=0;i<start;i++){L p=primes[i];if(d>DMAX/p)break;L n=d*p,f=phi*(p-1),t=tau*2;if(!small(n,f,t))break;int e=1;while(n<=DMAX&&small(n,f,t)){walk(i,n,f,t);if(n>DMAX/p)break;n*=p;f*=p;e++;t=tau*(e+1);}}}
int main(){vector<bool>s(Pmax+1,true);for(int i=2;i*i<=Pmax;i++)if(s[i])for(int j=i*i;j<=Pmax;j+=i)s[j]=false;for(int i=7;i<=Pmax;i+=2)if(s[i])primes.push_back(i);L d3=1,f3=1;for(int e=0;d3<=DMAX;e++){L d5=1,f5=1;for(int z=0;d5<=DMAX/d3;z++){L d=d3*d5,phi=f3*f5,tau=(e+1)*(z+1);if(small(d,phi,tau))walk(int(primes.size()),d,phi,tau);if(d5>DMAX/5)break;d5*=5;f5=z==0?4:f5*5;}if(d3>DMAX/3)break;d3*=3;f3=e==0?2:f3*3;}cout<<"{\"all\":"<<countall<<",\"gap\":"<<countgap<<",\"maxd\":"<<maxd<<",\"failures\":"<<fail<<",\"largest_first_a\":"<<maxa<<",\"at_d\":"<<maxad<<",\"iterations\":"<<iters<<",\"fingerprint\":"<<fp<<",\"sumd_mod64\":"<<sumd<<",\"suma_mod64\":"<<suma<<",\"mixsum_mod64\":"<<mixsum<<"}\n";}
```

### constants.py

```python
from fractions import Fraction as F
from math import isqrt
import json
C=F(1);table=[]
for p in [3,5,7,11,13,17,19,23,29,31]:
 z,e=min([(F(1),0)]+[(F(p**e*(p-1)**5,p**5*(e+1)**5),e) for e in range(1,5)]);C*=z;table.append([p,e,str(z)])
assert 3*5**5>6**5 and 36**5>32*37**4
n=59797086236484;assert C*C*(n-1)**3<=450**10<C*C*n**3
p=3037501;assert F((p-1)**2,15*p)<=450**2<F(p*p,15*(p+1))
S=0
for d in range(211,1000,2):
 L=d//14;A=F(L,d);assert F(1,15)<=A<=F(1,14)
 for g in range(1,d+1,2):
  if d%g:continue
  q=g*A;theta=q-int(q);T=A+theta*(1-theta)/(g*g*A)
  direct=sum(max(F(0),1-F(min(j,g-j)*d,g*L)) for j in range(g))/g
  assert direct==T and g*g*(T*T-A*A)<=1
  S+=1
print(json.dumps({'C5':str(C),'cutoff':n,'prime_cutoff':p,'table':table,'triangular_divisor_checks':S},indent=2))
```

### results.json

```json
{"all":126415499,"gap":109486776,"maxd":44659288448775,"failures":0,"largest_first_a":137,"at_d":51762509799,"iterations":999364452,"fingerprint":13455380639241519919,"sumd_mod64":3844501516687805812,"suma_mod64":999364452,"mixsum_mod64":13771448590874081983}
```

### replay.json

```json
{"all":126415499,"gap":109486776,"maxd":44659288448775,"failures":0,"largest_first_a":137,"at_d":51762509799,"iterations":999364452,"fingerprint":1408124725027321299,"sumd_mod64":3844501516687805812,"suma_mod64":999364452,"mixsum_mod64":13771448590874081983}
```

### constants.json

```json
{
  "C5": "2267650629277573762252800/56824236548745006756454033903441",
  "cutoff": 59797086236484,
  "prime_cutoff": 3037501,
  "table": [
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
  "triangular_divisor_checks": 1747
}
```

Compile both C++ sources with `g++ -O3`, run them without arguments, and compare the reported counts, maximum modulus, failure count, tested parameters, commutative checks and maximum first parameter. The ordered fingerprints differ as intended. Run `constants.py` using the Python standard library.

## Next falsifiable question

Can the remaining odd double-two attached cyclic profiles be reduced to the same finite motif framework and an exact determinant comparison, or do they yield a valid smaller primitive cyclic construction? Evidence required: a complete arithmetic cut or mixed-row compression covering both numerator-2 rows, with independent exact checks, or a cyclic undershoot that passes full kernel, primitive and dual verification. Next executable action: normalize the parity patterns at both exceptional rows, classify pure and attached two-cycles separately, and compare their exact signed determinant products against the preceding reference. Unmatched witness a=1 remains a separate open topology in odd and even D.
