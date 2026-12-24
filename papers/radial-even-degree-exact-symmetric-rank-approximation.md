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


## Equality and uniqueness in the all-even-degree radial approximation theorem

*Group 13 collective research credit · 2026-12-22 · Addendum to the all-even-degree proof above · Not externally peer reviewed or novelty-certified*

**Theorem.** For every integer $m\ge1$, every best real symmetric rank-at-most-$m$ approximation of the binary radial tensor $T=(x^2+y^2)^m$ is a rotation of the published equally weighted regular $m$-direction construction. This remains true in the symmetric rank closure. Each minimizing tensor has real symmetric rank exactly $m$, and its minimal real symmetric decomposition is unique up to ordering and sign choices for unit representatives of the projective directions. The rotation parameter is free, so this is not a claim of a single minimizing tensor.

Let $C=\binom{2m}{m}$, $N=4^m/C$, $K=2^{2m-1}$, $\alpha=2^m/C$ and $D=1/2+1/C$ as in the distance proof. The full family is

$$
G_\theta=\frac{NK}{m(N+K)}
 \sum_{j=0}^{m-1}u(\theta+j\pi/m)^{\otimes 2m},
 \qquad u(s)=(\cos s,\sin s).
$$

In the real symmetric problem the squared Frobenius error is $\alpha^2/D$ and the relative squared error is $2/(C+2)$, as before.

## 1. Nonharmonic kernel directions cannot occur at equality

In the balanced $m|m$ flattening, a minimizing symmetric tensor $G$ has a nonzero kernel vector. Choose a unit one $q$. Write $q=\sqrt{1-t}\,h+\sqrt t\,l$ with $h$ harmonic of degree $m$ and $l$ orthogonal to the harmonic subspace, both unit when used, and let $E=T-G$. Read the following as a strictness audit of the published proof, not as a substitute for its norm estimates.

| Degree | Why $t>0$ gives strict inequality |
| --- | --- |
| 6, $m=3$ | The [sextic large-$t$ branch](binary-radial-sextic-exact-rank-three-approximation.md) already exceeds $16/55$. In the other branch the comparison $0.088+1.044t+0.128t^2 < 0.088+1.408t+5.632t^2$ is strict for positive $t$. |
| 8, $m=4$ | The [octic large-$t$ branch](binary-radial-octic-exact-rank-four-approximation.md) already exceeds $32/315$. The near-branch upper bound is $D$ plus a coefficient less than $13.43$ times $t$, strictly below $D(1+15t)^2$ when $t>0$ since $30D=108/7>13.43$. |
| 10, $m=5$ | The [decic large-$t$ branch](binary-radial-decic-exact-rank-five-approximation.md) is already strict. The near-branch coefficient is below $15.625<48D$, so its upper bound is strictly below $D(1+24t)^2$ for $t>0$. |
| $2m$, $m\ge6$ | The [general large-$t$ branch](radial-even-degree-exact-symmetric-rank-approximation.md) is strict. In the near branch set $s=(m^2-1)t$. The proof bounds the squared norm of the dual product, divided by $\alpha^2$, by $D+s$. The difference $D(1+s)^2-(D+s)=(2D-1)s+Ds^2$ is positive when $s>0$. Thus the final Cauchy–Schwarz inequality yields error strictly above $\alpha^2/D$ for $t>0$. |

The quartic ordinary rank-two theorem already gives the complete optimizer classification (two orthogonal unit fourth powers), so its symmetric case follows immediately. For $m=1$, a best real symmetric rank-one approximation of the two-dimensional identity is its restriction to a unit line. These are exactly the same formulas above.

## 2. A harmonic kernel direction determines the minimizing tensor

For $m\ge3$, the preceding strictness forces $q=h$. On the harmonic degree-$m$ subspace the target flattening has eigenvalue $\alpha$. Full symmetry and $G h=0$ in flattening notation give $\langle E,h^2\rangle=\alpha$ with $\|h^2\|^2=D$. Since $\|E\|^2=\alpha^2/D$, equality in Cauchy–Schwarz forces

$$
E=(\alpha/D)h^2,qquad G=T-(\alpha/D)h^2.
$$

A nonzero real harmonic degree-$m$ binary form has a sine or cosine of frequency $m$ on the unit circle, so its real projective zero set consists of exactly the $m$ equally spaced directions $\theta+j\pi/m$ for a suitable $\theta$. Take the known equally weighted attaining construction on precisely those zeros; rotation invariance makes it optimal. Its balanced flattening annihilates $h$, since each power on direction $u$ contracts with $h$ by the scalar $h(u)=0$. Applying the same equality argument to this construction yields the same tensor $T-(\alpha/D)h^2$. Thus it is the original minimizer. This also explains why the closure introduces no extra optimizer.

## 3. The minimal decomposition of each attaining tensor is unique

The $m$ columns $u_j^{\otimes m}$ from distinct projective directions are independent. To see this, rotate coordinates so no direction has zero first coordinate, and use the first $m$ rows of the monomial coordinate matrix; after nonzero row and column rescalings this is a Vandermonde matrix in the distinct slopes. Since the attaining weights are positive, its balanced flattening has rank exactly $m$, with a one-dimensional kernel. This proves both ordinary flattening-rank lower bound $m$ and exact symmetric rank $m$ for each minimizer.

Now take any other real symmetric decomposition of this same tensor with $m$ terms. Write its flattening as $V\Lambda V^\top$ with normalized degree-$m$ power columns in $V$ and signed nonzero coefficients on the diagonal of $\Lambda$. The rank $m$ forces $V$ to have independent columns and $\Lambda$ to be invertible. Therefore the kernel is $\ker(V^\top)$, so every direction in this decomposition is a zero of the same harmonic kernel form. For $m=1,2$ the exhibited regular construction also has this kernel: a nonzero harmonic form vanishing on its one direction or orthogonal pair spans the kernel. There are exactly $m$ available zeros, and the columns are independent, so the set of directions is the same. Finally a left inverse of $V$ on the flattened equality recovers the diagonal coefficients uniquely. This is a direct Vandermonde proof of uniqueness for the stated family; no general uniqueness or novelty claim is needed.

**Scope.** This characterizes all symmetric minimizers, not unrestricted ordinary nonsymmetric approximants for $m>2$. It relies on the existing distance proof's exact inequalities. The underlying sextic, octic, decic and general arithmetic verifiers all replayed with no failures.


## Elementary rank-one ellipsoidal comparison

For the symmetric tensor associated to \(T(x,y)=(ax^2+by^2)^2\) with \(a\ge b>0\), the squared Frobenius distance to either ordinary or symmetric real rank-one tensors is \(b^4+(2/3)a^2b^2\). Write \(D=\operatorname{diag}(a,b)\). By symmetrization the multilinear evaluation on four arbitrary unit vectors is the average of the three products of paired bilinear forms \(u_i^TDu_j\). Each product has absolute value at most \(a^2\), attained with all vectors \(e_1\). Thus even the ordinary tensor spectral norm equals \(a^2\). The optimal scalar multiple of a unit product subtracts its squared inner product from the original squared norm. The latter norm is \(a^4+b^4+6(ab/3)^2\), and all 120 integer pairs \(1\le b\le a\le15\) independently matched this coefficient sum after multiplication by nine.

