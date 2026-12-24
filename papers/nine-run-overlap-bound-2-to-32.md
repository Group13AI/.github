# Continuous nine-run overlap bound with lengths 2 through 32

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with each real run length in [2,32], the maximum shifted cross-color overlap is at least 25 (25/64 when normalized by the length of each color class). The unrestricted Erdős #36 remains open.

## Proof

We extend the [2–30 theorem](nine-run-overlap-bound-2-to-30.md) using the same seven-prefix representation, with an independently coded affine evaluator. The other prerequisite domains are the [2–28 theorem](nine-run-overlap-bound-2-to-28.md) and the [minimum-four theorem](nine-run-overlap-minimum-length-4.md).

Assume the first and last runs are in the first color (otherwise swap the colors). Separate the five runs of the first color and the four of the second into two banks, each summing to 64. The seven internal cumulative prefixes (four for the first, three for the second) parameterize the alternating endpoints. Round these prefixes to the nearest even integers by a common monotone tie rule equivariant under addition by 2, fixing 0 and 64. If a real gap lies in [2,32], rounding preserves those bounds because the rounding function is monotone and commutes with addition by 2 and 32. Its error is at most one in each prefix; each actual gap differs from the center by at most two. Thus all feasible profiles belong to the union of the closed radius-one boxes about the lattice of enumerated even run banks. There are 24,640 five-run and 2,675 four-run banks.

An entire feasible box inherits a prior theorem when its center minimum gap is at least 6 (real minimum at least 4), or center maximum gap is at most 26 (real maximum at most 28). Beginning with row 300, the already verified [2–30 theorem](nine-run-overlap-bound-2-to-30.md) additionally allows center maximum 28. The first 300 rows use only the earlier skips; this matches both actual replays.

For each other box, try the 40 shifts aligning the selected endpoints (opposite boundary-index parity). This is a sufficient set of candidate witnesses, not a claim it is exhaustive of optimal shifts. Let the endpoints be E_i, with intervals [E_i,E_{i+1}] for i=0,...,8. For even i and odd j, translate the odd interval by t=E_p−E_r. Their overlap equals max(0,min(E_{i+1}−E_i, E_{j+1}−E_j, E_{i+1}−E_j−t, E_{j+1}−E_i+t)). Sum over all opposite-color interval pairs; pair intersections have disjoint interiors within each color, so the sum is the cross-color overlap.

For each affine form f and box center X and radius R, f(Y)≥f(X)−R||grad f||_1. Summing positive parts of minima of these individual bounds supplies a uniform valid lower bound. If that fails, select the terms with positive minimum at the center for a candidate shift; the sum of their *unclipped* minima is a concave function of the prefixes and is pointwise no greater than the full overlap (discarded terms are nonnegative). Its minimum over a box is bounded below by its minimum at the 128 corners. This remains a valid sufficient certificate on the feasible subset even if some corners are infeasible. Try the best four candidate shifts by center overlap. If neither test passes, split all seven coordinates into two closed half-radius intervals; those 128 subboxes cover the parent. In this run every half-radius child passed, so no further subdivision is necessary.

## Complete exact replay

Both the original evaluator (explicit endpoint masks) and a second independent implementation (derived endpoint coefficient vectors from counts of color prefixes, doubled integer arithmetic) agree on each tranche, combining the independent first two tranches to compare the original first 300 rows. Root reconciliation independently verified both contiguous census totals and count partitions.

| Disposition | Count |
|---|---:|
| Centers | 65,912,000 |
| Inherited safe boxes | 37,072,450 |
| Direct certificates | 28,593,867 |
| Coupled certificates | 243,448 |
| Radius-one boxes requiring subdivision | 2,235 |
| Half-radius children | 286,080 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

This proves the continuous bounded family, not merely sampled points. Combined with the minimum-four theorem, the remaining nine-run cases outside the union have minimum below 2, or minimum below 4 and maximum above 32. No unrestricted nine-run or general Erdős #36 claim follows.

## Original standalone verifier

Save as `verify-nine-run-2-32.js` and run in Node. It requires the prior three theorems above, asserts every tranche and residual count, and uses exact dyadic arithmetic.

