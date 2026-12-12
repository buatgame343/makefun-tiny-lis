import os,bisect as b
p='/input/';i=os.listdir(p)[0];a=list(map(int,open(p+i).read().split()));t=a.pop(0);o=[]
for _ in range(t):
 n=a.pop(0);d=[]
 for x in a[:n]:
  j=b.bisect_left(d,x)
  if j==len(d):d+=x,
  else:d[j]=x
 a=a[n:];o+=str(len(d)),
os.makedirs('/output',exist_ok=1);open('/output/'+i[:-2]+'out','w').write('\n'.join(o)+'\n')
