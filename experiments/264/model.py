from base import *
from itertools import combinations
rng=np.random.default_rng(264)
p=read('paragraphs')
assert p.groupby('sheet').test.nunique().max()==1
loc={(r.tag,r.page,i):(r.para,r.end,r.test) for r in p.itertuples() for i in range(r.para,r.end+1)}
raw=parse();d=raw
d=d[d.kind=='P'].copy()
d['para'],d['end'],d['test']=zip(*(loc.get(k,(-1,-1,-1)) for k in zip(d.tag,d.page,d.line)))
d=d[d.test>=0].copy()
assert (d.test==d.sheet.isin(read('split').query("part=='test'").sheet)).all()
import sqlite3
def export(df,name):
 df.to_csv(name+'.tsv',sep='\t',index=False)
 df.to_sql(name,db,if_exists='replace',index=False)
db=sqlite3.connect('astra.sqlite')
for g in (p,d):
 g['record']=g.tag+'_'+g.page+'_'+g.para.astype(str)
assert p.record.is_unique and set(d.record)==set(p.record)
d['token']=d.record+'_'+d.line.astype(str)+'_'+d.seg.astype(str)+'_'+d.i.astype(str)
assert d.token.is_unique
d['position']=np.select([d.i==0,d.i==d.n-1],['first','last'],'inside')
z=d[d.word.str.fullmatch('.*ai*n')].copy()
z['field']=z.word.str.replace('ai*n$','',regex=True).replace('','Ø')
z['k']=z.word.str.extract('a(i*)n$')[0].str.len()
z['ordinal_hypothesis']=z.k+1
assert set(z.k)==set(range(4))
p['n_values']=p.record.map(z.record.value_counts()).fillna(0).astype(int)
p['n_fields']=p.record.map(z.groupby('record').field.nunique()).fillna(0).astype(int)
p['repeated']=p.n_values>p.n_fields
p['sequence']=p.record.map(z.groupby('record').apply(lambda g:' '.join(f'{r.field}[{r.k}]' for r in g.itertuples()),include_groups=False)).fillna('')
export(p,'records');export(d,'tokens');export(z,'observations')
pages=d[['tag','sheet','page','hand','sec','lang','test']].drop_duplicates()
export(pages,'pages')
print(p.groupby(['tag','test']).agg(total=('record','size'),anyfield=('n_values',lambda x:sum(x>0)),repeated=('repeated','sum')))
# Link only via single-token labels. Test within section and hand.
l=raw.query("kind=='L' and n==1 and word!='?'").copy()
l=l.merge(pages[['tag','page','test']],on=['tag','page'])
l['label']=l.tag+'_'+l.page+'_'+l.line.astype(str)+'_'+l.seg.astype(str)
export(l,'labels')
links=l[['label','tag','page','sheet','word']].merge(d[['record','token','tag','page','sheet','word']],on=['tag','word'],suffixes=('_label','_text'))
links['same_page']=links.page_text==links.page_label
export(links,'links')
# Conditional distribution of k from only other sheets. Hierarchical smoothing.
def counts(g,keys):
 return {k:np.bincount(v.k,minlength=4) for k,v in g.groupby(keys)}
res=[]; preds=[]
for tag,u in z.groupby('tag'):
 tr=u[u.test==0];te=u[u.test==1]
 for cross in [0,1]:
  for h,b in te.groupby('hand'):
   a=tr[tr.hand!=h] if cross else tr
   assert not set(b.sheet)&set(a.sheet)
   cp=counts(a,'position'); ch=counts(a,['position','hand'])
   cf=counts(a,['position','field']); misc=[]
   for r in b.itertuples():
    v=cp[r.position]+1.;v/=v.sum()
    v=ch.get((r.position,h),0)+20*v;v/=v.sum()
    f=cf.get((r.position,r.field),np.zeros(4))
    # Transfer conditional likelihood ratio, shrink infrequent contexts.
    q=cp[r.position]+1.;q/=q.sum()
    w=v*(f/q+20);w/=w.sum()
    vals=[int(f.sum()>0),int(v.argmax()==r.k),int(w.argmax()==r.k),np.log2(w[r.k]/v[r.k])]
    misc.append(vals);preds.append([r.token,cross,r.k,v.argmax(),w.argmax(),*vals])
   a1=np.array(misc)
   res.append([tag,cross,h,b.sheet.nunique(),len(b),*a1.sum(axis=0)[:3],a1[:,3].mean()])
save(res,'tag cross hand sheets n known base_hits field_hits bits','validation')
pred=pd.DataFrame(preds,columns='token cross k base predicted known base_hit field_hit bits'.split())
export(pred,'predictions')
s=pred.merge(z[['tag','token','sheet','hand','sec']],on='token')
for key,b in s.groupby(['tag','cross']):
 print(key,len(b),b[['known','base_hit','field_hit','bits']].mean().round(4).to_dict(),sum(b.groupby('sheet').bits.sum()>0))
export(s.groupby(['tag','cross','sheet']).bits.agg(['mean','size']).reset_index(),'by_sheet')
db.executescript('CREATE UNIQUE INDEX record_id ON records(record);CREATE UNIQUE INDEX token_id ON tokens(token);CREATE INDEX field_id ON observations(field,k);CREATE INDEX by_record ON observations(record);')
db.close()
