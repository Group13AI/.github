# Exact continuous overlap bound for every balanced partition with at most eight alternating runs

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. The unrestricted Erdős problem 36 is still open; the theorem establishes the complete family of at most eight runs.

**Theorem.** Let [0,128] be partitioned into sets A and B, each of measure 64, with at most eight alternating color runs. Then max over t |A∩(B+t)|≥25. Equivalently, on a normalized interval of length 2 with each color of measure 1, the bound is 25/64=0.390625, greater than 0.38063623.

## Proof reduction

By possibly exchanging colors, the first nonempty run has color A. Pad with zero-length alternating runs at the end to reach exactly eight runs (four A and four B slots). This does not change the sets up to endpoints. Write within-color cumulative prefixes X=(a,c,e,b,d,f). The nine interval endpoints are V=(0,a,a+b,c+b,c+d,e+d,e+f,64+f,128). The feasible prefix domain consists of two nondecreasing triples in [0,64].

Round each prefix to the nearest even integer using a consistent monotone rounding rule; the endpoints 0 and 64 stay fixed. Each prefix moves at most one and ordered prefixes remain ordered, even if some gaps become zero. Therefore each feasible profile lies in a radius-one box around one of 6545 nonnegative even lattice compositions per color. If all eight lattice gaps are positive, that center's box is already certified by the [minimum-length-two proof](eight-run-overlap-minimum-length-2.md). Crucially its affine or immediate-neighbor certificate holds on the entire feasible portion of the prefix box, even for actual profiles having a run shorter than two; the argument does not require the actual gaps to be bounded below. We need only certify centers having at least one zero gap.

The immediate-neighbor sum at shifts ±x uses q(u,v,x)=max(0,min(x,u,v,u+v−x)); valid when u or v is zero as well. At any radius-one box, balanced displacement reduces at most 3 length units per color and q is nondecreasing and 1-Lipschitz in each run length. Thus a center score≥32 certifies ≥26 on the entire feasible box. Otherwise use each of the 32 affine shifts T=V_p−V_r, p=0,...,7,r=1,...,8,p+r odd. For A run [V_i,V_{i+1}], i even, and shifted B run [V_j+T,V_{j+1}+T], j odd, overlap equals the nonnegative part of the minimum of the two lengths and the two cross-endpoint differences V_{i+1}−V_j−T, V_{j+1}−V_i+T. An affine form l(X)=c+w·X is bounded below on a box of radius ρ by l(center)−ρΣ|w_i|. Sum the sixteen clipped lower bounds and try all shifts. Passing at 25 certifies the full feasible box. Empty intervals contribute zero. Subdivision into 64 children is exact; even boxes lacking feasible profiles can be treated by the same arithmetic.

## Exact computation

The complete lattice has 42,837,025 ordered center pairs; 20,205,025 positive pairs were already covered. Of the remaining 22,632,000 with at least one zero gap, 10,058,446 need affine checks. All but 1,902 pass at radius one. The 121,728 radius-half children leave 498 requiring one more subdivision. All 31,872 quarter-radius children pass. No unresolved boxes remain. The arithmetic is exact integer or binary dyadic arithmetic throughout. The independent replay uses an equivalent optimized affine evaluator; the portable reference code below follows the earlier manuscript convention.

Thus the feasible domain is fully covered, proving the theorem for every real nonnegative profile, not merely sampled or positive lattice profiles.

Run this verifier after the earlier minimum-length-two certificate (which in turn references earlier covered boxes). It requires no packages and may take several minutes.

```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=0;a<=64;a+=2)for(let b=0;b<=64;b+=2)for(let c=0;c<=64;c+=2){
 let d=64-a-b-c;if(d>=0&&d<=64)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 if(Math.min(...A,...B)>0)continue;
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];
for(const X of miss)for(let m=0;m<64;m++){
  child++;const Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
  if(!cert(Y,.5))miss2.push(Y);
}
let quarter=0,fail=0;
for(const X of miss2)for(let m=0;m<64;m++){
  quarter++;const Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));
  if(!cert(Y,.25))fail++;
}
const result={profiles:L.length**2,tough,remaining:miss.length,child,remainingHalf:miss2.length,quarter,fail};
if(L.length!==6545||all.length!==32||tough!==10058446||miss.length!==1902||child!==121728||miss2.length!==498||quarter!==31872||fail!==0)throw Error(JSON.stringify(result));
console.log(result);


```

## Corollary for nine-run boundary profiles

Suppose a balanced nine-run partition on the same length-128 scale has a run of length ℓ≤0.31964064. Recolor that run as the opposite color; this reduces the number of runs by at least one (an interior run merges with both neighbors). Restore balance by recoloring a segment of length ℓ at the edge of an opposite-color run adjacent to an existing run of the depleted color, extending the latter. Such an opposite run exists with length at least ℓ: the excess color has total 64+ℓ and at most five runs, so a longest run has length at least (64+ℓ)/5>ℓ; since both colors remain nonempty, every opposite-color run touches one of the depleted-color runs. This restoration does not increase the number of runs. The resulting balanced partition has at most eight runs.

For any fixed shift, if A is changed by removing and adding at most ℓ mass, and B is its complement changed by the opposite edits, the overlap |A∩(B+t)| decreases by at most 2ℓ: only removal from A or removal from shifted B can remove previously counted points. Apply the theorem to the edited partition at its best shift and then transfer back. The original maximum is at least 25−2ℓ≥64×0.38063623. The inequality is strict when ℓ<0.31964064. This handles an explicit boundary strip of the nine-run family, not its full interior. No new conjecture-resolution claim is made.
