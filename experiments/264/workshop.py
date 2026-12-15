from base import *
z=read('observations')
out=[]
for tag,u in z.groupby('tag'):
 a=u[u.test==0];t=u[u.test==1]
 def freq(cols):return {key:np.bincount(g.k,minlength=4) for key,g in a.groupby(cols)}
 pooled=freq('position');hand=freq(['position','hand']);field=freq(['position','field']);local=freq(['position','field','hand'])
 def smooth(x,p):
  y=x+20*p
  return y/y.sum()
 for r in t.itertuples():
  b=smooth(pooled[r.position],np.ones(4)/4)
  h=smooth(hand.get((r.position,r.hand),0),b)
  f=smooth(field.get((r.position,r.field),0),b)
  v=smooth(local.get((r.position,r.field,r.hand),0),f)
  for model,p in [('position',b),('hand',h),('field',f),('copy',v)]:
   out.append([tag,r.sheet,r.hand,model,int(p.argmax()==r.k),-np.log2(p[r.k])])
d=pd.DataFrame(out,columns='tag sheet hand model hit loss'.split())
a=d.groupby(['tag','hand','model']).agg(n=('hit','size'),accuracy=('hit','mean'),bits=('loss','mean'))
a.to_csv('workshop.tsv',sep='\t')
print(d.groupby(['tag','model'])[['hit','loss']].mean())
print(a.accuracy.unstack())
print(d.groupby(['tag','sheet','model']).loss.mean().unstack().groupby(level=0).apply(lambda x:(x['copy']<x.field).sum()))