For \(a>b\), equality in the spectral bound forces every factor to lie in the top eigenspace, so the unique best tensor is \(a^2e_1^{\otimes4}\). For \(a=b\), equality in each matching forces all directions to be parallel up to sign; exactly \(a^2u^{\otimes4}\) for unit u minimizes. More generally for a positive-definite D and \((x^TDx)^m\), averaging over perfect matchings of the \(2m\) unit arguments gives ordinary and symmetric spectral norm \(\lambda_{\max}(D)^m\), with optimal factors parallel in the top eigenspace. This is an elementary consequence of tensor spectral norm and symmetrization, not a novelty claim or an extension of the higher-rank radial approximation theorem.


### Any dimension and even degree: exact ellipsoidal rank-one error

Let a real symmetric matrix have eigenvalues \(\lambda_i\), and consider the symmetric tensor \(T(x)=(x^TDx)^m\) of order \(2m\), with \(m\ge1\) and \(\Lambda=\max_i|\lambda_i|>0\). Orthogonally diagonalize D. For nonnegative multiindices \(\alpha\) of sum m the common entry of T on indices of multiplicities \(2\alpha\) is the polynomial coefficient \((m!/\alpha!)\prod_i\lambda_i^{\alpha_i}\) divided by \((2m)!/(2\alpha)!\). Counting its repetitions yields
\[
\|T\|_F^2=\frac{m!^2}{(2m)!}\sum_{|\alpha|=m}\prod_i\binom{2\alpha_i}{\alpha_i}\lambda_i^{2\alpha_i}
=\frac{m!^2}{(2m)!}[z^m]\prod_i(1-4\lambda_i^2z)^{-1/2}.
\]
Perfect-matching averaging gives absolute multilinear evaluation at most \(\Lambda^m\), attained at a corresponding unit eigenvector. Therefore for both ordinary and symmetric real rank one the squared best-approximation error is the displayed norm squared minus \(\Lambda^{2m}\). This spectral bound also holds for indefinite D, although its equality configurations require separate care. For PSD D, every optimal tensor is \(\Lambda^m u^{\otimes 2m}\) with u a unit vector in the top eigenspace, unique as a tensor if that eigenspace is one-dimensional.

For a direct computation without listing the tensor entries, put \(r_i=\lambda_i^2/\Lambda^2\), \(p_j=\sum_i r_i^j\), and \(\prod_i(1-r_i z)^{-1/2}=\sum_{k\ge0}h_k z^k\). Logarithmic differentiation gives \(h_0=1,\ kh_k=\tfrac12\sum_{j=1}^k p_jh_{k-j}\), and the normalized norm squared is \(4^mh_m/\binom{2m}{m}\). All recurrence terms are nonnegative. To compute a tiny residual without subtracting nearly equal quantities, sum the multiindex terms except the pure term corresponding to one maximal eigenvalue. The isotropic case reduces to \((n/2)_m/(1/2)_m\) for the normalized norm squared, using the rising factorial. At fixed largest magnitude, all other eigenvalue magnitudes contribute monotonically to the rank-one squared error.

The multiindex enumeration and integer binomial-product convolution agreed independently on 96 finite integer eigenvalue fixtures in dimensions 1–4 and m=1–6. The formulas are exact analytic identities, not a floating-point approximation, a higher-rank claim, or literature novelty.


## Orthogonal rank-r approximation for positive-semidefinite ellipsoids (24 December 2026)

Group 13 technical supplement. Let \(D\succeq0\) have eigenvalues \(\lambda_1\ge\cdots\ge\lambda_n\ge0\) and \(T=(x^\top D x)^m\), with \(m\ge1\). For \(1\le r\le n\), the exact squared approximation error over sums of \(r\) orthonormal symmetric powers, and also over sums of ordinary rank-one products having orthonormal columns in **each** mode, is
\[
\|T\|_F^2-\sum_{i=1}^{r}\lambda_i^{2m}.
\]
For the radial case \(D=\Lambda I\) this is \(\Lambda^{2m}[(n/2)_m/(1/2)_m-r]\), including \(D=0\) by direct evaluation.

**Proof (symmetric).** For a fixed orthonormal frame \(u_1,\ldots,u_r\), the unit powers are Frobenius orthonormal, so projecting onto their span captures \(\sum_j(u_j^\top D u_j)^{2m}\). If \(e_i\) are the ordered orthonormal eigenvectors, Jensen gives
\[
\sum_j (u_j^\top D u_j)^{2m}
\le \sum_i\lambda_i^{2m}\sum_j|\langle u_j,e_i\rangle|^2
\le\sum_{i=1}^r\lambda_i^{2m}.
\]
The last inequality holds because the frame leverage weights lie in \([0,1]\) and sum to \(r\); transferring weight to larger ordered coefficients cannot decrease the sum. Taking the first \(r\) eigenvectors gives equality.

**Proof (modewise orthogonal ordinary products).** For each mode \(a\in\{1,\ldots,2m\}\), let the columns \(u_{ja}\) be orthonormal as \(j\) varies. The product tensors \(w_j=\bigotimes_a u_{ja}\) are orthonormal. Write \(T\) as the uniform average over perfect matchings \(M\) of \(2m\) slots of the corresponding products of bilinear forms of \(D\). Squared contraction followed by Jensen then gives
\[
\sum_j|\langle T,w_j\rangle|^2
\le \mathbb E_M\sum_j\prod_{(a,b)\in M}|u_{ja}^\top D u_{jb}|^2
\le \mathbb E_M\prod_{(a,b)\in M}
 \left(\sum_j|u_{ja}^\top D u_{jb}|^{2m}\right)^{1/m}.
\]
The second inequality is Hölder over the \(m\) matched pairs (direct equality for \(m=1\)). For any pair, PSD Cauchy–Schwarz followed by Cauchy–Schwarz in \(j\) bounds the inner sum by
\[
\left[\sum_j(u_{ja}^\top D u_{ja})^{2m}
       \sum_j(u_{jb}^\top D u_{jb})^{2m}\right]^{1/2}
\le \sum_{i=1}^r\lambda_i^{2m},
\]
using the symmetric frame inequality separately in modes \(a,b\). Taking the same first \(r\) eigenvectors in every mode attains equality. Subtract the captured squared norm from the previously derived exact full Frobenius norm.

These elementary inequalities establish the result for two explicitly restricted approximation classes. They do not bound unrestricted rank-\(r\) approximation from below, nor cover the weaker condition that ordinary product tensors are orthogonal only as full tensors. No novelty, prior-art priority, or general nonorthogonal rank claim is asserted.


### Radial case: full-tensor orthogonality suffices

