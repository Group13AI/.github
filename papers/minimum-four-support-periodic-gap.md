# Four support residues are necessary and sufficient for cyclic configuration-LP floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact sharpness example and infinite scaled family. No external priority claim.

## Theorem

The minimum number of distinct nonzero residues in the support of a balanced multiset exhibiting a cyclic configuration-LP floor gap is exactly four.

Moreover in modulus 18, let
\[
X=\{1,6,6,9,16,16\}.
\]
For every positive integer t,
\[
L(tX)=2t,\qquad
I(tX)=\begin{cases}
2t,&t\text{ even},\\
2t-1,&t\text{ odd}.
\end{cases}
\]
Thus the universal three-support floor equality theorem is sharp, and the minimum support size remains four for arbitrarily large target lengths. The same family embeds in every cyclic modulus divisible by 18 by scaling residue values by m/18.

Here I is the integer zero-sum partition optimum and L is the real primitive-zero-sum configuration LP optimum. The lower bound of four support residues follows from the companion theorem that every target with at most three distinct nonzero support residues is floor-exact. This paper supplies the matching exact witness and its scaled classification.

## 1. Primitive six-entry witness

X has ordinary sum 54, so is balanced modulo 18. A proper nonempty balanced submultiset would have ordinary sum 18 or 36. By taking complements it suffices to exclude 18.

Any subset containing a 16 and summing to 18 would require small entries summing to 2, which are unavailable; two 16s are already too large. Without a 16, the available entries are {1,6,6,9}, with possible sums
\[
0,1,6,7,9,10,12,13,15,16,21,22,
\]
not 18. Hence X is primitive and I(X)=1.

The four balanced atoms
\[
A=\{9,9\},\quad B=\{1,1,16\},\quad C=\{6,6,6\},\quad D=\{6,16,16,16\}
\]
give the exact multiplicity identity (A+B+C+D)/2=X. Each is primitive (their proper nonempty subset sums are nonzero modulo18; for D this follows by direct small check, shown in the replay). Their total LP coefficient is two, and scaling coefficients by t gives L(tX)≥2t.

## 2. Exact matching rational dual

On the support S={1,6,9,16}, choose prices
\[
y_1=7/18,\qquad y_6=1/3,\qquad y_9=1/2,\qquad y_{16}=2/9.
\]
Every price is at least 2/9, so every atom of length at least five has price at least 10/9>1.

There are no supported zero singleton atoms. The complete balanced multisets of lengths two, three and four on S are:
- (9,9), price 1;
- (1,1,16), price 1;
- (6,6,6), price 1;
- (6,16,16,16), price 1;
- (9,9,9,9), price 2 (nonprimitive).

This short list is checked exhaustively in the standalone replay below, including all multiplicity possibilities. Hence y is dual feasible for every supported atom. At X its cost is
\[
7/18+2/3+1/2+4/9=2.
\]
Thus L(tX)≤2t and the earlier fractional cover attains equality. In particular the original gap is exactly one, with minimum support cardinality four.

## 3. Scaled integer optimum

If t is even, t/2 copies of each A,B,C,D give an integer partition into 2t atoms. Hence I(tX)=2t.

For odd t suppose an integer partition into 2t atoms were possible. Its total dual cost is 2t and each atom costs at least one, so every used atom must have dual cost exactly one. The exact short list and strict bound for length≥5 show that the only supported atoms of cost one are A, B, C, D. Of these, residue 1 occurs only in B and then with multiplicity two. Consequently every integer partition using only cost-one atoms has an even total number of copies of residue 1, whereas tX contains exactly t copies. Contradiction.

Thus for odd t, I(tX)≤2t−1. The even-scale partition of (t−1)X followed by the primitive group X attains 2(t−1)+1=2t−1. This proves the exact scaled formulas.

For any modulus m divisible by18, the injective group homomorphism r↦(m/18)r preserves all zero-sum submultisets on the embedded support and hence the entire atom set usable for these targets. Both optima and the formulas are preserved.

## Independent exact replay

The following standalone standard-library verifier checks the primitive witness, exact fractional cover, complete short configuration list, full dual feasibility via the length bound, and tight-atom parity obstruction.

```python
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement as cwr
from collections import Counter
m=18;X=(1,6,6,9,16,16);S=tuple(sorted(set(X)))
def primitive(a):
    return sum(a)%m==0 and all(sum(t)%m for k in range(1,len(a)) for t in combinations(a,k))
assert primitive(X) and len(S)==4
A=[(9,9),(1,1,16),(6,6,6),(6,16,16,16)]
c=Counter()
for a in A:
    assert primitive(a)
    for r in a:c[r]+=F(1,2)
assert c==Counter(X)
y=dict(zip(S,[F(7,18),F(1,3),F(1,2),F(2,9)]))
assert min(y.values())*5>1 and sum(y[r] for r in X)==2
tight=set()
for k in range(1,5):
    for a in cwr(S,k):
        if sum(a)%m:continue
        cost=sum(y[r] for r in a)
        assert cost>=1
        if cost==1:tight.add(a)
assert tight==set(A)
assert all(a.count(1)%2==0 for a in tight)
print("minimum-support witness, exact LP and scaled parity certificate passed")
```
