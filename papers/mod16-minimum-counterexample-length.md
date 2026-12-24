# Six is the minimum configuration-LP floor-gap length in modulus 16

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural theorem. No claim of external priority.

## Statement

For every cyclic group \(\mathbb Z/m\mathbb Z\), \(m\ge2\), and every balanced multiset \(X\) of at most five residues, the maximum integer zero-sum partition count \(I(X)\) equals the floor of its primitive-zero-sum configuration LP optimum \(L(X)\). For modulus 16 this length threshold is sharp: \(X=\{2,2,3,7,8,10\}\) has \(I(X)=1\) and \(L(X)=2\). Hence the smallest floor-gap counterexample length in modulus 16 is exactly six. No computation or assumption about larger moduli is needed for this lower bound.

Here an atom is a nonempty zero-sum multiset with no proper nonempty zero-sum submultiset; the LP is \(\max\sum_A z_A\) subject to nonnegative real coefficients and \(\sum_Az_A A=X\), with multiset addition interpreted coordinatewise. The integer optimum uses nonnegative integral coefficients. Every nonempty balanced multiset can be partitioned into atoms by successively removing an inclusion-minimal nonempty zero-sum submultiset. The atom list is finite: distinct successive prefix sums of any ordering of an atom, before its final sum, show its length is at most \(m\).

## Exact extraction of easy groups

Every zero residue is necessarily a singleton atom, so removing all zero residues subtracts the same integer from both optima.

Let \(P=\{r,-r\}\) for nonzero \(r\ne-r\). In an optimal integer atom partition maximizing the count of \(P\), suppose this count is below \(\min(x_r,x_{-r})\). There must be atoms other than \(P\) containing \(r\) and \(-r\) respectively. They are distinct, since an atom containing both is necessarily \(P\). Replace those two atoms by \(P\) and an atom partition of the balanced remainder of their union. The remainder is nonempty since neither atom is a singleton. This creates at least two groups, with strictly more copies of \(P\), contradicting the optimum choice.

The LP analogue maximizes the coefficient of \(P\) among optimal solutions, which exist because the feasible region is nonempty and compact (each atom has positive length, so each coefficient is at most the total multiset length). If the coefficient is below \(\min(x_r,x_{-r})\), choose positive coefficients on atoms \(A,B\ne P\) containing the two respective residues. Replace \(\delta\) of each by \(\delta\) of \(P\) and \(\delta\) of each atom in a fixed partition of \(A+B-P\), with \(\delta>0\) no larger than the two original coefficients. This maintains all coordinate constraints, cannot decrease the objective, and increases the coefficient of \(P\), a contradiction.

Consequently removing all \(\min(x_r,x_{-r})\) inverse pairs subtracts exactly that count from both optima. Indeed an optimal solution containing that many pairs restricts to a feasible residual solution; conversely any residual solution extends by the removed pairs. Repeat over all inverse pairs of distinct nonzero residues.

In an even cyclic group let \(h=m/2\) be its unique nonzero self-inverse residue, and \(P_h=\{h,h\}\). An integer optimum maximizing the count of \(P_h\) has exactly \(\lfloor x_h/2\rfloor\) copies by the same exchange: if fewer, there are at least two remaining copies of \(h\), in distinct atoms other than \(P_h\), and those atoms can be replaced by \(P_h\) plus a partition of their nonempty balanced remainder.

The LP may use half-integral pair coefficients. Among optimal LP solutions maximizing the coefficient of \(P_h\), if it is below \(x_h/2\), there is an atom \(A\ne P_h\) with positive coefficient containing exactly one \(h\). Remove \(2\delta\) of \(A\) and add \(\delta\) of \(P_h\) and \(\delta\) of each atom in a partition of the nonempty balanced multiset \(2A-P_h\). Choosing \(0<2\delta\le z_A\) preserves feasibility, cannot decrease the LP objective, and increases the pair coefficient. Thus an optimal LP uses \(x_h/2\) copies. Removing the integer count \(\lfloor x_h/2\rfloor\) from this optimum is feasible and establishes additive equality for this extraction as well.

After these extractions, the balanced remainder \(Y\) has neither zero residues nor ordinary inverse pairs, and contains at most one copy of \(h\) when \(m\) is even. Its length \(n\) is at most the original length. If \(k\) groups were extracted, then \(I(X)=k+I(Y)\) and \(L(X)=k+L(Y)\).

## Length bound for the remainder

No positive LP coefficient can occur on an atom using a residue absent from \(Y\), by the coordinate constraints and nonnegativity. Let \(p\) denote the LP coefficient of \(P_h\), or zero if \(h\) is absent or the group is odd. All used atoms other than \(P_h\) have length at least three. Summing the coordinate constraints gives

\[
n\ge 2p+3(L-p)=3L-p,
\]

where \(L\) denotes the objective of any feasible LP solution. Since the remaining multiset has at most one \(h\), \(p\le1/2\). Therefore for \(n\le5\),

\[
L(Y)\le (n+1/2)/3\le 11/6<2.
\]

When no self-inverse residue remains, the stronger upper bound is \(n/3\). If \(Y\) is empty its optima both vanish. Otherwise a balanced \(Y\) has an integer atom partition, so \(1\le I(Y)\le L(Y)<2\), proving \(I(Y)=\lfloor L(Y)\rfloor=1\). Exact extraction gives the theorem for the original multiset.

More generally this argument gives a length-dependent LP upper bound on every opposite-free reduced cyclic multiset, not merely those of length at most five.

## Sharpness at six in modulus 16

Let \(X=\{2,2,3,7,8,10\}\). Its ordinary sum is 32. A proper nonempty zero-sum submultiset must have ordinary sum 16. The subset sums of \(\{2,2,3,7\}\) are \(\{0,2,3,4,5,7,9,10,11,12,14\}\): they contain neither 8 nor 6. A subset containing neither 8 nor 10 has sum at most 14, while one containing both has sum at least 18. No subset therefore has sum 16; \(X\) is an atom and \(I(X)=1\).

The four atoms
\[
\{8,8\},\quad \{3,3,10\},\quad \{2,7,7\},\quad \{2,2,2,10\}
\]
each sum to 16. Half of each reproduces \(X\) and yields LP value 2. Every used atom has ordinary sum at least 16, so residue-weighted summation of the LP constraints gives \(L(X)\le 32/16=2\). Thus \(L(X)=2\).

The universal five-entry theorem and this exact witness together prove minimum length six for modulus 16. This does not assert that every modulus has a six-entry counterexample, nor classify all such configurations.

## Reproduction

The structural length bound above is a complete mathematical proof; no finite enumeration is needed for that part. For the six-entry witness, the following standalone Python check uses exact integer and rational arithmetic.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
X=(2,2,3,7,8,10)
assert sum(X)==32
assert all(sum(s)%16 for k in range(1,6) for s in combinations(X,k))
A=[(8,8),(3,3,10),(2,7,7),(2,2,2,10)]
x=Counter()
for a in A:
    assert sum(a)==16 and all(0<r<16 for r in a)
    for r in a:x[r]+=F(1,2)
assert x==Counter(X)
assert len(A)*F(1,2)==F(sum(X),16)==2
print("minimum mod16 floor-gap counterexample length = 6")
```
