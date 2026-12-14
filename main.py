import os,bisect
file,=os.listdir('/input')
data=[*map(int,open('/input/'+file).read().split())]
out='';pos=1
for _ in[0]*data[0]:
 pile=[]
 for item in data[pos+1:pos+data[pos]+1]:
  spot=bisect.bisect_left(pile,item)
  pile[spot:spot+1]=[item]
 pos+=data[pos]+1;out+=f'{len(pile)}\n'
open('/output/'+file+'.out','w').write(out)