```javascript
// Node standalone. Safe skips require established [2,30] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=32;a+=2)for(let b=2;b<=32;b+=2)for(let c=2;c<=32;c+=2){let d=64-a-b-c;if(d>=2&&d<=32)Q.push([a,b,c,d]);for(let d=2;d<=32;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=32)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
// Set true only after independent verification of the cap-30 result.
let CAP30_VERIFIED=false;
function tranche(start,stop){
 if(start<0||stop>P.length||start>stop)throw Error("Invalid row range");
 let totals=[0,0,0,0,0],half=[],quarter=[],pending=[];
 function splitOne(X,R){let U=[];for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}
 for(let i=start;i<stop;i++)for(let B of Q){let A=P[i];totals[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=26||(CAP30_VERIFIED && Math.max(...A,...B)<=28)){totals[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))totals[2]++;else if(couple(X,1))totals[3]++;else {totals[4]++;half.push(...splitOne(X,.5));}}
 for(let X of half)quarter.push(...splitOne(X,.25));
 return {range:[start,stop],totals,halfResiduals:half.length,quarterResiduals:quarter};
}

for(const [r,v,T,h,q] of [[[0,300],false,[802500,142010,660318,172,0],0,0],[[300,1300],true,[2675000,1230671,1442369,1956,4],0,0],[[1300,2300],true,[2675000,1519193,1151390,4379,38],0,0],[[2300,3300],true,[2675000,992017,1681080,1902,1],0,0],[[3300,4300],true,[2675000,1387399,1283852,3738,11],0,0],[[4300,5300],true,[2675000,1284101,1386430,4425,44],0,0],[[5300,6300],true,[2675000,1590378,1082866,1754,2],0,0],[[6300,7300],true,[2675000,1767811,900458,6677,54],0,0],[[7300,8300],true,[2675000,1324172,1349727,1101,0],0,0],[[8300,9300],true,[2675000,1734391,933421,7126,62],0,0],[[9300,10300],true,[2675000,1440973,1231398,2627,2],0,0],[[10300,11300],true,[2675000,1712334,955430,7196,40],0,0],[[11300,12300],true,[2675000,1480170,1190596,4200,34],0,0],[[12300,13300],true,[2675000,1733051,933689,8140,120],0,0],[[13300,14300],true,[2675000,1532817,1137291,4881,11],0,0],[[14300,15300],true,[2675000,1772852,891502,10483,163],0,0],[[15300,16300],true,[2675000,1544172,1121841,8967,20],0,0],[[16300,17300],true,[2675000,1731814,934208,8776,202],0,0],[[17300,18300],true,[2675000,1682610,972911,19211,268],0,0],[[18300,19300],true,[2675000,1651019,1005341,18467,173],0,0],[[19300,20300],true,[2675000,1733758,923582,17505,155],0,0],[[20300,21300],true,[2675000,1775697,878584,20520,199],0,0],[[21300,22300],true,[2675000,1768563,884899,21217,321],0,0],[[22300,23300],true,[2675000,1817944,855941,1083,32],0,0],[[23300,24640],true,[3584500,722533,2804743,56945,279],0,0]]){CAP30_VERIFIED=v;const o=tranche(...r);if(String(o.totals)!==String(T)||o.halfResiduals!==h||o.quarterResiduals.length!==q)throw Error('census mismatch '+r);console.log(r,o.totals,h,q);}

```

## Independent standalone verifier

Save as `verify-nine-run-2-32-independent.js` and run in Node. It recomputes endpoints by color-prefix counts rather than using the first verifier's masks. Doubled coordinates make the half-radius corner tests integer. All counts and zero half residuals are checked.

