from prepare import *
import math,itertools,random
def rows(n):return list(csv.DictReader(open(n+'.tsv',encoding='utf8'),delimiter='\t'))
def g(w):
 m=re.search('a(i{0,3})n$',w)
 return len(m[1])+1 if m else 0
A=rows('canon')
def xy(r):return int(r['x']),int(r['y'])
labels=['HD','HM','CD','CM']
def count(v):return [sum((y>x)-(y<x)==k for x,y in v) for k in (-1,0,1)]
U=[]
for p in labels:
 for t in ['explicit','shared']:
  a=[xy(r) for r in A if r['type']==t and r['pair']==p]
  U.append([p,t,len(a),*count(a),a.count((1,2)),sum(x==1 for x,y in a)])
save('profile','pair type n down equal up I_II starts_I',U)
B=rows('pairs')
V=[];K=[]
for t in ('split','strict','IT','ZL'):
 for h in '12345':
  v=[r for r in B if r['tag']==t and r['hand']==h]
  V.append([t,h,len(v),sum(g(r['first'])==1 and g(r['second'])==2 for r in v)])
  for r in v:
   a,b=r['first'],r['second']
   if (g(a),g(b))==(1,2) or (a[:-g(a)-1],b[:-g(b)-1])==('qok','qot'):K.append([*r.values(),g(a),g(b)])
save('inventory','tag hand n I_II',V)
save('anchors',' '.join(B[0])+' x y',K)
E=c.defaultdict(set)
for r in rows('joint_number'):
 if r['tag']!='join':E[r['tag'],r['hand'],r['sheet'],r['page'],r['line'],r['excerpt']].add(r['ending']+r['prefix'])
D=[(t,h,s,p,l,k,next(iter(m)),g(k.split()[0]),g(k.split()[-1])) for (t,h,s,p,l,k),m in E.items() if len(m)==1]
save('units','tag hand sheet page line span cell x y',D)
cells='alch alsh arch arsh'.split()
# order: al ar ch sh. The first grade is thermal in every model.
maps=[a+b for a in ('HC','CH') for b in ('DM','MD')]+[b+a for a in ('HC','CH') for b in ('DM','MD')]
def label(m,k):
 a,b=m[int(k[:2]=='ar')],m[2+int(k[2:]=='sh')]
 return a+b if a in 'HC' else b+a
def feature(x,y,mode):
 if mode=='sign':return 0,(y>x)-(y<x),3
 if mode=='full':return 0,4*x+y,16
 return x,y,4
def scores(ref,mode):
 N=c.Counter();F=c.Counter()
 for r in ref:
  a,b,n=feature(*xy(r),mode)
  for p in (r['pair'],'*'):N[p,a]+=1;F[p,a,b]+=1
 def loss(p,x,y):
  a,b,n=feature(x,y,mode)
  return math.log2((N[p,a]+n*.5)/(F[p,a,b]+.5))
 return loss
R=[];W=[];Z=[];T=[]
rng=random.Random(421)
for ref in ('explicit','inclusive'):
 for mode in ('sign','full','conditional'):
  L=scores([r for r in A if r['type']==ref or ref=='inclusive'],mode)
  for t in ('split','robust','IT','ZL'):
   for h in ('1','2','3','123'):
    v=[(s,k,x,y) for tag,u,s,p,l,b,k,x,y in D if tag==t and u in h]
    if ref=='explicit' and mode=='sign':
     for k in cells:
      a=[(x,y) for s,i,x,y in v if i==k]
      T.append((t,h,k,len(a),*count(a)))
    def losses(s,k,x,y):return [L(label(m,k),x,y) for m in maps]+[L('*',x,y)]
    data=[losses(*r) for r in v]
    avg=[sum(z)/len(v) for z in zip(*data)]
    best=min(range(8),key=avg.__getitem__)
    R.append([ref,mode,t,h,len(v),maps[best],*[round(a,5) for a in avg]])
    cv=0;transfer=0
    for sheet in sorted(set(r[0] for r in v)):
     ix=[i for i,r in enumerate(v) if r[0]==sheet]
     tr=[z for i,z in enumerate(data) if i not in ix]
     if not tr:continue
     j=min(range(8),key=lambda j:sum(z[j] for z in tr))
     cv+=sum(data[i][j] for i in ix)
     Z.append([ref,mode,t,h,sheet,len(ix),maps[j]])
     other=[losses(s,k,x,y) for tag,u,s,p,l,b,k,x,y in D if tag==t and u not in h and s!=sheet]
     if other:
      j=min(range(8),key=lambda j:sum(z[j] for z in other))
      transfer+=sum(data[i][j] for i in ix)
    W.append([ref,mode,t,h,len(v),round(cv/len(v),4),round(transfer/len(v),4) if transfer else '-',round(avg[-1],4)])
