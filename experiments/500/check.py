from data import *
a=[];b=[];c=[];d=[];e=[]
for v in ('ZL3b','IT2a'):
 rows=read(v);lines={};pg={};cnt=C()
 for l,g in itertools.groupby(rows,key=lambda r:r[3]):
  r=list(g);w=[z[0] for z in r];lines[l]=w;h,t=r[0][1:3]
  for j,x in enumerate(w):
   if x=='cthaiin' or w[j:j+3]==[x]*3 and ok(x):a.append([v,h,t,l,x,' '.join(w)])
   if x=='chol' and (not j or w[j-1]!=x):
    n=len(list(itertools.takewhile(lambda y:y==x,w[j:])))
    b.append([v,h,t,l,n,w[j-1] if j else '^',w[j+n] if j+n<len(w) else '$'])
   m=re.fullmatch('(qo|o)?([ktl][a-z]+)',x)
   if m and j and ok(w[j-1]) and t!='G2':
    for k in ('all',h):cnt[k,w[j-1][-1],m[1] or '-']+=1
   if ok(x) and (not j or x!=w[j-1]) and (j+1==len(w) or w[j+1]!=x):pg.setdefault(l,[]).append(x)
 print(v,len(lines),C(r[4] for r in a if r[0]==v),C(r[4] for r in b if r[0]==v))
 for h in ['all',*'12345']:
  for end in 'nlry':
   z=[cnt[h,end,k] for k in ['-','o','qo']];c.append([v,h,end,*z])
   if h=='all':print(end,z)
 for pool in ['line','page']:
  x,y=[C(x for l,words in pg.items() if (l==f if pool=='line' else l.split('.')[0]==f.split('.')[0]) for x in words) for f in ('f8v.8','f47r.7')]
  s=sum(x.values());u=sum(y.values());p=sum((x[k]/s)*(y[k]/u) for k in x)
  print(pool,s,u,p,x&y);d.append([v,pool,s,u,p,' '.join(sorted((x&y).keys()))])
 for tag in ('all','1'):
  for side in ['L','R']:
   for n in [1,2,3]:
    ss=[r for r in b if r[0]==v and (r[1]==tag or tag=='all') and r[4]==n];t=[r[5 if side=='L' else 6] for r in ss if ok(r[5 if side=='L' else 6])]
    e.append([v,tag,side,n,len(t),t.count('cthaiin'),C(t).most_common(5)])
save('triples','version hand bifolium line token text',a)
save('chol','version hand bifolium line copies left right',b)
save('prefix','version hand ending bare o qo',c)
save('null','version scope n1 n2 any_equal common',d)
save('sides','version hand side run readable cthaiin top',e)
