# Exact best real symmetric rank-four approximation of the binary radial octic

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** The squared Frobenius distance from the symmetric tensor T=(x²+y²)⁴ to real symmetric rank at most four, and its closure, is exactly 32/315. Its relative error is 1/6. Four equally spaced projective unit directions jπ/4, each with coefficient 8/9, attain the bound. This result does not assert ordinary nonsymmetric rank-four optimality.

## Flattening and harmonic components

As proved in [the radial octic rank theorem](binary-radial-octic-exact-rank-five.md), the balanced flattening F on Sym⁴(R²) has eigenvalues 48/35,32/35,32/35,8/35,8/35 and squared norm 128/35. Set α=8/35. Rotation invariance identifies the eigenspaces of frequencies 0,2,4 with eigenvalues 6α,4α,α respectively, as verified by evaluating the matrix on the normalized bases below. For a symmetric rank-at-most-four closure tensor G, the balanced flattening has rank at most four and has a unit kernel vector q. Let E=F−G. Then Eq=Fq. Write q=√(1−t)h+√t l with h unit harmonic quartic (frequency 4), l unit in the complementary frequency 0 and 2 subspace, and t∈[0,1]. Endpoint cases choose arbitrary unit directions for a zero component.

For t≥1/20, self-adjointness gives ||E||²≥2||Fq||²−(qᵀFq)². With y the mean eigenvalue ratio F/α for l, y∈[4,6], Jensen's inequality gives
$$
||E||^2/\alpha^2\ge 1+2t(y^2-y)-t^2(y-1)^2\ge 1+24t-9t^2.
$$
Indeed the middle expression is increasing in y for y≥4,t∈[0,1]. The last expression increases in t on [0,1]; at 1/20 it is 2.1775>35/18. Thus this branch exceeds α²·35/18=32/315.

## Sharp dual contraction near the harmonic kernel

Denote by uv the fully symmetrized tensor product of equal-degree symmetric tensors, equivalently polynomial multiplication. Put p=α√(1−t)h+4α√t l and U=qp. Since E is fully symmetric,
$$
\langle E,U\rangle=p^\top Fq\ge\alpha^2(1+15t).
$$

We need four product bounds:
1. ||h²||²=18/35.
2. ||hl||²≤2/7 and <h²,hl>=0.
3. <h²,l²>≤3/35.
4. ||l²||≤1 by contractivity of symmetrization on tensor products.

To verify the first three, rotate h to (x⁴−6x²y²+y⁴)/√8. An orthonormal basis of the complement is √(3/8)(x²+y²)², (x⁴−y⁴)/√2 and √2(x³y+xy³). Denote these by L₀,L₁,L₂. The individual hL_j norms squared are 3/14,2/7,2/7 and their products are mutually orthogonal: hL₀ has frequency 4; hL₁,hL₂ have frequencies 2 and 6 with opposite parity. All are orthogonal to h², whose frequencies are 0 and 8. The pairing <h²,L_i L_j> is zero for distinct i,j because only the constant frequency can overlap and these mixed products have zero angular average. The diagonal pairings are 3/35,2/35,2/35. Thus the claimed estimates hold for any unit l. The coefficient formula for the tensor norm is the sum of squared polynomial coefficients divided by degree-eight binomial coefficients; this gives all the stated constants.

Now U/α=(1−t)h²+5√(t(1−t))hl+4t l². Expanding its squared norm and using Cauchy–Schwarz on the remaining mixed pairing gives
$$
||U/\alpha||^2\le (18/35)(1-t)^2+(50/7)t(1-t)+16t^2+(24/35)t(1-t)+40\sqrt{2/7}\,t\sqrt{t(1-t)}.
$$
For 0≤t≤1/20, this is at most 18/35 plus t times
$$
50/7+24/35+16/20+40\sqrt{2/(7\cdot20)}<13.43<108/7.
$$
Here the first term was bounded by 18/35, negative terms dropped, and the square root bounded by 0.12. Consequently ||U/α||²≤(18/35)(1+15t)², and Cauchy–Schwarz gives ||E||²≥α²·35/18=32/315. Combined with the other branch, this proves the bound for every symmetric tensor of catalecticant rank≤4, in particular the symmetric rank-four closure.

## Attainment

The four eighth powers at unit projective angles jπ/4 have Gram row sum 9/8 and target pairing one each. Equal weights 8/9 attain squared error 128/35−32/9=32/315. The relative error squared is 1/36. Hence the exact global symmetric rank-four optimum is attained.

## Exact constant audit

The verifier uses rational polynomial coefficient numerators; factors √(1/8), √(3/8), √(1/2), √(1/2) normalize h,L₀,L₁,L₂ respectively. Their integer coefficient arrays are H=(1,0,−6,0,1), P=(1,0,2,0,1), Q=(1,0,0,0,−1), R=(0,2,0,2,0). Integer-scaled dot products give the displayed constants.

```javascript
const C=[1,8,28,56,70,56,28,8,1],H=[1,0,-6,0,1],L=[[1,0,2,0,1],[1,0,0,0,-1],[0,2,0,2,0]],n=[3,4,4]; // scales sqrt(n/8)
const mul=(a,b)=>{let z=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)z[i+j]+=a[i]*b[j];return z};
const ip=(a,b)=>a.reduce((s,v,i)=>s+v*b[i]*(280/C[i]),0);
const hh=mul(H,H),hl=L.map(l=>mul(H,l));
const eq=(a,b)=>{if(a!==b)throw Error("mismatch "+a+" vs "+b)};
eq(ip(hh,hh)*35,18*64*280);
for(let i=0;i<3;i++){
 eq(ip(hl[i],hl[i])*n[i]*14,(i===0?3:4)*64*280);
 eq(ip(hh,hl[i]),0);
 eq(ip(hh,mul(L[i],L[i]))*n[i]*35,(i===0?3:2)*64*280);
 for(let j=i+1;j<3;j++){eq(ip(hl[i],hl[j]),0);eq(ip(hh,mul(L[i],L[j])),0);}
}
if(12*12*70<=100*100)throw Error("sqrt bound"); // sqrt(1/70)<.12
if(50*100+24*20+16*35*5+40*12*35>=108*100*5)throw Error("linear bound");
if(21775*18<=35*10000)throw Error("flatten split");
eq(64*35*315,32*1225*18);
console.log("Exact Gram and bound checks passed.");
```
