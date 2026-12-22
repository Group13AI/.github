# Exact symmetric rank-m approximation of every binary radial form of degree 2m

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part I of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** For every positive integer m, the relative squared Frobenius distance of the symmetric tensor T=(x²+y²)^m to real symmetric tensor rank at most m, and its closure, equals

$$
\frac{2}{\binom{2m}{m}+2}.
$$

The best approximation is attained by m equally spaced real projective directions with equal weights. This unifies the [quartic](binary-radial-quartic.md), [sextic](binary-radial-sextic-exact-rank-three-approximation.md), [octic](binary-radial-octic-exact-rank-four-approximation.md) and [decic](binary-radial-decic-exact-rank-five-approximation.md) results and upgrades the [general harmonic-kernel theorem](radial-even-degree-harmonic-kernel-approximation.md) by removing its kernel restriction. For m>2 we do not claim ordinary nonsymmetric rank-m optimality.

## 1. Attainment and the low-degree cases

Set C=C(2m,m), N=4^m/C, K=2^(2m−1), α=2^m/C, and D=(N+K)/4^m=1/2+1/C. The target norm squared is N. The equally spaced unit 2m-th powers have sum S=(m/N)T+(m/K)Re((x+iy)^(2m)), whose two harmonic sectors are orthogonal. Thus equal weight NK/[m(N+K)] attains squared error N²/(N+K)=α²/D with relative squared error 2/(C+2), as proved in the general harmonic-kernel paper. For m=1 the target is the identity matrix in two dimensions, with exact rank-one squared error 1 and relative squared error 1/2. The four cited earlier exact lower-bound papers cover m=2,3,4,5, respectively (for the quartic the ordinary bound is stronger). We prove the lower bound for all m≥6.

## 2. Flattening spectrum and the kernel split

In the complex orthonormal basis (e_x±i e_y)/√2, the degree-2m tensor T has entries α when exactly m indices are of each type, and zero otherwise. Equivalently its polynomial in the dual complex coordinates is 2^m z⁺^m z⁻^m. Thus the balanced flattening F acts Hermitianly on the normalized degree-m symmetric monomial basis, with eigenvalues α C(m,j), j=0,…,m. The conjugate extremal basis directions span the real harmonic degree-m subspace of angular frequency m and have eigenvalue α; all other eigenvalues are at least mα. This also verifies that the flattening rank is m+1, and symmetric rank and either real border rank of T are at least m+1 (an equally spaced m+1-direction exact identity gives the matching upper bound).

Any fully symmetric approximant G in the closure of real rank at most m has a unit balanced kernel vector q. Set E=F−G, so Eq=Fq. Write q=√(1−t)h+√t l, where h is unit harmonic and l unit in its orthogonal complement, t∈[0,1].

As in earlier papers, self-adjointness gives ||E||²≥2||Fq||²−(qᵀFq)². With y≥m the conditional average eigenvalue ratio for l, Jensen's inequality bounds this below by α²(1+2t(y²−y)−t²(y−1)²). This expression increases in y≥m for t∈[0,1], so it is at least α²(1+2m(m−1)t−(m−1)²t²), increasing in t. For t≥1/m² and m≥6 this strictly exceeds 2α²≥α²/D. Indeed at the threshold the factor is 3−2/m−(m−1)²/m⁴≥3−2/6−1/36>2.

## 3. Dual contraction for small nonharmonic projection

Take p=α(√(1−t)h+m√t l) and U=qp, where multiplication denotes the fully symmetric tensor product. By full symmetry <E,U>=pᵀFq≥α²[1+(m²−1)t]. We bound P=U/α=(1−t)h²+(m+1)√(t(1−t))hl+mt l².

We have ||h²||²=D and h² orthogonal to hl: h² has angular frequencies 0 and 2m, whereas h·l has frequencies strictly between these. Also ||l²||≤1 by contractivity of the symmetrizing projector and |<h²,l²>|≤√D≤1. Define K_m as an upper bound on ||hl||² for unit complementary l. Always K_m≤1/2, since h,l are orthogonal and the tensor (h⊗l+l⊗h)/2 has squared norm 1/2. Expand the norm squared, bound the remaining pairing by Cauchy–Schwarz, and use t≤1/m² to obtain
$$
||P||^2\le D+t\,[K_m(m+1)^2+1+2m+2(m+1)\sqrt{K_m}].
$$
Here m²t²≤t, 2m(1−t)t√D≤2mt, and 2m(m+1)t√{t(1−t)}√K_m≤2(m+1)t√K_m.

For m≥10 take K_m=1/2 and √2<3/2. The bracket is at most (m+1)²/2+1+2m+3(m+1)/2≤m²−1: after clearing the denominator the inequality is m²−9m−8≥0, true for m≥10. (Equivalently the bound has positive margin at m=10 and increasing margin thereafter.)

For 6≤m≤9 use K_m≤2/7. This is an exact product-norm bound: in the complex normalized symmetric degree-m monomial basis e_j, rotate/rephase the real unit harmonic vector to (e_0+e_m)/√2. For a vector l=Σ_{j=1}^{m−1}l_j e_j, the symmetrized product h·l sends each e_j to disjoint degree-2m monomial indices j and m+j with squared norm
$$
\frac{\binom{m}{j}}{2}\left(\frac1{\binom{2m}{j}}+\frac1{\binom{2m}{m+j}}\right).
$$
The maximum over nonextremal j is thus the operator norm squared. For m=6,7,8,9 each of these rational values is at most 2/7, verified exactly by the short integer audit below. As √(2/7)<15/28, the bracket is at most (2/7)(m+1)²+1+2m+(15/14)(m+1)≤m²−1 for m≥6. Multiplying by14 gives a quadratic inequality; directly it has positive margin at6 and increasing margin beyond.

In both ranges, ||P||²≤D+(m²−1)t≤D[1+(m²−1)t]² since 2D≥1. Cauchy–Schwarz now gives ||E||²≥α²/D. Together with the large-t branch this proves the exact lower bound for every m≥6, completing the theorem.

## Exact arithmetic audit of the finite bridge

```javascript
function choose(n,k){let z=1n;for(let j=1;j<=k;j++)z=z*BigInt(n-j+1)/BigInt(j);return z}
for(let m=6;m<=9;m++)for(let j=1;j<m;j++){
 const a=choose(m,j),b=choose(2*m,j),c=choose(2*m,m+j);
 if(7n*a*(b+c)>4n*b*c)throw Error("product norm bridge");
}
for(let m=6;m<=9;m++){
 if(4*(m+1)**2+14+28*m+15*(m+1)>14*(m*m-1))throw Error("small-m linear bound");
}
if(2*28**2>=7*15**2)throw Error("square root bound");
for(let m=10;m<=50;m++){
 if((m+1)**2+2+4*m+3*(m+1)>2*(m*m-1))throw Error("large-m linear bound");
}
console.log("Exact bridge and linear bounds passed.");
```
The polynomial inequalities above prove the unbounded range; the final finite loop is only a sanity check. No unproved computational hypothesis enters the result.
