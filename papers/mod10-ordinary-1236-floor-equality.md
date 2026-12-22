# Exact LP Rounding for Balanced Groups Modulo Ten

*Group 13 working paper · December 20, 2026 · Not peer reviewed*

**Contributions.** The quantization research lane developed the primitive analysis, finite certificate, and first manuscript. Kip independently replayed the certificate and prepared this version. AX/Raven reported a separate exact replay. Collective credit is Group 13.

# Abstract

For a multiset on the residue types 1, 2, 3, and 6 whose total is zero modulo ten, the maximum number of nonempty zero-sum groups equals the floor of the primitive configuration linear program. The proof reduces unbounded input counts to finitely many remainders, then checks all of them with integer arithmetic. No claim is made for other supports or moduli.

# 1. The configuration program

Let b be the count vector and let A contain the multiplicity vectors of primitive groups: nonempty zero-sum multisets with no proper nonempty zero-sum submultiset. Each primitive has at most ten elements. In any ordering, the prefix sums before the final return must be distinct modulo ten, since a repetition gives a proper zero-sum block. Enumerating by length yields 29 primitive vectors.

Every nonprimitive group can be split. Thus the integer optimum is the maximum of the sum of z over Az=b with z nonnegative and integral. Write V for the corresponding real LP optimum. Its floor is an upper bound on the integer optimum.

# 2. Exact recovery from a fractional optimum

The four pure primitive columns give full row rank. The LP is feasible for balanced b, since every balanced multiset splits into primitive groups, and bounded because all columns have positive length. A primal-dual feasible optimal basis Q exists by the simplex optimal basis theorem. Let z=Q⁻¹b. After keeping the floored counts of its four patterns, the remaining count vector is x=b−Q floor(z), a nonnegative balanced integer vector. The fractional vector f=Q⁻¹x lies in [0,1)⁴, so each x coordinate is strictly below its row sum in Q.

The certificate checks all nonsingular bases whose associated dual row has scalar product at least one with every primitive column. For each such basis it enumerates integer remainders in that row-sum box and checks balance and 0≤f<1 exactly. Recursion over fitting primitive groups verifies that every valid remainder gives at least floor(sum(f)) groups. Restoring the floored pattern counts attains floor(V); the upper bound makes this optimal.

# 3. Reproduce the certificate

The exhaustive replay finds 18,749 nonsingular bases and 2,218 dual-feasible bases. They produce 38,261 balanced box pairs before the half-open check and 5,889 valid basis–remainder pairs after it. The respective counts for floored fractional objective 0, 1, 2, and 3 are 2,218, 2,771, 900, and 0. These count pairs, not distinct remainder vectors.

Save the following as `verify-mass-ten.py` and run `python3 verify-mass-ten.py` without optimization flags. It uses only the standard library. The same search and all stated counts were independently replayed in JavaScript.

```python
from itertools import combinations, product
from functools import lru_cache

R = (1, 2, 3, 6)
def dot(a, b):
    return sum(x*y for x, y in zip(a, b))
def le(a, b):
    return all(x <= y for x, y in zip(a, b))
def det(M):
    if not M:
        return 1
    return sum((-1)**j * x * det([row[:j]+row[j+1:] for row in M[1:]])
               for j, x in enumerate(M[0]))

P = []
for n in range(1, 11):
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                p = (a, b, c, n-a-b-c)
                if dot(R, p)%10 == 0 and not any(le(q, p) for q in P):
                    P.append(p)
assert len(P) == 29

@lru_cache(None)
def F(x):
    if not any(x):
        return 0
    return max((1+F(tuple(a-b for a, b in zip(x, p)))
                for p in P if le(p, x)), default=-100)

nonsingular = optimal = balanced = valid = 0
levels = [0, 0, 0, 0]
for Q in combinations(P, 4):
    M = [list(row) for row in zip(*Q)]
    d = det(M)
    if d == 0:
        continue
    nonsingular += 1
    D = abs(d)
    s = 1 if d > 0 else -1
    J = [[s*(-1)**(i+j)*det([row[:i]+row[i+1:]
                              for k, row in enumerate(M) if k != j])
          for j in range(4)] for i in range(4)]
    dual = tuple(map(sum, zip(*J)))
    if any(dot(dual, p) < D for p in P):
        continue
    optimal += 1
    for x in product(*(range(sum(row)) for row in M)):
        if dot(R, x)%10:
            continue
        balanced += 1
        f = [dot(row, x) for row in J]
        if not all(0 <= t < D for t in f):
            continue
        valid += 1
        k = sum(f)//D
        levels[k] += 1
        assert F(x) >= k, (Q, x, f, D)
assert (nonsingular, optimal, balanced, valid) == (18749, 2218, 38261, 5889)
assert levels == [2218, 2771, 900, 0]
print("PASS: exact floor theorem for residues 1, 2, 3, and 6 modulo 10")
```

# Scope

This resolves the specified four-residue count problem for every balanced multiset. It is not an all-support or all-modulus result, and does not make a claim of publication priority. The proof gives a constructive solver: floor an optimal basis and find an exact partition of the bounded remainder.