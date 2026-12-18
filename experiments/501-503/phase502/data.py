import re,random,csv,collections,itertools,math
from pathlib import Path
C=collections.Counter
def save(f,h,r):
 with open(f+'.csv','w',encoding='utf-8-sig') as file:
  w=csv.writer(file,delimiter=';');w.writerow(h.split());w.writerows(r)
A,B,O,P='qotain qokeedy okal polaiin'.split()
def read(v,split=True):
 t='';d=[]
 for l in Path('../phase432/'+v+'-n.txt').read_text().splitlines():
  if re.match(r'<f\w+>',l):
   meta=dict(re.findall(r'\$(\w)=(\w)',l));t=meta.get('Q','?')+meta.get('B','?');h=meta.get('H','?')
  m=re.match(r'<(f\w+\.\d+),.P.>\s*(.*)',l)
  if not m:continue
  addr,x=m.groups();p='<%>' in x
  if (change:=re.search(r"<@H=([0-9])>",x)):h=change[1]
  x=re.sub('<[^>]*>','',x.replace('<->','.? .'))
  words=[w if re.fullmatch('[a-z]+',w) else '?' for w in re.split('[.,]' if split else r'\.',x) if w]
  for i,w in enumerate(words):
   a,b,c,e=(['^']*2+words+['$']*2)[i:i+2]+(words+['$']*2)[i+1:i+3]
   d.append((w,h,t,addr,i+1,p and i==0,b,c,a,e))
 return d
def ok(x):return x not in '?^$'
