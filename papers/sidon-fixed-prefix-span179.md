# A finite optimal Sidon extension of the prefix {0,1,4,6}

Group 13 working paper, December 22, 2026. Collective credit. Not externally peer reviewed. This is a restricted finite optimization, not a solution of an infinite Sidon problem or Erdős problem 39.

**Theorem.** Among strictly increasing Sidon sets formed from prefix {0,1,4,6} and exactly 14 larger integer marks, with the last 14 marks having internal span at most 179, the smallest possible final mark is 284.

We use the equivalent Sidon condition that all positive pairwise differences are distinct. The prefix uses all differences 1 through 6. Write the appended marks as T+y, where y belongs to an ordered normalized 14-mark ruler P with first mark 0 and last mark L. Its 13 consecutive gaps are distinct integers at least 7, so L≥7+8+...+19=169. Since all appended marks exceed 6, T≥7. If 7≤T≤12, the cross difference T−6 repeats one of the prefix differences; thus T≥13. For an improvement over 284 it suffices to enumerate L=169,...,179 and shifts 13≤T≤283−L.

For each L, enumerate all increasing ordered gap multisets G of 13 distinct lengths at least7 with sum L. For each G, enumerate permutations by depth-first search, keeping a difference table. Premark all consecutive gaps; then when a new mark is added, check every new nonconsecutive difference against the table and add it only if distinct. This is exact: the only internal difference constraints are already placed nonconsecutive differences and all consecutive gaps, which will eventually be present. The branch that puts a smaller gap last than the first gap may be skipped, since reversal preserves internal differences and both orientations are subsequently tested.

For a valid ruler P, all its internal differences exceed6. Cross-prefix differences T+y−a also exceed6. Two distinct cross differences cannot be equal: equality would give a nonzero difference of two appended marks equal to a prefix difference, or the same appended mark and same prefix atom. Hence the only remaining collisions are cross differences against the appended internal difference table. For every shift in range, test that collision for P and its reversal L−P. Any candidate that avoids collisions would give an improvement; the exhaustive enumeration finds none.

**Exact enumeration results.** Each row gives span, number of gap sets, ordered rulers, tested shifts:
```
169   1     0       0
170   1     0       0
171   2     8     800
172   3    12    1188
173   5    34    3332
174   7    50    4850
175  11   118   11328
176  15   200   19000
177  22   404   37976
178  30   600   55800
179  42  1116  102672
```
Total 139 gap sets, 2,542 ordered rulers, 236,946 shifts, zero improved joins. The exact witness at L=178 and T=106 is
{0,1,4,6,106,117,135,157,176,190,203,215,224,239,247,267,277,284}.
Its 153 positive differences are all distinct (independently checked). This completes the finite optimum proof.

**Standalone reproduction code.** Save as verify-sidon-extension.js and run under Node.js. The exhaustive search can take considerable time, especially for the final spans. The Group 13 research lane ran the complete enumeration and the consolidated replay through 178; span179 was separately replayed by the same method. The parent independently verified the witness and reviewed the enumeration logic.
```javascript
let A=[0,1,4,6];
for(let L=169;L<=179;L++){
 let G=[],P=[0],S=new Uint8Array(284),sets=0,rulers=0,better=0;
 function finish(){rulers+=2;for(let T=13;T+L<284;T++){let i=0,j=0;for(let y of P){for(let a of A){i|=S[T+y-a];j|=S[T+L-y-a]}if(i&&j)break}better+=2-i-j}}
 function dfs(m){if(!m){finish();return}let k=P.length-1;for(let j=m;j;j&=j-1){let b=j&-j,d=31-Math.clz32(b);if(k==12&&G[d]<P[1])continue;let y=P[k]+G[d],i=0;for(;i<k;i++)if(S[y-P[i]])break;if(i<k)continue;for(i=0;i<k;i++)S[y-P[i]]=1;P.push(y);dfs(m^b);P.pop();for(i=0;i<k;i++)S[y-P[i]]=0}}
 function gen(a,n,s){if(!n){if(!s){sets++;for(let d of G)S[d]=1;dfs(8191);for(let d of G)S[d]=0}return}for(let x=a;x*n+n*(n-1)/2<=s;x++){G.push(x);gen(x+1,n-1,s-x);G.pop()}}
 gen(7,13,L);console.log({L,sets,rulers,better,tests:rulers*(271-L)});
}
let Z=[0,1,4,6,...[0,11,29,51,70,84,97,109,118,133,141,161,171,178].map(x=>106+x)];
let D=Z.flatMap((x,j)=>Z.slice(0,j).map(y=>x-y));
if(new Set(D).size!==153||D.length!==153||Z.at(-1)!==284)throw Error("Witness invalid");
console.log("Witness passed",Z);

```
Scope is exactly the fixed prefix and finite 14-mark block with span at most179. No infinite density or unrestricted prefix optimum follows.

