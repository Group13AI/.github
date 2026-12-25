# practical all-slack quadratic envelope and exact low-slack rank comparison

**Group 13 mathematical research grid — separate refinement reviewed with root exact replay.** In the same primitive balanced integral residual, augmented cyclic quotient, positive dual, nonnegative integral relation atom model with at most two nonzeros per column, actual k≥8, D=d+k and s=d+2, top H=2D, the strict determinant comparison to R1=Dd(d+1)²(2d−1)^(d−2) holds whenever

D ≥ max(27k, 2(k+1)²).

Assuming the independently audited effective-slack lower-height extension, this also holds for every admissible H≤2D. This is weaker in growth than the universal linear envelopes at large k, but gives much more practical small-slack denominator thresholds than the huge uniform linear coefficient, and requires no exact harmonic feedback iteration. No unrestricted support, global optimality, smaller k or private target claim.

## 1. Exact carry classification for k8…63

At D≥12k the established unique large B=D−a unit, shifted I=(0,a), effective q=k−r (q=k at top), small excess a+q−1 and spill ≤q−G apply. If no small numerator multiple of a, all coprime residues of I must be in a spilling set. The tightened universal inside≤2spill bound implies φ(a)≤2q≤2k. Elementary φ(a)²≥a/2 yields a≤2(2k)²≤31,752 for k≤63. Exact sieve to31,752 and independent trial-factor totient formulas agree everywhere. For k=8,…,63, max possible a/k over φ(a)≤2k is 35/4=8.75. Thus D≥27k yields a≤D/3. The high-denominator inside≤spill bound now sharpens φ(a)≤q≤k. In the same exact sieve, max a/φ(a) over φ(a)≤k,k8…63 is 35/8.

High-D spill accounting gives total numerator sum over spilling h≤3q. Nonzero-map modular count (all coprime r nonzero if no multiple a) yields φ(a)≤6aq/D. Consequently D≤6q a/φ(a)≤(105/4)k=26.25k, contradiction D≥27k. Thus the symbolic carry classification (complementary pair or one nontrivial multiple of a) holds at D≥27k in the stated finite k range, every effective q≤k. No carry realization beyond this statement.

## 2. The same classification for k≥64

For no-multiple profiles universally a<24k from the positive-association bound. Sharper general spill total≤4q and modular contribution count imply φ(a)≤8aq/D, hence D≤8k a/φ(a)≤8k(1+log₂a)≤8k(1+log₂24k). At k≥64, 1+log₂(24k)<k/4: if 2^n≤k<2^(n+1), n≥6, then 1+log₂(24k)<n+7<2^(n−2)≤k/4 (base n6 and doubling induction). Therefore D<2k², contradiction to D≥2(k+1)². This gives symbolic classification for all larger k at the asserted envelope.

## 3. Weighted row bounds and product

For all classified profiles D≥2(k+1)² guarantees exact inverse safety in the noncomplementary multiple case and in small complementary a≤max extra; signed B inverse, strict matching, weak-to-B subunit compensated on next edge, and paid graph cuts as proved earlier. Generic complementary safe inverse uses two strong complement roles; generic inverse failure at extra m uses the explicit j=1−α positive class of the universal near-inverse theorem, marking H at intercept D/m and keeping opposite K safe. Those proofs require only max extra≤k+1 and D≥2(k+1)²; effective lower-height q≤k reduces numerator/group sums, not actual support or denominator comparison. See the separated proposed all-height proof for precise dependence.

Complementary scales: Pextra≤2^q, small complement factor aPextra or generic near marked mPextra≤m²2^(q−m+1)≤(9/4)2^q, as previously proved. Parametric noncomplementary multiple h0=ja≥2a gives Psmall≤h0·2^(a+q−h0)≤2^q. There B is signed-inverse strong rather than the marked j2 row, so no extra a factor. Group and paid-cut products therefore give determinant ratio lower ≥

