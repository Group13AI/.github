"""Independent Group 13 OPUS-98 audit. Reads only exact pinned public SMS and attached certificate."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import hashlib,json
if not __debug__:raise RuntimeError('assertions required')
BASE=Path(__file__).parent
PIN={'L.sms':'8eba3256d1012fe794b90c2a1fcead5ccc0db966cc388c2a51609845406b8617','R.sms':'4bc68b6dd3c8125aa59ebb7de706a54520876cfabcc83a4f5dc84ebfd60c1fe5','P.sms':'f67faa68030d6ac4e625e800800f60fe74722188b7189b86b34b34d8a4833f1d','dps_depth1.json':'571400e7b083f9d1b359135046c436fd25649b973b1cbc29170b21f4df231f75'}
for f,h in PIN.items():assert hashlib.sha256((BASE/f).read_bytes()).hexdigest()==h
def parse(name,shape):
 lines=[s.split() for s in (BASE/name).read_text().splitlines() if s.strip() and not s.startswith('#')]
 assert tuple(map(int,lines[0][:2]))==shape and lines[-1][:2]==['0','0']
 M=[[Q(0) for _ in range(shape[1])]for _ in range(shape[0])];seen=set()
 for x,y,z in lines[1:-1]:
  i,j=int(x)-1,int(y)-1;assert 0<=i<shape[0] and 0<=j<shape[1] and (i,j) not in seen;seen.add((i,j));M[i][j]=Q(z)
 return M
L,R,P=parse('L.sms',(48,16)),parse('R.sms',(48,16)),parse('P.sms',(16,48))
def mat(x):return [list(map(Q,x[i:i+4])) for i in range(0,16,4)]
S=[(mat(L[i]),mat(R[i]),mat([r[i] for r in P])) for i in range(48)]
def flat(M):return [v for r in M for v in r]
def tr(M):return [list(x) for x in zip(*M)]
def mm(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def eye():return [[Q(i==j) for j in range(4)]for i in range(4)]
def invert(A):
 # independent column-pivot Gauss elimination
 M=[r[:] for r in A];I=eye()
 for c in range(4):
  p=next(i for i in range(c,4) if M[i][c]);M[c],M[p]=M[p],M[c];I[c],I[p]=I[p],I[c]
  t=M[c][c];M[c]=[v/t for v in M[c]];I[c]=[v/t for v in I[c]]
  for i in range(4):
   if i==c:continue
   t=M[i][c];M[i]=[v-t*w for v,w in zip(M[i],M[c])];I[i]=[v-t*w for v,w in zip(I[i],I[c])]
 assert M==eye() and mm(A,I)==eye();return I
A,B,C=map(mat,([1,0,0,1,0,1,0,1,0,0,1,1,0,0,0,2],[1,1,1,1,0,2,0,0,0,0,2,0,0,0,0,2],[1,1,0,0,0,2,0,0,0,0,1,1,0,0,0,2]))
Ai,Bi,Ci=map(invert,(A,B,C))
G=[(mm(A,mm(u,Bi)),mm(B,mm(v,Ci)),mm(tr(Ai),mm(w,tr(C)))) for u,v,w in S]
def val(x):
 x=Q(x);assert x
 n,d=abs(x.numerator),x.denominator
 return (n & -n).bit_length()-(d & -d).bit_length()
def vm(M):return min(val(x) for x in flat(M) if x)
def terms_val(T):return Counter(sum(vm(m) for m in a) for a in T)
assert terms_val(S)=={-3:8,-2:24,-1:16} and terms_val(G)=={-1:48}
def tensor(T):
 # independently contract target coordinates, integer numerator with common dyadic denominator 8^3.
 allflat=[tuple(flat(m) for m in row)for row in T];scale=8
 arr=[[[int(v*scale) for v in m] for m in row] for row in allflat]
 assert all(Q(k,scale)==v for row,t in zip(arr,allflat) for m,n in zip(row,t) for k,v in zip(m,n))
 for i,j,k in product(range(16),repeat=3):
  got=sum(u[i]*v[j]*w[k] for u,v,w in arr)
  want=scale**3*int(i%4==j//4 and i//4==k//4 and j%4==k%4)
  assert got==want,(i,j,k,got,want)
tensor(S);tensor(G)
def trace_product(T,a,b,c):
 U,V,W=T[a][0],T[b][1],T[c][2]
 return sum(U[i][j]*V[j][k]*W[i][k] for i,j,k in product(range(4),repeat=3))
for T in (S,G):assert trace_product(T,3,11,11)*trace_product(T,11,3,3)==Q(1,4)
J=json.loads((BASE/'dps_depth1.json').read_text());assert len(J)==48
rows=[]
for record,term in zip(J,G):
 assert set(record)=={'s','U','V','W'} and record['s']==-1
 normalized=[mat([Q(v) for line in record[k] for v in line]) for k in ('U','V','W')]
 scales=[]
 for m,n in zip(term,normalized):
  assert vm(n)==0 and all(x.denominator==1 for x in flat(n));a,b=flat(m),flat(n);r=next(x/y for x,y in zip(a,b) if y);assert all(x==r*y for x,y in zip(a,b));scales.append(r)
 assert scales[0]*scales[1]*scales[2]==Q(1,2);rows.append([list(map(int,flat(n))) for n in normalized])
def bits(fs):
 b=0
 for i,p in enumerate(product(*fs)):
  if all(v%2 for v in p):b|=1<<i
 return b
def rank_and_xor(vs):
 piv={};total=0
 for v in vs:
  total^=v
  while v:
   b=v.bit_length()-1
   if b not in piv:piv[b]=v;break
   v^=piv[b]
 return len(piv),total
r,x=rank_and_xor([bits(row) for row in rows]);assert (r,x)==(47,0)
prs=[rank_and_xor([bits([t[i],t[j]]) for t in rows]) for i,j in ((0,1),(1,2),(0,2))];assert [r for r,x in prs]==[38,26,38] and [x==0 for r,x in prs]==[True,False,True]
print(json.dumps({'original_hist':dict(terms_val(S)),'gauged_hist':dict(terms_val(G)),'original_coefficients':4096,'gauged_coefficients':4096,'pair_invariant':'1/4','term_normalized_matches':48,'gf2_rank':47,'gf2_sum_zero':True,'pair_ranks':[r for r,x in prs],'pair_sum_zero':[x==0 for r,x in prs],'scope':'Published DPS rank48 gauge class only; no rank47 or omega claim'},sort_keys=True))