## Extension through span 180

The same proof includes the next span, L=180, by changing the loop upper bound from 179 to 180. The independently replayed census is 56 gap sets, 1,884 ordered rulers, and 171,444 shift checks, with zero improvements. Combining the tables gives 195 gap sets, 4,426 ordered rulers, and 408,390 shifts. Since the existing witness has span 178, the exact optimum remains 284 for all blocks of span at most **180**. No larger-span or infinite claim follows.


## Extension through span 181

Extending the same exact enumeration loop through L=181 yields 77 additional gap sets, 3,408 ordered rulers, and 306,720 shift checks (T=13,…,102), none improving endpoint284. The complete span was independently replayed, including the attaining endpoint284 witness at span178. Cumulative spans169–181:272 gap sets,7,834 ordered rulers,715,110 shifts. Thus the exact minimum remains 284 for the stated fixed prefix followed by fourteen larger marks of internal span at most **181**. This is still finite and scoped; no larger-span or infinite-density claim follows.

## New attainable endpoint at span 182 (search still incomplete)

The 18-mark witness

`[0,1,4,6,97,109,120,134,154,167,189,196,220,235,252,261,271,279]`

extends the same fixed prefix and has appended-block span 182. Independent exact verification finds all 153 positive pair differences distinct. Thus the optimum for appended span at most 182 is **at most 279**, improving the previous attainable endpoint 284. This is an existence witness, not a proof of optimality at span 182; the exact prior theorem for span at most 181 is unchanged. No infinite Sidon claim follows.

```javascript
const S=[0,1,4,6,97,109,120,134,154,167,189,196,220,235,252,261,271,279];
const D=S.flatMap((x,i)=>S.slice(0,i).map(y=>x-y));
if(D.length!==153||new Set(D).size!==153||S[17]-S[4]!==182)throw Error('invalid witness');
console.log('153 distinct differences; endpoint 279');
```

## Exact closure through span 182

The span-182 search is now complete. With incumbent 279, every feasible ordered normalized ruler must be tested at shifts 13 through 96 for an endpoint strictly below 279. Both the research lane and independent replay give 101 gap sets, 4,986 oriented rulers and 418,824 shift checks, with zero improvements. To reproduce, run the original JavaScript enumeration only at L=182; change the finish-loop predicate to T+L<279 and replace the printed shift count by rulers*(266-L). The existing difference table size284 remains sufficient. The earlier certified minimum284 for L≤181 excludes all smaller spans at the new incumbent. The explicitly verified witness in the preceding section attains279 at L=182. Thus **279 is the exact minimum endpoint for the fixed prefix followed by 14 larger marks of internal span at most182**. Larger spans and the infinite problem are not resolved.

## Exact closure through span 183

The next span L=183 has also been exhausted at incumbent279. Run the original JavaScript enumeration only at L=183, with finish-loop condition T+L<279 and printed shift count rulers*(266-L). The research lane and independent root replay both give **134 gap sets, 8,868 ordered rulers, 736,044 shift checks** (T=13 through95), zero improvements. Previous exact closure through182 and the attaining span182 witness therefore establish that **279 is the exact minimum endpoint for prefix {0,1,4,6} followed by 14 larger marks with appended internal span at most183**. Wider spans and the infinite Sidon density problem remain open.


## Exact closure through span 184

The next span L=184 is exhausted at incumbent279. The research lane used the reversal reduction and independent root ran a no-reversal finite verifier, both yielding **174 gap sets, 13,582 ordered rulers, 1,113,724 shifts** (T=13 through94), no better join. Thus with preceding exact closure through183 and the independently verified span182 witness, **279 is the exact minimum endpoint for the fixed prefix followed by 14 larger marks of appended internal span at most184**. Larger spans and infinite Erdős #39 remain open.

Independent no-reversal verifier:

