# Genus-one fixed slices force supercritical divisor separation
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact application of classical Siegel finiteness to the three-leaf dense-collapse divisor system. No unrestricted finiteness or external priority claim.

## Results
In the three-leaf n=2d+1 price-one pattern with remainders (0,0,R;0) and integer 1≤R≤6, put t=d+1 and M=t(2t−3). Let a,b be the zero-remainder diagonals and e the third diagonal. The exact equations are
\[
 ab=M,\qquad K=4t-a-b,\qquad Ke=M+R,
\tag{1}
\]
with t−1<a,b,e<2t−2. Define
\[
H=4e-4t-a-b,\qquad p_a=(e-a)-2(b-K),\qquad
p_b=(e-b)-2(a-K).
\]
For each fixed integer H and each fixed R, only finitely many admissible integer solutions exist. Likewise each fixed integer p_a (or p_b) and fixed R gives only finitely many. This is a qualitative finiteness theorem, not an explicit bound on the finite slices.

Consequently, along any unbounded sequence of admissible solutions in this remainder pattern,
\[
\frac{(a-b)^2}{t}\to+\infty,\qquad
\frac{e-a}{t^{1/3}}\to+\infty,\qquad
\frac{e-b}{t^{1/3}}\to+\infty.
\tag{2}
\]
This strictly strengthens the earlier finite-cluster separation laws. The proof uses genus-one integral point finiteness, not simulations. It does not rule out sequences for which all the slice parameters grow; hence the unrestricted infinite-family question remains open.

## 1. Fixed-H reduction to a squarefree quartic
Let s=a+b and h=a−b. Then the previous exact identities yield
\[
s^2=8t^2-12t+h^2,\qquad H(4t-s)=-24t+4R+h^2.
\tag{3}
\]
For H≠0, substitute Hs=(4H+24)t−h²−4R into the first equation. This gives a quadratic equation A t²+B t+C=0 with
\[
\begin{aligned}
 A&=8(H^2+24H+72),\\
 B&=-4(-3H^2+8HR+2Hh^2+48R+12h^2),\\
 C&=(h^2+4R)^2-H^2h^2.
\end{aligned}
\]
Its discriminant satisfies
\[
 B^2-4AC=16H^2 F_{H,R}(h),
\]
where
\[
F_{H,R}(h)=2h^4+(2H^2+36H+16R+72)h^2+
9H^2-48HR+32R^2-288R.
\tag{4}
\]
As t is integral, (2At+B)²=B²−4AC, so the rational number (2At+B)/(4H) has integral square F_{H,R}(h). A rational square root of an integer must be an integer; thus there is an integral point (h,Y) on Y²=F_{H,R}(h).

When H=0, (3) instead directly gives t=(h²+4R)/24. Substitution shows F_{0,R}(h)=144s², yielding the same quartic with Y=12s integral.

Its quartic discriminant is
\[
512(H^2+24H+72)^2(H^2+12H+16R+18)^2
 (9H^2-48HR+32R^2-288R).
\tag{5}
\]
All factors are nonzero for every integer H and R in 1,...,6. Indeed H²+24H+72=(H+12)²−72 has no integer root. The second factor is (H+6)²+16R−18, positive if R≥2 and never zero if R=1. Finally the discriminant in H of the last factor is 576·2R(R+9). The six values of 2R(R+9) are 20,44,72,104,140,180, none a square. Thus the quadratic has no rational root.

A squarefree quartic in one variable defines a smooth absolutely irreducible affine curve Y²=F(h) whose smooth projective model has genus one: its degree-two map to the h-line branches at four simple roots, and is unramified at infinity. By the classical theorem of Siegel on integral points (reference below), there are finitely many integral (h,Y) for fixed H,R. For H≠0 each h gives at most two choices of t because A≠0; for H=0 t is uniquely determined. The identities then give only finitely many s,a,b,e,K. This proves the first fixed-slice finiteness theorem.

