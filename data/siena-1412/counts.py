import re, csv, hashlib, urllib.request
from pathlib import Path
from collections import Counter,defaultdict
def save(n,r):
 with open(n+'.tsv','w',encoding='utf-8-sig',newline='') as f:csv.writer(f,delimiter='\t').writerows(r)
sources=[['URL','SHA256']]
def get(name):
 url='https://www.voynich.nu/data/'+name+'-n.txt'
 p=Path(name)
 data=p.read_bytes() if p.exists() else urllib.request.urlopen(url).read()
 sources.append([url,hashlib.sha256(data).hexdigest()])
 return data.decode('latin1')
def parse(src):
 meta={};labels=defaultdict(list);lines={};entries={};starts=[];loci={}
 for l in get(src).splitlines():
  m=re.match(r'<(f\w+)> +<!',l)
  if m:
   f=m[1];meta[f]=dict(re.findall(r'\$(\w)=(\S)',l));key=None;continue
  m=re.match(r'<(f\w+)\.(\d+),.(\w\w)>\s*(.*)',l)
  if not m:continue
  f,j,k,x=m.groups();id=f+'.'+j;d=meta[f]
  raw=re.sub(r'<![^>]*>|<%>|<\$>','',x).replace('<->','.')
  if k.startswith('L'):
   if re.fullmatch('[a-z]+',raw):labels[k].append((id,raw))
   if f=='f77r':loci[id]=(k,raw)
  if not k.startswith('P'):continue
  words=[w for w in raw.split('.') if re.fullmatch('[a-z]+',w)]
  lines[id]=words
  if '<%>' in x:starts.append((id,raw.split('.')[0]))
  if d['Q']=='T' and d['I']=='S':
   if '<%>' in x or key is None:
    key=id;entries[key]=[]
   entries[key].append(id)
 return meta,labels,lines,entries,starts,loci
def page(id):return id.split('.')[0]
def number(id):return int(id.split('.')[1])
R=[['version','page','lines','tokens','qokedy','okaiin','qokedy_lines_at_least_two','okaiin_lines_at_least_two']]
for src in ['ZL3b','IT2a']:
 m,L,W,E,S,D=parse(src)
 for f in ['f75r','f77r','f78r','f83v','f107v','f113v','Q13','Q20']:
  rows=[w for k,w in W.items() if page(k)==f or (f=='Q13' and m[page(k)]['Q']=='M') or (f=='Q20' and m[page(k)]['Q']=='T' and m[page(k)]['I']=='S')]
  r=[src,f,len(rows),sum(map(len,rows))]+[sum(w.count(t) for w in rows) for t in ('qokedy','okaiin')]+[sum(w.count(t)>=2 for w in rows) for t in ('qokedy','okaiin')]
  print(r);R.append(r)
save('forms',R);save('sources',sources)
