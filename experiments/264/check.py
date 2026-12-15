from base import *
z=read('observations')
out=[]
for (tag,t,page),g in z.groupby(['tag','test','page']):
 if g.record.nunique()<2:continue
 a,b=np.triu_indices(len(g),1)
 gap=g.line.values[b]-g.line.values[a]
 within=g.record.values[a]==g.record.values[b]
 v=(g.field.values[a]==g.field.values[b])&(g.k.values[a]!=g.k.values[b])
 for mode in ['free','distance']:
  n=obs=ex=0
  for i in np.unique(gap) if mode=='distance' else [None]:
   ids=gap==i if i!=None else gap>=0
   if mode=='distance' and (not within[ids].any() or within[ids].all()):continue
   n+=sum(ids&within);obs+=sum(v&ids&within);ex+=v[ids].mean()*sum(ids&within)
  if n:out.append([tag,t,page,g.sheet.iloc[0],g.hand.iloc[0],mode,n,obs,ex,obs-ex])
save(out,'tag test page sheet hand mode n obs ex delta','sensitivity')
w=read('sensitivity')
print(w.query('test==1').groupby(['tag','mode','hand'])[['n','obs','ex','delta']].sum().round(1))
print(w.groupby(['tag','test','mode'])[['obs','ex']].sum())
print(w.query('test==1 and mode=="free"').nlargest(5,'delta'))
print(z[z.record.str.contains('f84v_7$')][['tag','word','k']])