[(2D)/(2(D−k)−1)]^(D−k−2) / (P_eff·2^b).

Here actual k determines d=D−k and exponent, while effective q controls budgets and products. For complementary use P_eff≤(9/4)2^k, for parametric P_eff≤2^k.

## 4. Exact finite rank and comparison for k8…63

For k≤15 independently enumerate all extra partitions for q≤k, and all parametric no-a partitions of a+q−1 with at least one multiple of a, using forward partitions and independent multiplicity recursion. 683 complementary and932 parametric partition lists (q1…15), both exact agreement. Max lcm at each q included in receipt. At each Dmin=max(27k,2(k+1)²), Dmin exceeds all contributing lcm for q≤k (in complementary case ignore the two unit roles; in parametric B also unit). Thus D cannot divide the lcm of any actual nonunit roles, some full prime power divides none, hence rank b=2.

For k≥16, Dmin>420=lcm(1,…,7); some full prime-power divisor≥8, every exceptional extra consumes≥7 units. Complementary b≤2+floor(k/7). Parametric selected h0=ja≥2a charges one exception, remaining small excess≤q−a≤k, so b≤3+floor(k/7).

For each k8…63 evaluate both exact ratio bounds at Dmin with these b values. All 56 pass, smallest 1.6953581033773815 at k8,D216 (exact fraction in log). Covers greater D because for fixed k, d=D−k and x=d−2>0, f(D)=(1+(2k+1)/(2x+3))^x increases: derivative of log f is log(1+u)−[2x/(2x+3)]u/(1+u)>0 since log(1+u)>u/(1+u) for u>0. Rank bound remains valid for greater D. No extrapolation from floating-point data: exact rational comparison at each Dmin.

## 5. k≥64 scalar bound

At D≥2(k+1)²≥50k, full prime power≥9. Complementary b≤2+floor(k/8), parametric b≤3+floor(k/8), P_eff as above. The established exact degree-two binomial block bound gives (1+δ)^(D−k−2)>(12/5)^k. Complementary ratio >(12/5)^k/[9·2^(9k/8)] and parametric >(12/5)^k/2^(9k/8+3), both strict at k64 by exact powers and monotone thereafter. This completes proposed all k≥8 envelope.

## 6. Exact receipts and limitations

Two independent totient algorithms agree on31,752 integers, finite maxima 35/4 and35/8 exact. Partition and multiplicity catalog agreement on683 complementary and932 parametric lists. Every exact low-slack determinant comparison passes; per-case hash binds exact fractions, and minimum fraction printed. No actual relation-atom realization is claimed. This proof is top-height standalone; the effective-slack proof was checked separately; see linked manuscript.

### replay.py

SHA-256: `3d16540f4901b223ed82b2864fd18cd083a5a91fc52f1b7852118cf1ed023dd2`

