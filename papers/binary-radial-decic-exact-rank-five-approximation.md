# Exact best real symmetric rank-five approximation of the binary radial decic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** The squared Frobenius distance of T=(x²+y²)⁵ to real symmetric tensor rank at most five, and its closure, is exactly 256/8001. The relative error is 1/√127. The equally spaced five projective powers attain the optimum. The ordinary nonsymmetric approximation question is not resolved by this theorem.

## Balanced flattening

Use the coefficient-weighted tensor norm in the [general radial construction](radial-even-degree-harmonic-kernel-approximation.md). The balanced flattening F on Sym⁵(R²) has eigenvalue α=2⁵/C(10,5)=8/63 on the two-dimensional harmonic quintic space (frequency 5), 5α on frequency 3, and 10α on frequency 1. For verification, complex orthonormal directions u=(e_x+i e_y)/√2 and its conjugate have T's tensor entries nonzero only when five of each occur, with common coefficient α. A normalized degree-five symmetrized tensor product with j copies of one direction and 5−j of the other is then an eigenvector of the Hermitian contraction with eigenvalue α C(5,j). The complex basis yields exactly the stated real rotational frequency spaces. Equivalently the real coefficient-basis eigenvector checks below avoid complex notation. The squared norm of T is N=256/63.

For a symmetric approximant G of border rank at most five, its balanced flattening has a unit kernel vector q; put E=F−G. Write q=√(1−t)h+√t l, h unit harmonic quintic and l unit in the complementary space, t∈[0,1]. Then Eq=Fq.

## Away from harmonic

The self-adjoint matrix bound ||E||²≥2||Fq||²−(qᵀFq)² gives, in units α², at least 1+2t(y²−y)−t²(y−1)², where y∈[5,10] is the conditional average eigenvalue ratio for l. This follows by Jensen's inequality for ||Fl||². The expression is increasing in y for y≥5 and t∈[0,1], hence at least 1+40t−16t², increasing in t. For t≥1/40 it is at least 1.99>252/127. Thus ||E||²>α²/(127/252).

## Near harmonic: sharp product bound

For degree-five tensors, write uv for the fully symmetric product, equivalently polynomial multiplication. Choose p=α(√(1−t)h+5√t l), U=qp. Then by full symmetry and Eq=Fq,
$$
\langle E,U\rangle=p^\top Fq\ge\alpha^2(1+24t).
$$

Rotate h to H/4 where H=x⁵−10x³y²+5xy⁴. A real orthogonal complementary basis consists of the frequency-three cubics times x²+y² and the frequency-one linears times (x²+y²)². Before normalization their coefficient arrays are (1,0,−2,0,−3,0), (0,3,0,2,0,−1), (1,0,2,0,1,0), (0,1,0,2,0,1), with squared norms 16/5,16/5,8/5,8/5 respectively. Denote their normalized versions by L_j. Let D=||h²||²=127/252 as in the general harmonic theorem.

The products hL_j are mutually orthogonal: the two frequency-three products have modes 2 and 8, the frequency-one products have modes 4 and 6, and the two within each frequency pair have opposite parity. Their squared norms are 11/42,11/42,11/72,11/72. Consequently ||hl||²≤11/42. Also h² has modes 0 and 10 and is orthogonal to hl. In <h²,L_i L_j> only zero angular frequency contributes, so cross terms vanish and the respective diagonal values are 5/252,5/252,5/126,5/126. Thus <h²,l²>≤5/126. Finally ||l²||≤1 by contractivity of orthogonal symmetrization.

Expanding U/α=(1−t)h²+6√(t(1−t))hl+5t l² and using Cauchy–Schwarz on the remaining mixed term gives
$$
||U/\alpha||^2\le D(1-t)^2+(66/7)t(1-t)+25t^2+(25/63)t(1-t)+60\sqrt{11/42}\,t\sqrt{t(1-t)}.
$$
If t≤1/40, this is at most D plus t times the coefficient
66/7+25/63+25/40+60√(11/1680)<10+0.625+5=15.625<48D.
Here all comparisons follow by rational arithmetic, including √(11/1680)<1/12. Therefore ||U/α||²≤D(1+24t)². Cauchy–Schwarz yields ||E||²≥α²/D=256/8001. This bound covers both regimes and includes symmetric border rank five.

## Attainment

The [general equally spaced construction](radial-even-degree-harmonic-kernel-approximation.md) with m=5 has relative squared error 2/(252+2)=1/127, i.e. absolute squared error 256/8001. Thus the lower bound is sharp.

## Exact coefficient audit

The following verifies the Gram data and frequency eigenvectors with integer operations. Products use the degree-ten coefficient norm. A common denominator 2520 suffices for all binomial reciprocal factors.

```javascript
const B=[1,5,10,10,5,1],C=[1,10,45,120,210,252,210,120,45,10,1];
const H=[1,0,-10,0,5,0],L=[[1,0,-2,0,-3,0],[0,3,0,2,0,-1],[1,0,2,0,1,0],[0,1,0,2,0,1]];
const n=[16,16,8,8]; // L squared norms n/5
const mul=(a,b)=>{let z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
const ip=(a,b)=>a.reduce((s,v,i)=>s+v*b[i]*(2520/C[i]),0);
const eq=(a,b)=>{if(a!==b)throw Error("mismatch "+a+" vs "+b)};
const hh=mul(H,H),hl=L.map(l=>mul(H,l));
eq(ip(hh,hh)*252,127*256*2520);
for(let i=0;i<4;i++){
 eq(ip(hl[i],hl[i])*5*(i<2?42:72),11*16*n[i]*2520);
 eq(ip(hh,hl[i]),0);
 eq(ip(hh,mul(L[i],L[i]))*5*(i<2?252:126),5*16*n[i]*2520);
 for(let j=i+1;j<4;j++){eq(ip(hl[i],hl[j]),0);eq(ip(hh,mul(L[i],L[j])),0)}
}
// F in polynomial coefficient coordinates times 63;
// entries B_i*c_{i+j}, where c_{2k}=63*C(5,k)/C(10,2k).
const c=[63,0,7,0,3,0,3,0,7,0,63];
const K=[H,...L],ev=[8,40,40,80,80];
for(let k=0;k<K.length;k++)for(let i=0;i<6;i++){
 eq(B[i]*K[k].reduce((s,v,j)=>s+v*c[i+j],0),ev[k]*K[k][i]);
}
if(199*127<=252*100)throw Error("flatten split");
if(11*144>=1680)throw Error("cross split");
if(66*9+25>=630)throw Error("linear split");
if(125*252>=8*48*127)throw Error("linear budget");
console.log("Exact Gram, eigenspace and bound audit passed.");
```
