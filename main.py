import glob,bisect
f=glob.glob('/input/*.in')[0]
n=map(int,open(f).read().split())
r=[]
for _ in[0]*next(n):
 d=[]
 for _ in[0]*next(n):
  x=next(n);i=bisect.bisect_left(d,x);d[i:i+1]=x,
 r+=[len(d)]
print(*r,sep='\n',file=open(f'/output/{f[7:-3]}.out','w'))
