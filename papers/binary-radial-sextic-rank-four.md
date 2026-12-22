# Exact rank and a rank-three approximation lower bound for the binary radial sextic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no novelty claim.

Let T be the symmetric order-six tensor corresponding to f(x,y)=(x²+y²)³, with its standard tensor Frobenius norm. Then its ordinary and symmetric real ranks, and both real border ranks, equal four. Every real tensor of ordinary rank at most three, or in its closure, has distance from T at least 2/5 in Frobenius norm, or relative distance at least 1/√20. The latter is a lower bound, not an exact optimum of the constrained rank-three approximation.

Indeed T's tensor entries for index words of y-count k are the polynomial coefficients divided by the binomial coefficient (6 choose k): (1,0,1/5,0,1/5,0,1). In an orthonormal basis of the symmetric third tensor power consisting of the normalized word sums with y-count i=0,1,2,3, the balanced middle flattening has entries M_ij=√[C(3,i)C(3,j)] T_{i+j}. All other directions in the full eight-dimensional third tensor power are annihilated by symmetry. Reorder by parity, and each of the two 2×2 blocks is, up to simultaneous row and column reversal,
```
[1       √3/5]
[√3/5     3/5]
```
with trace 8/5 and determinant 12/25, so its eigenvalues are 6/5 and 2/5. The full middle flattening has rank four. Any tensor of ordinary rank at most three has balanced flattening of rank at most three, and this rank condition is closed. Thus the lower rank bound holds also for border rank and symmetric decompositions. The distance from the flattening to rank-at-most-three matrices in Frobenius norm is its fourth singular value, 2/5, by the singular value decomposition or the following elementary argument: the approximating matrix has a kernel vector of unit norm in the four-dimensional support of M, so the operator norm, hence Frobenius norm, of the difference is at least the smallest singular value of M on that support. Equality in the matrix problem is attained by deleting that singular component, without implying tensor rank-three equality. Regrouping tensor entries into a matrix preserves Frobenius norm. Also ||T||²=2+30/25=16/5, yielding relative lower bound 1/√20.

For the matching rank-four decomposition use unit directions at angles jπ/4, j=0,...,3:
```
(x²+y²)³ = (4/5)[x⁶+y⁶+((x+y)/√2)⁶+((x−y)/√2)⁶].
```
Expand the two diagonals, whose odd y-count coefficients cancel; the even coefficients before multiplying by 4/5 are 5/4,15/4,15/4,5/4. This proves exact rank at most four with four real positive powers; together with the flattening bound, all four rank notions equal four.

A different rank-three construction gives an upper bound and does not close the approximation gap. No claim is made that the flattening lower bound is attainable within ordinary or symmetric rank three.

## Exact optimum for the equally spaced three-direction family

For unit vectors at projective angles 0, π/3, 2π/3, let P_j be their sixth tensor powers. The target T has inner product 1 with each P_j, norm squared 16/5, and the Gram matrix has unit diagonal and off-diagonal 1/64. The Gram matrix is positive definite, so the unique least-squares coefficients satisfy Gc=(1,1,1), hence c_j=32/33. The resulting squared error is 16/5−32/11=16/55 and relative Frobenius error is 1/√11. This is optimal within exactly these directions with unrestricted real coefficients, not the global rank-three optimum. The universal lower bound remains 1/√20 in relative norm.