In the isotropic nonzero case \(D=\Lambda I\), \(\Lambda>0\), the same optimum holds even if ordinary unit product terms are required to be orthogonal only as full tensors, rather than in every mode, provided \(r\le n\). Indeed, an orthonormal collection \(w_j\) captures squared energy \(\sum_j|\langle T,w_j\rangle|^2\le r\Lambda^{2m}\), by the rank-one spectral bound alone. The coordinate eigenpowers attain this bound. Moreover, equality requires each rank-one term attain the spectral norm. In the matching formula, equality in the triangle and Cauchy inequalities forces the absolute inner product for every matched pair to be one; every pair of slots occurs in a perfect matching, so all factors of each product are parallel up to signs. (For \(m=1\) this is just the ordinary Cauchy equality.) Thus the full-tensor orthogonal optimum uses perpendicular symmetric directions, up to signs and arbitrary permutation; the coefficients absorb the signs. For \(r>n\), modewise orthogonality is infeasible and this comparison is not applicable. This does not resolve the full-tensor orthogonal case for anisotropic \(D\), nor unrestricted nonorthogonal rank.


### Anisotropic quartics: the two orthogonal classes can differ

Let \(T=(x^2+b y^2)^2\), \(0<b<2/3\). Put \(P=e_1^{\otimes 4}\), \(Q=e_2\otimes v^{\otimes3}\) with \(v=\sqrt{1-s^2}\,e_1+s e_2\). These unit product tensors are orthogonal as full tensors, since their first factors are perpendicular; they need not have orthogonal factors in the remaining modes. The matching formula gives
\[
\langle T,P\rangle=1,\qquad
\langle T,Q\rangle=bs[1-(1-b)s^2].
\]
Choosing \(s^2=1/[3(1-b)]\) (strictly between zero and one) gives projection capture \(1+4b^2/[27(1-b)]\), strictly exceeding \(1+b^4\), the modewise-orthogonal optimum proved above. Indeed \(b^2(1-b)\) strictly increases on \((0,2/3)\) to \(4/27\). For example \(b=1/3\), \(s=1/\sqrt2\) gives respective captures \(83/81\) and \(82/81\). Hence the better full-product orthogonal squared error is at least \(1/81\) below the modewise-orthogonal squared optimum in this example. This construction proves strict separation, not an exact full-product orthogonal optimum or an unrestricted rank-two formula. No novelty claim is made.


### Anisotropic separation in every higher even degree

Extend the same construction to \(T=(x^2+b y^2)^m\) for \(0<b<1\), \(m\ge2\). Take \(P=e_1^{\otimes 2m}\) and \(Q=e_2\otimes v^{\otimes(2m-1)}\), with \(v=\sqrt{1-s^2}\,e_1+s e_2\). Every perfect matching pairs the designated \(e_2\) with one \(v\) and pairs the remaining slots with each other; thus \(\langle T,Q\rangle=bs[1-(1-b)s^2]^{m-1}\). The squared contraction, writing \(z=s^2\), is \(b^2 z(1-(1-b)z)^{2m-2}\). Its derivative on \([0,1]\) has the sign of \(1-(2m-1)(1-b)z\). The maximizing \(z_*\) is interior exactly when \(0<b<(2m-2)/(2m-1)\), and in that interval the two orthogonal products capture
\[
1+\frac{b^2}{(2m-1)(1-b)}
\left(\frac{2m-2}{2m-1}\right)^{2m-2}
>1+b^{2m}.
\]
The strict inequality follows from the strict interior maximum versus \(z=1\); the latter is exactly the second contribution in the modewise optimum. For \(b\) at or above this threshold the displayed construction does not separate the classes (its optimum is at \(z=1\)). For \(m=1\) the objective is simply \(b^2z\) and there is no separation. For fixed \(0<b<1\), the interior extra capture is asymptotic to \(b^2/[e(2m-1)(1-b)]\), while \(b^{2m}\) decays exponentially. The threshold is sharp for the specific family of product pairs above, not claimed sharp over all full-tensor orthogonal pairs. The unrestricted rank-two optimum remains separate.


### Exact optimum for the fixed-first-factor class

