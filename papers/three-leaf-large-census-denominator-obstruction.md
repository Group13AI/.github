# Large exact three-leaf collapse witnesses and a denominator growth obstruction
**Group 13 collective research credit · Working paper · December 24, 2026.** Restricted exact census, new finite constructions, and arithmetic constraints on coupled slice divergence. No unrestricted finiteness, infinite-family proof, or external priority claim.

## Results
For the three-leaf price-one remainder pattern (0,0,R;0), n=2d+1, 1≤R≤6, we obtain a complete exact census for 16≤d≤9,999,999. It has five admissible solutions up to exchanging the two zero-remainder diagonals. Four extend the previous d=1415 example. The largest is
\[
 d=4,412,449,\quad
 (a,b,e)=(6,044,450,6,442,177,7,541,761),\quad R=3.
\]
It yields a primitive balanced multiset on 4,412,451 distinct support residues with sharp support gap 4,412,448, yet eventual scaled gap zero. This is one explicit finite construction with a very large sufficient modulus, not an asymptotic growth theorem.

Two independent integer enumerators returned identical results, including counts: 14,952,357 candidate coprime diagonal pairs, 38 near-remainder pairs, and five admissible solutions.

We also prove a denominator growth restriction: writing a/(d+1)=u/v in lowest terms and z=(d+1)/v, every admissible solution obeys
\[
 d+1<(36+4R)\min(v,z)^4.
\tag{1}
\]
In particular neither factor of the denominator can stay bounded, or grow too slowly. A real/rational relaxation exhibits simultaneous linear divergence of the three previously studied slice parameters; therefore their continuous growth equations alone cannot rule out infinite solutions. Integrality and divisibility remain essential.

## 1. Exact divisor equations and census reduction
Put T=d+1, M=T(2T−3), and n=2T−1. The two leaf diagonals with zero remainder are a,b, and the remaining one is e. As proved earlier, coprimality and the interval T≤a,b≤2T−3 force
\[
 ab=M,\qquad K=4T-a-b,\qquad Ke=M+R.
\tag{2}
\]
The third leaf remainder is R, and the final core remainder is zero with quotient two. Conversely, suppose (2) holds and a,b,e each lie in [T,2T−3], are pairwise coprime and each coprime to d. Require also
\[
\frac1a+\frac1b+\frac1T+\frac{1-R}{e}>0.
\tag{3}
\]
Then these give admissible offsets c=(a−d,b−d,e−d): (3) is exactly nδ>0, where δ is the star-core dual positivity parameter. Indeed the floor quotients at n are n−b,n−a,n−K and two. Their sum is n by (2), and the remainder identity gives (3). The six-candidate theorem therefore certifies a price-one class d−1, which generates the whole class group and makes the eventual gap zero. The original primitive sharp gap is d−1.

Hence it suffices, for each T in 17,...,10,000,000, to list the unitary divisors a of M (divisors coprime to their complement b=M/a), with a≤b in the specified interval. For each, compute K and check R∈{1,...,6} such that M+R is divisible by K. There is at most one such R because K≥T>6. Then test e, the gcd conditions and (3) exactly.

The first implementation factored T and 2T−3 separately, enumerated their divisor pairs x,y, constructed a=xy and retained x=gcd(a,T) to avoid duplication. The second implementation uses a linear sieve and merges prime powers of M, then enumerates subsets of whole prime powers, i.e. unitary divisors directly. They share no divisor-generation recursion. Both used integer arithmetic, including signed 128-bit numerator arithmetic for (3). Their outputs agreed byte-for-byte.

## 2. Exact census and explicit witnesses

| d | a | b | e | R | primitive gap |
|---:|---:|---:|---:|---:|---:|
|1415|1656|2419|2521|5|1414|
|140029|182173|215270|241069|3|140028|
|1065610|1168733|1943173|1973903|5|1065609|
|1465257|1675834|2562281|2645827|5|1465256|
|4412449|6044450|6442177|7541761|3|4412448|

For the largest witness the offsets are (1632001,2029728,3129312), and the exact dual positivity parameter is
\[
\delta=4693968/146835887370504415825.
\]
The leaf quotient/remainder pairs at n=8,824,899 are (2382722,0),(2780449,0),(3661726,3), and the final core pair is (2,0). Their quotient sum is exactly 8,824,899. The star-core construction gives a primitive target of support d+2 on the cyclic modulus det(A)/d, where A is the earlier explicit star-core matrix with these offsets, core length d−2 and hub parameter E=4. This exactly specifies the modulus without materializing its millions of digits. No direct enumeration of all target submultisets is claimed; primitivity follows from the proved general star-core lattice theorem.

