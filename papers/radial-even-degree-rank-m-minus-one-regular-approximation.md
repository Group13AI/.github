# Equally spaced rank-(m−1) approximation of binary radial even-degree forms

Group 13 collective research credit. Working paper, December 22, 2026. Part I of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem (fixed regular directions).** For every integer m≥3, the radial tensor T=(x²+y²)^m has a real symmetric rank-at-most-(m−1) approximation with relative squared Frobenius error
$$
\frac{4m}{\binom{2m}{m}+4m}.
$$
This is the exact optimum when the directions are fixed to m−1 equally spaced projective axes. **Update:** the m=4 symmetric case is now globally solved in the [exact rank-three radial octic paper](binary-radial-octic-exact-rank-three-approximation.md). The m=5 symmetric case is likewise solved in the [exact rank-four radial decic paper](binary-radial-decic-exact-rank-four-approximation.md). The general unrestricted problem is not settled. This differs from the [solved rank-m problem](radial-even-degree-exact-symmetric-rank-approximation.md).

## Proof

Use the invariant symmetric-tensor norm (sum of squared monomial coefficients divided by degree binomial coefficients). Set N=4^m/C(2m,m), the squared norm of T. Let H=(x²+y²)Re((x+iy)^(2m−2)), the angular frequency 2m−2 component. In normalized complex coordinates this harmonic-times-radial polynomial has two monomials with indices 1 and 2m−1 and coefficients 2^(m−1). Thus ||H||²=2·4^(m−1)/(2m)=4^m/(4m)=K. Different frequencies imply T⊥H.

Let S be the sum of the m−1 pure unit powers at angles jπ/(m−1). On the unit circle expand cos^(2m). For m≥3, the only frequencies surviving the sum are zero and 2m−2. Their coefficients give S=(m−1)(T/N+H/K), since the harmonic frequency coefficient of a pure power is 4m/4^m. The correlations of every pure power with T equal 1. The objective is invariant under cyclic rotation of these fixed directions. Averaging any coefficients over the cyclic rotations preserves equal sum and cannot increase squared error (convexity). Therefore optimizing a common coefficient on S gives the best approximation within the fixed family. Its squared error is N−1/(1/N+1/K)=N²/(N+K), i.e. relative squared N/(N+K)=4m/(C(2m,m)+4m).

## Examples and limits

- m=4, rank3 octic: relative squared error 8/43, absolute squared 1024/1505.
- m=5, rank4 decic: relative squared error 5/68, absolute squared 320/1071.

The middle flattening eigenvalues from the all-degree theorem provide an ordinary (hence symmetric) lower bound for rank-(m−1) closure: both smallest harmonic singular values α=2^m/C(2m,m) must be lost. Squared error is at least 2α², or relative squared at least 2/C(2m,m). It does not generally match the equally spaced upper bound. Finding the optimal unconstrained directions remains distinct from the solved rank-m problem.

For m=3 this upper bound agrees with the earlier symmetric rank-two radial sextic optimum; it does not establish equality at m≥4.

```javascript
const eq=(a,b)=>{if(a!==b)throw Error("rational identity")};
eq(16*43,8*(70+16));eq(20*68,5*(252+20));
eq(128*8*1505,1024*35*43);
eq(256*5*1071,320*63*68);
console.log("Example exact rational identities verified");
```

## Stronger symmetric rank-three approximation lower bound for the radial octic

For T=(x²+y²)⁴, every symmetric real border-rank-at-most-three approximant has squared error at least 256/1225, twice the elementary flattening loss bound128/1225. This historical lower bound was subsequently sharpened to exact optimality in the linked rank-three octic paper. Set α=8/35, the smallest balanced flattening eigenvalue. Let Π be an orthogonal projection onto any two-dimensional kernel plane of the approximant's balanced flattening (rank≤3 on Sym⁴, dimension5). Let H be the projection onto the harmonic two-plane and write t=tr(Π(I−H))∈[0,2]. The target flattening F has eigenvalue α on H and at least4α on its orthogonal complement. For E=F−G, EΠ=FΠ, so ||E||²≥||FΠ||²≥α²(2+15t). This is at least4α² if t≥2/15.

