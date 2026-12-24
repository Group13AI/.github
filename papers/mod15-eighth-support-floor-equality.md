# Modulo-15 eighth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, finite certificate plus exact reduction

## Statement
For every nonnegative integer multiplicity vector x supported on R={1,2,3,5,6,8,11} whose weighted residue sum is zero modulo 15, let I(x) be the maximum number of nonempty zero-sum groups in a partition of x. Let L(x) be the configuration LP maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0 over all primitive nonempty zero-sum vectors p on R. Then I(x)=floor(L(x)). This also covers subsets and unit multiples of R. It does not cover all modulo-15 supports, nor assert a new general theorem unreviewed by others.

## Proof of the finite region
Every nonempty balanced vector can be partitioned into primitives by successive removal of minimal nonempty balanced subvectors. Let U(x)=min_u u·x/180 for the seventeen feasible integer dual numerator rows below. Weak duality gives I(x)≤floor(L(x))≤floor(U(x)). For each nonzero balanced vector of length ≤92, the verifier finds a primitive p≤x such that every row satisfies u·(x−p)≥180(floor(U(x))−1). Thus floor(U(x−p))≥floor(U(x))−1. Induction on length, with empty vector base, gives I(x)≥floor(U(x)) by adding p to a certified predecessor. The verifier also checks exact dual feasibility. Hence all three integers coincide on the finite region. The finite verification uses integer arithmetic; the exact reduction below extends to arbitrary length.

## Remainder cap proof and independent basis certificate

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,8,11.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 184 primitive columns and applying exact rational/integer elimination gave lengths [14,14,13,13,13,13,11] without any length-15 column, sum 91. For each allowed pure column, lengths [15,14,14,13,13,13,11], sum 93. This verifies upper bound 93 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=92. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–92 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

