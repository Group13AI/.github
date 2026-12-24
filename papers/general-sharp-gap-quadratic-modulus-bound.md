# A quadratic necessary modulus bound for every sharp-support cyclic gap

**Group 13 collective research credit · Working paper · December 24, 2026.** Elementary lower bound extending the primitive-witness result to arbitrary multiplicities and integer optima. No optimality or external priority claim.

## Theorem

Let X be a balanced multiset modulo m with exactly s≥4 distinct nonzero support residues. Suppose it attains the sharp support gap
\[
\lfloor L(X)\rfloor-I(X)=s-3,
\]
where I is the integer zero-sum partition optimum and L the real primitive-zero-sum configuration LP optimum. Then
\[
m\ge \frac{(s-1)(s-2)}4,
\]
with the right-hand side rounded up if necessary.

Equivalently, a gap of size g on the minimum possible support size s=g+3 requires
\[
m\ge \left\lceil\frac{(g+2)(g+1)}4\right\rceil.
\]
This applies even when the original target is not primitive and has arbitrarily large multiplicities. The stronger primitive-witness bound m≥s²−O(s^{3/2}) from the companion paper remains valid for primitive sharp targets. Neither bound is claimed optimal.

## 1. The sharp fractional residual

Extract zero singletons, distinct opposite pairs, and all integer copies of the nonzero self-inverse pair in even modulus. These extractions preserve both optima additively, as established by the exact exchange arguments in the preceding cyclic-modulus papers. The resulting balanced multiset has no zero, no ordinary inverse pair, and at most one nonzero self-inverse residue.