## 2. Fixed-p reduction to another squarefree quartic
It suffices by symmetry to use p=p_a. Put
\[
j=b-K,\quad A=2t-a,\quad B=b-t,\quad h=e-a.
\]
Here the letter A is a small deficit variable, unrelated to the earlier quadratic coefficient. The exact equations from (1) are
\[
 j=2B-A,\qquad A(A+j)=2(j+3)t,\qquad
 pK=R-j(2A-j),\qquad p=h-2j.
\tag{6}
\]
Admissibility implies A≥3, 0≤B<t, j≥−3 and 2A−j>A+3>0.

If p=0, the third equation gives R=j(2A−j). Therefore j≥1 and A,j bounded in terms of R, so B=(A+j)/2 and t=AB/(j+3) are bounded. This slice is finite by elementary algebra.

For p≠0 use K=t+(A−j)/2. Multiply the third equation in (6) by two, then by j+3, and substitute for 2(j+3)t from the second equation. This yields
\[
 p A^2+G_p(j)A-(j+3)(2R+pj+2j^2)=0,
\quad G_p(j)=4j^2+(2p+12)j+3p.
\]
Consequently the integral quantity Y=2pA+G_p(j) satisfies
\[
Y^2=D_{p,R}(j):=G_p(j)^2+4p(j+3)(2R+pj+2j^2).
\tag{7}
\]
The quartic has leading coefficient 16. Its discriminant is 4096 p³ times a degree-seven polynomial Q_R(p). The following table gives the coefficients of its primitive part in descending order, calculated symbolically and checked in the reference replay.

| R | Primitive coefficient vector |
|---|---|
|1| 288, 912, −16667, 29664, 761760, 55296, −9400320, −15482880 |
|2| 288, 528, −20651, −4464, 1167840, −107136, −26155008, −35278848 |
|3| 32, 16, −2723, −4032, 179424, 62208, −5806080, −6635520 |
|4| 288, −240, −28235, −65808, 2102688, 2263680, −89856000, −89137152 |
|5| 288, −624, −31835, −93024, 2631456, 5211648, −141281280, −123863040 |
|6| 32, −112, −3923, −13104, 355680, 1067904, −23224320, −18247680 |

No polynomial in the table has an integer root. For completeness, the elementary integer root theorem restricts every possible root to a positive or negative divisor of the nonzero constant coefficient. Enumerating these divisors gives respectively 240,208,150,224,288,260 positive divisors, and the smallest absolute evaluations across both signs are 55495,4923936,578016,841739,19936331,5679539. These are exact finite integer checks, not numerical root approximations. Therefore for each nonzero integer p the quartic (7) is squarefree.

As above it defines a genus-one curve, so Siegel yields finitely many integral (j,Y) for fixed p,R. Each j permits at most two choices of A from its quadratic. When j≠−3, t is determined by (6). If j=−3, then AB=(j+3)t=0, B=0 and A=3. The third equation of (6) becomes p(t+3)=R+27, determining t since p≠0. Thus there are finitely many admissible integer solutions for fixed p,R, including the exceptional recovery case.

## 3. Supercritical separation follows
Since K=(M+R)/e>t, equation (3) gives H>−24. Along an unbounded sequence of admissible solutions, H must tend to positive infinity, because any bounded interval of H contains finitely many integers and each of their slices is finite (R also takes only six values). Rearranging (3),
\[
 (a-b)^2/t=24+H K/t-4R/t\to+\infty.
\]
This proves the first limit of (2).

To prove the second, recall h=e−a>−6 from hK=R+aj, j≥−3, a<2t and K>t. If h/t^{1/3} did not tend to +∞ along an unbounded sequence, it would have a subsequence converging to a finite L≥0. The exact separation argument can be recalled briefly: e/t−a/t→0, and (1) implies a/t→2, b/t→1, K/t→1. Equation (6) and hK-aj=R give j/t^{1/3}→L/2 and A/t^{2/3}→√L. Consequently
\[
 p=(R-j(2A-j))/K\to-L^{3/2}.
\]
An integral convergent sequence p must eventually be constant. That would produce infinitely many solutions in a fixed p,R slice (select a fixed R from the finite set), contradicting Section 2. Thus the second limit holds; interchange a,b to prove the third.

These results force any surviving infinite family away from both previously quantized separation regimes. They may guide future integer searches; they do not supply a uniform bound across all H,p.

