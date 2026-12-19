import pandas as pd
a=pd.read_csv("pred.tsv",sep="\t");a=a[(a.train=='M')&(a.test=='T')&(a.model=='pf_rel')].copy()
a["call"]=a.prob>=.5
for t,b in a.groupby('trans'):
 print(t,b.groupby(['call','pf']).ratio.agg(['min','max','size']))
 print(b[b.call&(b.start==0)])
 for v in [.5,.6,.7,.8]:
  s=b[(b.pf==1)&(b.ratio<=v)]
  print(v,len(s),s.start.sum())
s=a.pivot(index=['page','line'],columns='trans',values=['start','call']).dropna()
s=s[s[('call','IT')]&s[('call','ZL')]]
print(len(s),s.sum())
s.to_csv('common.tsv',sep='\t')
import re
markers=set();pending=False
for line in open('../ZL3b-n.txt',encoding='latin1'):
 if re.match(r'^<f[^.>]+>',line):pending=False
 if re.match('# (Light|Dark).*star',line,re.I):pending=True
 m=re.match(r'^<(f[^.]+)\.(\d+),.P',line)
 if m:
  if pending:markers.add((m[1],int(m[2])))
  pending=False
b=a[a.trans=='ZL'].set_index(['page','line'])[['sheet','start']].copy()
b['star']=[int(k in markers) for k in b.index]
s=b.loc[s.index].copy()
s["IT_start"]=a[a.trans=='IT'].set_index(['page','line']).loc[s.index,'start']
print(s.sum(numeric_only=True),s.groupby('sheet').star.agg(['size','sum']))
s.to_csv('common.tsv',sep='\t')
