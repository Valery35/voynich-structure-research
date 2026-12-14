"""Exploratory common-sample test. Python 3, NumPy. Argument = IVTFF directory."""
import re,sys,csv,hashlib
import numpy as np
from pathlib import Path
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path('../voynich')
rng=np.random.default_rng(140135)
expected={f:h for h,f in (r.split() for r in Path("data/inputs.sha256").read_text().splitlines())}
out=[];bank={};N=1999
for tag,f in [('ZL','ZL3b-n.txt'),('IT','IT2a-n.txt')]:
 raw=(src/f).read_bytes()
 if hashlib.sha256(raw).hexdigest()!=expected[f]:raise ValueError(f)
 runs=[];hand=None
 for s in raw.decode().splitlines():
  if re.match(r'^<f\d+[rv]\d*>',s):
   m=dict(re.findall(r'\$(\w)=(\S)',s));hand=m.get('H','')+m.get('L','')
   known=False;last=-2;run=[]
  r=re.match(r'^<(f\d+[rv]\d*)\.(\d+),(.P0)>\s*(.*)',s)
  if not r or hand not in ('1A','2B','3B'):continue
  page,i,role,t=r[1],int(r[2]),r[3],re.sub(r'<![^>]*>','',r[4])
  if i!=last+1:known=False
  last=i
  if '<%>' in t:known=True;run=[]
  if '<$>' in t:known=False
  if not known or '<%>' in t or role[0] not in '+=':run=[];continue
  w=t.strip().replace(',','').split('.')
  if len(w)<6 or not all(re.fullmatch('[a-z]+',a) for a in w):run=[];continue
  if not run:runs.append(run)
  def vec(words):
   return np.mean([[a.startswith('q'),'d' in a,'ee' in a,'ii' in a] for a in words],axis=0)
  run.append((page,hand,vec(w),vec(w[1:-1]),w[-1].replace('ch','C').replace('sh','H')[-1],w[0].replace('ch','C').replace('sh','H')[0],i,m.get('Q','')+m.get('B',''),tuple(w[1:-1])))
 bank[tag]=runs
shared=set.intersection(*[{(x[0],x[6],x[1]) for r in runs for x in r} for runs in bank.values()])
for tag,original in bank.items():
 same=[]
 for r in original:
  run=[]
  for x in r:
   if (x[0],x[6],x[1]) not in shared:run=[];continue
   if not run:same.append(run)
   run.append(x)
 for group in ['pool','1A','2B','3B','same','same2B','Q13','other2B']+['drop'+str(j) for j in range(1,6)]:
  runs=same if group.startswith('same') else original
  def use(r):
   if group=='same':return True
   if group in ['pool','1A','2B','3B']:return group in ('pool',r[0][1])
   if r[0][1]!='2B':return False
   if group=='same2B':return True
   if group.startswith('drop'):return r[0][7]!='M'+group[-1]
   return r[0][7].startswith('M')==(group=='Q13')
  rs=[r for r in runs if len(r)>=3 and use(r)]
  if not rs:continue
  a=[v for r in rs for v in r];p,h,v,u,e,b,ln,sh,words=zip(*a)
  ix=np.arange(len(a));ends=np.cumsum(list(map(len,rs)))-1;L=np.setdiff1d(ix,ends)
  x=np.array([ord(c) for c in e]);y=np.array([ord(c) for c in b])
  def entropy(z):
   c=np.unique(z,return_counts=True)[1]/len(z);return -c@np.log2(c)
  v=np.array(v);u=np.array(u)
  def score(idx):
   l=idx[L];r=idx[L+1]
   vals=[entropy(x[l])+entropy(y[r])-entropy(x[l]*256+y[r]),np.mean((v[l]-v[r])**2),np.mean((u[l]-u[r])**2)]
   if group in ("same","same2B"):vals += [np.nanmean(matrix[l,r]),np.mean(common[l,r])]
   return vals
  metrics=['edge_MI','composition_MSE','interior_MSE']
  if group in ('same','same2B'):
   # Remove every interior spelling shared by the two lines, for every possible pairing.
   matrix=np.full((len(ix),len(ix)),np.nan)
   common=np.zeros_like(matrix)
   for page in set(p):
    for i in np.where(np.array(p)==page)[0]:
     for j in np.where(np.array(p)==page)[0]:
      wl=[t for t in words[i] if t not in words[j]]
      wr=[t for t in words[j] if t not in words[i]]
      common[i,j]=len(wl)<len(words[i])
      if wl and wr:matrix[i,j]=np.mean((vec(wl)-vec(wr))**2)
   metrics+=['without_shared_MSE','any_shared']
  obs=score(ix)
  for ctrl in ['page','run']:
   if ctrl=='page' and group.startswith('drop'):continue
   blocks=[np.where(np.array(p)==z)[0] for z in sorted(set(p))] if ctrl=='page' else np.split(ix,ends[:-1]+1)
   perm=np.empty((N,len(ix)),int)
   for g in blocks:perm[:,g]=g[rng.random((N,len(g))).argsort(1)]
   sims=np.array([score(z) for z in perm])
   for j,metric in enumerate(metrics):
    ref=sims[:,j];sg=1 if j in (0,4) else -1
    out.append([tag,group,ctrl,metric,len(set(p)),len(rs),len(L),obs[j],ref.mean(),sg*(obs[j]-ref.mean()),(1+sum(sg*(ref-obs[j])>=-1e-12))/(N+1)])
with open('data/bridge.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('reading hand shuffle metric pages runs pairs observed expected excess p'.split());w.writerows(out)
