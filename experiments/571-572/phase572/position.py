from base import *
import random
cards=json.load(open('data.json'))['cards']
rows=[['trans','sheet','n_pairs','expected','q025','q975','two_sided','most_common']]
matches=[['trans','sheet','address','line','pair']]
for T in ['L','U']:
 rng=random.Random(573)
 for sheet in ['ALL']+sorted(set(c['sheet'] for c in cards)):
  strata=defaultdict(list);pairs=Counter()
  for c in cards:
   if not c['strict'] or sheet not in ['ALL',c['sheet']]:continue
   for i,s in c[T]:
    W=s.split()
    for j,(x,y) in enumerate(zip(W,W[1:])):
     strata[c['sheet'],len(W),j].append((int(bool(qty(x))),int(prop(y))))
     if qty(x) and prop(y):
      pairs[x+' '+y]+=1
      if sheet=='ALL':matches.append([T,c['sheet'],c['id'],i,x+' '+y])
  est=np.zeros(9999);R=np.random.default_rng(576)
  for a in strata.values():
   n,m=map(sum,zip(*a))
   if n and m:est+=R.hypergeometric(m,len(a)-m,n,len(est))
  k=sum(pairs.values())
  rows.append([T,sheet,k,round(est.mean(),2),*np.quantile(est,[.025,.975]),min(1,2*(1+min(sum(est<=k),sum(est>=k)))/10000),pairs.most_common(3)])
save('position',rows);save('pairs',matches)
