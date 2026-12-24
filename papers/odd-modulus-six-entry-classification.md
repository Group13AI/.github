# Odd cyclic moduli: complete classification of six-entry configuration-LP floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural classification; no external priority claim.

## Theorem

Let m≥3 be odd and X a balanced multiset of at most six residues in the cyclic group Z/mZ. Write I(X) for its largest integer zero-sum partition count and L(X) for the real configuration LP optimum over primitive zero-sum multisets.

Then I(X) differs from floor(L(X)) **if and only if** X has length six and there exists an element r of additive order 33 such that

\[
X=\{r,4r,16r,22r,25r,31r\}.
\]

Every such multiset has I(X)=1 and L(X)=2. In particular an odd cyclic modulus has any six-entry floor gap exactly when 33 divides m. The first odd modulus with such a six-entry obstruction is therefore 33, and its minimum floor-gap length is exactly six. This theorem does not rule out gaps of larger length at other odd moduli.

## 1. Reduction

An atom is a nonempty zero-sum multiset having no proper nonempty zero-sum submultiset. Every balanced multiset partitions into atoms by repeatedly removing minimal nonempty balanced submultisets. The configuration LP maximizes the sum of nonnegative atom coefficients subject to coordinatewise reproduction of X. Its atom list is finite, since each atom has length at most m by distinct partial sums. Its feasible region is compact because the sum of the atom lengths weighted by their coefficients is fixed.

Remove zero singletons and distinct opposite pairs. These decrease both optima by the number removed, as follows. Zero singletons occur forcibly. For a pair P={a,−a} of distinct residues, choose an optimum maximizing the pair count. If below min(x_a,x_{−a}), two distinct atoms other than P must contain a and −a separately. Replace them by P and an atom partition of their nonempty balanced remainder. This keeps or increases the number of groups and strictly increases the pair count, contradicting the choice. For the LP, exchange a common sufficiently small positive coefficient of the two atoms rather than one integer copy. All multiplicity equations are preserved and the same contradiction applies. Restricting the saturated optimum and extending arbitrary residual solutions prove exact additivity.

Because m is odd there is no nonzero self-inverse residue. Thus the reduced multiset Y has neither zero nor opposite pairs; all usable atoms have length at least three. Nonnegativity forbids use of absent residues, and summing the coordinate equations gives L(Y)≤|Y|/3. If Y is empty, both optima are zero. If nonempty of length at most five, it has 1≤I(Y)≤L(Y)<2. If length six, L(Y)≤2, and I(Y)=2 already implies floor equality.

Consequently a gap in an original multiset of at most six entries requires that it was unchanged by extraction, has exactly six entries, and is itself primitive with I=1 and L=2.

## 2. Closure under multiplication by −2

Let such a primitive X attain L=2. All positively weighted atoms must be triples, because all usable atoms have length at least three and the total length is exactly six.

A triple containing three distinct residues from the support of X would be a proper balanced submultiset. Thus each used triple has the form T_r={r,r,−2r}, which includes the pure triple {r,r,r} when 3r=0. For nonfixed r (−2r≠r), primitivity requires x_r=1 whenever T_r has positive coefficient. For fixed nonzero r (additive order three), positive coefficient requires x_r∈{1,2}, since three copies would give a proper balanced submultiset.

Write u_r for the coefficient of T_r, or zero if unused. Multiplication by −2 is invertible in every odd cyclic group. The coordinate equation at s=−2r is

\[
x_s=2u_s+u_r.
\]

This also holds at fixed points, where it reads x_s=3u_s. For nonfixed r with u_r>0, the repeated coordinate equation gives u_r≤x_r/2=1/2. If u_s=0, the displayed equation would give the positive integer x_s=u_r≤1/2, impossible. Hence u_s>0. Fixed points close automatically. The nonempty active set {r:u_r>0} is therefore a union of full cycles under multiplication by −2.

Every support residue is active as well: otherwise its positive coordinate count would have to be supplied solely by its predecessor, whose nonfixed positive coefficient is at most 1/2; a fixed predecessor would be the residue itself and would also be inactive. Thus the support consists of entire cycles. Every residue of a nontrivial cycle has multiplicity one. There is at most one nonzero fixed point in the support, since the unique order-three subgroup of a cyclic group has two opposite nonzero elements and X is opposite-free. Its multiplicity, if present, is one or two.

## 3. Possible cycle sizes and additive orders

A cycle through a nonzero element r of additive order d has length k equal to the multiplicative order of −2 modulo d. In particular d is odd, d>1, and d divides (−2)^k−1. Checking the proper divisors of k filters all possible orders d for cycles of size at most six:

