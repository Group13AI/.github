#!/usr/bin/env python3
"""Exact support census and upper construction. Requires Python 3.10+; asserts must be enabled."""
import sys
if sys.version_info < (3,10):
    raise RuntimeError("Python 3.10 or newer is required")
if not __debug__:
    raise RuntimeError("Verification refuses optimized Python; run without -O")
from itertools import product,combinations
from collections import Counter
F=3
def norm(v):
 v=tuple(x%3 for x in v);a=next((x for x in v if x),0);return tuple(x*a%3 for x in v) if a else v
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def rank(a):return 2 if (a[0]*a[3]-a[1]*a[2])%3 else 1
def outer(u,v):return tuple(x*y%3 for x in u for y in v)
V=sorted({norm(x) for x in product(range(3),repeat=4) if any(x)});P=((1,0),(1,1),(1,2),(0,1));assert len(V)==40
lines={tuple(sorted((a,b,norm(tuple(x+y for x,y in zip(a,b))),norm(tuple(x-y for x,y in zip(a,b)))))) for a,b in combinations(V,2)};assert len(lines)==130
reg=[l for l in lines if sum(rank(x)==2 for x in l)>=3];assert len(reg)==50
ann=[{j for j,l in enumerate(reg) if all(dot(a,x)==0 for x in l)} for a in V];assert Counter((rank(a),len(z)) for a,z in zip(V,ann))==Counter({(1,2):16,(2,7):24})
adj=[0]*40
for i,j in combinations(range(40),2):
 if not ann[i]&ann[j]:adj[i]|=1<<j;adj[j]|=1<<i
cl=[];nodes=0
def dfs(mask,chosen):
 global nodes
 nodes+=1
 if len(chosen)==13:cl.append(chosen);return
 while mask.bit_count()>=13-len(chosen):
  bit=mask&-mask;i=bit.bit_length()-1;mask^=bit;dfs(mask&adj[i],chosen+(i,))
dfs((1<<40)-1,());assert len(cl)==584
assert Counter(sum(rank(V[i])==1 for i in c) for c in cl)==Counter({13:560,12:24})
def supp(c,a):return sum((1<<j) for j,i in enumerate(c) if dot(V[i],a))
def family(c,u,side):
 z=0
 for v in P:z|=supp(c,outer(u,v) if side==0 else outer(v,u))
 return z
surv=[];hist=Counter()
for c in cl:
 assert all(supp(c,a).bit_count()>=4*rank(a) for a in V)
 su=[family(c,u,0) for u in P];sv=[family(c,v,1) for v in P];assert min(z.bit_count() for z in su+sv)>=8
 m=min((a&b).bit_count() for a in su for b in sv);hist[m]+=1
 if m>=7:surv.append(c)
assert hist==Counter({6:560,7:24}) and len(surv)==24
R=tuple(sorted(tuple(map(int,s)) for s in '1000 0100 1100 0010 1010 0001 1111 1221 0102 0012 1112 1212 1122'.split()));assert R in {tuple(V[i] for i in c) for c in surv}
def mul(A,B):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%3 for i in range(2) for j in range(2))
def transpose(A):return (A[0],A[2],A[1],A[3])
gl=[a for a in V if rank(a)==2];orbit={tuple(sorted(norm(mul(mul(A,transpose(r) if t else r),B)) for r in R)) for A,B,t in product(gl,gl,(0,1))};assert orbit=={tuple(V[i] for i in c) for c in surv}
c=tuple(V.index(a) for a in R);assert all(family(c,u,side).bit_count()==10 for u in P for side in (0,1))
I=[[(family(c,u,0)&family(c,v,1)).bit_count() for v in P] for u in P];assert I==[[8,8,7,8],[8,8,8,7],[7,8,8,8],[8,7,8,8]]
for u in P:
 counts=Counter(norm((u[0]*a[0]+u[1]*a[2],u[0]*a[1]+u[1]*a[3])) for a in R);counts.pop((0,0));assert sorted(counts.values())==[2,2,2,4]
 assert sum(counts.values())-sum(sorted(counts.values())[-2:])==4
# independent upper two Strassen blocks, all 32 pairs of input basis matrices
for i,j in product(range(4),range(8)):
 a,b,c,d=[int(i==k) for k in range(4)];B=[int(j==k) for k in range(8)];out=[0]*8
 for p in (0,2):
  e,f,g,h=B[p],B[p+1],B[4+p],B[5+p];m1=(a+d)*(e+h);m2=(c+d)*e;m3=a*(f-h);m4=d*(g-e);m5=(a+b)*h;m6=(c-a)*(e+f);m7=(b-d)*(g+h);out[p],out[p+1],out[4+p],out[5+p]=(m1+m4-m5+m7)%3,(m3+m5)%3,(m2+m4)%3,(m1-m2+m3+m6)%3
 truth=[sum((a,b,c,d)[2*r+k]*B[4*k+col] for k in range(2))%3 for r in range(2) for col in range(4)];assert out==truth
print('EXACT',len(V),len(lines),len(reg),len(cl),hist,len(orbit),'DFS',nodes,'matched intersections',I,'all four restriction histograms pass,32 upper basis pairs passed')
