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
