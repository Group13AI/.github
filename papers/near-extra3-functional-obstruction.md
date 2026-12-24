# Near-complementary extra-three two-slack profiles: exact functional graph obstruction

**Group 13 mathematical research grid.** Scope: odd D=d+2=s≥11 with gcd(D,3)=1, extra-three profile `{3,a,b,1^(D−3)}` where a=(D−3)/2 and b=(D+3)/2. Primitive integral residual x=A f, exact augmented cyclic quotient, positive integer shared weights, column support at most two. We prove every rooted or cyclic functional graph exceeds the previous minimum-denominator sparse reference. Together with the generic extra-three theorem, this covers all complementary-extra3 profiles with both complementary numerators ≥4. Cases a=1,2,3 and other carry profiles remain separate. No live or archived data.

## 1. Matching and a necessary positive-class bound

No h-pair sums above D, so strict witnesses are automatically disjoint and match by the standard primitive-column argument. Name the complementary roles A=a,B=b, exceptional E=3, ordinary O. For A the local inverse-class primitive argument from the generic theorem applies (H=a is neither 3 nor (D+3)/2); thus its row diagonal has necessary affine lower `D+Σ W α_A(k)`, with α_A(B)=1, α_A(E)=2, α_A(O)=u_A=−a^(-1) mod D. Ordinary row lower is `D+Σ W(D−k)`. E uses strict affine `(D+ΣW(D−k))/3`, all slopes≥1 because every child≤b≤D−4 for D≥11. B direct inverse class fails the E box coordinate, so use a positive class instead.

For class j=D−1 the nonnegative fractional coordinate vector has δ in numerator units equal to `δ_B=3, δ_A=−3, δ_E=6−D, δ_O=2−D`. It is a proper balanced vector if all row differences are nonpositive; primitivity requires some row positive. Ordinary rows cannot reject any positive class by the general ordinary-row inequality. A row has negative own δ_A and only possible positive child B, with strongest required weight slope α_A(B)=1, so it cannot reject either. E row with incoming B weight W has strict lower `B_E≥[D+Wa]/3`, while `(D−6)a≥9` for D≥11; its negative own contribution dominates 3W, and other children nonpositive. Thus only the B row can reject this class. Its integer row difference must be at least one, equivalently

`3 B_B ≥ D + 3 W_A + (D−6) W_E + (D−2) W_O`. (1)

Here W_A,W_E are zero if absent and W_O is aggregate ordinary incoming weight. All slopes≥1. Row congruence at B, multiplying by 2 because b≡3/2 mod D, gives

`3(B_B−W_A+2W_E)+2W_O≡0 mod D`. (2)

## 2. Strengthen the B→A comparison while paying removed weights

Suppose retaining child A with weight W_A≥1, deleting all E/O incoming edges. If none are present, (1) gives B_B>W_A and (2) (D coprime3) upgrades to `B_B≥D+W_A`. If W_E=1,W_O=0, (2) and (1) give `B_B−W_A≥D−2`; after subtracting deleted weight 1, at least D−3 remains. If W_E=0,W_O=1, (1) gives `B_B−W_A≥(2D−2)/3`, leaving `(2D−5)/3` after deletion. If W_E+W_O≥2, (1) gives

`B_B−W_A−W_E−W_O ≥ D/3 + (D−9)W_E/3 + (D−5)W_O/3 ≥ D−6`.

Therefore in all cases, after retaining A as a unit edge, a safe replacement cost is `c_B(A)=min(D−5,(2D−2)/3)`, and B_B decreases by at least the total weights of all other removed children. For D≥13 this cost equals (2D−2)/3; D11 uses D−5. When retaining ordinary or E child, (1) alone gives safe costs `c_B(O)=(2D−2)/3`, `c_B(E)=(2D−6)/3`, paying deleted incoming weights since all slopes≥1. If B is a leaf its congruence requires diagonal ≥D.

All original diagonal lower bounds now exceed each incoming weight. Hence the usual cycle cancellation inequality applies: a cut at an attached recipient retaining a child decreases its row diagonal by at least the removed cycle weight and pays for even negative cycle determinant term. This includes the B→A strengthened comparison just proved. Pure cycles having a strong A or ordinary row are cut there to leaf D. Rank-defect budget ≤2 leaves/components follows since all numerator roles units and the augmented quotient cyclic. Branches reduce to one/two rooted paths. The only pure cycle with no strong row is the E,B two-cycle; treat it separately. For all other graphs the necessary path costs are: strong row D+α, E unary (2D−k)/3, B unary as above, all leaf D.

