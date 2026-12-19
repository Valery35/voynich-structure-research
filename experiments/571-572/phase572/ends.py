from base import *
C=json.load(open('data.json'))['cards']
used={(c['p'],i) for c in C for t in 'LU' for i,s in c[t]}
out=[['class','trans','subset','lines','observed','expected','q025','q975','two_sided']]
for cl in ('N','other-n'):
 for t,D in [('L',L),('U',U)]:
  groups=defaultdict(list)
  for k,r in D.items():
   if k not in L or k not in U:continue
   h=L[k]['h'];b=L[k]['b'][0]
   if b=='T':
    if k in used or h!='3':continue
    g='T-rest'
   elif h=='2' and b=='M':g='2-M'
   else:g=h+'-other'
   if h not in list('12345'):continue
   w=r['w']
   if len(w)>3:groups[g].append([int(bool(qty(x)) if cl=='N' else clean(x) and x.endswith('n') and not qty(x))+2*int(prop(x)) for x in w])
  for g,ls in sorted(groups.items()):
   R=np.random.default_rng(572)
   def score(a):return np.sum((a[:,:-1]==1)&(a[:,1:]==2),axis=1)
   dist=np.zeros(1999);k=0
   for l in ls:
    if not (1 in l and 2 in l):continue
    k+=score(np.array([l]))[0]
    a=np.tile(l,(len(dist),1));a[:,1:-1]=R.permuted(a[:,1:-1],axis=1)
    dist+=score(a)
   out.append([cl,t,g,len(ls),k,round(dist.mean(),2),*np.quantile(dist,[.025,.975]),min(1,2*(1+min(sum(dist<=k),sum(dist>=k)))/2000)])
save('ends',out)
