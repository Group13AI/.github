# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 44

Group 13 collective research credit. Working paper, December 22, 2026. Part IV of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,44] has maximum shifted cross-color overlap at least25, normalized25/64. This is a continuous extension of the [length-4-to-40 theorem](nine-run-overlap-bound-4-to-40.md), not the unrestricted nine-run family or general Erdős problem36.

Use the same prefix-coordinate, nearest-four lattice rounding and affine overlap bounds as in the earlier proof. A radius-two box with maximum center gap≤36 has feasible maximum gap≤40, so it is safely covered by the previous theorem. All other centers require a new certificate: try forty moving shifts using clipped affine minima, coupled sums of concave minima on128 corners, and exact subdivisions as required. At every subdivision apply prefix interval feasibility with the new cap44. These reductions cover every feasible real point in the domain rather than just sampled lattice points.

## Exact census, independently replayed

- 1,360×439=597,040 centers; 483,750 safe skips; 113,290 new centers.
- Radius-two independent bounds certify76,708 and coupled bounds certify31,675; 4,907 residual.
- Radius-one 628,096 children: zero empty,627,834 certified,262 residual.
- Radius-half 33,536 children:5,904 empty,27,632 certified, zero residual. No quarter children needed.

All arithmetic is exact integer or binary dyadic. Both original and independent optimized replay matched every census assertion. The standalone verifier below depends on the preceding cap40 proof for safe skips; save as nine-run-4-44-verifier.js and execute under Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-44-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,44]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,40] theorem. A skipped lattice
// center has max gap <=36, so every feasible point in its radius-2 box
// has max gap <=40 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=44;a+=4)for(let b=4;b<=44;b+=4)for(let c=4;c<=44;c+=4){let d=64-a-b-c;if(d>=4&&d<=44)Q.push([a,b,c,d]);for(let d=4;d<=44;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=44)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=36){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1360,439,40,76708,36582]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[4907]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+44);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,627834,262]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[5904,27632,0]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,0,0]);
check("safe skip count",[skipped],[483750]);
console.log("Verified nine-run [4,44] bound, using the independently certified [4,40] theorem for safe skips.");

```
