# Exact LP floor equality modulo 14 with one residue 7: support {1,2,4,8,9,11}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,4,8,9,11) plus exactly one 7 has zero-sum partition optimum equal to the floor of the primitive-configuration LP optimum at arbitrary length.

## Proof

Use the [ordinary support theorem](mod14-ordinary-1248911-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-1246911-floor-equality.md).

An extended minimal zero-sum multiset is either an ordinary primitive P, a singleton-7 primitive (p,1) with ordinary part p in S, or (7,7). Ordinary minimal zero-sum parts have length at most 14. Generate S by ordinary nonempty multisets of length at most 13 and weighted sum 7 modulo 14 containing no nonempty ordinary zero-sum part. There are 110 ordinary primitives and 64 singleton parts.

For an arbitrary nonnegative ordinary right-hand side, the ordinary LP is feasible by fractional pure columns and bounded. Every feasible ordinary dual r in unscaled units has r·p≥1/2 for each p in S because 2p is balanced and has an ordinary primitive partition of at least one group. Appending price 1/2 for 7 therefore yields a feasible extended dual. The ordinary optimal primal solution plus half of the pure (7,7) column is extended-primal feasible, proving the extended LP optimum equals the ordinary optimum plus 1/2.

The ordinary theorem bounds the total column length of an optimal independent positive basis by 77: at most one length-14 pure column by complementary slackness, with exact threshold ranks 6 for 1–12, 4 for 13, 1 for 14 when one pure column is allowed. Flooring the ordinary coefficients leaves an integral ordinary remainder of sum 7 modulo 14 and length strictly below 77. The residual fractional coefficients remain optimal by substitution. Including the distinguished singleton gives length at most 77; we check through 78 as a conservative cap. Restoring removed integer groups extends the result to arbitrary length.

For each bounded extended vector (x,1), the 56 ordinary numerator rows r/56 are feasible when lifted by price 28/56. Thus f=floor((min_r r·x+28)/56) bounds the integer optimum above. If a fitting p in S has r·(x−p)≥56(f−1) for every row, the remaining ordinary balanced vector is of length at most 76, within the ordinary theorem's bounded predecessor certificate. It has integer optimum at least f−1. Adding the distinguished group gives f; integer optimum≤floor LP≤f proves equality. Zero remainder is included. The exact verifier checks all vectors and includes exact partition DP fallback, never needed in independent replay.

## Reproduction

Research lane and independent root execution verified all 26,959,750 balanced vectors, no unresolved or DP fallbacks in root replay, no row repairs. Exact bounded integer arithmetic remains within JavaScript safe range. The ordinary theorem is an explicit proof dependency.

```javascript
const R=[1,2,4,8,9,11],rows=[[4,8,16,32,36,44],[12,24,48,40,52,20],[20,40,24,48,12,52],[36,16,32,8,44,4],[44,32,8,16,4,36],[52,48,40,24,20,12],[56,26,56,56,5,31],[56,8,16,56,8,16],[16,56,8,16,56,8],[8,16,56,8,16,56],[9,56,56,56,16,29],[29,56,56,31,9,16],[5,10,20,26,31,41],[9,56,31,56,16,29],[9,18,56,56,16,29],[41,26,10,20,5,31],[29,56,18,31,9,16],[16,31,56,18,29,9],[9,18,31,56,16,29],[8,16,32,8,16,32],[31,20,26,10,41,5],[35,16,30,10,41,5],[43,56,8,16,5,35],[16,32,8,16,32,8],[35,14,14,28,7,21],[32,8,56,56,8,16],[9,18,31,11,16,29],[32,8,16,32,8,16],[16,31,11,56,29,9],[29,11,56,56,9,16],[13,56,56,56,15,17],[16,31,11,18,29,9],[29,11,56,31,9,16],[29,11,18,56,9,16],[17,56,56,28,13,15],[13,56,28,56,15,17],[13,26,56,56,15,17],[29,11,18,31,9,16],[17,56,26,28,13,15],[15,28,56,26,17,13],[13,26,28,56,15,17],[13,26,28,24,15,17],[15,28,24,56,17,13],[17,24,56,56,13,15],[14,56,56,56,14,14],[15,28,24,26,17,13],[17,24,56,28,13,15],[17,24,26,56,13,15],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[17,24,26,28,13,15],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==110||S.length!==64||rows.length!==56||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=77;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==26959750)throw Error("census");console.log({n,dp});
```

Twelfth of twelve maximal opposite-free singleton-7 support families. This completes the singleton support catalogue. The arbitrary-multiplicity extension follows separately by exact opposite-pair extraction and the ordinary theorem. No Omega or bounty claim.
