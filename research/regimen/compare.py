from pathlib import Path
import csv,re,hashlib,urllib.request,statistics as st
from collections import Counter,defaultdict
def save(f,R):
 with open(f+'.tsv','w',encoding='utf-8-sig',newline='') as h:csv.writer(h,delimiter='\t',lineterminator='\n').writerows(R)
L=defaultdict(list)
for r in csv.DictReader(open('latin.tsv'),delimiter='\t'):L[r['id']].append(len(r['working_latin'].split()))
print(L,'totals',list(map(sum,L.values())))
for src,sha in [('ZL3b','bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'),('IT2a','7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5')]:
 p=Path(src+'-n.txt')
 data=p.read_bytes() if p.exists() else urllib.request.urlopen('https://www.voynich.nu/data/'+p.name).read()
 assert hashlib.sha256(data).hexdigest()==sha
 E={}
 for line in data.decode('latin1').splitlines():
  if re.match(r'^<f\w+>',line):q='$Q=T' in line and '$I=S' in line;continue
  m=re.match(r'^<(f\w+\.\d+),.P\w>\s*(.*)',line)
  if not m or not q:continue
  i,x=m.groups()
  if '<%>' in x:k=i;E[k]=[]
  s=re.sub('<[^>]*>','',x.replace('<->','.').replace('<~>','.'))
  A=[w if re.fullmatch('[a-z]+',w) else '?' for w in s.split('.') if re.search('[a-z]',w)]
  E[k].append((i,A))
 R=[['start','end','lines','fields','clear','types','okaiin','positions','okal','qokaiin','last','ABA_final','peak','any4','same4','line_counts','okaiin_lines']]
 for k,lines in E.items():
  w=sum([v for i,v in lines],[]);c=Counter(u for u in w if u!='?');n=c['okaiin']
  aba=len(w)>=3 and w[-1]!='?' and w[-1]==w[-3] and w[-2] not in ('?',w[-1])
  R.append([k,lines[-1][0],len(lines),len(w),sum(c.values()),len(c),n,' '.join(str(j+1) for j,u in enumerate(w) if u=='okaiin'),c['okal'],c['qokaiin'],w[-1],int(aba),max(c.values(),default=0),int(max(c.values(),default=0)>=4),int(aba and c[w[-1]]>=4),' '.join(str(len(v)) for i,v in lines),' '.join(str(v.count('okaiin')) for i,v in lines)])
 save(src,R)
 print(src)
 for A in [R[1:],[r for r in R[1:] if r[0].startswith('f107v.')],[r for r in R[1:] if 30<=r[3]<=45]]:
  print('N,median,range,<=37,>=100,exact4lines',len(A),st.median(r[3] for r in A),min(r[3] for r in A),max(r[3] for r in A),sum(r[3]<=37 for r in A),sum(r[3]>=100 for r in A),sum(r[2]==4 for r in A))
  print('hits, dist,ends,ABA,any4,same4',sum(r[6] for r in A),Counter(r[6] for r in A),sum(r[10]=='okaiin' for r in A),*[sum(r[i] for r in A) for i in [11,13,14]])
 print([(r[0],r[3],r[6],r[10],r[14]) for r in R[1:] if r[6]>=4 or r[14]])
 print('pages')
 for f in ('f107v','f113v'):
  print(f,[sum(r[j] for r in R[1:] if r[0].startswith(f+'.')) for j in (3,4,6)])
 import random,math
 def proximity(groups):
  rng=random.Random(301);arr=[]
  for group in groups:
   n=len(group)
   if n<3:continue
   j=[[len(x&y)/len(x|y) if x|y else 0 for x in group] for y in group]
   arr.append(j)
  def score(shuffle):
   total=0;cnt=0
   for M in arr:
    a=list(range(len(M)))
    if shuffle:rng.shuffle(a)
    total+=sum(M[x][y] for x,y in zip(a,a[1:]));cnt+=len(M)-1
   return total/cnt,cnt
  ob,n=score(False);v=[score(True)[0] for _ in range(4999)]
  return n,round(ob,4),round(st.mean(v),4),round((1+sum(x>=ob for x in v))/5000,4)
 G=defaultdict(list);eq=[]
 for k,lines in E.items():
  w=sum([v for i,v in lines],[]);G[k.split('.')[0]].append(set(w)-{'?'})
  for x in sorted(set(w)-{'?'}):
   ii=[j+1 for j,t in enumerate(w) if t==x]
   for a,b,c in zip(ii,ii[1:],ii[2:]):
    if b-a==c-b:eq.append([k,x,len(ii),a,b,c,b-a])
 print('neighbor',proximity(G.values()),'f107v',proximity([G['f107v']]))
 print('equally spaced',len(eq),'step10',[v for v in eq if v[-1]==10])
 save(src+'-equal',[['start','form','total','a','b','c','step']]+eq)
 if src=='ZL3b':
  G=defaultdict(list)
  for r in csv.DictReader(open('latin.tsv'),delimiter='\t'):G[r['id']].append(set(re.findall('[a-z]+',r['working_latin'].lower())))
  print('latin neighbors',proximity(G.values()))
 G=defaultdict(list);K=defaultdict(list)
 for k,lines in E.items():
  g=k.split('.')[0];G[g].append({w for _,line in lines for w in line}-{'?'});K[g].append(k)
 v=G['f107v'];ks=K['f107v'];m={'okal','okaiin','qokaiin'}
 print('exclude 107v',proximity([G[x] for x in G if x!='f107v']))
 print('exclude forms on 107v',proximity([[s-m for s in v]]))
 save(src+'-adj',[['a','b','shared','union','J','forms']]+[[ks[i],ks[i+1],len(x&y),len(x|y),round(len(x&y)/len(x|y),4),' '.join(sorted(x&y))] for i,(x,y) in enumerate(zip(v,v[1:]))])
 # Two folios selected retrospectively. Red first, pale second on both.
 def jac(x,y):return len(x&y)/len(x|y)
 out=[['folio','star','centre','locus','next_J','shared','opposite_folio_same_rank_J']]
 for f,g in [('f107v','f113v'),('f113v','f107v')]:
  v=G[f];assert len(v)==len(G[g])==15
  d=[jac(x,y) for x,y in zip(v,v[1:])]
  print(f,'neighbours',proximity([v]),'red-pale / pale-red',st.mean(d[::2]),st.mean(d[1::2]))
  for i,x in enumerate(v):
   out.append([f,i+1,'red' if i%2==0 else 'pale',K[f][i],round(d[i],5) if i<14 else '-', ' '.join(sorted(x&v[i+1])) if i<14 else '-',round(jac(x,G[g][i]),5)])
 save(src+'-stars',out)
 print('same-slot', [round(st.mean(jac(x,G['f113v'][(i+j)%15]) for i,x in enumerate(G['f107v'])),5) for j in range(15)])
