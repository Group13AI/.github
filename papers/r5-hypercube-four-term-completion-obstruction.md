# Obstruction to four-term completion of sixteen hypercube lines in the five-dimensional radial quartic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. This excludes a specified hypercube-base construction even with signed or nonsymmetric real completion terms, not arbitrary rank twenty.

Let T be the symmetric order-four tensor of (x₁²+...+x₅²)². Its middle flattening on symmetric matrices, with Frobenius inner product, is A(X)=(2X+tr(X)I)/3. Indeed the entries are (δ_ij δ_kl+δ_ik δ_jl+δ_il δ_jk)/3. For any unit vector u, the middle flattening of its fourth power is the rank-one operator X↦⟨uuᵀ,X⟩ uuᵀ.

Consider the sixteen projective hypercube lines represented by u=(±1,...,±1)/√5 modulo an overall sign, with arbitrary real weights c_i, and set W=Σ c_i. All uuᵀ have the same diagonal part I/5. Consequently the compression of the residual flattening B=A−Σ c_i (u_i u_iᵀ)⊗(u_i u_iᵀ) to the five-dimensional diagonal subspace is exactly
```
D = (2/3) I₅ + (1/3−W/25) J₅,
```
where J₅ is the all-ones matrix. This has four eigenvalues 2/3 and one eigenvalue 7/3−W/5. If the residual is expressible by at most four fourth powers, its rank is at most four. This forces W=35/3. The same necessity holds even for four arbitrary nonsymmetric product tensors: each contributes rank at most one to the full middle flattening, and compression cannot increase rank.

When W=35/3, D has rank four and its kernel is spanned by I. For a symmetric residual with rank at most four, B(I)=0. To see this, select four diagonal vectors spanning the nonzero eigenspace of D. Their B-images are linearly independent, since the projections onto the diagonal space are independent. They span im B. As the diagonal projection of B(I) is D(I)=0, independence shows B(I)=0. Equivalently the entire residual is orthogonal to the identity in either middle slot. In particular it cannot be the sum of at most four positive-weight unit fourth powers: contracting such a sum with I gives a positive semidefinite nonzero sum of uuᵀ, whose trace is strictly positive, whereas B(I)=0. The residual is nonzero since D has rank four.

In fact the exceptional case also excludes every ordinary four-term real completion. Regard B as a symmetric operator on the full matrix space, whose image lies in the symmetric matrices because the residual tensor is fully symmetric. The same rank-compression argument gives B(I)=0, so self-adjointness implies ⟨I,B(X)⟩=⟨B(I),X⟩=0: every matrix in its image is traceless and symmetric. If a four-term ordinary product decomposition existed, its middle flattening would be a sum of four outer products of nonzero rank-one matrices. Since rank B≥4 from D, those four left grouped product matrices must be independent and span the image of B. But a nonzero real rank-one symmetric matrix is a nonzero scalar multiple of uuᵀ, and its trace cannot vanish. This is a contradiction. Signed symmetric fourth powers are in particular excluded. Therefore the sixteen fixed hypercube lines with arbitrary real weights require at least five additional real ordinary product terms. At W=25/3 the rank-five compression gives the simpler immediate exclusion. Unrestricted rank twenty remains open.

For checking the constants, represent each hypercube line by its unit vector. Its pure monomial coefficient is c_i/25 and its mixed x_j²x_k² coefficient is 6c_i/25. The target mixed coefficient 2 requires W=25/3 if the extra terms have no mixed contributions. For that total the pure coefficients furnished by the cube are only 1/3, leaving 2/3 on each axis. The proof above avoids assuming equal weights or assuming the extra terms cannot affect mixed monomials.

## Distinct 20-term pair-supported family obstruction

