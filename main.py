import glob
f,=glob.glob('/input/*.in')
t=open(f).read().split()
i=1;z=[]
for _ in range(int(t[0])):
 R,C=map(int,t[i:i+2]);i+=2
 W=C+2;a=['#'*W]+['#'+r+'#'for r in t[i:i+R]]+['#'*W];i+=R
 A=''.join(a);s=A.find('S')
 d={s:0};q=[s]
 for u in q:
  for v in u-1,u+1,u-W,u+W:
   if A[v]!='#'and v not in d:d[v]=d[u]+1;q+=[v]
 z+=[str(d.get(A.find('E'),-1))]
open('/output/'+f.split('/')[-1][:-2]+'out','w').write('\n'.join(z))