| Cycle size k | Possible additive orders d |
|---:|---|
| 1 | 3 |
| 2 | none |
| 3 | 9 |
| 4 | 5, 15 |
| 5 | 11, 33 |
| 6 | 7, 21, 63 |

For example, for k=6 the candidate d divide 63; removing those whose period is one or three leaves 7, 21, 63. The table can be checked directly using modular powers. Because the total multiset length is six, the only possible cycle-size/multiplicity patterns are one six-cycle, one five-cycle with a fixed point of multiplicity one, one four-cycle with a fixed point of multiplicity two, or two three-cycles. No all-fixed pattern is possible because at most one fixed residue may occur with multiplicity at most two.

### A. One six-cycle

The six-cycle is {r,−2r,4r,−8r,16r,−32r}, with sum −21r.

- d=7: the third iterate −8r equals −r and gives an opposite pair.
- d=21: the three distinct entries r,4r,16r have sum 21r=0, contradicting primitivity.
- d=63: −21r≠0, contradicting balance.

Thus no six-cycle alone yields a primitive balanced target.

### B. Two three-cycles

Both cycles have additive order nine. In a cyclic group there is a unique subgroup of order nine when it exists, and it has exactly six elements of additive order nine. These form precisely two cycles of length three. The cycles are negatives of one another: negation commutes with multiplication by −2, and cannot preserve a three-element set of nonzero odd-order elements because its orbits are pairs. Taking both cycles therefore creates opposite pairs, impossible.

### C. One four-cycle and two copies of a fixed point

The four-cycle {r,−2r,4r,−8r} has sum −5r.

- d=5: the four-cycle itself is a proper balanced submultiset.
- d=15: if s is the fixed point, balance implies 2s=5r. Since two is invertible modulo odd m, s=10r. But the proper triple {r,4r,s} has sum 15r=0, impossible.

### D. One five-cycle and one fixed point

The five-cycle {r,−2r,4r,−8r,16r} has sum 11r.

- d=11: the five-cycle itself is a proper balanced submultiset.
- d=33: balance forces the fixed point s=−11r=22r, which has additive order three. This yields precisely
  X={r,4r,16r,22r,25r,31r}.

This proves necessity.

## 4. Exact witness and sufficiency

The map k↦kr embeds Z/33Z into Z/mZ when r has additive order 33. It preserves every zero-sum submultiset and every atom supported on its image. We can therefore verify the assertion in modulus 33 at r=1.

The six residues X={1,4,16,22,25,31} have ordinary integer sum 99. A proper nonempty balanced submultiset would have sum 33 or 66. By complements it suffices to exclude 33. The three small entries {1,4,16} have total 21, and the three large entries {22,25,31} admit at most one in such a subset. Choosing one large entry requires a small-subset sum of 11,8, or 2; the available small-subset sums are {0,1,4,5,16,17,20,21}, none of those. Hence X is primitive and I(X)=1.

For each of the five residues a in the orbit {1,31,4,25,16}, use the primitive triple T_a={a,a,−2a} with coefficient 1/3. Also use {22,22,22} with coefficient 1/3. Every orbit residue appears twice in its own triple and once in its predecessor triple, so the total count of each is one; the pure triple supplies one copy of 22. All six triples are balanced and primitive (none contains zero or an opposite pair). Their total coefficient is 2, yielding L(X)≥2. The target is opposite-free and nonzero so the length bound gives L(X)≤6/3=2. Thus L=2.

An element of additive order 33 exists in the cyclic group of modulus m exactly when 33 divides m. Necessity and sufficiency together classify all six-entry floor gaps in odd cyclic moduli.

## Exact standalone check

The following standard-library check independently verifies the cycle table and the modulus-33 witness. It is supplementary to the complete structural proof.

```python
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
table={}
for k in range(1,7):
    N=abs((-2)**k-1)
    table[k]=[d for d in range(3,N+1,2)
              if N%d==0 and all(pow(-2,j,d)!=1 for j in range(1,k))]
assert table=={1:[3],2:[],3:[9],4:[5,15],5:[11,33],6:[7,21,63]}
X=(1,4,16,22,25,31)
assert sum(X)==99
assert all(sum(s)%33 for k in range(1,6) for s in combinations(X,k))
orbit=(1,31,4,25,16)
assert tuple((-2*r)%33 for r in orbit)==orbit[1:]+orbit[:1]
atoms=[(r,r,(-2*r)%33) for r in orbit]+[(22,22,22)]
cover=Counter()
for a in atoms:
    assert sum(a)%33==0
    assert all(sum(s)%33 for k in range(1,3) for s in combinations(a,k))
    for r in a:cover[r]+=F(1,3)
assert cover==Counter(X)
assert F(len(atoms),3)==F(len(X),3)==2
print(table)
print("mod33 witness: I=1, L=2; embeds in every odd multiple of 33")
```
