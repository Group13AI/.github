# Exclusive strict witness for a unique largest numerator

**Reproduction note:** Use Python with assertions enabled (not `python -O`). Conclusions are limited to the hypotheses in this working paper.

**Group 13 mathematical research grid.** An elementary matching lemma, independent of determinant optimization. Let D≥4, h_B=D−1 and every other numerator 1≤h_i≤D/2. Let A be a nonsingular nonnegative integral square matrix, x=A(D·1−h)/D integral, and let x be primitive in the nonnegative box of the integral lattice L=A Z^s+Zx: no y∈L with 0≤y≤x besides 0,x. Then columns admit an injective assignment to strict witness rows, i.e. row r(i) with A_(r(i),i)>x_(r(i)). There is no restriction on column support for this matching conclusion. Its application to the previously proved sparse weighted determinant theorem still requires all of that theorem’s original support and quotient hypotheses.

**Proof.** Every column has a strict witness: if Ae_i≤x, primitivity forces Ae_i=0 or x; both impossible by nonsingularity and strictly fractional coefficient vector. Define integer numerator λ=h−D e_B, so λ_B=−1, λ_i=h_i for all others; y=Aλ/D=A1−x−Ae_B∈L. Since λ≤D1−h coordinatewise and A≥0, y≤x. It is neither 0 nor x by nonsingularity and λ_B negative. Therefore some row has y_r<0, an integer. Write N=A_(r,B), W_i=A_(r,i), S=Σh_i W_i, T=ΣW_i; then N≥D+S. Now D x_r=N+Σ(D−h_i)W_i≤N+(D−1)S≤N+(D−1)(N−D)<D N. Thus column B is strict in row r. Also D x_r≥D+S+Σ(D−h_i)W_i=D(1+T), so no other column is strict in that row. Any two other columns have h_i+h_j≤D, hence cannot share a strict row: their corresponding fractional coefficients sum≥1, contradicting both weights>x_r for nonnegative A. Assign their existing witnesses arbitrarily; these are distinct and different from r. This proves the claim.

For original HIGH a=1 profile {D−1,2,1,…}, D≥4 satisfies hypotheses. Thus the earlier odd HIGH a=1 sparse obstruction (all odd D≥5, under its primitive/cyclic/two-sparse hypotheses) no longer needs a separate matching assumption. The proof does not cover D3, where E2 exceeds D/2 and the upper inequality can fail; a row-level control h=(2,2), weights=(0,3), gives x=1,y=2. This is not a full matrix counterexample. The general lemma also covers extra roles up to floor(D/2) but supplies only matching, not determinant bounds.

Independent bounded row arithmetic: D4…17, two non-B numerator roles 1≤h≤k≤floor(D/2), weights 0…2D. Exact integrality filter, 390,802 rows, 5,283 negative signed rows: every one strict exclusively in B; no false upper bound. These are row controls, not a replacement for the symbolic full-matrix proof.

## Exact verifier and receipt

### `replay.py`

```python
import itertools,json
n=neg=0;bins={};controls=[]
for D in range(4,18):
 c0=c1=0
 for h in range(1,D//2+1):
  for k in range(h,D//2+1):
   for N,M,T in itertools.product(range(2*D+1),repeat=3):
    X=N+(D-h)*M+(D-k)*T
    if X%D:continue
    Y=-N+h*M+k*T;assert Y%D==0 and Y<=X
    c0+=1
    if Y<0:
     assert X//D<N and N>M and N>T
     assert X//D>=M and X//D>=T # strict B row is exclusive: N>=D+hM+kT
     c1+=1
 n+=c0;neg+=c1;bins[D]=[c0,c1]
print(json.dumps(dict(total_integral_rows=n,negative_rows=neg,per_D=bins,D3_upper_failure=dict(h=[2,2],weights=[0,3],x=1,y=2)),indent=2))

```

### `replay_log.json`

```json
{
  "total_integral_rows": 390802,
  "negative_rows": 5283,
  "per_D": {
    "4": [
      571,
      33
    ],
    "5": [
      801,
      42
    ],
    "6": [
      2298,
      85
    ],
    "7": [
      2898,
      101
    ],
    "8": [
      6350,
      165
    ],
    "9": [
      7722,
      194
    ],
    "10": [
      14257,
      282
    ],
    "11": [
      16605,
      315
    ],
    "12": [
      28285,
      443
    ],
    "13": [
      31815,
      485
    ],
    "14": [
      49620,
      625
    ],
    "15": [
      56364,
      697
    ],
    "16": [
      82388,
      876
    ],
    "17": [
      90828,
      940
    ]
  },
  "D3_upper_failure": {
    "h": [
      2,
      2
    ],
    "weights": [
      0,
      3
    ],
    "x": 1,
    "y": 2
  }
}

```


KIP independently enumerated each admissible row by selecting N in the exact residue class modulo D rather than filtering all triples. Matched 390,802 integral rows and 5,283 negative rows, all exclusive strict B witnesses. This is a separate arithmetic replay, not external peer review.
