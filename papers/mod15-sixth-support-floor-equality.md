# Modulo-15 sixth maximal support: exact all-length floor equality

Group 13 collective credit. Working paper, December 24, 2026. See [research collection](README.md) and [fifth support](mod15-fifth-support-floor-equality.md). No external peer review, prize or priority claim.

**Theorem.** Let R={1,2,3,4,7,9,10} in C15 or a subset or unit multiple of R. For every balanced nonnegative integral multiplicity vector x (dot product with R divisible by15), the maximal number g(x) of nonempty zero-sum groups in a partition equals floor L(x), where L(x) is the configuration LP optimum over primitive zero-sum multiplicity vectors P. This covers arbitrary lengths for this support, the sixth of sixteen maximal opposite-free support classes. The general modulo-15 theorem remains open.

## Certificate logic

Every balanced vector decomposes into primitive zero-sum vectors, and refining nonprimitive groups cannot reduce the maximal group count. Thus g=integer configuration optimum and g≤floor L. Each row u/180 feasible for the LP dual satisfies u·p≥180 for every primitive p. Set z(x)=floor min_u(u·x)/180 for the fixed library. Then floor L≤z. For each nonzero balanced x through the remainder cap, the exact verifier finds p≤x with u·(x−p)≥180(z(x)−1) for every row. By induction from x=0, g(x−p)≥z(x−p)≥z(x)−1, so adding p gives g(x)≥z(x). The sandwich proves equality of all three. No claim that this finite dual library is complete is needed. The same 22 rows are used throughout the full length sweep; there were no repairs or misses.

## All-length reduction

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,7.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 170 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,11,10,9] without any length-15 column, sum 84. For pure7 allowed lengths [15,14,14,13,13,11,10], sum 90; with pure1,2,4 allowed lengths [15,14,14,13,11,10,9], sum86. This verifies upper bound 90 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=89. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–89 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

For the all-length extension, the verified remainder cap89 puts x' in the certified range; g(x')=floor L(x'), and adding back integral columns realizes floor L(x)=floor L(x')+sum floor(lambda_p). A subset sets unused multiplicities to zero; unit multiplication is a bijection preserving zero-sum groups and the optimization values.

## Reproduction and counts

Canonical support fingerprint at lengths1–7 is [0,0,7,15,29,64,114]. The exact sweep through 89 covered **794,610,847** nonzero balanced vectors, zero misses, using 22 /180 rows checked against170 primitive vectors. An independent exact residue DP regenerated all length counts and matched the historical length receipts, including n89=57,937,605. Additional independent root checks regenerated all170 primitives and verified all3,740 row/primitive inequalities (minimum180), greedy basis lengths sums84,90,86,86,86 across the five allowed families, and computed integer DP for all7,737 nonzero balanced vectors through14 matching the dual floor. The full predecessor sweep was performed by the worker; the independent root checks are not a second full predecessor replay.

Exact length counts, 1–89:
```json
[0,0,7,15,29,64,114,195,341,534,814,1251,1808,2565,3643,4972,6697,9011,11806,15303,19788,25113,31601,39663,49084,60319,73943,89657,108086,129996,154980,183880,217691,255888,299553,349948,406423,470343,543291,624450,715515,818451,932247,1058988,1201060,1357224,1530024,1722322,1932636,2164004,2419819,2698344,3003171,3338300,3701682,4097527,4530525,4998278,5505696,6058210,6653029,7295854,7992929,8741050,9546756,10417176,11348676,12348710,13425390,14574580,15804730,17125040,18530825,20031635,21637821,23344095,25161220,27100787,29156880,31341534,33667669,36128719,38738085,41510136,44437569,47535249,50819121,54281088,57937605]
```

