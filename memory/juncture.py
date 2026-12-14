"""ASTRA exploratory test of next onset given a suffix or a full preceding form."""
from pathlib import Path
import numpy as np,csv,sys,re,hashlib
from collections import Counter
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path('../voynich')
hashes=dict((r.split()[1],r.split()[0]) for r in Path('data/inputs.sha256').read_text().splitlines())
D={}
for tag,f in [('ZL','ZL3b-n.txt'),('IT','IT2a-n.txt')]:
 raw=(src/f).read_bytes();assert hashlib.sha256(raw).hexdigest()==hashes[f]
 d={};D[tag]=d
 for t in raw.decode().splitlines():
  if re.match(r'^<f\d+[rv]\d*>',t):
   m=dict(re.findall(r'\$(\w)=(\S)',t));h=m.get('H','')+m.get('L','')
   known=False;last=-2
  a=re.match(r'^<(f\d+[rv]\d*)\.(\d+),.P0>\s*(.*)',t)
  if not a or h not in ('1A','2B','3B'):continue
  p,i,s=a[1],int(a[2]),re.sub(r'<![^>]*>','',a[3])
  if i!=last+1:known=False
  start='<%>' in s;known|=start;keep=known;last=i
  if '<$>' in s:known=False
  s=s.replace('<%>','').replace('<$>','').strip().replace('ch','C').replace('sh','H')
  if keep and re.fullmatch('[a-zCH]+(?:[.,][a-zCH]+)*',s):
   d[p,i,h,m['Q']+m['B'],s.replace('.','').replace(',','')]=s,start
keys=sorted(set(D['ZL'])&set(D['IT']));rng=np.random.default_rng(14019)
rows=[];perm=[]
for tag,d in D.items():
 for mode in (['join','split'] if tag=='ZL' else ['join']):
  cases=[]
  for key in keys:
   p,i,h,sh,_=key;s,start=d[key];w=s.replace(',','' if mode=='join' else '.').split('.')
   for j,(a,b) in enumerate(zip(w,w[1:])):
    cases.append((sh,h,(start,j==0,j==len(w)-2),a,b[0],a==b))
  def count(key):
   totals=Counter(key);excluded=Counter(zip(sheets,key))
   return np.array([totals[k]-excluded[sh,k] for sh,k in zip(sheets,key)])
  for sample in ['all','no_copy']:
   z=[v for v in cases if sample=='all' or not v[-1]]
   sheets,hand,role,word,y,_=zip(*z)
   def counts(key):return count(key),count(list(zip(key,y)))
   def update(key,prior,strength):
    n,c=counts(key);return (c+strength*prior)/(n+strength)
   prob=update(hand,1/28,28)
   prob=update(list(zip(hand,role)),prob,30)
   for strength in [20,100]:
    old=prob
    for name,key in [('last',[v[-1:] for v in word]),('two',[v[-2:] for v in word]),('three',[v[-3:] for v in word]),('whole',word)]:
     new=update(list(zip(hand,role,key)),old,strength)
     if name=="whole":new=np.where(np.array([len(w)>3 for w in word]),new,old)
     gain=np.log2(new/old)
     if name=='whole' and strength==100 and mode=='join' :
      from collections import defaultdict
      R=np.random.default_rng(35872)
      for strict in [0,1]:
       strata=defaultdict(list)
       for j,(s,h,r,w) in enumerate(zip(sheets,hand,role,word)):
        strata[s,h,r,w[-3:],len(w) if strict else 0].append(j)
       blocks=[np.array(ii) for ii in strata.values() if len(set(word[j] for j in ii))>1]
       def encode(keys):
        memo={}
        return np.array([memo.setdefault(v,len(memo)) for v in keys])
       k=encode(zip(hand,role,word));ks=encode(zip(sheets,k));target=encode(y)
       def leaveout(a,b):return np.bincount(a)[a]-np.bincount(b)[b]
       size=leaveout(k,ks);ok=np.array([len(w)>3 for w in word])
       def statistic(idx):
        a=k[idx]*28+target;b=ks[idx]*28+target
        return np.log2(np.where(ok[idx],(leaveout(a,b)+strength*old)/(size[idx]+strength)/old,1)).mean()
       idx=np.arange(len(word));assert np.isclose(statistic(idx),gain.mean())
       sims=[]
       for it in range(999):
        for block in blocks:idx[block]=R.permutation(block)
        sims.append(statistic(idx))
       perm.append([tag,sample,strict,len(blocks),sum(map(len,blocks)),gain.mean(),np.mean(sims),*np.quantile(sims,[.025,.975]),(1+sum(v>=gain.mean() for v in sims))/1000])
     for g in ['pool','1A','2B','3B']:
      ids=np.where((np.array(hand)==g) if g!='pool' else np.ones(len(z),bool))[0]
      ss,inv=np.unique(np.array(sheets)[ids],return_inverse=True)
      num=np.bincount(inv);tot=np.bincount(inv,weights=gain[ids])
      draw=rng.integers(len(ss),size=(1999,len(ss)))
      boot=tot[draw].sum(1)/num[draw].sum(1)
      rows.append([tag,mode,sample,strength,name,g,len(ids),len(ss),gain[ids].mean(),*np.quantile(boot,[.025,.975])])
     old=new
with open('data/juncture.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('tag mode sample prior feature hand n sheets gain low high'.split());w.writerows(rows)
print(len(keys),len(rows))
with open('data/null.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('tag sample length groups movable observed nullmean low high p'.split());w.writerows(perm)
