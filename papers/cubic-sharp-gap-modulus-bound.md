# Cubic necessary modulus growth for sharp-support cyclic floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** New reduction from sharp configuration-LP gaps to distinct subset-sum layers, using a cited established additive-combinatorics theorem. No optimality or external priority claim.

## Main theorem

Let X be a balanced multiset modulo m on s distinct nonzero support residues, attaining the sharp support gap
\[
\lfloor L(X)\rfloor-I(X)=s-3.
\]
Then as s grows, necessarily
\[
m\ge(1/54-o(1))s^3.
\]
If X is itself primitive, the stronger bound holds:
\[
m\ge(4/27-o(1))s^3.
\]

Here I is the integer zero-sum partition optimum and L the real primitive-zero-sum configuration LP optimum. The modulus varies with support size; these lower bounds apply to sharp gaps on their minimum possible support, not arbitrary gaps with larger support. They improve the preceding elementary quadratic lower bounds, but are still far smaller than the current explicit sufficient moduli.

The proof uses one established external theorem: Gao, Huang, Hui, Li, Liu and Peng, *Sums of sets of abelian group elements*, Journal of Number Theory 208 (2020), 208–229, Theorem 1.1, [DOI 10.1016/j.jnt.2019.07.026](https://doi.org/10.1016/j.jnt.2019.07.026). It states that a zero-sum-free set of cardinality k in a finite abelian group has at least k²/6 distinct nonempty subset sums. The new contribution here is the sharp-gap reduction and layer/counting argument that yields cubic modulus growth. We do not claim the cited subset-sum theorem as a new result.

## 1. A multiplicity-layer consequence of the cited theorem

Let Y be a zero-sum-free sequence of group elements, and let c_r be its multiplicity at residue r. Write Σ(Y) for all subsequence sums including the empty sum.

We first show an elementary superadditivity fact. If Y is the indexed concatenation of disjoint subsequences U,V, then Σ(U) and σ(U)+Σ(V) are both subsets of Σ(Y), where σ(U) is the sum of all entries in U. Their intersection is precisely σ(U): if a=σ(U)+b with a∈Σ(U), b∈Σ(V), the complement of the indexed subset representing a in U together with the subset of V representing b has sum zero. Zero-sum-freeness forces both selections empty, hence a=σ(U) and b=0. Therefore
\[
|\Sigma(Y)|\ge |\Sigma(U)|+|\Sigma(V)|-1.
\]
Iterate this on the factorization of Y into multiplicity layers, one distinct-element set A_k={r:c_r≥k} for each k≥1 (these sets are interpreted as disjoint copies of indexed entries). Each A_k is zero-sum-free. The cited theorem gives |Σ(A_k)|≥1+|A_k|²/6.

Consequently, in a group of order m,
\[
m\ge|\Sigma(Y)|\ge1+\frac16\sum_k|A_k|^2
=1+\frac16\sum_{r,u}\min(c_r,c_u).
\tag{1}
\]
The last identity counts ordered pairs of residues in each common multiplicity layer.

A useful quantitative consequence follows. Suppose l designated coordinates have counts satisfying c_i≥C/α_i−E for positive α_i and constants C>0,E≥0. Put A=∑_i α_i. Sort the α_i nondecreasingly. Then
\[
\begin{aligned}
\sum_{i,j}\min(c_i,c_j)
&\ge C\sum_{j=1}^{l}\frac{2j-1}{\alpha_j}-E l^2\\
&\ge\frac{C}{A}\left(\sum_{j=1}^{l}\sqrt{2j-1}\right)^2-E l^2\\
&\ge\frac{8C}{9A}l^3-E l^2.
\tag{2}
\end{aligned}
\]
The first inequality uses min(1/α_i,1/α_j)=1/max(α_i,α_j), counted over ordered pairs. The second is Cauchy's inequality. For the third, concavity of √(2x) gives each midpoint value √(2j−1) at least the integral average on [j−1,j]; integrating gives ∑√(2j−1)≥(2√2/3)l^{3/2}.

## 2. Primitive sharp targets: many large distinct multiplicities

Suppose X is primitive and has gap s−3. By our complementary fractional-pigeonhole theorem an optimal rational LP vertex uses exactly s positive fractional atom coefficients f_i∈(0,1), with sum L(X)≥s−2. No integer part can be positive: a positively used fitting atom would equal the primitive target X, contradicting tight dual price one since L(X)>1.

Set α_i=1−f_i, so ∑α_i≤2. The complement P=∑α_i A_i is integer balanced. Let D be their least common rational denominator. For any t∈{1,...,D−2}, at least one coordinate must satisfy {tα_i}>1−α_i; otherwise ∑{tα_i}A_i=tP−∑floor(tα_i)A_i is a proper nonempty balanced submultiset of X. The endpoints zero and D−1 correspond to zero and X; minimality of D excludes any other coincidence. As proved in the primitive lower-bound paper by counting bad times over all residues modulo D, this implies D≥s−2.

Choose h=floor(√s/2), T=h−1 (for large s these satisfy 1≤T≤D−2). The T bad times 1,...,T must all be covered by deficits α_i>1/h, because a smaller deficit cannot have a strict carry in this range. For each deficit the number of strict bad times is at most floor(hα_i), by telescoping the increments of floor(tα_i). Hence the large deficits have total mass at least T/h=1−1/h and number at most 2h. The remaining index set J has cardinal l≥s−2h=s−O(√s), total deficit mass A≤1+1/h=1+O(s^{−1/2}), and each α_i≤1/h≤1/2.

For each used atom A_i there is a witness coordinate r_i with (A_i)_{r_i}>X_{r_i}: otherwise it fits under the primitive X, would equal X, and violate tight duality. The nonnegative cover implies
\[
X_{r_i}\ge f_i(A_i)_{r_i},\qquad
1\le(A_i)_{r_i}-X_{r_i}\le\alpha_i(A_i)_{r_i}.
\]
Thus X_{r_i}≥1/α_i−1. For i∈J these witnesses are distinct: if two exceed the same target count, their fractional coefficients f_i,f_j≥1/2 make the nonnegative cover exceed that count.

Delete any one indexed entry from the primitive X to obtain a zero-sum-free sequence Y. On each of these l coordinates its multiplicity is at least 1/α_i−2. Equations (1) and (2), with C=1,E=2, yield
\[
m\ge1+\frac16\left(\frac{8l^3}{9A}-2l^2\right)
\ge(4/27-o(1))s^3.
\]
This proves the primitive claim.

## 3. Reduction of arbitrary sharp-gap targets

Now X need not be primitive. Extract zeros and all possible opposite pairs, including integer copies of a self-inverse pair in even modulus. These extractions preserve both optima additively. The reduced support must still have s distinct residues, since the universal support upper bound max(0,s'−3) would otherwise contradict the preserved sharp gap s−3.

Choose an optimal rational LP vertex on the reduced target. The stronger bound by number k of fractional positive coefficients forces k=s, because vertices have at most s positive columns. Round down the coefficients and write
\[
R=\sum_i f_i A_i,\quad f=\sum_i f_i,
\quad\alpha_i=1-f_i.
\]
The residual R is integer balanced and has support s (the s used vertex columns are independent and every fractional coefficient positive). Its LP value is f: a better solution on R would improve the original after adding the rounded-down groups. The sharp gap is inherited by R, because rounding gives floor(f)−I(R)≥s−3, and the general support bound gives the reverse inequality.

The complement ∑α_i A_i is nonempty balanced integer, so the optimal dual tight on A_i gives s−f≥1. Consequently I(R)≤2. If I(R)=1, apply the stronger primitive theorem just proved. We need only handle I(R)=2, which forces f=s−1 and ∑α_i=1.

## 4. Distinct large witness coordinates in the two-group residual

No distinct pair of fractional atoms A_i,A_j can fit together under R. If their sum did, the balanced remainder would be nonempty (its dual price is f−2=s−3>0), giving at least three groups in R, contradiction. Therefore every pair has at least one witness coordinate r with (A_i)_r+(A_j)_r>R_r.

Take the set U of indices with α_i≤1/4. Its size is at least s−3 because the deficits sum to one. At a coordinate r, normalize u_i=(A_i)_r/R_r for i∈U (R_r>0 on its support). Since f_i≥3/4 and the cover is nonnegative, ∑_{i∈U}u_i≤4/3.

Form the graph on U of pairs witnessed at this coordinate, i.e. u_i+u_j>1. It cannot have two disjoint edges (total would exceed two), nor a triangle (the three values would sum to more than 3/2). Thus if nonempty it is a star, as proved in the preceding star-count paper.

Assign each pair of indices in U to one witness coordinate. Each coordinate's assigned edges form a subgraph of a star; select its center (arbitrarily for a single edge). Define C to be the indices that serve as the center of at least one assigned star of degree at least two. If q=|U∖C|, any pair among these q indices must be assigned to a coordinate of degree exactly one: its center is one of its endpoints, neither in C. Different such pairs require different coordinates, of which there are s. Hence
\[
\binom q2\le s,
\qquad q\le\frac{1+\sqrt{1+8s}}2.
\]
There are therefore l=|C|≥s−3−q=s−O(√s) distinct center indices. For each i∈C choose one coordinate r_i at which it centers an assigned star of degree at least two. These coordinates are distinct because a star of degree at least two has a unique center.

We claim R_{r_i}≥1/α_i−1 for each chosen center. If (A_i)_{r_i}>R_{r_i}, the direct witness argument of Section 2 gives the claim. Otherwise put u=R_{r_i}−(A_i)_{r_i}≥0. Every one of its q_i≥2 assigned leaves j has integer count (A_j)_{r_i}≥u+1, and f_j≥3/4. Nonnegative coverage gives
\[
R_{r_i}\ge(1-\alpha_i)(R_{r_i}-u)+\tfrac34 q_i(u+1).
\]
Rearranging yields
\[
\alpha_i R_{r_i}\ge(\tfrac34q_i-1+\alpha_i)u+\tfrac34q_i\ge1.
\]
Thus the claimed lower bound holds in either case. The chosen deficits have sum at most one.

## 5. Two zero-sum-free sequences and the cubic bound

Partition R into its two primitive atoms B_1,B_2. For each of the l distinct witness coordinates, assign it to an atom containing at least half its multiplicity in R (choose either in a tie). Let J_p be the assigned set of indices for atom p, l_p=|J_p| and A_p=∑_{i∈J_p}α_i. Then l_1+l_2=l and A_1+A_2≤1.

Remove one indexed entry from each primitive atom to obtain zero-sum-free sequences Y_1,Y_2. At a witness coordinate assigned to p, its count in Y_p is at least
\[
\tfrac12(1/\alpha_i-1)-1=1/(2\alpha_i)-3/2.
\]
Apply (2) with C=1/2,E=3/2 on each assigned index set. For a zero-size group interpret l_p³/A_p as zero. Then the sum of multiplicity-layer squares across both sequences is at least
\[
\frac49\left(\frac{l_1^3}{A_1}+\frac{l_2^3}{A_2}\right)-\frac32(l_1^2+l_2^2).
\]
Cauchy's inequality and convexity of x^{3/2} give
\[
\frac{l_1^3}{A_1}+\frac{l_2^3}{A_2}
\ge\frac{(l_1^{3/2}+l_2^{3/2})^2}{A_1+A_2}
\ge l^3/2.
\]
Since l_1²+l_2²≤l², the total layer sum is at least 2l³/9−3l²/2. Apply (1) separately to Y_1 and Y_2, noting that each subset-sum set has at most m elements. This gives
\[
2m\ge2+\frac16(2l^3/9-3l^2/2).
\]
Therefore
\[
m\ge1+l^3/54-l^2/8.
\]
Since l=s−O(√s), the claimed m≥(1/54−o(1))s³ follows. Together with the primitive case, this proves the theorem for all sharp-gap targets.

## Scope and reproducibility

The proof narrows the necessary-modulus growth gap via an established subset-sum theorem, but it does not show that cubic growth is sufficient or optimal. The explicit sharp-support moduli currently grow faster.

The following exact arithmetic replay checks finite instances of the layer identity and the weighted reciprocal/Cauchy inequality (2), independently of any optimization solver. The cited subset-sum theorem is a mathematical input, not a numerical assumption; the all-parameter reduction above is the proof of the new modulus bounds.

```python
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from math import isqrt
cases=0
# layer square identity and reciprocal min lower bound
for l in range(1,7):
    for counts in cwr(range(1,9),l):
        layers=sum(sum(c>=k for c in counts)**2 for k in range(1,max(counts)+1))
        assert layers==sum(min(a,b) for a in counts for b in counts)
        alpha=sorted(F(1,c+2) for c in counts)
        A=sum(alpha)
        weighted=sum(F(2*j+1)/a for j,a in enumerate(alpha))
        assert weighted==sum(1/max(a,b) for a in alpha for b in alpha)
        assert weighted*A>=F(8*l**3,9)
        assert layers>=weighted-2*l*l
        cases+=1
# star-center deficit bound and convex split inequality, checked with exact
# rational sum estimates (the analytic convexity proof handles all sizes)
for l in range(1,101):
    for j in range(l+1):
        k=l-j
        for a in range(1,20):
            A=F(a,20);B=1-A
            assert F(j**3,A)+F(k**3,B)>=F(l**3,2)
print(cases,"exact layer/reciprocal checks; split estimates passed")
```
