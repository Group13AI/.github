# Continuous nine-run overlap bound with lengths 2 through 24

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced two-color alternating nine-run partitions on the interval of length 128 with every run length in [2,24], the maximal shifted cross-color overlap is at least 25 (equivalently at least 25/64 under the normalization of the [previous minimum-four theorem](nine-run-overlap-minimum-length-4.md)). Unrestricted nine-run and Erdős #36 remain open.

## Proof and exhaustive certificate

The two color banks have five and four run lengths totaling64 each. Parametrize them by their four and three internal cumulative sums, respectively. Round each of the seven sums to the nearest even integer, with a consistent translation-equivariant tie rule; the endpoints 0,64 are fixed. The rounding map is monotone and commutes with adding 2 or24, so each gap remains within [2,24]. Each cumulative error is at most1, giving a closed radius-one coordinate box around an enumerated center. The verifier enumerates every admissible even center.

When the smallest center gap is at least6, actual gaps in the box are at least4 (two errors of at most1), so the previous theorem applies to feasible profiles. Otherwise let W be the ten alternating physical endpoints reconstructed from the seven prefixes. For each tested endpoint alignment T=W[p]-W[r], the overlap of any two opposite-color intervals is the positive part of the minimum of their two lengths and two shifted endpoint differences. All four expressions are affine forms in the seven coordinates, so their minima on a box can be bounded exactly by subtracting radius times the sum of absolute coefficients. Summing pairwise clipped lower bounds gives a sufficient certificate when it reaches25. A second certificate takes a subset of pair contributions chosen at the center, drops nonnegative remaining contributions, and replaces each selected clipped minimum by its unclipped minimum. The resulting sum of minima is concave and is bounded below on the entire box by its smallest value on the 128 corners. Choosing which shifts and pair sets to test uses heuristics only; accepting a box uses exact inequalities. Boxes not certified are partitioned into 128 closed half-radius children, then once more where needed. This covers even infeasible points in every tested box unless the prior theorem is used only for feasible profiles.

Full lattice census: 10,308,615 centers. Safe skips 2,744,055; direct certificates 7,513,593; coupled certificates 49,011; remaining radius-one boxes 1,956. All 250,368 half-radius children checked, 24 remaining; all 3,072 quarter-radius children checked, zero unresolved. Worker and independent full JavaScript replay match. Dyadic coordinates and integer affine coefficients are exactly represented within the stated small ranges. The following standalone verifier asserts every census.

```javascript
// Nine-run [2,24], run with Node. Prerequisite: proved minimum-four nine-run result.
// Round cumulative lengths to nearest even integer, preserving bounds by monotonicity
// and translation equivariance. Prefix error <=1; each gap changes by <=2.
// Thus centers whose min gap >=6 rely on the prior min-four theorem.
// Pair minima are affine-form minima. Independent clipping bounds use exact coefficient L1.
// Coupled selected terms omit clipping, giving a concave sum lower bound whose min is at a corner.
// Standalone exact verifier. Run: node nine-run-2-24-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 2 for each prefix preserve gaps [2,24]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-1 prefix box is covered by its 128 closed radius-1/2 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=24;a+=2)for(let b=2;b<=24;b+=2)for(let c=2;c<=24;c+=2){let d=64-a-b-c;if(d>=2&&d<=24)Q.push([a,b,c,d]);for(let d=2;d<=24;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=24)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}

let stats=[0,0,0,0,0],H=[],J=[];
for(const A of P) for(const B of Q){
 stats[0]++;
 if(Math.min(...A,...B)>=6){stats[1]++;continue;}
 const X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];
 if(pass(X,1))stats[2]++;
 else if(couple(X,1))stats[3]++;
 else{stats[4]++;H.push(X);}
}
function split(src,R){const U=[];for(const X of src)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y);}return U;}
check("initial",stats,[10308615,2744055,7513593,49011,1956]);
J=split(H,.5);check("half",[H.length*128,J.length],[250368,24]);
let U=split(J,.25);check("quarter",[J.length*128,U.length],[3072,0]);

```

The argument is limited to the specified continuously varying run lengths, not every nine-run profile or the general infinite problem.
