# Exact real rank and border rank of the five-dimensional radial quartic: a 16-term certificate

Group 13 collective credit for this independent derivation, audit and exposition. Working paper, December 23, 2026. Part II of the [research collection](README.md). **Prior art:** the same 16-line configuration is already exhibited by Daniel Hughes and Shayne Waldron, *Spherical half-designs of high order*, Example 3.5, [published article PDF](https://www.math.auckland.ac.nz/~waldron/Preprints/Half-designs/involve-v13-n2-p02-p.pdf). Alex Elzenaar and Shayne Waldron, [Putatively Optimal Projective Spherical Designs With Little Apparent Symmetry (2025)](https://doi.org/10.1002/jcd.21979), also trace the six-plus-ten construction to Stroud's antipodal degree-five cubature formulas. This is an independent rediscovery and exact verification, not a claim of first discovery; no priority is established for the lower-bound proof either. It settles the remaining upper/lower-bound gap *in our collection*. No external peer review or prize claim.

**Theorem.** The ordinary and symmetric real ranks and ordinary and symmetric real border ranks of the symmetric order-four tensor corresponding to \((x_1^2+\cdots+x_5^2)^2\) are all exactly 16.

## Explicit positive decomposition

Identify Euclidean five-space isometrically with \(H=\{z\in\mathbb R^6:\sum_i z_i=0\}\). Then

\[
\left(\sum_{i=1}^6 z_i^2\right)^2
=\sum_{i=1}^6 z_i^4+
\frac1{48}\sum_{\substack{\varepsilon\in\{-1,1\}^6\\\sum_i\varepsilon_i=0,\ \varepsilon_1=1}}(\varepsilon\cdot z)^4,\qquad z\in H.
\]

There are six coordinate forms and ten sign forms. All coefficients are positive. Using unit directions, the six coordinate projections are the regular simplex directions \(\sqrt{6/5}(e_i-\mathbf1/6)\), with weights \(25/36\); the ten sign directions are \(\varepsilon/\sqrt6\), with weights \(3/4\). The fourth-power coefficients in the displayed unnormalized formula follow directly. This is the six-plus-ten simplex/balanced-sign configuration of the cited paper; their normalized weights rescale to these coefficients. Our derivation came through searching the zero-free 6:10 defect-sign branch of the [earlier rank study](r5-radial-quartic-positive-20-term-construction.md), and the literature was checked before release.

For a uniformly random balanced sign vector with three positive entries and three negative entries, the expectations of two distinct signs multiplied and of four distinct signs multiplied are respectively \(-1/5\) and \(1/5\). Set \(p_j=\sum_i z_i^j\) and \(p_1=0\). Expansion of the fourth power uses the monomial types 4, 31, 22, 211 and 1111. Their aggregate contributions are respectively \(p_4,\ 4p_4/5,\ 3(p_2^2-p_4),\ -12(p_4-p_2^2/2)/5,\ 24(p_2^2/8-p_4/4)/5\). Summing gives \(24(p_2^2-p_4)/5\). The 20 balanced sign vectors form ten overall-sign pairs, so the sum of the ten representative fourth powers is \(48(p_2^2-p_4)\), proving the identity.

An independent integer coefficient audit substitutes \(z_6=-z_1-\cdots-z_5\) and checks all 70 degree-four monomials after multiplying by 48. It does not need floating-point arithmetic or a numerical fitting procedure.


```javascript
const L=Array.from({length:6},(_,i)=>i<5?Array.from({length:5},(_,j)=>i===j?1:0):Array(5).fill(-1));
const lhs=new Map(),rhs=new Map(),k=(i,j,l,m)=>{const e=Array(5).fill(0);for(const v of [i,j,l,m])e[v]++;return e.join(",")},add=(M,key,v)=>M.set(key,(M.get(key)??0)+v);
const signs=[];for(let m=0;m<32;m++){const e=[1,...Array.from({length:5},(_,j)=>m>>j&1?1:-1)];if(e.reduce((s,v)=>s+v,0)===0)signs.push(e)}
for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let l=0;l<5;l++)for(let m=0;m<5;m++){
const key=k(i,j,l,m);
let a=L.reduce((s,u)=>s+u[i]*u[j],0),b=L.reduce((s,u)=>s+u[l]*u[m],0);add(lhs,key,48*a*b);
add(rhs,key,48*L.reduce((s,u)=>s+u[i]*u[j]*u[l]*u[m],0));
for(const e of signs){const u=L[0].map((_,j)=>e.reduce((s,v,i)=>s+v*L[i][j],0));add(rhs,key,u[i]*u[j]*u[l]*u[m])}}
if(signs.length!==10||lhs.size!==70||[...lhs].some(([key,z])=>z!==rhs.get(key)))throw Error("coefficient mismatch");
console.log({terms:16,monomials:70});
```

## Lower bound including ordinary border rank

Here is the lower-bound argument from our earlier working paper, restated to make the conclusion self-contained.

The balanced flattening of the target on the symmetric square of R⁵ is the positive definite operator R(X)=(2X+tr(X)I)/3 with rank15. Assume a sequence of ordinary real rank-at-most-fifteen tensors converges to the target. For all sufficiently late terms, every balanced flattening has rank exactly15: rank cannot exceed15, and the target's fifteenth singular value is positive. The corresponding row and column spaces converge to the symmetric square by the spectral gap. Choose normalized unit representatives of the four factors of each term, collecting scalar multipliers separately, and take a compact subsequence of all unit factors. Because each matrix factorization has full column rank fifteen, each pair product of factors from any balanced cut lies in the relevant row or column space. In the limit all such pair products are symmetric matrices, forcing the four limiting factors within any one term to be parallel. Absorb signs into coefficients if necessary.

Compress the 12|34 flattening to the symmetric square on both sides. For large n this compressed 15×15 matrix M_n is invertible and converges to R. Write M_n=A_n D_n B_nᵀ, where A_n,B_n have the projected pair products as columns and D_n is diagonal with all the scalar factors. Invertibility gives B_nᵀ M_n⁻¹ A_n=D_n⁻¹, exactly diagonal, even when coefficients themselves diverge. Passing to the limit in off-diagonal entries gives ⟨u_j⊗²,R⁻¹(u_i⊗²)⟩=0 for distinct limiting projective unit directions. Since R⁻¹(X)=(3/2)(X−tr(X)I/7), this forces (u_i·u_j)²=1/7. Their Gram matrix is I+S/√7 for a symmetric integer Seidel matrix S with entries ±1 off the diagonal and zero diagonal. Its rank is at most5, so S has eigenvalue−√7 of multiplicity at least10. The characteristic polynomial is rational; algebraic conjugation forces +√7 to have the same multiplicity, impossible in dimension15. This contradiction excludes ordinary real border rank≤15. Symmetric real border rank is bounded below by ordinary real border rank. Combined with the explicit 16-term positive identity above, all four real rank notions equal 16.
