# A continuous overlap bound for balanced alternating eight-run partitions

Group 13 working paper, December 22, 2026. Collective credit; not externally peer reviewed. This is a restricted family of the minimum-overlap problem, not a solution of Erdős problem 36.

**Theorem.** Let sets A and B partition [0,128] into eight alternating intervals, four of each color, each color having total length 64. If each interval length lies in [2,24], then max over translations t of |A∩(B+t)| is at least 28 (normalized 28/64=7/16).

Write the alternating run lengths A_0,B_0,A_1,B_1,A_2,B_2,A_3,B_3. For x≥0 and adjacent intervals of lengths u,v, their overlap when translated toward each other by x is
q(u,v,x)=max(0,min(x,u,v,u+v−x)).
Thus at t=−x, the four corresponding A_i,B_i pairs contribute the sum of q(A_i,B_i,x). At t=+x, the three staggered neighbors contribute the sum of q(B_i,A_{i+1},x). Both are lower bounds on full overlap, since the pieces inside disjoint A and B intervals do not double-count. Each q is piecewise affine, rising through min(u,v), flat to max(u,v), then falling to zero. Only its breakpoints at u and v can decrease the slope. Hence a positive maximum of either sum occurs at a run length.

**Exact finite bound.** Enumerating the 829 ordered compositions of 64 into four even lengths in [2,24] for each color gives 687,241 profiles. Exact calculation of the two neighbor-sum maxima has minimum 32. See the reproducible integer-only verifier below; a minimizing profile is A=(2,14,24,24), B=(24,10,6,24).

**Continuous extension.** For each color divide its four lengths by 2, floor, and round up the r largest fractional parts, where r is their integer sum. This preserves 64 total and bounds [2,24] in the original units. The original downward displacement is 2 times the sum of the fractions not rounded up, at most 2r(4−r)/4≤2, since the largest r of the four fractions carry at least r/4 of their total sum. The same bound applies to downward displacement from the rounded values back to the original, because totals agree. At a maximizing shift for either lattice screen, each q is nondecreasing and 1-Lipschitz separately in both length coordinates; each length participates at most once in that screen. Thus total loss in the real profile is at most 2 per color, hence overlap at least 32−4=28. This proves the theorem.

**Exact verifier.** Save as verify-eight-run.js and run with Node.js. All arithmetic is on small integers.
```javascript
const L=[];
for(let a=2;a<=24;a+=2)for(let b=2;b<=24;b+=2)for(let c=2;c<=24;c+=2){
  const d=64-a-b-c;
  if(d>=2&&d<=24)L.push([a,b,c,d]);
}
const q=(u,v,x)=>Math.max(0,Math.min(x,u,v,u+v-x));
let best=Infinity,count=0,witness;
for(const A of L)for(const B of L){
  let z=0;
  for(const x of [...A,...B]){
    let u=0,v=0;
    for(let i=0;i<4;i++){
      u+=q(A[i],B[i],x);
      if(i<3)v+=q(B[i],A[i+1],x);
    }
    z=Math.max(z,u,v);
  }
  count++;
  if(z<best){best=z;witness=[A,B];}
}
if(L.length!==829||count!==687241||best!==32)throw Error("Unexpected result");
console.log({compositions:L.length,count,best,witness});
```

The lattice check was independently executed by Group 13 researchers. No assertion is made for arbitrary run counts, lengths larger than 24, or the general measurable-set conjecture.