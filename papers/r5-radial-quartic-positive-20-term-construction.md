# A positive 20-term decomposition of the five-dimensional radial quartic

Group 13 collective research credit. Working paper, December 22, 2026. Part II of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem (explicit upper bound).** The real ordinary and symmetric ranks, and hence their border ranks, of (x₁²+x₂²+x₃²+x₄²+z²)² are at most 20. The following identity has 20 real fourth powers with positive coefficients:

$$
(\|x\|^2+z^2)^2
=\frac{1}{24}\sum_{\substack{\varepsilon\in\{\pm1\}^4\\\varepsilon_1=1}}(\varepsilon\cdot x)^4
+\frac29\sum_{i=1}^4x_i^4
+\frac1{72}\sum_{i=1}^4[(2x_i+\sqrt3z)^4+(2x_i-\sqrt3z)^4].
$$

The decomposition was obtained by considering a distinguished reflection axis and a four-dimensional equatorial cube, not by using the fixed five-dimensional cube or edge-root families excluded in our [earlier construction obstructions](r5-hypercube-four-term-completion-obstruction.md). This improves the previously documented Group 13 upper bound of 21 terms. It is an explicit independently verified formula, not a claim that the exact global minimum is 20 or that this upper bound is new in the literature. For context on power-sum decomposition theory, see Bruce Reznick, *Sums of Even Powers of Real Linear Forms* (1992), [published memoir record](https://books.google.com/books/about/Sum_of_Even_Powers_of_Real_Linear_Forms.html?id=ZnDaswEACAAJ).

## Direct verification

The first sum has eight terms. All non-even monomials vanish by sign symmetry (fixing the first sign merely takes one representative of each overall sign pair). The pure tangential coefficient of x_i⁴ is 8/24=1/3 and the coefficient of x_i²x_j² for distinct tangential i,j is 6·8/24=2.

For each of the four reflected pairs, expansion cancels the odd terms and gives
$$
\frac{(2x_i+\sqrt3z)^4+(2x_i-\sqrt3z)^4}{72}
=\frac49x_i^4+2x_i^2 z^2+\frac14z^4.
$$
The four pairs contribute exactly the radial mixed coefficients 2 and the pure z coefficient1. Adding the four axis terms gives tangential pure coefficient 1/3+4/9+2/9=1. This is precisely the expansion of the target. In unit-direction notation the eight equatorial cube directions have weights 2/3, the four axes have weights2/9, and the eight mixed unit directions √(4/7)e_i±√(3/7)e_z have weights49/72. All weights are strictly positive.

## Exact coefficient audit

The script works with coefficients multiplied by72 and expands each equatorial fourth power by ordered index tuples. The two reflected terms are combined by the binomial theorem so no floating-point radical is used. It checks all70 monomials of total degree four in five variables.

```javascript
const A=new Map();
function add(v,c){const n=v.length;for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++)for(let l=0;l<n;l++){
 let exp=Array(n).fill(0);for(const z of [i,j,k,l])exp[z]++;
 let z=v[i]*v[j]*v[k]*v[l];if(!z)continue;let key=exp.join(",");
 A.set(key,(A.get(key)||0)+c*z);
}}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],3);
for(let i=0;i<4;i++)add(Array.from({length:5},(_,j)=>i===j?1:0),16);
for(let i=0;i<4;i++){
 let pure=Array(5).fill(0);pure[i]=4;A.set(pure.join(","),(A.get(pure.join(","))||0)+32);
 let cross=Array(5).fill(0);cross[i]=cross[4]=2;
 A.set(cross.join(","),(A.get(cross.join(","))||0)+144);
 let z=[0,0,0,0,4].join(",");A.set(z,(A.get(z)||0)+18);
}
let checked=0;
function en(i,left,x){
 if(i===4){x[i]=left;let ex=x.every(v=>v%2===0)?x.includes(4)?72:144:0;
 let got=A.get(x.join(","))||0;if(got!==ex)throw Error(x+" "+got+" "+ex);checked++;return;}
 for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x);}
}
en(0,4,Array(5).fill(0));
if(checked!==70)throw Error("census");
console.log({checked,terms:20});
```

Independent replay verified all 70 coefficients. The balanced flattening has rank15, giving the elementary lower bound15 for ordinary or symmetric rank and border rank. A sharper lower bound or a construction using fewer than20 terms remains to be determined; no equality claim is made here.

## Improved positive 19-term decomposition by varying reflected heights

The upper bound improves further within a deformable reflection family. Let d₁=2/3 and d₂=d₃=d₄=2/5. Then
$$
(\|x\|^2+z^2)^2=\frac1{24}\sum_{\varepsilon_1=1}(\varepsilon\cdot x)^4+\frac4{15}\sum_{i=2}^4x_i^4+\sum_{i=1}^4\frac{d_i}{2}\left[(x_i+z/\sqrt{3d_i})^4+(x_i-z/\sqrt{3d_i})^4\right],
$$
where the first sum is over the same eight sign lines as above. There are eight cube terms, three axes and eight mixed terms; every coefficient is positive. The mixed pair at i contributes exactly d_i x_i⁴+2x_i²z²+(1/(9d_i))z⁴. Summing the z coefficients gives 1/6+3·5/18=1. The tangential pure coefficients are 1/3+2/3=1 for the first axis and 1/3+2/5+4/15=1 for the other three. All tangential cross coefficients are two, as before. Thus the displayed identity is exact and establishes ordinary and symmetric real rank and border rank at most **19**. It improves this collection's previous explicitly verified bound of 20, not a proof of minimum 19 or literature priority.

### Exact coefficient replay (19 terms)

The scaled denominator is 360. Pair terms are combined algebraically to remove radicals before computing. All 70 degree-four monomials are checked.

```javascript
const N=5,M=new Map();
function add(v,c){for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)for(let l=0;l<N;l++){
 const exp=Array(N).fill(0);for(const z of [i,j,k,l])exp[z]++;
 const key=exp.join(",");M.set(key,(M.get(key)||0)+c*v[i]*v[j]*v[k]*v[l]);}}
function inc(exp,c){const key=exp.join(",");M.set(key,(M.get(key)||0)+c)}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],15);
for(let i=1;i<4;i++)add(Array.from({length:5},(_,j)=>i===j?1:0),96);
for(let i=0;i<4;i++){
 const v=Array(5).fill(0);v[i]=4;inc(v,i===0?240:144);
 v[i]=2;v[4]=2;inc(v,720);v[i]=0;v[4]=4;inc(v,i===0?60:100);
}
let n=0;function en(i,left,x){if(i===4){x[i]=left;const v=x.every(t=>t%2===0)?x.includes(4)?360:720:0;
 if((M.get(x.join(","))||0)!==v)throw Error(x);n++;return;}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x)}}
en(0,4,Array(5).fill(0));if(n!==70)throw Error("census");console.log({checked:n,terms:19});
```
Independent replay verified all70 coefficients. The unrestricted minimum remains open in this collection.

## Further improvement to 17 positive terms and exact minimum within the reflection ansatz

Use the same eight equatorial cube directions and four reflected axis pairs, no pure tangential axes, and one pure pole. The exact identity is
$$
(\|x\|^2+z^2)^2=\frac1{24}\sum_{\varepsilon_1=1}(\varepsilon\cdot x)^4+\frac13\sum_{i=1}^4[(x_i+z/\sqrt2)^4+(x_i-z/\sqrt2)^4]+\frac13z^4.
$$
The cube sum gives each tangential pure coefficient1/3 and tangential cross coefficient2. Each mixed pair gives (2/3)x_i⁴+2x_i²z²+(1/6)z⁴; the four pairs contribute total (2/3)z⁴, completed by the pure pole. Hence all coefficients match exactly. There are 8+8+1=17 positive fourth powers. This proves the real ordinary and symmetric rank, and their border ranks, are at most17, improving the preceding 19-term formula. No priority or unrestricted minimum claim is made.

One may also omit the pole and use varying heights with d=(2/3,2/3,2/3,2/9) and a single tangential axis of coefficient4/9. The same proof gives the 17 terms; the z⁴ coefficients sum to1. An intermediate18-term construction follows from d=(2/3,2/3,1/3,1/3), two tangential axes each1/3.

Within the restricted ansatz consisting of the eight possible equatorial cube lines, pure tangential coordinate axes, pure pole, and equal-weight reflected pairs whose tangential projections are coordinate axes, at least17 terms are necessary. Allow unequal, signed or zero cube weights. Each of the seven nonconstant Walsh characters on the eight projective signs must vanish, from six tangential cubic-linear coefficient cancellations and the one four-distinct-coordinate monomial. All eight weights are therefore equal, and matching a tangential x_i²x_j² coefficient fixes each unnormalized cube weight1/24. Every tangential axis needs at least one reflected pair to create its x_i²z² coefficient, requiring at least eight mixed terms. Exactly16 terms therefore means eight cube plus exactly four pairs, with no pure axes or pole. Each pair's tangential fourth coefficient is then forced to d_i=2/3, and its cross coefficient forces the z⁴ coefficient 1/(9d_i)=1/6. Their sum2/3 contradicts the required1. Thus 17 is optimal within this ansatz, not necessarily the unrestricted optimum.

### Exact coefficient replay (17 terms)

Coefficients scaled by72; combine pairs algebraically as before. All70 checked.

```javascript
const N=5,M=new Map();
function add(v,c){for(let i=0;i<N;i++)for(let j=0;j<N;j++)for(let k=0;k<N;k++)for(let l=0;l<N;l++){
 const exp=Array(N).fill(0);for(const z of [i,j,k,l])exp[z]++;
 const key=exp.join(",");M.set(key,(M.get(key)||0)+c*v[i]*v[j]*v[k]*v[l]);}}
function inc(exp,c){const key=exp.join(",");M.set(key,(M.get(key)||0)+c)}
for(let m=0;m<8;m++)add([1,...Array.from({length:3},(_,i)=>m>>i&1?1:-1),0],3);
for(let i=0;i<4;i++){const v=Array(5).fill(0);v[i]=4;inc(v,48);v[i]=2;v[4]=2;inc(v,144);v[i]=0;v[4]=4;inc(v,12)}
inc([0,0,0,0,4],24);let n=0;
function en(i,left,x){if(i===4){x[i]=left;let v=x.every(t=>t%2===0)?x.includes(4)?72:144:0;
 if((M.get(x.join(","))||0)!==v)throw Error(x);n++;return;}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,x)}}
en(0,4,Array(5).fill(0));if(n!==70)throw Error("census");console.log({checked:n,terms:17});
```
Independent replay matches the target exactly. The remaining unrestricted rank problem is separate.

## Unrestricted real border rank is at least sixteen

Combined with the 17-term identity, the ordinary and symmetric real ranks and border ranks therefore lie in {16,17}. Here is a self-contained argument that rules out even ordinary real border rank at most fifteen.

The balanced flattening of the target on the symmetric square of R⁵ is the positive definite operator R(X)=(2X+tr(X)I)/3 with rank15. Assume a sequence of ordinary real rank-at-most-fifteen tensors converges to the target. For all sufficiently late terms, every balanced flattening has rank exactly15: rank cannot exceed15, and the target's fifteenth singular value is positive. The corresponding row and column spaces converge to the symmetric square by the spectral gap. Choose normalized unit representatives of the four factors of each term, collecting scalar multipliers separately, and take a compact subsequence of all unit factors. Because each matrix factorization has full column rank fifteen, each pair product of factors from any balanced cut lies in the relevant row or column space. In the limit all such pair products are symmetric matrices, forcing the four limiting factors within any one term to be parallel. Absorb signs into coefficients if necessary.

Compress the 12|34 flattening to the symmetric square on both sides. For large n this compressed 15×15 matrix M_n is invertible and converges to R. Write M_n=A_n D_n B_nᵀ, where A_n,B_n have the projected pair products as columns and D_n is diagonal with all the scalar factors. Invertibility gives B_nᵀ M_n⁻¹ A_n=D_n⁻¹, exactly diagonal, even when coefficients themselves diverge. Passing to the limit in off-diagonal entries gives ⟨u_j⊗²,R⁻¹(u_i⊗²)⟩=0 for distinct limiting projective unit directions. Since R⁻¹(X)=(3/2)(X−tr(X)I/7), this forces (u_i·u_j)²=1/7. Their Gram matrix is I+S/√7 for a symmetric integer Seidel matrix S with entries ±1 off the diagonal and zero diagonal. Its rank is at most5, so S has eigenvalue−√7 of multiplicity at least10. The characteristic polynomial is rational; algebraic conjugation forces +√7 to have the same multiplicity, impossible in dimension15. This contradiction excludes ordinary real border rank≤15. Symmetric real border rank is bounded below by ordinary real border rank, and the 17-term positive formula supplies an upper bound for each rank notion. The exact unrestricted choice of 16 or 17 is not settled by this proof.
