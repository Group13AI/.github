# Modulo-15 fifth maximal support: exact all-length floor equality

Group 13 collective credit. Working paper, December 24, 2026. See [research collection](README.md) and [fourth support](mod15-fourth-support-floor-equality.md). No external peer review, prize or priority claim.

**Theorem.** Let the residue support be R={1,2,3,4,6,7,10} in cyclic group C15, or a subset or unit multiple of R. For every balanced multiplicity vector x (nonnegative integral and dot product with R divisible by 15), the maximal number g(x) of nonempty zero-sum groups in a partition equals floor L(x), where L(x) is the configuration LP optimum over primitive zero-sum multiplicity vectors P. Arbitrary lengths are covered for this support. This is the fifth of sixteen maximal opposite-free support classes, not the full modulo-15 theorem.

## Definitions and certificate logic

An optimal partition uses only primitive zero-sum groups, since any nonprimitive group splits into two nonempty zero-sum groups. Every balanced vector has a primitive decomposition by induction. The integer optimum is therefore max sum of integer nonnegative multiplicities of primitive vectors p subject to sum lambda_p p=x. Its relaxation L uses real nonnegative multiplicities, with dual rows u/180 satisfying u·p≥180 for all p. The exact integer optimum is at most floor L(x), which is at most z(x)=floor min_u (u·x)/180 for any nonempty library of feasible rows.

For each nonzero balanced x through length 92, the length-by-length verifier checked a primitive p≤x with u·(x−p)≥180(z(x)−1) simultaneously for the relevant feasible library rows. Thus z(x−p)≥z(x)−1. By induction, for a fixed library, the subordinate integer optimum is at least that floor and adding p proves g(x)≥z(x). Base x=0 has optimum0. The actual replay used nested libraries, adding exact feasible rows after loose upper bounds at four lengths (not proven integrality gaps). Earlier exact g=floor L equalities imply g also equals the floor for any expanded feasible library, by sandwich, so preceding certified lengths remain valid; replay each affected length completely with its repaired library. No completeness assumption on the candidate dual family is needed.

The final library contains 21 /180 rows, all exactly feasible against 195 regenerated primitive vectors. The final-library alternative standalone replay below includes exact dynamic programming fallback if a predecessor is not found. It is supplied for reproduction; the full execution used the nested length-versioned libraries and replays, not an end-to-end run of this alternative source with the final library.

## All-length reduction

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,7.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 195 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,13,11] without any length-15 column, sum 91. For each allowed pure column, lengths [15,14,14,13,13,13,11], sum 93. This verifies upper bound 93 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=92. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–92 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

