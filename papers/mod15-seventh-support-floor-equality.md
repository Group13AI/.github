# Modulo-15 seventh maximal support: exact all-length floor equality

Group 13 collective credit. Working paper, December 24, 2026. See [research collection](README.md) and [sixth support](mod15-sixth-support-floor-equality.md). No external peer review, prize or priority claim.

**Theorem.** Let R={1,2,3,5,6,7,11} in C15 or a subset or unit multiple of R. For every balanced nonnegative integral multiplicity vector x (dot product with R divisible by15), the maximal number g(x) of nonempty zero-sum groups in a partition equals floor L(x), where L(x) is the configuration LP optimum over primitive zero-sum multiplicity vectors P. This covers arbitrary lengths for this support, the seventh of sixteen maximal opposite-free support classes. The general modulo-15 theorem remains open.

## Certificate logic

Every balanced vector decomposes into primitive zero-sum vectors, and refining nonprimitive groups cannot reduce the maximal group count. Thus g=integer configuration optimum and g≤floor L. Each row u/180 feasible for the LP dual satisfies u·p≥180 for every primitive p. Set z(x)=floor min_u(u·x)/180 for the fixed library. Then floor L≤z. For each nonzero balanced x through the remainder cap, the exact verifier finds p≤x with u·(x−p)≥180(z(x)−1) for every row. By induction from x=0, g(x−p)≥z(x−p)≥z(x)−1, so adding p gives g(x)≥z(x). The sandwich proves equality of all three. No claim that this finite dual library is complete is needed. The same 11 rows are used throughout the full length sweep; there were no repairs or misses.

## All-length reduction

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,7,11.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 188 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,13,11] without any length-15 column, sum 91. For each allowed pure column, lengths [15,14,14,13,13,13,11], sum 93. This verifies upper bound 93 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=92. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–92 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

For the all-length extension, the verified remainder cap92 puts x' in the certified range; g(x')=floor L(x'), and adding back integral columns realizes floor L(x)=floor L(x')+sum floor(lambda_p). A subset sets unused multiplicities to zero; unit multiplication is a bijection preserving zero-sum groups and both optimization values.

## Reproduction and counts

Canonical support fingerprint at lengths1–7 is [0,0,7,14,32,62,111]. The exact sweep through92 covered **992,468,583** nonzero balanced vectors, zero misses, using11 /180 rows checked against188 primitive vectors. An independent exact residue DP regenerated all length counts and matched historical receipts including n92=70,174,338. Additional independent root checks regenerated all188 primitives and verified all2,068 row/primitive inequalities (minimum180), greedy basis length sums91,93,93,93,93 across the five allowed families, and computed integer DP for all7,753 nonzero balanced vectors through14 matching the dual floor. The full predecessor sweep was performed by the worker; the independent root checks are not a second full predecessor replay. This support has its own distinct census and fingerprint, not a relabeling of an already covered orbit.

Exact length counts, 1–92:
```json
[0,0,7,14,32,62,111,201,337,536,821,1234,1811,2587,3626,4966,6718,8983,11811,15355,19729,25099,31674,39601,49094,60394,73825,89669,108221,129878,154959,184013,217536,255905,299775,349703,406389,470619,543042,624474,715794,818073,932274,1059402,1200682,1357179,1530435,1721866,1932671,2164592,2419184,2698281,3003861,3337660,3701726,4098221,4529653,4998326,5506630,6057338,6652951,7296784,7991923,8741109,9547981,10415872,11348575,12350100,13424080,14574650,15806125,17123365,18530900,20033405,21636146,23343975,25162985,27098907,29156969,31343742,33665342,36128571,38740536,41507802,44437671,47537706,50816259,54281196,57940602,61803406,65877951,70174338]
```

### Per-length high-length receipts
Exact length 61: 3315329 sparse + 3337622 full, zero misses. Cumulative 64629610. Eleven rows /180, revalidated all 188 primitives.

Exact length 62: 3595058 sparse + 3701726 full, zero misses. Cumulative 71926394. Eleven rows /180, revalidated all 188 primitives.

Exact length 63: 3893664 sparse + 4098259 full, zero misses. Cumulative 79918317. Eleven rows /180, revalidated all 188 primitives.

Exact length 64: 4211498 sparse + 4529611 full, zero misses. Cumulative 88659426. Eleven rows /180, revalidated all 188 primitives.

Exact length 65: 4549655 sparse + 4998326 full, zero misses. Cumulative 98207407. Eleven rows /180, revalidated all 188 primitives.

Exact length 66: 4909200 sparse + 5506672 full, zero misses. Cumulative 108623279. Eleven rows /180, revalidated all 188 primitives.

Exact length 67: 5291284 sparse + 6057291 full, zero misses. Cumulative 119971854. Eleven rows /180, revalidated all 188 primitives.

