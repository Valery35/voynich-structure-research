import re,csv,collections as c,hashlib,urllib.request,pathlib
panels={'f'+x.split()[0]:x.split()[1] for x,*_ in list(csv.reader(open('zodiac.csv',encoding='utf-8-sig')))[1:]}
for version in ['ZL3b-n','IT2a-n']:
 path=pathlib.Path(version+'.txt')
 if not path.exists():urllib.request.urlretrieve('https://www.voynich.nu/data/'+path.name,path)
 print(version,hashlib.sha256(path.read_bytes()).hexdigest())
 rows=[]
 for line in path.read_text(encoding='utf-8-sig').splitlines():
  m=re.match(r'<(f\w+)\.(\d+),(.L[zf])>\s*(.*)',line)
  if not m:continue
  p,n,t,s=m.groups()
  s=re.sub('<[^>]*>','',s).strip()
  rows.append([p+'.'+n,panels.get(p,'-'),t,s,s if re.fullmatch('[a-z]+(?:[.][a-z]+)*',s) else ''])
 with open(version+'.csv','w',encoding='utf-8-sig') as file:
  w=csv.writer(file);w.writerow(['locus','sign','type','text','strict']);w.writerows(rows)
 print(c.Counter(r[0].split('.')[0] for r in rows if r[2][1:]=='Lz'))
 for strict in (True,False):
  z=c.defaultdict(set);ph=set();counts=c.Counter()
  for locus,sign,t,s,v in rows:
   if not strict:v=re.sub('[^a-z]','',re.sub(r'\[([^]:]+):[^]]*\]',r'\1',s))
   if not v:continue
   counts[t[1:]]+=1
   if t[1:]=='Lz':z[v].add(sign)
   else:ph.add(v)
  print(strict,counts,len(z),c.Counter(map(len,z.values())),sorted(z.keys()&ph),[(v,len(k)) for v,k in z.items() if len(k)>=3])
def read(p):
 return {l:(s,t,v) for l,s,t,raw,v in list(csv.reader(open(p+'.csv',encoding='utf-8-sig')))[1:] if v}
a,b=map(read,['ZL3b-n','IT2a-n'])
with open('pairs.csv','w') as f:
 w=csv.writer(f);w.writerow(['form','Lz','Lf'])
 for l,(s,t,v) in a.items():
  if t[1:]=='Lz' and a[l]==b.get(l):
   for j,(z,t2,v2) in a.items():
    if t2[1:]=='Lf' and v==v2 and a[j]==b.get(j):w.writerow([v,l,j])
from math import comb
ph={v for l,(s,t,v) in a.items() if t[1:]=='Lf' and b.get(l)==a[l]}
z=[(s,v) for l,(s,t,v) in a.items() if t[1:]=='Lz' and b.get(l)==a[l]]
N=len(z);K=sum(v in ph for s,v in z)
print('agreed Z',N,'matched',K,'distinct',len(ph&{v for s,v in z}),'agreed Lf',sum(t[1:]=='Lf' and b.get(l)==a[l] for l,(s,t,v) in a.items()))
for sign in dict.fromkeys(panels.values()):
 vs=[v for s,v in z if s==sign];print(sign,len(vs),sum(v in ph for v in vs),round(comb(N-K,len(vs))/comb(N,len(vs)),3))