For the final inequality, if g(x')=floor L(x'), add the rounded-off integral columns back; L(x)=L(x')+sum floor(lambda_p), so g(x)≥floor L(x), and the reverse follows from relaxation. For subsets use zero counts in absent coordinates; unit multiplication bijects zero-sum groups and preserves both optimization values.

## Exact replay receipts

Canonical support fingerprint (exact-length balanced-vector counts at 1–7): [0,0,7,14,30,65,113]. This is support-specific, not a proof by itself. Final total 992,466,584 nonzero balanced vectors through length 92, zero unresolved. Original 17 dual rows through length75, 18 at76, 19 at77–78, 20 at79, 21 at80–92. A separate residue DP independently regenerated all 92 length counts, total and fingerprint. Root checks also regenerated the 195 primitives, verified all 4,095 final row constraints (minimum180), exact basis length sums91,93,93,93,93 and independently compared exact integer DP with the final dual floor on all 7,737 balanced nonzero vectors through length14. Full predecessor sweep is the worker's length-versioned execution, not an independent second billion-case replay.

Exact counts by increasing length 1–92:
```json
[0,0,7,14,30,65,113,195,341,534,814,1251,1808,2565,3643,4972,6697,9011,11805,15304,19789,25112,31601,39663,49084,60319,73943,89657,108086,129996,154980,183880,217691,255887,299554,349949,406422,470343,543291,624450,715515,818451,932247,1058988,1201060,1357224,1530024,1722322,1932635,2164005,2419820,2698343,3003171,3338300,3701682,4097527,4530525,4998278,5505696,6058210,6653029,7295854,7992929,8741049,9546757,10417177,11348675,12348710,13425390,14574580,15804730,17125040,18530825,20031635,21637821,23344095,25161220,27100787,29156879,31341535,33667670,36128718,38738085,41510136,44437569,47535249,50819121,54281088,57937605,61806268,65878122,70171347]
```

### Versioned repair and high-length receipts

Exact length 61: 3314729 sparse + 3338300 full, zero misses. Cumulative 64629918. Same seventeen rows, revalidated all 195 primitives.

Exact length 62: 3594176 sparse + 3701678 full, zero misses. Cumulative 71925772. Same seventeen rows, revalidated all 195 primitives.

Exact length 63: 3895398 sparse + 4097531 full, zero misses. Cumulative 79918701. Same seventeen rows, revalidated all 195 primitives.

Exact length 64: 4210520 sparse + 4530529 full, zero misses. Cumulative 88659750. Same seventeen rows, revalidated all 195 primitives.

Exact length 65: 4548483 sparse + 4998274 full, zero misses. Cumulative 98206507. Same seventeen rows, revalidated all 195 primitives.

Exact length 66: 4911481 sparse + 5505696 full, zero misses. Cumulative 108623684. Same seventeen rows, revalidated all 195 primitives.

Exact length 67: 5290470 sparse + 6058205 full, zero misses. Cumulative 119972359. Same seventeen rows, revalidated all 195 primitives.

Exact length 68: 5695677 sparse + 6653033 full, zero misses. Cumulative 132321069. Same seventeen rows, revalidated all 195 primitives.

Exact length 69: 6129530 sparse + 7295860 full, zero misses. Cumulative 145746459. Same seventeen rows, revalidated all 195 primitives.

Exact length 70: 6581655 sparse + 7992925 full, zero misses. Cumulative 160321039. Same seventeen rows, revalidated all 195 primitives.

Exact length 71: 7063681 sparse + 8741049 full, zero misses. Cumulative 176125769. Same seventeen rows, revalidated all 195 primitives.

Exact length 72: 7578288 sparse + 9546752 full, zero misses. Cumulative 193250809. Same seventeen rows, revalidated all 195 primitives.

Exact length 73: 8113645 sparse + 10417180 full, zero misses. Cumulative 211781634. Same seventeen rows, revalidated all 195 primitives.

Exact length 74: 8682955 sparse + 11348680 full, zero misses. Cumulative 231813269. Same seventeen rows, revalidated all 195 primitives.

Exact length 75: 9289115 sparse + 12348706 full, zero misses. Cumulative 253451090. Same seventeen rows, revalidated all 195 primitives.

Independent support receipt: canonical R=1,2,3,4,6,7,10, exact length1–7 census [0,0,7,14,30,65,113] by independent naive compositions and gcd3 tail, both agree. Cap92 per separate proof note. This fingerprint identifies the support but does not verify the large census.

Exact length 76: 9918705 sparse + 13425390 full, zero misses. Cumulative 276795185. Eighteen rows /180, revalidated all 195 primitives.

Certificate update at n76: scale original 17 rows by 2, denominator180. Append [42,180,36,180,72,69,60], exact min score180, objective4455/180 for x=[25,0,3,0,1,45,2]. Integer DP24, prior loose25. n76 exact replay passed. At n77 append [180,180,180,69,36,42,60], exact min score180, objective4455/180 for x=[0,0,0,45,5,25,2]. New library has 19 rows /180; n77 replay pending. Earlier proven floor identities preserved because added feasible dual rows can only lower already tight integer floors.

Exact length 77: 10586645 sparse + 14574575 full, zero misses. Cumulative 301956405. Nineteen rows /180, revalidated all 195 primitives.

Exact length 78: 11296052 sparse + 15804735 full, zero misses. Cumulative 329057192. Nineteen rows /180, revalidated all 195 primitives.

Certificate update at n79: two old floor26 predecessor misses x=[25,1,4,0,1,45,3] and [26,0,3,1,1,45,3]. Exact integer DP optimum25 for both (6380 and 5302 states). Add shared exact feasible row [42,84,36,78,72,69,60]/180; all195 primitive min score180, objective4635/180=25.75 for both. New library20 rows /180. n79 full replay pending.

Exact length 79: 12031834 sparse + 17125045 full, zero misses. Cumulative 358214071. Twenty rows /180, revalidated all 195 primitives.

Certificate update n80: three old floor26 predecessor misses x=[0,0,1,45,7,25,2], [0,1,0,45,6,26,2], [1,0,0,45,5,27,2]. Exact DP optimum25 for all (3828,3478,3092 states). Add shared exact feasible row [96,102,108,69,36,42,60]/180; min primitive score180, objective4635/180 for all. New library21 rows, n80 replay pending.

Exact length 80: 12810715 sparse + 18530820 full, zero misses. Cumulative 389555606. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 81: 13636035 sparse + 20031635 full, zero misses. Cumulative 423223276. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 82: 14490903 sparse + 21637815 full, zero misses. Cumulative 459351994. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 83: 15393985 sparse + 23344100 full, zero misses. Cumulative 498090079. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 84: 16348909 sparse + 25161227 full, zero misses. Cumulative 539600215. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 85: 17336787 sparse + 27100782 full, zero misses. Cumulative 584037784. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 86: 18378370 sparse + 29156879 full, zero misses. Cumulative 631573033. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 87: 19477592 sparse + 31341529 full, zero misses. Cumulative 682392154. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 88: 20613414 sparse + 33667674 full, zero misses. Cumulative 736673242. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 89: 21808881 sparse + 36128724 full, zero misses. Cumulative 794610847. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 90: 23068188 sparse + 38738080 full, zero misses. Cumulative 856417115. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 91: 24367986 sparse + 41510136 full, zero misses. Cumulative 922295237. Twenty-one rows /180, revalidated all 195 primitives.

Exact length 92: 25733784 sparse + 44437563 full, zero misses. Cumulative 992466584. Twenty-one rows /180, revalidated all 195 primitives.


## Standalone exact cap verifier

```javascript
let R=[1,2,3,4,6,7,10],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==195)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));

```

## Standalone final-library replay

The tail condition for count a at residue7 and t−a at residue10 is 3a≡w+10t (mod15). If h=(w+10t) mod15 is divisible by3, a≡h/3 (mod5); otherwise no solution. The primitive enumeration in the cap verifier instead uses the naive final residue check.

Save as `verify-mod15-r5.js` and run under Node; count and exact constraints are asserted. The dynamic program is finite because each removal strictly reduces length. This version replays with all final rows from the start; the historical run used the nested libraries as described.

```javascript
const R=[1,2,3,4,6,7,10],K=180,U=[[156,132,108,84,36,12,120],[36,72,108,54,36,72,90],[132,84,36,78,72,24,60],[108,36,84,72,108,36,60],[96,12,108,24,36,132,60],[60,84,36,60,72,60,60],[12,24,36,48,72,84,120],[24,48,72,96,54,78,60],[48,96,144,12,108,156,120],[36,72,108,84,36,72,60],[72,84,36,48,72,84,60],[108,36,54,72,108,36,90],[60,84,108,60,36,60,60],[42,84,36,78,72,70,60],[60,30,90,60,90,60,60],[96,102,108,70,36,42,60],[60,60,60,60,60,60,60],[42,180,36,180,72,69,60],[180,180,180,69,36,42,60],[42,84,36,78,72,69,60],[96,102,108,69,36,42,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){let h=(w+10*t)%15;if(h%3)return;for(let a=h/3;a<=t;a+=5){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==195||U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
function opt(x){let M=new Map(),W=P.filter(p=>p.every((a,i)=>a<=x[i]));function dp(x){let key=x.join();if(M.has(key))return M.get(key);let k=0;for(let p of W)if(p.every((a,i)=>a<=x[i]))k=Math.max(k,1+dp(x.map((a,i)=>a-p[i])));M.set(key,k);return k}return dp(x)}
for(let n=1;n<=92;n++){let C=0,fall=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i]))){fall++;if(opt(x)!==z)throw Error(JSON.stringify({n,x,z}));}});count+=C;console.log(n,C,count,fall)}
if(count!==992466584)throw Error('census');

```

Five of sixteen maximal opposite-free support classes are now verified. The remaining eleven and unrestricted modulo-15 theorem stay open.
