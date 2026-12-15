from base import *
import sqlite3
rng=np.random.default_rng(2641)
db=sqlite3.connect('astra.sqlite')
def table(n):return pd.read_sql('select * from '+n,db)
d=table('tokens');z=table('observations');p=table('pages');l=table('labels')
res=[];cases=[]
for (tag,t),u in p.groupby(['tag','test']):
 for mode in ['actual','other']:
  vals=np.zeros(2000)
  n=0
  for (h,sec),g in u.groupby(['hand','sec']):
   if g.sheet.nunique()<2:continue
   text={page:set(b.word) for page,b in d[(d.tag==tag)&d.page.isin(g.page)].groupby('page')}
   for page,b in l[(l.tag==tag)&l.page.isin(g.page)].groupby('page'):
    names=set(b.word); n+=len(names)
    controls=g[g.sheet!=b.sheet.iloc[0]].page
    true=names&text[page]
    if mode=='actual':
     cases.append([tag,t,h,sec,page,len(names),len(controls),len(true),' '.join(sorted(true))])
     vals+=len(true)
    else:vals+=rng.choice([len(names&text[x]) for x in controls],len(vals))
  if mode=='actual':obs=vals[0]
  else:res.append([tag,t,n,obs,vals.mean(),(1+sum(vals>=obs))/2001])
save(res,'tag test label_types hits expected p_high','label_test')
save(cases,'tag test hand sec page labels controls hits words','label_cases')
out=[]
for (tag,t),u in z.groupby(['tag','test']):
 sims=np.zeros((1000,2),int); total=0
 for page,b in u.groupby('page'):
  if b.record.nunique()<2:continue
  # all unordered pairs in same paragraph; shuffle (field,k) together
  a,j=np.triu_indices(len(b),1);use=b.record.values[a]==b.record.values[j]
  a=a[use];j=j[use];total+=len(a)
  ids=np.tile(np.arange(len(b)),(1000,1))
  ids[1:]=rng.permuted(ids[1:],axis=1)
  f=pd.factorize(b.field)[0][ids];k=b.k.values[ids]
  same=f[:,a]==f[:,j]
  sims[:,0]+=same.sum(1);sims[:,1]+=(same&(k[:,a]!=k[:,j])).sum(1)
 for i,typ in enumerate(['repeat','variable']):
  out.append([tag,t,typ,total,sims[0,i],sims[1:,i].mean(),(sims[:,i]>=sims[0,i]).mean()])
save(out,'tag test metric pairs observed expected p_high','repeat_test')
for name in ['label_test','label_cases','repeat_test','validation']:
 read(name).to_sql(name,db,if_exists='replace',index=False)
print(db.execute('pragma integrity_check').fetchone())
db.close()
