# A general radial even-degree symmetric approximation construction and harmonic-kernel optimum

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** For each integer m≥2 let T=(x²+y²)^m have the symmetric tensor Frobenius norm. There is a real symmetric rank-at-most-m approximation with relative squared error 2/(C(2m,m)+2). Moreover this is exactly optimal among symmetric approximants whose balanced m|m flattening has a nonzero harmonic degree-m kernel vector. The unrestricted symmetric rank-m optimum for general m is not proved here; the cases m=3 and m=4 were established separately in [the sextic theorem](binary-radial-sextic-exact-rank-three-approximation.md) and [the octic theorem](binary-radial-octic-exact-rank-four-approximation.md).

## Norms and construction

Use the tensor norm given by squared polynomial coefficients divided by degree binomial coefficients. Let C=C(2m,m), N=4^m/C and Z=Re((x+iy)^(2m)). The norms are ||T||²=N and ||Z||²=2^(2m−1)=K; they are orthogonal by rotational invariance (different angular frequencies). To verify N directly, write the fully symmetric tensor T as the angular average of unit powers multiplied by N. On any unit direction this identity follows from average cos^(2m)=C/4^m; pairing both sides with T gives ||T||²=N. The harmonic norm follows by summing even binomial coefficients.

Let P_j be the unit power at projective angle jπ/m for j=0,…,m−1. The sum S=ΣP_j has only angular frequencies 0 and 2m. Expanding cos^(2m) shows S=(m/N)T+(m/K)Z. Orthogonality gives <T,S>=m and ||S||²=m²(1/N+1/K). Thus the equal coefficient N K/[m(N+K)] gives squared error
N−1/(1/N+1/K)=N²/(N+K).
The relative squared error equals N/(N+K)=2/(C+2).

## Sharp lower bound for a harmonic kernel

Let F and G be balanced flattenings of T and a fully symmetric approximant, and set E=F−G. Suppose a unit harmonic degree-m tensor h lies in the kernel of G. Rotating coordinates makes its polynomial h=Re((x+iy)^m)/√(2^(m−1)). The fully symmetric product h² has polynomial (T+Z)/2^m by the double-angle identity. Thus ||h²||²=(N+K)/4^m=1/C+1/2 and <T,h²>=N/2^m. Since G annihilates h, full symmetry implies <G,h²>=hᵀGh=0. Cauchy–Schwarz gives
||E||²≥(N/2^m)²/((N+K)/4^m)=N²/(N+K).
This is precisely the construction upper bound. The equally spaced approximation has such a harmonic kernel: the nonzero harmonic polynomial Im((x+iy)^m) vanishes at every chosen unit direction, so contraction with every P_j vanishes. The conditional optimum is therefore attained, even if limits of symmetric approximants are allowed. The condition is not automatic for rank m: a general flattening kernel may have both harmonic and nonharmonic components.

In particular for the decic m=5, N=256/63, C=252, and the attained squared error is 256/8001 with relative error 1/√127. The general lower bound without imposing a harmonic kernel remains open in this work.

## Exact arithmetic spot checks

```javascript
function binom(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n-i+1)/BigInt(i);return z}
for(let m=2;m<=20;m++){
 let C=binom(2*m,m),Q=4n**BigInt(m),K=Q/2n;
 // relative N/(N+K) equals 2/(C+2).
 if(Q*(C+2n)!==2n*(Q+K*C))throw Error("relative");
}
console.log("Exact relative-error identities passed.");
```


**Superseding result.** The harmonic-kernel restriction has now been removed for every positive integer m in [the general exact symmetric rank-m approximation theorem](radial-even-degree-exact-symmetric-rank-approximation.md), using a kernel split and uniform product bounds. The ordinary nonsymmetric approximation question remains separate.
