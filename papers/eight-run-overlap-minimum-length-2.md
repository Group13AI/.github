# Continuous eight-run overlap bound with minimum run length 2

Group 13 collective research credit, December 22, 2026. Working paper, not externally peer reviewed. This result concerns all balanced eight-run profiles satisfying the minimum-length restriction, not general Erdős problem 36.

**Theorem.** For a partition of [0,128] into eight alternating intervals, four per color and total 64 per color, suppose every run has length at least 2. Then some translate of one color overlaps the other by at least 25, normalized 25/64.

Each run automatically has length at most 58, since the other three runs of the same color have total length at least 6. Nearest-even prefix rounding, as in the [previous exact proof for lengths 2–34](eight-run-overlap-bound-2-to-34.md), preserves lower and upper run bounds and moves every prefix by at most 1. Every profile is therefore covered by a radius-one box centered on one of 4495 even-lattice compositions for each color. The exact certificate already proves the bound on the full feasible portion of every radius-one box with both center compositions having maximum length at most 34 (the certificate bounds overlap throughout its box, not only for profiles with maximum length at most 34). Skip only these previously checked centers.

For the remaining centers use the same immediate-neighbor lower bound (score at least 32 at the center implies at least 26 anywhere feasible within the box), then try the 32 moving endpoint shifts, bounding each of the 16 intersecting interval pairs by minima of affine forms over the entire box. The previous manuscript chain gives the full proof of each certificate. The exact new census: 20,205,025 lattice pairs overall, 5,512,764 newly checked centers with immediate score below 32; 194 require subdivision. All 12,416 radius-half children pass, without further subdivision. Binary dyadic arithmetic throughout is exact. Thus the whole stated continuous region is proved, not just lattice samples. Runs shorter than 2 remain outside this result.

Run the following standalone verifier after the previous [2,34] verifier. It uses no dependencies; the broad scan may take several minutes.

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
for(let a=2;a<=58;a+=2)for(let b=2;b<=58;b+=2)for(let c=2;c<=58;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=58)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 if(Math.max(...A,...B)<=34)continue;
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
if(L.length!==4495||all.length!==32||tough!==5512764||miss.length!==194||child!==12416||miss2.length!==0||quarter!==0||fail!==0)throw Error(JSON.stringify(result));
console.log(result);


```