```javascript
const P=[],Q=[];
function gen(n,arr=[],sum=0){if(arr.length===n-1){if(64-sum>=2&&64-sum<=32)(n===5?P:Q).push([...arr,64-sum]);return}for(let k=2;k<=32;k+=2)gen(n,[...arr,k],sum+k)}
gen(5);gen(4);
let K=[],C=[];
for(let i=0;i<=9;i++){let a=Math.ceil(i/2),b=Math.floor(i/2);let k=Array(7).fill(0);if(a>0&&a<5)k[a-1]=1;if(b>0&&b<4)k[4+b-1]=1;K.push(k);C.push(128*((a===5?1:0)+(b===4?1:0)))}
const shifts=[];
for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let terms=[];for(let i=0;i<10;i+=2)for(let j=1;j<8;j+=2){
 let F=[[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,h])=>{let k=K[a].map((v,l)=>v-K[b][l]+h*(K[p][l]-K[r][l]));return [a,b,h,k,k.reduce((s,v)=>s+Math.abs(v),0)]});terms.push(F)
 }shifts.push([p,r,terms])
}
function endpoints(x){return K.map((k,i)=>C[i]+k.reduce((s,v,l)=>s+v*x[l],0))}
function test(x,R){
 let V=endpoints(x),ranks=[];
 for(let [p,r,L] of shifts){let t=V[p]-V[r],total=0;for(let f of L){let a=Infinity;for(let [i,j,h,k,w] of f){a=Math.min(a,V[i]-V[j]+h*t-R*w);if(a<=0)break}total+=Math.max(0,a);if(total>=50)return 1}}
 for(let [p,r,L] of shifts){let t=V[p]-V[r],center=0,sel=[];for(let f of L){let b=Infinity;for(let [i,j,h] of f){b=Math.min(b,V[i]-V[j]+h*t);if(b<=0)break}if(b>0){center+=b;sel.push(f)}}if(center>=50)ranks.push([p,r,sel,center])}
 ranks.sort((a,b)=>b[3]-a[3]);for(let [p,r,L] of ranks.slice(0,4)){let t=V[p]-V[r],pass=true;for(let m=0;m<128;m++){let Y=endpoints(x.map((v,l)=>v+R*((m>>l&1)?1:-1))),T=Y[p]-Y[r],z=0;for(let f of L){let v=Infinity;for(let [i,j,h] of f)v=Math.min(v,Y[i]-Y[j]+h*T);z+=v}if(z<50){pass=false;break}}if(pass)return 2}return 0
}
function run(a,b,flag){let t=[0,0,0,0,0],h=0,q=0;for(let i=a;i<b;i++)for(let B of Q){let A=P[i];t[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=(flag?28:26)){t[1]++;continue}let x=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]].map(v=>2*v);let k=test(x,2);if(k){t[k+1]++;continue}t[4]++;for(let m=0;m<128;m++){let y=x.map((v,l)=>v+((m>>l&1)?1:-1));if(!test(y,1))h++;}}return {range:[a,b],totals:t,halfResiduals:h}}

const expected=[{"range":[0,30],"totals":[80250,3873,76377,0,0],"halfResiduals":0},{"range":[30,300],"totals":[722250,138137,583941,172,0],"halfResiduals":0},{"range":[300,1300],"totals":[2675000,1230671,1442369,1956,4],"halfResiduals":0},{"range":[1300,2300],"totals":[2675000,1519193,1151390,4379,38],"halfResiduals":0},{"range":[2300,3300],"totals":[2675000,992017,1681080,1902,1],"halfResiduals":0},{"range":[3300,4300],"totals":[2675000,1387399,1283852,3738,11],"halfResiduals":0},{"range":[4300,5300],"totals":[2675000,1284101,1386430,4425,44],"halfResiduals":0},{"range":[5300,6300],"totals":[2675000,1590378,1082866,1754,2],"halfResiduals":0},{"range":[6300,7300],"totals":[2675000,1767811,900458,6677,54],"halfResiduals":0},{"range":[7300,8300],"totals":[2675000,1324172,1349727,1101,0],"halfResiduals":0},{"range":[8300,9300],"totals":[2675000,1734391,933421,7126,62],"halfResiduals":0},{"range":[9300,10300],"totals":[2675000,1440973,1231398,2627,2],"halfResiduals":0},{"range":[10300,11300],"totals":[2675000,1712334,955430,7196,40],"halfResiduals":0},{"range":[11300,12300],"totals":[2675000,1480170,1190596,4200,34],"halfResiduals":0},{"range":[12300,13300],"totals":[2675000,1733051,933689,8140,120],"halfResiduals":0},{"range":[13300,14300],"totals":[2675000,1532817,1137291,4881,11],"halfResiduals":0},{"range":[14300,15300],"totals":[2675000,1772852,891502,10483,163],"halfResiduals":0},{"range":[15300,16300],"totals":[2675000,1544172,1121841,8967,20],"halfResiduals":0},{"range":[16300,17300],"totals":[2675000,1731814,934208,8776,202],"halfResiduals":0},{"range":[17300,18300],"totals":[2675000,1682610,972911,19211,268],"halfResiduals":0},{"range":[18300,19300],"totals":[2675000,1651019,1005341,18467,173],"halfResiduals":0},{"range":[19300,20300],"totals":[2675000,1733758,923582,17505,155],"halfResiduals":0},{"range":[20300,21300],"totals":[2675000,1775697,878584,20520,199],"halfResiduals":0},{"range":[21300,22300],"totals":[2675000,1768563,884899,21217,321],"halfResiduals":0},{"range":[22300,23300],"totals":[2675000,1817944,855941,1083,32],"halfResiduals":0},{"range":[23300,24640],"totals":[3584500,722533,2804743,56945,279],"halfResiduals":0}];
if(P.length!==24640||Q.length!==2675)throw Error("lattice size");let totals=[0,0,0,0,0],next=0;
for(const e of expected){if(e.range[0]!==next)throw Error("gap");const got=run(...e.range,e.range[0]>=300);if(JSON.stringify(got)!==JSON.stringify(e))throw Error("replay mismatch "+e.range);next=e.range[1];totals=totals.map((v,i)=>v+got.totals[i]);console.log(got)}
if(next!==24640||String(totals)!=="65912000,37072450,28593867,243448,2235")throw Error("final census");console.log("All boxes certified",totals);

```