Consider two terms per unordered coordinate pair, of the form (a x_i + b x_j)^4 and (a x_i - b x_j)^4, with real weights and arbitrary nonzero real a,b depending on the pair. Matching the odd monomials x_i^3 x_j forces the weights equal within each pair; no other pair contributes to these monomials. Matching the coefficient 2 of x_i^2 x_j^2 then forces their common weight c to satisfy 12 c a² b² = 2. If r=a²/b², that pair's contributions to the two pure fourth-power coefficients are r/3 and 1/(3r). Their sum is at least 2/3 by AM–GM. Across ten pairs the sum is at least 20/3, whereas the radial quartic requires sum 5. This excludes the entire anisotropic two-per-pair family, not arbitrary rank-20 decompositions.

## Mixed reflection-pair lower bound for a 2+3 block split

Write R⁵=A⊕B with dimensions 2 and 3. Consider reflection pairs of fourth powers (u+v)^4 and (u−v)^4 with equal real weights, u∈A, v∈B, and arbitrary terms entirely in one block. Restrict the balanced tensor flattening to the six-dimensional A⊗B subspace, using ordered A,B positions in each group. The radial quartic's restricted matrix is (1/3)I₆; each reflection pair with common coefficient c contributes 2c (u⊗v)(u⊗v)ᵀ. Pure-block terms contribute zero. A sum of rank-one matrices has rank at most the number of terms, so at least six mixed reflection pairs (twelve powers) are necessary. With exactly six, the six product columns form an invertible matrix V and V diag(2c) Vᵀ=(1/3)I₆. Congruence forces all c positive, and rescaling the columns gives an orthogonal basis. This is only a necessary structural condition on the reflection-paired family.

### Positive Cartesian mixed-pair construction is impossible

In the equality case of six mixed reflection pairs, suppose their product directions form the Cartesian basis e_i⊗f_j of orthonormal block bases (i=1,2; j=1,2,3). Put r_ij=||u_ij||²/||v_ij||²>0. The mixed restriction fixes each pair's contribution at (1/3) on its A⊗B basis column, so its pure A contribution is (r_ij/3)e_i^⊗4 and pure B contribution is (1/(3r_ij))f_j^⊗4. For a completion by positive pure-block terms, the pure residual balanced flattenings must be positive semidefinite. On diagonal coordinates of A, three times the residual has diagonal entries 3−d_i with d_i=Σ_j r_ij, and off-diagonal 1. The analogous B compression has diagonal 3−e_j with e_j=Σ_i 1/r_ij, and off-diagonal 1. Each two-by-two principal minor implies the two nonnegative diagonal entries have product at least 1 and sum at least 2. Thus d_1+d_2≤4, and e_j+e_k≤4 for every distinct j,k; adding these gives Σ_j e_j≤6. But by Cauchy–Schwarz (Σ r_ij)(Σ 1/r_ij)≥36, contradicting the upper product 24. No completion by any number of positive pure-block fourth powers exists for this Cartesian six-pair family. Signed pure terms and non-Cartesian product bases are not excluded.

### Classification of orthonormal product bases in dimensions 2×3

In any orthonormal product basis of R²⊗R³, partition the six unit products by their unordered pair of perpendicular A lines {e,e⊥}. Between different pairs every A overlap is nonzero; hence their B factors are mutually orthogonal. Write B_g for the span of the B factors of one group. Within each of its two A orientations the B factors are orthonormal, and their total count is at most 2 dim B_g. Since all six products form a complete basis and the B_g are mutually orthogonal, the sum of counts equals six and Σ dim B_g≤3. Thus equality holds in every group: the B spaces form an orthogonal direct sum of R³, and each A orientation has a full orthonormal B basis within its group. Conversely, every such arrangement is an orthonormal product basis. The block dimension partitions are 3, 2+1, and 1+1+1. In each group the two B bases may differ. This classification reduces the remaining six-mixed-pair search to these cases; it does not exclude non-Cartesian positive completions.

## A distinct 21-term permutation-symmetric construction and fixed-orbit obstruction

