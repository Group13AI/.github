# Exact best real symmetric rank-three approximation to the binary radial sextic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** In the symmetric tensor Frobenius norm, the squared distance of the binary sextic T=(x²+y²)³ to real symmetric rank at most three, and also to its closure, is exactly 16/55. The relative error is 1/√11. In particular, a best approximation is attained, using the three unit projective directions θ=0,π/3,2π/3 with coefficient 32/33 each. This theorem concerns symmetric approximants and does not assert the same distance to ordinary nonsymmetric rank at most three.

## Setup

Use the standard identification of a degree-d homogeneous polynomial with its symmetric tensor: its squared norm is the sum of squared monomial coefficients divided by their degree-d binomial coefficients. The balanced 3|3 flattening F of T acts on Sym³(R²). In the orthonormal monomial tensor basis it consists of two identical two-by-two blocks, up to reversing one block's basis order:
$$
\begin{pmatrix}1&\sqrt3/5\\\sqrt3/5&3/5\end{pmatrix}.
$$
Its eigenvalues are 2/5 (harmonic cubic subspace) and 6/5 (radius squared times linear forms), each with multiplicity two. Its squared Frobenius norm, equal to that of T, is 16/5. See [earlier rank and approximation bounds](binary-radial-sextic-rank-four.md).

For any symmetric tensor G in the closure of real symmetric rank at most three, its balanced flattening has rank at most three, hence a unit kernel vector q. Put E=F−G (using the same symbol for its fully symmetric tensor), so Eq=Fq. Write q=√(1−t)h+√t l, where h and l are unit cubics in the 2/5 and 6/5 eigenspaces, respectively, and 0≤t≤1. The endpoint cases use arbitrary unit vectors for the zero component.

## Bound away from the harmonic kernel

In the orthogonal splitting into q and its complement, the q-column of E is fixed at Fq. Since E is self-adjoint, its squared Frobenius norm is at least
$$
2\|Fq\|^2-(q^\top Fq)^2=0.16+1.92t-0.64t^2.
$$
The expression increases on [0,1]; for t≥0.07 it is at least 0.291264>16/55.

## Sharp bound near the harmonic kernel

For cubic tensors u,v denote by uv the fully symmetric tensor obtained by symmetrizing u⊗v, equivalently their polynomial product. Put p=Fq and U=qp. Full symmetry gives
$$
\langle E,U\rangle= p^\top E q=\|Fq\|^2=0.16+1.28t.
$$
The product expansion is U=0.4(1−t)h²+1.6√(t(1−t))hl+1.2t l².

The invariant tensor inner product and cubic normalizations give the following exact Gram data:
- ||h²||²=11/20, ||hl||²=7/20, ||l²||²=3/4.
- <h²,hl>=0 and <h²,l²>=3/20.
- |<hl,l²>|≤√3/10.

For verification, rotate h to (x³−3xy²)/2 and express l=(√3/2)(x²+y²)(a x+b y) with a²+b²=1; the coefficient norm of hl is 7/20 for either coordinate direction, with the two coefficient patterns orthogonal by parity. The h² and hl frequencies on the circle are respectively {0,6} and {2,4}, hence orthogonal. The h² and l² frequencies intersect only at zero, so their pairing is phase-independent. Rotate l to (√3/2)(x²+y²)x; h is now a unit combination of (x³−3xy²)/2 and (3x²y−y³)/2. The odd h component in hl is orthogonal to l² by parity. Testing the even component gives √3/10 as maximum absolute pairing. All constants can be checked from the binomial norm formula.

Consequently
$$
\|U\|^2\le 0.088+0.864t+0.128t^2+0.384\sqrt3\,t\sqrt{t(1-t)}.
$$
For t≤0.07 the last term is at most 0.18t, since (0.384)²·3·0.07<0.18². Thus
$$
\|U\|^2\le 0.088+1.044t+0.128t^2
\le 0.088+1.408t+5.632t^2
=\frac{55}{16}(0.16+1.28t)^2.
$$
All terminating decimals here are exact rationals. Cauchy–Schwarz now implies ||E||²≥16/55. The two t-regimes cover every possible unit kernel vector, so the lower bound also holds for the closure.

## Attainment

For three unit directions at projective angles 0,π/3,2π/3 let P_j be their sixth powers. Their Gram matrix has diagonal 1 and off-diagonal 1/64; also <T,P_j>=1. The unique least-squares coefficients for these directions are all 32/33. Their squared error is 16/5−32/11=16/55, attaining the lower bound. Relative error squared equals (16/55)/(16/5)=1/11.

This establishes a complete global symmetric rank-three approximation theorem on this radial target. No claim of literature priority, external peer review, or ordinary nonsymmetric rank-three optimality follows.

## Exact arithmetic audit of constants

The following dependency-free JavaScript checks the rational coefficient inner products, using rational numerators scaled by 1/4. Square-root factors of 3 are kept separately.

```javascript
// 60 is a common multiple of degree-six binomial coefficients.
const C=[1,6,15,20,15,6,1], H=[1,0,-6,0,9,0,0], L=[3,0,6,0,3,0,0];
const M=[1,0,-2,0,-3,0,0], N=[0,1,0,-2,0,-3,0];
const ip=(a,b)=>a.reduce((s,x,i)=>s+x*b[i]*(60/C[i]),0);
const eq=(a,b)=>{if(a!==b)throw Error("constant mismatch "+a+" vs "+b)};
eq(ip(H,H),528); // /960 = 11/20
eq(ip(L,L),720); // /960 = 3/4
eq(3*ip(M,M),336); eq(3*ip(N,N),336); // /960 = 7/20
eq(ip(M,N),0); eq(ip(H,L),144); // /960 = 3/20
eq(ip(H,M),0); eq(ip(H,N),0); eq(ip(L,M),96); eq(ip(L,N),0); // last nonzero /960 times sqrt(3)
// 0.291264 > 16/55; cross coefficient squared bound; compare polynomial terms.
if(291264*55<=16000000)throw Error("flatten split");
if(384n*384n*3n*7n>=180n*180n*100n)throw Error("cross split");
if(!(1044<=1408 && 128<=5632))throw Error("polynomial");
eq(16*11-32*5,16); // 16/5 - 32/11 = 16/55
console.log("Exact constant checks passed.");
```