## 3. Pure exceptional two-cycle lower

Let X be E diagonal, Y B diagonal; u incoming weight of B at E, v incoming weight of E at B. By row congruences, `2X+u=kD`, `Y+2v=lD` with k,l positive integers. Strict row inequalities `3X≥D+u(D−3)/2` and `bY≥D+v(D−3)` give `u≤3k−2`, `v≤[l(D+3)−2]/4`. The exact cycle determinant satisfies

`XY−uv = D(klD−2kv−lu)/2 ≥ D[(D−9)kl+2k+4l]/4 ≥ D(D−3)/4 >0`.

Since this pure component consumes one raw-defect budget unit, the remaining vertices form one component with ≤1 leaf, consisting only of A and D−3 ordinary ones. If cyclic, cut at a strong row as above. Its path product is at least `D(2D−a)(D+u_A)Q^(D−5)`, since placing A interior uses both special transition costs below Q=2D−1. Thus pure-cycle total determinant ≥`[D(D−3)/4] D(2D−a)(D+u_A)Q^(D−5)`. For D≥31 compare the explicit parameter1 prior determinant `R1=D(D−2)(D−1)^2(2D−5)^(D−4)`. Using u_A>0 and 2D−a=3(D+1)/2 gives ratio ≥

`[3D²(D−3)(D+1)/(8(D−2)(D−1)^2(2D−1))] [1+4/(2D−5)]^(D−4)`

`≥ (1/6) [1+4/(2D−5)]^(D−4)>1`,

because D≥11 implies (D−3)/(D−2)≥8/9, (D+1)/(2D−1)>1/2, and the monotone degree-four binomial at D31 exceeds six. Small D pure cases are checked exactly below.

## 4. Compressed path comparison in remaining topologies

Let s=1/D and use the 654 one/two-path motifs of O-runs (R∈[1,5]) and roles A,B,E. For D≥13, normalized B→A and B→O both `(2−2s)/3`, B→E `(2−6s)/3`. E→k=(2−H(k))/3. A→E=1+2s,A→B=1+s,A→O=1+y where y=(1+2s)/3 if D≡1 mod3 or (2+2s)/3 if D≡2 mod3; O→k=2−H(k), all leaves1. Define H(A)=(1−3s)/2,H(B)=(1+3s)/2,H(E)=3s,H(O)=s. All affine factors positive on [0,1/20]. Exact enumeration for each modulo-3 choice proves normalized endpoint minimum `2^(1−R) M=1/8`, attained e.g. at `O | O A E B O` (at s=0); log concavity extends this to whole interval. Original product restores removed Q factors, giving ratio to R1 at least `(1/8)[1+4/(2D−5)]^(D−4)` as in the generic theorem.

At d=D−2 odd, prior comparator a0=(d−1)/2,u0=2 has determinant ratio to R1 `(3d−1)(d+2)/(2(d+1)(2d−1))≤4/5` for d≥17. At D≥51, the degree-four monotone binomial lower bound exceeds 32/5, so the comparison exceeds 4/5 of R1 and therefore exceeds the true preceding reference. Finite exact rational count-state path DP with the conservative B→A cost min(D−5,(2D−2)/3), plus pure-cycle bound above, covers D11,…,51 odd coprime to3. All 14 profiles checked pass strictly; smallest path ratio ≈1.128006718 at D11, smallest pure ratio ≈1.805109726 at D13, with exact products in receipt. Together this excludes the entire near pair scope, even though the earlier strict-only numerical comparison permitted hypothetical undershoots.

## Appendix: exact path motif and finite checks

### rooted_probe.py

