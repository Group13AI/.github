# Continuous nine-run overlap bound with lengths 2 through 30

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced alternating two-color nine-run partitions of an interval of length 128 with every run length in [2,30], maximum shifted cross-color overlap is at least 25, i.e. 25/64 in the earlier normalization. Unrestricted nine-run and Erdős #36 remain open.

## Proof

Extend the [2–28 theorem](nine-run-overlap-bound-2-to-28.md) with precisely the same seven-prefix representation, affine lower bounds and coupled corner verification. Both run banks sum to 64. Round each of the seven internal prefixes to the nearest even integer, with a consistent translation-equivariant rule for ties. It preserves endpoints 0,64, is monotone and commutes with addition by 2 and 30, so rounded gaps lie in [2,30]. Every feasible profile is contained in one of the enumerated closed radius-one boxes, and its actual gaps differ by at most two from center gaps.

There are 22,365 five-run center banks and 2,255 four-run banks, hence 50,433,075 centers. The [minimum-four theorem](nine-run-overlap-minimum-length-4.md) covers feasible profiles in boxes with all center gaps at least 6. The [2–28 theorem](nine-run-overlap-bound-2-to-28.md) covers feasible profiles with all center gaps at most 26: actual lengths lie between 2 and 28. This second skip is disabled for rows 0–699, enabled only for rows 700 onward, matching the original search and independent replay.

For each remaining box, choose candidate endpoint alignment shifts. The overlap of each opposite-color pair is the positive part of the minimum of four affine forms, determined by interval lengths and endpoint differences. A sum of the minima diminished by the radius times each form's L1 coefficient norm gives a valid lower bound throughout the box. The coupled certificate selects terms at the center, sums their unclipped minima, and checks all 128 corners; concavity of this sum gives a lower bound everywhere. Dropped terms are nonnegative and selected unclipped minima never exceed actual overlap, so the test is valid even at negative minima or infeasible corners. If neither passes, subdivide every one of seven coordinates into two closed half-radius intervals; repeat at quarter radius for remaining boxes. Integer and dyadic arithmetic is exact throughout.

Complete original worker and independent native Node.js replay (all 24 contiguous tranches, resumed once due to environment disconnect) matched:

| Disposition | Count |
|---|---:|
| Centers | 50,433,075 |
| Inherited safe boxes | 23,347,796 |
| Direct certificates | 26,776,626 |
| Coupled certificates | 301,758 |
| Radius-one boxes requiring subdivision | 6,895 |
| Half-radius children | 882,560 |
| Half-radius children requiring subdivision | 139 |
| Quarter-radius children | 17,792 |
| Unresolved | 0 |

The counts partition the entire rounded center lattice. In particular, these are validated continuous regions, not a set of passing samples.

## Standalone replay

Save as `verify-nine-run-2-30.js` and run under Node. The first 700 rows have the cap28 skip disabled, then it is enabled. All required earlier theorems are linked above. The verifier asserts every tranche count and residual census.

```javascript
// Node standalone. Safe skips require established [2,28] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=30;a+=2)for(let b=2;b<=30;b+=2)for(let c=2;c<=30;c+=2){let d=64-a-b-c;if(d>=2&&d<=30)Q.push([a,b,c,d]);for(let d=2;d<=30;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=30)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
// Set true only after independent verification of the cap-28 result.
let CAP28_VERIFIED=false;
function tranche(start,stop){
 if(start<0||stop>P.length||start>stop)throw Error("Invalid row range");
 let totals=[0,0,0,0,0],half=[],quarter=[],pending=[];
 function splitOne(X,R){let U=[];for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}
 for(let i=start;i<stop;i++)for(let B of Q){let A=P[i];totals[0]++;if(Math.min(...A,...B)>=6||(CAP28_VERIFIED && Math.max(...A,...B)<=26)){totals[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))totals[2]++;else if(couple(X,1))totals[3]++;else {totals[4]++;half.push(...splitOne(X,.5));}}
 for(let X of half)quarter.push(...splitOne(X,.25));
 return {range:[start,stop],totals,halfResiduals:half.length,quarterResiduals:quarter};
}

for(const [r,v,T,h,q] of [[[0,300],false,[676500,0,676375,125,0],0,0],[[300,700],false,[902000,0,901547,453,0],0,0],[[700,1700],true,[2255000,948885,1303556,2493,66],0,0],[[1700,2700],true,[2255000,653246,1598657,3030,67],0,0],[[2700,3700],true,[2255000,919192,1333517,2239,52],0,0],[[3700,4700],true,[2255000,795256,1454924,4752,68],0,0],[[4700,5700],true,[2255000,1285458,967739,1791,12],0,0],[[5700,6700],true,[2255000,1091414,1157517,5987,82],0,0],[[6700,7700],true,[2255000,1208582,1044358,2059,1],0,0],[[7700,8700],true,[2255000,1129198,1118599,7113,90],0,0],[[8700,9700],true,[2255000,1194182,1056949,3864,5],0,0],[[9700,10700],true,[2255000,1157310,1090351,7225,114],1,0],[[10700,11700],true,[2255000,1201837,1046129,6951,83],0,0],[[11700,12700],true,[2255000,1127001,1122165,5739,95],0,0],[[12700,13700],true,[2255000,1298988,943645,12135,232],0,0],[[13700,14700],true,[2255000,1130364,1114907,9702,27],0,0],[[14700,15700],true,[2255000,1220478,1021119,13117,286],9,0],[[15700,16700],true,[2255000,1260662,970406,23526,406],12,0],[[16700,17700],true,[2255000,1184550,1043250,26669,531],22,0],[[17700,18700],true,[2255000,1224063,1004148,26207,582],18,0],[[18700,19700],true,[2255000,1267193,955403,31513,891],8,0],[[19700,20700],true,[2255000,1299341,939151,15798,710],6,0],[[20700,21700],true,[2255000,673136,1532848,46797,2219],63,0],[[21700,22365],true,[1499575,77460,1379366,42473,276],0,0]]){CAP28_VERIFIED=v;const o=tranche(...r);if(String(o.totals)!==String(T)||o.halfResiduals!==h||o.quarterResiduals.length!==q)throw Error('census mismatch '+r);console.log(r,o.totals,h,q);}

```

Combined with the earlier minimum-four theorem, this proves the union of the two certified domains, not an unrestricted nine-run theorem. Profiles with minimum run length below 2, or minimum below 4 and maximum above 30, remain outside the certified union. No global Erdős #36 result follows.