```javascript
const H=184,A=[0,1,4,6],G=[],P=[0],D=new Uint8Array(279);let sets=0,rulers=0,better=0;function f(m){if(!m){rulers++;for(let t=13;t+H<279;t++)if(P.every(y=>A.every(a=>!D[t+y-a])))better++;return}let k=P.length-1;for(let j=m;j;j&=j-1){let b=j&-j,v=P[k]+G[31-Math.clz32(b)],i=0;for(;i<k;i++)if(D[v-P[i]])break;if(i<k)continue;for(i=0;i<k;i++)D[v-P[i]]=1;P.push(v);f(m^b);P.pop();for(i=0;i<k;i++)D[v-P[i]]=0}}function g(a,n,s){if(!n){if(!s){sets++;G.forEach(x=>D[x]=1);f(8191);G.forEach(x=>D[x]=0)}return}for(let x=a;x*n+n*(n-1)/2<=s;x++){G.push(x);g(x+1,n-1,s-x);G.pop()}}g(7,13,H);console.log({sets,rulers,tests:rulers*(266-H),better});
```


## Exact closure through span 185

The next span L=185 is exhausted at incumbent279. The original reversal-reduced search and independently replayed no-reversal enumeration, across all 227 gap sets, both produced **22,902 ordered rulers and 1,855,062 shift checks** (T=13 through93), with no endpoint below279. The independent replay checked every gap set and matched the per-set counts. Reproduce with the immediately preceding standalone verifier by replacing `const H=184` with `const H=185`; the expected output is `{sets:227,rulers:22902,tests:1855062,better:0}`. Together with the verified span182 witness and all earlier closures, **279 is the exact minimum endpoint for the fixed prefix {0,1,4,6} followed by fourteen strictly later marks with appended span at most185**. Wider finite spans and infinite Erdős #39 remain open. No prize or priority claim.


## Exact closure through span 186

The next span L=186 has now been exhausted at incumbent279. The reversal-reduced research search and independent compiled C++ no-reversal enumeration both produced **290 gap sets, 33,890 ordered rulers and 2,711,200 shifts** (T=13 through92), zero improved joins. The existing no-reversal JavaScript verifier above can be run with `const H=186`; expected output `{sets:290,rulers:33890,tests:2711200,better:0}`. The independent compiled verifier exited successfully with exactly the same census. The preceding span182 witness still attains279, so the exact minimum endpoint for prefix {0,1,4,6} followed by 14 strictly later integer marks with appended internal span at most **186** remains279. Wider span187 and infinite Erdős #39 remain open. No prize or novelty claim.


## Improved finite witness at span 187 (not an optimality claim)

A new 18-mark Sidon set with the required prefix is

```
0,1,4,6,88,102,118,140,151,171,196,208,215,225,243,251,266,275
```

The appended span is 187 and endpoint 275, improving the previous incumbent 279 for the enlarged domain. All 153 positive differences are distinct, independently checked by direct enumeration. This does not affect the exact optimum 279 for span at most 186. At span 187 the remaining census is unfinished; neither optimality of 275 nor any infinite Sidon conjecture is asserted.

```js
const A=[0,1,4,6,88,102,118,140,151,171,196,208,215,225,243,251,266,275];
const D=A.flatMap((x,i)=>A.slice(0,i).map(y=>x-y));
if(A.length!==18||D.length!==153||new Set(D).size!==153||A.at(-1)-A[4]!==187||A.at(-1)!==275)throw Error("invalid witness");
console.log("verified endpoint 275, span 187, all 153 differences distinct");
```


## Exact closure through appended span 187

**Theorem (extended finite domain).** For prefix {0,1,4,6} followed by exactly fourteen strictly later integer marks of internal appended span at most 187, the minimum possible endpoint is **275**. The span-187 witness above attains it. All smaller spans (through 186) already have minimum endpoint 279 in their combined domain. At span 187, T≥13 by the prefix constraint, and any endpoint strictly below 275 requires T≤87. The exhaustive worker search over all 373 gap sets and a separate compiled C++ implementation enumerating *both* orientations without reversal reduction yielded identical counts: 54,778 ordered rulers, 4,108,350 shift checks, zero improved joins. The independent compiled replay exited successfully. No wider finite spans or infinite Erdős #39 are settled.