## 4. Exact reference replay
Requires SymPy only for polynomial algebra; the integer root check independently enumerates divisors and uses Horner evaluation. The finiteness implication itself uses the cited theorem.

```python
import sympy as S
from math import isqrt
H,R,h,t,p,j,A=S.symbols("H R h t p j A")
P=S.expand(((4*H+24)*t-h*h-4*R)**2
           -H*H*(8*t*t-12*t+h*h))
a,b,c=[P.coeff(t,i) for i in (2,1,0)]
F=2*h**4+(2*H**2+36*H+16*R+72)*h*h+9*H**2-48*H*R+32*R**2-288*R
assert S.expand(b*b-4*a*c-16*H*H*F)==0
assert S.expand(F.subs(H,0)-144*(8*((h*h+4*R)/24)**2
                            -12*((h*h+4*R)/24)+h*h))==0
disc=512*(H**2+24*H+72)**2*(H**2+12*H+16*R+18)**2*(9*H**2-48*H*R+32*R**2-288*R)
assert S.expand(S.discriminant(F,h)-disc)==0
assert all(isqrt(2*r*(r+9))**2!=2*r*(r+9) for r in range(1,7))
G=4*j*j+(2*p+12)*j+3*p
# Verify elimination before using the discriminant:
eq1=2*(j+3)*t-A*(A+j)
eq2=2*p*t+(p+4*j)*A-(2*R+p*j+2*j*j)
assert S.expand((j+3)*eq2-p*eq1-
    (p*A*A+G*A-(j+3)*(2*R+p*j+2*j*j)))==0
D=S.expand(G*G+4*p*(j+3)*(2*R+p*j+2*j*j))
Q=S.cancel(S.discriminant(D,j)/(4096*p**3))
assert S.Poly(Q,p,R).total_degree()>=7
expected=[(240,55495),(208,4923936),(150,578016),
          (224,841739),(288,19936331),(260,5679539)]
for r in range(1,7):
    poly=S.Poly(Q.subs(R,r),p).primitive()[1]
    coeff=list(map(int,poly.all_coeffs()))
    N=abs(coeff[-1]);assert N>0 and poly.degree()==7
    ds=set()
    for v in range(1,isqrt(N)+1):
        if N%v==0:ds.update([v,N//v])
    def ev(x):
        ans=0
        for k in coeff:ans=ans*x+k
        return ans
    m=min(abs(ev(x)) for v in ds for x in (v,-v))
    assert (len(ds),m)==expected[r-1] and m>0
    print(r,coeff,len(ds),m)
# Finite witnessed solution is compatible with both genus-one equations.
T=1416;aa,bb,ee=1656,2419,2521;rr=5
kk=4*T-aa-bb;hh=aa-bb;HH=4*ee-4*T-aa-bb
jj=bb-kk;AA=2*T-aa;pp=ee-aa-2*jj
assert aa*bb==T*(2*T-3) and kk*ee==T*(2*T-3)+rr
ff=int(F.subs({H:HH,R:rr,h:hh}))
dd=int(D.subs({p:pp,R:rr,j:jj}))
assert ff>=0 and isqrt(ff)**2==ff
assert dd==(2*pp*AA+int(G.subs({p:pp,j:jj})))**2
print("PASS quartic eliminations, squarefreeness, all integer-root tests")
```

**Classical reference:** K. Mahler, “A remark on Siegel's theorem on algebraic curves,” *Mathematika* 2(2) (1955), 116–127, Theorem 1, [DOI 10.1112/S0025579300000759](https://doi.org/10.1112/S0025579300000759). We use only the standard qualitative consequence that a positive-genus affine curve over Q has finitely many integral points. The elimination, nonsingularity checks, exact root census and consequences above are the scoped contribution of this note.

## RIP-13 continuation
Evidence gate: derive an admissible unbounded solution family with growing slice parameters, or a uniform relation that forces at least one slice parameter to remain bounded or otherwise excludes the remaining regime. Next executable action: investigate coupling between H,p_a,p_b, using their linear definitions together with (1) to bound feasible growth and congruence patterns.

Can the coupled exact relations among H, p_a and p_b force a uniform obstruction to their simultaneous divergence in an admissible three-leaf collapse family?
