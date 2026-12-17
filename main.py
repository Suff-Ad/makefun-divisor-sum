import os
from math import isqrt,gcd
from functools import lru_cache, reduce
T=2,3,5,7,11,13,17,19,23,29,31,37
def P(n):
 if n<38:return n in T
 d=n-1;s=len(bin(d&-d))-3
 for a in T:
  x=pow(a,d>>s,n)
  if x>1:
   for _ in range(s):
    if x==n-1:break
    x=x*x%n
   else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 x=y=2;c=1;b=24
 while 1:
  q=1
  for _ in range(b):
   x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;q*=x-y
  d=gcd(q,n)
  if d-1:
   if d-n:return d
   c+=b<2;b=24//b
@lru_cache(maxsize=None)
def S(n):
 if n<2:return 1
 d=n;s=1
 while not P(d):
  r=isqrt(d);d=r*(r*r==d)or R(d)
 while n%d<1:n//=d;s=s*d+1
 return S(n)*s
f,=os.scandir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))
_,*a=map(int,open(f).read().split())
print(*map(S,a),sep='\n',file=open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.name[:-2]+'out','w'))