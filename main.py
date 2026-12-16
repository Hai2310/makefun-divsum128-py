import math,os
G=math.gcd
E=os.environ.get
def P(n):
 if n<4:return n>1
 if n&1<1:return 0
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  if a%n:
   x=pow(a,d,n)
   if x!=1 and x!=n-1:
    for _ in range(s-1):
     x=x*x%n
     if x==n-1:break
    else:return 0
 return 1
def R(n):
 if n&1<1:return 2
 r=math.isqrt(n)
 if r*r==n:return r
 c=1
 while 1:
  y=2;m=q=g=1
  while g==1:
   x=y
   for _ in range(m):y=(y*y+c)%n
   k=0
   while k<m and g==1:
    s=y
    for _ in range(min(128,m-k)):y=(y*y+c)%n;q=q*abs(x-y)%n
    g=G(q,n);k+=128
   m*=2
  if g==n:
   g=1
   while g==1:s=(s*s+c)%n;g=G(abs(x-s),n)
  if g<n:return g
  c+=1
def F(n,C):
 if n>1:
  if P(n):C[n]=C.get(n,0)+1
  else:d=R(n);F(d,C);F(n//d,C)
p=E("MAKEFUN_INPUT_DIR","/input");f=os.listdir(p)[0]
o=[]
for x in map(int,open(p+"/"+f).read().split()[1:]):
 C={};F(x,C);r=1
 for k,e in C.items():r*=(k**(e+1)-1)//(k-1)
 o+=str(r),
open(E("MAKEFUN_OUTPUT_DIR","/output")+"/"+f[:-3]+".out","w").write("\n".join(o))
