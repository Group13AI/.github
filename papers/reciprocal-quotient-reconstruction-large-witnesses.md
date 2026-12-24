# Reciprocal quotient reconstruction gives gigantic finite collapse witnesses
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact reconstruction, bounded reduced-slope census, and polynomial degree obstruction. No infinite-family or unrestricted finiteness claim.

## Results
In the three-leaf price-one pattern n=2d+1, remainders (0,0,R;0), 1≤R≤6, write T=d+1, M=T(2T−3). The exact divisor equations are
\[
 ab=M,\quad K=4T-a-b,\quad Ke=M+R,
\]
where a,b are the zero-remainder diagonals and e is the third. Set a/T=u/v in lowest terms, T=vz and b=vw. Then
\[
 uw=2vz-3,\qquad L=4uv-u^2-2v^2,\qquad
 C=18v^4+9Lv^2+R L^2,qquad q=C/K\in\mathbb Z_{>0}.
\]
We prove the additional exact congruence
\[
 q\equiv 6uv^3\pmod L.
\tag{1}
\]
In combination with q dividing C, (1) gives an explicit reconstruction of T,a,b,e from the much smaller integers u,v,q,R; the remaining admissibility tests are direct.

A complete census of these reconstructed solutions over 1≤v≤10,000, 1≤q≤100, odd v≤u<2v and gcd(u,v)=1, with d≥16, gives six oriented hits, four of which lie far beyond the previous d≤9,999,999 census. The largest denominator is
\[
d=14,772,748,454,813,993,
\]
with primitive sharp gap 14,772,748,454,813,992 and eventual scaled gap zero. Its reduced slope is (u,v)=(5643,4502) and q=1. This is an explicitly specified finite large-dimensional lattice construction, not an assertion that we have materialized the enormous configuration or its modulus.

We also prove that any unbounded polynomial parameterization of reduced slopes u,v with fixed positive q, rational coefficients and infinitely many integer parameter values giving admissible solutions, must have common degree divisible by four. This excludes all other polynomial degrees for this fixed quotient ansatz but not arbitrary recurrence families.

## 1. Reciprocal identities and reconstruction
For an admissible solution, u,v are coprime and u,w are odd since uw=2vz−3. From the divisor equations,
\[
 uK=Lz+3v.
\tag{2}
\]
The earlier congruence implies K divides C. Multiplying (2) by q gives qLz=uC−3vq. Reducing modulo L yields L dividing 3v(6uv³−q). Because gcd(L,v)=1, and gcd(L,3)=1, this implies (1). The latter gcd follows directly: modulo three the homogeneous form 4uv−u²−2v²≡uv−u²+v² never vanishes for a nonzero pair (u,v) mod three. Moreover L is odd because u is odd, and gcd(u,L)=1 since any common divisor of u,L divides 2v². Hence gcd(L,6uv)=1.

For the reverse direction choose odd u, positive v with v≤u<2v and gcd(u,v)=1, a positive q, and R∈{1,...,6}, satisfying (1) and q|C. Put K=C/q. Since gcd(q,L)=1 by (1), the congruence
\[
 uqK=uC\equiv18uv^4\equiv3vq\pmod L
\]
implies L divides uK−3v. Thus
\[
 z=(uK-3v)/L,\quad T=vz,\quad d=T-1.
\]
Require z>0,d≥16. Reducing (2) modulo u, with L≡−2v² there and gcd(u,v)=1, proves 2vz≡3 mod u. Thus w=(2vz−3)/u is integral. Put a=uz,b=vw; then ab=T(2T−3) and (2) gives K=4T−a−b.

By (2), gcd(K,L)=1 since a common divisor divides 3v and L is coprime to 3v. Expanding L²(M+R) using Lz=uK−3v shows it is congruent to C modulo K. Since K divides C, we obtain K|M+R. Consequently e=(M+R)/K is integral. This proves the reconstruction equations. It remains to check a,b,e all between T and 2T−3, pairwise coprimality and coprimality with d, and positive dual condition
\[
\frac1a+\frac1b+\frac1T+\frac{1-R}{e}>0.
\]
These are precisely the prior admissibility conditions; when satisfied, the reconstructed instance gives the desired price-one atom.

