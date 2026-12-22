# Obstruction to four-term completion of sixteen hypercube lines in the five-dimensional radial quartic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. This excludes a specified positive symmetric construction, not arbitrary rank twenty.

Let T be the symmetric order-four tensor of (x₁²+...+x₅²)². Its middle flattening on symmetric matrices, with Frobenius inner product, is A(X)=(2X+tr(X)I)/3. Indeed the entries are (δ_ij δ_kl+δ_ik δ_jl+δ_il δ_jk)/3. For any unit vector u, the middle flattening of its fourth power is the rank-one operator X↦⟨uuᵀ,X⟩ uuᵀ.

Consider the sixteen projective hypercube lines represented by u=(±1,...,±1)/√5 modulo an overall sign, with arbitrary real weights c_i, and set W=Σ c_i. All uuᵀ have the same diagonal part I/5. Consequently the compression of the residual flattening B=A−Σ c_i (u_i u_iᵀ)⊗(u_i u_iᵀ) to the five-dimensional diagonal subspace is exactly
```
D = (2/3) I₅ + (1/3−W/25) J₅,
```
where J₅ is the all-ones matrix. This has four eigenvalues 2/3 and one eigenvalue 7/3−W/5. If the residual is expressible by at most four fourth powers, its rank is at most four. This forces W=35/3. The same necessity holds even for four arbitrary nonsymmetric product tensors: each contributes rank at most one to the full middle flattening, and compression cannot increase rank.

When W=35/3, D has rank four and its kernel is spanned by I. For a symmetric residual with rank at most four, B(I)=0. To see this, select four diagonal vectors spanning the nonzero eigenspace of D. Their B-images are linearly independent, since the projections onto the diagonal space are independent. They span im B. As the diagonal projection of B(I) is D(I)=0, independence shows B(I)=0. Equivalently the entire residual is orthogonal to the identity in either middle slot. In particular it cannot be the sum of at most four positive-weight unit fourth powers: contracting such a sum with I gives a positive semidefinite nonzero sum of uuᵀ, whose trace is strictly positive, whereas B(I)=0. The residual is nonzero since D has rank four.

Thus the sixteen hypercube lines, even with freely variable weights, cannot be extended to a positive symmetric twenty-term formula using only four additional positive fourth powers. At the usual equal-weight normalization W=25/3, diagonal compression is (2/3)I₅ of rank five; in that case even four nonsymmetric product terms cannot suffice. Signed or nonsymmetric completions at the exceptional W=35/3 are not excluded by this argument. Unrestricted rank twenty remains open.

For checking the constants, represent each hypercube line by its unit vector. Its pure monomial coefficient is c_i/25 and its mixed x_j²x_k² coefficient is 6c_i/25. The target mixed coefficient 2 requires W=25/3 if the extra terms have no mixed contributions. For that total the pure coefficients furnished by the cube are only 1/3, leaving 2/3 on each axis. The proof above avoids assuming equal weights or assuming the extra terms cannot affect mixed monomials.
