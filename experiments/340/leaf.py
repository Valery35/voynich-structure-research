import pandas as pd,numpy as np
from collections import Counter
d=pd.read_table('tokens.tsv');rng=np.random.default_rng(340);N=4999
s=[];e=[]
for t,g in d[d.start.eq(1)].groupby('t'):
 blocks=[]
 for page,z in g.groupby(g.page.str.extract('^(f[0-9]+)',expand=False)):
  seq=[(str(i[0])+'.'+str(i[1]),h.w.iloc[0],set(h.w.iloc[1:])) for i,h in z.groupby(['page','line']) if h.pos.iloc[0]==1]
  if len(seq)>=2:blocks.append((page,z.sheet.iloc[0],seq))
 for pref in ['p','pch','pcho','t','tch','k','f','q','o','d','s','y']:
  for scope in ['all','other']:
   vals=np.zeros(N+1,int);n=0;avail=0
   for page,sh,seq in blocks:
    if scope=='other' and sh=='T5':continue
    for line,w,_ in seq:
     if not w.startswith(pref) or len(w)<len(pref)+3:continue
     n+=1;x=w[len(pref):];poss=[(i,v) for i,v,a in seq if i!=line];hit=[(i,v) for i,v,a in seq if i!=line and x in a]
     if hit:
      avail+=1
      if scope=='all':e.append([t,page,sh,line,w,pref,x,','.join(str(i)+'='+v for i,v in hit)])
    h=np.array([[int(v.startswith(pref) and w.startswith(pref) and len(w)>=len(pref)+3 and w[len(pref):] in a and line!=i) for i,v,a in seq] for line,w,_ in seq])
    if not any(v.startswith(pref) for _,v,_ in seq):continue
    vals[0]+=h.sum()
    # assign complete tails to starts, retaining distinct source and target opening positions
    lookup=np.array([[int(w.startswith(pref) and len(w)>=len(pref)+3 and w[len(pref):] in a) for i,v,a in seq] for line,w,_ in seq])
    choose=np.array([v.startswith(pref) for _,v,_ in seq])
    k=len(seq)
    perm=rng.random((N,k)).argsort(axis=1)
    vals[1:]+=(lookup.sum(axis=0)[perm[:,choose]].sum(axis=1)-lookup[np.arange(k)[choose],perm[:,choose]].sum(axis=1))
   s.append([t,pref,scope,n,avail,vals[0],vals[1:].mean(),(vals>=vals[0]).mean()])
pd.DataFrame(s,columns='t prefix scope sources any_echo matched_pairs mean tail'.split()).to_csv('leaf_echo.tsv',sep='\t',index=False)
pd.DataFrame(e,columns='t page sheet line word prefix rest hits'.split()).to_csv('leaf_cases.tsv',sep='\t',index=False)
