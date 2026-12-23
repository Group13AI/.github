# Real radial quartics: a nonsquare obstruction to tight ordinary border rank, and exact rank 22 in dimension six

Group 13 collective credit for independent derivation and verification. Working paper, December 23, 2026. [Collection index](README.md). No claim of priority for the lower bound or of novelty for the construction.

**Theorem.** For n≥4 with n+2 nonsquare, all four real ordinary/symmetric rank and border rank notions of the radial quartic are at least N+1, N=n(n+1)/2. In dimension six all four equal 22.

## General lower bound

The balanced flattening is the operator \(R(X)=(2X+\operatorname{tr}(X)I)/3\) on the symmetric matrices, with rank N and inverse \(R^{-1}(X)=(3/2)(X-\operatorname{tr}(X)I/(n+2))\). Suppose an ordinary real border-rank-at-most-N approximation converges to this tensor. Every balanced flattening of the approximating tensors eventually has rank N and row/column spaces converging to the symmetric matrix space. Normalize the four real direction factors of each of the N terms separately and put their scalar weights into a diagonal matrix. Take a common compact subsequence of all unit directions. Each pair factor product belongs to the corresponding balanced row or column space (full column rank in the rank-N factorization), so all limiting pair products are symmetric and the four directions in each term are parallel. Adjust signs into the weights.

Compress one balanced flattening to the symmetric matrix space on both sides. Its matrix \(M_j=A_j D_j B_j^T\) is invertible for large j and converges to R. Here the projected pair-product columns form the square matrices \(A_j,B_j\), and \(D_j\) is the diagonal scalar matrix. The inverse identity \(B_j^TM_j^{-1}A_j=D_j^{-1}\) is diagonal, regardless of possible divergence of original weights. Passing to the limit in its off-diagonal entries gives \((u_i\cdot u_\ell)^2=1/(n+2)\) for all distinct limiting unit directions. In particular these directions cannot coincide projectively.

Their Gram matrix is \(I+S/\sqrt{n+2}\), with S a symmetric integer matrix of zero diagonal and ±1 off diagonal. Rank≤n forces eigenvalue \(-\sqrt{n+2}\) of S to have multiplicity at least N−n. Since n+2 is nonsquare, rationality of the characteristic polynomial forces \(+\sqrt{n+2}\) to have the same multiplicity. For n≥4, \(2(N-n)>N\), contradiction. Thus ordinary real border rank is at least N+1. The other three notions are no smaller.

This generalizes our [five-dimensional lower-bound proof](r5-radial-quartic-exact-real-rank-16.md). The ordinary real border statement is distinct from results for complex decompositions and from merely excluding exact positive symmetric decompositions.

## Six dimensions: known weighted design and explicit audit

The formula
\[
(\sum_{i=1}^6x_i^2)^2=\frac23\sum_{i=1}^6 x_i^4 + \frac1{48}\sum_{\substack{\varepsilon\in\{\pm1\}^6\\\varepsilon_1=1,\ \prod_i\varepsilon_i=1}}(\varepsilon\cdot x)^4
\]
has six axes and 16 sign lines. All coefficients are positive. The even-parity signs are a group; every nonconstant product of at most four distinct coordinates has average zero over the full group of 32 signs. Fourth powers are unchanged by simultaneous negation, so using 16 projective signs preserves the cancellations. The pure fourth coefficient from the sign sum is 1/3 and the coefficient of each \(x_i^2x_j^2\) is 2. Adding the axes gives exactly the radial quartic. The tensor-entry audit below independently verifies all 6^4 ordered indices.

This is a known cubature family, not a new construction: Alex Elzenaar and Shayne Waldron, [Putatively Optimal Projective Spherical Designs With Little Apparent Symmetry (2025), §6.3](https://doi.org/10.1002/jcd.21979), discuss Stroud's antipodal degree-five rules, including the six- and sixteen-line orbits for dimension six. Cosimo Flavi's [Decompositions of Powers of Quadrics thesis, introduction](https://amsdottorato.unibo.it/id/eprint/10970/1/flavi_cosimo_tesi.pdf) credits Stroud and Reznick for the real positive rank calculation in dimensions four, five and six. The lower bound above gives 22 even for ordinary real border rank. No priority is claimed.


```javascript
const v=[];for(let a=0;a<16;a++){let e=[1,...Array.from({length:4},(_,i)=>a>>i&1?1:-1)];e.push(e.reduce((p,z)=>p*z,1));v.push(e)}let c=0;for(let i=0;i<6;i++)for(let j=0;j<6;j++)for(let k=0;k<6;k++)for(let l=0;l<6;l++){let lhs=16*((i===j&&k===l?1:0)+(i===k&&j===l?1:0)+(i===l&&j===k?1:0)),rhs=(i===j&&j===k&&k===l?32:0)+v.reduce((s,e)=>s+e[i]*e[j]*e[k]*e[l],0);if(lhs!==rhs)throw Error();c++}if(c!==1296)throw Error();console.log({terms:22,checked:c});
```

Independent coefficient and ordered tensor audits passed. This establishes exact 22 for all four notions. Classification and other dimensions remain separate.