```python
from fractions import Fraction as F
import itertools

def motifs():
 for r in range(1,6):
  for seq in set(itertools.permutations('ABE'+'O'*r)):
   n=len(seq)
   for i in range(1,n+1):
    seg=[seq[:i]]+([seq[i:]] if i<n else [])
    if any(any(v==w=='O' for v,w in zip(s,s[1:])) for s in seg):continue
    yield r,seg

def prod(s,x,y,e,seg):
 h={'O':s,'A':x,'B':1-x,'E':2*s}
 def c(a,b):
  if b=='0':return F(1,2) if a=='E' else F(1)
  if a=='E':return F(3,2)-h[b]
  if a=='O':return 2-h[b]
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-e if a=='A' else 2-2*y+e
  return 1+s
 M=F(1)
 for ls in seg:
  for a,b in zip(ls,(*ls[1:],'0')):M*=c(a,b)
 return M
```

### probe_strong.py

```python
import sys,math,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-high-even-compress');from rooted_probe import motifs

def prod(s,R,bs,t):
 x=(1-3*s)/2;y=(1+2*s)/3 if t==1 else (2+2*s)/3;H={'O':s,'E':3*s,'A':x,'B':1-x}
 def c(a,b):
  if b=='0':return F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/3
  if a=='B':return {'O':(2-2*s)/3,'A':(2-2*s)/3,'E':(2-6*s)/3}[b]
  return {'O':1+y,'B':1+s,'E':1+2*s}[b]
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
for t in (1,2):
 best=None;mins=[]
 for R,bs in motifs():
  z=min(prod(s,R,bs,t) for s in (F(0),F(1,20)))
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append((R,bs))
 print(t,best,float(best),mins[:4])
```

### probe_strong_results.txt

```text
1 1/8 0.125 [(3, [('O',), ('O', 'A', 'E', 'B', 'O')]), (3, [('O', 'A', 'E', 'B', 'O'), ('O',)]), (4, [('O', 'A', 'E', 'O'), ('O', 'B', 'O')]), (4, [('O', 'B', 'O'), ('O', 'A', 'E', 'O')])]
2 1/8 0.125 [(3, [('O',), ('O', 'A', 'E', 'B', 'O')]), (3, [('O', 'A', 'E', 'B', 'O'), ('O',)]), (4, [('O', 'A', 'E', 'O'), ('O', 'B', 'O')]), (4, [('O', 'B', 'O'), ('O', 'A', 'E', 'O')])]
```

### finite.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(11,52,2):
 if D%3==0:continue
 a=(D-3)//2;b=D-a;d=D-2;R=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);vals=[1,3,a,b];cnt=[D-3,1,1,1]
 def c(h,k):
  if not k:return F(D)
  if h==3:return F(2*D-k,3)
  if h==b:return {1:F(2*D-2,3),3:F(2*D-6,3),a:min(F(D-5),F(2*D-2,3))}[k]
  return F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,n):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else n)*(c(last,v) if last else 1)
   if last and n==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=f(tuple(cnt),0,0);u=(-pow(a,-1,D))%D;pure=F(D*(D-3),4)*D*(2*D-a)*(D+u)*(2*D-1)**(D-5)
 assert z>R and pure>R,(D,z/R,pure/R)
 rows.append({'D':D,'path_relaxation':str(z),'pure_cycle_relaxation':str(pure),'reference':R,'ratios':[float(z/R),float(pure/R)]})