save('cells','tag hand cell n down equal up',T)
save('fit','reference mode tag hand n best '+' '.join(maps)+' pooled',R)
save('heldout','reference mode tag hand n sheet_cv other_hands pooled',W)
save('folds','reference mode tag hand sheet n best',Z)
# shuffle the marker cell within hand and sheet, preserving the grade pairs
import numpy as np
rng=np.random.default_rng(421)
P=[];Q=[]
for t in ('split','robust'):
 for h in ('1','2','3','123'):
  v=[(u,s,k,x,y) for tag,u,s,p,l,b,k,x,y in D if tag==t and u in h]
  ids=np.array([cells.index(r[2]) for r in v])
  perm=np.tile(ids,(2001,1))
  for key in sorted({r[:2] for r in v}):
   ii=[i for i,r in enumerate(v) if r[:2]==key]
   perm[1:,ii]=rng.permuted(perm[1:,ii],axis=1)
  for ref in ('explicit','inclusive'):
   for mode in ('sign','full','conditional'):
    L=scores([r for r in A if r['type']==ref or ref=='inclusive'],mode)
    for rev in (0,1):
     mat=np.array([[[L(label(m,c),*( (y,x) if rev else (x,y) )) for c in cells] for u,s,k,x,y in v] for m in maps])
     losses=np.array([a[np.arange(len(v)),perm].mean(axis=1) for a in mat])
     z=losses.min(axis=0)
     P.append([t,h,ref,mode,rev,maps[losses[:,0].argmin()],round(z[0],4),round(np.mean(z[1:]),4),round(np.mean(z<=z[0]+1e-10),4)])
  for mode in ('plain','cell','copy'):
   z=[]
   for u,s,k,x,y in v:
    tr=[b for a,d,i,f,b in v if d!=s and f==x and (mode=='plain' or mode=='cell' and k==i)] if mode!='copy' else [x]*4
    z.append(-math.log2((tr.count(y)+.5)/(len(tr)+2)))
   Q.append((t,h,len(v),mode,round(sum(z)/len(z),4)))
save('shuffle','tag hand reference mode reverse best bits null_mean p',P)
save('baseline','tag hand n rule bits',Q)
# Predict the final word, excluding the sheet and both preselected examples.
Y=[]
for t in ('split','strict'):
 for target in ['f80r','f103v']:
  for r in B:
   if r['tag']!=t or r['page']!=target or r['first']!='qokan' or r['second']!='qotain':continue
   for u in ('all','other'):
    for match in ('qokan','qok','any'):
     tr=c.Counter(a['second'] for a in B if a['tag']==t and a['sheet']!=r['sheet'] and (u=='all' or a['hand']!=r['hand']) and (a['page'],a['line']) not in [('f80r','45'),('f103v','25')] and a['second'][:-g(a['second'])-1]=='qot' and (match=='any' or match=='qokan' and a['first']=='qokan' or match=='qok' and a['first'][:-g(a['first'])-1]=='qok'))
     Y.append((t,target,u,match,sum(tr.values()),*[tr['qota'+'i'*j+'n'] for j in range(4)]))
save('completion','tag target hands left n an ain aiin aiiin',Y)
