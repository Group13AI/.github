# Pair-witness star counting sharpens the quadratic modulus lower bound

**Group 13 collective research credit · Working paper · December 24, 2026.** Elementary growing-support lower bound for arbitrary sharp-gap cyclic targets. No optimality or external priority claim.

## Theorem

Suppose a balanced multiset modulo m on s≥16 distinct nonzero support residues attains the sharp support gap
\[
\lfloor L(X)\rfloor-I(X)=s-3.
\]
Then necessarily
\[
m\ge \frac{s^2-5s^{3/2}-s}{2}.
\]
In particular every sequence of sharp-support gap witnesses with s→∞ requires
\[
m\ge(\tfrac12-o(1))s^2.
\]

This improves the previous general sharp-support lower bound (s−1)(s−2)/4 by a factor approaching two. The separate primitive-sharp theorem gives a still stronger leading coefficient one for primitive targets. The present theorem applies irrespective of original multiplicities and integer optimum. It is a necessary modulus bound, not an optimality assertion for the explicit superexponential-modulus constructions.

## 1. Sharp fractional residual

Extract zeros and opposite pairs (and the integer part of the self-inverse pair if present), preserving both optima additively. The reduced support still has s residues, since a reduction to fewer would contradict the universal gap upper bound max(0,s−3).

Choose a rational optimal LP vertex. At most s atom columns have positive coefficients. The fractional-complement pigeonhole bound says an optimum with k fractional positive coefficients has gap at most max(0,k−3). Thus sharpness requires exactly s fractional columns A_i, with nonzero fractional parts f_i∈(0,1). Define
\[
\alpha_i=1-f_i,\qquad f=\sum_i f_i,
\qquad R=\sum_i f_iA_i.
\]
R is an integer nonnegative balanced multiset, obtained by removing the rounded-down integer atom groups. The residual has s support residues because the s used vertex columns are independent and therefore have no all-zero row, and their fractional multipliers are all positive.

The residual LP optimum is exactly f: any higher value for R would improve the original solution after extending by the extracted integer groups. The complement ∑α_i A_i is nonempty integer balanced. An optimal dual tight on the used atoms gives s−f≥1. From the sharp original gap and rounding, floor(f)−I(R)≥s−3, and the support upper bound gives equality. In particular I(R)≤2.

If R is primitive, the preceding primitive sharp-witness lower bound gives
\[
m\ge |R|\ge s^2-4s^{3/2}-s.
\]
For s≥16 this is at least the new claimed general lower bound (the difference is s(s−3√s−1)/2≥0).

It remains to analyze I(R)=2. Then f=s−1 exactly, so
\[
\sum_i\alpha_i=1.
\]

## 2. Pair witnesses for the two-group case

No two distinct used atom columns A_i,A_j can both fit under R. If their sum were coordinatewise at most R, subtracting them would leave a balanced nonnegative integer remainder. This remainder is nonempty because it has dual cost f−2=s−3>0. Partitioning it gives at least three integer groups in R, contradicting I(R)=2.

Hence every pair of distinct indices i,j has some witness coordinate r satisfying
\[
(A_i)_r+(A_j)_r>R_r.
\]
Using the nonnegative fractional cover of R and integer excess,
\[
1\le(A_i)_r+(A_j)_r-R_r
\le\alpha_i(A_i)_r+\alpha_j(A_j)_r.
\]
Write M_i=α_i|A_i|, where |A_i| is atom length. Our goal is to show that M_i is close to one for almost all indices, which strengthens the earlier simple pair estimate M_i+M_j≥1.

## 3. Witness graphs are stars on small-deficit indices

Fix 0<δ<1. Let U be the set of **low-small indices**, those with
\[
\alpha_i\le1/4,\qquad M_i<1-\delta.
\]
Write k=|U|. Consider any coordinate r of the support, so R_r>0, and define u_i=(A_i)_r/R_r for i∈U. Since f_i=1−α_i≥3/4 and the LP cover is nonnegative,
\[
\sum_{i\in U} u_i\le4/3.
\]
Form a simple graph on U, connecting i,j when r witnesses the pair, that is, u_i+u_j>1.

This graph has no two disjoint edges, which would require four values of total greater than two. It also has no triangle, which would give three pair sums greater than one and hence a total of three values greater than 3/2. Both contradict the 4/3 bound. A nonempty simple graph with no two disjoint edges and no triangle is a star: if there are at least two edges, they meet at a vertex v; every further edge must meet both, and an edge not through v would complete a triangle. A single edge is also a star with either endpoint as center.

