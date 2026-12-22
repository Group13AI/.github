# Exact linear-programming rounding for balanced multisets modulo 13

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. No claim of novelty or prize eligibility.


**Theorem.** For every finite multiset of residues modulo 13 with total zero modulo 13, the maximum number of nonempty zero-sum groups in a partition equals the floor of the configuration LP optimum. This LP has one variable per primitive nonempty zero-sum pattern, uses equality constraints for counts and nonnegative variables, and maximizes their sum.


**1. Strip zeros and opposite pairs.** Zeros are singletons. To extract an opposite pair from different primitive groups, remove the two selected occurrences, group them into a pair, and repartition the nonempty balanced union of the leftovers. At least one group is recovered besides that pair, so the number of groups does not decrease. Already extracted pairs can be left alone. For the LP, clear the denominators of a rational optimum using multiplier D; then execute this exchange on the resulting integer partition of the D-scaled input, and divide back. This and reattaching pairs prove that stripping changes both optima by the same integer. Six nonzero opposite pairs exist, so at most six residue types survive.


**2. Reduce by unit multiplication.** Multiplying all residues by the same nonzero unit preserves patterns. Pad any smaller support with absent types until it has six opposite-free types; these added counts are zero and no feasible group can use them. The 64 possible choices of one from each pair have six unit orbits, explicitly listed below. This census is checked by the verifier. The separate five-type replay remains an independent redundant check for that scope.


**3. Bounded remainder.** In each primitive at most 13 atoms occur because its partial sums before the final return to zero are distinct. Choose an optimal basic solution with b positive columns and d supported coordinates. The columns are independent, so b≤d≤6. Floor each coefficient. The leftover balanced count vector x′ is integral and in every supported coordinate is strictly below the sum of that coordinate over the positive columns, since fractional parts are strictly below one and some positive column uses that coordinate. Thus |x′|≤13b−d≤12b≤72. This also covers an empty remainder.


**4. Exact induction certificate.** All dual rows satisfy y·p≥1 for every primitive p. Let U(x)=floor(min_y y·x). The verifier checks for every nonzero balanced x of total length ≤72 that some fitting primitive p has U(x−p)≥U(x)−1. Induction proves the integer optimum ≥U(x), while dual feasibility gives integer optimum≤floor LP≤U(x). Finally floor the coefficients of an arbitrary-size optimal basis, partition the remainder optimally by the checked result, and add the removed groups. The fractional leftover is itself optimal (otherwise replacing it would improve the original LP), with objective equal to the original LP optimum minus the removed integer count, so this achieves the original floor. Vertex-list completeness is not trusted or needed for this certification.


## Exact run

- 1, 2, 3, 4, 5, 6: 127 primitive patterns, 7 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 4, 5, 7: 120 primitive patterns, 10 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 4, 6, 8: 148 primitive patterns, 7 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 5, 6, 9: 134 primitive patterns, 6 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,378 positive six-type cores. No failures.
- 1, 2, 3, 5, 7, 9: 126 primitive patterns, 8 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,377 positive six-type cores. No failures.
- 1, 2, 6, 8, 9, 10: 91 primitive patterns, 15 exact feasible rows; 19,757,814 balanced nonempty cores, including 12,018,377 positive six-type cores. No failures.

Total: 118,546,884 nonempty balanced cores including 72,110,266 strictly positive six-type cores; 6,302 feasible-dual inequalities. The six exact scans were independently replayed; verification code follows. This is a computer-assisted exact proof, not a floating-point optimization claim.



## Standalone JavaScript verifier (Node, no packages)