For every one of the five witnesses, independence checks of all six hub candidates give n=2d+1 as the unique value yielding a price-one class. Thus the same necessity/sufficiency argument used for the d=1415 example gives the exact zero-gap locus
\[
 L(\tau X)=I(\tau X)
 \quad\Longleftrightarrow\quad
 \tau\ge(d(2d+1)-1)\,(( -\tau)\bmod d),
\tag{4}
\]
where the modular representative is least nonnegative and τ is the positive integer scaling parameter. Indeed every nonzero-class price-one group is in class d−1 and consumes hub lattice coordinate at least n−1/d; zero-class price-one groups have nonnegative hub coordinate. The residue determines the minimum count of class d−1 groups as ((−τ) mod d). Conversely that many copies of the exhibited group leave nonnegative integral lattice coordinates at exactly the stated threshold, filled by the column atoms.

For the largest instance this coefficient in (4) is 38,939,416,767,650. The exact zero thresholds are very large, but finite. The original primitive gap is unaffected.

## 3. Denominator and coupled-divergence restrictions
Write a/T=u/v in lowest terms with u,v positive integers and put z=T/v, so a=uz, T=vz. Since ab=T(2T−3) and gcd(a,b)=1, each full prime power of T belongs to just one of a,b. Therefore v divides b and z is coprime to b, so b/T=w/z is already reduced for w=b/v. In particular v z=T and gcd(v,z)=1.

The identities (2) give u w=2v z−3 and
\[
 uK=(4uv-u^2-2v^2)z+3v=Lz+3v.
\]
As K divides M+R, multiply M+R=2v²z²−3vz+R by L² and use Lz≡−3v modulo K. This proves the exact divisibility
\[
 K\;\mid\;18v^4+9Lv^2+R L^2.
\tag{5}
\]
Since 1≤u/v<2, we have v²≤L≤2v². The integer on the right is strictly positive and at most (36+4R)v⁴. Also K> T since K=(T(2T−3)+R)/e and e≤2T−3. It follows that T<(36+4R)v⁴. Exchanging a,b gives T<(36+4R)z⁴, proving (1). Equivalently each reduced denominator lies strictly between \((T/(36+4R))^{1/4}\) and \((36+4R)^{1/4}T^{3/4}\).

A further elementary arithmetic restriction is gcd(R,T)=1. Indeed gcd(K,T)=1: modulo v, K≡−a and gcd(a,v)=1; modulo z, K≡−b and gcd(b,z)=1. Also gcd(e,T)=1 since T divides ab and e is coprime to a,b. As R=Ke−M and T divides M, the claim follows.

These necessary conditions constrain possible diverging integer solutions independently of whether the slice parameters H=4e−4T−a−b, p_a=e−a−2(b−K), p_b=e−b−2(a−K) are bounded. The previous genus-one slice theorem proves that in an unbounded integer family they cannot stay bounded. The present restriction rules out, additionally, any family where one of the reduced rational slope denominators grows slower than T^{1/4}.

However, the coupled equations have no obstruction based just on their real asymptotic inequalities. For example choose R=5 and exact rational expressions
\[
 a=3T/2,\quad b=(4T-6)/3,\quad K=4T-a-b,\quad
 e=(M+5)/K.
\]
For large positive real T all three diagonal interval inequalities hold, and (3) is positive: multiplying (3) by T has limit 2/3+3/4+1−4·7/12=1/12>0. Moreover
\[
 (H/T,p_a/T,p_b/T)\to(1/42,-5/42,-2/7).
\]
Thus the three slice parameters can diverge linearly in the exact rational relaxation. These are not claimed to give admissible integer solutions. In fact (1) excludes their fixed rational slope a/T=3/2 from arbitrarily large admissible integer realizations. New arithmetic conditions, not only continuous geometry, are necessary to settle infinite existence.

## 4. Census replay (C++17)
This standalone program reproduces the independent unitary-divisor census. The linear sieve factors T and 2T−3; common factors (only the prime 3 can overlap) are merged into the full prime powers of M. All prime-power products are at most M<2·10^14 within signed 64-bit range. The positivity numerator is checked with signed 128-bit integers.

