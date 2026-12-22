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

## Strict improvement over the flattening floor for symmetric rank three

Let F denote the balanced flattening restricted to Sym³(R²), and G that of any symmetric real border-rank-at-most-three tensor. It is self-adjoint with rank at most three. Take a unit kernel vector q. Then E=F−G obeys Eq=Fq. In the orthogonal splitting into q and its complement, write α=qᵀFq and v=(I−qqᵀ)Fq. Symmetry gives ||E||²_F≥α²+2||v||²=2||Fq||²−α². If t is the squared projection of q onto the 6/5 eigenspace, this is 4/25+(48/25)t−(16/25)t². Equality at the older bound 4/25 would require t=0 and all other blocks of E zero, so E=(2/5)qqᵀ. A fully symmetric six-tensor whose 3|3 flattening is qqᵀ has q a pure cube: exchanging one index across the two groups makes all two-coordinate minors of the 1|2 flattening of q vanish, and symmetry then forces all three factors proportional. But for a unit pure cube q=u⊗³ we have qᵀFq=(||u||²)³=1, not 2/5. Thus equality is impossible. The set of symmetric tensors with catalecticant rank at most three is closed, and minimization of distance to F may be restricted to a compact bounded sublevel set. Its minimum is therefore strictly greater than 2/5 in absolute norm, or 1/√20 in relative norm. No quantified gap or claim for nonsymmetric ordinary rank-three approximants is made by this argument.

### Explicit symmetric rank-three error bound

The previous strict inequality can be quantified. In the notation above, for t≥1/100, monotonicity of 4/25+(48/25)t−(16/25)t² on [0,1] gives squared error at least 0.179136. For t≤1/100 write q=√(1−t)h+√t l with h a unit vector in the small eigenspace (harmonic cubics), l a unit vector in the large eigenspace, and h⊥l. By rotating coordinates the harmonic cubic h is represented by (x³−3xy²)/2. Its squared polynomial represents Sym(h⊗h), and the squared tensor norm is 1/16+(9/4)/15+(81/16)/15=11/20. Orthogonal projection onto fully symmetric tensors is contractive, and ||h⊗l+l⊗h||=√2. Therefore ||Sym(q⊗q)|| ≤ (1−t)√(11/20)+√(2t(1−t))+t < 0.894 (use √(11/20)<0.742, √0.02<0.142, t≤0.01). Since E is fully symmetric, its inner product with Sym(q⊗q) equals qᵀFq≥2/5. Cauchy–Schwarz yields squared error > (4/25)/(0.894²)>0.179136. Combining both cases gives absolute squared error ≥0.179136, or relative error ≥√0.05598>0.2366. This bound is for symmetric tensors including symmetric border rank three; no global optimum or ordinary nonsymmetric improvement is claimed.

### Sharpened numerical constant with rational proof

Use the same split with t₀=0.018. For t≥t₀ the first bound is at least 0.16+1.92t₀−0.64t₀²=0.19435264. For 0≤t≤t₀ the contraction bound gives ||E||≥(0.4+0.8t)/(0.742+0.258t+√(2t)), since √(11/20)<0.742 and √(1−t)≤1. The ratio decreases on (0,t₀]: the derivative's numerator (after multiplication by the positive squared denominator) is 0.8·0.742−0.4·0.258+(0.8t−0.4)/√(2t), which is negative there because √(2t)≤√0.036<0.19 and 0.4−0.8t≥0.3856. At t₀ its denominator is less than 0.937, so the squared ratio is greater than (0.4144/0.937)²>0.19435264. Together the two cases give absolute squared error at least 0.19435264, and relative Frobenius error at least √0.0607352>0.2464. All decimal constants in these bounds are exact rationals. The global symmetric rank-three optimum remains open.
