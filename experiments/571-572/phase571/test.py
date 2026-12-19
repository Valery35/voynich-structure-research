from pathlib import Path
import numpy as np, csv, re
from collections import defaultdict
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from hashlib import sha256
out=[];pred=[];audit=[]
for tag,src in [('ZL','ZL3b-n'),('IT','IT2a-n'),('split','ZL3b-n')]:
 path=Path('../'+src+'.txt')
 print(tag,sha256(path.read_bytes()).hexdigest())
 rows={};width=defaultdict(list)
 for line in path.read_text('latin1').splitlines():
  if re.match(r'^<f[^.>]+>',line):
   meta=dict(re.findall(r'\$(\w)=([^ >]+)',line));h=meta.get('H','?')
  m=re.match(r'^<(f[^.]+)\.(\d+),.P(.)>\s*(.*)',line)
  if not m:continue
  p,n,c,s=m.groups();n=int(n)
  if '<@H=' in s:h=re.search('<@H=(.)',s)[1]
  g='T' if meta.get('Q')=='T' and meta.get('I')=='S' and h=='3' else 'M' if h=='2' and re.fullmatch('f(7[5-9]|8[0-4])[rv]',p) else h
  w=[v for v in re.split(r'<->|[.,]' if tag=='split' else r'<->|\.',re.sub(r'<[!@][^>]*>|<[%$]>','',s).strip()) if v]
  rows[p,n]=(g,meta.get('Q','?')+'-'+meta.get('B',p),w,'<%>' in s,'<$>' in s)
  if w:width[p].append(len(w))
 data=[]
 for (p,n),(g,b,w,start,end) in rows.items():
  if g not in ['T','M'] or not w or (p,n-1) not in rows:continue
  old,_,prev,_,done=rows[p,n-1]
  if old!=g:continue
  l=len(prev);med=np.median(width[p]);q=l/med
  data.append((p,n,g,b,int(start or done),int(any('p'in v or 'f'in v for v in w)),l,q))
 G=np.array([r[2] for r in data]);B=np.array([r[3] for r in data])
 y,f,l,q=np.array([r[4:] for r in data]).T
 for source,target in [('T','T'),('T','M'),('M','M'),('M','T')]:
  use=G==target
  for model,x in [('pf',f),('absolute',l),('relative',q),('pf_abs',np.c_[f,l]),('pf_rel',np.c_[f,q])]:
   x=x.reshape(len(y),-1);pr=np.zeros(len(y))
   for b in sorted(set(B[use])):
    tr=(G==source)&(B!=b);te=use&(B==b)
    pr[te]=LogisticRegression(C=1,solver='liblinear',intercept_scaling=10).fit(x[tr],y[tr]).predict_proba(x[te])[:,1]
   for b in ['all']+sorted(set(B[use])):
    take=use if b=='all' else use&(B==b)
    t=y[take];v=pr[take];u=v>=.5;tp=int(t@u);fp=int(sum(u))-tp;fn=int(sum(t))-tp
    out.append([tag,source,target,model,b,len(t),int(sum(t)),tp,fp,fn,round(2*tp/(2*tp+fp+fn),4),round(average_precision_score(t,v),4)])
   for i in np.flatnonzero(use):pred.append([tag,source,model,*data[i],round(pr[i],6)])
 for k in ['M','T']:
  v=G==k;print(k,len(l[v]),np.median(l[v]),int(y[v].sum()),int(y[v]@f[v]),int(f[v].sum()))
for file,cols,records in [('scores','trans train test model sheet N starts TP FP FN F1 AP',out),('pred','trans train model page line test sheet start pf words ratio prob',pred)]:
 with open(file+'.tsv','w') as stream:
  writer=csv.writer(stream,delimiter='\t');writer.writerow(cols.split());writer.writerows(records)