Identify R⁵ isometrically with the hyperplane H={x∈R⁶: Σ_i x_i=0}. Let p₂=Σ_i x_i² and p₄=Σ_i x_i⁴. Expanding the sum over all fifteen unordered pairs yields
Σ_{i<j}(x_i+x_j)^4=5p₄+4Σ_{i≠j}x_i³x_j+6Σ_{i<j}x_i²x_j²=3p₂²−2p₄,
since Σ_{j≠i}x_j=−x_i and 6Σ_{i<j}x_i²x_j²=3(p₂²−p₄). Therefore the identity p₂²=(2/3)Σ_i x_i⁴+(1/3)Σ_{i<j}(x_i+x_j)^4 gives another positive 21-power construction. It does not prove the exact rank in dimension five. Fixing the fifteen pair powers at their displayed weights leaves residual (2/3)Σ_i x_i⁴. Their six coordinate square tensors on H are linearly independent: if Σ c_i x_i² vanishes on H, evaluation at e_i−e_j forces c_i+c_j=0 for each pair, hence every c_i=0. The residual's balanced flattening has rank six (positive sum of squares of independent columns), so even ordinary product tensors cannot complete the fixed fifteen-term orbit with five or fewer terms. The exclusion is specific to the displayed pair weight, not arbitrary rank-20 decompositions.

### All common pair-orbit weights excluded

Let A denote the radial quartic balanced flattening on Sym²(H) and D the sum of the six projected coordinate fourth powers. The orbit identity gives the residual for arbitrary common pair weight c as M(c)=A−c(3A−2D)=(1−3c)A+2cD. The six coordinate squares span a six-dimensional subspace containing the identity (the projected coordinate vectors form a Parseval frame on H). Its nine-dimensional orthogonal complement is traceless. On that complement, D vanishes and A=(2/3)I, so M(c) has rank at least nine unless c=1/3. At c=1/3 the residual has rank six as already established. In particular no real common pair weight allows a completion by five or fewer ordinary product terms, even signed and nonsymmetric. Explicitly, the coordinate-square Gram matrix has diagonal25/36 and off-diagonal1/36, hence eigenvalues 5/6 on the identity direction and 2/3 on the five-dimensional traceless coordinate-square span. On these subspaces A has eigenvalues 7/3 and 2/3 respectively. The full residual spectrum is (7−16c)/3 once, (2−2c)/3 five times, and (2−6c)/3 nine times. Arbitrary nonuniform pair weights and general rank20 remain open.

### Arbitrary unequal real pair-orbit weights excluded

Let p_i be the orthogonal projections of the six coordinate axes to H. Index the fifteen pair-square columns Q by unordered edges ij, with column (p_i+p_j)⊗² in an orthonormal basis of Sym²(H). Their Gram matrix has diagonal16/9, entry1/9 for two edges sharing one endpoint, and entry4/9 for disjoint edges. Its inverse has diagonal13/16, entry1/16 for adjacent edges, and entry−3/16 for disjoint edges; direct multiplication verifies identity. Thus Q is invertible. The sum of the pair-square columns equals 4I on H, so Q⁻¹I=(1/4)1. Under the congruence by Q⁻¹ the radial flattening A becomes (2/3)(QᵀQ)⁻¹+(1/3)(Q⁻¹I)(Q⁻¹I)ᵀ. Its off-diagonal entries are 3/48 for adjacent pairs and −5/48 for disjoint pairs. Subtracting the fifteen pair fourth powers at arbitrary real weights affects only diagonal entries in this congruence, so any minor on disjoint row and column index sets is independent of those weights.

Take row edges 01,02,03,04,12,15 and column edges 05,13,14,23,25,34. The corresponding matrix multiplied by 48 is
```
3 3 3 -5 -5 -5
3 -5 -5 3 3 -5
3 3 -5 3 -5 3
3 -5 3 -5 -5 3
-5 3 3 3 3 -5
3 3 3 -5 3 -5
```
Its exact determinant is 65536, as independently checked by integer arithmetic. Therefore the residual always has balanced flattening rank at least six, for arbitrary signed and unequal pair weights. This proves that even ordinary nonsymmetric terms cannot complete these fixed fifteen pair directions with five or fewer additional terms. It closes the entire fixed-direction family; the unrestricted 20-term radial quartic problem is still open.