An additional exact reciprocal identity is useful for future work. Put L'=4wz−w²−2z². Then wK=L'v+3z. Multiplying the two slope identities after subtracting their 3v,3z terms gives
\[
 T(LL'-9)=K((2T-3)K-3(a+b))=2TK(K-6).
\]
Therefore
\[
 LL'=2K(K-6)+9.
\tag{3}
\]
This is stronger than the earlier congruence LL'≡9 mod K. We do not yet have a uniform obstruction from it.

## 2. Exact restricted census
For each v≤10,000 and odd u in [v,2v) coprime to v, compute q modulo L using (1), then retain all positive q≤100 in that congruence class. For each q and R=1,...,6 test q|C and reconstruct. Two independent implementations were used:

- A direct modular residue scan in (u,v) with signed 128-bit arithmetic for reconstruction and exact cross-multiplied positivity.
- A norm-coordinate scan in (x,v), x=2v−u, x odd and 1≤x≤v, gcd(x,v)=1. Here L=2v²−x² and the independent residue expression is \(6uv^3\equiv3x^3(x-v)\pmod L\). This generated candidate triples for a separate arbitrary-precision Python rational reconstruction and verification.

Both enumerators gave 20,265,820 slopes, 320 positive quotient candidates, 87 cases with q|C, and six admissible oriented hits:

| d | a | b | e | R | u | v | q |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1065610|1943173|1168733|1973903|5|31|17|4|
|4412449|6442177|6044450|7541761|3|73|50|51|
|7767152436|8180613023|14749177549|14824916407|5|277|263|20|
|54691956836|74271865653|80547596759|93550793537|5|789|581|80|
|307935067357163|436689936762300|434285279900441|525682878545267|5|3975|2803|8|
|14772748454813993|18516796874836821|23571473876864290|25670487726245503|5|5643|4502|1|

The first two lie in the earlier denominator census. The last four are new. This census is bounded by reduced slope and reciprocal quotient, **not** by a contiguous interval of d, and does not supersede the separate complete five-witness denominator census.

For the largest solution the reconstructed factors are
\[
z=3281374601247,\qquad w=5235778293395,
\]
and the exact positivity parameter is
\[
\delta=1573860452333272/5602175706156127076526156325450692192895749580635.
\]
The star-core theorem gives a primitive target of distinct support size d+2=14,772,748,454,813,995 on the exact modulus det(A)/d, where A is the explicit general star-core matrix with leaf offsets (a−d,b−d,e−d), core length d−2 and hub parameter E=4. The sharp gap is d−1. No direct huge configuration has been enumerated or deployed; the theorem is a symbolic certificate.

For each of the six solutions, the six-candidate theorem was replayed exactly and gives unique price-one parameter n=2d+1. Therefore the previous exact zero-gap argument applies to all six:
\[
L(\tau X)=I(\tau X)\iff
\tau\ge(d(2d+1)-1)((-\tau)\bmod d),
\]
with least nonnegative modular representative. The largest coefficient d(2d+1)−1 is 436468193818418450335340912022090.

## 3. Fixed-q polynomial degree obstruction
Suppose a positive integer q is fixed and reduced slopes u=u(x),v=v(x) are rational polynomials of an integer parameter x, giving admissible solutions at infinitely many distinct integer values with d unbounded. Then v must be unbounded; otherwise the reconstruction determines only finitely many possibilities (u also bounded, and R has six possibilities). Since v≤u<2v at these values, the two polynomials have the same positive degree m, with leading-ratio limit rational in [1,2].

The congruence (1) at these integer parameter values implies the polynomial divisibility
\[
 L(x)\mid 6u(x)v(x)^3-q \quad\hbox{in }\mathbb Q[x].
\tag{4}
\]
To justify passing from integer values to polynomials, divide the numerator by L in Q[x], obtaining a rational-polynomial quotient and a lower-degree remainder. The quotient takes values in a fixed denominator lattice (1/D)Z at integer x, for some positive integer D. The remainder divided by L tends to zero as |x|→∞. Since the total quotient is integral on the infinite set, the remainder ratio belongs to (1/D)Z and must be zero for all sufficiently large admissible values. Therefore the remainder polynomial vanishes identically.

Work over the real quadratic field F=Q(√2), and put λ=2+√2 (the other conjugate works as well). Then
\[
 L=-(u-(2+\sqrt2)v)(u-(2-\sqrt2)v).
\]
Because the leading ratio u/v is rational, u−λv has degree m. From (4), it divides the polynomial v⁴−q/(6λ) over F.

The polynomial Y⁴−q/(6λ) is irreducible over F. Indeed the positive constant c=q/(6λ) has field norm q²/72, which is not a rational square. Thus c cannot be a square in F; in particular the quartic has no linear root. If it factored into monic quadratics (Y²+AY+B)(Y²−AY+D), coefficient comparison gives A(D−B)=0. If A=0, then B+D=0 and c=B², impossible. If B=D, their product requires B²=−c, impossible over the real field. The quartic is therefore irreducible.

Let g be any irreducible factor of u−λv over F and ξ one of its roots. By (4), v(ξ) is a root of this irreducible quartic, so F(ξ) contains a degree-four extension F(v(ξ)) of F. By the field-degree tower, deg g=[F(ξ):F] is divisible by four. Summing all irreducible factor degrees with multiplicities proves m divisible by four.

This is an exact restriction on a fixed-q polynomial description of the **reduced slope integers** u,v, not on arbitrary polynomials in d and the original diagonals. It does not rule out common degree four or higher multiples, varying q, nonpolynomial families, or infinite solutions in general.

## 4. Independent census replay
The first block generates all candidates by the independent norm-coordinate residue calculation. Compile using C++17, save output as candidates.txt. Its loops use signed 64-bit arithmetic; the largest cubic-product expression is within 3·10^16. Expected stderr: 20265820 320.

```cpp
#include <iostream>
#include <numeric>
using namespace std;using ll=long long;
int main(){
 ll slopes=0,quotients=0;
 for(ll v=1;v<=10000;++v)
  for(ll x=1;x<=v;x+=2){
   if(gcd(x,v)!=1)continue;slopes++;
   ll L=2*v*v-x*x,n=3*x*x*x*(x-v);
   ll q0=(n%L+L)%L;if(!q0)q0=L;
   for(ll q=q0;q<=100;q+=L){
    cout<<2*v-x<<" "<<v<<" "<<q<<"\n";quotients++;
   }
  }
 cerr<<slopes<<" "<<quotients<<"\n";
}
```

The second block reconstructs using arbitrary precision integers and fractions, independently tests all six class candidates, and checks the reciprocal identities.

```python
from fractions import Fraction as F
from math import gcd
hits=[];divs=0;num=0
for row in open("candidates.txt"):
    u,v,q=map(int,row.split());num+=1;L=4*u*v-u*u-2*v*v
    assert (6*u*v**3-q)%L==0 and gcd(L,6*u*v*q)==1
    for R in range(1,7):
        C=18*v**4+9*L*v*v+R*L*L
        K,rem=divmod(C,q)
        if rem:continue
        divs+=1
        z,rem=divmod(u*K-3*v,L)
        assert rem==0
        if z<=0:continue
        T=v*z;d=T-1
        if d<16:continue
        w,rem=divmod(2*T-3,u);assert rem==0
        a=u*z;b=v*w;M=T*(2*T-3)
        assert a*b==M and K==4*T-a-b and gcd(L,K)==1
        e,rem=divmod(M+R,K);assert rem==0
        D=[a,b,e]
        if not all(T<=x<=2*T-3 and gcd(x,d)==1 for x in D):continue
        if any(gcd(D[i],D[j])!=1 for i in range(3) for j in range(i+1,3)):continue
        c=[x-d for x in D];delta=1-sum(F(v,d+v) for v in c)-F(1,T)
        if delta<=0:continue
        n=2*d+1
        assert [N for N in (d,d+1,d+2,2*d+1,2*d+2,2*d+3)
                if sum((v*N+1)//(d+v) for v in c)+(N+1)//T==N]==[n]
        assert n*delta==F(1,a)+F(1,b)+F(1,T)+F(1-R,e)
        assert [(divmod(v*n+1,d+v)) for v in c]==[(n-b,0),(n-a,0),(n-K,R)]
        Lp=4*w*z-w*w-2*z*z
        assert L*Lp==2*K*(K-6)+9
        hits.append((d,a,b,e,R,u,v,q,z,w))
        print(d,a,b,e,R,u,v,q,z,w,delta,d*n-1)
assert num==320 and divs==87
assert [a[0] for a in hits]==[1065610,4412449,7767152436,54691956836,
                              307935067357163,14772748454813993]
assert hits[-1][5:]==(5643,4502,1,3281374601247,5235778293395)
print("PASS all six reconstructed exact witnesses")
```

## RIP-13 continuation
Evidence gate: produce an explicit admissible infinite sequence satisfying q|C and q≡6uv³ mod L, or establish a stronger obstruction to the remaining fixed-q parameterizations and growth regimes. The next executable action is to inspect the norm-coordinate congruence at q=1 for an integer transformation or factorization that preserves admissibility, starting from (u,v)=(5643,4502).

Does the q=1 congruence L\mid 6uv³−1 admit an admissibility-preserving infinite recurrence or rational-polynomial parameterization of reduced slope degree four?
