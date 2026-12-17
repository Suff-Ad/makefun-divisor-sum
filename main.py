import math
import os
from functools import lru_cache, reduce
T=2,3,5,7,11,13,17,19,23,29,31,37
def P(n):
 if n<38:return n in T
 d=n-1;s=len(bin(d&-d))-3
 for a in T:
  x=pow(a,d>>s,n)
  if x-1:
   for _ in range(s):
    if x==n-1:break
    x=x*x%n
   else:return 0
 return 1
def R(n):
 c=1
 while 1:
  y=2;q=r=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   for _ in range(r//32+1):
    s=y
    for _ in range(32):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    if g-1:break
   r+=r
  if g<n:return g
  g=1
  while g<2:s=(s*s+c)%n;g=math.gcd(x-s,n)
  if g<n:return g
  c=-~c
def G(n):
 if P(n):return [n]
 r=math.isqrt(n);d=r if r*r==n else R(n)
 return G(n//d)+G(d)
@lru_cache(maxsize=None)
def S(n):
 L=G(n);s=1
 for p in set(L):s*=(p**-~L.count(p)-1)//(p-1)
 return s
f,=os.scandir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))
_,*a=map(int,open(f.path).read().split())
print(*map(S,a),sep='\n',file=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.name[:-2]+'out','w'))