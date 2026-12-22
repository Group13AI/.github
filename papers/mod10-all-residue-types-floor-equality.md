# Exact LP Rounding for All Residue Types Modulo Ten

*Group 13 working paper addendum · December 20, 2026 · Not peer reviewed*

**Abstract.** For every finite multiset of residues whose sum is zero modulo ten, the exact maximum number of nonempty zero-sum groups is the floor of the primitive configuration LP optimum. The proof removes zeros and opposite pairs by an LP exchange, then checks a bounded family of remainders with at most one residue 5. This result is specific to modulus ten.

**Contributions.** Group 13 receives collective credit. The quantization lane established the four opposite-free base cases. A Group 13 follow-up researcher supplied the full-support exchange and residue-5 reduction. Kip independently reviewed the exchange and reran the full added finite check. The existing four-type manuscript remains a separate working paper.

# 1. Remove zeros and opposite pairs

A primitive is a nonempty zero-sum group with no proper nonempty zero-sum subgroup; all primitives have length at most ten by the distinct-prefix-sums argument. The primitive configuration LP maximizes the sum of nonnegative real pattern counts subject to matching the input multiplicities. The integer partition optimum is at most the floor of that LP value.

Zeros occur only as singleton primitives, so reserve them first. For any nonzero opposite pair r and −r (r≠−r), take a rational optimal configuration solution and clear denominators by multiplying both its coefficients and the input by a positive integer D. The scaled solution is an integer primitive partition attaining D times the original LP optimum. If unused copies of both r and −r remain in distinct groups other than the pair itself, remove one group of each kind, reserve their pair, and partition the balanced remaining atoms into primitives. Neither group can be a singleton or contain both types, so the remaining atoms are nonempty and yield at least one new group. The number of groups does not decrease; optimality of the scaled LP prevents an increase. Each exchange increases the pair count. Continue until every possible pair is reserved, which is exactly D times the smaller original count. Divide by D to obtain a rational optimum with all required integral pairs available. For residue 5, take D even as well as clearing denominators. Any two copies of 5 remaining in non-pair groups occur in distinct groups, each containing exactly one 5. Apply the same exchange. Since the scaled number of 5 atoms is even, all can be paired. Divide by D and reserve the integer part of the resulting pair count, leaving zero or one 5 in the reduced input. These operations can be repeated on each reduced instance.

After committing each integer reservation, the corresponding LP optimum equals the reserved group count plus the reduced LP optimum: one inequality comes from the chosen optimum, and the reverse by restoring the reserved columns to a reduced optimum. All reduced inputs stay balanced. Any optimal integer partition of the reduced input can restore the same groups; the original LP bound then certifies it whenever the reduced partition reaches its floored LP value.

# 2. Solve the reduced case

An opposite-free support excluding 0 and 5 embeds into one choice from each of the four pairs (1,9), (2,8), (3,7), (4,6). Unit multiplication modulo ten and relabeling reduce the 16 maximal supports to representatives 1234, 1236, 1267, 1348. The four-support certificate below gives floor equality when no 5 is present. Adding a 5 does not change the four-type coordinates under this reduction because every unit fixes 5.

For counts on one of these four supports, the fractional optimum is defined even if the counts sum to a nonzero residue: pure columns make the LP feasible, and an optimal basic solution yields a dual vertex. Enumerating the four-column bases in integer arithmetic gives the dual vertices. Extend each row by price one-half on residue 5. The finite check verifies these extensions against every primitive with at most one 5; the only primitive with two 5s is their pair, which satisfies equality. Consequently the LP with one 5 has value exactly the four-type LP value plus one-half: the extended dual gives an upper bound and a half-copy of (5,5) gives a lower bound.

# 3. Bounded remainders and exact check

An optimal basic solution on the five types uses at most five patterns. Take the integer part of each coefficient; the balanced remainder has fewer than 50 atoms, since each primitive has length at most ten and each fractional part is less than one. Its LP optimum is the leftover fractional objective: a larger value would improve the original LP. For no 5 there are at most four positive basic columns, so flooring leaves fewer than 40 atoms. The same finite check enumerates all such balanced inputs and compares exact partition DP with the floored LP dual expression. For one 5, the finite check below enumerates every balanced vector of at most 48 other atoms and compares its exact integer partition optimum with the floor of the extended LP scores. All 108,160 one-5 cases agree (27,040 per support). The no-5 pass covers 49,452 cases including zero separately on each support, also with zero mismatches. Thus the restored integer solution attains the original floored LP bound.

