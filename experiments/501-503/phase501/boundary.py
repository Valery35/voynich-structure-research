from run import *
out=[];loo=[];pair=[]
for v in ['ZL3b','IT2a']:
 pages=corpus(v)
 for g in ['A','B','H1','H2','B3','H5']:
  sample={key:p for key,p in pages.items() if g in (key[0],'H'+key[2],key[0]+key[2])}
  sheets=sorted({key[1] for key in sample})
  counts=collections.defaultdict(C)
  for (_,t,h,f),page in sample.items():
   prev=None
   for para,w in page:
    for j,b in enumerate(w):
     a=w[j-1] if j else (None if para else prev)
     m=rx.fullmatch(b)
     if a and ok(a) and m:
      for e in [a[-1]]+(['other'] if a[-1]!='n' else []):
       counts[t][bool(j),e,bool(m[1])]+=1
    prev=w[-1]
  for omit in ['none']+sheets:
   c=sum((counts[t] for t in sheets if t!=omit),C())
   rates={}
   for j in [True,False]:
    for e in ['n','l','other']:
     y=c[j,e,True];n=y+c[j,e,False];rates[j,e]=y/n if n else None
     if omit=='none':out.append([v,g,'inside' if j else 'across',e,y,n,rates[j,e]])
   def diff(a,b):
    if None not in [a,b]:return a-b
   loo.append([v,g,omit,diff(rates[1,'n'],rates[0,'n']),diff(rates[0,'n'],rates[0,'other']),diff(rates[1,'n'],rates[1,'l'])])
  if g in ('H2','B3'):
   for hh in '23':
    x=[]
    for j in range(5):
     c=learn(p for (l,t,h,f),p in pages.items() if l=='B' and h==hh and fold[t]!=j)
     for (_,t,h,f),p in sample.items():
      if fold[t]!=j:continue
      for a,k,o in events(p):
       pr=dist(c,a,k,3);i=['-','o','qo'].index(o);x.append((-math.log2(pr[i]),int(pr.index(max(pr))==i)))
    pair.append([v,hh,g,len(x),*[sum(z)/len(z) for z in zip(*x)]])
save('boundary','version group position ending prefix total rate',out)
save('omit','version group omitted drop_n across_n_minus_other inside_n_minus_l',loo)
save('pair','version train_hand test_group n bits accuracy',pair)
