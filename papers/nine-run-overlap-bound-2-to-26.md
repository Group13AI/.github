# Continuous nine-run overlap bound with lengths 2 through 26

Group 13 collective credit. Working paper, December 23, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or priority claim.

**Theorem.** For balanced alternating two-color nine-run partitions of an interval of length 128 with every run length in [2,26], maximum shifted cross-color overlap is at least 25, i.e. at least 25/64 in the previous normalization. Unrestricted nine-run and Erdős #36 remain open.

## Proof

The five and four run banks each sum to 64. Parameterize by seven internal cumulative prefixes. Round each prefix to its nearest even integer with a consistent translation-equivariant tie rule and preserve 0,64. The rounding map is monotone and commutes with adding 2 and 26, so each rounded gap remains in [2,26]. The actual prefix lies in a closed radius-one box about an enumerated center; each actual gap differs from its center gap by at most 2.

The earlier [minimum-four theorem](nine-run-overlap-minimum-length-4.md) applies to feasible profiles in a box when all center gaps are at least 6. The [2–24 theorem](nine-run-overlap-bound-2-to-24.md) applies to feasible profiles in a box when all center gaps are at most 22, because the actual lengths are at least 2 by the domain assumption and at most 24. Use the union of these certified cases.

For the remaining boxes the prior exact affine certificate applies without change: reconstruct the ten physical endpoints W from the seven prefixes. At each candidate alignment T=W[p]−W[r] the overlap of two opposite-colored intervals is the positive part of the minimum of four affine expressions (two lengths and two shifted endpoint differences). Subtract radius times the L1 coefficient norm from each affine form at center and sum the clipped minima. If at least25, the whole box is certified. The coupled certificate selects pair contributions at the center and drops remaining nonnegative terms; replace the selected positive-part minima by their unclipped minima, whose sum is concave and has minimum on the box at a corner. The selected shift varies affinely with the prefixes; choosing the shift and subset by center heuristics does not affect soundness. Test all128 corners. If neither bound succeeds, split into 128 closed half-radius boxes, and subdivide again where necessary. All arithmetic on the verifier's integer/dyadic values is exact.

Complete worker and independent root replays matched: 20,933,565 centers, 6,812,335 union safe skips, 13,959,498 direct certificates, 154,707 coupled, 7,025 residual radius-one boxes. Of 899,200 half-radius children 186 remain; all 23,808 quarter-radius children pass. Zero unresolved. These are continuous boxes, not sample-only tests.

```javascript
// Node standalone. Safe skips require established [2,24] and minimum-4 bounds.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=2;a<=26;a+=2)for(let b=2;b<=26;b+=2)for(let c=2;c<=26;c+=2){let d=64-a-b-c;if(d>=2&&d<=26)Q.push([a,b,c,d]);for(let d=2;d<=26;d+=2){let e=64-a-b-c-d;if(e>=2&&e<=26)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);for(let [p,r,L] of S){let T=W[p]-W[r],z=0;for(let l of L){let m=Infinity;for(let [a,b,h,w] of l){let u=W[a]-W[b]+h*T-R*w;if(u<m)m=u;if(m<=0)break;}if(m>0)z+=m;if(z>=25)return true}}return false}
let skipped=0;let simple=0;let bad=[],worst=999;function couple(X,R){let W=V(X), ranked=[];for(let [p,r,L] of S){let T=W[p]-W[r],z=0,sel=[];for(let l of L){let m=Infinity;for(let [a,b,h] of l){let u=W[a]-W[b]+h*T;if(u<m)m=u;if(m<=0)break;}if(m>0){z+=m;sel.push(l)}}if(z>=25)ranked.push([p,r,sel,z]);}ranked.sort((a,b)=>b[3]-a[3]);for(let k=0;k<Math.min(4,ranked.length);k++){let [p,r,L]=ranked[k],ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,i)=>v+((m>>i&1)?R:-R))),T=Y[p]-Y[r],z=0;for(let l of L){let mn=Infinity;for(let [a,b,h] of l)mn=Math.min(mn,Y[a]-Y[b]+h*T);z+=mn}if(z<25){ok=false;break}}if(ok)return true}return false}
let T=[0,0,0,0,0],H=[];for(const A of P)for(const B of Q){T[0]++;if(Math.min(...A,...B)>=6||Math.max(...A,...B)<=22){T[1]++;continue}let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,1))T[2]++;else if(couple(X,1))T[3]++;else{T[4]++;H.push(X)}}
function split(L,R){let U=[];for(let X of L)for(let m=0;m<128;m++){let Y=X.map((v,i)=>v+((m>>i&1)?R:-R));if(!pass(Y,R)&&!couple(Y,R))U.push(Y)}return U}function eq(g,e){console.log(g);if(String(g)!==String(e))throw Error('Census mismatch')}
eq(T,[20933565,6812335,13959498,154707,7025]);let J=split(H,.5);eq([H.length*128,J.length],[899200,186]);let U=split(J,.25);eq([J.length*128,U.length],[23808,0]);
```

The theorem covers this restricted region only, plus previously proved domains separately; it is not a solution to the unrestricted nine-run or minimum-overlap problem.
