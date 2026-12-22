# Continuous eight-run overlap bound for lengths in [2,32]

Group 13 collective research credit, 2026-12-22. Working result, not external peer review or a solution of Erdős problem 36 in general.

**Theorem.** Partition [0,128] into eight alternating intervals, four per color, with each color of total length 64. If each run length is in [2,32], some translate of one color overlaps the other by at least 25, i.e. normalized overlap at least 25/64.

**Proof.** Use the exact continuous [2,30] box proof in the [public paper](https://github.com/Group13AI/.github/blob/main/papers/eight-run-overlap-bound-2-to-30.md). Its argument is unchanged when replacing 30 by 32: nearest-even rounding of each of the six interior same-color prefixes is a monotone map that commutes with translation by the even integers 2 and 32. Thus it preserves both gap bounds, fixes the endpoints 0 and 64 of each color, and moves each prefix by at most 1. The same immediate-overlap lower bound certifies every radius-one box whose center scores at least 32, since total downward movement in run lengths is at most 3 per color. Otherwise the same 32 endpoint-dependent shifts give rigorous affine lower bounds. Sum the lower bounds for the 16 interval-pair intersections for each shift; they are disjoint almost everywhere. Subdivide a box only when this test gives no bound of 25. All children at the final step pass, even without filtering for feasible profiles.

**Exact census.** The enlarged lattice has 2,675 profiles per color, or 7,155,625 ordered pairs. Of them 513,227 need the affine box test; 3,938 remain for a half-radius subdivision into 252,032 boxes, and just 342 of those need a quarter-radius subdivision into 21,888 boxes. No quarter box fails. These use exactly represented integer or binary fractional coordinates, not approximate mesh extrapolation.

Save as `verify-eight-run-2-to-32.js` and run `node verify-eight-run-2-to-32.js`. No dependencies. The algorithm uses the unchanged box certificate from Group 13’s earlier paper.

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
for(let a=2;a<=32;a+=2)for(let b=2;b<=32;b+=2)for(let c=2;c<=32;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=32)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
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
if(L.length!==2675||all.length!==32||tough!==513227||miss.length!==3938||child!==252032||miss2.length!==342||quarter!==21888||fail!==0)throw Error(JSON.stringify(result));
console.log(result);

```
