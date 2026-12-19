from base import *
from itertools import chain
import random
def typ(D,p,a,b):
 W=words(D,p,a,b)
 adjacent=any(x==y and clean(x) for l in W for x,y in zip(l,l[1:]))
 gap=any(x in l[j+2:j+5] and clean(x) for l in W for j,x in enumerate(l))
 return int(adjacent)+int(gap)*2
def segment(D,p,a):
 n=a
 while (p,n) in D:
  if D[p,n]['end']:return n,'end'
  if (p,n+1) not in D:return n,'gap'
  if D[p,n+1]['start']:return n,'next'
  n+=1
def field(w):
 return [w in labels['P'],w in labels['M'],prop(w),qty(w),pf(w)]
def describe(D,p,a,b):
 return [[i,' '.join(D[p,i]['w']) if (p,i) in D else '—'] for i in range(a,b+1)]
cards=[];samples=[];freq=Counter();hits=defaultdict(list)
herbs=defaultdict(list)
for (p,i),r in L.items():
 if (p,i) not in U:continue
 if r['h']!='3' and re.search(r'^f\d+[rv]',p) and int(re.search(r'\d+',p)[0])<=66:
  for w in set(r['w'])&set(U[p,i]['w'])&set(labels['P']):herbs[w].append(f'{p}.{i}')
for ix,r in enumerate(A,1):
 p=r['page'];n=int(r['line']);j,x=segment(L,p,n);k,y=segment(U,p,n)
 st=[i for i in range(n+1,j+1) if L[p,i]['star']]
 agreed=j==k and x==y=='end' and r['IT_start']=='1'
 strict=agreed and not st
 end=min([j,k]+[t-1 for t in st])
 id=f'{p}.{n}';z=typ(L,p,n,end);it=typ(U,p,n,end)
 flds=[defaultdict(list) for _ in range(5)]
 for i,c in enumerate(both(p,n,end),n):
  for w in c:
   for target,ok in zip(flds,field(w)):
    if ok:target[w].extend([i]*c[w])
 if strict:samples.append((p,n,end,r['sheet']))
 for w in set(flds[0])|set(flds[1]):hits[w].append(id)
 freq.update(set(sum(both(p,n,end),Counter())))
 cards.append(dict(num=ix,id=id,p=p,a=n,b=j,c=k,core=end,sheet=r['sheet'],star=int(r['star']),inner=st,agree=agreed,strict=strict,gap=y=='gap',type=z,it=it,fields=flds,L=describe(L,p,n,j),U=describe(U,p,n,k),open=' '.join(L[p,n]['w'][:3])))
print('strict',len(samples),'agreed',sum(c['agree'] for c in cards),'st',sum(bool(c['inner']) for c in cards),'lines',sum(len(c['L']) for c in cards))
for sub in [cards,[c for c in cards if c['strict']]]:
 print(len(sub),Counter(c['type'] for c in sub),sum(c['type']==c['it'] for c in sub),[sum(bool(c['fields'][i]) for c in sub) for i in range(5)])
 for i in [0,1]:
  print('exclusive',sum(any(w not in labels[['M','P'][i]] for w in c['fields'][i]) for c in sub))
 print('both',sum(any(w not in labels['M'] for w in c['fields'][0]) and any(w not in labels['P'] for w in c['fields'][1]) for c in sub))
print('rare',[(w,hits[w]) for w in sorted(hits) if len(hits[w])<3 and w in labels['P'] and herbs[w]])
print('same',[(w,len(hits[w])) for w in sorted(hits) if w in labels['P'] and w in labels['M']])
print('useful',[(c['id'],list(c['fields'][0]),list(c['fields'][1])) for c in cards if c['strict'] and any(len(hits[w])<=3 for w in c['fields'][0]) and c['fields'][1]])
save('catalog',[['index','address','sheet','ZL_end','IT_end_or_gap','core_end','star','inner','strict','type_ZL','type_IT','opening','pharmacy','baths','ch_sh','an_series','pf']]+[[*[c[x] for x in 'num id sheet b c core star inner strict type it open'.split()],*[' '.join(f'{w}@{",".join(map(str,ls))}' for w,ls in f.items()) for f in c['fields']]] for c in cards])
save('lines',[['address','trans','line','text']]+[[c['id'],t,i,w] for c in cards for t in ['L','U'] for i,w in c[t]])
save('links',[['form','pharma','baths','early_1_66_other_hands','entries']]+[[w,*[' '.join(labels[k].get(w,[])) for k in ['P','M']],' '.join(herbs[w]),' '.join(hits[w])] for w in sorted(hits)])
Path('data.json').write_text(json.dumps(dict(cards=cards,labels=labels,herbs=herbs,hits=hits),ensure_ascii=False))