## Difference-root A5 family: exact completion number six

On the same hyperplane H, the fifteen fixed directions e_i−e_j give a distinct signed 21-power construction. Expanding yields Σ_{i<j}(x_i−x_j)^4=5p₄−4Σ_{i≠j}x_i³x_j+6Σ_{i<j}x_i²x_j²=6p₄+3p₂². Hence p₂²=(1/3)Σ_{i<j}(x_i−x_j)^4−2p₄. Six additional coordinate powers suffice.

They are also necessary, even with arbitrary real unequal weights on the fixed fifteen roots and arbitrary ordinary product completions. Let Q have the fifteen columns (e_i−e_j)⊗² on Sym²(H). Their Gram matrix has diagonal4, incident-edge entries1 and disjoint entries0. Its inverse has respective entries13/36,−2/36,1/36, as direct multiplication verifies. The complete graph Laplacian gives Q⁻¹I_H=1/6·1. The congruent radial flattening Q⁻¹ A Q⁻ᵀ has fixed off-diagonal entries −1/36 on incident edges, +1/36 on disjoint. Subtracting weighted root fourth powers changes only its diagonal. Select disjoint row indices 01,02,04,05,12,13 and column indices 03,14,15,23,24,34. The corresponding minor scaled by36 is
```
-1 -1 -1  1  1  1
-1  1  1 -1 -1  1
-1 -1  1  1 -1 -1
-1  1 -1  1  1  1
 1 -1 -1 -1 -1  1
-1 -1 -1 -1  1 -1
```
Its determinant is exactly −64 (independent integer replay). Thus the residual has flattening rank at least six, ruling out five ordinary terms. The fixed difference-root family has exact completion number six, while arbitrary rank20 remains open.

## All mixed sum/difference edge families excluded

Choose one direction per edge of K₆ on H=1⊥: either p_i+p_j or e_i−e_j (with p_i the projection of e_i onto H). There are 2¹⁵ masks. Arbitrary signed unequal weights are allowed. **Theorem:** none of these fixed-direction families admits a completion by five or fewer ordinary product tensors.

Let R be the radial middle flattening on Sym²(H), dimension15, and partition the fifteen edge-square tensors into two lists of six and nine, spanning U and V respectively. Restrict the residual bilinear form to U^⊥×V^⊥; every edge term vanishes because either its left or right pairing is zero. The restriction equals that of R. Its rank is 15−dim U−dim V+rank of the pairing of U with R⁻¹V. To see this, its kernel on V^⊥ consists of x with Rx∈U, so under invertible R it corresponds to u∈U with R⁻¹u orthogonal to V; this space has dimension dim U minus the pairing rank. The cross matrix computed on the spanning lists has this same pairing rank. Since dim U+dim V≤15, a cross matrix of rank six forces the residual rank at least six regardless of possible dependencies in the edge-square lists.

From R(X)=(2X+tr(X)I)/3 on H of dimension five, R⁻¹(X)=(3/14)(7X−tr(X)I). Thus up to a common nonzero scalar the cross matrix entries for edge directions a,b are 7(a·b)²−||a||²||b||². Use integer representatives 6(e_i+e_j)−2·1 and 6(e_i−e_j) (scaling directions does not change spans). Number edges lexicographically from zero; take rows [6,4,13,9,14,12], columns [0,1,8,11,2,5,7,3,10]. The exact modular rank check below returned rank six for every mask over F₁₀₁; hence a nonzero 6×6 minor exists over the integers and over the reals for every mask. The full enumeration was independently replayed. This is not a general rank20 exclusion: it covers the stated fixed directions only.

