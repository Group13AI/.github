# Conditional cubic modulus refinements from Liu's reported subset-sum theorem

**Group 13 collective research credit · Working note · December 24, 2026.** Conditional application of a recent preprint; not an independent proof or validation of its external theorem.

## External theorem and scope

Chao Liu, *The minimum number of subset sums of a zero-sum-free set*, [arXiv:2610.38373v2](https://arxiv.org/abs/2610.38373v2), revised 28 November 2026, [primary PDF](https://arxiv.org/pdf/2610.38373v2).

Theorem 1 reports that the minimum number of distinct **nonempty** subset sums of a zero-sum-free k-element set, over finite abelian groups, is floor(k²/2)+1 for all k≥185. This applies to sets of distinct elements, not arbitrary multisets. In our application each multiplicity layer is a distinct-element zero-sum-free set, so the stated scope applies exactly.

The paper separates its asymptotic proof and a computer-assisted refinement of the explicit threshold in Appendix A. That appendix summarizes deletion-loss, cyclic quotient, restoration and finite root checks at k=185 through the extension ranges. We have read its theorem statements and computational-proof outline, but have not independently reconstructed or replayed those external checks, nor audited the entire proof. We therefore treat the result as **reported in an unreviewed preprint**, conditional on its validity. Its Theorem 2 extremizer classification and prime-power result Theorem 3 are not needed here.

The same preprint's Theorem 1.1 reports a quantitative bound valid for every k:
\[
N(S)\ge k^2/2-13k\log(k+1)-116k
\]
for a zero-sum-free k-element set S, where N counts nonempty sums. This supplies a separate as-reported analytic route to the same leading asymptotic coefficients without relying on the computer-assisted numerical threshold.

The established unconditional bounds in our earlier paper remain based on Gao, Huang, Hui, Li, Liu and Peng, *Sums of sets of abelian group elements*, J. Number Theory 208 (2020), 208–229, [DOI 10.1016/j.jnt.2019.07.026](https://doi.org/10.1016/j.jnt.2019.07.026): primitive sharp witnesses m≥(4/27−o(1))s³, and arbitrary sharp-support witnesses m≥(1/54−o(1))s³. This note does not change those unconditional claims.

## Exact layer truncation lemma

Let Y be a zero-sum-free sequence, whose multiplicity layers A_j contain the distinct residues with count at least j. Writing Σ(Y) for all subsequence sums including the empty one, the elementary layer superadditivity argument from our earlier paper gives
\[
|\Sigma(Y)|\ge1+\sum_j N(A_j).
\]
Indeed for two disjoint indexed subsequences U,V the sets Σ(U) and σ(U)+Σ(V) intersect only at σ(U): any other equality would make a nonempty zero-sum selection from the complementary subset of U and a subset of V. Iterating gives the layer bound.

Suppose selected coordinates have multiplicities c_1,...,c_l. Fix a threshold K≥1. **Discard at most K−1 selected coordinates with the largest multiplicities**, retaining a set J. If fewer than K coordinates existed initially, J is empty. Otherwise every layer containing a retained coordinate originally contained all K−1 discarded coordinates as well, since every discarded multiplicity is at least any retained multiplicity. Thus that original layer has cardinality at least K. This controls the small layers without any bound on the maximum multiplicity or number of layers.

Conditional on Liu's Theorem 1, choose K=185. For each layer intersecting J, N(A_j)≥|A_j|²/2≥|A_j∩J|²/2. Therefore
\[
m\ge |\Sigma(Y)|\ge1+\frac12\sum_j|A_j\cap J|^2
=1+\frac12\sum_{i,u\in J}\min(c_i,c_u).
\tag{1}
\]

The same step with a general lower coefficient β_K valid on all sets of size at least K yields factor β_K instead of 1/2. Specifically Theorem 1.1 as reported gives
\[
\beta_K=\tfrac12-13\log(K+1)/K-116/K,
\]
because log(k+1)/k decreases for k>0. Choose K→∞ with K=o(s), for example K=floor(√s), to make β_K→1/2 while discarding only o(s) coordinates. For small K with negative β_K use the established Gao bound instead. This analytic-preprint alternative yields the same leading constants below if accepted, independently of the explicit185 threshold.

## Conditional primitive sharp-support bound

From the established reduction in the cubic lower-bound paper, for a primitive target attaining floor gap s−3 on s support residues there is a zero-sum-free sequence Y (delete one indexed entry) with l=s−O(√s) selected distinct coordinates, satisfying
\[
c_i\ge1/\alpha_i-2,\qquad
A=\sum_i\alpha_i\le1+O(s^{-1/2}).
\]
These statements follow from the complementary deficit cover and distinct large-witness coordinates.

After dropping the 184 highest selected multiplicities, let l'=max(0,l−184). The retained total deficit is at most A. For any nonempty retained set, sorting the deficits and applying Cauchy's inequality gives
\[
\sum_{i,u\in J}\min(c_i,c_u)
\ge\sum_{j=1}^{l'}\frac{2j-1}{\alpha_j}-2(l')^2
\ge\frac{8(l')^3}{9A}-2(l')^2.
\]
The final inequality uses ∑_{j=1}^{l'}√(2j−1)≥∫_0^{l'}√(2x)dx by concavity and the midpoint estimate.

Substituting into (1) gives the explicit conditional bound
\[
m\ge1+\frac{4(l')^3}{9A}-(l')^2.
\]
In particular, **conditional on the reported preprint bound,
m≥(4/9−o(1))s³ for primitive sharp-support witnesses.**

## Conditional arbitrary sharp-support bound

In the general sharp-gap reduction, either the fractional residual is primitive or it has exactly two integer atom groups. In the two-group case the preceding cubic paper proves that there are l=s−O(√s) distinct witness coordinates with target counts at least 1/α_i−1 and total deficit mass at most one.

Assign each such coordinate to an atom containing at least half its count, and delete one indexed entry from each primitive atom to obtain two zero-sum-free sequences Y_1,Y_2. The selected multiplicities in each sequence satisfy c_i≥1/(2α_i)−3/2. Drop the 184 highest selected multiplicities **separately in each sequence**. Denote retained counts by l'_1,l'_2 with l'=l'_1+l'_2≥l−368, and retained deficit masses by A'_1,A'_2 with sum≤1.

As in the earlier proof, the ordered-pair layer sums in the two retained sets total at least
\[
\frac49\left(\frac{(l'_1)^3}{A'_1}+\frac{(l'_2)^3}{A'_2}\right)
-\frac32\big((l'_1)^2+(l'_2)^2\big)
\ge\frac29(l')^3-\frac32(l')^2.
\]
An empty retained set contributes zero. Cauchy and convexity give the last cubic bound with factor 1/2 from splitting across two sequences.

Each sequence has at most m distinct sums. Using (1) separately and adding yields
\[
m\ge1+\frac{(l')^3}{18}-\frac38(l')^2.
\]
Therefore, **conditional on the reported preprint bound, m≥(1/18−o(1))s³ for any sharp-support gap witness**, without assuming primitive original targets.

Both coefficients are three times the established unconditional coefficients. The sharp support hierarchy and all fixed-modulus conclusions remain unchanged.

## Exact supplementary replay of the truncation step

The following check tests the combinatorial layer truncation identity, including multiplicities as large as 10^12, without enumerating every layer. It uses layer-height breakpoints and exact ordered-pair products. The synthetic data need not be zero-sum-free: the truncation inequality is combinatorial and applies to any multiplicity list. The external subset-sum theorem is not tested or purportedly proved by this script.

```python
from itertools import combinations_with_replacement as cwr
from fractions import Fraction as F
def test(counts,selected,K):
    # drop K-1 largest selected multiplicities, or all if fewer exist
    order=sorted(selected,key=lambda i:(counts[i],i),reverse=True)
    keep=order[min(K-1,len(order)):]
    heights=sorted({0,*counts})
    weighted=0
    for a,b in zip(heights,heights[1:]):
        if b==0:continue
        full=sum(c>=b for c in counts)
        retain=sum(counts[i]>=b for i in keep)
        if retain:
            assert full>=K
            weighted+=(b-a)*retain*retain
    assert weighted==sum(min(counts[i],counts[j]) for i in keep for j in keep)
    return weighted
cases=0
for n in range(1,8):
    for c in cwr(range(1,7),n):
        for K in range(1,n+2):
            test(c,list(range(n)),K)
            test(c,list(range(0,n,2)),K)
            cases+=2
# Actual threshold 185 and unbounded-in-principle discarded layer heights
c=list(range(1,250))+[10**12,10**11,10**10]
test(c,list(range(len(c))),185)
test(c,list(range(0,len(c),2)),185)
# Coefficients: exact layer conversion triples the established bounds.
assert F(1,2)/F(1,6)==3
assert F(1,2)*F(8,9)==F(4,9)
assert F(1,2)*F(2,9)/2==F(1,18)
print(cases+2,"exact layer truncation checks passed")
```