Thus every coordinate's witness graph on U is either empty or a star.

## 4. Counting the leaves

Every pair of distinct indices in U has at least one witness coordinate. Choose exactly one for every such pair. At each coordinate, its assigned edges form a subgraph of a star. Choose a center and call the other endpoint of each assigned edge its leaf. A given index can be the leaf of at most one assigned edge at a fixed coordinate.

For a witnessed pair i,j in U, the excess inequality gives
\[
\alpha_i(A_i)_r+\alpha_j(A_j)_r\ge1.
\]
Since the partner's total M_j<1−δ, we have α_i(A_i)_r>δ; similarly α_j(A_j)_r>δ. Thus at any coordinate where a low-small index participates in an assigned edge, it spends more than δ of its total weighted atom mass M_i. Each such index has M_i<1, so it can participate at fewer than 1/δ such distinct coordinates.

In particular each low-small index can serve as a leaf at fewer than 1/δ distinct coordinates, and at most once per coordinate. Counting all assigned edges by their leaves therefore yields, for k>0,
\[
\binom{k}{2}\le k/\delta,
\qquad k\le2/\delta+1.
\]
For k=0 the same final bound is automatic.

There are at most three indices with α_i>1/4 because the deficits sum to one. All remaining indices outside U have M_i≥1−δ. We conclude that at least
\[
l\ge s-2/\delta-4
\]
indices satisfy M_i≥1−δ.

## 5. Residual length and modulus bound

Let J be the set of these high weighted-mass indices, l=|J|. Since ∑α_i=1, Cauchy's inequality gives
\[
\begin{aligned}
|R|&=\sum_i f_i|A_i|=\sum_i(1/\alpha_i-1)M_i\\
&\ge(1-\delta)\sum_{i\in J}(1/\alpha_i-1)\\
&\ge(1-\delta)\left(\frac{l^2}{\sum_{i\in J}\alpha_i}-l\right)\\
&\ge(1-\delta)(l^2-l).
\end{aligned}
\]
Choose δ=1/√s. For s≥16, l≥s−2√s−4≥4, so the last quadratic is increasing in l and
\[
|R|\ge(1-1/\sqrt{s})\left((s-2\sqrt{s}-4)^2-(s-2\sqrt{s}-4)\right).
\]
Expanding the right-hand side gives
\[
s^2-5s^{3/2}-s+23\sqrt{s}+2-20/\sqrt{s}
\ge s^2-5s^{3/2}-s.
\]
As I(R)=2, the residual partitions into two primitive balanced multisets, each of length at most m by distinct partial sums. Hence |R|≤2m, and the theorem follows.

Together with the primitive-residual case from Section 1, this proves the leading coefficient-one-half necessary bound for every sharp-support gap witness.

## Scope

The argument only assumes sharpness on the minimum possible support for its gap; it does not give the same bound for arbitrary gap targets using larger supports. The explicit constructions still have much larger moduli than this necessary bound. The result improves our understanding of how small a modulus could possibly be, not a claim that the new bound is attainable.

## Supplementary exact replay

The core star property is a finite graph statement proved above. The following standard-library verifier independently tests all normalized rational coordinate values with denominator eight, for up to six indices and total at most 4/3. It verifies that the graph of pair sums exceeding one has no disjoint edges or triangle and, if nonempty, has a common center. It also checks the final expansion exactly on square support sizes.

```python
from itertools import combinations,combinations_with_replacement as cwr
from fractions import Fraction as F
cases=0
for k in range(2,7):
    for v in cwr(range(11),k): # v_i/8, total <= 4/3
        if sum(v)*3>32:continue
        E=[(i,j) for i,j in combinations(range(k),2) if v[i]+v[j]>8]
        assert all(set(a)&set(b) for a,b in combinations(E,2))
        assert all(not ({(i,j),(i,l),(j,l)}<=set(E))
                   for i,j,l in combinations(range(k),3))
        if E:assert set.intersection(*(set(e) for e in E))
        cases+=1
for q in range(4,101):
    s=q*q
    expanded=F(q-1,q)*((s-2*q-4)**2-(s-2*q-4))
    assert expanded==s*s-5*s*q-s+23*q+2-F(20,q)
    assert expanded>=s*s-5*s*q-s
print(cases,"exact star-graph checks; 97 exact expansions passed")
```