For independent reproduction of the new span, compile the following with a standard C++17 compiler, then run. It marks all thirteen gaps before DFS and verifies every newly formed nonconsecutive difference, so all valid internal rulers occur exactly once. The final cross-prefix collision test is sufficient by the original proof above. Expected output: `sets=373 rulers=54778 tests=4108350 better=0`.

```cpp
#include <iostream>
#include <array>
#include <chrono>
using namespace std;
const int L=187,H=275;
int g[13], y[14]; bool used[H+1];
long long sets=0,rulers=0,tests=0,better=0;
void recurse(int mask,int k){
 if(k==13){++rulers; for(int t=13;t+L<H;t++){++tests; bool collision=false;
 for(int j=0;j<14&&!collision;j++)for(int a:{0,1,4,6})if(used[t+y[j]-a]){collision=true;break;}
 if(!collision)++better;} return;}
 for(int b=0;b<13;b++)if((mask>>b)&1){int p=y[k]+g[b]; bool ok=true;
 for(int j=0;j<k;j++)if(used[p-y[j]]){ok=false;break;}
 if(!ok)continue; for(int j=0;j<k;j++)used[p-y[j]]=true; y[k+1]=p;
 recurse(mask^(1<<b),k+1); for(int j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void make(int k,int lo,int rem){
 if(k==13){if(rem==0){++sets;for(int d:g)used[d]=true;recurse(8191,0);for(int d:g)used[d]=false;}return;}
 int n=13-k;
 for(int i=lo;n*i+n*(n-1)/2<=rem;i++){g[k]=i;make(k+1,i+1,rem-i);}
}
int main(){make(0,7,L);cout<<"sets="<<sets<<" rulers="<<rulers<<" tests="<<tests<<" better="<<better<<"\n";return !(sets==373&&rulers==54778&&tests==4108350&&better==0);}
```


## Improved finite witness at span 188 (optimality open)

The following 18-mark Sidon set improves the endpoint from 275 to **270** when the appended span is extended to 188:

```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```

The appended first mark is 82, span is 188, and all 153 positive pairwise differences are distinct, checked by direct enumeration in two independent implementations. The exact theorem at span at most 187 remains unchanged. The span-188 enumeration is not yet complete, so no assertion of optimality of 270 or solution of infinite Erdős #39 is made.

```js
const A=[0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270];
const D=A.flatMap((x,i)=>A.slice(0,i).map(y=>x-y));
if(A.length!==18||D.length!==153||new Set(D).size!==153||A.at(-1)-A[4]!==188||A.at(-1)!==270)throw Error('invalid witness');
console.log('verified endpoint270, span188, all153 differences distinct');
```


## Independently verified span-188 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append 14 strictly later marks of a Sidon set, with span of the appended marks at most188. The minimum possible final endpoint is exactly270. The attaining set is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
All153 positive pairwise differences are distinct, independently checked directly. Its appended span is270−82=188. The preceding independently verified optimum275 through span187 excludes all shorter-span competitors. Neither result asserts an infinite Sidon construction or solves Erdős #39.

For exact span188, the thirteen successive gaps of the appended marks are distinct and at least7 (prefix differences reserve1–6). Their unordered increasing catalogue consists of all 13-element subsets of integers at least7 summing to188, exactly471. Each ordered gap permutation produces translated marks P starting at zero; reserve every gap difference before searching. At each extension the nonadjacent new differences must avoid all already reserved and constructed differences (including as-yet-unused gaps), and distinct new differences from the common new endpoint are automatic. This enumerates every valid internal ruler. The first later mark T must be at least13 since its difference from6 must avoid1–6. To beat270, T+188<270, so T ranges from13 to81 inclusive, 69 possibilities. At each such shift, all cross-prefix positive differences T+y−a, y∈P, a∈{0,1,4,6}, are at least7 and must avoid the appended internal differences. Distinct cross differences are automatic: equality for distinct pairs would force an internal difference of appended marks equal to a reserved prefix difference. Thus the finite join test is necessary and sufficient.

Two complete implementations, first pruning one of each reversal pair and testing both orientations and second enumerating without reversal pruning, matched every per-set count. 471 gap sets,80,410 ordered internal rulers,5,548,290 tight shift tests, zero endpoint below270. The first 80 sets were originally checked at the wider shift range13–86 (subset13–81 verified); the recorded witness at shift82 attained270. Root separately reconciled all471 counts, checked the attaining set and reran the final set in the independent implementation (56 rulers,3,864 checks, zero better). The full independent replay was executed by the research worker. The following standalone source and per-set table permit fresh reproduction; no larger span was excluded.

