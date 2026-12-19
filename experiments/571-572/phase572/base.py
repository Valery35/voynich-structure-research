from pathlib import Path
import csv,re,json
from collections import Counter,defaultdict
import numpy as np
def save(f,rows):
 with open(f+'.tsv','w') as stream:csv.writer(stream,delimiter='\t',lineterminator='\n').writerows(rows)
def read(f):return list(csv.DictReader(open(f+'.tsv'),delimiter='\t'))
def clean(w):return bool(re.fullmatch('[a-z]+',w))
def degree(w):
 m=re.fullmatch('([a-z]*a)(i{0,3})n',w)
 if m:return m[1]+'I',len(m[2])
 m=re.fullmatch('([a-z]*?)(e{1,3})dy',w)
 if m and not m[1].endswith('e'):return m[1]+'E',len(m[2])
def prop(w):return bool(re.fullmatch('[cs]he{1,2}d?y',w))
def qty(w):return bool(re.fullmatch('[a-z]*ai{0,3}n',w))
def pf(w):return 'p'in w or 'f'in w
def parse(src):
 L={};lab={'P':defaultdict(list),'M':defaultdict(list)};st=False
 for line in Path('../'+src+'.txt').read_text('latin1').splitlines():
  if re.match(r'^<f[^.>]+>',line):
   meta=dict(re.findall(r'\$(\w)=([^ >]+)',line));h=meta.get('H','?');st=False
  if re.match(r'# (Light|Dark).*star',line,re.I):st=True
  m=re.match(r'^<(f[^.]+)\.(\d+),.([PL])(.?)>\s*(.*)',line)
  if not m:continue
  p,n,k,c,s=m.groups();n=int(n)
  if '<@H=' in s:h=re.search('<@H=(.)',s)[1]
  W=[w for w in re.split(r'<->|\.',re.sub(r'<[!@][^>]*>|<[%$]>','',s).strip()) if w]
  reg='P' if meta.get('I')=='P' else 'M' if meta.get('Q')=='M' else '-'
  if k=='L':
   if reg!='-' and len(W)==1 and clean(W[0]):lab[reg][W[0]].append(p+'.'+str(n))
   continue
  L[p,n]=dict(h=h,b=meta.get('Q','?')+'-'+meta.get('B',p),t=meta.get('Q')=='T' and meta.get('I')=='S',start='<%>' in s,end='<$>' in s,w=W,star=st,raw=s)
  st=False
 return L,lab
A=read('../phase571/common')
L,P=parse('ZL3b-n');U,Q=parse('IT2a-n')
def span(D,p,n):
 j=n
 while (p,j) in D:
  if D[p,j]['end']:return j,'end'
  if (p,j+1) not in D:return j,'edge'
  if D[p,j+1]['start']:return j,'next'
  j+=1
def words(D,p,a,b):return [D[p,i]['w'] for i in range(a,b+1) if (p,i) in D]
def both(p,a,b):
 return [Counter(x for x in L[p,i]['w'] if clean(x))&Counter(U.get((p,i),{}).get('w',[])) for i in range(a,b+1)]
labels={k:{w:sorted(set(P[k][w])&set(Q[k][w])) for w in set(P[k])&set(Q[k]) if len(w)>=4 and set(P[k][w])&set(Q[k][w])} for k in P}
if __name__=='__main__':
 t=Counter();c=Counter();un=Counter()
 for r in A:
  p=r['page'];n=int(r['line']);j,x=span(L,p,n);k,y=span(U,p,n)
  t[x,y,j==k]+=1
  if j!=k or x!='end':print(p,n,j,x,k,y)
  w=sum(both(p,n,j),Counter());c.update(w.keys())
  un[j-n+1]+=1
 print(t,un)
 for k in labels:print(k,len(labels[k]),[(x,n) for x,n in c.most_common() if x in labels[k]][:45])
 print('control',[(p,i) for p,i in L if 'cpheor' in L[p,i]['w']])
