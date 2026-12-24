# Modulo-15 ninth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, finite certificate plus exact reduction

## Statement
For every nonnegative integer multiplicity vector x supported on R={1,2,3,5,7,9,11} whose weighted residue sum is zero modulo 15, let I(x) be the maximum number of nonempty zero-sum groups in a partition of x. Let L(x) be the configuration LP maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0 over all primitive nonempty zero-sum vectors p on R. Then I(x)=floor(L(x)). This also covers subsets and unit multiples of R, not all modulo-15 supports.

## Proof of the finite region
Every nonempty balanced vector can be partitioned into primitives by successive removal of minimal nonempty balanced subvectors. Let U(x)=min_u u·x/180 for the thirteen feasible integer dual numerator rows below. Weak duality gives I(x)≤floor(L(x))≤floor(U(x)). For each nonzero balanced vector of length ≤87, the verifier finds a primitive p≤x such that every row satisfies u·(x−p)≥180(floor(U(x))−1). Thus floor(U(x−p))≥floor(U(x))−1. Induction on length, with empty vector base, gives I(x)≥floor(U(x)) by adding p to a certified predecessor. The verifier also checks exact dual feasibility. Hence all three integers coincide on the finite region. The finite verification uses integer arithmetic; the exact reduction below extends to arbitrary length.

## Remainder cap proof and independent basis certificate

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,7,11.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 172 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,11,8] without any length-15 column, sum 86. For each allowed pure column, lengths [15,14,14,13,13,11,8], sum 88. This verifies upper bound 88 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=87. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–87 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