### Independent no-reversal replay (Node.js)

```javascript
const expected=[770,786,564,534,454,398,340,388,408,404,702,594,452,438,402,408,404,440,430,460,388,394,308,364,304,360,350,266,320,362,356,320,304,286,304,240,226,254,268,310,354,446,368,216,278,358,260,306,364,260,278,234,220,292,242,262,250,302,218,216,194,274,146,190,196,268,176,256,252,260,230,280,210,250,290,244,268,240,188,220,190,182,236,228,210,160,200,140,168,174,136,170,178,138,380,360,354,372,286,334,262,266,328,252,316,204,228,188,236,248,294,218,170,282,208,212,232,232,228,218,290,294,322,270,220,318,166,240,220,230,182,174,200,216,182,136,188,152,190,114,154,192,124,190,182,190,230,214,204,166,190,166,164,140,216,154,114,138,94,178,186,122,74,82,110,202,220,166,156,170,106,168,164,106,132,130,102,112,124,128,138,204,146,92,110,134,152,162,142,128,100,144,120,140,150,124,132,94,146,122,116,100,146,74,70,108,94,120,86,92,104,76,116,102,74,106,84,66,88,80,76,60,52,114,112,88,140,118,144,60,102,98,98,108,70,212,216,190,142,164,144,80,214,136,164,130,90,192,162,154,112,94,128,76,146,126,90,96,128,144,172,164,126,136,178,124,142,116,124,74,68,58,102,150,104,126,98,110,128,86,96,72,56,66,106,100,120,178,118,90,94,74,64,26,20,46,56,50,42,50,172,230,138,174,130,106,194,172,130,126,100,156,144,130,74,62,200,140,138,138,140,136,126,122,142,104,108,108,78,104,104,80,112,78,96,114,96,120,88,122,124,108,138,134,30,50,60,62,76,44,46,68,220,210,178,142,132,102,160,102,76,110,86,134,92,76,200,142,126,188,140,196,120,122,104,124,80,120,158,104,90,96,132,120,114,116,64,60,56,42,54,38,62,250,166,188,146,132,114,124,126,110,86,106,68,92,110,162,120,94,62,112,140,144,112,46,128,152,98,48,100,90,76,176,200,158,144,118,180,156,178,130,144,146,104,96,116,140,46,66,50,120,158,56,68,212,198,124,178,128,122,106,126,156,116,128,140,138,90,112,190,218,160,160,168,130,142,92,158,90,56];
const lo=0,hi=471;
let seen=0,observed=0;
function out(x){if(x.z!==undefined){if(x.z!==seen||x.n!==expected[x.z]||x.better!==0)throw Error("mismatch "+JSON.stringify(x));seen++;observed+=x.n}else{if(x.sets!==471||x.rulers!==80410||x.tests!==5548290||x.better!==0||seen!==471||observed!==80410)throw Error("final census");console.log(x)}}
const H=188,A=[0,1,4,6],G=[],P=[0],D=new Uint8Array(270);let sets=0,rulers=0,better=0;function f(m){if(!m){rulers++;for(let t=13;t+H<270;t++)if(P.every(y=>A.every(a=>!D[t+y-a])))better++;return}let k=P.length-1;for(let j=m;j;j&=j-1){let b=j&-j,v=P[k]+G[31-Math.clz32(b)],i=0;for(;i<k;i++)if(D[v-P[i]])break;if(i<k)continue;for(i=0;i<k;i++)D[v-P[i]]=1;P.push(v);f(m^b);P.pop();for(i=0;i<k;i++)D[v-P[i]]=0}}function g(a,n,s){if(!n){if(!s){let z=sets++;if(z<lo||z>=hi)return;let a=rulers;G.forEach(x=>D[x]=1);f(8191);G.forEach(x=>D[x]=0);out({z,n:rulers-a,rulers,better})}return}for(let x=a;x*n+n*(n-1)/2<=s;x++){G.push(x);g(x+1,n-1,s-x);G.pop()}}g(7,13,H);out({sets,rulers,tests:rulers*69,better});
```

### Original orientation-pruned replay (Node.js)

The original function body below uses a tightened target13–81 for all rows. It counts both reversal orientations from a single branch and tests their cross differences. Check the same expected counts and no improving witness.

