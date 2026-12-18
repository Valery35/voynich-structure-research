from review import *
from math import comb
from functools import lru_cache
@lru_cache(None)
def fisher(n,a,m,b):
 p=lambda i:comb(n,i)*comb(m,a+b-i)/comb(n+m,a+b)
 return sum(p(i) for i in range(max(0,a+b-m),min(n,a+b)+1) if p(i)<=p(a)+1e-14)
om=[];pm=[]
for v in ['ZL3b','IT2a']:
 d=index(subset(corpus(v),'B'))
 x=[(t,h,a,c,int(bool(re.fullmatch('q?okai{1,2}n',b)))) for (a,b,c),rr in d.items() for (_,t,h,f),*z in rr if h in '23' and a in ('chey','shey')]
 for omit in ['none']+sorted(set(t for t,h,a,c,b in x if c=='chedy')):
  y=[(a,b) for t,h,a,c,b in x if c=='chedy' and t!=omit]
  om.append([v,omit,*[f([b for a,b in y if a==s]) for s in ['shey','chey'] for f in [len,sum]]])
 for scope in ['hand','sheet']:
  by=collections.defaultdict(list)
  for t,h,a,c,b in x:by[c,h,t if scope=='sheet' else '*'].append((a,b))
  pools=collections.defaultdict(list)
  for (c,h,t),r in by.items():
   n=sum(a=='shey' for a,b in r)
   pools[c].append((n,len(r)-n,[b for a,b in r],sum(b for a,b in r if a=='shey')))
  def trial(rand):
   z={}
   for c,r in pools.items():
    n=sum(v[0] for v in r);m=sum(v[1] for v in r)
    if not n*m:continue
    a=sum(sum(rand.sample(b,k)) if rand and k and l else obs for k,l,b,obs in r);b=sum(sum(v[2]) for v in r)-a
    z[c]=fisher(n,a,m,b)
   return z
  obs=trial(None);rand=random.Random(503);N=5000
  hits=sum(min(trial(rand).values())<=obs['chedy']+1e-14 for j in range(N))
  pm.append([v,scope,len(obs),min(obs,key=obs.get),obs['chedy'],N,hits,(hits+1)/(N+1)])
save('omit','version excluded shey_total shey_ok chey_total chey_ok',om)
save('permutation','version within endings best p_raw simulations hits p_scan',pm)
