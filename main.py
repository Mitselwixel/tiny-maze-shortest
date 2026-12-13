import glob
f=glob.glob('/input/*')[0];a=open(f).read().split();i=1
h=open('/output/'+f[7:-2]+'out','w')
while a[i:]:
 r,c=map(int,a[i:i+2]);i+=2;w=c+1
 g='#'*w+'#'.join(a[i:i+r])+'#'*w;i+=r
 d={g.find('S'):0};q=[*d]
 for x in q:
  for n in x-1,x+1,x-w,x+w:
   if n not in d and g[n]!='#':d[n]=d[x]+1;q+=n,
 print(d.get(g.find('E'),-1),file=h)
