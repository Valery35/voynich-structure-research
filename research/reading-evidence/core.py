import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, re,csv,hashlib,urllib.request,zipfile,io,itertools
from pathlib import Path
from collections import Counter,defaultdict
def write(name,cols,rows):
 with open(name+'.tsv','w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h,delimiter='\t');w.writerow(cols.split());w.writerows(rows)
def read(file):return list(csv.DictReader(open(file),delimiter='\t' if file.endswith('tsv') else ','))
def parse(src,h):
 f=Path(src+'-n.txt')
 if not f.exists():f.write_bytes(urllib.request.urlopen('https://www.voynich.nu/data/'+f.name).read())
 assert hashlib.sha256(f.read_bytes()).hexdigest()==h
 d={}
 for line in f.read_bytes().decode('latin1').splitlines():
  m=re.match(r'<(f\w+)\.(\d+),.(\w\w)>\s*(.*)',line)
  if m:
   p,i,t,x=m.groups()
   a=re.sub('<[^>]*>','',x.replace('<->','.').replace('<~>','.')).strip('.').split('.')
   d[p,int(i)]=t,[w if re.fullmatch('[a-z]+',w) else '?' for w in a]
 return d
Z=parse('ZL3b','bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc')
I=parse('IT2a','7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5')
def lines(p):return sorted(i for a,i in Z if a==p and Z[a,i][0].startswith('P'))
H=list(dict.fromkeys(r['panel']for r in csv.DictReader(open('audience.tsv',encoding='utf-8-sig'),delimiter='\t')))
K=[];q=[]
for s in csv.DictReader(open('stars.tsv',encoding='utf-8-sig'),delimiter='\t'):
 K.append(s['star']);p=K[-1].split('#')[0];q.append([(p,i)for i in lines(p) if int(s['start'])<=i<=int(s['end'])])
h=[[(p,i) for i in lines(p)] for p in H]
print('no prose',[p for p,x in zip(H,h) if not x])
print('loci',len(H),len(K),len(sum(q,[])),sum(1 for l in sum(q,[]) if l not in I))
def tokens(l,D):
 if D is None:return list(Counter(tokens(l,Z)).__and__(Counter(tokens(l,I))).elements())
 return D.get(l,('',[]))[1]
def bag(ls,D=None):return set(w for l in ls for w in tokens(l,D)) - {'?'}
A=list(map(bag,h));B=list(map(bag,q))
def index(bags):
 d=defaultdict(set)
 for i,b in enumerate(bags):
  for w in b:d[w].add(i)
 return d
a=index(A);b=index(B)
def edges(ls,D):
 return {(x,y) for l in ls for x,y in zip(tokens(l,D),tokens(l,D)[1:]) if '?' not in (x,y)}
def score(X,B):
 from scipy.sparse import csr_matrix
 allbags=X+B;v=index(allbags);N=len(allbags)
 ii=[];jj=[];z=[]
 for j,s in enumerate(v.values()):
  ii.extend(s);jj.extend([j]*len(s));z.extend([np.log((N+1)/(len(s)+1))]*len(s))
 m=csr_matrix((z,(ii,jj)),shape=(N,len(v)))
 m=m.multiply(1/np.maximum(np.sqrt(m.multiply(m).sum(1)),1e-10)).tocsr()
 return (m[:len(X)]@m[len(X):].T).toarray()
def common_edges(ls):return edges(ls,Z)&edges(ls,I)