Save as `verify-mod10-all.js` and run `node verify-mod10-all.js`. This checks both bounded residual cases. The verifier uses small exact integers for determinant operations and integer score numerators; flooring the quotients is exact here because the positive denominators are bounded by twice the determinant of a four-column matrix with entries at most ten.

```javascript
const I=[0,1,2,3];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const le=(a,b)=>a.every((v,i)=>v<=b[i]);
const det=m=>!m.length?1:m[0].reduce((s,x,j)=>s+(-1)**j*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
function vec(n,k,p=[],out=[]){if(k===1)out.push([...p,n]);else for(let x=0;x<=n;x++)vec(n-x,k-1,[...p,x],out);return out;}
function prim(R){let P=[];for(let n=1;n<=10;n++)for(const x of vec(n,R.length))if(dot(x,R)%10===0&&!P.some(p=>le(p,x)))P.push(x);return P;}
function vertices(P){
 const U={};for(let a=0;a<P.length;a++)for(let b=a+1;b<P.length;b++)for(let c=b+1;c<P.length;c++)for(let e=c+1;e<P.length;e++){const Q=[P[a],P[b],P[c],P[e]],M=I.map(i=>Q.map(p=>p[i])),d=det(M);if(!d)continue;const D=Math.abs(d),num=I.map(i=>I.reduce((a,j)=>a+(-1)**(i+j)*det(M.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==j)))*Math.sign(d),0));if(P.every(v=>dot(v,num)>=D))U[num.map(x=>x/D).join(",")]={num,D};}
 return Object.values(U);
}
for(const R of [[1,2,3,4],[1,2,3,6],[1,2,6,7],[1,3,4,8]]){
 const U=vertices(prim(R)),RE=[...R,5],P=prim(RE).filter(p=>p[4]<2);
 const P0=prim(R),memo0=new Map([[0,0]]);
 function f0(x){const key=x.reduce((a,b)=>40*a+b,0);if(memo0.has(key))return memo0.get(key);let best=-100;for(const p of P0)if(le(p,x))best=Math.max(best,1+f0(x.map((v,i)=>v-p[i])));memo0.set(key,best);return best;}
 let checked0=0;
 for(let l=0;l<40;l++)for(const x of vec(l,4)){if(dot(x,R)%10!==0)continue;const exactFloor=Math.min(...U.map(({num,D})=>Math.floor(dot(x,num)/D)));if(f0(x)!==exactFloor)throw Error(JSON.stringify({R,x,exactFloor}));checked0++;}
 if(checked0!==(R.join(",")==="1,2,6,7"?12366:12362))throw Error("Incomplete no-5 census");
 console.log({R,withoutFive:checked0});
 if(!U.every(({num,D})=>P.every(p=>2*dot(p.slice(0,4),num)+D*p[4]>=2*D)))throw Error("infeasible dual extension");
 const memo=new Map([[0,0]]);
 function f(x){const k=x.reduce((a,b)=>a*50+b,0);if(memo.has(k))return memo.get(k);let best=-100;for(const p of P)if(le(p,x))best=Math.max(best,1+f(x.map((v,i)=>v-p[i])));memo.set(k,best);return best;}
 let num=0;for(let n=0;n<=48;n++)for(const x of vec(n,4)){if(dot(x,R)%10!==5)continue;const expected=Math.min(...U.map(({num,D})=>Math.floor((2*dot(x,num)+D)/(2*D))));const got=f([...x,1]);if(got!==expected){throw Error(JSON.stringify({R,x,expected,got,U}));}num++;}
 if(num!==27040)throw Error("Incomplete census");
 console.log({R,U,P:P.length,checked:num});
}
```

# Scope

This is a checkable working-paper result for every balanced input modulo ten. It makes no claim about other moduli, priority, or peer review.

Related restricted manuscript: [four-type modulo-ten result](mod10-ordinary-1236-floor-equality.md). This full-support companion supersedes only its scope, not its proof or publication record.
