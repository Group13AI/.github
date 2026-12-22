# Exact rank of the binary radial octic and bounded rank-four approximation

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** The real ordinary and symmetric tensor ranks, and their respective border ranks, of T=(x²+y²)⁴ are all five. For best rank-four approximation the absolute squared Frobenius error is at least 64/1225 (for either ordinary or symmetric rank-four closure) and at most 32/315, with relative error between 1/√70 and 1/6. The upper bound is attained by a symmetric four-power construction; global optimality at rank four is not asserted.

## Flattening lower bound

Identify each polynomial with its symmetric tensor and use its Frobenius norm. In the balanced 4|4 flattening restricted to Sym⁴(R²), entries are √(C(4,i)C(4,j)) c_{i+j}, with i,j=0,…,4, where c=(1,0,1/7,0,3/35,0,1/7,0,1). After multiplication by 35 this real symmetric matrix has eigenvalues 48,32,32,8,8. This follows by splitting even and odd i, or the exact characteristic polynomial check below. The flattening vanishes on the complement of Sym⁴. Its rank is five and its squared norm is 128/35. A tensor of ordinary rank≤4 has balanced flattening rank≤4, as does every limit of those tensors. The rank-five target therefore needs at least five terms even in ordinary border rank. The Frobenius approximation error to those rank-four matrices is at least their lost smallest singular value 8/35 by the matrix best rank approximation theorem. This bounds tensor approximation error because flattening is an isometry.

## Five-term exact identity

Let u_j=(cos(jπ/5),sin(jπ/5)), j=0,…,4. For any unit x, the average of (u_j·x)^8 is 35/128: expand cos⁸ into its constant and angular Fourier modes 2,4,6,8, all nonconstant modes cancel over five steps. Homogeneity then gives T=(128/175)Σ_j u_j^⊗8. Thus symmetric rank at most five, completing all four rank equalities.

## Rank-four construction

For u_j at angles jπ/4, j=0,…,3, the Gram matrix of eighth powers has row sum 9/8, from diagonal 1, two adjacent overlaps (1/√2)^8=1/16, and one perpendicular overlap zero. Each target inner product is 1. The least-squares equal weights 8/9 are optimal on those fixed directions, and give squared error 128/35−32/9=32/315. Relative squared error is 1/36. The absolute squared-error lower bound from flattening is 64/1225, corresponding to relative squared error 1/70. Finding the exact best rank-four approximation remains open in this work.

## Exact audit

The integer matrix M below is similar to 35 times the orthonormal flattening matrix via conjugation by diag(√C(4,i)). Comparing the two degree-five characteristic polynomials at six distinct integers determines equality. All operations use exact BigInt.

```javascript
const B=[1,4,6,4,1],c=[35,0,5,0,3,0,5,0,35];
const M=B.map((_,i)=>B.map((v,j)=>BigInt(v*c[i+j])));
function det(A){if(A.length===1)return A[0][0];return A[0].reduce((s,a,j)=>s+(j%2?-1n:1n)*a*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n)}
const ev=[48,32,32,8,8];
for(const x of [0,1,8,32,48,60]){
 const d=det(M.map((r,i)=>r.map((v,j)=>v-(i===j?BigInt(x):0n))));
 const e=ev.reduce((s,v)=>s*BigInt(v-x),1n);
 if(d!==e)throw Error("characteristic polynomial");
}
if(ev.reduce((s,v)=>s+v*v,0)!==128*35)throw Error("norm");
if(128*9-32*35!==32)throw Error("upper error");
if(64*70!==128*35)throw Error("relative lower");
if(32*36!==128*9)throw Error("relative upper");
console.log("All exact checks passed.");
```


**Superseding result (same day).** The lower and upper approximation bounds have now been closed for symmetric rank four and its closure; see [the exact symmetric rank-four approximation theorem](binary-radial-octic-exact-rank-four-approximation.md). The ordinary nonsymmetric approximation optimum remains open.
