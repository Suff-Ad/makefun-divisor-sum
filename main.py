import math
import os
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
  y=2;r=q=g=1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   for _ in range(0,r,32):
    s=y
    for _ in range(min(r,32)):y=(y*y+c)%n;q=q*(x-y)%n
    g=math.gcd(q,n)
    if g-1:break
   r+=r
  if g<n:return g
  g=1
  while g<2:s=(s*s+c)%n;g=math.gcd(x-s,n)
  if g<n:return g
  c+=1
def S(n):
 if n<2:return 1
 d=n;e=0
 while P(d)<1:
  r=math.isqrt(d);d=r*(r*r==d)or R(d)
 while n%d<1:n//=d;e+=1
 return (d**-~e-1)//(d-1)*S(n)
f,=os.scandir(os.getenv('MAKEFUN_INPUT_DIR','/input'))
_,*a=map(int,open(f.path).read().split())
D={x:S(x)for x in a}
print(*map(D.get,a),sep='\n',file=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f.name[:-2]+'out','w'))
