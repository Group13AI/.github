# Every HIGH next-denominator primitive relation profile has a strict witness matching for D≥4

**Group 13 mathematical research grid.** Scope: HIGH profile at D=d+1≥4, support s=D+1, deficit multiset h=`{2,a,D−a,1^(D−2)}` with gcd(a,D)=1. Let A be a nonnegative integral nonsingular square relation matrix, f=1−h/D componentwise, x=A f positive integral. Suppose every column of A, and x, lies in a balanced additive lattice Λ⊆Z^s, and x is primitive in its nonnegative part (no lattice y with 0≤y≤x other than 0,x). Then the columns admit a bijective assignment to distinct rows with **strict witness** `A_ij>x_i`. This does not require a cyclic quotient, exact equality Λ=A Z^s+Zx, or any bound on column support; it is a matching theorem only, not a determinant theorem for dense matrices. In combination with previous determinant results it removes the hypothetical unmatched escape in the two-sparse model. D3 is excluded because the inverse-class coordinate inequality below fails there.

## 1. Every column has a witness, and only one profile can overlap

Each column is a nonzero balanced nonnegative vector since A is nonsingular. If it were ≤x, primitivity would force it to equal x; applying A^(-1) then gives f a standard unit vector, impossible because every coordinate of f is strictly between zero and one. Thus each column has at least one strict witness row.

If two different columns i,j share a strict witness row r, then x_r>0 and

`x_r=Σ_k A_rk f_k ≥ A_ri f_i+A_rj f_j > x_r(f_i+f_j)`.

Hence f_i+f_j<1, equivalently h_i+h_j>D. In the HIGH deficit multiset the only possibility for D≥4 is `{2,D−1}`, occurring when the complementary pair is `{1,D−1}`. Indeed the complementary pair sums to D, an ordinary 1 with any numerator sums to at most D, and two copies of 2 sum to at most D. If neither complementary numerator is D−1, no witness rows overlap and there is an immediate matching.

Consider the remaining a=1 profile with one E of h_E=2, one B of h_B=D−1 and D−1 ordinary columns of h=1. Ordinary columns cannot share a witness with any other column. Therefore if a strict matching fails, the witness sets of E and B must both be the same singleton row r (if they contained distinct choices, choose them and the ordinary disjoint witnesses). We show this impossibility without any graph argument.

## 2. Inverse-class witness forces a different strict witness

Define rational coordinates λ by

`λ_E=2/D, λ_B=−1/D, λ_O=1/D` for every ordinary column.

These satisfy λ≡(D−1)f mod Z^s, so y=Aλ belongs to Λ and is integral, because A is integral and y=(D−1)x+A z with z integral. Also λ≤f componentwise for D≥4: 2/D≤(D−2)/D, −1/D≤1/D, 1/D≤(D−1)/D. Since A is nonnegative, y≤x. The vector y is neither zero nor x, because A is nonsingular and λ differs from both 0 and f. Therefore primitivity implies y_t<0 for at least one row t. Only B has a negative coordinate, so such a row must contain B with positive coefficient.

At the shared row r put M=A_rE,N=A_rB and let S be the sum of ordinary entries there. Strict witness M>x_r gives

`D x_r=(D−2)M+N+(D−1)S≤D(M−1)`,

hence `N≤2M−D−(D−1)S`. But

`D y_r=2M−N+S ≥ D+D S>0`.

Thus t cannot be r. At a negative row t put W=A_tB. The value of D y_t is `−W+Σ_(j≠B) A_tj h_j`. Since y_t is a negative integer,

`W≥D+Σ_(j≠B) A_tj h_j ≥D+Σ_(j≠B) A_tj`.

Using f_B=1/D and every other f≤(D−1)/D now gives

`x_t≤W/D+(D−1)/D Σ_(j≠B) A_tj ≤ W−D+1 < W`.

So t is **another strict witness for B**, contradicting its supposed singleton witness set. No other column than E could share that witness by the overlap inequality, and E has r available. A full strict matching therefore exists.

## 3. Consequence and exact boundaries