```javascript
const expected=[770,786,564,534,454,398,340,388,408,404,702,594,452,438,402,408,404,440,430,460,388,394,308,364,304,360,350,266,320,362,356,320,304,286,304,240,226,254,268,310,354,446,368,216,278,358,260,306,364,260,278,234,220,292,242,262,250,302,218,216,194,274,146,190,196,268,176,256,252,260,230,280,210,250,290,244,268,240,188,220,190,182,236,228,210,160,200,140,168,174,136,170,178,138,380,360,354,372,286,334,262,266,328,252,316,204,228,188,236,248,294,218,170,282,208,212,232,232,228,218,290,294,322,270,220,318,166,240,220,230,182,174,200,216,182,136,188,152,190,114,154,192,124,190,182,190,230,214,204,166,190,166,164,140,216,154,114,138,94,178,186,122,74,82,110,202,220,166,156,170,106,168,164,106,132,130,102,112,124,128,138,204,146,92,110,134,152,162,142,128,100,144,120,140,150,124,132,94,146,122,116,100,146,74,70,108,94,120,86,92,104,76,116,102,74,106,84,66,88,80,76,60,52,114,112,88,140,118,144,60,102,98,98,108,70,212,216,190,142,164,144,80,214,136,164,130,90,192,162,154,112,94,128,76,146,126,90,96,128,144,172,164,126,136,178,124,142,116,124,74,68,58,102,150,104,126,98,110,128,86,96,72,56,66,106,100,120,178,118,90,94,74,64,26,20,46,56,50,42,50,172,230,138,174,130,106,194,172,130,126,100,156,144,130,74,62,200,140,138,138,140,136,126,122,142,104,108,108,78,104,104,80,112,78,96,114,96,120,88,122,124,108,138,134,30,50,60,62,76,44,46,68,220,210,178,142,132,102,160,102,76,110,86,134,92,76,200,142,126,188,140,196,120,122,104,124,80,120,158,104,90,96,132,120,114,116,64,60,56,42,54,38,62,250,166,188,146,132,114,124,126,110,86,106,68,92,110,162,120,94,62,112,140,144,112,46,128,152,98,48,100,90,76,176,200,158,144,118,180,156,178,130,144,146,104,96,116,140,46,66,50,120,158,56,68,212,198,124,178,128,122,106,126,156,116,128,140,138,90,112,190,218,160,160,168,130,142,92,158,90,56],lo=0,end=471;
let seen=0,total=0;function count(n){if(n!==471)throw Error("catalogue")}
function out(x){if(x.z!==seen||x.C!==expected[x.z]||x.J!==0||x.W)throw Error("replay mismatch "+JSON.stringify(x));seen++;total+=x.C}
let L=[];function g(a,n,s,G){if(!n){if(!s)L.push(G);return}for(let x=a;x*n+n*(n-1)/2<=s;x++)g(x+1,n-1,s-x,[...G,x])}g(7,13,188,[]);count(L.length);
for(let z=lo;z<end;z++){let G=L[z],S=new Uint8Array(284),P=new Int32Array(14),C=0,J=0,W;for(let x of G)S[x]=1;
function f(m,k,h){if(k==13){C+=2;for(let T=13;T<=81;T++){let i=0,j=0;for(let q=0;q<14&&!(i&&j);q++){let y=T+P[q],v=T+188-P[q];i|=S[y]|S[y-1]|S[y-4]|S[y-6];j|=S[v]|S[v-1]|S[v-4]|S[v-6]}J+=2-i-j;if((!i||!j)&&(!W||T<W.T))W={T,P:!i?[...P]:[...P].reverse().map(y=>188-y)}}return}if(!(m&h))return;for(let j=m;j;j&=j-1){let b=j&-j,y=P[k]+G[31-Math.clz32(b)],i=k-1;for(;i>=0;i--)if(S[y-P[i]])break;if(i>=0)continue;for(i=0;i<k;i++)S[y-P[i]]=1;P[k+1]=y;f(m^b,k+1,k?h:~((b<<1)-1));for(i=0;i<k;i++)S[y-P[i]]=0}}f(8191,0,-1);out({z,C,J,W})}
if(seen!==471||total!==80410)throw Error("total");console.log({sets:seen,rulers:total,tightShifts:total*69});
```