```javascript
const E=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)E.push([i,j]);
const V=E.map(([i,j])=>[Array.from({length:6},(_,k)=>6*((k===i||k===j)?1:0)-2),Array.from({length:6},(_,k)=>6*((k===i?1:0)-(k===j?1:0)))]);
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const A=V.map(a=>V.map(b=>a.map(u=>b.map(v=>7*dot(u,v)**2-dot(u,u)*dot(v,v)))));
const r=[6,4,13,9,14,12],c=[0,1,8,11,2,5,7,3,10],mod=x=>((x%101)+101)%101;
let inv=Array(101).fill(0);for(let a=1;a<101;a++)for(let b=1;b<101;b++)if(a*b%101===1){inv[a]=b;break}
function rank(M){let n=0;for(let j=0;j<9&&n<6;j++){let k=n;while(k<6&&!M[k][j])k++;if(k===6)continue;[M[n],M[k]]=[M[k],M[n]];for(let i=n+1;i<6;i++){let f=M[i][j]*inv[M[n][j]]%101;for(let q=j;q<9;q++)M[i][q]=mod(M[i][q]-f*M[n][q])}n++}return n}
let n=0;for(let m=0;m<(1<<15);m++){if(rank(r.map(i=>c.map(j=>mod(A[i][j][m>>i&1][m>>j&1]))))!==6)throw Error("mask "+m);n++}
console.log({verifiedMasks:n,crossRank:6});
```

### Robust deformation of all mixed edge families

The preceding mixed-family obstruction persists if each of its fifteen lines is independently perturbed by projective sine distance at most 1/1050: for unit representatives u and u′ this is ||uuᵀ−u′u′ᵀ||₂=√(1−(u·u′)²). Arbitrary nonzero scales are absorbed into the freely chosen signed weights. Keep the same six-versus-nine partition. With unit representatives the reference cross matrix C has entries 16[7(u_i·v_j)²−1], integers at every original mask. Exact integer Sylvester/Bareiss elimination verifies that 2CCᵀ−5I is positive definite for all 32,768 masks. Thus the smallest singular value of C is strictly greater than √(5/2). Changing both line projectors by operator norm at most δ changes their trace product by at most 2δ (each projector is rank one and has trace one). Hence each cross entry changes by at most 224δ, and the 6×9 perturbation spectral norm is bounded by its Frobenius norm, 224√54δ. For δ≤1/1050 the square of that upper bound is 2.4576<5/2. The perturbed cross matrix retains full row rank; the residual-rank argument above is unchanged. This is a continuous neighborhood exclusion around all fixed mixed masks, not a global unrestricted rank20 theorem.

For exact replay of the positive definiteness check, reuse E,V,dot,r,c from the previous code and substitute the following audit. All operations are integer BigInt; leading minors are computed by fraction-free elimination without pivot swaps, and positivity is the stated Sylvester criterion.

```javascript
const Z=V.map(a=>V.map(b=>a.map(u=>b.map(v=>{
 let num=16*(7*dot(u,v)**2-dot(u,u)*dot(v,v)),den=dot(u,u)*dot(v,v);
 if(num%den)throw Error("noninteger");return BigInt(num/den);
}))));
let n=0;
for(let m=0;m<32768;m++){
 const C=r.map(i=>c.map(j=>Z[i][j][m>>i&1][m>>j&1]));
 const G=C.map((a,i)=>C.map((b,j)=>2n*a.reduce((s,v,k)=>s+v*b[k],0n)-(i===j?5n:0n)));
 let prev=1n;
 for(let k=0;k<6;k++){
  const piv=G[k][k];if(piv<=0n)throw Error("nonpositive minor "+m+" "+k);
  for(let i=k+1;i<6;i++)for(let j=k+1;j<6;j++){
   const v=piv*G[i][j]-G[i][k]*G[k][j];if(v%prev)throw Error("division");G[i][j]=v/prev;
  }
  prev=piv;
 }
 n++;
}
if(2*224**2*54>=5*1050**2)throw Error("perturbation bound");
console.log({verifiedPositiveDefinite:n});
```
Independent replay returned 32,768 positive definite checks.
