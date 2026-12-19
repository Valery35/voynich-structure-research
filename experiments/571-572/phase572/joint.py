from base import *
C=json.load(open('data.json'))['cards']
def flags(c):
 p,m=c['fields'][:2]
 return int(any(x not in labels['M'] for x in p)),int(any(x not in labels['P'] for x in m))
rows=[['subset','bin_words','both','expected','q025','q975','two_sided']]
for subset,S in [('all',C),('strict',[c for c in C if c['strict']])]:
 for wid in [10,20,1000]:
  rng=np.random.default_rng(572)
  d=defaultdict(list)
  for c in S:
   n=sum(len(s.split()) for i,s in c['L'] if i<=c['core'])
   d[c['sheet'],n//wid].append(flags(c))
  dist=np.zeros(9999);v=sum(flags(c)==(1,1) for c in S)
  for a in d.values():
   x,y=map(sum,zip(*a))
   if x and y:dist+=rng.hypergeometric(x,len(a)-x,y,len(dist))
  rows.append([subset,wid,v,round(dist.mean(),2),*np.quantile(dist,[.025,.975]),min(1,2*(1+min(sum(dist<=v),sum(dist>=v)))/10000)])
save('joint',rows)
save('groups',[['address','link_group','P_only','M_only','common','pairs_in_both']]+[[c['id'],sum(x*2**i for i,x in enumerate(flags(c))),' '.join(w for w in c['fields'][0] if w not in labels['M']),' '.join(w for w in c['fields'][1] if w not in labels['P']),' '.join(sorted(set(c['fields'][0])&set(c['fields'][1]))),' | '.join(sorted(set.intersection(*[{str(n)+' '+x+' '+y for n,s in c[t] if n<=c['core'] for x,y in zip(s.split(),s.split()[1:]) if qty(x) and prop(y)} for t in 'LU'])))] for c in C])
