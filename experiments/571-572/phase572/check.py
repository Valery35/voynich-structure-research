from base import *
import random
cards=json.loads(Path('data.json').read_text())['cards']
def tag(w):
 if qty(w):return 'N'
 if prop(w):return 'H'
 a=w in labels['P'];b=w in labels['M']
 return 'P' if a and not b else 'M' if b and not a else '-'
pairs='PN NP MN NM HN NH PM MP NN HH'.split()
rows=[['trans','test','actual','mean','q025','q975','p_two']]
for T in ['L','U']:
 rng=random.Random(572)
 groups=[[[ (w if clean(w) else '',tag(w)) for w in s.split()] for i,s in c[T]] for c in cards if c['strict']]
 runs=[]
 for trial in range(1000):
  cnt=Counter()
  for g in groups:
   adj=gap=False
   for l in g:
    if trial:
     z=l[1:];rng.shuffle(z);l=l[:1]+z
    s=''.join(x[1] for x in l)
    for x,y in zip(s,s[1:]):
     if '-' not in (x,y):cnt[x+y]+=1
    w=[x[0] for x in l]
    for j,x in enumerate(w):
     if x and j+1<len(w):
      if x==w[j+1]:adj=True
      if x in w[j+2:j+5]:gap=True
   cnt['adj']+=adj;cnt['gap']+=gap
  runs.append([cnt[x] for x in pairs+['adj','gap']])
 for key,v in zip(pairs+['adj','gap'],np.array(runs).T):
  x=v[0];a=v[1:];rows.append([T,key,x,round(a.mean(),2),*np.quantile(a,[.025,.975]),min(1,2*(1+min(sum(a<=x),sum(a>=x)))/1000)])
save('checks',rows)
