from bisect import*
import glob
f=glob.glob('/input/*.in')[0]
n=iter(map(int,open(f).read().split()))
r=[]
for _ in[0]*next(n):
 d=[]
 for _ in[0]*next(n):
  x=next(n);i=bisect_left(d,x)
  if i<len(d):d[i]=x
  else:d+=x,
 r+=[len(d)]
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(map(str,r)))