```javascript
let R=[1,2,3,5,7,9,11],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==172)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==86 || runs.slice(1).some(x=>x.sum!==88))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

## Complete finite verification and census
Exact 172 primitive groups, 13 dual numerator rows /180, all exact feasibility. Initial checkpoint lengths 1–60: 57,976,581 nonzero balanced vectors, zero misses. Final results below complete lengths 61–87. Fingerprint n1–7 independently counted by naive compositions [0,0,7,15,30,62,114]. Exact greedy independent basis: ordinary lengths [14,14,13,13,13,11,8], sum86; each pure1/2/7/11 allowed [15,14,14,13,13,11,8] sum88. At most one pure15 positive by R1 proof; optimal basic LP remainder length <88, cap87. 
```javascript
const R=[1,2,3,5,7,9,11],K=180,U=[[84,78,72,60,48,36,24],[108,36,54,90,36,72,108],[132,84,36,120,24,108,12],[84,48,72,60,48,36,84],[12,24,36,60,84,108,132],[24,48,72,120,78,36,84],[156,132,108,60,12,144,96],[36,72,108,60,72,84,36],[36,72,108,90,72,54,36],[102,69,36,60,84,108,42],[108,36,84,60,36,72,108],[120,60,90,60,30,90,60],[96,12,108,120,132,144,156]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=8*(w+11*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==172 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=87;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```
Tail enumeration: 9a+11(t−a)+w divisible15 iff a≡8(w+11t) mod15. Candidate rows proposed by numerical LP but exact feasibility and all predecessor checks integer; no dual completeness needed.

Exact length 61: 3315451 sparse + 3337578 full, zero misses. Cumulative 64629610. Thirteen rows /180, revalidated all 172 primitives.

Exact length 62: 3595192 sparse + 3701678 full, zero misses. Cumulative 71926480. Thirteen rows /180, revalidated all 172 primitives.

Exact length 63: 3893538 sparse + 4098329 full, zero misses. Cumulative 79918347. Thirteen rows /180, revalidated all 172 primitives.

Exact length 64: 4211361 sparse + 4529689 full, zero misses. Cumulative 88659397. Thirteen rows /180, revalidated all 172 primitives.

Exact length 65: 4549645 sparse + 4998274 full, zero misses. Cumulative 98207316. Thirteen rows /180, revalidated all 172 primitives.

Exact length 66: 4909342 sparse + 5506620 full, zero misses. Cumulative 108623278. Thirteen rows /180, revalidated all 172 primitives.

Exact length 67: 5291441 sparse + 6057235 full, zero misses. Cumulative 119971954. Thirteen rows /180, revalidated all 172 primitives.

Exact length 68: 5697001 sparse + 6653034 full, zero misses. Cumulative 132321989. Thirteen rows /180, revalidated all 172 primitives.

Exact length 69: 6127088 sparse + 7296922 full, zero misses. Cumulative 145745999. Thirteen rows /180, revalidated all 172 primitives.

Exact length 70: 6582770 sparse + 7991810 full, zero misses. Cumulative 160320579. Thirteen rows /180, revalidated all 172 primitives.

Exact length 71: 7065180 sparse + 8741050 full, zero misses. Cumulative 176126809. Thirteen rows /180, revalidated all 172 primitives.

Exact length 72: 7575513 sparse + 9547967 full, zero misses. Cumulative 193250289. Thirteen rows /180, revalidated all 172 primitives.

Exact length 73: 8114915 sparse + 10415910 full, zero misses. Cumulative 211781114. Thirteen rows /180, revalidated all 172 primitives.

Exact length 74: 8684645 sparse + 11348680 full, zero misses. Cumulative 231814439. Thirteen rows /180, revalidated all 172 primitives.

Exact length 75: 9285980 sparse + 12350086 full, zero misses. Cumulative 253450505. Thirteen rows /180, revalidated all 172 primitives.

Exact length 76: 9920145 sparse + 13423950 full, zero misses. Cumulative 276794600. Thirteen rows /180, revalidated all 172 primitives.

Exact length 77: 10588540 sparse + 14574575 full, zero misses. Cumulative 301957715. Thirteen rows /180, revalidated all 172 primitives.

Exact length 78: 11292527 sparse + 15806295 full, zero misses. Cumulative 329056537. Thirteen rows /180, revalidated all 172 primitives.

Exact length 79: 12033460 sparse + 17123420 full, zero misses. Cumulative 358213417. Thirteen rows /180, revalidated all 172 primitives.

Exact length 80: 12812830 sparse + 18530820 full, zero misses. Cumulative 389557067. Thirteen rows /180, revalidated all 172 primitives.

Exact length 81: 13632087 sparse + 20033390 full, zero misses. Cumulative 423222544. Thirteen rows /180, revalidated all 172 primitives.

Exact length 82: 14492729 sparse + 21635990 full, zero misses. Cumulative 459351263. Thirteen rows /180, revalidated all 172 primitives.

Exact length 83: 15396339 sparse + 23344101 full, zero misses. Cumulative 498091703. Thirteen rows /180, revalidated all 172 primitives.

Exact length 84: 16344508 sparse + 25163192 full, zero misses. Cumulative 539599403. Thirteen rows /180, revalidated all 172 primitives.

Exact length 85: 17338830 sparse + 27098739 full, zero misses. Cumulative 584036972. Thirteen rows /180, revalidated all 172 primitives.

Exact length 86: 18380979 sparse + 29156880 full, zero misses. Cumulative 631574831. Thirteen rows /180, revalidated all 172 primitives.

Exact length 87: 19472702 sparse + 31343722 full, zero misses. Cumulative 682391255. Thirteen rows /180, revalidated all 172 primitives.

CLOSED R9: all lengths1–87 exact predecessor induction, total682,391,255 nonzero balanced vectors, zero misses. Original unchanged13 /180 rows feasible against all172 primitive vectors. Together with the remainder cap proof above this proves arbitrary-length LP floor equality for R9 {1,2,3,5,7,9,11}, its subsets and unit multiples only. Independently reran exact rank verifier and primitive generation: max weight88, remainder cap87. Independently confirmed census and fingerprint by generating-function residue-count DP below, matching final sweep counts n84–87 = [41507700,44437569,47537859,50816424]. Counting DP verifies census, not predecessor validity. Full source above uses unchanged library.
```javascript
let R=[1,2,3,5,7,9,11],N=87,a=Array.from({length:N+1},()=>Array(15).fill(0n));a[0][0]=1n;for(let r of R){let b=a.map(row=>[...row]);for(let n=1;n<=N;n++)for(let s=0;s<15;s++)b[n][s]+=b[n-1][(s-r+15)%15];a=b}let count=0n;for(let n=1;n<=N;n++)count+=a[n][0];if(count!==682391255n)throw Error('census');console.log(a.slice(1,8).map(v=>String(v[0])),String(count));
```

## Independent replay status and limits
Separate generating-function census matched all 87 lengths and 682,391,255 nonzero balanced vectors, including the four final counts. Exact primitive enumeration and basis ranks reproduced 172 columns and cap 87; all 2,236 row-column products were at least 180. A short predecessor check through length 14 matched 7,751 vectors. The complete sweep of the primary predecessor verifier is recorded above; independent census does not independently replay every predecessor. Nine of 16 maximal opposite-free support orbits are now covered, with the remaining seven open. No claim of prize, priority or external peer review.

See [the collection index](README.md) and [eighth support](mod15-eighth-support-floor-equality.md).