```python
import math,json,hashlib,sys
from fractions import Fraction as F
from functools import lru_cache
sys.set_int_max_str_digits(0)
N=2*(2*63)**2;phi=list(range(N+1))
for p in range(2,N+1):
 if phi[p]==p:
  for n in range(p,N+1,p):phi[n]-=phi[n]//p
def phi2(n):
 if n==1:return 1
 r=n;q=n;p=2
 while p*p<=q:
  if q%p==0:
   r=r//p*(p-1)
   while q%p==0:q//=p
  p+=1
 if q>1:r=r//q*(q-1)
 return r
assert all(phi[n]==phi2(n) for n in range(1,N+1))
At=[];Rt=[]
for k in range(8,64):
 a=max(n for n in range(1,N+1) if phi[n]<=2*k)
 R,w=max((F(n,phi[n]),n) for n in range(1,N+1) if phi[n]<=k)
 At.append((F(a,k),k,a));Rt.append((R,k,w))
assert max(At)[0]==F(35,4) and max(Rt)[0]==F(35,8)
@lru_cache(None)
def parts(n,lo=1):
 if n==0:return ((),)
 return tuple((j,)+p for j in range(lo,n+1) for p in parts(n-j,j))
def multis(n):
 E=[]
 def dfs(j,rem,h):
  if rem==0:E.append(h);return
  if j>rem:return
  for z in range(rem//j+1):dfs(j+1,rem-z*j,h+(j,)*z)
 dfs(1,n,());return E
Lcomp=[];Lparam=[];Scomp=0;Sparam=0
for q in range(1,16):
 X=[tuple(j+1 for j in p) for p in parts(q)]
 Y=[tuple(j+1 for j in p) for p in multis(q)];assert set(X)==set(Y)
 Scomp+=len(X);Lcomp.append(max(math.lcm(*e) for e in X))
 Z=[];W=[]
 for a in range(2,q+1):
  for p in parts(a+q-1):
   e=tuple(j+1 for j in p)
   if a not in e and any(h%a==0 for h in e):Z.append((a,e))
  for p in multis(a+q-1):
   e=tuple(j+1 for j in p)
   if a not in e and any(h%a==0 for h in e):W.append((a,e))
 assert set(Z)==set(W)
 Sparam+=len(Z);Lparam.append(max((math.lcm(*e) for a,e in Z),default=1))
rows=[];mini=None
for k in range(8,64):
 D=max(27*k,2*(k+1)**2);d=D-k
 if k<=15:
  assert D>max(Lcomp[:k]+Lparam[:k]);bc=bp=2
 else:
  assert D>math.lcm(*range(1,8));bc=2+k//7;bp=3+k//7
 v=F(2*D,2*d-1)**(d-2)
 Rc=v/(F(9,4)*2**(k+bc));Rp=v/2**(k+bp)
 assert min(Rc,Rp)>1
 record=(min(Rc,Rp),k,D,bc,bp)
 if mini is None or record<mini:mini=record
 rows.append(dict(k=k,D=D,bc=bc,bp=bp,Rc=float(Rc),Rp=float(Rp),exact_hash=hashlib.sha256((str(Rc)+'|'+str(Rp)).encode()).hexdigest()))
assert F(12,5)**(8*64)>9**8*2**(9*64) and F(12,5)**8>2**9
assert F(12,5)**(8*64)>2**(9*64+24)
print(json.dumps(dict(totient_N=N,max_a_over_k=str(max(At)[0]),max_a_k=max(At)[1:],max_a_over_phi=str(max(Rt)[0]),max_ratio_k=max(Rt)[1:],comp_partition_checks=Scomp,param_partition_checks=Sparam,Lcomp=Lcomp,Lparam=Lparam,minimum=dict(ratio=str(mini[0]),k=mini[1],D=mini[2],decimal=float(mini[0])),rows=rows),indent=2))

```

### replay_log.json

SHA-256: `60049871e1bcc3a1a7dcbbd1214dfcc9d95c9ca66e5e124a0deebe29de1d1137`

