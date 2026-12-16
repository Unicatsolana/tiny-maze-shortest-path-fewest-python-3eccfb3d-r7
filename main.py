import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
L=iter(open(i+'/'+f).read().split())
a=''
for _ in range(int(next(L))):
 R=int(next(L));C=int(next(L))+1
 s='#'*C+''.join(next(L)+'#'for _ in range(R))+'#'*C
 q={s.index('S')};e=s.index('E');v=q;d=0
 while q and e not in q:
  q={y for x in q for y in(x-1,x+1,x-C,x+C)if s[y]!='#'}-v;v|=q;d+=1
 a+=str(d if e in q else-1)+'\n'
open(o+'/'+f[:-2]+'out','w').write(a)