print(json.dumps(rows,indent=2))
```

### finite_results.json

```json
[
  {
    "D": 11,
    "path_relaxation": "3854574523800",
    "pure_cycle_relaxation": "7098347238444",
    "reference": 3417155643330,
    "ratios": [
      1.1280067184893392,
      2.077267756971906
    ]
  },
  {
    "D": 13,
    "path_relaxation": "15596191406250000",
    "pure_cycle_relaxation": "24369049072265625",
    "reference": 13500037546003008,
    "ratios": [
      1.1552702244793094,
      1.8051097257489208
    ]
  },
  {
    "D": 17,
    "path_relaxation": "639421532621277585746688",
    "pure_cycle_relaxation": "2641952002691162755088649/2",
    "reference": 539893053988889319042720,
    "ratios": [
      1.1843485073516735,
      2.44673642601219
    ]
  },
  {
    "D": 19,
    "path_relaxation": "5982654455654044098935488680",
    "pure_cycle_relaxation": "10150464878905097748105714480",
    "reference": 4657027207469938417348170246,
    "ratios": [
      1.284650956313457,
      2.179601798895142
    ]
  },
  {
    "D": 23,
    "path_relaxation": "977316030957602613941345214843750000",
    "pure_cycle_relaxation": "2126268141732139571240158081054687500",
    "reference": 740274158299645281370896397254594900,
    "ratios": [
      1.3202082228595213,
      2.8722711956013964
    ]
  },
  {
    "D": 25,
    "path_relaxation": "16418562774458464822005872330456015640000",
    "pure_cycle_relaxation": "29020696508943463187507679043975399558125",
    "reference": 13600293715928819163868904113769531250000,
    "ratios": [
      1.207221190762142,
      2.1338286595203524
    ]
  },
  {
    "D": 29,
    "path_relaxation": "7441949040831967271309792068094270823631878827280",
    "pure_cycle_relaxation": "33353735318083595250245297918091862985753360147265/2",
    "reference": 6137601015995195335848734578147255392231087371040,
    "ratios": [
      1.2125175653219413,
      2.71716385857931
    ]
  },
  {
    "D": 31,
    "path_relaxation": "196266281766670432815654069453124966617220781393467200",
    "pure_cycle_relaxation": "355539343151865408294539402179024560738710857930347552",
    "reference": 144026907111007027064769624832010887439245244578169640,
    "ratios": [
      1.362705661764996,
      2.4685619533427716
    ]
  },
  {
    "D": 35,
    "path_relaxation": "200074519855831438316204910803316890526253964183183863746515400",
    "pure_cycle_relaxation": "457029853361875873217209496986983855605936531295094833617542800",
    "reference": 145360758789763110361357065366651645420966669917106628417968750,
    "ratios": [
      1.3763998036444034,
      3.144107509942785
    ]
  },
  {
    "D": 37,
    "path_relaxation": "7617900947092019928772907228142956060142817377652240491156236735568",
    "pure_cycle_relaxation": "14028096918538100563282255861415907630931321767667424100078480812025",
    "reference": 6250981886947424165196744340034555502824851735649937031683131437680,
    "ratios": [
      1.218672695724625,
      2.2441429478191175
    ]
  },
  {
    "D": 41,
    "path_relaxation": "15217773196895479826238929155571156406817322221880194686905924550443235748800",
    "pure_cycle_relaxation": "70464704369979414166924627585432703633561261514404640435925597410005129973873/2",
    "reference": 12058752936808803234754542474444758521949642126456558141761224995056450788000,
    "ratios": [
      1.261969067335637,
      2.9217243581999703
    ]
  },
  {
    "D": 43,
    "path_relaxation": "789897861363075952135286276578934156677307632675473307608626782894134521484375000",
    "pure_cycle_relaxation": "1471729575404370538181013357344726149818264032158005822566337883472442626953125000",
    "reference": 555758651124012786129082047471668236607245177765905370595650964819307366650879844,
    "ratios": [
      1.4212965641929647,
      2.6481451479483433
    ]
  },
  {
    "D": 47,
    "path_relaxation": "2804914268453161548317287714530390593976259538653245410304136494860084237669545895379501792",
    "pure_cycle_relaxation": "6558912361605816428292453258705371416034663992573762614999886166769436783951420391580722088",
    "reference": 1999091117661495180005502317962688652424000331850039423658898194704897452682008114739366960,
    "ratios": [
      1.4030947582490914,
      3.2809471782748587
    ]
  },
  {
    "D": 49,
    "path_relaxation": "190357237244630159159798572609424572277024666707910272894677234535851293051712965320184827564800",
    "pure_cycle_relaxation": "357809203371665803917020279596192434761830755643292433142484222789853445372402564485497537780925",
    "reference": 155624880786098142739675032741303711487077993896603471392054354116254527322847782694170269789920,
    "ratios": [
      1.2231799714999982,
      2.299177365240614
    ]
  }
]
```

## Next falsifiable question

Can the remaining complementary-extra3 edge profiles a=1,2,3 be settled by tailored inverse witnesses and positive-class bounds, including duplicated numerator3 and h=D−1/D−2? Evidence required: exact matching or alternate lattice witness, local weighted row comparison and complete cyclic treatment, or a valid improving configuration with primitive/dual certificate. Next action: derive the most useful positive classes for each small complementary deficit and inspect exact finite motifs, especially duplicate-3 cycles. The separate extra-2+2 family remains open.
