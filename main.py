import bisect,glob
a,=glob.glob('/input/*')
n=map(int,open(a).read().split())
w=open(f'/out{a[3:-3]}.out','w')
for i in range(next(n)):
 d=[]
 for i in range(next(n)):i=bisect.bisect_left(d,x:=next(n));d[i:i+1]=x,
 print(len(d),file=w)