Exact length 68: 5697149 sparse + 6652951 full, zero misses. Cumulative 132321954. Eleven rows /180, revalidated all 188 primitives.

Exact length 69: 6127248 sparse + 7296832 full, zero misses. Cumulative 145746034. Eleven rows /180, revalidated all 188 primitives.

Exact length 70: 6582778 sparse + 7991872 full, zero misses. Cumulative 160320684. Eleven rows /180, revalidated all 188 primitives.

Exact length 71: 7065016 sparse + 8741109 full, zero misses. Cumulative 176126809. Eleven rows /180, revalidated all 188 primitives.

Exact length 72: 7575333 sparse + 9548032 full, zero misses. Cumulative 193250174. Eleven rows /180, revalidated all 188 primitives.

Exact length 73: 8115085 sparse + 10415815 full, zero misses. Cumulative 211781074. Eleven rows /180, revalidated all 188 primitives.

Exact length 74: 8684830 sparse + 11348575 full, zero misses. Cumulative 231814479. Eleven rows /180, revalidated all 188 primitives.

Exact length 75: 9285990 sparse + 12350156 full, zero misses. Cumulative 253450625. Eleven rows /180, revalidated all 188 primitives.

Exact length 76: 9919955 sparse + 13424020 full, zero misses. Cumulative 276794600. Eleven rows /180, revalidated all 188 primitives.

Exact length 77: 10588335 sparse + 14574650 full, zero misses. Cumulative 301957585. Eleven rows /180, revalidated all 188 primitives.

Exact length 78: 11292722 sparse + 15806185 full, zero misses. Cumulative 329056492. Eleven rows /180, revalidated all 188 primitives.

Exact length 79: 12033669 sparse + 17123300 full, zero misses. Cumulative 358213461. Eleven rows /180, revalidated all 188 primitives.

Exact length 80: 12812842 sparse + 18530900 full, zero misses. Cumulative 389557203. Eleven rows /180, revalidated all 188 primitives.

Exact length 81: 13631872 sparse + 20033470 full, zero misses. Cumulative 423222545. Eleven rows /180, revalidated all 188 primitives.

Exact length 82: 14492496 sparse + 21636075 full, zero misses. Cumulative 459351116. Eleven rows /180, revalidated all 188 primitives.

Exact length 83: 15396561 sparse + 23343975 full, zero misses. Cumulative 498091652. Eleven rows /180, revalidated all 188 primitives.

Exact length 84: 16344745 sparse + 25163057 full, zero misses. Cumulative 539599454. Eleven rows /180, revalidated all 188 primitives.

Exact length 85: 17338840 sparse + 27098831 full, zero misses. Cumulative 584037125. Eleven rows /180, revalidated all 188 primitives.

Exact length 86: 18380737 sparse + 29156969 full, zero misses. Cumulative 631574831. Eleven rows /180, revalidated all 188 primitives.

Exact length 87: 19472441 sparse + 31343818 full, zero misses. Cumulative 682391090. Eleven rows /180, revalidated all 188 primitives.

Exact length 88: 20615937 sparse + 33665259 full, zero misses. Cumulative 736672286. Eleven rows /180, revalidated all 188 primitives.

Exact length 89: 21812031 sparse + 36128571 full, zero misses. Cumulative 794612888. Eleven rows /180, revalidated all 188 primitives.

Exact length 90: 23062788 sparse + 38740618 full, zero misses. Cumulative 856416294. Eleven rows /180, revalidated all 188 primitives.

Exact length 91: 24370236 sparse + 41507715 full, zero misses. Cumulative 922294245. Eleven rows /180, revalidated all 188 primitives.

Exact length 92: 25736667 sparse + 44437671 full, zero misses. Cumulative 992468583. Eleven rows /180, revalidated all 188 primitives.


## Standalone exact cap verifier

```javascript
let R=[1,2,3,5,6,7,11],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==188)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));

```

## Standalone full predecessor verifier

The tail condition for a copies of residue7 and t−a copies of residue11 is 7a+11(t−a)+w≡0 (mod15), or a≡4(w+11t) (mod15), since 4 is its own inverse modulo15. Exactly enumerate those a in [0,t]. The cap verifier instead uses the independent naive final-residue test. Save as `verify-mod15-r7.js` and run with Node.

```javascript
const R=[1,2,3,5,6,7,11],K=180,U=[[156,132,108,60,36,12,96],[36,72,108,60,36,72,36],[132,84,36,120,72,24,12],[108,36,84,60,108,36,108],[84,78,72,60,54,48,24],[12,24,36,60,72,84,132],[102,69,36,60,72,84,42],[108,36,54,90,108,36,108],[66,42,108,60,36,102,96],[96,12,108,120,36,132,156],[120,60,90,60,90,30,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=4*(w+11*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==188 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=92;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
if(count!==992468583)throw Error('census');
```

Seven of sixteen maximal opposite-free support classes are now closed. The nine others and unrestricted modulo15 remain open.
