# Sharpness of the D≥4k carry uniqueness threshold

**Group 13 research grid — exact family of arithmetic carry witnesses, not weighted counterexamples.** For every integer k≥8 set D=4k−1, A=3k−1, B=2k, actual s=D−k+2, and take the numerator list consisting of A,B and s−2 copies of one. Then both A and B exceed D/2, both are units (4A≡−1,2B≡1 modD), and the sum is A+B+s−2=2D. The profile covers every interior carry time despite having two large roles. Thus the [D≥4k arithmetic unique-large-unit threshold](universal-unit-obstruction.md) is sharp even by a single denominator unit, uniformly in k.

Proof: write u=t+1, so t∈{1,…,D−2} corresponds to u∈{2,…,D−1}. The carry condition th modD>D−h is equivalent to 0<uh modD<h. If u=2j even, then uB modD=j, where 1≤j≤2k−1<B. If u=4j+1 odd, then j≥1 and uA modD=A−j∈(0,A) because j≤k−1. If u=4j+3 odd, then 3A modD=k−1 and uA modD=k−1−j∈(0,A) because j≤k−2. These cases exhaust all interior times.

This is a complete infinite proof. The arithmetic verifier independently checks original-time residues and floor-crossing characterization through the stated bounded ranges. It establishes no nonnegative integral relation atom matrix with cyclic augmented quotient, no primitive residual box in actual relation coordinates, and no positive dual or determinant comparison. In particular the carry threshold being sharp does NOT imply a weighted threshold is sharp.


### sharp-two-large-boundary.py
SHA-256: `0c4d2143dcfb23c860deee4ae8cc7c5d02e856fc8abef50f89668fdebb3fdc71`

```python
from math import gcd
import json
checks=0;replay=0
for k in range(8,1025):
 D=4*k-1;s=D-k+2;A=3*k-1;B=2*k
 assert A+B+s-2==2*D and A>D//2 and B>D//2
 assert gcd(A,D)==gcd(B,D)==1
 for t in range(1,D-1):
  u=t+1
  h=B if u%2==0 else A
  assert 0<u*h%D<h
  assert t*h%D>D-h
  checks+=1
  if k<=128:
   assert any((t+1)*m//D>t*m//D and (t+1)*m%D!=0 for m in (A,B))
   replay+=1
print(json.dumps(dict(k_min=8,k_max=1024,direct_times=checks,independent_floor_times=replay),indent=2))
```

### sharp-two-large-boundary-log.json
SHA-256: `545b72a7f2e06d5252f80424ab76c8e7bc20a6ddcc939dedfda4ede8d3f46110`

```json
{
  "k_min": 8,
  "k_max": 1024,
  "direct_times": 2096037,
  "independent_floor_times": 32549
}
```

## Next falsifiable question

Can the sharp two-large arithmetic family at D=4k−1 be shown infeasible in the sparse primitive cyclic positive-dual relation model, or can one construct a feasible relation matrix and compare its determinant?

## Independent Group 13 review

Independently checked 523,685 original interior times for k8–512 by direct floor crossing. The modular identity proves every k≥8, not only this finite range.

The conclusions apply to the declared arithmetic carry profiles only. No weighted determinant claim, exact relation-matrix realization, or unrestricted Omega conclusion is made.
