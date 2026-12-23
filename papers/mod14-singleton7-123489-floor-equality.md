# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,4,8,9}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,3,4,8,9) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-123489-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-123469-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 124 ordinary primitives and 48 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 75: at most one length-14 pure column by complementary slackness, with exact threshold ranks 6 for 1–11, 5 for 12, 3 for 13, 1 for 14 when one pure column is allowed. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 75. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 75; we check through 76 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 65 ordinary numerator rows r/14 are feasible when lifted by price 7/14. Thus f=floor((min_r r·x+7)/14) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥14(f−1) for every row, the remaining ordinary balanced vector is of length at most 74, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 23,180,744 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,3,4,8,9],rows=[[1,2,3,4,8,9],[3,6,9,12,10,13],[5,10,1,6,12,3],[9,4,13,8,2,11],[11,8,5,2,4,1],[13,12,11,10,6,5],[2,14,4,14,6,14],[2,3,14,14,5,6],[14,2,14,4,14,2],[2,14,14,14,2,4],[2,14,4,4,6,14],[3,14,4,3,6,14],[14,3,4,14,6,14],[14,3,4,14,6,7],[2,3,4,4,7,14],[2,3,4,14,6,7],[2,3,14,4,7,8],[2,14,4,4,6,8],[14,4,5,14,4,14],[14,4,5,14,4,5],[2,14,5,6,4,14],[2,14,5,14,4,5],[2,4,14,6,4,6],[2,4,5,14,4,5],[2,4,4,4,6,14],[14,14,6,14,2,14],[14,4,6,14,2,4],[3,14,5,4,4,14],[3,5,4,3,6,14],[3,14,4,3,6,8],[4,14,5,2,4,14],[2,3,4,4,7,8],[2,4,5,6,4,6],[2,4,14,14,2,14],[2,14,6,7,3,5],[2,4,14,7,3,5],[2,4,6,7,3,5],[3,5,4,3,6,8],[14,2,14,4,8,2],[2,2,4,4,14,8],[3,6,5,4,4,14],[4,3,7,6,14,4],[3,6,5,4,4,7],[4,7,5,3,4,14],[4,7,5,3,4,7],[4,8,5,2,4,14],[2,2,4,4,8,8],[2,14,6,14,2,4],[2,4,14,14,2,4],[5,3,8,14,14,3],[4,14,5,2,4,8],[5,3,14,6,14,3],[4,3,7,6,5,4],[2,4,6,8,2,4],[5,2,7,4,14,5],[5,3,8,14,5,3],[6,2,8,4,14,4],[5,3,8,6,5,3],[6,3,8,5,14,3],[7,2,9,4,14,3],[4,8,5,2,4,8],[6,3,8,5,6,3],[8,2,10,14,14,2],[7,2,9,4,8,3],[8,2,10,4,8,2]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==124||S.length!==48||rows.length!==65||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=75;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==23180744)throw Error("census");console.log({n,dp});
```

Tenth of twelve maximal opposite-free singleton-7 support families. Two remain. Arbitrary multiplicity of residue 7 needs separate proof. No general modulus or Omega claim.
