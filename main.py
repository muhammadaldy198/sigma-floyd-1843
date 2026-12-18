from math import gcd
import os
A=range(2,38)
def P(n):
 for p in A:
  if n%p<1:return n==p
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in A:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def R(n):
 if n%2<1:return 2
 c=1
 while 1:
  x=y=2;g=1
  while g<2:
   x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;g=gcd(abs(x-y),n)
  if g<n:return g
  c+=1
def F(n,o):
 if n<2:return
 if P(n):o.append(n);return
 d=R(n);F(d,o);F(n//d,o)
def S(n):
 o=[];F(n,o);r=1
 for p in set(o):r*=sum(p**i for i in range(o.count(p)+1))
 return r
f=os.listdir("/input")[0];os.makedirs("/output",exist_ok=1)
open("/output/"+f[:-3]+".out","w").write("\n".join(map(str,map(S,map(int,open("/input/"+f).read().split()[1:]))))+"\n")
