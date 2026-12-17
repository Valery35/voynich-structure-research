import pandas as pd,numpy as np
d=pd.read_table('tokens.tsv',keep_default_na=False)
d['first']=d.pos.eq(1);d['last']=d.pos.eq(d['size'])
d['opening']=d['first']&d.start.eq(1)
d['continuation']=d['first']&d.start.eq(0)
d['closing']=d['last']&d.end.eq(1)
def save(x,f):x.to_csv(f+'.tsv',sep='\t',index=False)
rules={'pcho':d.w.str.startswith('pcho'),'pche':d.w.str.startswith('pche'),'po':d.w.str.startswith('po'),'p_other':d.w.str.startswith('p')&~d.w.str.startswith(('pcho','pche','po')),'fo':d.w.str.startswith('fo'),'qo':d.w.str.startswith('qo'),'daiin':d.w.eq('daiin'),'dain':d.w.eq('dain'),'aiin':d.w.eq('aiin'),'am$':d.w.str.endswith('am'),'ar$':d.w.str.endswith('ar'),'ary$':d.w.str.endswith('ary'),'olK':d.w.isin(['olkain','olkaiin']),'oK':d.w.isin(['okain','okaiin']),'pchodain':d.w.eq('pchodain'),'all':d.w!=''}
a=[];b=[];c=[]
for t,g in d.groupby('t'):
 for part,v in [('all',g),('outside',g[~g.sheet.isin(['T5','M3','M2'])]),*g.groupby('hand'),*g.groupby('cur')]:
  for rule,m in rules.items():
   r=v[m.loc[v.index]]
   if len(r):a.append([t,part,rule,len(r),r.sheet.nunique(),r.opening.sum(),r.continuation.sum(),r['last'].sum(),r.closing.sum(),r.start.sum()])
 for (page,line),u in g[g.start==1].groupby(['page','line']):
  if u.pos.min()!=1:continue
  w=u.w.iloc[0];b.append([t,page,line,u.sheet.iloc[0],w,w.startswith('pcho'),'olkeedy' in u.w.values,'okeedy' in u.w.values,' '.join(u.w)])
save(pd.DataFrame(a,columns='t subset rule n sheets openings continued last closes on_open_line'.split()),'summary')
r=pd.DataFrame(b,columns='t page line sheet first pcho olkeedy okeedy words'.split());save(r,'starts')
save(d[d.w.isin(['pchodain','pchoraiin','olkeedy'])|d.w.str.startswith('pcho')],'examples')
q=[]
for t,g in d.groupby('t'):
 for part,h in [('all',g),('outside',g[~g.sheet.isin(['T5','M3','M2'])])]:
  for name,m in [('a_other',h.w.str.startswith('a')&h.w.ne('aiin')),('p_not_pcho',h.w.str.startswith('p')&~h.w.str.startswith('pcho')),('m_not_am',h.w.str.endswith('m')&~h.w.str.endswith('am')),('pcho',h.w.str.startswith('pcho')),('daiin',h.w.eq('daiin')),('am',h.w.str.endswith('am')),('all',h.pos>0)]:
   u=h[m];q.append([t,part,name,len(u),u.opening.sum(),u.continuation.sum(),u['last'].sum(),u.closing.sum()])
save(pd.DataFrame(q,columns='t subset form n opens continues last closes'.split()),'controls')
save(r[r.page.isin(['f112r','f112v','f115v'])].drop(columns='words'),'openings')
for tag,g in r[r.page=='f112v'].groupby('t'):
 assert set(g[g.pcho].line)==set(g[g.olkeedy].line)=={15,20,27}
