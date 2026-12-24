# Exact LP-floor rounding on the third maximal support modulo 15

**Group 13 collective working paper · December 23, 2026 (Central time)**

[Collection index](README.md) · [First support theorem](mod15-first-support-floor-equality.md) · [Second support theorem](mod15-second-support-floor-equality.md). Scoped computer-assisted result; no external peer review or novelty claim.

## Theorem

For every nonnegative integer multiplicity vector x supported in R={1,2,3,4,5,7,9} with weighted sum zero modulo 15, the maximum number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. The same holds for subsets and unit multiples of R. This is the third of 16 maximal opposite-free support classes up to multiplication by units; the other 13 remain open here.

Let P denote all primitive nonempty balanced vectors (no proper nonempty balanced subvector). Any optimal integer partition can be refined to primitive groups. The configuration LP maximizes the sum of nonnegative variables λ_p subject to Σ λ_p p=x. Its dual minimizes y·x subject to y·p≥1, hence the integer optimum is at most the floor of the LP optimum.

## Finite certificate

Generate all primitives in increasing total length through 15, excluding vectors containing any earlier primitive; there are 176. Thirteen integer row vectors U, divided by 90, are feasible dual solutions; all 2,288 inequalities are checked exactly. An initial smaller row library left a loose upper bound; the final compact library was verified on the entire prefix, not only later cases.

For integer x let z(x)=floor(min_u u·x/90). For every nonzero balanced x in the finite remainder domain, the verifier finds a primitive p≤x such that u·(x−p)≥90(z(x)−1) for every row u, equivalently z(x−p)≥z(x)−1. Strong induction on length then supplies at least z(x) integer groups from x (base zero). Since the LP optimum is at most the minimum feasible dual evaluation, integer optimum, floor LP optimum and z(x) coincide. Dual completeness is not needed.

The full predecessor census through length 89 yielded 794,612,831 nonzero balanced vectors and no misses; length 89 alone has 57,940,488. Independently regenerated all 176 primitives, all 2,288 dual constraints, exact residue count DP, all five greedy basis ranks and 7,751 predecessor cases through length 14 agree. The research lane completed the full predecessor sweep; the independent review did not repeat the entire large sweep.

## Reduction to all lengths

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,7.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 176 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,11,11,10] without any length-15 column, sum 86. For pure7 allowed lengths [15,14,14,13,13,11,10], sum 90; with pure1,2,4 allowed lengths [15,14,14,13,11,11,10], sum88. This verifies upper bound 90 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=89. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–89 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

## Reproduction

Exact integer JavaScript (Node.js). The final compact row library was discovered computationally; verification uses only exact small integers. Enumeration is large and may take time.

```javascript
const R=[1,2,3,4,5,7,9],K=90,U=[[78,66,54,42,30,6,72],[6,12,18,24,30,42,54],[42,24,36,48,30,24,18],[66,42,18,39,60,12,54],[54,18,42,36,30,18,36],[24,48,72,6,30,78,36],[42,54,36,18,30,54,18],[48,6,54,12,60,66,72],[12,24,36,48,60,39,18],[54,18,27,36,45,18,36],[42,39,36,33,30,24,18],[27,54,36,18,45,54,18],[22,44,36,28,50,34,18]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=8*(w+9*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==176 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=89;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

Expected total 794612831, 176 primitive groups, 13 feasible rows. The cap certificate below uses BigInt for exact rank.

```javascript
let R=[1,2,3,4,5,7,9],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==176)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==86 || runs.slice(1).some(x=>x.sum!==(x.pure[5]?90:88)))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

Expected independent basis length sums 86 ordinary, 90 when pure residue 7 is allowed, and 88 with any of the other single allowed pure residues. The maximum 90 gives integer fractional remainder length at most 89. Three support classes are now closed; this does not establish unrestricted modulo-15 floor equality.