```javascript
const table=[[[1,2,3,4,5,6],[[1,2,3,4,5,6,13],[7,1,8,2,9,3,13],[9,5,1,10,6,2,13],[8,3,11,6,1,9,13],[11,9,7,5,3,1,13],[10,7,4,1,11,8,13],[6,12,18,11,4,10,26]]],[[1,2,3,4,5,7],[[1,2,3,4,5,7,13],[2,4,6,8,10,1,13],[7,1,8,2,9,10,13],[8,3,11,6,1,4,13],[10,7,4,1,11,5,13],[9,5,1,10,6,11,13],[8,16,11,6,14,4,26],[12,11,10,9,8,6,26],[18,10,15,20,12,9,39],[6,12,18,11,4,16,26]]],[[1,2,3,4,6,8],[[1,2,3,4,6,8,13],[7,1,8,2,3,4,13],[9,5,1,10,2,7,13],[5,10,2,7,4,1,13],[10,7,4,1,8,2,13],[11,9,7,5,1,10,13],[4,8,12,16,11,6,26]]],[[1,2,3,5,6,9],[[1,2,3,5,6,9,13],[9,5,1,6,2,3,13],[3,6,9,2,5,1,13],[7,1,8,9,3,11,13],[8,3,11,1,9,7,13],[11,9,7,3,1,8,13]]],[[1,2,3,5,7,9],[[1,2,3,5,7,9,13],[2,4,6,10,1,5,13],[3,6,9,2,8,1,13],[8,3,11,1,4,7,13],[9,5,1,6,11,3,13],[12,11,10,8,6,4,26],[18,10,15,12,9,19,39],[7,1,8,9,10,11,13]]],[[1,2,6,8,9,10],[[1,2,6,8,9,10,13],[3,6,5,11,1,4,13],[7,1,3,4,11,5,13],[4,8,11,6,10,1,13],[5,10,4,1,6,11,13],[11,9,1,10,8,6,13],[4,8,11,6,10,14,26],[16,6,18,11,14,4,26],[18,10,4,14,6,11,26],[1,1,1,1,1,1,3],[11,9,14,10,8,6,26],[28,17,12,16,18,20,52],[19,12,10,9,15,21,39],[12,24,20,18,17,16,52],[10,20,21,15,12,9,39]]]];
function primitives(S) {
  const P=[];
  function enums(a,i,s,t) {
    if(i===5){const p=[...a,t];if((s+S[5]*t)%13===0&&!P.some(q=>q.every((v,j)=>v<=p[j])))P.push(p);return;}
    for(let k=0;k<=t;k++)enums([...a,k],i+1,s+S[i]*k,t-k);
  }
  for(let n=1;n<=13;n++)enums([],0,0,n);return P;
}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]+a[4]*b[4]+a[5]*b[5];
const gcd=(a,b)=>b?gcd(b,a%b):a;
function check(S,rows){
  const P=primitives(S);
  if(!rows.every(r=>P.every(p=>dot(r,p)>=r[6])))throw Error('infeasible row');
  const D=rows.reduce((a,r)=>a/gcd(a,r[6])*r[6],1), R=rows.map(r=>r.slice(0,6).map(v=>v*D/r[6]));
  const pp=P.map(p=>[...p,...R.map(r=>dot(r,p))]),u=new Int32Array(R.length);
  const inv=Array.from({length:12},(_,i)=>i+1).find(i=>i*S[5]%13===1);
  let cases=0,positive=0;
  for(let a=0;a<=72;a++)for(let b=0;b<=72-a;b++)for(let c=0;c<=72-a-b;c++)
  for(let d=0;d<=72-a-b-c;d++)for(let e=0;e<=72-a-b-c-d;e++){
    const sum=a*S[0]+b*S[1]+c*S[2]+d*S[3]+e*S[4], M=72-a-b-c-d-e;
    for(let f=(13-sum*inv%13)%13;f<=M;f+=13){
      if(a+b+c+d+e+f===0)continue;
      let min=1e9;
      for(let j=0;j<R.length;j++){
        const r=R[j],v=r[0]*a+r[1]*b+r[2]*c+r[3]*d+r[4]*e+r[5]*f;u[j]=v;min=Math.min(min,v);
      }
      const threshold=D*(Math.floor(min/D)-1);
      let pass=false;
      loop:for(const p of pp){
        if(p[0]>a||p[1]>b||p[2]>c||p[3]>d||p[4]>e||p[5]>f)continue;
        for(let j=0;j<R.length;j++)if(u[j]-p[6+j]<threshold)continue loop;
        pass=true;break;
      }
      if(!pass)throw Error(JSON.stringify({S,a,b,c,d,e,f,min,D}));
      cases++;if(a&&b&&c&&d&&e&&f)positive++;
    }
  }
  if(cases!==19757814)throw Error('wrong remainder census');
  console.log({S,atoms:P.length,rows:R.length,cases,positive});
}
function orbit(S){return Array.from({length:12},(_,j)=>S.map(r=>(j+1)*r%13).sort((a,b)=>a-b).join(',')).sort()[0];}
const covered=new Set(table.map(([S])=>orbit(S))), all=new Set();
for(let z=0;z<64;z++){const S=Array.from({length:6},(_,i)=>z>>i&1?12-i:i+1);all.add(orbit(S));}
if(all.size!==6||covered.size!==6||[...all].some(s=>!covered.has(s)))throw Error('missing unit orbit');
for(const [S,R] of table)check(S,R);
```