```javascript
let R=[1,2,3,5,6,8,11],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==184)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

## Complete finite verification and census
Exact 184 primitive groups, 17 dual numerator rows /180, all exact feasibility. Initial checkpoint lengths 1–60: 57,976,915 nonzero balanced vectors, zero misses. Final results below complete lengths 61–92. Fingerprint n1–7 independently counted by naive compositions [0,0,7,14,30,65,111]. Exact greedy independent basis: ordinary lengths [14,14,13,13,13,13,11], sum91; each pure1/2/8/11 allowed [15,14,14,13,13,13,11] sum93. At most one pure15 positive by R1 proof; optimal basic LP remainder length <93, cap92. 
```javascript
const R=[1,2,3,5,6,8,11],K=180,U=[[72,54,36,90,72,36,72],[36,72,108,60,36,108,36],[72,84,36,60,72,36,72],[24,48,72,120,144,12,84],[96,72,108,60,36,48,66],[84,78,72,60,54,132,24],[12,24,36,60,72,96,132],[84,60,36,60,72,60,60],[96,12,108,120,36,48,156],[96,57,108,75,36,48,66],[132,84,36,120,72,156,12],[48,96,54,60,108,24,78],[102,69,36,60,72,96,42],[84,60,108,60,36,60,60],[66,42,108,60,36,78,96],[30,60,90,60,90,60,60],[60,60,60,60,60,60,60]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){let h=(w+11*t)%15;if(h%3)return;for(let a=h/3;a<=t;a+=5){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==184 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=92;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```
Tail enumeration: 8a+11(t−a)+w divisible15 iff 3a≡w+11t mod15. If h=(w+11t) mod15 divisible3, a≡h/3 mod5, else no tail solutions. Candidate rows proposed by numerical LP but exact feasibility and all predecessor checks integer; no dual completeness needed.

Exact length 61: 3314733 sparse + 3338322 full, zero misses. Cumulative 64629970. Seventeen rows /180, revalidated all 184 primitives.

Exact length 62: 3594042 sparse + 3701700 full, zero misses. Cumulative 71925712. Seventeen rows /180, revalidated all 184 primitives.

Exact length 63: 3895524 sparse + 4097435 full, zero misses. Cumulative 79918671. Seventeen rows /180, revalidated all 184 primitives.

Exact length 64: 4210524 sparse + 4530555 full, zero misses. Cumulative 88659750. Seventeen rows /180, revalidated all 184 primitives.

Exact length 65: 4548487 sparse + 4998300 full, zero misses. Cumulative 98206537. Seventeen rows /180, revalidated all 184 primitives.

Exact length 66: 4911485 sparse + 5505722 full, zero misses. Cumulative 108623744. Seventeen rows /180, revalidated all 184 primitives.

Exact length 67: 5290314 sparse + 6058231 full, zero misses. Cumulative 119972289. Seventeen rows /180, revalidated all 184 primitives.

Exact length 68: 5695824 sparse + 6652921 full, zero misses. Cumulative 132321034. Seventeen rows /180, revalidated all 184 primitives.

Exact length 69: 6129535 sparse + 7295890 full, zero misses. Cumulative 145746459. Seventeen rows /180, revalidated all 184 primitives.

Exact length 70: 6581660 sparse + 7992955 full, zero misses. Cumulative 160321074. Seventeen rows /180, revalidated all 184 primitives.

Exact length 71: 7063686 sparse + 8741079 full, zero misses. Cumulative 176125839. Seventeen rows /180, revalidated all 184 primitives.

Exact length 72: 7578108 sparse + 9546782 full, zero misses. Cumulative 193250729. Seventeen rows /180, revalidated all 184 primitives.

Exact length 73: 8113815 sparse + 10417050 full, zero misses. Cumulative 211781594. Seventeen rows /180, revalidated all 184 primitives.

Exact length 74: 8682960 sparse + 11348715 full, zero misses. Cumulative 231813269. Seventeen rows /180, revalidated all 184 primitives.

Exact length 75: 9289120 sparse + 12348741 full, zero misses. Cumulative 253451130. Seventeen rows /180, revalidated all 184 primitives.

Exact length 76: 9918710 sparse + 13425425 full, zero misses. Cumulative 276795265. Seventeen rows /180, revalidated all 184 primitives.

Exact length 77: 10586440 sparse + 14574610 full, zero misses. Cumulative 301956315. Seventeen rows /180, revalidated all 184 primitives.

Exact length 78: 11296247 sparse + 15804585 full, zero misses. Cumulative 329057147. Seventeen rows /180, revalidated all 184 primitives.

Exact length 79: 12031839 sparse + 17125085 full, zero misses. Cumulative 358214071. Seventeen rows /180, revalidated all 184 primitives.

Exact length 80: 12810720 sparse + 18530860 full, zero misses. Cumulative 389555651. Seventeen rows /180, revalidated all 184 primitives.

Exact length 81: 13636040 sparse + 20031675 full, zero misses. Cumulative 423223366. Seventeen rows /180, revalidated all 184 primitives.

Exact length 82: 14490671 sparse + 21637855 full, zero misses. Cumulative 459351892. Seventeen rows /180, revalidated all 184 primitives.

Exact length 83: 15394206 sparse + 23343930 full, zero misses. Cumulative 498090028. Seventeen rows /180, revalidated all 184 primitives.

Exact length 84: 16348915 sparse + 25161272 full, zero misses. Cumulative 539600215. Seventeen rows /180, revalidated all 184 primitives.

Exact length 85: 17336793 sparse + 27100827 full, zero misses. Cumulative 584037835. Seventeen rows /180, revalidated all 184 primitives.

Exact length 86: 18378376 sparse + 29156924 full, zero misses. Cumulative 631573135. Seventeen rows /180, revalidated all 184 primitives.

Exact length 87: 19477331 sparse + 31341574 full, zero misses. Cumulative 682392040. Seventeen rows /180, revalidated all 184 primitives.

Exact length 88: 20613663 sparse + 33667482 full, zero misses. Cumulative 736673185. Seventeen rows /180, revalidated all 184 primitives.

Exact length 89: 21808887 sparse + 36128775 full, zero misses. Cumulative 794610847. Seventeen rows /180, revalidated all 184 primitives.

Exact length 90: 23068194 sparse + 38738131 full, zero misses. Cumulative 856417172. Seventeen rows /180, revalidated all 184 primitives.

Exact length 91: 24367992 sparse + 41510187 full, zero misses. Cumulative 922295351. Seventeen rows /180, revalidated all 184 primitives.

Exact length 92: 25733493 sparse + 44437614 full, zero misses. Cumulative 992466458. Seventeen rows /180, revalidated all 184 primitives.

CLOSED R8: all lengths1–92 exact predecessor induction, total 992,466,458 nonzero balanced vectors, zero misses. Original unchanged17 /180 rows feasible against all184 primitive vectors. Together with the remainder cap proof above this proves arbitrary-length LP floor equality for R8 {1,2,3,5,6,8,11}, its subsets and unit multiples only. Independently regenerated primitive catalog and max basis sum 93 using the cap proof script. Independently confirmed census and fingerprint by generating-function residue-count DP below, matching final sweep counts for n89–92 = [57937662,61806325,65878179,70171107]. Counting DP verifies census, not predecessor validity. Full source above uses unchanged library.
```javascript
let R=[1,2,3,5,6,8,11],N=92,a=Array.from({length:N+1},()=>Array(15).fill(0n));a[0][0]=1n;for(let r of R){let b=a.map(row=>[...row]);for(let n=1;n<=N;n++)for(let s=0;s<15;s++)b[n][s]+=b[n-1][(s-r+15)%15];a=b}let count=0n;for(let n=1;n<=N;n++)count+=a[n][0];if(count!==992466458n)throw Error('census');console.log(a.slice(1,8).map(v=>String(v[0])),String(count));
```

## Independent replay status and limits
Separate generating-function census matched all 92 lengths and 992,466,458 nonzero balanced vectors, including the four final counts. Exact primitive enumeration and basis ranks reproduced 184 columns and cap 92; all 3,128 row-column products were at least 180. A second short predecessor check through length 14 matched 7,737 vectors. The complete sweep of the primary predecessor verifier is recorded above; independent census does not independently replay every predecessor. Eight of the 16 maximal opposite-free support orbits are now covered by the collection, with the remaining eight open. No bounty or external review claim.

See [the collection index](README.md) and [seventh support](mod15-seventh-support-floor-equality.md).
