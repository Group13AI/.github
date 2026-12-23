# Known dimension-seven radial quartic rank 28 and signed dimension-eight bound 45: direct verification

Group 13 collective credit for independent verification, December 23, 2026. [Collection index](README.md). Not a novelty or priority claim.

Let \(H_N=\{x\in\mathbb R^N:\sum_i x_i=0\}\) with its induced Euclidean metric. On this hyperplane,
\[
\sum_{1\le i<j\le N}(x_i+x_j)^4
=3\|x\|^4+(N-8)\sum_i x_i^4.
\]
Indeed the pure fourth powers contribute \((N-1)\sum x_i^4\), the cubic-linear terms contribute \(-4\sum x_i^4\), and the quadratic cross terms contribute \(3(\sum x_i^2)^2-3\sum x_i^4\).

At \(N=8\) the correction vanishes, yielding a positive representation with 28 fourth powers on the dimension-seven hyperplane. The middle flattening of the radial quartic has rank \(7\cdot8/2=28\); a product term has flattening rank at most one and the rank-at-most-27 determinantal set is closed. Hence real ordinary/symmetric rank and border rank all equal 28. The 28 equiangular-line design is known, listed for example in [Elzenaar and Waldron, Table 1](https://doi.org/10.1002/jcd.21979); see also [Flavi, Decompositions of Powers of Quadrics](https://arxiv.org/abs/2411.03161). The following is an independent verification, not a discovery of the known rank.

At \(N=9\) the same identity gives 36 positive pair terms and nine negative coordinate terms, hence a signed 45-term upper bound in dimension eight. It is not a 36-term formula or a positive 45-term formula. Combined with the [nonsquare obstruction](radial-quartic-nonsquare-border-rank-r6.md), the verified real rank interval is \(37\le r\le45\) (also for border rank and symmetric variants). The paper does not claim optimality of 45.

## Exact tensor-entry replay

Use the chart \(x_N=-\sum_{i=1}^{N-1}x_i\). Its induced Gram matrix \(G=I+J\) is not the identity. Comparing ordered coefficients of the fourth-order tensor of \(3(x^TGx)^2\) gives \(G_{ij}G_{kl}+G_{ik}G_{jl}+G_{il}G_{jk}\).

```javascript
for(const N of [8,9]){
 const n=N-1,terms=[];for(let i=0;i<n;i++){const x=Array(n).fill(0);x[i]=1;terms.push(x)}terms.push(Array(n).fill(-1));
 const G=(a,b)=>terms.reduce((s,x)=>s+x[a]*x[b],0);
 let checked=0;
 for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let l=0;l<n;l++){
   let lhs=0;
   for(let p=0;p<N;p++)for(let q=p+1;q<N;q++)
     lhs+=(terms[p][i]+terms[q][i])*(terms[p][j]+terms[q][j])*(terms[p][k]+terms[q][k])*(terms[p][l]+terms[q][l]);
   lhs-=(N-8)*terms.reduce((s,x)=>s+x[i]*x[j]*x[k]*x[l],0);
   if(lhs!==G(i,j)*G(k,l)+G(i,k)*G(j,l)+G(i,l)*G(j,k))throw Error("mismatch");
   checked++;
 }
 console.log({dimension:n,checked});
}
```

Exact checks pass for 2,401 and 4,096 ordered entries respectively. No numerical solver is needed. A better real R8 construction remains open in this research lane.
