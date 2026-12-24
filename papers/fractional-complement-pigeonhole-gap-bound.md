# A fractional-complement pigeonhole theorem improves the configuration-LP gap bound

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact rounding theorem for balanced multisets. No external priority claim.

## Main theorem

Let X be a balanced multiset in any finite abelian group, with integer zero-sum partition optimum I(X) and real primitive-atom configuration LP optimum L(X). Suppose a rational optimal LP solution has k positive nonintegral coefficients. Then
\[
0\le\lfloor L(X)\rfloor-I(X)\le\max(0,k-3).
\]
In particular every target admitting a rational optimum with at most three fractional positive coefficients is floor-exact, and every target with at most four such coefficients has gap at most one.

For a target on s distinct nonzero support residues, a rational optimal solution can use at most s positive columns, so the gap is at most max(0,s−3). This improves the preceding bound max(0,s−2). In cyclic groups, exact zero and inverse-pair extraction reduces the support to at most floor(m/2) residues, giving the fixed-modulus upper bound
\[
\lfloor L(X)\rfloor-I(X)\le\max(0,\lfloor m/2\rfloor-3).
\]
For even m with no self-inverse residue remaining after extraction, the bound is max(0,m/2−4). These are fixed-modulus upper bounds, consistent with the previously established unbounded growth across increasing moduli.

The proof uses only elementary rational arithmetic, a cyclic counting argument, and exact LP duality; it does not rely on lattice polytope decomposition in higher dimensions.

## 1. Fractional residual and complement

An atom is a nonempty balanced multiset without a proper nonempty balanced submultiset. Every balanced multiset partitions into atoms by repeatedly removing inclusion-minimal nonempty balanced submultisets. In a finite abelian group the atom catalog is finite, since distinct partial sums along an ordering bound atom length by the group order.

The configuration LP maximizes the sum of nonnegative atom coefficients under exact reproduction of every target multiplicity. Its feasible set is nonempty and compact. As the constraints are rational, a rational optimal vertex exists. For the theorem let z be a rational optimal solution with k nonzero fractional parts. If k=0, it is an integer partition and equality holds.

Let A_1,...,A_k be the atoms with nonzero fractional parts f_i∈(0,1), and put
\[
G=\sum_A\lfloor z_A\rfloor,\qquad f=\sum_{i=1}^k f_i,\qquad
R=\sum_{i=1}^k f_i A_i.
\]
R is a nonempty nonnegative integer balanced multiset, since it equals X minus the rounded-down integer atom contributions. Define its fractional complement
\[
R'=\sum_{i=1}^k(1-f_i)A_i=\sum_i A_i-R.
\]
This too is nonnegative, integer, balanced and nonempty.

By LP duality choose an optimal dual price vector y. Every atom satisfies y·A≥1, and complementary slackness gives y·A_i=1 for each fractionally used atom. Since R' partitions into at least one atom,
\[
1\le y\cdot R'=k-f.
\]
Thus f≤k−1. On the other hand, rounding down the original coefficients and partitioning R yields
\[
I(X)\ge G+I(R)\ge G+1,\qquad
\lfloor L(X)\rfloor=G+\lfloor f\rfloor.
\]
This already gives the earlier estimate gap≤k−2 if fractions occur. In particular k≤2 is floor-exact (a hypothetical k=1 fractional optimum would contradict the same inequalities).

For k≥3, to improve the estimate by one it suffices to treat the only remaining extremal possibility f=k−1. We will show that R then partitions into at least two nonempty balanced multisets.

## 2. Elementary fraction-counting lemma

**Lemma.** Let α_1,...,α_k be positive rational numbers strictly below one, with ∑α_i=1 and k≥3. Let D be their least common denominator. There exists an integer t with 1≤t≤D−2 such that
\[
\{t\alpha_i\}\le1-\alpha_i\quad\text{for all }i,
\]
where braces denote fractional part. The vector of fractional parts is neither identically zero nor equal to (1−α_i)_i.

**Proof.** Write α_i=a_i/D, where a_i are positive integers summing to D, and put g_i=gcd(a_i,D). As t varies over 0,...,D−1, its residue ta_i modulo D runs over 0,g_i,2g_i,...,D−g_i, each g_i times. The coordinate condition fails exactly when
\[
ta_i\bmod D>D-a_i.
\]
Since D−a_i is a multiple of g_i, the number of failing t at coordinate i is exactly a_i−g_i. By the union bound, the number failing at any coordinate is at most
\[
\sum_i(a_i-g_i)=D-\sum_i g_i.
\]
Thus at least ∑g_i≥k≥3 choices of t satisfy all inequalities.

