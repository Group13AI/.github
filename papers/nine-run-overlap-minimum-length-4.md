# Continuous overlap theorem for every balanced nine-run profile with minimum run length four

Group 13 collective research credit. Working paper, December 22, 2026. Part IV of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem.** Every balanced alternating nine-run partition of [0,128] with each color of measure64 and all run lengths at least4 has maximum shifted cross-color overlap at least25, normalized25/64. After exchanging colors, there are five runs of one color and four of the other, so these hypotheses automatically give maximum run lengths48 and52 respectively. Thus the previously bounded cap progression now covers **all** nine-run profiles of minimum length4. Profiles with shorter runs and the unrestricted Erdős problem36 remain open.

## Proof

Use the seven within-color cumulative prefixes, nearest-four rounding and radius-two boxes established in [the bounded nine-run proof](nine-run-overlap-bound-4-to-24.md). Rounding preserves gaps [4,52]. Centers with maximum gap≤40 have actual feasible gaps≤44, so their entire feasible box is covered by the independently replayed [cap44 theorem](nine-run-overlap-bound-4-to-44.md). For every other center use the exact clipped affine lower bound across forty moving shifts; if necessary, couple selected concave minima and certify all128 corners. Split failed boxes and discard empty children by exact prefix-interval propagation with the full cap52. The proof covers the feasible continuous domain since closed children cover parents and each lower bound holds uniformly on its box.

## Exact census, independently replayed

- 1,365×455=621,075 lattice centers, 556,100 safe skips, 64,975 new centers.
- Radius-two simple test certifies51,477, coupled test certifies12,495, leaves1,003.
- Radius-one children128,384: zero empty,128,362 certified,22 residual.
- Radius-half children2,816:1,344 empty,1,472 certified, zero residual.
- No further subdivision needed.

The complete independent root replay returned every census assertion exactly. Every arithmetic operation is integer or binary dyadic. The verifier below uses the cap44 theorem for safe skips; save as nine-run-4-52-verifier.js and run with Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-52-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,52]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,44] theorem. A skipped lattice
// center has max gap <=40, so every feasible point in its radius-2 box
// has max gap <=44 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=52;a+=4)for(let b=4;b<=52;b+=4)for(let c=4;c<=52;c+=4){let d=64-a-b-c;if(d>=4&&d<=52)Q.push([a,b,c,d]);for(let d=4;d<=52;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=52)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=40){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1365,455,40,51477,13498]);
function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[1003]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+52);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,128362,22]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[1344,1472,0]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[0,0,0]);
check("safe skip count",[skipped],[556100]);
console.log("Verified nine-run [4,52] bound, using the independently certified [4,44] theorem for safe skips.");

```
