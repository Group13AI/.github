# Quantized separation of the three-leaf collapse divisors
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact necessary separation laws for unbounded integer solutions, without assuming polynomial parameterizations.

## Result
In the three-leaf n=2d+1 price-one pattern with remainders (0,0,R;0), 1≤R≤6, write t=d+1, M=t(2t−3), a,b for the zero-remainder leaf diagonals and e for the third diagonal. The exact divisor equations are
\[
 ab=M,\qquad K=4t-a-b,\qquad Ke=M+R,
\tag{1}
\]
and admissibility requires t−1<a,b,e<2t−2.

For any sequence of admissible integer solutions with t→∞, the following necessary conditions hold:
\[
 \liminf\frac{(a-b)^2}{t}\ge 40\sqrt2-56>0,
\qquad
 \liminf\frac{e-a}{t^{1/3}}\ge1,
\qquad
 \liminf\frac{e-b}{t^{1/3}}\ge1.
\tag{2}
\]
In fact every finite subsequential limit of the first ratio belongs to
\[
 \{24+H(4-2\sqrt2): H\in\mathbb Z,\ H\ge-20\},
\]
and every finite subsequential limit of either of the last two ratios belongs to \(\{m^{2/3}:m=1,2,\ldots\}\). These are restrictions on a potential infinite sequence, not an existence theorem or a finite upper bound. They are independent of the previous degree-two polynomial obstruction.

## 1. Separation of the zero-remainder diagonals
Put s=a+b and h=a−b. From (1),
\[
s^2=h^2+4M=8t^2-12t+h^2.
\]
The identity
\[
(4t-s)(t+s/4)=4t^2-s^2/4=2t^2+3t-h^2/4
\]
and Ke=M+R imply
\[
H:=4e-4t-s=\frac{-24t+4R+h^2}{4t-s}\in\mathbb Z.
\tag{3}
\]
Consider any subsequence on which h²/t has a finite limit L≥0. Then s/t→2√2. Since R is bounded, (3) converges to
\[
H\longrightarrow\frac{L-24}{4-2\sqrt2}.
\]
A convergent integer sequence is eventually constant; thus some integer H satisfies L=24+H(4−2√2). Nonnegativity gives H≥ceil(−24/(4−2√2))=−20. The smallest possible finite L is therefore 24−20(4−2√2)=40√2−56>0.

An infinite liminf trivially obeys the inequality; a finite liminf can be realized by a convergent subsequence. This proves the first separation law and its stronger quantization claim.

## 2. Separation of the final diagonal from either zero-remainder diagonal
By symmetry it suffices to compare e with a. Define
\[
 h=e-a,\quad j=b-K,\quad A=2t-a,\quad B=b-t.
\]
Admissibility gives A≥3, 0≤B<t. The equations (1) become
\[
 j=2B-A,\quad (j+3)t=AB,\quad hK-aj=R.
\tag{4}
\]
In particular j≥−3, and
\[
A(A+j)=2(j+3)t.
\tag{5}
\]
Since e≤2t−3, K=(M+R)/e>t. Then h=(R+aj)/K>−6 using j≥−3 and a<2t. Thus the ratio h/t^{1/3} cannot have a negative finite limit or tend to minus infinity.

Consider a subsequence with finite limit L of h/t^{1/3}. Necessarily L≥0, and e/t−a/t→0. Along any convergent subsequence of the bounded ratios a/t,b/t, write their limits as α,β in [1,2]. Equations (1) and e/t→α give
\[
 \alpha\beta=2,\qquad \alpha(4-\alpha-\beta)=2.
\]
Hence (α−2)²=0, so α=2, β=1. This unique possible pair proves convergence a/t→2,b/t→1, and K/t→1 along the original subsequence.

From (4) it follows that j/t^{1/3}→L/2. Equation (5), after division by t^{4/3}, gives A/t^{2/3}→√L. Indeed A is the positive root of the quadratic, and j/t^{2/3}→0. Now use the exact integer identity
\[
 h-2j=\frac{R-j(2A-j)}{K}\in\mathbb Z,
\tag{6}
\]
which follows from hK−aj=R and 2K−a=3A−2B=2A−j. Its right side converges to −L^{3/2}. Accordingly L^{3/2} must be a nonnegative integer.

It cannot be zero. If L=0, then (6) is eventually zero, giving R=j(2A−j). But (j+3)t=AB with B<t implies j+3<A (since A>0), so 2A−j>A+3>0. Therefore R>0 forces j≥1, and the bounded positive integer R forces A,j both bounded. Then B=(A+j)/2 is bounded, whereas (j+3)t=AB with j+3≥4 would force t bounded, contradiction.

Thus every finite limit L equals m^{2/3} for a positive integer m, necessarily L≥1. An infinite positive liminf also obeys the bound. This proves the second inequality in (2), and exchanging a,b proves the third.

In particular no unbounded family can keep |a−b| bounded, or have a−b=o(√t); nor can either e−a or e−b be bounded, or o(t^{1/3}). The final diagonal eventually exceeds both other diagonals on every unbounded admissible sequence.

## 3. Algebraic identity verification
The exact identities used above can be verified symbolically, independently of any limiting approximations. The known finite witness is also tested. This is a proof by deterministic algebra and integer-limit discreteness, not a fitted asymptotic simulation.

```python
import sympy as S
t,s,h,R=S.symbols("t s h R")
M=t*(2*t-3)
assert S.expand((4*t-s)*(t+s/4)-(4*t*t-s*s/4))==0
assert S.simplify(S.expand(4*(M+R-(4*t-s)*(t+s/4))).subs(s**2,h*h+4*M)
                  -(-24*t+4*R+h*h))==0
A,B,j=S.symbols("A B j")
a=2*t-A;b=t+B;K=4*t-a-b
assert S.expand((a*b-M)-((2*B-A+3)*t-A*B))==0
assert S.expand(b-K-(2*B-A))==0
assert S.expand((2*K-a)-(2*A-j)).subs(j,2*B-A)==0
assert S.expand(A*(A+j)-2*A*B).subs(j,2*B-A).expand()==0
assert S.ceiling(-24/(4-2*S.sqrt(2)))==-20
assert S.simplify(40*S.sqrt(2)-56)>0
# Known finite solution, with exact integer identities.
t=1416;a,b,e=1656,2419,2521;R=5
M=t*(2*t-3);K=4*t-a-b;h=e-a;j=b-K;A=2*t-a;B=b-t
assert a*b==M and K*e==M+R
assert (j+3)*t==A*B and A*(A+j)==2*(j+3)*t
assert (h-2*j)*K==R-j*(2*A-j)
assert (4*e-4*t-a-b)*K==-24*t+4*R+(a-b)**2
print("PASS exact separation identities and finite witness")
```

## RIP-13 continuation
Evidence gate: construct an unbounded admissible sequence satisfying the exact divisor identities and these quantized separation laws, or prove that the remaining allowed separation regimes cannot occur. Next executable action: eliminate h² between (3) and s²=h²+4M to obtain a Pell-type equation for fixed integer H; test whether its simultaneous square condition permits infinitely many admissible triples.

Can the fixed-H Pell-type equation forced by the zero-remainder separation identity coexist with the second exact square condition for infinitely many admissible triples?