For t≤2/15 take an orthonormal basis q₁,q₂ of the kernel plane. The symmetric tensor S=Sym Σ_i q_i⊗Hq_i satisfies <E,S>=Σ_i (Hq_i)ᵀFq_i=α(2−t). Decompose ΠH=H+(HΠH−H)+(I−H)ΠH. The middle term is negative semidefinite with trace−t, hence Frobenius norm≤t. The last term has squared Frobenius norm tr(HΠ(I−H)ΠH)≤tr(Π(I−H))=t. The harmonic trace tensor S₀=Sym H equals T/8: use the normalized real harmonic cos and sine quartics, whose squared polynomial sum is (x²+y²)^4/8. Its norm squared is (128/35)/64=2/35. Contractivity of full symmetrization gives ||S||≤√(2/35)+t+√t<0.24+0.134+0.366=0.740. Thus Cauchy–Schwarz yields ||E||²>α²(2−2/15)²/(0.740)²>4α². Both branches give the bound 4α²=256/1225; relative squared error at least 2/35. Full tensor symmetry is used in the second contraction, so this improvement does not assert the same bound for nonsymmetric ordinary approximants.

### Sharper harmonic mixed-block estimate

In the complex normalized degree-four monomial basis, H has indices0,4 and the complementary space indices1,2,3. Under symmetrized multiplication each mixed tensor basis product maps to a distinct degree-eight index j or 4+j for j=1,2,3. Its squared scaling is C(4,j)/C(8,j) or C(4,j)/C(8,4+j), at most1/2. Hence the symmetrized mixed block of (I−H)ΠH has norm at most √(t/2), rather than √t; this is a bound on the whole mixed block by orthogonality of distinct monomial indices. For t≤1/5, the prior trace test satisfies ||S||≤√(2/35)+t+√(t/2)<0.24+0.2+0.317=0.757, and numerator≥1.8α, yielding squared error greater than5α². For t≥1/5 the flattening estimate gives at least (2+15t)α²≥5α². Thus the symmetric rank-three squared error is at least **320/1225**, corresponding to relative squared error at least1/14. The regular construction remains at relative squared8/43, so equality is not asserted.

### Further improvement using the full kernel-plane block

For the same octic setup let F=α(I+L) on Sym⁴, with L supported on H^⊥ and L≥3I there. The self-adjoint kernel-plane bound gives
||E||²/α²≥2+2tr(ΠL)+2||LΠ||²−||ΠLΠ||².
Since ||Π restricted to H^⊥||₂²≤tr(Π(I−H))=t, we have ||ΠLΠ||²≤t||LΠ||². For 0.18≤t≤0.3 this yields at least 2+6t+9t(2−t)≥6. For t≥0.3 the simpler flattening inequality ≥2+15t proves at least6. For t≤0.18 the preceding harmonic trace estimate with √(t/2) mixed bound gives ||S||<0.24+0.18+0.3=0.72, while pairing≥1.82α. Its squared ratio exceeds6α². Consequently the symmetric rank-three octic squared error is at least **384/1225**, or relative squared error at least3/35. The upper bound8/43 in relative squared error remains the regular-direction construction, not a matching global certificate.

### Exact harmonic-block norm improves the lower bound

