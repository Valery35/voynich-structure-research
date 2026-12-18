from base import *
from scan import lines
def detailed(v):
 p=corpus(v);nn=lines(p,v);idx=index(p)
 for a in fixed:
  for (g,t,h,f),i,j,w in idx.get(a,[]):
   yield [v,g,' '.join(a),t,h,nn[g,t,h,f][i],j+1,' '.join(w[:j]),' '.join(w[j+3:]),' '.join(w)]
def analyse(v):
 p=corpus(v);idx=index(subset(p,'B'));nn=lines(p,v)
 for a in fixed:
  r=idx.get(a,[])
  for pos in range(3):
   for b,occ in idx.items():
    if b[:pos]+b[pos+1:]!=a[:pos]+a[pos+1:]:continue
    for (g,t,h,f),i,j,w in occ:
     yield [v,' '.join(a),pos+1,b[pos],t,h,nn[g,t,h,f][i],j+1,' '.join(b)]
if __name__=='__main__':
 versions=['ZL3b','IT2a']
 save('contexts','version group formula sheet hand address start left right full',[row for v in versions for row in detailed(v)])
 save('slots','version formula slot value sheet hand address start variant',[row for v in versions for row in analyse(v)])
 for a in fixed:
  s=' '.join(a);rr=[r for r in readcsv('contexts') if r['formula']==s and r['group']=='B']
  f=lambda v:[r for r in rr if r['version']==v]
  print(s,len(f('ZL3b')),len(f('IT2a')),''.join(sorted(set(x['hand'] for x in f('IT2a')))),set(x['address'] for x in f('ZL3b'))-set(x['address'] for x in f('IT2a')))
  print(C(r['value'] for r in readcsv('slots') if r['formula']==s and r['slot']=='2' and r['version']=='ZL3b').most_common(6))
