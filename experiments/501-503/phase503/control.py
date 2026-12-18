from base import *
def shuffle(v,L,scope):
 d=index(subset(corpus(v),L));bins=collections.defaultdict(list)
 for (a,b,c),r in d.items():
  for (g,t,h,f),i,j,w in r:bins[b,{'page':f,'group':L,'hand':h}[scope]].append((a,c,h))
 # discard middle words which cannot contribute a triple occurring three times
 mids=collections.defaultdict(list)
 for (b,_),rows in bins.items():mids[b]+=rows
 masks={b:({s for s,n in C(u[0] for u in rows).items() if n>=3},{s for s,n in C(u[1] for u in rows).items() if n>=3}) for b,rows in mids.items()}
 pools=[]
 for (b,_),rows in bins.items():
  x,y=masks[b]
  indices=[(j,a,h) for j,(a,c,h) in enumerate(rows) if a in x]
  if indices and any(c in y for a,c,h in rows):pools.append((b,indices,[c for a,c,h in rows],y))
 for seed in range(501):
  rnd=random.Random(seed);dct=collections.defaultdict(list)
  for b,indices,tail,y in pools:
   cs=rnd.sample(tail,len(tail)) if seed else tail
   for j,a,h in indices:
    if cs[j] in y:dct[a,b,cs[j]].append(h)
  m=[hs for hs in dct.values() if len(hs)>=3]
  yield [v,L,scope,seed,len(m),sum(len(set(hs))>1 for hs in m),sum(len(hs)>=4 for hs in m)]
if __name__=='__main__':
 save('null','version group scope seed multi cross_multi fourplus',[row for v in ['ZL3b','IT2a'] for L in 'AB' for scope in ['group','hand','page'] for row in shuffle(v,L,scope)])
