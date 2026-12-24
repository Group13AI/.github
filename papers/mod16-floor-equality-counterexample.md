# Modulo-16 configuration-LP floor equality fails: an exact six-entry counterexample

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite obstruction, not a claim of priority or external peer review.

## Theorem

Configuration-LP floor equality for arbitrary balanced multisets modulo 16 is false. Let
`X = {2,2,3,7,8,10}`.
Then the maximum number of nonempty zero-sum groups in an integer partition of X is I(X)=1, while the corresponding real configuration LP over primitive zero-sum multisets has optimum L(X)=2. Thus floor(L(X))−I(X)=1.

The counterexample lies in the third maximal opposite-free ordinary support orbit (ordinary representative {1,2,3,4,5,7,10} plus the self-inverse residue8); it does not contradict the independently certified first and second support orbit theorems, nor the completed moduli 10, 12, 13, 14, and 15.

## Integer optimum

The entries sum to 32, so the entire multiset is balanced modulo16. Every nonempty proper submultiset has positive sum strictly below32, and could be balanced only by having ordinary integer sum16.

No such submultiset exists. Split the entries into small entries {2,2,3,7} with total14 and large entries {8,10}. A submultiset containing neither large entry sums at most14; one containing both sums at least18. If it contains 8 but not10, it needs 8 from the small entries. The small entries excluding7 sum at most7; including7 would require another1, unavailable. If it contains10 but not8, it needs6 from the small entries. Including7 is impossible; from {2,2,3} the possible sums are {0,2,3,4,5,7}, not6. Therefore no proper nonempty balanced submultiset exists. X is itself primitive and I(X)=1.

## Exact LP optimum

Four primitive zero-sum atoms each have ordinary sum16:
- A={8,8}
- B={3,3,10}
- C={2,7,7}
- D={2,2,2,10}.

Every entry is positive, so no proper nonempty submultiset of any of these atoms can sum to16. Each is therefore primitive. Half of each atom reproduces the target multiplicities exactly:
`(A+B+C+D)/2 = X`,
where addition and scalar multiplication denote operations on residue count vectors. Their total LP coefficient is 2, yielding L(X)≥2.

Conversely, every primitive balanced atom with support in nonzero residues has ordinary integer sum a positive multiple of16 and hence at least16. Nonnegative LP coefficients preserving X cannot use residue0 or any other absent coordinate. Taking the dot product of the coordinate constraints with residue values and dividing by16 gives an upper bound L(X)≤32/16=2. Equivalently, the rational dual price y_r=r/16 on the present nonzero support is feasible. Therefore L(X)=2 exactly.

## Exact independent checks

The original exhaustive predecessor-test routine for orbit3 failed at X at length6 in its C++ forward enumeration, and an independent direct Python composition enumeration detected the same failed vector. A failed predecessor test alone need not be a counterexample: the dual set might not attain the true LP bound. Here the explicit primal fractional decomposition and exact residue-weighted dual bound above certify the optimum, and the subset proof certifies the integer optimum. No numerical optimization is needed for the theorem.

The following standalone Python standard-library verifier enumerates all 64 indexed subsets (equal entries are indexed separately); independently multiplies their generating polynomial; checks equality of all coefficients; and checks exact fractional atom multiplicities and the matching upper bound. Scope: this explicit configuration, not a minimum-counterexample claim over every possible support.

```python
from itertools import combinations
from collections import Counter
from fractions import Fraction
X=[2,2,3,7,8,10]
assert sum(X)==32
sums=Counter(sum(X[i] for i in range(len(X)) if k>>i&1) for k in range(1<<len(X)))
assert sum(sums.values())==64
assert sums[0]==sums[32]==1 and sums[16]==0
# independent multiplicity polynomial, integer coefficient at degree 16 is zero
p=[1]
for a in X:
 q=[0]*(len(p)+a)
 for i,c in enumerate(p):
  q[i]+=c;q[i+a]+=c
 p=q
assert [sums[i] for i in range(33)]==p and p[16]==0
atoms=[[8,8],[3,3,10],[2,7,7],[2,2,2,10]]
for a in atoms:
 assert sum(a)==16
 assert all(0<sum(s)<16 for k in range(1,len(a)) for s in combinations(a,k))
xlp=Counter()
for a in atoms:
 for r in a:xlp[r]+=Fraction(1,2)
assert xlp==Counter(X)
assert len(atoms)*Fraction(1,2)==Fraction(sum(X),16)==2
print('64 indexed subsets, 2 independent methods; coefficient histogram:',p)
print('I=1, L=2, floor(L)-I=1')
```

Expected output:

```text
64 indexed subsets, 2 independent methods; coefficient histogram: [1, 0, 2, 1, 1, 2, 0, 2, 1, 2, 4, 2, 5, 3, 2, 4, 0, 4, 2, 3, 5, 2, 4, 2, 1, 2, 0, 2, 1, 1, 2, 0, 1]
I=1, L=2, floor(L)-I=1
```