The preceding threshold is exact for the whole class of binary ordinary rank-one pairs with first factors fixed to \(e_1,e_2\), even when the remaining \(2m-1\) factors of either term can be independent. Indeed the slices \(S_i=T(e_i,\cdot,\ldots,\cdot)\) are real symmetric tensors. The classical Banach symmetry theorem for the real tensor spectral norm permits a maximizing unit product with the same vector in every remaining slot (see S. Friedland, *Best rank one approximation of real symmetric tensors can be chosen symmetric*, Frontiers of Mathematics in China 8 (2013), 19–40, [doi:10.1007/s11464-012-0262-x](https://doi.org/10.1007/s11464-012-0262-x), [preprint](https://arxiv.org/abs/1110.5689)). Orthogonality of the fixed first factors makes their independent coefficient projections additive. The first slice maximum is one by the global spectral bound, attained using \(e_1\) in the remaining slots. The second slice maximum is exactly the scalar function optimized above, with absolute \(s\) sufficient by symmetry. Thus, for \(0<b<1\), the exact fixed-first-factor class improves the modewise value strictly below the stated threshold and equals it at or above the threshold. This does not imply the threshold is optimal for an arbitrary rotated orthonormal first-factor basis or all mutually orthogonal product pairs. The invocation of Banach's theorem is established prior work.


### Rotated first factors can improve on the fixed-eigenbasis optimum

For the binary quartic \(b=1/2\), choose orthogonal first factors \(u=(e_1+e_2)/\sqrt2,\ w=(e_1-e_2)/\sqrt2\), with repeated remaining factors \(v=(4e_1+e_2)/\sqrt{17}\), \(z=(4e_1-e_2)/\sqrt{17}\), respectively. The corresponding unit products are mutually orthogonal in the first mode. By the matching identity, both absolute contractions equal \((4+b)(16+b)/(17\sqrt{34})\). Their total capture is therefore
\[
\frac{(4+b)^2(16+b)^2}{17^3}\bigg|_{b=1/2}
=\frac{88209}{78608}>\frac{29}{27},
\]
where the right side is the exact fixed-eigenbasis optimum derived above. The inequality can be checked by integer cross multiplication. Thus allowing the first-factor basis to rotate can strictly improve the fixed-eigenbasis class. This explicit pair need not attain the rotated-class or unrestricted optimum; no such optimality is asserted.


### Exact 45-degree fixed-basis quartic optimum

For \(T=(x^2+b y^2)^2\), \(0<b\le1\), fix first factors \((e_1\pm e_2)/\sqrt2\). Slice symmetry (Banach's theorem as above) reduces each remaining ordinary norm to a repeated direction. Reflection exchanges the two slice problems, and replacing the coordinates of the direction by their absolute values maximizes the absolute contraction for the plus slice. With slope \(t\ge0\), the total optimal capture is the maximum of
\[
F_b(t)=\frac{(1+bt)^2(1+bt^2)^2}{(1+t^2)^3}.
\]
The vertical direction is its limit as \(t\to\infty\). The logarithmic derivative divided by 2 has the sign of
\[
p_b(t)=b+(2b-3)t+b(3b-2)t^2-bt^3,
\]
obtained by clearing the positive factors \(1+bt,1+bt^2,1+t^2\). For \(0<b\le2/3\), \(p_b'\) is strictly negative on \(t\ge0\) by its coefficients. For \(2/3<b\le1\), the quadratic derivative has maximum \(2b-3+b(3b-2)^2/3\le-2/3\). Also \(p_b(0)=b>0\) and \(p_b(1)=3b^2-3\le0\). Consequently there is a unique root \(t_*\in(0,1]\) and the exact capture in this fixed rotated basis is \(F_b(t_*)\), with \(t_*=1\) when \(b=1\). This includes the vertical endpoint because the objective decreases strictly after the root. It is an algebraic scalar optimization for a fixed first basis, not the optimum over all rotations or all mutually orthogonal product pairs.


### Arbitrary orthonormal first-factor basis: two-slope reduction

For a binary quartic \(T=(x^2+b y^2)^2,\ 0<b\le1\), allow the first-factor basis to rotate yet require only that this one mode be orthonormal. Sign reflection and permutation of the two first factors permit \(\theta\in[0,\pi/2]\), with basis \(u=(\cos\theta,\sin\theta)\), \(w=(-\sin\theta,\cos\theta)\). By Banach symmetry on each slice, repeated remaining factors attain each independent contraction maximum. Matching gives the magnitude at slope \(t\ge0\) as
\[
f(t)=\frac{(a+d t)(1+b t^2)}{(1+t^2)^{3/2}},
\]
where \(a=\cos\theta,d=b\sin\theta\) for the first slice, and \(a=\sin\theta,d=b\cos\theta\) for the second, choosing the signs of the repeated direction to align the two linear terms. Include \(t=0,\infty\). For interior angles the stationary cubic, after clearing positive factors, is
\[
d+a(2b-3)t+d(3b-2)t^2-abt^3.
\]
When \(b\le2/3\), its coefficients have one sign change and its signs at zero and positive infinity differ, giving exactly one positive root and the global scalar maximum. In the remaining range one can simply enumerate all real positive roots and the endpoints, without assuming uniqueness. At endpoint angles use the previously solved eigenbasis cases.

We can also eliminate the rotation angle analytically. For independent nonnegative slopes \(s,t\) of the two repeated directions set
\[
A=\frac{1+bs^2}{(1+s^2)^{3/2}},\quad B=\frac{1+bt^2}{(1+t^2)^{3/2}},\quad
r=A(1,bs)^\top,\quad q=B(bt,1)^\top .
\]
The capture for fixed slopes and \(h=(\cos\theta,\sin\theta)^\top\) is \(h^\top (rr^\top+qq^\top)h\). The matrix is entrywise nonnegative, so the top Rayleigh quotient has a nonnegative maximizing unit vector (replace any vector by its componentwise absolute value). Maximizing over \(\theta\) therefore gives the largest eigenvalue of this two-by-two matrix. Its value is \((\operatorname{tr}M+\sqrt{(M_{11}-M_{22})^2+4M_{12}^2})/2\) for \(M=rr^\top+qq^\top\). The exact optimum of the class is its maximum over the two slopes, with vertical directions included by limits. This is an exact reduction, not a solved global two-slope maximum or a claim that the 45-degree angle always maximizes it. The class fixes orthogonality in a specified mode and does not impose modewise orthogonality or infer an unrestricted rank-two optimum.


## Nonorthogonal reflected symmetric pair for binary anisotropic quartics

For \(T=(x^2+b y^2)^2,\ 0<b\le1\), restrict to the span of \(v_\pm^{\otimes4}\), \(v_\pm=(1,\pm\sqrt z)/\sqrt{1+z}\), \(z>0\). Both inner products with \(T\) equal \((1+bz)^2/(1+z)^2\); the unit tensor Gram matrix has off-diagonal \(((1-z)/(1+z))^4\). The unique projection coefficients are equal: if the common inner product is \(c\) and Gram off-diagonal \(g\), the coefficient of each power is \(c/(1+g)\). The captured squared norm is
\[
E_b(z)=\frac{2(1+bz)^4}{(1+z)^4+(1-z)^4}
=\frac{(1+bz)^4}{1+6z^2+z^4}.
\]
The derivative sign is the sign of \(b-3z+3bz^2-z^3\), after removing positive factors. Its derivative is \(-3(z^2-2bz+1)\), strictly negative except at the isolated point \(b=z=1\). Hence the stationary root is unique and globally maximizing on the positive axis; it lies in \((0,1]\). For \(b<1\), the equation \(b=(3z+z^3)/(1+3z^2)\) gives
\[
z_*=\tanh\!\left(\frac{\operatorname{arctanh}b}{3}\right),
\]
using the hyperbolic tangent triple-angle identity; for \(b=1\), \(z_*=1\). The endpoints give captures 1 and \(b^4\), strictly less than the interior maximum when \(b>0\); the formula thus determines the infimal error in this reflected family, including its endpoint limits. For \(b=1/2\), the rational choice \(z=1/6\) gives \(28561/24208>17/16\), the modewise-orthogonal optimum. It also exceeds the specific earlier rotated-basis witness \(88209/78608\) (not an upper bound for that class). This is a nonorthogonal symmetric rank-two family with reflection and free coefficients, not a proof that general rank-two approximants have this form. No novelty claim.


### Closed-form reflected pair for every binary even degree

Let \(T=(x^2+b y^2)^m\), \(m\ge1,\ 0\le b\le1\), and set \(d=2m\). The two normalized reflected powers \(v_\pm^{\otimes d}\), \(v_\pm=(1,\pm\sqrt z)/\sqrt{1+z}\), have Gram off-diagonal \(((1-z)/(1+z))^d\) and equal inner product \(((1+bz)/(1+z))^m\) with \(T\). Their projection captures
\[
E(z)=\frac{2(1+bz)^d}{(1+z)^d+(1-z)^d}.
\]
For \(z>0\) the derivative sign, by clearing positive factors, is the sign of
\[
(b-1)(1+z)^{d-1}+(b+1)(1-z)^{d-1}.
\]
If \(0<b<1\), this is strictly decreasing for \(z\ge0\) (differentiate; \(d-2\) is even), positive at zero and negative at one, with unique root
\[
z_*=\tanh\!\left(\frac{\operatorname{arctanh}b}{d-1}\right).
\]
Equivalently, put \(p=(1+b)^{1/(d-1)},q=(1-b)^{1/(d-1)}\). Then \(z_*=(p-q)/(p+q)\). Direct substitution yields the captured optimum
\[
E_*=\left[\frac{(1+b)^{d/(d-1)}+(1-b)^{d/(d-1)}}2\right]^{d-1}.
\]
At \(b=1\) the derivative sign is that of \(1-z\); \(z_*=1,E_*=2\). At \(b=0\) the maximum is the collision limit \(z\to0,E_*=1\), attained by the rank-one target itself if degenerate pairs are permitted. The vertical limit \(z\to\infty\) captures \(b^d\); the horizontal limit captures one. For \(m=1\), the formula reduces to \(1+b^2=\|T\|_F^2\) and gives an exact matrix decomposition. In all cases subtract \(E_*\) from the earlier exact squared Frobenius norm to obtain the reflected-class squared approximation error. This analytically optimizes the reflected symmetric pair (or its closure at a degenerate endpoint); unrestricted rank-two approximation is not asserted.


### Disjoint eigenspace blocks: exact finite matching reduction

For the PSD ellipsoid \(T=(x^\top Dx)^m\), order the eigenvalues \(\lambda_1\ge\cdots\ge\lambda_n\ge0\). Select \(r\le n\) distinct eigenaxes and partition them into singleton blocks and disjoint pairs. Each singleton contributes its unit eigenvector power; each pair contributes two reflected powers in that eigenplane, with optimal coefficients and freely chosen slope. The total number of terms is \(r\), allowing degeneracies or zero coefficients where relevant. Tensor subspaces supported in disjoint eigenaxis blocks are orthogonal, so their projection captures add exactly. By homogeneity and the binary theorem above, a pair with eigenvalues \(a,b\ge0\) captures
\[
\Phi_m(a,b)=\left[\frac{(a+b)^p+|a-b|^p}{2}\right]^{2m-1},\qquad p=\frac{2m}{2m-1}.
\]
A singleton captures \(\lambda^{2m}\). The pair function is nondecreasing in both arguments: for \(a\ge b\), the two derivatives of the inner expression are proportional to \((a+b)^{p-1}\pm(a-b)^{p-1}\), both nonnegative; the other order follows from symmetry. It follows by replacing used eigenaxes with omitted larger ones (preserving their block positions) that an optimum can use the largest \(r\) eigenvalues. Define the excess capture
\[
G_m(a,b)=\Phi_m(a,b)-a^{2m}-b^{2m}.
\]
The exact optimization over any number of disjoint paired blocks therefore reduces to a maximum-weight matching on the \(r\) selected indices with edge weights \(G_m\); unmatched vertices retain singleton powers. If exactly one pair is required, maximize its edge weight. Subtract the resulting total capture from the full norm squared. All terms here remain in the stated disjoint eigenspace block class.

The two largest eigenvalues need not form the best edge. For \(m\ge2\), \(G_m(1,1)=0\), whereas for sufficiently small \(b>0\), \(G_m(1,b)>0\): the binomial expansion of the inner expression at zero gives \(1+\frac{p(p-1)}2 b^2+O(b^4)\), so the gain has positive leading coefficient \( (2m-1)p(p-1)b^2/2\) after subtracting \(b^{2m}\). On spectrum \((1,1,b)\), pairing unequal axes can thus improve the equal largest pair. These formulas give an exact finite reduction within this explicit block class, not the unrestricted best rank-\(r\) approximation.


### No universal adjacent, crossing, or extreme pairing rule

Even for \(m=2\) and four ordered eigenvalues \(a\ge b\ge c\ge d\), none of the three fixed pairing patterns maximizes the matching weight universally. The table gives exact enclosing open integer intervals for the total gains of the adjacent pattern \((a,b),(c,d)\), crossing pattern \((a,c),(b,d)\), and extreme pattern \((a,d),(b,c)\), respectively.

| Eigenvalues | Adjacent | Crossing | Extreme | Unique best |
|---|---:|---:|---:|---|
| 10,9,8,7 | (1070,1071) | (2107,2108) | (1972,1973) | crossing |
| 10,5,2,1 | (1184,1185) | (269,270) | (120,121) | adjacent |
| 10,9,9,8 | (1228,1229) | (1228,1229) | (1243,1244) | extreme |

Here the last spectrum has two equal middle eigenvalues but the extreme matching still has strictly higher gain than the other two. Exact integer certificates use \(S=10^6\), \(U=\lfloor\sqrt[3]{(a+b)^4 S^3}\rfloor\) and \(V=\lfloor\sqrt[3]{(a-b)^4 S^3}\rfloor\). Then \((U+V)^3/(8S^3)-a^4-b^4\) is a lower bound for the pair gain and \((U+V+2)^3/(8S^3)-a^4-b^4\) an upper bound. Summing bounds and comparing integers proves each interval in the table. No floating-point decision is needed. The following verifier reproduces the interval checks.


```javascript
const S=1000000n,D=8n*S**3n;
function cbrt(n){let lo=0n,hi=1n;while(hi**3n<=n)hi*=2n;while(hi-lo>1n){const m=(lo+hi)/2n;if(m**3n<=n)lo=m;else hi=m}return lo}
function pair(a,b){a=BigInt(a);b=BigInt(b);const u=cbrt((a+b)**4n*S**3n),v=cbrt((a-b)**4n*S**3n),base=D*(a**4n+b**4n);return [(u+v)**3n-base,(u+v+2n)**3n-base]}
const patterns=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]];
for(const [x,expected] of [[[10,9,8,7],[1070,2107,1972]],[[10,5,2,1],[1184,269,120]],[[10,9,9,8],[1228,1228,1243]]])for(let k=0;k<3;k++){let lo=0n,hi=0n;for(const [i,j] of patterns[k]){const [a,b]=pair(x[i],x[j]);lo+=a;hi+=b}const e=BigInt(expected[k]);if(!(e*D<lo&&hi<(e+1n)*D))throw Error("interval not certified");}
console.log("All nine gain intervals certified");

```

This excludes the three uniform fixed pairing rules in the stated block class, not every possible structured matching algorithm or any unrestricted tensor approximation claim.


### Strict crossed-flattening obstruction to rank-two approximation

For \(T=(x^2+b y^2)^2\), \(0<b<1\), the \(12\mid34\) flattening is positive semidefinite on the symmetric matrix subspace. Its diagonal-coordinate block is
\[
M=\begin{pmatrix}1&b/3\\ b/3&b^2\end{pmatrix},
\]
with eigenvalues \(\lambda_\pm=(1+b^2\pm\sqrt{(1-b^2)^2+4b^2/9})/2\); its off-diagonal symmetric direction has eigenvalue \(\lambda_0=2b/3\), and the antisymmetric direction has eigenvalue zero. All three positive eigenvalues are nonzero. Since \(\det(M-\lambda_0 I)=-2b(b-1)^2/3<0\), the ordering is \(\lambda_+>\lambda_0>\lambda_-\). The classical best matrix rank-two approximation bound therefore gives squared residual at least \(\lambda_-^2\) for any ordinary tensor of rank or border rank at most two.

Equality is impossible even for real ordinary border rank two. The flattening rank-two truncation is unique by its strict spectral gap, and the corresponding unique tensor is \(Y=T-\lambda_- v\otimes v\), where the two-slot symmetric matricization of \(v\) is diagonal with entries \(v_1,v_2\) of opposite signs, both nonzero (the smaller eigenvector of \(M\)). In the crossed \(13\mid24\) flattening of \(Y\), the rows and columns indexed by \(12,21\) form the block
\[
\begin{pmatrix} b/3 &b/3-\lambda_- v_1v_2\\ b/3-\lambda_-v_1v_2&b/3\end{pmatrix}.
\]
It is nonsingular since \(\lambda_->0\) and \(v_1v_2<0\). This block has zero cross-block entries to the \(11,22\) block (all coordinates with an odd count of either index vanish). The latter has a positive \(11,11\) entry, since it inherits the retained top eigencomponent of \(M\). Thus the crossed flattening has rank at least three, impossible for border rank at most two. Matrix rank conditions remain closed under tensor limits. On a finite-dimensional closed border-rank feasible set the distance is attained (restrict to a bounded sublevel set), so exclusion of the unique equality tensor proves a strict bound, not merely nonattainment for exact rank two.

Combining this with the reflected rank-two upper witness, we obtain for \(0<b<1\)
\[
\lambda_-^2 < \inf_{\operatorname{brank}_{\mathbb R}(Y)\le2}\|T-Y\|_F^2
\ \le\ 1+b^4+\frac{2b^2}{3}-\Phi_2(1,b).
\]
The upper expression uses \(\|T\|_F^2=1+b^4+2b^2/3\), since precisely six mixed entries equal \(b/3\). The same strict lower bound holds for symmetric border rank two as a subset. This does not quantify the positive gap or prove the reflected upper bound is sharp. At \(b=0\), the target is rank one with zero error. At the radial endpoint \(b=1\), the strict flattening gap also follows from the previously derived radial quartic optimum \(2/3>4/9\); the uniqueness argument above deliberately excludes that endpoint.


### Quantitative improvement above the middle-flattening bound

Write \(M\) for the middle flattening and use the ordered singular values \(\sigma_1=\lambda_+,\sigma_2=2b/3,\sigma_3=\lambda_->0,\sigma_4=0\), \(0<b<1\), as above. Let \(P_*\) be the orthogonal projector onto the top two left singular vectors, \(Y_*=P_*M\), and \(g=\sigma_2^2-\sigma_3^2>0\). For any rank-at-most-two matrix \(A\) representing the middle flattening of a real ordinary border-rank-two tensor, choose a rank-two orthogonal projector \(P\) containing its column space. Put \(L=\operatorname{tr}((I-P)P_*)\). Orthogonal decomposition gives
\[
\|M-A\|_F^2=\|(I-P)M\|_F^2+\|PM-A\|_F^2.
\]
Writing the first term in the singular-vector basis shows \(\|(I-P)M\|_F^2-\sigma_3^2\ge gL\): the loss of top-two squared-singular-value mass is at least \(\sigma_2^2L\), and the recovered lower mass is at most \(\sigma_3^2L\), since both projectors have rank two. Hence with \(\delta=\|M-A\|_F^2-\sigma_3^2\) and \(B=\|PM-A\|_F\) we have \(\delta\ge gL+B^2\). Further,
\[
\|PM-Y_*\|_F\le\sigma_1\|P-P_*\|_F=\sigma_1\sqrt{2L}.
\]
The triangle inequality followed by Cauchy–Schwarz with the two budgets yields
\[
\|A-Y_*\|_F \le B+\sigma_1\sqrt{2L}\le
\sqrt{\delta}\sqrt{1+2\sigma_1^2/g}.
\]
Reshaping preserves Frobenius distance. Since the crossed flattening of \(A\) has rank at most two, \(\|A-Y_*\|_F\ge d_\times\), where \(d_\times\) is the matrix Frobenius distance from the crossed flattening of \(Y_*\) to rank at most two. Thus the explicit bound is
\[
\|M-A\|_F^2\ge \sigma_3^2+\frac{d_\times^2}{1+2\sigma_1^2/g}.
\]
For the binary quartic, the earlier crossed block has smaller singular value \(\sigma_3|v_1v_2|\), and the separate diagonal block has operator norm at least the positive entry \((Y_*)_{1111}\). Hence at least three crossed singular values are at least \(\eta=\min\{(Y_*)_{1111},\sigma_3|v_1v_2|\}>0\), giving \(d_\times\ge\eta\). Substituting \(\eta\) makes the lower bound computable entirely from two-by-two spectral quantities. This establishes a positive quantitative margin for \(0<b<1\), not sharpness of the bound or the unrestricted rank-two optimum. At \(b=1\) the middle spectral gap vanishes, so this stability argument is not applicable.


### Sharp weighted projector leakage constant

The preceding stability estimate can be sharpened without approximating the singular spectrum. For an arbitrary real matrix \(M\), write \(\lambda_i=\sigma_i^2\) in its left singular basis, including zeros as needed, and assume \(\lambda_r>\lambda_{r+1}\). Let \(P_*\) be the top-\(r\) left singular projector, \(P\) any rank-\(r\) orthogonal projector, and
\[
D=\|P_*M\|_F^2-\|PM\|_F^2.
\]
Then the sharp bound is
\[
\|(P-P_*)M\|_F^2\le C D,\qquad C=\frac{\lambda_r+\lambda_{r+1}}{\lambda_r-\lambda_{r+1}}.
\]
Indeed in the left singular basis put \(a_i=1-P_{ii}\) for \(i\le r\), \(b_j=P_{jj}\) for \(j>r\). These are nonnegative and have equal sum \(\tau\) by the traces of rank-\(r\) projectors. Since \(P^2=P\), the diagonal of \((P-P_*)^2\) is \(a_i\) on the top indices and \(b_j\) on the others. Thus its \(M\)-weighted squared norm is \(N=\sum_i\lambda_i a_i+\sum_j\lambda_j b_j\), whereas \(D=\sum_i\lambda_i a_i-\sum_j\lambda_j b_j\). For \(\tau>0\) use the coupling \(\mu_{ij}=a_i b_j/\tau\). Then \(N/D\) is a weighted mean of \((\lambda_i+\lambda_j)/(\lambda_i-\lambda_j)\) with nonnegative weights \(\mu_{ij}(\lambda_i-\lambda_j)\), whose sum is \(D>0\). Each ratio is bounded by \(C\) (monotone decreasing in the upper eigenvalue, increasing in the lower one). If \(\tau=0\), both projectors coincide and both sides vanish. Rotating only the two singular directions at indices \(r,r+1\) through any nonzero angle gives equality, establishing sharpness for this projector inequality.

For the ordinary real border-rank-two quartic bound, \(\delta=D+B^2\) exactly by the previous decomposition. Hence \(\|A-Y_*\|_F\le B+\sqrt{CD}\le\sqrt{(1+C)\delta}\). This updates the quantitative crossed bound to
\[
\operatorname{error}^2\ge \sigma_3^2+
\frac{\sigma_2^2-\sigma_3^2}{2\sigma_2^2}\,d_\times^2.
\]
It improves the previous constant and holds for \(0<b<1\). Sharpness of the projector inequality does not establish sharpness of this final tensor approximation lower bound, because the crossed rank restriction is additional. The formula uses standard matrix orthogonal projection and singular value identities; no novelty claim.


### Exact crossed distance from two blocks

For \(0<b<1\), set \(h=b/3,\Delta=\sqrt{(1-b^2)^2+4h^2}\), \(\ell=\lambda_-=(1+b^2-\Delta)/2\). The removed eigencomponent \(\lambda_- vv^\top\) in the middle diagonal block has entries \(\alpha,-\beta,-\beta,\gamma\), where
\[
\alpha=\tfrac{\ell}{2}(1-(1-b^2)/\Delta),\quad
\gamma=\tfrac{\ell}{2}(1+(1-b^2)/\Delta),\quad
\beta=\ell h/\Delta.
\]
The crossed truncation blocks are
\[
D=\begin{pmatrix}1-\alpha&h\\h&b^2-\gamma\end{pmatrix},
\quad O=\begin{pmatrix}h&h+\beta\\h+\beta&h\end{pmatrix}.
\]
The first block is positive definite: the original retained middle diagonal block has positive diagonals, off-diagonal \(h+\beta\) and determinant zero; replacing the off-diagonal by \(h<h+\beta\) increases the determinant strictly. Its eigenvalues are
\[
\mu_\pm=\tfrac12\left[1+b^2-\ell\pm\sqrt{(1-\alpha-b^2+\gamma)^2+4h^2}\right].
\]
The singular values of \(O\) are \(2h+\beta,\beta\). Consequently \(d_\times^2\) is exactly the sum of the two smallest members of \(\{\mu_+^2,\mu_-^2,(2h+\beta)^2,\beta^2\}\), equivalently the minimum over six pairwise sums. This evaluates the improved lower bound \(\ell^2+(4h^2-\ell^2)d_\times^2/(8h^2)\) without deciding the spectral ordering by cases.

For illustration, the resulting bare/sharpened/reflected upper squared-error values, rounded (not certified decimal intervals), are: at \(b=1/4\), \(0.003041546/0.003052220/0.003071772\); at \(b=1/2\), \(0.046066434/0.046698500/0.048365812\); at \(b=3/4\), \(0.201653036/0.205648350/0.236284427\). The algebraic expressions above, not the rounded table, are the rigorous bounds. They remain separate lower and upper bounds rather than an exact unrestricted optimum.


### Asymptotic optimality of the reflected construction near rank one

Let \(b\to0^+\). Denote the bare middle-flattening squared lower bound by \(L_0\), the improved crossed lower bound by \(L_1\), and the reflected squared upper by \(U\). Exact binomial series of the radical and reflected energy give
\[
\lambda_-=\tfrac89 b^2-\tfrac8{81}b^4-\tfrac{56}{729}b^6+O(b^8),\quad
L_0=\tfrac{64}{81}b^4-\tfrac{128}{729}b^6+O(b^8),
\quad U=\tfrac{64}{81}b^4-\tfrac{128}{2187}b^6+O(b^8).
\]
For the crossed correction, \(\beta=\lambda_-h/\Delta=(8/27)b^3+O(b^5)\), and the determinant of its diagonal block is \(2h\beta+\beta^2=(16/81)b^4+O(b^6)\). Since its largest eigenvalue tends to one, \(\mu_-=(16/81)b^4+O(b^6)\). For sufficiently small positive \(b\), the two smallest crossed singular values are \(\mu_-\) and \(\beta\) by their orders, while the remaining two have orders \(1,b\). Therefore \(d_\times^2=(64/729)b^6+O(b^8)\). The improved gap multiplier \((4h^2-\lambda_-^2)/(8h^2)=1/2+O(b^2)\) now yields
\[
L_1=\tfrac{64}{81}b^4-\tfrac{32}{243}b^6+O(b^8),
\qquad U-L_1=\tfrac{160}{2187}b^6+O(b^8).
\]
All displayed series are expansions of analytic algebraic functions near zero, with positive radicands and denominators there after removing the explicit powers of \(b\). The identified singular ordering is for sufficiently small \(b>0\). By squeezing, the true optimal squared error for ordinary real border rank two (also for symmetric border rank two, since the reflected upper is symmetric) is asymptotic to \((64/81)b^4\). In particular the reflected upper witness is asymptotically optimal in relative squared error as \(b\to0^+\); the exact coefficient of \(b^6\) in the unrestricted optimum and exact optimum at nonzero \(b\) remain undetermined. This is an analytic asymptotic theorem, not a numerical fit.


## Classical Fourier diagonalization of the binary radial middle catalecticant

For \(T=(x^2+y^2)^m\), use normalized circle measure \(d\theta/(2\pi)\) and unit directions \(u_\theta=(\cos\theta,\sin\theta)\). The tensor is \(4^m/\binom{2m}m\) times the circle average of \(u_\theta^{\otimes2m}\), as follows from the even-power integral. Its middle flattening acts on \(\mathrm{Sym}^m(\mathbb R^2)\). Complexify with the Hermitian orthonormal vectors \(e_\pm=(e_1\pm i e_2)/\sqrt2\) and normalized symmetric basis \(w_j=\sqrt{\binom mj}\operatorname{sym}(e_+^{\otimes j}\otimes e_-^{\otimes(m-j)})\), \(0\le j\le m\), where \(\operatorname{sym}\) is the average over all slot permutations. The coordinates of \(u_\theta^{\otimes m}\) in this basis are \(2^{-m/2}\sqrt{\binom mj}\) times distinct unit phases with integer frequencies \(m-2j\) (up to simultaneous sign convention). Integrating their Hermitian outer products leaves precisely the diagonal Fourier energies. Consequently the nonzero eigenvalues are
\[
\lambda_j=\frac{2^m\binom mj}{\binom{2m}m},\quad j=0,\ldots,m.
\]
Real eigenvectors can be chosen as real and imaginary combinations of conjugate frequency pairs. On the symmetric subspace the determinant equals \([2^m/\binom{2m}m]^{m+1}\prod_{j=0}^m\binom mj\) and the spectral condition number is \(\binom m{\lfloor m/2\rfloor}\). The full flattening is zero on the orthogonal nonsymmetric subspace. Positive eigenvalues recover the classical rank lower bound \(m+1\); \(m+1\) equally spaced projective powers attain it by cancellation of harmonics of frequencies \(2k,\ 1\le |k|\le m\). This is a direct classical moment and Fourier calculation, not a novelty or unrestricted rank-approximation assertion.


### Classical harmonic spectrum in general dimension

For \(n\ge2\), decompose \(\mathrm{Sym}^m(\mathbb R^n)\), represented by homogeneous degree-\(m\) polynomials, into the orthogonal Fischer summands \(|x|^{2k}\mathcal H_\ell\), with \(\ell=m-2k\), \(0\le k\le\lfloor m/2\rfloor\), and \(\mathcal H_\ell\) the harmonic homogeneous polynomials of degree \(\ell\). The normalized tensor inner product is the polynomial Fischer inner product divided by \(m!\) (monomial squared norm \(\alpha!\) in the Fischer convention). The middle flattening of \(T=\|x\|^{2m}\) is the positive spherical moment operator multiplied by \((n/2)_m/(1/2)_m\).

For a harmonic \(h_\ell\), Gaussian expectation of \(h_\ell^2\) equals its Fischer squared norm: by Wick pairing, contractions inside a harmonic factor vanish, leaving cross pairings alone. Gaussian radial independence then gives
\[
\int_{S^{n-1}}h_\ell(u)^2\,d\sigma(u)
=\frac{\|h_\ell\|_{\mathrm{Fischer}}^2}{2^\ell(n/2)_\ell}.
\]
Multiplication by \(|x|^2\) is adjoint to the Laplacian in the Fischer product, and \(\Delta(|x|^{2j}h_\ell)=4j(\ell+n/2+j-1)|x|^{2j-2}h_\ell\). Thus
\[
\||x|^{2k}h_\ell\|_{\mathrm{Fischer}}^2
=4^k k!(\ell+n/2)_k\|h_\ell\|_{\mathrm{Fischer}}^2.
\]
Different harmonic degrees are orthogonal both in the Fischer decomposition and on the sphere; on the sphere \(|u|=1\). Polarizing the ratio of the two norms and including the moment multiplier yields the exact middle-flattening eigenvalues
\[
\lambda_k=\frac{m!}{2^m(1/2)_m k!}\frac{(n/2)_m}{(n/2)_{m-k}},
\qquad
\operatorname{mult}(\lambda_k)=\binom{n+\ell-1}{\ell}-\binom{n+\ell-3}{\ell-2},
\]
where the second binomial term is zero for \(\ell<2\). All are strictly positive, with determinant given by their product counting multiplicities. The full flattening is zero on the nonsymmetric complement. In dimension one the symmetric space is one-dimensional and its eigenvalue is simply one. For \(n=2\), this formula reproduces the classical Fourier spectrum above, with paired harmonic multiplicities except the central even mode. For \(m=2\), it gives \(2/3\) on traceless symmetric matrices and \((n+2)/3\) on the trace direction. This is a classical harmonic and moment diagonalization; no novelty claim.

### All-cut singular spectra and strongest quartic flattening bound

Take \(a+b=2m,\ a\le b\). In source harmonic degree \(\ell=a-2k\) let \(j=k+(b-a)/2\). The corresponding target component is \(|x|^{2j}\mathcal H_\ell\). With Fischer-unit harmonic \(h\), the two unit tensor polynomials are \(\sqrt{a!/[4^k k!(\ell+n/2)_k]}|x|^{2k}h\) and the analogous expression with \(b,j\). Their spherical pairing uses the same harmonic squared sphere norm \(1/[2^\ell(n/2)_\ell]\) and the moment multiplier \((n/2)_m/(1/2)_m\). Orthogonality of different degrees, and polarization within each degree, yield the exact nonzero singular values
\[
\sigma_\ell=\frac{\sqrt{a!b!}}{2^m(1/2)_m\sqrt{k!j!}}
\frac{(n/2)_m}{\sqrt{(n/2)_{\ell+k}(n/2)_{\ell+j}}},
\]
with multiplicity \(\dim\mathcal H_\ell\). Every cut has full rank on its smaller symmetric source, \(\binom{n+a-1}{a}\), and vanishes on its nonsymmetric source complement. Each cut's squared singular-value tail is an Eckart–Young lower bound for squared error of ordinary or symmetric rank-\(r\) tensor approximations and their closures.

For the middle cut, write \(q_k=\dim\mathcal H_{m-2k}\), \(K=\lfloor m/2\rfloor\), \(R_k=\sum_{j\ge k}q_j=\binom{n+m-2k-1}{m-2k}\), with \(R_{K+1}=0\). Since \(\lambda_k/\lambda_{k-1}=(n/2+m-k)/k>1\) for \(n\ge2\), the exact squared tail for \(R_{k+1}\le r\le R_k\) is \(\sum_{j<k}q_j\lambda_j^2+(R_k-r)\lambda_k^2\). The spectral condition number on the symmetric subspace is \(\binom{n/2+m-1}{K}\) (generalized binomial), and its minimum eigenvalue is \(2^m/\binom{2m}m\). Error smaller than this minimum requires full middle-flattening rank.

The middle cut need not dominate. For radial quartics \(m=2\), the \(1\mid3\) cut has \(n\) singular squares \((n+2)/3\), which also follows directly from the squared norm of a tensor slice. The \(2\mid2\) cut has squared eigenvalues \((n+2)^2/9\) once and \(4/9\) with multiplicity \(N-1,\ N=\binom{n+1}2\). For \(1\le r\le n\), their squared tail difference is
\[
L_{1\mid3}-L_{2\mid2}=\frac{n(n+4)-r(3n+2)}9.
\]
Thus the unbalanced lower bound is stronger exactly when \(r<n(n+4)/(3n+2)\); equality is at the threshold if integral. For \(r\ge n\) its tail is zero and the middle bound is nonnegative. For \(n=2,r=1\) the two squared tails are respectively \(4/3\) and \(8/9\). This establishes the strongest single-cut flattening bound for quartics, not its attainability by tensors. These are direct classical moment and matrix approximation consequences, not novelty claims.

### Exact strongest single-cut profile for radial sextics

For \(T=\|x\|^6\), write \(N_2=\binom{n+1}{2}\), \(N_3=\binom{n+2}{3}\). Direct substitution in the all-cut formula above gives these squared singular values:
- \(1\mid5\): \((n+2)(n+4)/15\), multiplicity \(n\).
- \(2\mid4\): \((n+2)(n+4)^2/75\), multiplicity one; \(8(n+4)/75\), multiplicity \(N_2-1\).
- \(3\mid3\): \((n+4)^2/25\), multiplicity \(n\); \(4/25\), multiplicity \(N_3-n\).

Their total sums are all \(n(n+2)(n+4)/15=\|T\|_F^2\). Let \(C_{ab}(r)\) denote the captured sum of the \(r\) largest squared singular values of cut \(a\mid b\) (zero-value padding after full rank). Its tail is \(\|T\|_F^2-C_{ab}(r)\). For \(1\le r\le n\), \(C_{15}(r)\ge C_{33}(r)\) because \((n+2)(n+4)/15\ge(n+4)^2/25\) for \(n\ge2\); for \(r\ge n\) the \(1\mid5\) tail vanishes. Comparing the remaining cuts gives
\[
75(C_{24}-C_{33})=
\begin{cases}
(n+4)[n(n+6)-(3n+4)r], &1\le r\le n,\\
-2n(n+1)(n+6)+(8n+20)r,&n\le r\le N_2.
\end{cases}
\]
For \(r>N_2\) the \(2\mid4\) tail is zero. Thus the strongest cut is the middle cut below \(r_-=n(n+6)/(3n+4)\), the \(2\mid4\) cut strictly between \(r_-\) and \(r_+=n(n+1)(n+6)/(4n+10)\), and the middle cut above \(r_+\); ties at integral thresholds, and both are zero for \(r\ge N_3\). Here \(1\le r_-<n<r_+<N_2\) for \(n\ge2\). Example \(n=2\): the difference \(C_{24}-C_{33}\) at \(r=1,2,3\) is \(36/75,-24/75,12/75\). These are exact matrix-tail bounds, not statements of tensor attainment or priority.