Its support cannot have fewer than s distinct residues: the complementary fractional-pigeonhole theorem gives gap at most max(0,s'−3) on s' support, whereas the gap is still s−3≥1. Thus the reduced target has exactly s distinct residues. Replace X by this reduced target for the rest of the proof.

Choose a rational optimal LP vertex; it has at most s positive atom columns. The stronger rounding bound says a rational optimum with k fractional positive coefficients has gap at most max(0,k−3). Sharpness forces k=s. Hence all s positive atom columns are fractional, though they may have integer parts.

Let the used atoms be A_1,...,A_s, their fractional parts f_i∈(0,1), and put
\[
G=\sum_A\lfloor z_A\rfloor,\qquad
f=\sum_i f_i,\qquad
R=\sum_i f_i A_i,\qquad
\alpha_i=1-f_i.
\]
The rounded-down part is an integer partition of X−R into G atoms. The residual R is nonnegative, integer, balanced and nonempty. It has support size s: the s positive columns of an LP vertex are linearly independent in the s-dimensional support coordinates, so each row is nonzero in at least one of them; every fractional part is positive.

Moreover L(R)=f: the residual fractional coefficients give value f, and a strictly better solution could be added to the rounded-down atom contributions to improve the original LP, impossible.

Rounding gives I(X)≥G+I(R) and floor L(X)=G+floor f. Hence
\[
\lfloor f\rfloor-I(R)\ge s-3.
\]
The general support upper bound applied to R shows equality holds. Its complement R'=∑α_iA_i=∑A_i−R is also integer, balanced, nonnegative and nonempty. An optimal dual tight on all used columns gives y·R'=s−f≥1, so f≤s−1.

Combining floor f≤s−1 with sharp residual gap yields I(R)≤2. There are precisely two cases:
- R is primitive, I(R)=1 and f≥s−2;
- I(R)=2, necessarily f=s−1 exactly, so ∑α_i=1.

## 2. The two-group residual case

Suppose I(R)=2, f=s−1. No two distinct positive atom columns can fit together under R. Otherwise if A_i+A_j≤R for i≠j, their removal leaves a nonnegative integer balanced remainder. This remainder is nonempty because its tight dual cost is f−2=s−3>0. Partitioning the remainder would produce at least three groups in R, contradiction.

Consequently for any i≠j there is a residue coordinate r with
\[
(A_i)_r+(A_j)_r>R_r.
\]
The integer difference is at least one. Since R_r≥f_i(A_i)_r+f_j(A_j)_r, we obtain
\[
1\le (A_i)_r+(A_j)_r-R_r
\le\alpha_i(A_i)_r+\alpha_j(A_j)_r
\le\alpha_i|A_i|+\alpha_j|A_j|.
\]
Here |A_i| is the total number of entries of that atom.

It follows that at most one index i has α_i|A_i|<1/2, because any two such indices would contradict the pair inequality. Choose any s−1 indices J satisfying α_i|A_i|≥1/2; all deficits are positive. Then
\[
\begin{aligned}
|R|&=\sum_i f_i|A_i|\\
&\ge\frac12\sum_{i\in J}\frac{1-\alpha_i}{\alpha_i}\\
&\ge\frac12\left(\frac{(s-1)^2}{\sum_{i\in J}\alpha_i}-(s-1)\right)\\
&\ge\frac{(s-1)(s-2)}2,
\end{aligned}
\]
using Cauchy's inequality and ∑α_i=1.

R partitions into exactly two primitive balanced multisets. Each atom modulo m has length at most m by distinct partial sums, so |R|≤2m. Hence
\[
m\ge\frac{(s-1)(s-2)}4.
\]

## 3. The primitive residual case

Suppose I(R)=1. The preceding primitive-sharp-witness paper gives the asymptotic stronger lower bound m≥s²−O(s^{3/2}). We include a short elementary bound sufficient for the present uniform theorem.

No fractionally used atom A_i fits under R. If one did, primitivity would force A_i=R. But that atom has tight dual price one, whereas y·R=f≥s−2≥2, contradiction. Therefore choose a witness coordinate r_i with (A_i)_{r_i}>R_{r_i}. As R contains the fraction f_i of A_i, integer excess at this coordinate gives
\[
(A_i)_{r_i}\ge1/\alpha_i,
\qquad R_{r_i}\ge1/\alpha_i-1.
\]

Here ∑α_i=s−f≤2. At most three deficits exceed 1/2. For indices with α_i≤1/2 their chosen witness coordinates are distinct: if two columns both exceed the same R_r, their coefficient sum f_i+f_j≥1 implies
\[
R_r\ge f_i(A_i)_r+f_j(A_j)_r>R_r,
\]
contradiction. Hence at least s−3 indices have distinct witnesses and their deficit sum is at most two. Cauchy's inequality gives
\[
|R|\ge\frac{(s-3)^2}{2}-(s-3).
\]
For s≥11, this is at least (s−1)(s−2)/4, as their difference is (s²−13s+28)/4≥0.

For 4≤s≤13, there is a simpler length bound. The reduced support has no ordinary opposite pairs and at most one nonzero self-inverse residue h. All usable atoms have length at least three except the pair {h,h}, whose LP coefficient is at most one half. Since L(R)=f≥s−2,
\[
|R|\ge3L(R)-1/2\ge3(s-2)-1/2,
\]
so integer length gives |R|≥3s−6. For 4≤s≤13 this is at least (s−1)(s−2)/4, since the difference is (s−2)(13−s)/4≥0.

The two ranges cover every s≥4. Because R is primitive its length is at most m, yielding the same asserted modulus bound.

## 4. Scope and exact arithmetic

The two-group case is the new ingredient allowing a uniform quadratic necessary modulus bound without assuming the original target or even its fractional residual is primitive. The primitive residual additionally has a stronger leading coefficient-one bound from the deficit-covering theorem. The quadratic lower bound is much smaller than the superexponential sufficient modulus in the current explicit sharp-support family; it does not settle the optimal modulus growth.

The following standalone arithmetic check independently verifies the finite transition between the two elementary primitive-residual estimates and the desired bound, using rational numbers only. The general algebraic inequalities above already prove the all-parameter result.

```python
from fractions import Fraction as F
for s in range(4,101):
    target=F((s-1)*(s-2),4)
    low1=3*s-6
    low2=F((s-3)**2,2)-(s-3)
    assert max(low1,low2)>=target
    if s<=13:assert low1-target==F((s-2)*(13-s),4)>=0
    if s>=11:assert low2-target==F(s*s-13*s+28,4)>=0
    two_group=F((s-1)*(s-2),2)/2
    assert two_group==target
print("97 exact arithmetic checks passed")
```