For the same octic kernel plane, set t=tr(Π(I−H)). Diagonalize the two-dimensional harmonic compression HΠH by a rotation of its real harmonic basis. Write its eigenvalues as 1−d₁,1−d₂, with nonnegative deficits summing to t. In the symmetric product S=Sym(ΠH), the harmonic block has scalar contribution (1−t/2)T/8 and trace-free contribution ±(d₁−d₂)(h_c²−h_s²)/2, with normalized harmonic cosine and sine quartics h_c,h_s. The latter square difference has squared norm2, as follows from the two extremal complex normalized monomials of degree eight. These two contributions have angular frequencies zero and eight, respectively. The mixed block has frequencies2,4,6 and is orthogonal to them. By the preceding exact multiplication estimate its squared norm is at most t/2. Therefore
$$
||S||²\le (2/35)(1-t/2)^2+t²/2+t/2.
$$
For 0≤t≤9/25, the denominator bound increases, while the squared numerator α²(2−t)² decreases. At t=9/25 their ratio in units α² is (41/25)²/[(2/35)(41/50)²+(9/25)²/2+9/50], strictly greater than5921/625 (direct rational comparison). For 9/25≤t≤1/2 the full kernel-plane block bound in the preceding section is ≥2+6t+9t(2−t), increasing and at its left endpoint equal to5921/625. For t≥1/2 the simpler bound 2+15t≥19/2 suffices. Consequently the symmetric rank-three octic squared error is at least **378944/765625**, relative squared error at least5921/43750 (about0.13534). The fixed regular upper bound8/43 remains larger. This is not a global optimum claim.

### Kernel planes arising from three real projective directions

A more specific lower bound applies to actual symmetric rank-three approximants and their closure. For any three projective directions, a nonzero real homogeneous cubic q vanishes at those directions (take the product of their perpendicular linear forms, with repetitions allowed). Then the plane of degree-four forms obtained by multiplying q by either linear coordinate is contained in the balanced kernel. For limits of such tensors, normalize q and take a compact subsequence; the multiplication map on a nonzero q is injective, so the limiting two-plane is still contained in the kernel. Let Π project onto this plane.

Use normalized complex monomials and conjugation-symmetric real cubic coefficients with magnitudes (a,b,b,a), a²+b²=1/2. Multiplication by the two unit complex linear coordinate vectors gives a 5×2 coefficient matrix with Hermitian Gram matrix [[n,c],[conj(c),n]], n=5/8, since multiplication scales the squared coefficients by (4−j)/4 or (j+1)/4. Their harmonic projections have Gram a² I₂. Hence tr(ΠH)=2na²/(n²−|c|²). The adjacent coefficient formula for the cross inner product gives |c|≤(√3/2)ab+b²/2≤b/√2 by Cauchy–Schwarz. In particular |c|²≤b²/2≤2n²b². It follows that tr(ΠH)≤1/n=8/5: equivalently 2n²a²≤n²−|c|², which holds by a²=1/2−b². Thus t=tr(Π(I−H))≥2/5. For 2/5≤t≤1, the preceding full block bound 2+6t+9t(2−t) is increasing and is at least254/25. For t≥1 the simpler column bound2+15t≥17 suffices. The squared octic error is therefore ≥α²·254/25, i.e. relative squared at least **127/875**. This improves the earlier universal symmetric lower for rank-three closure, but remains below the regular-direction upper8/43. It uses the special kernel structure of actual three-power decompositions and their limits, not arbitrary symmetric catalecticant-rank-three tensors.

### Largest principal deficit refinement

In the preceding genuine cubic-kernel argument let κ be the largest eigenvalue of the compression of I−H to the kernel plane. The same block bound holds with (2−κ) replacing (2−t) because ||Π restricted to H^⊥||₂²=κ. The exact trace identity gives t−2/5=(2nb²−(8/5)|c|²)/(n²−|c|²)≥144b²/125, using |c|²≤b²/2 and n=5/8. If t≤21/50, then b²≤5/288, |c|≤√(5/576)<3/32, and a²≥139/288. The eigenvalues of the compressed harmonic projection are a²/(n±|c|), so their smaller value is at least (139/288)/(23/32)=139/207>2/3; thus κ≤1/3. With t≥2/5, the strengthened block bound is ≥2+6(2/5)+(5/3)9(2/5)=52/5. For 21/50≤t≤1 the earlier bound 2+6t+9t(2−t) is at least10.4924>52/5, and for t≥1 the column bound is ≥17. The symmetric rank-three closure squared error is therefore at least **3328/6125**, equivalent to relative squared **26/175**. The upper remains8/43, so the exact global optimum is still open.