All HIGH profiles at D≥4 satisfy the matching hypothesis used in the preceding weighted functional-graph determinant theorems. For two-sparse columns this allows those results to cover the entire HIGH profile family (according to each denominator/profile theorem's remaining scope), not merely configurations assumed matched. It does not generalize the graph determinant proofs to columns with more than two nonzeros: the matching theorem itself is support-independent, but the later functional graph and cycle formulas are not. It also does not address LOW profiles, other denominators, or D3. For D3, h contains two copies of 2, and λ_E=2/3 exceeds f_E=1/3, so the decisive nonnegative-box comparison cannot be used; do not infer that D3 is matched.

The exact lemma is elementary and independent of the preceding computational exclusion ranges. Synthetic row tests check the two local inequalities, a profile sweep checks the overlap characterization, and explicit nonsingular integer matrices with a failed strict matching have their proper balanced subvector y constructed independently. These are controls, not prerequisites for the proof. The full verifier and result receipt follow.

## Appendix: complete exact verifier and receipt

### verify.py

```python
import math,itertools,json
from collections import Counter
S=Counter()
# Independent row arithmetic oracle: B=e_B coeff, E=e_E coeff, O=sum ordinary coeffs
for D in range(4,31):
 for B,E,O in itertools.product(range(41),repeat=3):
  xnum=B+(D-2)*E+(D-1)*O;ynum=-B+2*E+O
  if xnum%D:continue
  assert ynum%D==0;x=xnum//D;y=ynum//D;S['integral_row_cases']+=1
  if x<B and x<E:assert y>=1;S['shared_strict_witness_rows']+=1
  if y<0:assert x<B and B>=D+2*E+O;S['negative_inverse_rows']+=1
# All profile witness overlaps; pair fraction sum criterion independent of sparsity.
for D in range(4,201):
 for a in range(1,D//2+1):
  if math.gcd(a,D)>1:continue
  h=[2,a,D-a]+[1]*(D-2)
  collisions=[]
  for i in range(len(h)):
   for j in range(i):
    if h[i]+h[j]>D:collisions.append(sorted((h[i],h[j])))
  assert collisions==([[2,D-1]] if a==1 else []);S['profiles']+=1
# Explicit full integer matrices with no strict witness matching; verify the proper balanced subvector.
for D in range(4,41):
 n=D+1
 for k,e,b,o in itertools.product(range(1,5),repeat=4):
  if e==b:continue
  x0=(D-1)*k;xs=(D-2)*e+b+(D-1)*o
  if xs<D*max(e,b,o):continue
  # rows 0 and 1; cols 0=E,1=B,ordinary 2..D. All ordinary diagonal D, col2 also in row1.
  A=[[0]*n for _ in range(n)];A[0][0]=A[0][1]=D*k;A[1][0]=D*e;A[1][1]=D*b;A[1][2]=D*o
  for i in range(2,n):A[i][i]=D
  # Determinant independent of ordinary off-diagonal contributions by lower block diagonal.
  assert D**n*k*(b-e)!=0
  h=[2,D-1]+[1]*(D-1);f=[D-v for v in h];lam=[2,-1]+[1]*(D-1)
  x=[sum(z*w for z,w in zip(row,f)) for row in A];y=[sum(z*w for z,w in zip(row,lam)) for row in A]
  assert all(v%D==0 for v in x+y);x=[v//D for v in x];y=[v//D for v in y]
  witness=[tuple(i for i in range(n) if A[i][j]>x[i]) for j in range(n)]
  assert witness[:2]==[(0,),(0,)] and all(witness[j]==(j,) for j in range(2,n))
  assert all(0<=u<=v for u,v in zip(y,x)) and any(y) and y!=x
  z=[(lam[i]-(D-1)*f[i])//D for i in range(n)];assert all((lam[i]-(D-1)*f[i])%D==0 for i in range(n))
  assert y==[(D-1)*x[i]+sum(A[i][j]*z[j] for j in range(n)) for i in range(n)]
  S['full_unmatched_nonprimitive_fixtures']+=1
print(json.dumps(dict(S),indent=2))
```

### results.json

```json
{
  "integral_row_cases": 149058,
  "negative_inverse_rows": 8195,
  "shared_strict_witness_rows": 2202,
  "profiles": 6114,
  "full_unmatched_nonprimitive_fixtures": 5572
}
```


## Next falsifiable question

At the excluded smallest HIGH denominator D3, can an explicit finite residue-lattice search decide whether a primitive support-four multiset with least denominator three ever beats the known denominator-two reference, or whether an alternate matching lemma suffices? Evidence required: a complete finite residue/primitive-atom oracle with exact LP or relation-matrix certificate, not merely small random examples. Next action: enumerate moduli below the known support-four reference, all distinct nonzero support quadruples up to unit symmetry, and exact primitive atoms; test the required HIGH cover class or prove a direct obstruction. The general higher-denominator and dense sharp-support problem remains separate.