The choices t=0 and t=D−1 are always good, giving respectively the zero vector and the vector (1−α_i)_i. Minimality of the common denominator implies that all fractional parts vanish only for t≡0 mod D, since every individual reduced denominator must divide t. Similarly the complement vector occurs only if (t+1)α_i is integral for every i, that is, t≡−1 mod D. There is therefore another good t, necessarily between 1 and D−2, and its vector is neither extreme. ∎

## 3. Splitting the residual at the extremal deficit

Suppose k≥3 and f=k−1. Set α_i=1−f_i; their sum is one. The complement R'=∑α_i A_i is integer and balanced, as established in Section 1.

Apply the counting lemma and form
\[
Q=\sum_i\{t\alpha_i\}A_i
=tR'-\sum_i\lfloor t\alpha_i\rfloor A_i.
\]
The right-hand expression proves that Q is an integer multiset vector and is balanced, since it is an integer linear combination of balanced multiset vectors. The left-hand expression proves nonnegativity. Likewise
\[
R-Q=\sum_i\bigl(1-\alpha_i-\{t\alpha_i\}\bigr)A_i
\]
is nonnegative, integer and balanced; all displayed coefficients are nonnegative by the lemma.

Neither Q nor R−Q is empty. The coefficient vector of Q is not identically zero, and the coefficient vector of R−Q is not identically zero, by the two excluded choices of t. Every atom has positive length, so a nonnegative combination with a positive coefficient has positive total length. Hence R splits into two nonempty balanced multisets, giving I(R)≥2.

If f=k−1, this shows
\[
\lfloor L(X)\rfloor-I(X)
\le (k-1)-2=k-3.
\]
If instead f<k−1, then floor(f)≤k−2 and I(R)≥1, giving the same bound k−3. Together with the integral and k≤2 cases this proves the theorem.

## 4. Support and cyclic-modulus corollaries

An optimal rational LP can be chosen with at most s positive atom columns, where s is the number of distinct support residues in the target. Indeed a vertex of the rational feasible polytope has linearly independent positive columns: if dependent, sufficiently small opposite perturbations along a dependence preserve all equality constraints and nonnegativity, contradicting extremality. Its positive coefficients are rational by linear algebra. Zero singleton contributions can first be extracted exactly. Consequently the main theorem gives gap≤max(0,s−3) for the nonzero support count.

For cyclic groups, distinct inverse-pair extraction and extraction of floor(x_h/2) copies of the nonzero self-inverse pair {h,h} in even modulus preserve both optima additively, as proved in the preceding reduction papers. The reduced support has at most one residue per ordinary inverse pair and at most one self-inverse residue. Thus s≤(m−1)/2 for odd m and s≤m/2 for even m, yielding the stated fixed-modulus bound. If an even reduced target has no h, then s≤m/2−1, giving the slightly stronger bound.

The support-three equality corollary recovers the preceding lattice-triangle theorem by an entirely arithmetic proof. The four-support modulus-18 witness from the sharpness paper has gap one, attaining the improved support bound at s=4. No optimality is asserted for larger support sizes.

## Supplementary exact replay

The following standalone verifier independently checks the fraction-counting lemma by enumerating all positive numerator compositions of denominators D≤16 with between three and seven parts, reducing to the least common denominator, counting every coordinate's failures and the good choices, and verifying a proper nonzero fractional subvector. The algebraic proof above covers all rational inputs, not only this finite test range.

```python
from math import gcd
from functools import reduce
def comps(n,k):
    if k==1:
        if n>0:yield (n,)
        return
    for a in range(1,n-k+2):
        for b in comps(n-a,k-1):yield (a,)+b
cases=0;good_total=0
for D in range(3,17):
    for k in range(3,min(7,D)+1):
        for a in comps(D,k):
            if reduce(gcd,(D,)+a)!=1:continue # minimal common denominator
            g=[gcd(x,D) for x in a]
            bad=[sum(t*x%D>D-x for t in range(D)) for x in a]
            assert bad==[x-d for x,d in zip(a,g)]
            good=[t for t in range(D) if all(t*x%D<=D-x for x in a)]
            assert len(good)>=sum(g)>=k
            zero=[t for t in good if all(t*x%D==0 for x in a)]
            comp=[t for t in good if all(t*x%D==D-x for x in a)]
            assert zero==[0] and comp==[D-1]
            t=next(t for t in good if t not in (0,D-1))
            q=[t*x%D for x in a]
            assert all(0<=u<=D-x for u,x in zip(q,a))
            assert sum(q)>0 and sum(D-x-u for x,u in zip(a,q))>0
            cases+=1;good_total+=len(good)
print(cases,good_total,"exact fractional-complement counting checks passed")
```