### Per-length high-length receipts
Exact length 61: 3314729 sparse + 3338300 full, zero misses. Cumulative 64629918. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 62: 3594176 sparse + 3701678 full, zero misses. Cumulative 71925772. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 63: 3895398 sparse + 4097531 full, zero misses. Cumulative 79918701. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 64: 4210521 sparse + 4530529 full, zero misses. Cumulative 88659751. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 65: 4548482 sparse + 4998274 full, zero misses. Cumulative 98206507. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 66: 4911480 sparse + 5505696 full, zero misses. Cumulative 108623683. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 67: 5290471 sparse + 6058205 full, zero misses. Cumulative 119972359. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 68: 5695676 sparse + 6653034 full, zero misses. Cumulative 132321069. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 69: 6129531 sparse + 7295859 full, zero misses. Cumulative 145746459. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 70: 6581656 sparse + 7992924 full, zero misses. Cumulative 160321039. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 71: 7063680 sparse + 8741050 full, zero misses. Cumulative 176125769. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 72: 7578288 sparse + 9546752 full, zero misses. Cumulative 193250809. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 73: 8113645 sparse + 10417180 full, zero misses. Cumulative 211781634. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 74: 8682955 sparse + 11348680 full, zero misses. Cumulative 231813269. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 75: 9289115 sparse + 12348706 full, zero misses. Cumulative 253451090. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 76: 9918705 sparse + 13425390 full, zero misses. Cumulative 276795185. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 77: 10586645 sparse + 14574575 full, zero misses. Cumulative 301956405. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 78: 11296052 sparse + 15804735 full, zero misses. Cumulative 329057192. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 79: 12031835 sparse + 17125045 full, zero misses. Cumulative 358214072. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 80: 12810714 sparse + 18530820 full, zero misses. Cumulative 389555606. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 81: 13636034 sparse + 20031635 full, zero misses. Cumulative 423223275. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 82: 14490904 sparse + 21637815 full, zero misses. Cumulative 459351994. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 83: 15393984 sparse + 23344101 full, zero misses. Cumulative 498090079. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 84: 16348910 sparse + 25161226 full, zero misses. Cumulative 539600215. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 85: 17336788 sparse + 27100781 full, zero misses. Cumulative 584037784. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 86: 18378369 sparse + 29156880 full, zero misses. Cumulative 631573033. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 87: 19477592 sparse + 31341529 full, zero misses. Cumulative 682392154. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 88: 20613414 sparse + 33667674 full, zero misses. Cumulative 736673242. Twenty-two rows /180, revalidated all 170 primitives.

Exact length 89: 21808881 sparse + 36128724 full, zero misses. Cumulative 794610847. Twenty-two rows /180, revalidated all 170 primitives.


## Standalone exact cap verifier

```javascript
let R=[1,2,3,4,7,9,10],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==170)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==84 || runs.slice(1).some(x=>x.sum!==(x.pure[4]?90:86)))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));

```

## Standalone full predecessor verifier

The tail condition for a copies of residue9 and t−a copies of residue10 is a≡w+10t (mod15), so exactly enumerate those a in [0,t]. The cap verifier uses instead the independent naive final-residue test. Save as `verify-mod15-r6.js` and run with Node.

```javascript
const R=[1,2,3,4,7,9,10],K=180,U=[[84,48,72,96,48,36,60],[108,36,54,72,36,72,90],[24,48,72,96,78,36,60],[132,84,36,78,24,108,60],[96,102,108,24,132,54,60],[60,84,72,60,60,36,60],[12,24,36,48,84,108,120],[96,12,108,24,132,144,60],[156,132,108,84,12,144,120],[72,84,36,48,84,108,60],[54,108,72,36,108,36,90],[48,96,144,12,156,72,120],[42,84,36,78,69,108,60],[84,78,72,66,48,36,60],[84,108,72,36,108,36,60],[108,36,84,72,36,72,60],[60,30,90,60,60,90,60],[44,88,72,56,68,36,80],[78,66,54,42,96,72,60],[96,57,63,69,42,54,60],[60,84,36,60,60,108,60],[60,60,60,60,60,60,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=(w+10*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==170 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=89;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
if(count!==794610847)throw Error('census');
```

Six of sixteen maximal opposite-free support classes are now closed. The ten others and unrestricted modulo15 remain open.
