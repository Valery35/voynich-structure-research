from pathlib import Path
import pandas as pd,numpy as np,re
from collections import Counter
rng=np.random.default_rng(14012)
rows=[]
for tag,f in [('ZL','ZL3b-n'),('IT','IT2a-n')]:
 for mode in ['join','split'] if tag=='ZL' else ['join']:
  prev=None;hand=None
  for s in Path('../'+f+'.txt').read_text().splitlines():
   if re.match(r'^<f\d+[rv]\d*>',s):
    m=dict(re.findall(r'\$(\w)=(\S)',s));hand=m.get('H','')+m.get('L','');prev=None
   a=re.match(r'^<(f\d+[rv]\d*)\.(\d+),(.P0)>\s*(.*)',s)
   if not a or hand not in ['1A','2B','3B']:continue
   p,l,role,t=a[1],int(a[2]),a[3],re.sub(r'<![^>]*>','',a[4])
   start='<%>' in t;end='<$>' in t
   w=t.replace('<%>','').replace('<$>','').replace(',','' if mode=='join' else '.').split('.')
   w=[v.replace('ch','C').replace('sh','H') if re.fullmatch('[a-z]+',v) else '' for v in w]
   def add(kind,x,y):
    if x and y:rows.append([tag,mode,hand,p,kind,x[-1],y[0]])
   for x,y in zip(w,w[1:]):add('within',x,y)
   if prev and prev[0]+1==l:
    if start and prev[1]:add('paragraph',prev[2],w[0])
    elif not start and not prev[1] and role[0] in '+=':add('wrap',prev[2],w[0])
   prev=l,end,w[-1]
d=pd.DataFrame(rows,columns='tag mode hand page kind left right'.split())
out=[]
for k,b in d.groupby(['tag','mode','hand','kind']):
 x=pd.factorize(b.left)[0];y=pd.factorize(b.right)[0]
 n=len(x);m=y.max()+1;ix=b.groupby('page').indices
 def entropy(v):
  p=np.bincount(v);p=p[p>0]/n
  return -(p*np.log2(p)).sum()
 def mi(a):return entropy(x)+entropy(y)-entropy(x*m+a)
 active=[i for i in ix.values() if len(set(x[i]))>1 and len(set(y[i]))>1]
 sim=[]
 for _ in range(999):
  z=y.copy()
  for i in active:z[i]=rng.permutation(y[i])
  sim.append(mi(z))
 obs=mi(y)
 out.append([*k,n,len(active),sum(map(len,active)),obs,np.mean(sim),obs-np.mean(sim),(1+sum(v>=obs-1e-12 for v in sim))/1000])
r=pd.DataFrame(out,columns='tag mode hand kind n active_pages movable MI null net p'.split())
r.to_csv('pilot.tsv',sep='\t',index=False,float_format='%.6g')
print(r[r['mode']=='join'].round(4).to_string(index=False))
