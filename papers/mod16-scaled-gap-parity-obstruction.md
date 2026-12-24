# An infinite scaled family of exact modulo-16 LP gaps: a face and parity certificate

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact algebraic obstruction, not a claim of external peer review or priority.

## Statement

Let X={2,2,3,7,8,10} and tX be the multiset formed by multiplying every count of X by any integer t≥1. The [six-entry counterexample](mod16-floor-equality-counterexample.md) proves I(X)=1 and L(X)=2. Here we prove the exact values for every scaling:
- L(tX)=2t.
- I(tX)=2t when t is even, and I(tX)=2t−1 when t is odd.

Hence infinitely many larger balanced multisets have an exact floor gap of one. This is not an unbounded-gap or all-multisets classification.

## A face certificate for the four atoms

Use support coordinate order S=(2,3,7,8,10), target count vector x=(2,1,1,1,1), and functional v=(2,3,−1,0,−6). Its dot product with x is zero. Every balanced nonempty group has positive ordinary sum at least16, so a partition into 2t groups of tX (which sums to32t) would force every group to have ordinary sum exactly16.

Enumerate all nonnegative integer vectors a satisfying S·a=16; each count is bounded by floor(16/S_j) independently. There are exactly eleven; the table lists each and its functional value.

| Atom a | v·a |
|---|---:|
| (0,0,0,2,0) | 0 |
| (0,2,0,0,1) | 0 |
| (0,3,1,0,0) | 8 |
| (1,0,2,0,0) | 0 |
| (1,2,0,1,0) | 8 |
| (2,4,0,0,0) | 16 |
| (3,0,0,0,1) | 0 |
| (3,1,1,0,0) | 8 |
| (4,0,0,1,0) | 8 |
| (5,2,0,0,0) | 16 |
| (8,0,0,0,0) | 16 |

All eleven are primitive as every entry is positive and the total is16. The four zero-value atoms are precisely the atoms A,B,C,D of the previous fractional cover; the others have strictly positive value. Because v·(tx)=0 and v is nonnegative on every possible group of ordinary sum16, any partition attaining 2t groups must use only the four zero-face atoms. They use residue8 only in the pair (0,0,0,2,0). Thus if t is odd, no such partition exists.

The half-weight primal cover from the base example scales to a real feasible solution of objective2t; the residue-weighted dual upper bound is also2t. For even t, taking t/2 copies of each of the four face atoms is an integer partition into2t groups. For odd t, use an even (t−1) part with 2(t−1) groups and one remaining copy of primitive X. This constructs 2t−1 groups, matching the obstruction. The formulas follow.

## Exact verification

The following standard-library enumerator bounds and enumerates every candidate coordinate, checks the face values, parity and exact fractional cover. It does not sample t; the proof above applies to all positive integers t.

```python
from itertools import product
from fractions import Fraction
S=(2,3,7,8,10);X=(2,1,1,1,1);v=(2,3,-1,0,-6)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
A=[a for a in product(*(range(16//s+1) for s in S)) if dot(a,S)==16]
F={a for a in A if dot(a,v)==0}
assert len(A)==11 and len(F)==4 and all(dot(a,v)>=0 for a in A)
assert dot(X,v)==0 and dot(X,S)==32
assert F=={(0,0,0,2,0),(0,2,0,0,1),(1,0,2,0,0),(3,0,0,0,1)}
assert all(a[3]%2==0 for a in F)
assert tuple(sum(Fraction(a[j],2) for a in F) for j in range(5))==X
for a in A:print(a,dot(a,v))
print('11 atoms; zero face precisely 4 atoms, X orthogonal, odd 8 multiplicity excludes odd t')
```

Expected output:

```text
(0, 0, 0, 2, 0) 0
(0, 2, 0, 0, 1) 0
(0, 3, 1, 0, 0) 8
(1, 0, 2, 0, 0) 0
(1, 2, 0, 1, 0) 8
(2, 4, 0, 0, 0) 16
(3, 0, 0, 0, 1) 0
(3, 1, 1, 0, 0) 8
(4, 0, 0, 1, 0) 8
(5, 2, 0, 0, 0) 16
(8, 0, 0, 0, 0) 16
11 atoms; zero face precisely 4 atoms, X orthogonal, odd 8 multiplicity excludes odd t
```