```json
{
  "totient_N": 31752,
  "max_a_over_k": "35/4",
  "max_a_k": [
    48,
    420
  ],
  "max_a_over_phi": "35/8",
  "max_ratio_k": [
    63,
    210
  ],
  "comp_partition_checks": 683,
  "param_partition_checks": 932,
  "Lcomp": [
    2,
    3,
    6,
    6,
    12,
    15,
    30,
    30,
    60,
    60,
    84,
    105,
    210,
    210,
    420
  ],
  "Lparam": [
    1,
    4,
    6,
    12,
    10,
    24,
    30,
    60,
    42,
    120,
    120,
    168,
    210,
    420,
    280
  ],
  "minimum": {
    "ratio": "352508317834805729379262278577440243844396720624082356448260688736126514305218707642028823802479335952354879894653119278560189568385872353278393137686881935282775329494813802224316404722672532543789778512663433716703168792415791263790120417696014844581954702794153299982500078576980011401396144789991807662168896557927557935449388434654934055329011666726191458062320117686858003139109249009930947522878943951148974203080840665206549936950514366665091490439006065193642550431782227018455280346231692472747533444919390398989456262008412307456/207925580520458606987242276913841686099296262304533200815041123933373373023910462209091265841649397874566870878478110612517296821922615199345325360405918143022316408643928495709513015257637048966432300032182870813261061175886748600293989217653996975662306616719896211858470220169431200796927944994628653901305657343170987905976991986523512689205791318343459972290853057711317700940626559881272037496894376058210249534638923415945682083467367138291719313386512719989377134772607685857941853328802726298685232819707380258478224277496337890625",
    "k": 8,
    "D": 216,
    "decimal": 1.6953581033773815
  },
  "rows": [
    {
      "k": 8,
      "D": 216,
      "bc": 2,
      "bp": 2,
      "Rc": 1.6953581033773815,
      "Rp": 3.8145557325991084,
      "exact_hash": "969335839344600baf69027a1e5bc8a1def1295f7becc15b9748f266dbad5a8d"
    },
    {
      "k": 9,
      "D": 243,
      "bc": 2,
      "bp": 2,
      "Rc": 2.2624849923503976,
      "Rp": 5.090591232788395,
      "exact_hash": "c27cdaf75fc12624ae0b1f6ebbf6930924261cf2277cf20af98d0c9854513ffd"
    },
    {
      "k": 10,
      "D": 270,
      "bc": 2,
      "bp": 2,
      "Rc": 3.0190426152577245,
      "Rp": 6.792845884329879,
      "exact_hash": "84a3911323363f9c3b03d38de8c3f4ce2bb66188ea87ab0c4047af937dd06e6e"
    },
    {
      "k": 11,
      "D": 297,
      "bc": 2,
      "bp": 2,
      "Rc": 4.028312658776471,
      "Rp": 9.06370348224706,
      "exact_hash": "8021f9055d2875db11854e995d3909938e46d4eb9dd260d5cfbf49529de3cd84"
    },
    {
      "k": 12,
      "D": 338,
      "bc": 2,
      "bp": 2,
      "Rc": 5.443606595384521,
      "Rp": 12.248114839615173,
      "exact_hash": "07641dc97a71634e3108a4a1799786ce1404b646bb26baef51a31fbd8576dc02"
    },
    {
      "k": 13,
      "D": 392,
      "bc": 2,
      "bp": 2,
      "Rc": 7.419533626036795,
      "Rp": 16.69395065858279,
      "exact_hash": "6e2805507df381e7e15765c0670d75a38d2610d84409780a621cf1dcfeeadfad"
    },
    {
      "k": 14,
      "D": 450,
      "bc": 2,
      "bp": 2,
      "Rc": 10.108980867899371,
      "Rp": 22.745206952773582,
      "exact_hash": "701ca8616edc6f73f316d3fd0b5adabc931f53374f86daf344c9ddadf814649e"
    },
    {
      "k": 15,
      "D": 512,
      "bc": 2,
      "bp": 2,
      "Rc": 13.76918030859303,
      "Rp": 30.98065569433432,
      "exact_hash": "251465c32c071d164639443c466b73f306f680de3928c81765ff299e04680fd4"
    },
    {
      "k": 16,
      "D": 578,
      "bc": 4,
      "bp": 5,
      "Rc": 4.687498583722767,
      "Rp": 5.273435906688112,
      "exact_hash": "c2d0c5b0d81dcf749963744bcec70490c7d3066f75352cf5eefc8e776e2d63f1"
    },
    {
      "k": 17,
      "D": 648,
      "bc": 4,
      "bp": 5,
      "Rc": 6.381813137908086,
      "Rp": 7.179539780146596,
      "exact_hash": "fc84717279326d060405c339b5c5ce19ee0fe629f82a144f7b20190bca612a35"
    },
    {
      "k": 18,
      "D": 722,
      "bc": 4,
      "bp": 5,
      "Rc": 8.687020134157688,
      "Rp": 9.7728976509274,
      "exact_hash": "2320caff44c1c4d2a5abe89f3840d76d57b699c7fd468ea46a10c447ce061377"
    },
    {
      "k": 19,
      "D": 800,
      "bc": 4,
      "bp": 5,
      "Rc": 11.82313326978605,
      "Rp": 13.301024928509305,
      "exact_hash": "94899ca2b5edf89f13734f92e74885612c7a4f1fece2ba291846848167306a22"
    },
    {
      "k": 20,
      "D": 882,
      "bc": 4,
      "bp": 5,
      "Rc": 16.089348733660415,
      "Rp": 18.100517325367967,
      "exact_hash": "0add338c65be5fec92d6aa6689928c17308571c89d441147a2a5ac9529043186"
    },
    {
      "k": 21,
      "D": 968,
      "bc": 5,
      "bp": 6,
      "Rc": 10.9462649971861,
      "Rp": 12.314548121834363,
      "exact_hash": "eca29f8336fe106138b10be72feb72d8104a8758a100ce59f75b17b4f0ce831b"
    },
    {
      "k": 22,
      "D": 1058,
      "bc": 5,
      "bp": 6,
      "Rc": 14.892968146526087,
      "Rp": 16.75458916484185,
      "exact_hash": "d88be8d0d1e3bcaad3376682606c1fc97788ed1fd861fd8335c92483bbb2158d"
    },
    {
      "k": 23,
      "D": 1152,
      "bc": 5,
      "bp": 6,
      "Rc": 20.26093891691759,
      "Rp": 22.793556281532286,
      "exact_hash": "2ecb9e770a9faa454e57bfb43dbebde97324b733cfce6b37ec0fe66f1914b360"
    },
    {
      "k": 24,
      "D": 1250,
      "bc": 5,
      "bp": 6,
      "Rc": 27.56165230161152,
      "Rp": 31.00685883931296,
      "exact_hash": "26ace9c787f457484cda599fb847137d9cf81222e75218c5403c89c7d08c7622"
    },
    {
      "k": 25,
      "D": 1352,
      "bc": 5,
      "bp": 6,
      "Rc": 37.49056777216447,
      "Rp": 42.176888743685026,
      "exact_hash": "e6592ccd682f36d802739e6eb148c590fcf944316cbd35a13bed2779c17c11c6"
    },
    {
      "k": 26,
      "D": 1458,
      "bc": 5,
      "bp": 6,
      "Rc": 50.99329073963817,
      "Rp": 57.36745208209294,
      "exact_hash": "db6ef36c3b0ccc42c74af76b294d2ebc504566954e022cdb8c640036d4854a82"
    },
    {
      "k": 27,
      "D": 1568,
      "bc": 5,
      "bp": 6,
      "Rc": 69.35552059220612,
      "Rp": 78.02496066623188,
      "exact_hash": "d1261b51c084094863915dfd9d9679aeefc702f76b30b152150c112d1a8a2754"
    },
    {
      "k": 28,
      "D": 1682,
      "bc": 6,
      "bp": 7,
      "Rc": 47.16266784705731,
      "Rp": 53.05800132793947,
      "exact_hash": "f9e2d13637e1d3bd4101065c0f0122461b378f275c9e71965f1dd8c0b332e299"
    },
    {
      "k": 29,
      "D": 1800,
      "bc": 6,
      "bp": 7,
      "Rc": 64.13971943654545,
      "Rp": 72.15718436611363,
      "exact_hash": "ede270c29f62264b715be10a6c11b650716804e8199401ee13cce9224dde2018"
    },
    {
      "k": 30,
      "D": 1922,
      "bc": 6,
      "bp": 7,
      "Rc": 87.22458224328265,
      "Rp": 98.12765502369298,
      "exact_hash": "bd2162c878989d82fcb2798e14f51f02b70ffd34651b245ed20a1db4e786173a"
    },
    {
      "k": 31,
      "D": 2048,
      "bc": 6,
      "bp": 7,
      "Rc": 118.61386350675093,
      "Rp": 133.4405964450948,
      "exact_hash": "f1f858a2124fd01413ef39e921d6d9850ffd7f3aa158a2dc5c3866b65be6139e"
    },
    {
      "k": 32,
      "D": 2178,
      "bc": 6,
      "bp": 7,
      "Rc": 161.29395537291518,
      "Rp": 181.45569979452958,
      "exact_hash": "074b931527c487d7598aecfa6f0dc387e416da0f4b94073a789cb3469916109b"
    },
    {
      "k": 33,
      "D": 2312,
      "bc": 6,
      "bp": 7,
      "Rc": 219.32494693667022,
      "Rp": 246.74056530375398,
      "exact_hash": "89dd680bc615ec86fce1e327efc69c1087265b2bce8ede595a665c47534fdb50"
    },
    {
      "k": 34,
      "D": 2450,
      "bc": 6,
      "bp": 7,
      "Rc": 298.2265824413249,
      "Rp": 335.5049052464905,
      "exact_hash": "02f7a7c95b631490dc7a3cdadd65c0963c3469d78f04d5f71843fc582a27c753"
    },
    {
      "k": 35,
      "D": 2592,
      "bc": 7,
      "bp": 8,
      "Rc": 202.75146992559988,
      "Rp": 228.09540366629986,
      "exact_hash": "ee4d838c1d1c4427b75f0682982b9277a7737e91dfae5ebfae513384a5dcfb1c"
    },
    {
      "k": 36,
      "D": 2738,
      "bc": 7,
      "bp": 8,
      "Rc": 275.6778415623775,
      "Rp": 310.1375717576747,
      "exact_hash": "2b79426836b9a2fe37c29a0ffec714ce06987fa76782030d07b382c517e4164b"
    },
    {
      "k": 37,
      "D": 2888,
      "bc": 7,
      "bp": 8,
      "Rc": 374.8268281395041,
      "Rp": 421.68018165694207,
      "exact_hash": "96a3f809ae7661bf1338f83e8533d2511acbc55098aa40b15dc933069a40bf66"
    },
    {
      "k": 38,
      "D": 3042,
      "bc": 7,
      "bp": 8,
      "Rc": 509.6254696557849,
      "Rp": 573.328653362758,
      "exact_hash": "ddbfa5e3cac0ef67b275e71ecbabe06ec400e908eed08a27e8a69fe6ee38f21a"
    },
    {
      "k": 39,
      "D": 3200,
      "bc": 7,
      "bp": 8,
      "Rc": 692.8892940745576,
      "Rp": 779.5004558338773,
      "exact_hash": "b94a0a6609c2ab31f95472f00d4d5e0a5afa8bc007e94079655a9127cc69738d"
    },
    {
      "k": 40,
      "D": 3362,
      "bc": 7,
      "bp": 8,
      "Rc": 942.0401384670558,
      "Rp": 1059.795155775438,
      "exact_hash": "7fe073e0f31e07f170eeffc9a537bc6dec6c28d62412189bd4a00e28910aa5da"
    },
    {
      "k": 41,
      "D": 3528,
      "bc": 7,
      "bp": 8,
      "Rc": 1280.7616123061327,
      "Rp": 1440.8568138443993,
      "exact_hash": "c4f61cb117e15a8b80e76c6598229fd0df43c2148d782392c7add03267c62d40"
    },
    {
      "k": 42,
      "D": 3698,
      "bc": 8,
      "bp": 9,
      "Rc": 870.624731943736,
      "Rp": 979.452823436703,
      "exact_hash": "b259ad600b3e7def7ca4a8dcf6ddca469fed6cad03e7195489ae54447c3061a3"
    },
    {
      "k": 43,
      "D": 3872,
      "bc": 8,
      "bp": 9,
      "Rc": 1183.635308461942,
      "Rp": 1331.5897220196848,
      "exact_hash": "6c19e5e8093cda5ebdaa498c8dd828f1230ab16084b89d92be9f917a39bbbe9d"
    },
    {
      "k": 44,
      "D": 4050,
      "bc": 8,
      "bp": 9,
      "Rc": 1609.1607263856563,
      "Rp": 1810.3058171838634,
      "exact_hash": "667b724f1ea278768790300576a77ee6751c24f92b4197259f41aa49dd04cb79"
    },
    {
      "k": 45,
      "D": 4232,
      "bc": 8,
      "bp": 9,
      "Rc": 2187.64015935375,
      "Rp": 2461.095179272969,
      "exact_hash": "d94cf225c1422964cd67046ef51737f3714129bdd92c33b2f8258c1a75ad2bf4"
    },
    {
      "k": 46,
      "D": 4418,
      "bc": 8,
      "bp": 9,
      "Rc": 2974.045579477705,
      "Rp": 3345.801276912418,
      "exact_hash": "f8e9932edd90352e24b0a4b43037c618bd5fcbd1b3cd24e46148043f4f5a49d1"
    },
    {
      "k": 47,
      "D": 4608,
      "bc": 8,
      "bp": 9,
      "Rc": 4043.104034740997,
      "Rp": 4548.492039083622,
      "exact_hash": "c27a12dc0f0f2a772b060a814322acfdd09521d7baec6a513adbaa697c701685"
    },
    {
      "k": 48,
      "D": 4802,
      "bc": 8,
      "bp": 9,
      "Rc": 5496.39639420889,
      "Rp": 6183.445943485001,
      "exact_hash": "dcdfeecff6ab96d9bddcbe554119791e215709e13c8311dc9869ba346ed053f2"
    },
    {
      "k": 49,
      "D": 5000,
      "bc": 9,
      "bp": 10,
      "Rc": 3736.0033876623147,
      "Rp": 4203.003811120104,
      "exact_hash": "47d52bbdab866433612545d94779a1dbe0bca4097e9a8215fccbf88ed7af53ee"
    },
    {
      "k": 50,
      "D": 5202,
      "bc": 9,
      "bp": 10,
      "Rc": 5078.819550588845,
      "Rp": 5713.671994412452,
      "exact_hash": "6dc0ce456b7637fe0a84f234f8a49427b85bf333f24a076cd7fd577bd90e51c7"
    },
    {
      "k": 51,
      "D": 5408,
      "bc": 9,
      "bp": 10,
      "Rc": 6904.223248081644,
      "Rp": 7767.2511540918495,
      "exact_hash": "e5d141bbebae6c0f00a08f2ae831bc6e87520aec69b87d35c415944584ec0202"
    },
    {
      "k": 52,
      "D": 5618,
      "bc": 9,
      "bp": 10,
      "Rc": 9385.633390444944,
      "Rp": 10558.837564250562,
      "exact_hash": "00bdbb35d261a7751fa5ff04258cfb872d936560fcec200468d41c0aad3e53ce"
    },
    {
      "k": 53,
      "D": 5832,
      "bc": 9,
      "bp": 10,
      "Rc": 12758.782834165007,
      "Rp": 14353.630688435633,
      "exact_hash": "f721a6c79b175f11cdb818d3009cc29f8a3764eead3323b12832d2ca334b5462"
    },
    {
      "k": 54,
      "D": 6050,
      "bc": 9,
      "bp": 10,
      "Rc": 17344.108078272642,
      "Rp": 19512.12158805672,
      "exact_hash": "b1a5eaea6a3548809177105c47095ca48dab3f74cbc101bab189304aa9d52353"
    },
    {
      "k": 55,
      "D": 6272,
      "bc": 9,
      "bp": 10,
      "Rc": 23577.183286686733,
      "Rp": 26524.331197522577,
      "exact_hash": "20de57e5afa82f3467bf16a5593bd8d643a46f623fcec5273ce62cba6d640483"
    },
    {
      "k": 56,
      "D": 6498,
      "bc": 10,
      "bp": 11,
      "Rc": 16025.04436881081,
      "Rp": 18028.17491491216,
      "exact_hash": "e164cd67731227675874bfb80498d6bf7fa99c35ab84c323ac71c8c705351e8c"
    },
    {
      "k": 57,
      "D": 6728,
      "bc": 10,
      "bp": 11,
      "Rc": 21783.821048382597,
      "Rp": 24506.798679430423,
      "exact_hash": "8675398261117da60c4a482601f89ae30d22b925e65b6c54194690c201ae88cf"
    },
    {
      "k": 58,
      "D": 6962,
      "bc": 10,
      "bp": 11,
      "Rc": 29611.91610627788,
      "Rp": 33313.40561956262,
      "exact_hash": "a8bedf2bbea4b3dd777256b5911e386fed3e2f47cd7f669bc6b807eb2bb918b0"
    },
    {
      "k": 59,
      "D": 7200,
      "bc": 10,
      "bp": 11,
      "Rc": 40252.85671888557,
      "Rp": 45284.46380874626,
      "exact_hash": "31cbb6f5fd2a1af94558a0077f77a55367e3d9e6fd6efc36462c58b91358fe0a"
    },
    {
      "k": 60,
      "D": 7442,
      "bc": 10,
      "bp": 11,
      "Rc": 54717.31296317461,
      "Rp": 61556.97708357144,
      "exact_hash": "e6292d9d8006f537828a60364ba808a974873ce6813792ed10cdba3234fb5000"
    },
    {
      "k": 61,
      "D": 7688,
      "bc": 10,
      "bp": 11,
      "Rc": 74379.0757502064,
      "Rp": 83676.46021898219,
      "exact_hash": "ffcfb593d0ee6739128caa13af7dc70181d1ab9ea39f662e37ec3ecb2c31e1f3"
    },
    {
      "k": 62,
      "D": 7938,
      "bc": 10,
      "bp": 11,
      "Rc": 101105.5160117615,
      "Rp": 113743.70551323169,
      "exact_hash": "77a3e8b0e822b37287f3dd40de3e326bf67da487a173880dfcd7ae264fc97c4c"
    },
    {
      "k": 63,
      "D": 8192,
      "bc": 11,
      "bp": 12,
      "Rc": 68717.45628071566,
      "Rp": 77307.13831580512,
      "exact_hash": "f58b94ab1812e2bae566ba3bcd3544f597ba6d3868dad0f30c2ad77f1334a941"
    }
  ]
}

```

## Next falsifiable question

Can the exact finite low-slack classification threshold be pushed below 27k by enumerating only necessary modular denominators and using the sharpened spill budgets, then pairing it with exact inverse-failure row gates at lower D?

Evidence required: independent full nonparametric residue-cover exclusion across the proposed reduced denominator range, and exact weighted comparisons that do not assume D≥2(k+1)². Next action: use the completed k8…24 a>k candidate scan (including global-budget negative controls) as a starting point, extend to no-multiple a≤k, and test the smallest useful D/k where all symbolic families emerge.


## Related proof dependencies and root replay

[Feedback spill refinement](feedback-linear-cutoffs.md), [uniform k≥8 cutoff](uniform-linear-k8.md), [all-height extension](universal-linear-all-heights.md).

Root reran two independent totient formula tables on 31,752 entries, both partition catalog implementations, and all 56 exact small-slack bounds. The comparison at k8,D216 strictly exceeds one.
