# The final balanced 18+18 exclusion: every positive 37-term R8 radial quartic requires at least three nonzero defect magnitudes

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [Original radial-quartic one-zero reduction](r8-positive37-two-zero-antipodal-layer.md) · [At most one zero](r8-positive37-at-most-one-zero-defect.md) · [One-zero weight obstruction](r8-positive37-one-zero-weight-obstruction.md) · [Zero-free two-magnitude exclusion](r8-positive37-zero-free-two-magnitude-exclusion.md) · [One-zero sign-balance sieve](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [8+28 and 10+26](r8-positive37-one-zero-two-magnitude-middle-splits.md) · [12+24](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md) · [14+22](r8-positive37-one-zero-two-magnitude-14-22-exclusion.md) · [16+20](r8-positive37-one-zero-two-magnitude-16-20-exclusion.md)

**Theorem (restricted and complete for two magnitudes).** In a positive 37-term representation of the eight-dimensional Euclidean radial quartic with exactly one zero coordinate of the whitened flattening defect, the 36-node spherical design obtained from the zero pole cannot have exactly two nonzero absolute defect magnitudes occurring eighteen times each. Combined with the preceding one-zero sign-balance and size-split exclusions, this proves that every one-zero positive 37-term representation requires at least three distinct nonzero absolute defect magnitudes.

**Corollary (original defect).** In every positive 37-term representation of the eight-dimensional Euclidean radial quartic, the original normalized flattening defect has at most one zero coordinate and at least three distinct nonzero absolute magnitudes.

These are obstructions, not assertions that such a representation exists. Arbitrary positive formulas with at least three nonzero magnitudes, unrestricted rank, signed rank and border rank remain open.

## 1. Two magnitudes of equal size and an algebraic-integer product

The established zero-pole reduction gives 36 unit vectors in seven real dimensions, nonzero signed normalized defects \(\rho_i\), weights \(\alpha_i=(35+\rho_i^2)^{-1}\) summing to one, and the distinct-node kernel equation
\[
 K(c)=(63c^2+14c-7)/2=-\rho_i\rho_j.
\]
Suppose the two magnitudes occur eighteen times each. By the cited sign-balance theorem, each class has nine nodes of each sign. Choose the smaller squared defect \(t>0\) and let \(s>t\) be the larger squared defect. The mass equation reads
\[
 \frac{18}{35+t}+\frac{18}{35+s}=1,
 \qquad s=\frac{35-17t}{17+t}.
\]
Necessarily \(0<t<1<s<35/17\): if both were at least one or both at most one, the mass equation would fail strictly because the magnitudes are distinct.

Fix a same-sign cell of the smaller magnitude. Its nine unit vectors have off-diagonal inner products \(c_\pm=(-7\pm\sqrt D)/63\), where \(D=490-126t\). Let \(A\) be the simple adjacency matrix placing an edge at \(c_+\), and write \(e=\mathbf1\in\mathbb R^9\), \(J=ee^T\). The Gram matrix scaled by the positive \(c_+-c_-\) is
\[
 H=A-\lambda I-qJ,\qquad
 \lambda=-1/2-35/\sqrt D,\quad q=9/20-\lambda/10>0.
\]
It is positive semidefinite of rank at most seven. Since \(A-\lambda I=H+qJ\) is positive semidefinite of rank at most eight, \(\lambda\) is a least eigenvalue of the integral \(9\times9\) adjacency matrix, so an algebraic integer. The corresponding larger magnitude same-sign cell has the same construction with \(D'=490-126s>0\) and an algebraic-integer least eigenvalue \(\lambda'=-1/2-35/\sqrt{D'}\). Put
\[
 Z=(2\lambda+1)^2=\frac{350}{35-9t},
 \qquad Z'=(2\lambda'+1)^2=\frac{350}{35-9s}.
\]
Both are algebraic integers. Substituting \(t=(35Z-350)/(9Z)\) into the mass relation gives
\[
 Z'=\frac{94Z-175}{13Z-94},\qquad
 (13Z-94)(13Z'-94)=6561=3^8.
\]
In particular, in \(F=\mathbb Q(\lambda)\) the element
\[
 \eta=13Z-94=52\lambda^2+52\lambda-81
\]
is a nonzero algebraic integer. Its reciprocal multiple \(3^8/\eta=13Z'-94\) belongs to \(F\) by the displayed identity, and is also an algebraic integer because \(Z'\) is. Therefore if \(d=[F:\mathbb Q]\), multiplicativity of the field norm gives the necessary integer condition
\[
 \boxed{\left|\operatorname{Norm}_{F/\mathbb Q}(52\lambda^2+52\lambda-81)\right|=3^k
        \quad\text{for an integer }0\le k\le8d.}
\]
This use of the second magnitude is stronger than a field-square condition for the present split.

## 2. Degree at most four by a rank-drop polynomial

The smaller magnitude satisfies \(364<D<490\) and hence
\[
 -47/20<\lambda<-2.
\]
Indeed \(364>(700/37)^2\) and \(490<(70/3)^2\). The interval contains no integer, so the algebraic integer \(\lambda\) is irrational.

Let \(r\ge1\) be the least-eigenvalue multiplicity in \(A\). Its eigenspace is orthogonal to \(e\) because on any such eigenvector \(x\), positivity of \(H\) gives \(0\le x^THx=-q(e^Tx)^2\). The rational invariant subspace spanned by \(e,Ae,\ldots,A^8e\) is orthogonal to the entire least-eigenspace. Its rational characteristic polynomial cannot contain \(\lambda\) and hence cannot contain any algebraic conjugate of \(\lambda\). By symmetry and invariance, all conjugate eigenspaces are orthogonal to \(e\). They have equal multiplicity \(r\), so \(dr\le8\).

Let \(V\) be their invariant orthogonal complement, containing \(e\), of dimension \(n_0=9-dr\ge1\). Its characteristic polynomial \(P\) is monic integral by monic division of the full integral characteristic polynomial by the power of the minimal polynomial. Its eigenvalues do not include \(\lambda\).

If \(r\ge2\) then immediately \(d\le4\). To eliminate the larger possible algebraic degrees when \(r=1\), observe that \(A-\lambda I\) has rank eight. Since \(H\) has rank at most seven, the rank-one subtraction reduces rank by exactly one. The determinant lemma on the orthogonal complement of the least-eigenspace, where \(A-\lambda I\) is invertible, gives
\[
 q e^T(A|_V-\lambda I)^{-1}e=1.
\]
Here \(e\in V\), so we may evaluate the inverse on \(V\). By polynomial division, let \(B(X)\) be the matrix polynomial given by
\[
 P(A|_V)-P(X)I=(A|_V-XI)B(X).
\]
Its degree in \(X\) is \(n_0-1\) with leading coefficient \(I\), and \(P(A|_V)=0\) by Cayley–Hamilton. Thus
\[
 P(\lambda)+q e^TB(\lambda)e=0.
\]
The polynomial \(e^TB(X)e\) has rational coefficients (each \(e^T(A|_V)^je=e^TA^je\) is integral), and leading coefficient \(e^Te=9\). Consequently
\[
 P(X)+(9/20-X/10)e^TB(X)e
\]
is a nonzero rational polynomial of degree \(n_0\) with leading coefficient \(1-9/10=1/10\), annihilating \(\lambda\). Its minimal degree therefore satisfies \(d\le n_0=9-d\), or \(d\le4\).

All branches have now been reduced to degree two with \(r=1,2,3,4\), degree three with \(r=1,2\), and degree four with \(r=1,2\).

## 3. Exact finite coefficient bounds

Write the monic integral minimal polynomial of degree \(d\) in the form
\[
 f(X)=X^d-uX^{d-1}+vX^{d-2}-wX^{d-3}+j,
\]
where the cubic and quartic coefficients are included only for the respective degrees: \(f=X^2-uX+v\), \(X^3-uX^2+vX-w\), or \(X^4-uX^3+vX^2-wX+j\). Its distinct algebraic conjugates are all real since \(A\) is symmetric. Let \(S=u^2-2v\) be their sum of squares. The graph trace of squares is at most \(9\cdot8=72\); the residual eigenvalues have sum \(-ru\). Cauchy–Schwarz yields
\[
 n_0rS+r^2u^2\le72 n_0,\qquad u^2\le dS,\qquad S>0.
\]
In particular
\[
 |u|\le\lfloor\sqrt{72n_0}/r\rfloor,\qquad
 |v|\le\lfloor72(d-1)/(2r)\rfloor.
\]
The latter follows by bounding the absolute value of each pairwise product of conjugates by half the sum of its two squares. For the cubic, \(27w^2\le S^3\); for the quartic, \(27w^2\le16S^3\) and \(16|j|\le S^2\). The first and last of these are AM–GM bounds on products; the quartic triple-sum bound follows by bounding each of the four triple products by \((S/3)^{3/2}\).

Also \(H|_V\) is positive semidefinite, with trace
\[
 -ru-n_0\lambda-9q=-ru-81/20-(n_0-9/10)\lambda\ge0.
\]
Hence the rational upper bound \(\lambda\le (-ru-81/20)/(n_0-9/10)\) must be strictly greater than the known lower endpoint \(-47/20\). Equivalently,
\[
 470n_0-200ru>1233.
\]
These conservative bounds are all necessary. No graph sufficiency test is being assumed.

## 4. Integer norm sieve

For clarity, direct resultant expressions for the field norm in Section 1 are supplied. Reduce \(f(X)\) modulo \(X^2+X-81/52\). If its remainder is \(a+bX\), the norm equals \(52^d(a^2-ab-(81/52)b^2)\) because the two roots of that quadratic have sum -1 and product \(-81/52\), and the resultant is symmetric here (the degrees multiply to an even number). Clearing denominators yields:

- Degree two: set \(A_0=81+52v\), \(B_0=-(1+u)\). Then \(N=A_0^2-52A_0B_0-81\cdot52B_0^2\).
- Degree three: set \(A_0=-81(u+1)-52w\), \(B_0=133+52(u+v)\). Then \(N=52(A_0^2-A_0B_0)-81B_0^2\).
- Degree four: set \(A_0=81^2+81\cdot52(1+u+v)+52^2j\), \(B_0=-(52(1+u+v+w)+81(2+u))\). Then \(N=A_0^2-52A_0B_0-81\cdot52B_0^2\).

For every degree/multiplicity branch enumerate the bounded integer polynomial coefficients, keeping only \(N\in\{\pm3^k:0\le k\le8d\}\). The included Python verifier uses the exact completion of the square for the quartic step,
\[
 (A_0-26B_0)^2=4888B_0^2+N,
\]
which gives at most two integer \(A_0\) candidates per target norm. It then checks the implied integral \(j\) and its bound. For every surviving polynomial it independently recomputes the norm as the determinant of \(52X^2+52X-81I\), with \(X\) the companion matrix. A second verifier, in C++17, directly enumerates every bounded constant coefficient rather than solving this quadratic. Both give the following **complete list** of norm-pass polynomials (parameter \(b\) in the table is only an exponent, unrelated to the remainder notation):

| Minimal degree \(d\) | Multiplicity \(r\) | Norm-pass polynomial list \(X^{d-b}(X+1)^b\) | Count |
|---:|---:|---|---:|
| 2 | 1, 2, 3, or 4 | \(b=1,2\) | 2 for each |
| 3 | 1 or 2 | \(b=1,2,3\) | 3 for each |
| 4 | 1 | \(b=1,2,3,4\) | 4 |
| 4 | 2 | \(b=2,3,4\) | 3 |

For these rows \(N=(-81)^d\), as expected since the roots are 0 and -1. Every polynomial in the table is reducible over the rational numbers, and in fact every root lies outside \((-47/20,-2)\). Hence none can be the minimal polynomial of the required eigenvalue. This excludes the final 18+18 split.

## 5. Scope and original-defect corollary

The earlier one-zero sign-balance theorem restricted the exactly-two-magnitude branch to even complementary class sizes. The prior publications excluded each unordered split from (2,34) through (16,20). The present argument excludes (18,18), the final case. The earlier one-zero equal-weight obstruction already excludes a single nonzero magnitude.

To translate back to the original normalized flattening defect vector \(v_i\), the zero-pole reduction gives
\[
 \alpha_i=(1-v_i^2)/35=(1-z_i^2)/35,
 \qquad \rho_i=z_i/\sqrt{\alpha_i}.
\]
Thus \(\rho_i^2=35v_i^2/(1-v_i^2)\), a strictly increasing function of \(v_i^2\) for the permitted \(0\le v_i^2<1\). Its number of distinct nonzero absolute values is exactly that of the original defect. Combining the completed one-zero two-magnitude exclusion with the earlier zero-free at-least-three-magnitude theorem and the at-most-one-zero theorem proves the stated corollary.

The unrestricted positive rank-37 problem remains open. This is not a general lower bound of 38, a signed-rank result, or a priority claim.

## 6. Exact replay: Python (norm equation and independent companion determinant)

The following standalone verifier uses rational arithmetic and integer square roots. It generates every bounded norm candidate, independently checks the resultant value by determinant, and verifies that no polynomial can have the required irreducible least root.

```python
#!/usr/bin/env python3
"""Exact norm obstruction for the final 18+18 split.
Integer/rational arithmetic; no floating-point eigenvalue tests or external packages.
"""
from math import isqrt
from fractions import Fraction as F
from itertools import permutations

m=9
T=m*(m-1)
L=F(-47,20)
U=F(-2)

def trim(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a

def rem(a,b):
    a=trim(a);b=trim(b)
    while len(a)>=len(b):
        q=F(a[-1],b[-1]);k=len(a)-len(b)
        for j,x in enumerate(b):a[k+j]-=q*x
        a=trim(a)
    return a

def evalp(a,x):
    y=0
    for c in reversed(a):y=y*x+c
    return y

def sign(x):return (x>0)-(x<0)
def variations(seq):
    s=[a for a in seq if a]
    return sum(a!=b for a,b in zip(s,s[1:]))

def sturmseq(a):
    p=trim(a);q=[i*c for i,c in enumerate(p)][1:];out=[p,q]
    while True:
        t=[-x for x in rem(out[-2],out[-1])]
        if not t:break
        out.append(t)
    return out

def sturm_inf(seq,direction):
    return variations(sign(p[-1])*(direction**(len(p)-1)) for p in seq)

def sturm_at(seq,x):
    return variations(sign(evalp(p,x)) for p in seq)

def norm_alpha(coeff):
    # alpha=52 lambda^2+52 lambda-81. Exact resultant formulas obtained
    # from polynomial remainder mod x²+x−81/52.
    d=len(coeff)-1;u=-coeff[1];v=coeff[2]
    if d==2:
        A=81+52*v;B=-(1+u)
        return A*A-52*A*B-81*52*B*B
    w=-coeff[3]
    if d==3:
        A=-81*(u+1)-52*w;B=133+52*(u+v)
        return 52*(A*A-A*B)-81*B*B
    j=coeff[4]
    A=81**2+81*52*(1+u+v)+52**2*j
    B=-(52*(1+u+v+w)+81*(2+u))
    return A*A-52*A*B-81*52*B*B

def det_int(A):
    # Independent exact permutation determinant; only matrices ≤4×4.
    n=len(A);total=0
    for p in permutations(range(n)):
        c=1
        for i,j in enumerate(p):c*=A[i][j]
        if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2:c=-c
        total+=c
    return total

def norm_companion(coeff):
    n=len(coeff)-1
    X=[[0]*n for _ in range(n)]
    for i in range(n-1):X[i+1][i]=1
    for i in range(n):X[i][-1]=-coeff[n-i]
    A=[[52*sum(X[i][k]*X[k][j] for k in range(n))+52*X[i][j]-81*(i==j) for j in range(n)] for i in range(n)]
    return det_int(A)

def norm_records(d,r):
    n0=m-d*r
    # Both alpha and 3^8/alpha are integral in Q(lambda);
    # thus |Norm alpha|=3^k with 0<=k<=8d.
    powers={3**k for k in range(8*d+1)}
    target=sorted(powers|{-x for x in powers})
    max_u=isqrt(n0*T)//r
    # |v| <= (d-1)S/2 <= (d-1)T/(2r).
    max_v=(d-1)*T//(2*r)
    records=[]
    for u in range(-max_u,max_u+1):
        # PSD trace restriction: -ru-81/20-(n0-9/10)*lambda >= 0.
        U0=min(U,(-r*u-F(81,20))/(n0-F(9,10)))
        if U0<=L:continue
        for v in range(-max_v,max_v+1):
            S=u*u-2*v
            if S<=0 or d*S<u*u or n0*r*S+r*r*u*u>n0*T:continue
            if d==2:
                coeff=(1,-u,v);N=norm_alpha(coeff)
                if abs(N) in powers:records.append((coeff,N,U0,S))
            elif d==3:
                B=isqrt(S**3//27)
                for w in range(-B,B+1):
                    coeff=(1,-u,v,-w);N=norm_alpha(coeff)
                    if abs(N) in powers:records.append((coeff,N,U0,S))
            else:
                # w sums four triple products; each <= (S/3)^(3/2).
                # |j| <= S²/16 by AM-GM on the four squared roots.
                Bmax=isqrt(16*S**3//27);Jmax=S*S//16
                base=81**2+81*52*(1+u+v)
                for w in range(-Bmax,Bmax+1):
                    B=-(52*(1+u+v+w)+81*(2+u))
                    # Norm equation (A-26 B)^2=4888 B²+N.
                    for N in target:
                        disc=4888*B*B+N
                        if disc<0:continue
                        a=isqrt(disc)
                        if a*a!=disc:continue
                        for A in set((26*B+a,26*B-a)):
                            J=A-base
                            if J%52**2:continue
                            j=J//52**2
                            if not -Jmax<=j<=Jmax:continue
                            coeff=(1,-u,v,-w,j)
                            assert norm_alpha(coeff)==N
                            records.append((coeff,N,U0,S))
    out=sorted(set(records))
    for coeff,N,*_ in out:assert norm_companion(coeff)==N
    return out

def possible_roots(coeff,U0):
    # Minimal polynomial is irreducible in characteristic zero: roots distinct.
    # Reject non-squarefree polys exactly even before testing rational irreducibility.
    seq=sturmseq(list(reversed(coeff)))
    if len(seq[-1])!=1:
        return False,"repeated root"
    neg,pos=sturm_inf(seq,-1),sturm_inf(seq,1)
    if neg-pos!=len(coeff)-1:
        return False,"nonreal roots"
    # For an actual irrational root, rational interval endpoints cannot be roots.
    if evalp(list(reversed(coeff)),L)==0 or evalp(list(reversed(coeff)),U0)==0:
        return False,"rational interval endpoint root"
    Vl,Vu=sturm_at(seq,L),sturm_at(seq,U0)
    if neg!=Vl or Vl-Vu<1:
        return False,"least root outside interval"
    # Any monic integral polynomial having an integer root is reducible
    # when its degree >1. If a quartic with no integer root still survived,
    # a quadratic factor check would be required.
    return True,"preliminary"

counts={}
for d in (2,3,4):
    for r in range(1,8//d+1):
        records=norm_records(d,r)
        counts[d,r]=len(records)
        survivors=[]
        print("degree/multiplicity",d,r,"norm rows",len(records))
        for coeff,N,U0,S in records:
            ok,why=possible_roots(coeff,U0)
            if ok:
                integer_roots=[x for x in range(-isqrt(S),isqrt(S)+1)
                               if evalp(list(reversed(coeff)),x)==0]
                if integer_roots:
                    ok=False;why=f"integer roots {integer_roots}"
            print(" ",coeff,N,why)
            if ok:survivors.append(coeff)
        assert not survivors,(d,r,survivors)
assert counts=={(2,1):2,(2,2):2,(2,3):2,(2,4):2,(3,1):3,(3,2):3,(4,1):4,(4,2):3},counts
print("Surviving necessary patterns: 0")
```

Expected final output: `Surviving necessary patterns: 0`.

## 7. Independent direct replay: C++17

The following second verifier enumerates the bounded coefficients directly, including the quartic constant coefficient. It verifies the norm-pass counts and the form \(X^{d-b}(X+1)^b\) without using the square-equation optimization or a polynomial algebra library.

```cpp
// Independent direct integer enumeration of norm rows for the 18+18 split.
// C++17, no dependencies. All intermediate values fit signed 64-bit here.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <set>
#include <tuple>
#include <vector>
using I=std::int64_t;
I isqrt(I n){ I q=0; while((q+1)*(q+1)<=n) ++q; return q; }
I norm2(I u,I v){ I A=81+52*v,B=-(1+u);
 return A*A-52*A*B-81*52*B*B; }
I norm3(I u,I v,I w){ I A=-81*(u+1)-52*w,B=133+52*(u+v);
 return 52*(A*A-A*B)-81*B*B; }
I norm4(I u,I v,I w,I j){I A=81*81+81*52*(1+u+v)+52*52*j,B=-(52*(1+u+v+w)+81*(2+u));
 return A*A-52*A*B-81*52*B*B; }
bool power3(I n,int max_exp){
 if(n==0)return false; if(n<0)n=-n;
 int k=0;while(n%3==0){n/=3;++k;}
 return n==1&&k<=max_exp;
}
int main(){
 for(int d=2;d<=4;++d)for(int r=1;r<=8/d;++r){
  const I n0=9-d*r,U=isqrt(72*n0)/r,V=(d-1)*72/(2*r);
  std::vector<std::tuple<I,I,I,I,I>> out;
  for(I u=-U;u<=U;++u){
   // Residual Gram trace upper bound must be > -47/20.
   if(470*n0-200*r*u<=1233)continue;
   for(I v=-V;v<=V;++v){
    I S=u*u-2*v;
    if(S<=0||d*S<u*u||n0*r*S+r*r*u*u>72*n0)continue;
    if(d==2){I N=norm2(u,v);if(power3(N,8*d))out.emplace_back(u,v,0,0,N);continue;}
    I W=d==3?isqrt(S*S*S/27):isqrt(16*S*S*S/27);
    I J=d==4?S*S/16:0;
    for(I w=-W;w<=W;++w)for(I j=-J;j<=J;++j){
     I N=d==3?norm3(u,v,w):norm4(u,v,w,j);
     if(power3(N,8*d))out.emplace_back(u,v,w,j,N);
    }
   }
  }
  std::sort(out.begin(),out.end());
  const size_t expected=d==2?2:d==3?3:r==1?4:3;
  assert(out.size()==expected);
  std::cout<<"degree "<<d<<" r "<<r<<": "<<out.size()<<" norm rows\n";
  for(auto const& [u,v,w,j,N]:out){
    // Every permitted polynomial in fact factors as x^(d-b)(x+1)^b.
    bool matches=false;
    for(int b=1;b<=d;++b){
      const I c2=b*(b-1)/2,c3=b*(b-1)*(b-2)/6,c4=b*(b-1)*(b-2)*(b-3)/24;
      if(u==-b&&v==c2&&w==(d>=3?-c3:0)&&j==(d==4?c4:0))matches=true;
    }
    assert(matches);
    std::cout<<u<<" "<<v<<" "<<w<<" "<<j<<" "<<N<<"\n";
  }
 }
 std::cout<<"Direct enumeration: every norm row factors over integers; no survivor.\n";
}
```

Expected final output: `Direct enumeration: every norm row factors over integers; no survivor.`
