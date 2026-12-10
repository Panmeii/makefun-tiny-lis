import os
from bisect import*
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
t,i=a[0],1
o=[]
while t:
 t-=1;n=a[i];i+=1;b=[]
 for x in a[i:i+n]:b[(j:=bisect_left(b,x)):j+1]=[x]
 i+=n;o+=[str(len(b))]
open('/output/'+f[:-2]+'out','w').write('\n'.join(o)+'\n')