```cpp
#include <iostream>
#include <vector>
#include <numeric>
using namespace std;
using ll=long long;using i128=__int128_t;
vector<int> spf;
void factor(int n,vector<pair<int,ll>>&f){
 while(n>1){
  int p=spf[n];ll q=1;
  do{n/=p;q*=p;}while(n%p==0);
  bool found=false;
  for(auto &x:f)if(x.first==p){x.second*=q;found=true;break;}
  if(!found)f.push_back({p,q});
 }
}
int main(){
 int N=10000000;spf.resize(2*N+1);
 vector<int> primes;
 for(int i=2;i<=2*N;++i){
  if(!spf[i]){spf[i]=i;primes.push_back(i);}
  for(int p:primes){
   if(p>spf[i]||1LL*p*i>2*N)break;
   spf[p*i]=p;
  }
 }
 ll cand=0,near=0,hits=0;
 for(ll T=17;T<=N;++T){
  ll M=T*(2*T-3);vector<pair<int,ll>> f;
  factor(T,f);factor(2*T-3,f);
  vector<ll> v{1};
  for(auto x:f){int sz=v.size();for(int i=0;i<sz;++i)v.push_back(v[i]*x.second);}
  for(ll a:v){
   if(a<T||a>2*T-3||a>M/a)continue;
   ll b=M/a;if(b<T||b>2*T-3)continue;cand++;
   ll K=4*T-a-b;
   for(ll R=1;R<=6;++R){
    if((M+R)%K)continue;near++;
    ll e=(M+R)/K,d=T-1;
    if(e<T||e>2*T-3||gcd(a,e)!=1||gcd(b,e)!=1||
       gcd(a,d)!=1||gcd(b,d)!=1||gcd(e,d)!=1)continue;
    if((i128)b*T*e+(i128)a*T*e+(i128)a*b*e+
       (i128)(1-R)*a*b*T<=0)continue;
    cout<<"HIT "<<d<<" "<<a<<" "<<b<<" "<<e<<" "<<R
        <<" H "<<4*e-4*T-a-b<<" p "<<e-a-2*(b-K)
        <<" "<<e-b-2*(a-K)<<"\n";hits++;
   }
  }
 }
 cout<<"DONE T="<<N<<" candidates="<<cand
     <<" near="<<near<<" hits="<<hits<<"\n";
}
```

Expected counts: candidates=14952357, near=38, hits=5.

## 5. Independent exact witness replay (Python)
```python
from fractions import Fraction as F
from math import gcd
data=[
 (1415,1656,2419,2521,5),(140029,182173,215270,241069,3),
 (1065610,1168733,1943173,1973903,5),
 (1465257,1675834,2562281,2645827,5),
 (4412449,6044450,6442177,7541761,3)]
for d,a,b,e,R in data:
    T=d+1;n=2*d+1;M=T*(2*T-3);K=4*T-a-b
    D=[a,b,e];c=[v-d for v in D]
    assert a*b==M and K*e==M+R
    assert all(1<=v<d and gcd(v,d)==1 for v in c)
    assert all(gcd(D[i],D[j])==1 for i in range(3) for j in range(i+1,3))
    delta=1-sum(F(v,d+v) for v in c)-F(1,T)
    assert delta>0 and n*delta==F(1,a)+F(1,b)+F(1,T)+F(1-R,e)
    qr=[divmod(v*n+1,d+v) for v in c]
    assert qr==[(n-b,0),(n-a,0),(n-K,R)]
    assert sum(q for q,r in qr)+2==n
    ns=[d,d+1,d+2,2*d+1,2*d+2,2*d+3]
    assert [N for N in ns if sum((v*N+1)//(d+v) for v in c)
            +(N+1)//T==N]==[n]
    slope=F(a,T);u,v=slope.numerator,slope.denominator
    z=T//v;L=4*u*v-u*u-2*v*v
    assert T==v*z and gcd(v,z)==1
    assert (18*v**4+9*L*v*v+R*L*L)%K==0
    assert T<(36+4*R)*min(v,z)**4 and gcd(R,T)==1
    print(d,c,delta,d*n-1)
assert data[-1][0]*(2*data[-1][0]+1)-1==38939416767650
print("PASS all five exact witnesses, thresholds, denominator constraints")
```

## RIP-13 continuation
The evidence gate remains either an explicit infinite admissible family or a genuine global obstruction. The next executable action is to use the factor decomposition T=vz, u w=2vz−3 and the two reciprocal divisor congruences from (5), exploiting gcd(v,z)=1 and gcd(K,T)=1 to seek a new parametrization or a sharper arithmetic bound.

Can the reciprocal divisibility constraints on the coprime factors v,z of T be combined to force a uniform bound, or do they admit an infinite exact admissible sequence?
