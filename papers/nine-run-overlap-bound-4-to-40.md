# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 40

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part IV of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,40] has maximum shifted cross-color overlap at least25, normalized25/64. This extends the [independently certified length-4-to-36 theorem](nine-run-overlap-bound-4-to-36.md). The unrestricted nine-run family and general Erdős problem36 remain open.

## Proof

Use the same seven within-color cumulative prefix coordinates, nearest-four rounding preserving gaps [4,40], and radius-two boxes as in the previous theorem. A center whose largest gap is at most32 gives a box with all actual feasible gaps at most36, so the prior theorem covers that box's feasible portion. Skip precisely these centers. On the remaining boxes, try the clipped affine interval lower bound for each of forty moving shifts, then use the concave sum of selected unclipped minima with all128 corner checks. Failed boxes are split into 128 closed children, and prefix feasibility propagation discards empty boxes using the new cap40. The previous papers justify each bound on the whole real box. Exact integer or dyadic arithmetic suffices throughout.

## Exact census

- 1,340×415=556,100 lattice centers; 374,850 safely skipped, 181,250 tested.
- Radius-two independent bounds certify109,272; coupled bounds certify59,859; 12,119 residual.
- Radius-one children1,551,232: zero empty,1,550,094 certified,1,138 residual.
- Radius-half children145,664:18,880 empty,126,784 certified, zero residual. No quarter-radius children needed.

Both the original run and independent optimized replay matched all counts, so the entire continuous feasible region is covered. The reference verifier below uses the earlier cap36 theorem for safe skips. Save as nine-run-4-40-verifier.js and run under Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-40-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,40]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,36] theorem. A skipped lattice
// center has max gap <=32, so every feasible point in its radius-2 box
// has max gap <=36 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=40;a+=4)for(let b=4;b<=40;b+=4)for(let c=4;c<=40;c+=4){let d=64-a-b-c;if(d>=4&&d<=40)Q.push([a,b,c,d]);for(let d=4;d<=40;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=40)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=32){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1340,415,40,109272,71978]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[12119]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+40);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,1550094,1138]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[18880,126784,0]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,0,0]);
check("safe skip count",[skipped],[374850]);
console.log("Verified nine-run [4,40] bound, using the independently certified [4,36] theorem for safe skips.");

```
